"""Annales de SVT en PDF : classement des noms du Mac et routes /catalog/annales-svt.

Lancer depuis rag-service/ :  python -m pytest tests/test_annales_svt.py -q
"""
from __future__ import annotations

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from fastapi import FastAPI  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402

from annales_pdf import Exam, Recueil  # noqa: E402
from annales_svt import build_annales_svt_router, classify_source_name  # noqa: E402

KEY = "k"
H = {"X-Api-Key": KEY}
PDF = b"%PDF-1.4\n" + b"x" * 6000

SN = "Science naturelle"
C = ["bac c", SN, "annals"]
D = ["bac d", SN, "annals"]
CC = ["les corrigee", "bac c", SN]
DC = ["les corrigee", "bac d", SN]
TG = ["telegram-a-verifier", SN, "annals"]


def svt(f, y, s, k, tag=None):
    return Exam(f, y, s, k, "SVT", tag)


@pytest.mark.parametrize("name,parents,expected", [
    # Sujets du Mac : « SN » = sciences naturelles, l'autre jeton = la session
    ("Bac C 2010 SN sn.pdf", C, svt("C", 2010, "sn", "sujet")),
    ("Bac C 2011 SN sc.pdf", C, svt("C", 2011, "sc", "sujet")),
    ("Bac C  2023 SN sc.pdf", C, svt("C", 2023, "sc", "sujet")),
    ("Bac C 2024 SN sn.pdf.pdf", C, svt("C", 2024, "sn", "sujet")),
    ("Bac C SN 2025 sc.pdf", C, svt("C", 2025, "sc", "sujet")),
    ("Bac_C_science_2022_SC.pdf", C, svt("C", 2022, "sc", "sujet")),
    ("Bac D SN 2000 sn.pdf", D, svt("D", 2000, "sn", "sujet")),
    ("Bac D SN 2011 sn .pdf", D, svt("D", 2011, "sn", "sujet")),
    ("Bac d SN 2013 sc.pdf", D, svt("D", 2013, "sc", "sujet")),
    ("BAC D SN 2023 sc.pdf", D, svt("D", 2023, "sc", "sujet")),
    ("Bac D SN 2021 sc (1).pdf", D, svt("D", 2021, "sc", "sujet")),
    ("Bac 2024 S.C.pdf", D, svt("D", 2024, "sc", "sujet")),
    # Corrigés : officiels d'apparence, sinon « non officiel »
    ("BAC D SN 2017 sn corrigé.pdf", DC, svt("D", 2017, "sn", "corrige")),
    ("BAC D SN 2022 sn corrige.pdf", DC, svt("D", 2022, "sn", "corrige")),
    ("BAC D SN 2024 sn corrige.pdf", DC, svt("D", 2024, "sn", "corrige", "nonofficiel")),
    ("BAC D SN 2018 sn corrigé 1.pdf", DC, svt("D", 2018, "sn", "corrige", "nonofficiel")),
    ("Bac D SN 2011sn corrigé.pdf", DC, svt("D", 2011, "sn", "corrige", "nonofficiel")),
    ("Bac C 2023 SN corrigé.pdf", CC, svt("C", 2023, "sn", "corrige", "nonofficiel")),
    ("Bac D SN 2000 a  2010 corrigé.pdf", DC, Recueil("D", (2000, 2010), "corrige", "SVT", "nonofficiel")),
    # PDF de Telegram (noms donnés sur le Mac)
    ("D-2019-sc-sujet.pdf", TG, svt("D", 2019, "sc", "sujet")),
    ("D-2025-sn-sujet.pdf", TG, svt("D", 2025, "sn", "sujet", "ressaisi")),
    ("D-2026-sc-sujet.pdf", TG, svt("D", 2026, "sc", "sujet", "ressaisi")),
    ("D-2025-sc-corrige.pdf", TG, svt("D", 2025, "sc", "corrige")),
    ("D-2025-sn-corrige.pdf", TG, svt("D", 2025, "sn", "corrige", "nonofficiel")),
    ("D-2013-sn-corrige.pdf", TG, svt("D", 2013, "sn", "corrige", "nonofficiel")),
    ("C-2023-sn-corrige.pdf", TG, svt("C", 2023, "sn", "corrige", "nonofficiel")),
    ("D-2000-2010-sn-sc-corrige.pdf", TG, Recueil("D", (2000, 2010), "corrige", "SVT", "nonofficiel")),
])
def test_classify(name, parents, expected):
    assert classify_source_name(name, parents) == (expected, None)


@pytest.mark.parametrize("name,parents,why", [
    ("BAC D SN 2013 sn corrigé.pdf", DC, "page blanche"),
    ("Bac D SN 2012 sn corrigé.pdf", DC, "page blanche"),
    ("BAC D SN 2020 sn corrigé.pdf", DC, "page blanche"),
    ("Bac C SN 2011 - 2020 sn corrigé.pdf", CC, "cahier commercial"),
    ("C-2024-sc-sujet.pdf", TG, "figure"),
    ("Bac PC 2021 corrigé sn.pdf", CC, "pas de la SVT"),
])
def test_ecartes(name, parents, why):
    key, reason = classify_source_name(name, parents)
    assert key is None and why in reason


def test_hors_svt_ou_illisible():
    # hors du dossier de SVT et sans « SVT » dans le nom : pas concerné
    assert classify_source_name("Bac C 2019 SN sn.pdf", ["bac c", "math", "annals"]) == (None, None)
    # « SN » seul avant l'année : session inconnue
    assert classify_source_name("Bac D SN 2013.pdf", D) == (None, None)
    # un « ressaisi » ne vient que du dossier Telegram
    assert classify_source_name("D-2025-sn-sujet.pdf", D) == (svt("D", 2025, "sn", "sujet"), None)


def test_noms_canoniques():
    assert svt("D", 2024, "sn", "corrige", "nonofficiel").canonical() == "SVT_D_2024_sn_corrige_nonofficiel.pdf"
    assert svt("D", 2025, "sn", "sujet", "ressaisi").canonical(2) == "SVT_D_2025_sn_sujet_ressaisi_2.pdf"
    assert Recueil("D", (2000, 2010), "corrige", "SVT", "nonofficiel").canonical() == \
        "SVT_D_recueil_2000-2010_corrige_nonofficiel.pdf"


@pytest.fixture
def client(tmp_path: Path) -> TestClient:
    (tmp_path / "D").mkdir()
    for f in ("SVT_D_2024_sn_sujet.pdf", "SVT_D_2024_sn_corrige_nonofficiel.pdf", "SVT_D_2023_sn_corrige.pdf",
              "SVT_D_2025_sc_sujet_ressaisi.pdf", "SVT_D_recueil_2000-2010_corrige_nonofficiel.pdf",
              "PC_D_2024_sn_sujet.pdf", "notes.pdf"):
        (tmp_path / "D" / f).write_bytes(PDF)
    app = FastAPI()
    app.include_router(build_annales_svt_router(tmp_path, KEY))
    return TestClient(app)


def test_index(client: TestClient):
    d = client.get("/catalog/annales-svt?filiere=D", headers=H).json()
    assert [y["annee"] for y in d["years"]] == [2025, 2024, 2023]
    s25 = d["years"][0]["sessions"][0]
    assert s25["session"] == "complementaire"
    assert s25["sujets"][0]["note"] == "ressaisi"
    s24 = d["years"][1]["sessions"][0]
    assert [x["file"] for x in s24["sujets"]] == ["SVT_D_2024_sn_sujet.pdf"]
    assert s24["sujets"][0]["note"] is None
    assert s24["corriges"][0]["note"] == "nonofficiel"
    assert d["recueils"][0]["note"] == "nonofficiel"
    assert client.get("/catalog/annales-svt?filiere=C", headers=H).json()["years"] == []


def test_fichier(client: TestClient):
    r = client.get("/catalog/annales-svt/file/SVT_D_2024_sn_corrige_nonofficiel.pdf", headers=H)
    assert r.status_code == 200 and r.content == PDF
    for bad in ("PC_D_2024_sn_sujet.pdf", "notes.pdf", "SVT_C_2024_sn_sujet.pdf", "SVT_D_2024_sn_sujet_faux.pdf"):
        assert client.get(f"/catalog/annales-svt/file/{bad}", headers=H).status_code == 404
    assert client.get("/catalog/annales-svt/file/SVT_D_2024_sn_sujet.pdf").status_code == 401


def test_rangement(tmp_path: Path):
    """Le script copie sous les noms fixes, sans doublon, et liste ce qu'il écarte."""
    from ranger_annales_svt import collect
    from ranger_annales_pc import plan

    src = tmp_path / SN
    (src / "bac d" / "les corrigee").mkdir(parents=True)
    (src / TG[0]).mkdir()
    (src / "bac d" / "Bac D SN 2019 sn.pdf").write_bytes(PDF)
    (src / "bac d" / "les corrigee" / "BAC D SN 2024 sn corrige.pdf").write_bytes(PDF)
    (src / "bac d" / "les corrigee" / "BAC D SN 2013 sn corrigé.pdf").write_bytes(PDF)
    (src / "bac d" / "les corrigee" / "Bac D SN 2000 a  2010 corrigé.pdf").write_bytes(PDF + b"r")
    (src / TG[0] / "D-2000-2010-sn-sc-corrige.pdf").write_bytes(PDF + b"r")  # copie identique
    dest = tmp_path / "annales_svt"
    found, skipped = collect([src], dest)
    names = sorted(d.name for _, d in plan(found, dest))
    assert names == ["SVT_D_2019_sn_sujet.pdf", "SVT_D_2024_sn_corrige_nonofficiel.pdf",
                     "SVT_D_recueil_2000-2010_corrige_nonofficiel.pdf"]
    assert [(p.name, why) for p, why in skipped] == [("BAC D SN 2013 sn corrigé.pdf", "page blanche")]


@pytest.mark.parametrize("script", ["ranger_annales_svt.py", "ranger_annales_pc.py"])
def test_scripts_sans_fastapi(tmp_path: Path, script: str):
    """Les scripts de rangement tournent sur le Mac avec python3 seul, sans FastAPI."""
    import subprocess

    src = tmp_path / SN / "bac d"
    src.mkdir(parents=True)
    (src / "Bac D SN 2019 sn.pdf").write_bytes(PDF)
    code = (
        "import runpy, sys; sys.modules['fastapi'] = None; "  # tout « import fastapi » échoue
        f"sys.argv = ['x', '--source', {str(tmp_path / SN)!r}, '--dest', {str(tmp_path / 'dest')!r}]; "
        f"runpy.run_path({str(ROOT / 'scripts' / script)!r}, run_name='__main__')"
    )
    r = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, cwd=tmp_path)
    assert r.returncode == 0, r.stderr
    if script == "ranger_annales_svt.py":
        assert "SVT_D_2019_sn_sujet.pdf" in r.stdout
