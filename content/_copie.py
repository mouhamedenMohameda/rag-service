"""Corrigés rédigés « copie de bac » (content/corriges_copie/<id>.md).

Un module de corrections appelle ``appliquer(CORRECTIONS)`` en dernier : pour
chaque exercice qui a un fichier dans corriges_copie/, la correction rédigée
remplace la correction courte, et l'ancienne est gardée dans ``anciens``.
Mêmes résultats, même numérotation : seule la rédaction change (méthode,
théorème cité, étapes, conclusion). Vérification :
``python essais/verifier_essai.py``.

load_corrections.py remplace en base une correction qui est EXACTEMENT une de
ces anciennes versions (jamais une correction retouchée par l'admin).
"""
from __future__ import annotations

from pathlib import Path

DOSSIER = Path(__file__).resolve().parent / "corriges_copie"


def appliquer(corrections: dict[str, dict]) -> dict[str, dict]:
    for eid, item in corrections.items():
        f = DOSSIER / f"{eid}.md"
        if not f.exists():
            continue
        nouveau = f.read_text(encoding="utf-8").strip() + "\n"
        ancien = item.get("correction") or ""
        if ancien.strip() == nouveau.strip():
            continue
        if ancien.strip():
            item["anciens"] = [*item.get("anciens", []), ancien]
        item["correction"] = nouveau
    return corrections
