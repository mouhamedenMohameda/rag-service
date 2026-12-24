"""Un énoncé de SVT chargé quand ses figures étaient en JPG est mis à jour en
WebP et reçoit sa correction (refusé par deploy_content.sh le 24/12/2026).

Lancer depuis rag-service/ :  python -m pytest -q tests/test_svt_anciennes_figures.py
"""
from __future__ import annotations

import importlib
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "content"))

MODULES = ["svt_neuro", "svt_reproduction", "svt_genetique", "svt_immuno"]
REFUSES = {"bac-c-2012-sn-svt-ex2", "bac-c-2013-sn-svt-ex2", "bac-c-2014-sn-svt-ex2", "bac-c-2014-sn-svt-ex1"}


def _charger(base: Path, module: str) -> dict:
    env = {**os.environ, "RAG_JSON_BAC": str(base)}
    for s in ("load_enonces.py", "load_corrections.py"):
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / s), module, "--apply"],
                           cwd=ROOT, env=env, capture_output=True, text=True)
        assert r.returncode == 0 and "✗" not in r.stdout, r.stdout + r.stderr
    return {e["id"]: e for e in json.loads(base.read_text(encoding="utf-8"))}


def test_ancien_enonce_jpg_remplace(tmp_path):
    vus = set()
    for nom in MODULES:
        m = importlib.import_module(nom)
        # État du serveur : énoncé d'avant le 23/12 (JPG), chargé sans repère
        # « enonce_source » ; le premier exercice a été retouché par l'admin.
        rows = []
        for eid, it in m.ENONCES.items():
            rows.append({"id": eid, "matiere_id": "svt", "chapitre": it["chapitre"],
                         "chapitres": [it["chapitre"], *it.get("chapitres", [])],
                         "ennonce_complet": it["enonce"].replace(".webp)", ".jpg)"),
                         "note_admin": it.get("note", ""), "correction": "", "is_skeleton": False,
                         "validated_by_admin": False})
        retouche = dict(rows[0], enonce_source=nom, ennonce_complet=rows[0]["ennonce_complet"] + "\nRetouche.")
        rows[0] = retouche
        base = tmp_path / f"{nom}.json"
        base.write_text(json.dumps(rows, ensure_ascii=False), encoding="utf-8")
        apres = _charger(base, nom)
        assert apres[retouche["id"]]["ennonce_complet"] == retouche["ennonce_complet"]
        for eid, it in list(m.ENONCES.items())[1:]:
            assert apres[eid]["ennonce_complet"].strip() == it["enonce"].strip(), eid
            if eid in m.CORRECTIONS:
                assert apres[eid]["correction"].strip() == m.CORRECTIONS[eid]["correction"].strip(), eid
            vus.add(eid)
        if retouche["id"] in REFUSES:  # premier du module : revérifié sans retouche
            rows[0] = dict(retouche, ennonce_complet=m.ENONCES[retouche["id"]]["enonce"].replace(".webp)", ".jpg)"))
            rows[0].pop("enonce_source")
            base.write_text(json.dumps(rows, ensure_ascii=False), encoding="utf-8")
            assert _charger(base, nom)[retouche["id"]]["correction"].strip()
            vus.add(retouche["id"])
    assert REFUSES <= vus
