"""Reconnaître le même exercice d'une photo à l'autre — sans appel IA, sans garder le texte.

Sert à deux choses :
  1. réutiliser une correction déjà rédigée par l'IA quand un autre élève envoie
     le même exercice (le site garde la correction dans le cache des indices,
     sous l'identifiant de l'exercice renvoyé ici) ;
  2. confirmer, avant de servir un corrigé d'annale, que la photo est bien cet
     exercice-là et pas un exercice voisin (voir admin_chapters.analyze).

Règle « même exercice » (une fausse correspondance est pire qu'un appel IA) :
  - les formules sont identiques : suite des nombres, variables, opérateurs et
    commandes LaTeX, une fois retirées les différences de présentation
    (\\dfrac/\\frac, \\left/\\right, accolades, espaces, virgule décimale…) ;
  - la liste des questions (1° a), b)…) est identique ;
  - le texte hors formules se ressemble à au moins 85 % (Jaccard des triplets
    de mots) ;
  - un exercice presque sans formule (moins de MIN_SKELETON jetons) n'est
    reconnu que si son texte normalisé est identique.

Mesuré sur 221 énoncés d'annales (maths C et D) : aucune paire d'exercices
différents n'a les mêmes formules, et leurs textes se ressemblent au plus à
65 %. Sur des variantes bruitées comme le ferait une lecture de photo, 216 sur
221 restent reconnues.

Stockage (``<dossier des données>/exercise_index/``) : un fichier JSON par
exercice, avec seulement des empreintes (hachés), jamais le texte de l'élève.
Journal ``match_log.jsonl`` : décisions et scores, sans texte (sauf si
MATCH_LOG_TEXT=1, pour relire les correspondances pendant l'essai).

Routes (``X-Api-Key`` S2S) :
  POST   /exercises/resolve   {text, register}  → {id, matched, score, created, questions}
  POST   /exercises/events    {event, id, ...}  → journal (« aurait servi »…)
  DELETE /exercises/{id}                        → oublie un exercice (sa correction n'est plus réutilisée)
  GET    /exercises-stats                       → {entries, ...}
"""
# Pas de « from __future__ import annotations » : FastAPI doit lire les
# annotations des routes définies dans build_exercise_match_router.
import hashlib
import json
import os
import re
import tempfile
import threading
import time
import unicodedata
import zlib
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Optional

JACCARD_MIN = 0.85
MIN_SKELETON = 8
MAX_TEXT = 40_000
ID_RE = re.compile(r"^[0-9a-f]{32}$")

# ── Normalisation ────────────────────────────────────────────────────────────

_SYN = [
    (r"\dfrac", r"\frac"), (r"\tfrac", r"\frac"), (r"\cfrac", r"\frac"),
    (r"\rightarrow", r"\to"), (r"\longrightarrow", r"\to"), (r"\mapsto", r"\to"),
    (r"\leqslant", r"\le"), (r"\leq", r"\le"), (r"\geqslant", r"\ge"), (r"\geq", r"\ge"),
    (r"\neq", r"\ne"), (r"\lbrack", "["), (r"\rbrack", "]"), (r"\lbrace", "{"), (r"\rbrace", "}"),
    (r"\cdot\cdot\cdot", r"\dots"), (r"\cdots", r"\dots"), (r"\ldots", r"\dots"), ("...", r"\dots"),
    ("…", r"\dots"), ("²", "^2"), ("³", "^3"), ("×", r"\times"), ("−", "-"), ("–", "-"),
    ("≤", r"\le"), ("≥", r"\ge"), ("≠", r"\ne"), ("∞", r"\infty"), ("≡", r"\equiv"),
    ("∈", r"\in"), ("→", r"\to"), ("√", r"\sqrt"), ("π", r"\pi"), ("θ", r"\theta"),
    ("α", r"\alpha"), ("β", r"\beta"), ("λ", r"\lambda"), ("∀", r"\forall"), ("∃", r"\exists"),
    ("∫", r"\int"), ("∑", r"\sum"), ("’", "'"), ("‘", "'"),
]
# Commandes de mise en forme, sans effet sur le sens de l'énoncé.
_DROP = re.compile(
    r"\\(?:left|right|big|Big|bigg|Bigg|displaystyle|textstyle|mathrm|mathbf|mathit|text|textbf|"
    r"textit|operatorname|limits|nolimits|quad|qquad|vec|overrightarrow|overline|widehat|hat|bar|"
    r"boxed|underline)(?![a-zA-Z])|\\[,;:!> ]"
)
# Marqueurs de question (1°, $2^\circ$, 3º) : comparés à part (questions()).
_DEG = re.compile(r"\$?\s*(\d{1,2})\s*\^\s*\{?\s*\\(?:circ|degree)\s*\}?\s*\$?|(\d{1,2})\s*[º°]")


def _base(text: str) -> str:
    t = unicodedata.normalize("NFKC", text or "")
    t = _DEG.sub(lambda m: f" {m.group(1) or m.group(2)}° ", t)
    for a, b in _SYN:
        t = t.replace(a, b)
    t = re.sub(r"\\mathbb\s*\{?\s*([A-Z])\s*\}?", r" \1 ", t)
    t = re.sub(r"(\\[a-z]+)(?=[A-Z])", r"\1 ", t)  # « \inIR » → « \in IR »
    t = re.sub(r"(?<![A-Za-z])I([RNZQC])(?![A-Za-z])", r"\1", t)  # IR, IN… écrits à la main
    t = t.replace("{,}", ".")
    t = re.sub(r"(\d),(\d)", r"\1.\2", t)
    return _DROP.sub(" ", t)


# Lettre de sous-question : « a) » en début de phrase (après début, ponctuation,
# ° ou parenthèse fermante), suivie d'une majuscule.
_SUB = re.compile(r"(?:(?<=^)|(?<=[\s.;:?!°\)\]$]))([a-h])\s*\)(?=\s*[^\W\d_a-z])", re.M)
_NUM = re.compile(r"(?:(?<=^)|(?<=[^\w]))(\d{1,2})°")
# « 1. » / « 2) » en début de ligne, ou après une fin de phrase quand la lecture
# de la photo a perdu les retours à la ligne.
_NUM_LINE = re.compile(
    r"(?:^[\s#*_>\-•]*|(?<=[.?!:$])\s+)(\d{1,2})\s*[.)]\s+(?=[^\W\d_a-z])", re.M)


def questions(text: str) -> list[str]:
    """Liste ordonnée des questions : ["1.a", "1.b", "2", …]."""
    t = _base(text)
    hits: list[tuple[int, str, str]] = []
    for m in _NUM.finditer(t):
        hits.append((m.start(), "n", m.group(1)))
    for m in _NUM_LINE.finditer(t):
        hits.append((m.start(1), "n", m.group(1)))
    for m in _SUB.finditer(t):
        hits.append((m.start(), "s", m.group(1)))
    hits.sort()
    out: list[str] = []
    cur: Optional[str] = None
    parents: set[str] = set()
    for _, kind, v in hits:
        if kind == "n":
            cur = str(int(v))
            out.append(cur)
        else:
            out.append(f"{cur}.{v}" if cur else v)
            if cur:
                parents.add(cur)
    seen: set[str] = set()
    res = []
    for q in out:
        if q in parents or q in seen:
            continue
        seen.add(q)
        res.append(q)
    return res


def _strip_markers(t: str) -> str:
    t = _NUM.sub(" ", t)
    t = _SUB.sub(" ", t)
    return t


def skeleton(text: str) -> list[str]:
    """Suite des jetons « mathématiques » de tout le texte (formules, avec ou
    sans $) : nombres, lettres isolées (variables), opérateurs, commandes.
    Les mots de deux lettres ou plus (le français) n'y sont pas."""
    t = _strip_markers(_base(text))
    t = t.replace("$", " ")
    t = re.sub(r"\\\(|\\\)|\\\[|\\\]", " ", t)
    t = re.sub(r"[{}]", " ", t)
    out = []
    for m in re.finditer(r"\\[A-Za-z]+|\d+(?:\.\d+)?|[^\W\d_]+|[-+*/=<>^_()\[\]|!']", t):
        tok = m.group(0)
        if tok[0] == "\\":
            out.append(tok)
        elif tok[0].isdigit() or not tok[0].isalpha():
            if tok == "'":
                continue
            out.append(tok)
        elif len(tok) == 1:
            low = unicodedata.normalize("NFKD", tok).encode("ascii", "ignore").decode()
            if low:
                out.append(low)  # variable (x, y, E…) — la casse compte
    return out


def _words(text: str) -> list[str]:
    t = _base(text)
    t = re.sub(r"\$[^$]*\$", " ", t)
    t = re.sub(r"\\[A-Za-z]+", " ", t)
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    return re.findall(r"[a-z]{2,}", t)


def shingles(text: str) -> set[int]:
    w = _words(text)
    if len(w) < 3:
        return {zlib.crc32(" ".join(w).encode())} if w else set()
    return {zlib.crc32(f"{a} {b} {c}".encode()) for a, b, c in zip(w, w[1:], w[2:])}


def exact_key(text: str) -> str:
    t = unicodedata.normalize("NFKC", text or "").lower()
    t = re.sub(r"\s+", "", t)
    return hashlib.sha256(t.encode()).hexdigest()


def fingerprint(text: str) -> dict[str, Any]:
    sk = skeleton(text)
    qs = questions(text)
    return {
        "exact": exact_key(text),
        "skeleton": hashlib.sha256(" ".join(sk).encode()).hexdigest(),
        "skeleton_len": len(sk),
        "questions": qs,
        "shingles": sorted(shingles(text)),
    }


def jaccard(a, b) -> float:
    a, b = set(a), set(b)
    if not a and not b:
        return 1.0
    return len(a & b) / max(1, len(a | b))


def compare(a: dict, b: dict) -> dict[str, Any]:
    """Verdict détaillé : ok seulement si toutes les conditions tiennent."""
    if a["exact"] == b["exact"]:
        return {"ok": True, "score": 1.0, "why": "texte identique"}
    same_sk = a["skeleton"] == b["skeleton"]
    same_q = a["questions"] == b["questions"]
    j = round(jaccard(a["shingles"], b["shingles"]), 3)
    if min(a["skeleton_len"], b["skeleton_len"]) < MIN_SKELETON:
        return {"ok": False, "score": j, "why": "trop peu de formules (texte identique exigé)",
                "same_formulas": same_sk, "same_questions": same_q}
    ok = same_sk and same_q and j >= JACCARD_MIN
    why = "ok" if ok else ("formules différentes" if not same_sk else
                            "questions différentes" if not same_q else "texte trop différent")
    return {"ok": ok, "score": j, "why": why, "same_formulas": same_sk, "same_questions": same_q}


def bucket(fp: dict) -> str:
    """Seuls les exercices d'un même seau peuvent correspondre (formules + questions)."""
    if fp["skeleton_len"] < MIN_SKELETON:
        return "exact:" + fp["exact"]
    return "sk:" + fp["skeleton"] + "|" + ",".join(fp["questions"])


# ── Stockage ─────────────────────────────────────────────────────────────────


class ExerciseIndexStore:
    def __init__(self, root: Path, log_text: Optional[bool] = None):
        self.root = Path(root)
        self._lock = threading.Lock()
        self._loaded = False
        self._by_exact: dict[str, str] = {}
        self._buckets: dict[str, list[str]] = {}
        self._entries: dict[str, dict] = {}
        self.log_text = (os.environ.get("MATCH_LOG_TEXT") == "1") if log_text is None else log_text

    def _file(self, eid: str) -> Path:
        return self.root / eid[:2] / f"{eid}.json"

    def _load(self) -> None:
        if self._loaded:
            return
        if self.root.exists():
            for f in self.root.glob("*/*.json"):
                try:
                    self._index(json.loads(f.read_text(encoding="utf-8")))
                except (ValueError, OSError, KeyError):
                    continue
        self._loaded = True

    def _index(self, e: dict) -> None:
        self._entries[e["id"]] = e
        self._by_exact.setdefault(e["exact"], e["id"])
        self._buckets.setdefault(bucket(e), []).append(e["id"])

    def lookup(self, fp: dict) -> Optional[tuple[str, dict]]:
        with self._lock:
            self._load()
            eid = self._by_exact.get(fp["exact"])
            if eid and eid in self._entries:
                return eid, {"ok": True, "score": 1.0, "why": "texte identique"}
            best: Optional[tuple[str, dict]] = None
            for cid in self._buckets.get(bucket(fp), []):
                e = self._entries.get(cid)
                if not e:
                    continue
                v = compare(fp, e)
                if v["ok"] and (best is None or v["score"] > best[1]["score"]):
                    best = (cid, v)
            return best

    def register(self, fp: dict) -> str:
        with self._lock:
            self._load()
            eid = fp["exact"][:32]
            if eid in self._entries:
                return eid
            now = time.time()
            e = {**fp, "id": eid, "created_ts": now,
                 "created_at": datetime.fromtimestamp(now, timezone.utc).isoformat()}
            _write(self._file(eid), e)
            self._index(e)
            return eid

    def delete(self, eid: str) -> bool:
        with self._lock:
            self._load()
            e = self._entries.pop(eid, None)
            if not e:
                return False
            if self._by_exact.get(e["exact"]) == eid:
                self._by_exact.pop(e["exact"], None)
            b = self._buckets.get(bucket(e), [])
            if eid in b:
                b.remove(eid)
            try:
                self._file(eid).unlink()
            except FileNotFoundError:
                pass
            return True

    def stats(self) -> dict:
        with self._lock:
            self._load()
            n = len(self._entries)
        counts: dict[str, int] = {}
        log = self.root / "match_log.jsonl"
        if log.exists():
            for line in log.read_text(encoding="utf-8").splitlines():
                try:
                    ev = json.loads(line)
                except ValueError:
                    continue
                k = f"{ev.get('event')}:{ev.get('decision', '')}".rstrip(":")
                counts[k] = counts.get(k, 0) + 1
        return {"entries": n, "log": counts}

    def log(self, event: dict, text: Optional[str] = None) -> None:
        ev = {"ts": datetime.now(timezone.utc).isoformat(timespec="seconds"), **event}
        if self.log_text and text:
            ev["text"] = text[:4000]
        try:
            self.root.mkdir(parents=True, exist_ok=True)
            with self._lock, open(self.root / "match_log.jsonl", "a", encoding="utf-8") as fh:
                fh.write(json.dumps(ev, ensure_ascii=False) + "\n")
        except OSError:
            pass


def _write(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=path.parent, suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(data, fh, ensure_ascii=False)
        os.replace(tmp, path)
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


# ── Routes ───────────────────────────────────────────────────────────────────


def build_exercise_match_router(store: ExerciseIndexStore, api_key: str):
    # Import ici : les fonctions d'empreinte restent utilisables sans FastAPI.
    from fastapi import APIRouter, Depends, Header, HTTPException
    from pydantic import BaseModel, Field

    class ResolveBody(BaseModel):
        text: str = Field(min_length=1, max_length=MAX_TEXT)
        register: bool = False


    class EventBody(BaseModel):
        event: str = Field(min_length=1, max_length=40)
        id: Optional[str] = Field(default=None, max_length=64)
        detail: Optional[str] = Field(default=None, max_length=200)

    def require_key(x_api_key: Optional[str] = Header(default=None)) -> None:
        if not x_api_key or x_api_key != api_key:
            raise HTTPException(status_code=401, detail="Clé API invalide")

    router = APIRouter(dependencies=[Depends(require_key)], tags=["exercise-match"])

    @router.post("/exercises/resolve")
    def resolve(body: ResolveBody) -> dict[str, Any]:
        fp = fingerprint(body.text)
        hit = store.lookup(fp)
        if hit:
            eid, v = hit
            store.log({"event": "resolve", "decision": "match", "id": eid, "score": v["score"],
                       "register": body.register}, body.text)
            return {"id": eid, "matched": True, "score": v["score"], "created": False,
                    "questions": fp["questions"]}
        if body.register:
            eid = store.register(fp)
            store.log({"event": "resolve", "decision": "new", "id": eid}, body.text)
            return {"id": eid, "matched": False, "score": 0.0, "created": True,
                    "questions": fp["questions"]}
        store.log({"event": "resolve", "decision": "none"}, body.text)
        return {"id": None, "matched": False, "score": 0.0, "created": False,
                "questions": fp["questions"]}

    @router.post("/exercises/events")
    def event(body: EventBody) -> dict:
        store.log({"event": body.event, "id": body.id, "detail": body.detail})
        return {"ok": True}

    @router.delete("/exercises/{eid}")
    def forget(eid: str) -> dict:
        if not ID_RE.match(eid):
            raise HTTPException(status_code=400, detail="Identifiant invalide")
        if not store.delete(eid):
            raise HTTPException(status_code=404, detail="Exercice inconnu")
        store.log({"event": "delete", "id": eid})
        return {"ok": True}

    @router.get("/exercises-stats")
    def stats() -> dict:
        return store.stats()

    return router
