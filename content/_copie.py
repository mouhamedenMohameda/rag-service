"""Corrigés rédigés « copie de bac » (content/corriges_copie/<id>.md).

Un module de corrections appelle ``appliquer(CORRECTIONS)`` en dernier : pour
chaque exercice qui a un fichier dans corriges_copie/, la correction rédigée
remplace la correction courte, et l'ancienne est gardée dans ``anciens``.
Mêmes résultats, même numérotation : seule la rédaction change (méthode,
théorème cité, étapes, conclusion). Vérification :
``python essais/verifier_essai.py``.

load_corrections.py remplace en base une correction qui est EXACTEMENT une de
ces anciennes versions (jamais une correction retouchée par l'admin).

brouillons_a_remplacer.json : brouillons de C 2010-2014 dont le texte en base
ne venait d'aucune version de content/ ; l'admin a choisi le 17/12/2026 de les
remplacer. Chacun est repéré par l'empreinte (sha256, 12 caractères) du texte
relevé ce jour-là : si le texte en base a changé depuis, il n'est pas touché.
"""
from __future__ import annotations

import json
from pathlib import Path

DOSSIER = Path(__file__).resolve().parent / "corriges_copie"
BROUILLONS = DOSSIER / "brouillons_a_remplacer.json"


def appliquer(corrections: dict[str, dict]) -> dict[str, dict]:
    empreintes = json.loads(BROUILLONS.read_text(encoding="utf-8")) if BROUILLONS.exists() else {}
    for eid, item in corrections.items():
        if eid in empreintes:
            item["anciens_sha"] = [empreintes[eid]]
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
