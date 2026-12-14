"""Parcourir les annales de maths : série → année → session → exercices.

Gratuit, sans IA. Même règle que le reste du catalogue élève (« ne jamais
mentir ») : l'énoncé et la correction ne sont renvoyés que pour un exercice
VALIDÉ dont un chapitre est PUBLIÉ pour sa série. Les autres exercices sont
listés (numéro, chapitre) avec ``available: false`` : l'élève voit que
l'exercice existe et qu'il est « en cours de vérification ».

Seules les maths sont listées (les quelques exercices de PC / SVT mêlés aux
annales sont laissés de côté), et jamais les squelettes (énoncé à remplir).
"""
from __future__ import annotations

from typing import Any, Callable, Optional

from figures import with_figures

SESSIONS = ("normale", "complementaire")


def session_key(s: Any) -> str:
    """« Complémentaire », « complementaire », « Session compl. » → complementaire."""
    return "complementaire" if "compl" in str(s or "").lower() else "normale"


def _annee(e: dict) -> Optional[int]:
    try:
        y = int(e.get("annee"))
    except (TypeError, ValueError):
        return None
    return y if 1990 <= y <= 2100 else None


def _num_key(e: dict) -> tuple:
    n = e.get("exercice_numero")
    try:
        return (0, int(n), "")
    except (TypeError, ValueError):
        return (1, 0, str(n or ""))


def _in_scope(e: dict, filiere: str) -> bool:
    return (
        e.get("filiere_id") == filiere
        and (e.get("matiere_id") or "") == "math"
        and not e.get("is_skeleton")
        and _annee(e) is not None
    )


def _published_chapter(
    e: dict, chapters_of: Callable[[dict], set[str]], is_published: Callable[[str, str, str], bool],
) -> Optional[str]:
    main = (e.get("chapitre") or "").strip()
    chs = sorted(chapters_of(e), key=lambda c: (c != main, c))
    return next((c for c in chs if is_published(e.get("filiere_id") or "", "math", c)), None)


def _row(
    e: dict, chapters_of: Callable[[dict], set[str]], is_published: Callable[[str, str, str], bool],
    with_text: bool,
) -> dict[str, Any]:
    pub = _published_chapter(e, chapters_of, is_published)
    available = bool(e.get("validated_by_admin")) and pub is not None
    main = (e.get("chapitre") or "").strip()
    row: dict[str, Any] = {
        "id": e.get("id"),
        "exercice_numero": e.get("exercice_numero"),
        "chapitre": pub or main or next(iter(sorted(chapters_of(e))), None),
        "available": available,
    }
    if available:
        corr = (e.get("correction") or "").strip()
        row["has_correction"] = bool(corr)
        if with_text:
            row["enonce"] = with_figures(e.get("ennonce_complet") or "", e.get("figures_enonce"))
            row["correction"] = (
                with_figures(e.get("correction") or "", e.get("figures_correction")) if corr else None
            )
            row["correction_officielle"] = e.get("correction_officielle") is not False
    return row


def index(
    data: list[dict],
    filiere: str,
    *,
    chapters_of: Callable[[dict], set[str]],
    is_published: Callable[[str, str, str], bool],
) -> dict[str, Any]:
    """Les années d'une série, la plus récente d'abord, avec le nombre
    d'exercices (et d'exercices ouverts) par session. Aucun texte."""
    years: dict[int, dict[str, dict[str, int]]] = {}
    for e in data:
        if not _in_scope(e, filiere):
            continue
        y = _annee(e)
        s = session_key(e.get("session"))
        cell = years.setdefault(y, {}).setdefault(s, {"total": 0, "available": 0})
        cell["total"] += 1
        if e.get("validated_by_admin") and _published_chapter(e, chapters_of, is_published):
            cell["available"] += 1
    return {
        "filiere_id": filiere,
        "years": [
            {
                "annee": y,
                "sessions": [
                    {"session": s, **years[y][s]} for s in SESSIONS if s in years[y]
                ],
            }
            for y in sorted(years, reverse=True)
        ],
    }


def year(
    data: list[dict],
    filiere: str,
    annee: int,
    *,
    chapters_of: Callable[[dict], set[str]],
    is_published: Callable[[str, str, str], bool],
) -> dict[str, Any]:
    """Les exercices de maths d'une année, par session puis par numéro, avec
    l'énoncé et la correction des exercices ouverts."""
    by_session: dict[str, list[dict]] = {}
    for e in data:
        if _in_scope(e, filiere) and _annee(e) == annee:
            by_session.setdefault(session_key(e.get("session")), []).append(e)
    return {
        "filiere_id": filiere,
        "annee": annee,
        "sessions": [
            {
                "session": s,
                "exercises": [
                    _row(e, chapters_of, is_published, with_text=True)
                    for e in sorted(by_session[s], key=_num_key)
                ],
            }
            for s in SESSIONS
            if s in by_session
        ],
    }
