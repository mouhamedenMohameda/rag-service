"""Recherche élève par question écrite (V1) — sans appel IA, gratuite.

Exemple : « exercice nombres complexes bac C 2019 » →
  - filtres lus dans la question : série C, année 2019, matière, session ;
  - chapitre(s) reconnus par leur nom (et par les notions du registre) ;
  - classement : chapitre reconnu > notion reconnue > similarité du texte.

Règle « ne jamais mentir » (identique au reste du catalogue) :
  - seuls les exercices VALIDÉS d'un chapitre PUBLIÉ pour leur série sont cités,
    avec leur source (série, année, session, numéro, matière, fichier) ;
  - les autres exercices qui correspondent ne sont jamais cités : on renvoie
    seulement leur nombre, par chapitre (« en cours de vérification »).

Chaque recherche est ajoutée à ``search_log.jsonl`` (statistiques V3 : quels
chapitres sont demandés, quelles recherches ne trouvent rien).
"""
from __future__ import annotations

from figures import with_figures

import json
import re
import threading
import unicodedata
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from typing import Any, Callable, Optional

import chapter_lexicon
import scan_match

_STOP = set("""
les des une un le la et en du de dans pour par que qui sur au aux est sont on
avec cette ces ce cet pas plus ou exercice exercices exo exos bac sujet sujets
annale annales serie series session sessions question questions sur type cours
corrige corriges correction corrections donne donner moi veux cherche trouve
math maths mathematiques mathematique physique chimie svt normale complementaire
""".split())

# Synonymes courants des élèves → mot présent dans un nom de chapitre.
_SYN = {
    "log": "logarithmes", "ln": "logarithmes", "logarithme": "logarithmes",
    "exp": "exponentielles", "exponentielle": "exponentielles",
    "suite": "suites", "proba": "probabilites", "probabilite": "probabilites",
    "integrale": "integration", "integrales": "integration", "primitive": "primitives",
    "similitude": "similitudes", "limite": "limites", "continuite": "continuite",
    "equadiff": "differentielles", "differentielle": "differentielles",
    "genetique": "genetique", "neuro": "neurophysiologie", "immuno": "immunologie",
    "acide": "acides", "base": "bases", "ester": "esterification",
    "rlc": "rlc", "nucleaire": "nucleaire", "radioactivite": "radioactivite",
    "satellite": "satellites", "onde": "ondes", "oscillation": "oscillations",
}

_MATIERE_WORDS = {
    "math": "math", "maths": "math", "mathematiques": "math", "mathematique": "math",
    "physique": "pc", "chimie": "pc", "pc": "pc", "svt": "svt", "biologie": "svt",
}

FILIERES = ("C", "D")


def _ascii(t: str) -> str:
    return unicodedata.normalize("NFKD", t or "").encode("ascii", "ignore").decode().lower()


def _words(t: str) -> list[str]:
    return re.findall(r"[a-z0-9]+", _ascii(t))


def _content(t: str) -> list[str]:
    out = []
    for w in _words(t):
        w = _SYN.get(w, w)
        if len(w) >= 3 and w not in _STOP and not w.isdigit():
            out.append(w)
    return out


def _hit(qw: str, words: set[str]) -> bool:
    """Mot de la question présent (égalité ou même racine de 5 lettres)."""
    if qw in words:
        return True
    if len(qw) >= 5:
        return any(len(w) >= 5 and w[:5] == qw[:5] for w in words)
    return False


def parse_query(q: str) -> dict[str, Any]:
    w = _words(q)
    text = " ".join(w)
    filiere = None
    m = re.search(r"\b(?:bac|serie|series|filiere)\s+([cd])\b", text) or re.search(r"\b([cd])\b", text)
    if m:
        filiere = m.group(1).upper()
    annees = [int(y) for y in re.findall(r"\b(20[0-2]\d)\b", text)]
    matiere = next((_MATIERE_WORDS[x] for x in w if x in _MATIERE_WORDS), None)
    session = None
    if "complementaire" in w or "rattrapage" in w:
        session = "Complémentaire"
    elif "normale" in w:
        session = "Normale"
    return {"filiere": filiere, "annees": annees, "matiere": matiere, "session": session,
            "words": _content(q)}


class SearchLog:
    def __init__(self, path: Path):
        self.path = path
        self._lock = threading.Lock()

    def add(self, entry: dict) -> None:
        entry = {"ts": datetime.now().isoformat(timespec="seconds"), **entry}
        try:
            with self._lock, self.path.open("a", encoding="utf-8") as f:
                f.write(json.dumps(entry, ensure_ascii=False) + "\n")
        except OSError:
            pass  # la recherche ne doit jamais échouer à cause du journal


def search(
    data: list[dict],
    index: "scan_match.ExerciseIndex",
    query: str,
    *,
    default_filiere: Optional[str],
    is_published: Callable[[str, str, str], bool],
    chapters_of: Callable[[dict], set[str]],
    canon_matiere: Callable[[str], str],
    registry: dict,
    limit: int = 10,
    extra_index: Optional["scan_match.ExerciseIndex"] = None,
) -> dict[str, Any]:
    p = parse_query(query)
    filiere = p["filiere"] or default_filiere
    # Vocabulaire de maths (pgcd, urne, y'', produit scalaire…) : la question parle
    # de maths, on ne cherche pas dans la PC ni la SVT (« produit » ≠ « Produit ionique »).
    lex = chapter_lexicon.score_math(query)
    if lex and not p["matiere"]:
        p["matiere"] = "math"
    qwords = p["words"]

    def in_scope(e: dict) -> bool:
        if e.get("is_skeleton"):
            return False
        if filiere and e.get("filiere_id") != filiere:
            return False
        if p["matiere"] and canon_matiere(e.get("matiere_id") or "") != p["matiere"]:
            return False
        if p["annees"]:
            try:
                if int(e.get("annee") or 0) not in p["annees"]:
                    return False
            except (TypeError, ValueError):
                return False
        if p["session"] and (e.get("session") or "") != p["session"]:
            return False
        return True

    scope = [e for e in data if in_scope(e)]

    # 1. Chapitres reconnus par leur nom
    chap_names = {c for e in scope for c in chapters_of(e)}
    chap_score: dict[str, float] = {}
    for c in chap_names:
        cw = set(_content(c))
        if not cw or not qwords:
            continue
        hits = sum(1 for w in qwords if _hit(w, cw))
        if hits:
            chap_score[c] = hits / len(qwords)

    tot = sum(lex.values())
    for c, v in lex.items():
        if c is not None and c in chap_names:
            chap_score[c] = max(chap_score.get(c, 0.0), v / tot)

    # 2. Notions reconnues (label + alias du registre)
    def notion_hit(e: dict) -> float:
        best = 0.0
        for nid in e.get("notion_ids") or []:
            reg = registry.get(nid) or {}
            nw = set(_content(" ".join([reg.get("label") or ""] + list(reg.get("keywords") or []))))
            if nw and qwords:
                best = max(best, sum(1 for w in qwords if _hit(w, nw)) / len(qwords))
        return best

    # 3. Similarité du texte (TF-IDF existant)
    sim = {id(e): s for s, e in index.search(query, filiere=filiere, k=200)}
    if extra_index is not None:  # SVT vérifiée : absente de l'index de json_bac.json
        sim.update({id(e): s for s, e in extra_index.search(query, filiere=filiere, k=200)})

    scored = []
    for e in scope:
        cs = max((chap_score.get(c, 0.0) for c in chapters_of(e)), default=0.0)
        s = 1.0 * cs + 0.5 * notion_hit(e) + sim.get(id(e), 0.0)
        no_topic = not qwords  # « bac D 2019 » : uniquement des filtres
        if s >= 0.25 or (no_topic and (p["annees"] or p["matiere"])):
            scored.append((s, e))
    # Chapitre clairement demandé (« équation différentielle ») : on ne cite que ses
    # exercices, pas des exercices d'autres chapitres qui partagent quelques mots.
    top = max(chap_score.values(), default=0.0)
    if top >= 0.5:
        wanted = {c for c, v in chap_score.items() if v >= top - 1e-9}
        inside = [(s, e) for s, e in scored if chapters_of(e) & wanted]
        if inside:
            scored = inside
    scored.sort(key=lambda x: (-x[0], -int(x[1].get("annee") or 0)))

    results, pending = [], defaultdict(int)
    for s, e in scored:
        m = canon_matiere(e.get("matiere_id") or "")
        chs = sorted(chapters_of(e))
        # le chapitre demandé d'abord : un exo « Intégration + Suites » cherché pour ses suites
        chs.sort(key=lambda c: -chap_score.get(c, 0.0))
        pub_ch = next((c for c in chs if is_published(e.get("filiere_id") or "", m, c)), None)
        if e.get("validated_by_admin") and pub_ch:
            if len(results) < limit:
                results.append({
                    "id": e.get("id"),
                    "filiere_id": e.get("filiere_id"),
                    "matiere_id": m,
                    "annee": e.get("annee"),
                    "session": e.get("session"),
                    "exercice_numero": e.get("exercice_numero"),
                    "chapitre": pub_ch,
                    "score": round(s, 3),
                    "source": f"Bac {e.get('filiere_id')} {e.get('annee')} · session "
                              f"{(e.get('session') or '').lower()} · Exercice {e.get('exercice_numero')}",
                    "fichier": e.get("fichier"),
                    # SVT : l'énoncé (transcription) ne sert qu'à reconnaître, jamais montré.
                    "enonce": "" if m == "svt" else with_figures(e.get("ennonce_complet") or "", e.get("figures_enonce")),
                    "correction": with_figures(e.get("correction") or "", e.get("figures_correction"))
                    if (e.get("correction") or "").strip() else None,
                    "correction_officielle": e.get("correction_officielle") is not False,
                })
        else:
            pending[(e.get("filiere_id"), m, chs[0] if chs else None)] += 1

    return {
        "query": query,
        "filters": {k: p[k] for k in ("annees", "matiere", "session")} | {"filiere": filiere},
        "chapters_detected": sorted(chap_score, key=lambda c: -chap_score[c])[:3],
        "results": results,
        "pending": [
            {"filiere_id": f, "matiere_id": m, "chapitre": c, "count": n}
            for (f, m, c), n in sorted(pending.items(), key=lambda x: -x[1])
        ],
        "pending_total": sum(pending.values()),
    }
