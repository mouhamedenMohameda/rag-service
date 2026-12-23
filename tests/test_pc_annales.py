"""Exercices de PC corrigés en brouillon (content/pc_annales.py, content/pc_corriges/)."""
from __future__ import annotations

import importlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "content"), str(ROOT / "scripts")]

import pc_annales as pa  # noqa: E402
import pc_sujets  # noqa: E402


def test_aucun_doublon_avec_les_autres_modules():
    for p in sorted((ROOT / "content").glob("pc_*.py")):
        if p.stem != "pc_annales":
            assert not set(pa.ENONCES) & set(getattr(importlib.import_module(p.stem), "ENONCES", {})), p.stem
    assert not set(pa.ENONCES) & pc_sujets.content_ids()


def test_chaque_exercice_a_correction_note_et_figures():
    assert len(pa.ENONCES) >= 43
    for eid, it in pa.ENONCES.items():
        assert len(pa.CORRECTIONS[eid]["correction"]) > 200, eid
        assert it["note"].startswith("Corrigé BacUp, non officiel.") and it["note"].endswith("."), eid
        assert "[?]" not in it["enonce"], eid
    noms = [f["fichier"] for f in pa.FIGURES]
    assert len(noms) == len(set(noms))
    assert not [l for it in pa.ENONCES.values() for l in re.findall(r"!\[(.*)\]\(", it["enonce"]) if re.search(r"[$\[\]]", l)]
    for f in pa.FIGURES:
        assert pa.ENONCES[f["id"]]["enonce"].count(f["fichier"]) == 1, f["fichier"]
        x0, y0, x1, y1 = f["zone"]
        assert x0 < x1 and y0 < y1, f["fichier"]


def test_toutes_les_questions_ont_une_reponse():
    num = re.compile(r"(?m)^\*\*(\d+(?:\.\d+)*)\.")
    for eid, it in pa.ENONCES.items():
        rep = num.findall(pa.CORRECTIONS[eid]["correction"])
        q = num.findall(it["enonce"])
        assert q and len(q) == len(set(q)), eid
        # « 2. On étudie… » suivi de 2.1, 2.2 : répondre aux sous-questions suffit.
        assert all(n in rep or any(r.startswith(n + ".") for r in rep) for n in q), eid
        assert rep == [n for n in q if n in rep], eid


def test_enonces_gardent_les_mots_du_sujet_verifie():
    mots = lambda t: re.findall(r"[^\W\d_]{4,}", t.lower())  # noqa: E731
    for eid, it in pa.ENONCES.items():
        manque = set(mots(pa.BRUTS[eid])) - set(mots(it["enonce"]))
        assert manque <= {"tableau"}, (eid, manque)


def _charger(base: Path) -> dict:
    env = {**os.environ, "RAG_JSON_BAC": str(base)}
    for args in (["seed_content_skeletons.py"], ["load_enonces.py", "pc_annales"], ["load_corrections.py", "pc_annales"]):
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / args[0]), *args[1:], "--apply"],
                           cwd=ROOT, env=env, capture_output=True, text=True)
        assert r.returncode == 0 and "✗" not in r.stdout, r.stdout + r.stderr
    return {e["id"]: e for e in json.loads(base.read_text(encoding="utf-8"))}


def test_brouillons_jamais_publies_d_office(tmp_path):
    base = tmp_path / "json_bac.json"
    base.write_text("[]", encoding="utf-8")
    un = _charger(base)
    for eid, it in pa.ENONCES.items():
        assert un[eid]["ennonce_complet"].strip() == it["enonce"].strip(), eid
        assert un[eid]["correction"].strip() == pa.CORRECTIONS[eid]["correction"].strip(), eid
        assert un[eid]["validated_by_admin"] is False, eid
    assert _charger(base) == un
    for serie in "CD":
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "validate_and_publish.py"), "--filiere", serie,
                            "--matiere", "pc", "--apply", "--json", str(base)], cwd=ROOT, capture_output=True, text=True)
        assert r.returncode == 0, r.stderr
    apres = {e["id"]: e for e in json.loads(base.read_text(encoding="utf-8"))}
    assert not any(apres[eid].get("validated_by_admin") for eid in pa.ENONCES)


def test_banque_ne_sert_pas_les_brouillons():
    import question_bank as qb
    assert pa.BROUILLON
    assert not set(pa.ENONCES) & {e["id"] for e in qb.load_content_exercises()}
