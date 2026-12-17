"""Chapitres de physique-chimie sans cours (content/pc_chapitres.py) et leur chargement."""
from __future__ import annotations

import importlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "content"))

import pc_chapitres as pc  # noqa: E402
import load_chapitres_sans_cours as loader  # noqa: E402


def _pc_exercises():
    """(id, filière, chapitre principal, chapitres, texte vérifié) des exercices PC de content/."""
    texts = loader.verified_texts()
    out = []
    for p in sorted((ROOT / "content").glob("*.py")):
        m = importlib.import_module(p.stem)
        for eid, it in getattr(m, "ENONCES", {}).items():
            if "-pc-" in eid:
                f = eid.split("-")[1].upper()
                out.append((eid, f, it["chapitre"], it.get("chapitres", []), texts[eid]))
    return out


def test_ids_uniques_et_prefixes():
    ids = [n["id"] for ns in pc.CHAPITRES.values() for n in ns]
    assert len(ids) == len(set(ids))
    assert all(i.startswith("pc.") for i in ids)
    for ns in pc.CHAPITRES.values():
        for n in ns:
            assert n["label"].strip() and n["keywords"]
            assert all(k == k.lower() for k in n["keywords"])


def test_chaque_exercice_verifie_est_range_sous_une_notion_de_son_chapitre():
    exos = _pc_exercises()
    assert len(exos) >= 40
    manque, sans = [], []
    for eid, f, ch, chs, text in exos:
        for c in [ch, *chs]:
            if c not in pc.CHAPITRES:
                manque.append((eid, c))
        if ch in pc.CHAPITRES and not pc.detect(text, pc.notions_of(ch, f)):
            sans.append(eid)
    assert not manque, f"chapitres absents de content/pc_chapitres.py : {manque}"
    assert not sans, f"exercices sans notion dans leur chapitre principal : {sans}"


def test_ph_mot_entier():
    n = pc.notions_of("Acides et bases")
    assert "pc.acide-base.ph" in pc.detect("Le pH vaut 3.", n)
    assert "pc.acide-base.ph" not in pc.detect("Le photon et le graphe.", n)


def _fake():
    data = [
        {"id": "bac-c-2015-sc-pc-ex2", "filiere_id": "C", "matiere_id": "pc", "chapitre": "Acides et bases",
         "chapitres": ["Acides et bases"], "notion_ids": ["pc.vieux-tag"]},
        {"id": "pc-non-verifie", "filiere_id": "D", "matiere_id": "pc", "chapitre": "Acides et bases",
         "notion_ids": ["x"]},
        {"id": "bac-c-2015-sc-pc-ex4", "filiere_id": "C", "matiere_id": "pc", "chapitre": "Ondes mécaniques"},
    ]
    return data


def test_plan_registre_listes_et_notions():
    data, registry = _fake(), {}
    from admin_chapters import chapter_key
    pubs = {chapter_key("C", "pc", "Ondes mécaniques"): {"notion_ids": ["pc.choisi-par-admin"]}}
    p = loader.plan(data, registry, pubs, [pc], loader.verified_texts())
    assert len(p["reg_new"]) == sum(len(v) for v in pc.CHAPITRES.values())
    lists = {(f, ch) for f, m, ch, ids in p["lists"]}
    # Acides et bases : C et D ont des exercices ; Ondes (C) : liste de l'admin gardée.
    assert ("C", "Acides et bases") in lists and ("D", "Acides et bases") in lists
    assert ("C", "Ondes mécaniques") not in lists
    e = data[0]
    assert e["notion_ids"][0] == "pc.vieux-tag" and "pc.acide-base.pka" in e["notion_ids"]
    assert data[1]["notion_ids"] == ["x"]  # non vérifié : pas touché
    # Deuxième passage : plus rien à faire.
    pubs2 = {chapter_key(f, m, ch): {"notion_ids": ids} for f, m, ch, ids in p["lists"]}
    pubs2.update(pubs)
    p2 = loader.plan(data, registry, pubs2, [pc], loader.verified_texts())
    assert not p2["reg_new"] and not p2["reg_upd"] and not p2["lists"] and not p2["tagged"]


def test_chargement_puis_publication_de_bout_en_bout(tmp_path):
    texts_mod = importlib.import_module("pc_corriges_bacup")
    eid = "bac-c-2015-sc-pc-ex2"
    e = {"id": eid, "filiere_id": "C", "matiere_id": "pc", "annee": 2015, "session": "SC",
         "exercice_numero": 2, "chapitre": "Acides et bases", "chapitres": ["Acides et bases"],
         "ennonce_complet": texts_mod.ENONCES[eid]["enonce"],
         "correction": texts_mod.CORRECTIONS[eid]["correction"], "validated_by_admin": False}
    (tmp_path / "json_bac.json").write_text(json.dumps([e]), encoding="utf-8")
    for name, val in (("notions_registry.json", {}), ("publications.json", {}), ("cours.json", {})):
        (tmp_path / name).write_text(json.dumps(val), encoding="utf-8")
    js = str(tmp_path / "json_bac.json")
    for script in ("load_chapitres_sans_cours.py", "validate_and_publish.py"):
        args = [sys.executable, str(ROOT / "scripts" / script), "--json", js, "--apply"]
        if script == "validate_and_publish.py":
            args += ["--filiere", "C", "--matiere", "pc"]
        r = subprocess.run(args, capture_output=True, text=True, cwd=ROOT)
        assert r.returncode == 0, r.stdout + r.stderr
    data = json.loads((tmp_path / "json_bac.json").read_text(encoding="utf-8"))
    assert data[0]["validated_by_admin"] is True
    assert "pc.acide-base.pka" in data[0]["notion_ids"]
    pubs = json.loads((tmp_path / "publications.json").read_text(encoding="utf-8"))
    pub = next(v for v in pubs.values() if v["chapitre"] == "Acides et bases")
    assert pub["status"] == "published" and "pc.acide-base.ph" in pub["notion_ids"]
