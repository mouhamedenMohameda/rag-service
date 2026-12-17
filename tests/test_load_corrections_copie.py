"""Remplacement des anciens corrigés par les corrigés rédigés (content/_copie.py).

scripts/load_corrections.py ne remplace une correction déjà en base, sans
--force-corrections, que si elle est EXACTEMENT une version listée dans
``anciens`` : une correction retouchée par l'admin n'est jamais écrasée.

Lancer depuis rag-service/ :  python -m pytest tests/test_load_corrections_copie.py -q
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "content"))

from _copie import appliquer  # noqa: E402

ENONCE = "Résoudre dans R l'équation x + 1 = 3."
ANCIENNE = "x = 2."
NOUVELLE = "**Résolution.** On retranche 1 aux deux membres : x = 3 - 1.\n\nConclusion : x = 2."

import hashlib  # noqa: E402

INCONNU = "Ancien brouillon venu d'ailleurs."
SHA = hashlib.sha256(INCONNU.encode()).hexdigest()[:12]

MODULE = f'''
CORRECTIONS = {{
    eid: {{"enonce": {ENONCE!r}, "correction": {NOUVELLE!r}, "note": "", "anciens": [{ANCIENNE!r}]}}
    for eid in ("auto", "brouillon", "retouche", "retouche_valide", "manuel", "vide")
}}
for eid in ("empreinte", "empreinte_changee"):
    CORRECTIONS[eid] = {{"enonce": {ENONCE!r}, "correction": {NOUVELLE!r}, "note": "", "anciens_sha": [{SHA!r}]}}
'''


def _exo(eid, correction, **extra):
    return {"id": eid, "ennonce_complet": ENONCE, "correction": correction,
            "validated_by_admin": False, **extra}


def test_charge_corriges_rediges(tmp_path):
    (tmp_path / "mod_essai_copie.py").write_text(MODULE, encoding="utf-8")
    base = tmp_path / "json_bac.json"
    base.write_text(json.dumps([
        _exo("auto", ANCIENNE, validated_by_admin=True, validated_auto="contenu vérifié (content/) — x"),
        _exo("brouillon", ANCIENNE),
        _exo("retouche", ANCIENNE + " Retouche de l'admin."),
        _exo("retouche_valide", ANCIENNE + " Retouche.", validated_by_admin=True),
        _exo("manuel", ANCIENNE, validated_by_admin=True),
        _exo("vide", ""),
        _exo("empreinte", INCONNU),
        _exo("empreinte_changee", INCONNU + " Modifié depuis."),
    ], ensure_ascii=False), encoding="utf-8")
    env = {**os.environ, "RAG_JSON_BAC": str(base),
           "PYTHONPATH": os.pathsep.join([str(tmp_path), os.environ.get("PYTHONPATH", "")])}
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "load_corrections.py"),
                        "mod_essai_copie", "--apply", "--skip-check"],
                       cwd=ROOT, env=env, capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    out = {e["id"]: e for e in json.loads(base.read_text(encoding="utf-8"))}

    # Validé automatiquement sur l'ancienne version : remplacé, reste publié.
    assert out["auto"]["correction"].strip() == NOUVELLE
    assert out["auto"]["validated_by_admin"] is True
    assert "rédigée" in out["auto"]["validated_auto"]
    # Brouillon avec l'ancienne version : remplacé, reste en brouillon.
    assert out["brouillon"]["correction"].strip() == NOUVELLE
    assert out["brouillon"]["validated_by_admin"] is False
    # Validé à la main sur l'ancienne version exacte : remplacé, reste publié.
    assert out["manuel"]["correction"].strip() == NOUVELLE
    assert out["manuel"]["validated_by_admin"] is True
    assert "rédigée" in out["manuel"]["correction_remplacee"]
    # Retouché par l'admin, validé ou non : jamais touché.
    assert out["retouche"]["correction"] == ANCIENNE + " Retouche de l'admin."
    assert out["retouche_valide"]["correction"] == ANCIENNE + " Retouche."
    assert out["retouche_valide"]["validated_by_admin"] is True
    # Pas encore de correction : écrite comme avant.
    assert out["vide"]["correction"].strip() == NOUVELLE
    # Brouillon repéré par l'empreinte du texte relevé en base : remplacé ;
    # texte modifié depuis le relevé : pas touché.
    assert out["empreinte"]["correction"].strip() == NOUVELLE
    assert out["empreinte_changee"]["correction"] == INCONNU + " Modifié depuis."
    assert r.stdout.count("\n  + ") == 5


def test_appliquer_garde_l_ancienne(tmp_path, monkeypatch):
    import _copie
    (tmp_path / "x1.md").write_text(NOUVELLE + "\n", encoding="utf-8")
    monkeypatch.setattr(_copie, "DOSSIER", tmp_path)
    c = {"x1": {"enonce": ENONCE, "correction": ANCIENNE}, "x2": {"enonce": ENONCE, "correction": ANCIENNE}}
    appliquer(c)
    assert c["x1"]["correction"] == NOUVELLE + "\n" and c["x1"]["anciens"] == [ANCIENNE]
    assert c["x2"] == {"enonce": ENONCE, "correction": ANCIENNE}
    appliquer(c)  # une seconde fois : rien ne change
    assert c["x1"]["anciens"] == [ANCIENNE]
