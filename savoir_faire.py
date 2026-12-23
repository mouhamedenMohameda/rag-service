"""Savoir-faire des annales : des milliers de notions → une centaine de gestes par chapitre.

Les notions tirées des annales (notions_registry.json) sont trop éparpillées
pour réviser ou compter : 3 025 notions, dont la plupart vues une seule fois.
Un savoir-faire est un geste que l'élève doit savoir refaire (« Intégrer par
parties », « Montrer qu'une suite converge »), rangé dans un chapitre officiel.

Source de vérité :
  - ``savoir_faire/<matiere>.json`` (dans le dépôt) : la taxonomie proposée —
    savoir-faire (id, chapitre, libellé, motifs), et le classement des notions
    connues. Les motifs sont des expressions régulières sur le texte normalisé
    (``normalize``) ; un savoir-faire « générique » ne s'applique que si aucun
    autre ne correspond.
  - ``savoir_faire_edits.json`` (à côté de json_bac.json, sur le serveur) : les
    corrections de l'admin — libellé, statut « validé », fusion, nouveau
    savoir-faire, savoir-faire d'une notion ou d'une question. Elles passent
    toujours avant les motifs.

Rattachement d'une question d'annale (question_bank.QuestionBank) :
  1. correction de l'admin pour cette question, sinon
  2. motifs appliqués au texte de la question (avec le chapitre de l'exercice
     pour lever une ambiguïté : un triangle dans un exercice de complexes est de
     la géométrie complexe), sinon
  3. savoir-faire de la question précédente du même numéro (« 3.c » hérite de
     « 3.b »), marqué « hérité », sinon
  4. savoir-faire d'une question voisine du même numéro, ou le plus présent dans
     l'exercice (« Que représentent-ils ? »), marqué « hérité » aussi.

En PC et en SVT (``preferer_chapitre``), quand un texte touche plusieurs
chapitres, on garde ceux du chapitre de l'exercice. Le registre range certaines
notions dans la mauvaise matière (une notion de SVT notée « pc. ») : le fichier
de la matière d'origine les liste dans ``ailleurs`` et celui de la bonne matière
les classe (``Taxonomy.owns``).

Routes admin (``X-Api-Key`` S2S), ``matiere`` = math, pc ou svt :
  - GET  /admin/savoir-faire                 chapitres → savoir-faire, avec nombres
  - GET  /admin/savoir-faire/detail?id=…     notions et questions d'un savoir-faire
  - GET  /admin/savoir-faire/a-classer       notions et questions sans savoir-faire
  - PUT  /admin/savoir-faire/skill           renommer, valider
  - POST /admin/savoir-faire/skill           créer un savoir-faire
  - POST /admin/savoir-faire/merge           fusionner un savoir-faire dans un autre
  - PUT  /admin/savoir-faire/notion          fixer les savoir-faire d'une notion
  - PUT  /admin/savoir-faire/question        fixer les savoir-faire d'une question
"""
from __future__ import annotations

import json
import re
import threading
import unicodedata
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from functools import lru_cache
from pathlib import Path
from typing import Iterable, Optional

from fastapi import APIRouter, Depends, Header, HTTPException, Query
from pydantic import BaseModel, Field

_ROOT = Path(__file__).resolve().parent
TAXO_DIR = _ROOT / "savoir_faire"
TAXO_FILES = {"math": "maths.json", "pc": "pc.json", "svt": "svt.json"}
STATUTS = ("propose", "valide")
MAX_PAR_TEXTE = 3

# ─── Normalisation ──────────────────────────────────────────────────────────

_SUB = str.maketrans({
    "ₙ": "_n", "ₖ": "_k", "ₜ": "_t", "₀": "_0", "₁": "_1", "₂": "_2", "₃": "_3", "₊": "+", "ⁿ": "^n",
    "²": "^2", "³": "^3", "∫": " int ", "ℂ": " c ", "≡": " congru ", "Σ": " sum ", "→": "->",
    "≥": ">=", "≤": "<=", "∞": "inf", "α": "alpha", "θ": "theta", "Γ": "gamma", "Ω": "omega",
    "λ": "lambda", "β": "beta", "σ": "sigma", "φ": "phi", "π": "pi", "∘": " o ", "−": "-", "–": "-",
    "—": " - ", "×": "x", "√": "sqrt", "τ": "tau", "ω": "omega", "μ": "mu", "ν": "nu", "δ": "delta", "Δ": "delta",
    "ε": "epsilon", "ρ": "rho", "η": "eta", "γ": "gamma", "Φ": "phi", "ϕ": "phi", "ψ": "psi", "Ψ": "psi",
    "Λ": "lambda", "Θ": "theta", "Π": "pi", "χ": "chi", "κ": "kappa", "œ": "oe", "Œ": "OE", "æ": "ae", "Æ": "AE",
})
_LATEX_DROP = re.compile(
    r"\\(mathbb|mathrm|mathcal|operatorname|text|textbf|left|right|displaystyle|dfrac|tfrac|frac|vec|overrightarrow|limits|big|Big)(?![a-zA-Z])"
)


def normalize(text: str) -> str:
    """Texte → minuscules ASCII, LaTeX allégé (\\lim → lim, \\int → int, \\circ → o…)."""
    t = (text or "").translate(_SUB)
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    t = t.replace("’", "'")
    t = _LATEX_DROP.sub(" ", t)
    t = re.sub(r"\\[lr]vert|\\mid\b", "|", t)
    t = re.sub(r"\\leqslant|\\leq?\b", "<=", t)
    t = re.sub(r"\\geqslant|\\geq?\b", ">=", t)
    t = re.sub(r"\\[cl]?dots", " dots ", t)
    t = re.sub(r"\\circ\b", " o ", t)
    t = re.sub(r"\\lim", " lim ", t)
    t = re.sub(r"\\int", " int ", t)
    t = re.sub(r"\\to\b|\\rightarrow", "->", t)
    t = re.sub(r"\\infty", "inf", t)
    t = re.sub(r"\\(alpha|beta|theta|lambda|gamma|omega|sigma|varphi|phi|pi|tau|mu|nu|delta|varepsilon|epsilon|rho|eta|psi|chi|kappa)\b", r"\1", t)
    t = re.sub(r"[${}]", " ", t)
    t = re.sub(r"\\,|\\;|\\!", " ", t)
    return re.sub(r"\s+", " ", t).strip()


# ─── Taxonomie ──────────────────────────────────────────────────────────────


@dataclass
class Skill:
    id: str
    chapitre: str
    label: str
    niveau: int = 0  # 0 spécifique ; 1 générique ; 2 dernier recours (seulement si rien d'autre)
    motifs: list = field(default_factory=list)
    sauf: list = field(default_factory=list)
    seulement: list = field(default_factory=list)  # chapitres d'exercice où les motifs s'appliquent (vide : partout)
    statut: str = "propose"
    nouveau: bool = False  # créé dans l'admin (pas dans le fichier du dépôt)

    @property
    def generique(self) -> bool:
        return self.niveau > 0

    def __post_init__(self) -> None:
        self._rx = [re.compile(p) for p in self.motifs]
        self._neg = [re.compile(p) for p in self.sauf]

    def matches(self, norm_text: str) -> bool:
        return any(r.search(norm_text) for r in self._rx) and not any(n.search(norm_text) for n in self._neg)


class Taxonomy:
    """Taxonomie d'une matière, avec les corrections de l'admin appliquées."""

    def __init__(self, data: dict, edits: Optional[dict] = None):
        edits = edits or {}
        self.matiere = data["matiere"]
        self.chapitres: list[str] = list(data.get("chapitres") or [])
        e_sk = edits.get("skills") or {}
        self.redirect: dict[str, str] = {}
        self.skills: dict[str, Skill] = {}
        for s in data["skills"]:
            niveau = int(s.get("niveau", 1 if s.get("generique") else 0))
            sk = Skill(id=s["id"], chapitre=s["chapitre"], label=s["label"], niveau=niveau,
                       motifs=list(s.get("motifs") or []), sauf=list(s.get("sauf") or []),
                       seulement=list(s.get("seulement") or []),
                       statut=s.get("statut") if s.get("statut") in STATUTS else "propose")
            self.skills[sk.id] = sk
        for s in edits.get("nouveaux") or []:
            if s.get("id") and s["id"] not in self.skills:
                self.skills[s["id"]] = Skill(id=s["id"], chapitre=s["chapitre"], label=s["label"], nouveau=True)
        for sid, e in e_sk.items():
            sk = self.skills.get(sid)
            if not sk:
                continue
            if e.get("label"):
                sk.label = e["label"]
            if e.get("statut") in STATUTS:
                sk.statut = e["statut"]
            if e.get("fusionne_dans"):
                self.redirect[sid] = e["fusionne_dans"]
        for c in (s.chapitre for s in self.skills.values()):
            if c not in self.chapitres:
                self.chapitres.append(c)
        # PC, SVT : quand un texte touche plusieurs chapitres, on garde ceux du chapitre de l'exercice.
        self.preferer_chapitre = bool(data.get("preferer_chapitre"))
        self.remap: dict[tuple[str, str], str] = {
            (r["chapitre"], r["de"]): r["vers"] for r in data.get("remap_chapitre") or []
        }
        self.base_notions: dict[str, list[str]] = dict(data.get("notions") or {})
        self.edit_notions: dict[str, list[str]] = dict(edits.get("notions") or {})
        # Notions du registre rangées dans cette matière alors qu'elles relèvent d'une autre
        # (ex. une notion de SVT notée « pc. ») : on les montre dans l'autre matière.
        self.ailleurs: set[str] = set(data.get("ailleurs") or [])
        # Questions relues (fichier du dépôt) puis corrections de l'admin, qui passent devant.
        self.edit_questions: dict[str, list[str]] = {**(data.get("questions") or {}), **(edits.get("questions") or {})}

    # Fusions en chaîne (a → b → c) : on suit jusqu'au bout, sans boucle.
    def resolve(self, sid: str) -> Optional[str]:
        seen = set()
        while sid in self.redirect and sid not in seen:
            seen.add(sid)
            sid = self.redirect[sid]
        return sid if sid in self.skills and sid not in self.redirect else None

    def resolve_all(self, ids: Iterable[str]) -> list[str]:
        out: list[str] = []
        for i in ids:
            r = self.resolve(i)
            if r and r not in out:
                out.append(r)
        return out

    def active(self) -> list[Skill]:
        return [s for s in self.skills.values() if s.id not in self.redirect]

    def classify(self, text: str, chapitre: Optional[str] = None) -> list[str]:
        """Savoir-faire reconnus par les motifs (au plus MAX_PAR_TEXTE, dans l'ordre de la taxonomie)."""
        t = normalize(text)
        if not t:
            return []
        hits = [s for s in self.skills.values()
                if s.motifs and not (chapitre and s.seulement and chapitre not in s.seulement) and s.matches(t)]
        if not hits:
            return []
        if chapitre and self.preferer_chapitre and any(s.chapitre == chapitre for s in hits):
            hits = [s for s in hits if s.chapitre == chapitre]
        best = min(s.niveau for s in hits)
        ids = [s.id for s in hits if s.niveau == best]
        if chapitre:
            ids = [self.remap.get((chapitre, i), i) for i in ids]
        return self.resolve_all(ids)[:MAX_PAR_TEXTE]

    def owns(self, notion_id: str, entry: Optional[dict] = None) -> bool:
        """La notion se range-t-elle dans cette matière ?"""
        if notion_id in self.edit_notions or notion_id in self.base_notions:
            return True
        if notion_id in self.ailleurs:
            return False
        return matiere_of_notion(notion_id, entry) == self.matiere

    def notion_skills(self, notion_id: str, label: str = "") -> tuple[list[str], str]:
        """(savoir-faire, source) d'une notion : admin > classement du dépôt > motifs sur le libellé."""
        if notion_id in self.edit_notions:
            return self.resolve_all(self.edit_notions[notion_id]), "admin"
        if notion_id in self.base_notions:
            return self.resolve_all(self.base_notions[notion_id]), "propose"
        return self.classify(label), "motifs"


def load_base(matiere: str) -> dict:
    name = TAXO_FILES.get(matiere)
    if not name:
        raise HTTPException(404, f"Pas encore de savoir-faire pour la matière « {matiere} ».")
    return _load_base_file(str(TAXO_DIR / name))


@lru_cache(maxsize=8)
def _load_base_file(path: str) -> dict:
    return json.loads(Path(path).read_text(encoding="utf-8"))


def matiere_of_notion(notion_id: str, entry: Optional[dict] = None) -> str:
    m = ((entry or {}).get("matiere_id") or notion_id.split(".", 1)[0]).lower()
    return "math" if m in ("math", "maths", "mathematiques") else m


# ─── Questions des annales ──────────────────────────────────────────────────


def question_key(exo_id: str, key: str) -> str:
    return f"{exo_id}|{key}"


_SUJET_RX = re.compile(r"-ex[^-]*$")


def sujet_of(exo_id: str) -> str:
    """bac-c-2013-sn-math-ex4 → bac-c-2013-sn-math (un sujet = une épreuve)."""
    return _SUJET_RX.sub("", exo_id or "")


def _group(key: str) -> str:
    parts = [p for p in re.split(r"[.]", key or "") if p]
    return ".".join(parts[:-1]) if len(parts) > 1 else ""


def _first(key: str) -> str:
    return (key or "").split(".", 1)[0]


def _inherit(key: str, prev: list[tuple[str, list[str]]]) -> list[str]:
    """Savoir-faire de la question précédente la plus proche du même numéro (même groupe, sinon même 1er numéro)."""
    g, f = _group(key), _first(key)
    if g:
        for pk, ps in reversed(prev):
            if ps and (_group(pk) == g or pk == g):
                return list(ps)
    for pk, ps in reversed(prev):
        if ps and _first(pk) == f:
            return list(ps)
    return []


@dataclass
class QuestionLink:
    exo: dict
    key: str
    question: str
    skills: list
    source: str  # admin | motifs | herite | aucun


def _canon(m: str) -> str:
    m = (m or "").lower()
    return "math" if m in ("math", "maths", "mathematiques") else m


def link_questions(bank, tax: Taxonomy) -> list[QuestionLink]:
    """Rattache chaque question de la banque (matière de la taxonomie) à ses savoir-faire."""
    import question_bank

    out: list[QuestionLink] = []
    for be in bank.exercises:
        if _canon(question_bank.canon_matiere(be.exo.get("matiere_id") or "")) != tax.matiere:
            continue
        eid = str(be.exo.get("id") or "")
        prev: list[tuple[str, list[str]]] = []  # (clé, savoir-faire directs) des questions précédentes
        start = len(out)
        for it in be.questions:
            qk = question_key(eid, it.key)
            if qk in tax.edit_questions:
                sk, src = tax.resolve_all(tax.edit_questions[qk]), "admin"
            else:
                sk = tax.classify(it.question, be.chapitre or None)
                src = "motifs" if sk else "aucun"
                if not sk:
                    inherited = _inherit(it.key, prev)
                    if inherited:
                        sk, src = inherited, "herite"
            if src in ("motifs", "admin"):
                prev.append((it.key, sk))
            out.append(QuestionLink(exo=be.exo, key=it.key, question=it.question, skills=sk, source=src))
        _inherit_from_exercise(out[start:], tax)
    return out


def _inherit_from_exercise(links: list["QuestionLink"], tax: Taxonomy) -> None:
    """Questions encore sans savoir-faire (« Que représentent-ils ? ») : celui d'une question voisine
    du même numéro (avant ou après), sinon le savoir-faire le plus présent dans l'exercice."""
    def specific(sk: list) -> list:
        return [s for s in sk if s in tax.skills and tax.skills[s].niveau == 0]

    direct = [(i, q) for i, q in enumerate(links) if q.source in ("motifs", "admin") and specific(q.skills)]
    if not direct:
        return
    counts: Counter = Counter(s for _, q in direct for s in specific(q.skills))
    for i, q in enumerate(links):
        # Sans savoir-faire, ou hérité d'une question voisine qui n'avait qu'un savoir-faire général
        # (« Analyser un document ») : on cherche un savoir-faire propre au sujet de l'exercice.
        if q.skills and not (q.source == "herite" and not specific(q.skills)):
            continue
        near = sorted(direct, key=lambda d: abs(d[0] - i))
        g, f = _group(q.key), _first(q.key)
        pick = next((specific(d.skills) for _, d in near if g and (_group(d.key) == g or d.key == g or _group(d.key) == q.key)), None)
        if pick is None:
            pick = next((specific(d.skills) for _, d in near if _first(d.key) == f), None)
        if pick is None and counts:
            pick = [counts.most_common(1)[0][0]]
        if pick:
            q.skills, q.source = list(pick), "herite"


# ─── Store des corrections ──────────────────────────────────────────────────

_edits_lock = threading.Lock()


class EditsStore:
    """savoir_faire_edits.json : { matiere: {skills, nouveaux, notions, questions} } (backup + écriture atomique)."""

    def __init__(self, path: Path, backup_dir: Path):
        from admin_chapters import _JsonFile

        self._f = _JsonFile(path, backup_dir, "savoir_faire_edits", _edits_lock)
        self.path = path

    def load(self) -> dict:
        return self._f.load()

    def for_matiere(self, matiere: str) -> dict:
        return (self.load().get(matiere) or {})

    def update(self, matiere: str, fn) -> dict:
        with _edits_lock:
            data = self._f.load()
            cur = data.setdefault(matiere, {})
            fn(cur)
        self._f.save(data)
        return cur


# ─── Vue admin ──────────────────────────────────────────────────────────────


def _year(e: dict) -> int:
    try:
        return int(e.get("annee") or 0)
    except (TypeError, ValueError):
        return 0


def _exo_brief(e: dict) -> dict:
    return {
        "id": e.get("id"), "annee": _year(e) or None, "filiere": (e.get("filiere_id") or "").upper() or None,
        "session": e.get("session"), "exercice": e.get("exercice_numero"),
    }


def overview(tax: Taxonomy, links: list[QuestionLink], registry: dict, exos: list[dict]) -> dict:
    """Chapitres → savoir-faire avec : notions, questions (directes / héritées), sujets, années."""
    by_skill_q: dict[str, list[QuestionLink]] = defaultdict(list)
    for ln in links:
        for s in ln.skills:
            by_skill_q[s].append(ln)
    notion_count: Counter = Counter()
    notions_sans = 0
    nb_notions = 0
    for nid, entry in registry.items():
        if not tax.owns(nid, entry):
            continue
        nb_notions += 1
        sk, _src = tax.notion_skills(nid, entry.get("label") or "")
        if not sk:
            notions_sans += 1
        for s in sk:
            notion_count[s] += 1
    chapitres = []
    for ch in tax.chapitres:
        items = []
        for s in tax.active():
            if s.chapitre != ch:
                continue
            qs = by_skill_q.get(s.id, [])
            sujets = {sujet_of(str(q.exo.get("id") or "")) for q in qs}
            years = [y for y in (_year(q.exo) for q in qs) if y]
            items.append({
                "id": s.id, "label": s.label, "statut": s.statut, "generique": s.generique, "nouveau": s.nouveau,
                "notions": notion_count.get(s.id, 0),
                "questions": len(qs),
                "questions_heritees": sum(1 for q in qs if q.source == "herite"),
                "sujets": len(sujets),
                "premiere_annee": min(years) if years else None,
                "derniere_annee": max(years) if years else None,
            })
        if items:
            chapitres.append({"chapitre": ch, "skills": items})
    return {
        "matiere": tax.matiere,
        "chapitres": chapitres,
        "totaux": {
            "skills": len(tax.active()),
            "valides": sum(1 for s in tax.active() if s.statut == "valide"),
            "notions": nb_notions, "notions_sans": notions_sans,
            "questions": len(links),
            "questions_sans": sum(1 for q in links if not q.skills),
            "questions_heritees": sum(1 for q in links if q.source == "herite"),
            "sujets": len({sujet_of(str(q.exo.get("id") or "")) for q in links}),
        },
    }


def _q_out(q: QuestionLink, tax: Taxonomy) -> dict:
    return {
        **_exo_brief(q.exo), "exo_id": q.exo.get("id"), "key": q.key, "question": (q.question or "")[:400],
        "source": q.source, "skills": [{"id": s, "label": tax.skills[s].label} for s in q.skills if s in tax.skills],
    }


def _sort_q(q: QuestionLink):
    return (-_year(q.exo), str(q.exo.get("id")), q.key)


def detail(tax: Taxonomy, sid: str, links: list[QuestionLink], registry: dict, exos: list[dict],
           limit: int = 300) -> dict:
    s = tax.skills.get(sid)
    if not s:
        raise HTTPException(404, "Savoir-faire inconnu.")
    target = tax.resolve(sid)
    if target != sid:
        raise HTTPException(409, f"Ce savoir-faire a été fusionné dans {target}.")
    exo_by_notion: Counter = Counter()
    for e in exos:
        for n in e.get("notion_ids") or []:
            exo_by_notion[n] += 1
    notions = []
    for nid, entry in registry.items():
        if not tax.owns(nid, entry):
            continue
        sk, src = tax.notion_skills(nid, entry.get("label") or "")
        if sid in sk:
            notions.append({"id": nid, "label": entry.get("label") or nid, "exercices": exo_by_notion.get(nid, 0),
                            "source": src, "skills": sk})
    notions.sort(key=lambda n: (-n["exercices"], n["label"]))
    qs = sorted((q for q in links if sid in q.skills), key=_sort_q)
    return {
        "skill": {"id": s.id, "label": s.label, "chapitre": s.chapitre, "statut": s.statut, "generique": s.generique,
                  "nouveau": s.nouveau},
        "notions": notions,
        "questions": [_q_out(q, tax) for q in qs[:limit]],
        "questions_total": len(qs),
        "autres": [{"id": o.id, "label": o.label, "chapitre": o.chapitre} for o in tax.active()],
    }


def a_classer(tax: Taxonomy, links: list[QuestionLink], registry: dict, limit: int = 300) -> dict:
    notions = []
    for nid, entry in registry.items():
        if not tax.owns(nid, entry):
            continue
        sk, _ = tax.notion_skills(nid, entry.get("label") or "")
        if not sk:
            notions.append({"id": nid, "label": entry.get("label") or nid})
    qs = sorted((q for q in links if not q.skills), key=_sort_q)
    return {
        "notions": sorted(notions, key=lambda n: n["label"]),
        "questions": [_q_out(q, tax) for q in qs[:limit]],
        "questions_total": len(qs),
        "autres": [{"id": o.id, "label": o.label, "chapitre": o.chapitre} for o in tax.active()],
    }


# ─── API ────────────────────────────────────────────────────────────────────


class SkillPatch(BaseModel):
    matiere: str = "math"
    id: str
    label: Optional[str] = Field(default=None, max_length=160)
    statut: Optional[str] = None


class SkillNew(BaseModel):
    matiere: str = "math"
    chapitre: str
    label: str = Field(..., min_length=3, max_length=160)


class MergeBody(BaseModel):
    matiere: str = "math"
    source: str
    target: str


class NotionBody(BaseModel):
    matiere: str = "math"
    notion_id: str
    skills: list[str]


class QuestionBody(BaseModel):
    matiere: str = "math"
    exo_id: str
    key: str
    skills: list[str]


def _slug(text: str) -> str:
    t = re.sub(r"[^a-z0-9]+", "-", normalize(text)).strip("-")
    return t[:40] or "savoir-faire"


def build_savoir_faire_router(json_bac_store, registry_store, edits_store: EditsStore, api_key: str,
                              bank_getter=None) -> APIRouter:
    """``bank_getter(store)`` : banque des questions (question_bank.get_bank par défaut)."""
    import question_bank

    router = APIRouter(prefix="/admin/savoir-faire", tags=["admin-savoir-faire"])
    get_bank = bank_getter or question_bank.get_bank

    def require_key(x_api_key: Optional[str] = Header(default=None)) -> None:
        if not x_api_key or x_api_key != api_key:
            raise HTTPException(401, "Auth S2S requise.")

    def taxonomy(matiere: str) -> Taxonomy:
        return Taxonomy(load_base(matiere), edits_store.for_matiere(matiere))

    def context(matiere: str):
        tax = taxonomy(matiere)
        links = link_questions(get_bank(json_bac_store), tax)
        registry = registry_store.load_shared() or {}
        exos = json_bac_store.load_shared() or []
        return tax, links, registry, exos

    def known(tax: Taxonomy, ids: list[str]) -> list[str]:
        bad = [i for i in ids if i not in tax.skills or tax.resolve(i) != i]
        if bad:
            raise HTTPException(400, f"Savoir-faire inconnus ou fusionnés : {', '.join(bad)}")
        out: list[str] = []
        for i in ids:
            if i not in out:
                out.append(i)
        return out

    @router.get("", dependencies=[Depends(require_key)])
    def get_overview(matiere: str = Query("math")):
        return overview(*context(matiere))

    @router.get("/detail", dependencies=[Depends(require_key)])
    def get_detail(id: str = Query(...), matiere: str = Query("math")):
        tax, links, registry, exos = context(matiere)
        return detail(tax, id, links, registry, exos)

    @router.get("/a-classer", dependencies=[Depends(require_key)])
    def get_a_classer(matiere: str = Query("math")):
        tax, links, registry, _exos = context(matiere)
        return a_classer(tax, links, registry)

    @router.put("/skill", dependencies=[Depends(require_key)])
    def patch_skill(body: SkillPatch):
        tax = taxonomy(body.matiere)
        known(tax, [body.id])
        if body.statut is not None and body.statut not in STATUTS:
            raise HTTPException(400, "statut : propose ou valide.")
        label = (body.label or "").strip()

        def fn(cur: dict) -> None:
            e = cur.setdefault("skills", {}).setdefault(body.id, {})
            if label:
                e["label"] = label
            if body.statut is not None:
                e["statut"] = body.statut

        edits_store.update(body.matiere, fn)
        return {"ok": True}

    @router.post("/skill", dependencies=[Depends(require_key)])
    def new_skill(body: SkillNew):
        tax = taxonomy(body.matiere)
        if body.chapitre not in tax.chapitres:
            raise HTTPException(400, "Chapitre inconnu.")
        prefix = next((s.id.rsplit(".", 1)[0] for s in tax.skills.values() if s.chapitre == body.chapitre),
                      f"{body.matiere}.autre")
        base = f"{prefix}.{_slug(body.label)}"
        sid, n = base, 2
        while sid in tax.skills:
            sid, n = f"{base}-{n}", n + 1

        def fn(cur: dict) -> None:
            cur.setdefault("nouveaux", []).append({"id": sid, "chapitre": body.chapitre, "label": body.label.strip()})

        edits_store.update(body.matiere, fn)
        return {"ok": True, "id": sid}

    @router.post("/merge", dependencies=[Depends(require_key)])
    def merge(body: MergeBody):
        tax = taxonomy(body.matiere)
        known(tax, [body.source, body.target])
        if body.source == body.target:
            raise HTTPException(400, "Un savoir-faire ne peut pas être fusionné dans lui-même.")

        def fn(cur: dict) -> None:
            cur.setdefault("skills", {}).setdefault(body.source, {})["fusionne_dans"] = body.target

        edits_store.update(body.matiere, fn)
        return {"ok": True}

    @router.put("/notion", dependencies=[Depends(require_key)])
    def set_notion(body: NotionBody):
        tax = taxonomy(body.matiere)
        ids = known(tax, body.skills)
        reg = registry_store.load_shared() or {}
        if body.notion_id not in reg and body.notion_id not in tax.base_notions:
            raise HTTPException(404, "Notion inconnue.")

        def fn(cur: dict) -> None:
            cur.setdefault("notions", {})[body.notion_id] = ids

        edits_store.update(body.matiere, fn)
        return {"ok": True, "skills": ids}

    @router.put("/question", dependencies=[Depends(require_key)])
    def set_question(body: QuestionBody):
        tax = taxonomy(body.matiere)
        ids = known(tax, body.skills)
        bank = get_bank(json_bac_store)
        if not any(str(it.exo.get("id")) == body.exo_id and it.key == body.key for it in bank.items):
            raise HTTPException(404, "Question inconnue.")

        def fn(cur: dict) -> None:
            cur.setdefault("questions", {})[question_key(body.exo_id, body.key)] = ids

        edits_store.update(body.matiere, fn)
        return {"ok": True, "skills": ids}

    return router
