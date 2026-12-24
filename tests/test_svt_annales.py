"""Exercices de SVT corrigés (content/svt_annales.py, content/svt_exercices/)."""
from __future__ import annotations

import importlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "content"))
sys.path.insert(0, str(ROOT / "scripts"))

import svt_annales as sa  # noqa: E402
import svt_chapitres as sc  # noqa: E402
import svt_sujets  # noqa: E402


def test_aucun_doublon_avec_les_autres_modules():
    pris = {}
    for p in sorted((ROOT / "content").glob("svt_*.py")):
        if p.stem != "svt_annales":
            for eid in getattr(importlib.import_module(p.stem), "ENONCES", {}):
                pris[eid] = p.stem
    assert pris
    assert not set(sa.ENONCES) & set(pris)
    assert not set(sa.ENONCES) & set(sa.DEJA_CORRIGES), "déjà corrigé sous un autre id"
    assert set(sa.DEJA_CORRIGES.values()) <= set(pris)


def test_chaque_exercice_a_correction_note_et_figures():
    assert len(sa.ENONCES) >= 65
    for eid, it in sa.ENONCES.items():
        assert len(sa.CORRECTIONS[eid]["correction"]) > 200, eid
        assert it["note"].endswith("."), eid
        assert "ministère" in it["note"] or "non officiel" in it["note"], eid
        assert "@" not in sa.CORRECTIONS[eid]["correction"], eid
    for f in sa.FIGURES:
        assert sa.ENONCES[f["id"]]["enonce"].count(f["fichier"]) == 1, f["fichier"]
        x0, y0, x1, y1 = f["zone"]
        assert x0 < x1 and y0 < y1, f["fichier"]


def test_toutes_les_questions_ont_une_reponse():
    """Chaque numéro en gras de l'énoncé se retrouve dans la correction."""
    num = re.compile(r"(?m)^\*\*(\d+(?:\.\d+)?)\.")
    for eid, it in sa.ENONCES.items():
        assert num.findall(it["enonce"]) == list(dict.fromkeys(num.findall(it["enonce"]))) or "**A.**" in it["enonce"] \
            or "**B.**" in it["enonce"] or "**I.**" in it["enonce"], eid
        rep = num.findall(sa.CORRECTIONS[eid]["correction"])
        # « 4. On injecte… » suivi de 4.1, 4.2 : répondre aux sous-questions suffit.
        assert all(n in rep or any(r.startswith(n + ".") for r in rep) for n in num.findall(it["enonce"])), eid


def test_tableau_garde_les_cases_vides():
    md = sa._tableau("Tableau : Stimulation ; S1 ; ; ; S2 / Osc ; O1 ; O3 ; O4 ; O2 ; O3 ; O4")
    assert md.splitlines()[0] == "| Stimulation | S1 |  |  | S2 |  |  |"
    assert sa._tableau("Tableau : ; A ; B / x ; 1 ; 2").splitlines()[0] == "|  | A | B |"


def test_enonces_gardent_les_mots_du_sujet_verifie():
    """La mise en forme ne perd aucun mot de la transcription (hors barème et consigne de partie)."""
    mots = lambda t: re.findall(r"[^\W\d_]{4,}", t.lower())  # noqa: E731
    for eid, it in sa.ENONCES.items():
        texte = set(mots(it["enonce"]))
        brut = "\n".join(l for l in sa.BRUTS[eid].splitlines() if not sa._LEGENDE.match(l.strip()))
        manque = {m for m in mots(brut) if m not in texte}
        assert manque <= {"tableau", "points", "point", "maîtrise", "maitrise", "connaissances", "compétences",
                          "méthodologiques", "exploitation", "documents"}, (eid, manque)


def test_chapitres_et_notions():
    assert set(sc.CHAPITRES) == set(svt_sujets.CHAPITRES)
    ids = [n["id"] for ns in sc.CHAPITRES.values() for n in ns]
    assert len(ids) == len(set(ids)) and all(i.startswith("svt.") for i in ids)
    assert all(k == k.lower() for ns in sc.CHAPITRES.values() for n in ns for k in n["keywords"])
    sans = [eid for eid, it in sa.ENONCES.items() if not sc.detect(
        it["enonce"] + sa.CORRECTIONS[eid]["correction"], sc.notions_of(it["chapitre"], eid.split("-")[1].upper()))]
    assert not sans, sans


def test_svt_jamais_publiee_d_office():
    sh = (ROOT / "scripts" / "deploy_content.sh").read_text(encoding="utf-8")
    lignes = [l for l in sh.splitlines() if "${AUTO_PUBLISH:-" in l]
    assert lignes and not [l for l in lignes if ":svt" in l.lower()]


def test_chargement_en_brouillon_puis_sans_changement(tmp_path):
    base = tmp_path / "json_bac.json"
    base.write_text("[]", encoding="utf-8")
    env = {**os.environ, "RAG_JSON_BAC": str(base)}

    def charger():
        for args in (["seed_content_skeletons.py"], ["load_enonces.py", "svt_annales"],
                     ["load_corrections.py", "svt_annales"]):
            r = subprocess.run([sys.executable, str(ROOT / "scripts" / args[0]), *args[1:], "--apply"],
                               cwd=ROOT, env=env, capture_output=True, text=True)
            assert r.returncode == 0 and "✗" not in r.stdout, r.stdout + r.stderr
        return {e["id"]: e for e in json.loads(base.read_text(encoding="utf-8"))}

    un = charger()
    for eid, it in sa.ENONCES.items():
        e = un[eid]
        assert e["ennonce_complet"].strip() == it["enonce"].strip(), eid
        assert e["correction"].strip() == sa.CORRECTIONS[eid]["correction"].strip(), eid
        assert e["chapitre"] == it["chapitre"] and e["validated_by_admin"] is False, eid
    assert charger() == un
