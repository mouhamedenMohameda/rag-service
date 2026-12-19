"""Annales de maths en PDF : classement des noms et routes /catalog/annales-maths.

Lancer depuis rag-service/ :  python -m pytest tests/test_annales_maths.py -q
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

from annales_maths import build_annales_maths_router, classify_source_name  # noqa: E402
from annales_pdf import Exam, Recueil  # noqa: E402

KEY = "k"
H = {"X-Api-Key": KEY}
PDF = b"%PDF-1.4\n" + b"x" * 6000

M = "Sujets corrigés math"
C = ["bac c", M, "annals"]
D = ["bac d", M, "annals"]
CC = ["les corrigee", "bac c", M]


def math(f, y, s, k):
    return Exam(f, y, s, k, "MATH")


@pytest.mark.parametrize("name,parents,expected", [
    ("Bac C 2016 MA sn.pdf", C, math("C", 2016, "sn", "sujet")),
    ("Bac C 2021 MA sc.pdf", C, math("C", 2021, "sc", "sujet")),
    ("Bac D MA 2019 sc.pdf", D, math("D", 2019, "sc", "sujet")),
    ("BacC2019SN.pdf", C, math("C", 2019, "sn", "sujet")),
    ("Bac D 2020 sn.pdf", D, math("D", 2020, "sn", "sujet")),
    ("Bac C 2021 MA sc + correction.pdf", C, math("C", 2021, "sc", "corrige")),
    ("Bac C 2018 sn corrigé.pdf", CC, math("C", 2018, "sn", "corrige")),
    ("Bac C 2015 sn.pdf", CC, math("C", 2015, "sn", "corrige")),  # rangé dans « les corrigee »
    ("BacC2016comp.pdf", C, math("C", 2016, "sc", "sujet")),
    ("AnnaleMathsBacC2016_2025VFinal.pdf", C, Recueil("C", (2016, 2025), None, "MATH")),
    ("Bac C 2005 a 2019 corrigé.pdf", CC, Recueil("C", (2005, 2019), "corrige", "MATH")),
    # hors du dossier de maths, le nom suffit s'il dit « maths »
    ("Bac C 2016 MA sn.pdf", ["Downloads"], math("C", 2016, "sn", "sujet")),
])
def test_classify(name, parents, expected):
    assert classify_source_name(name, parents) == (expected, None)


def test_pas_des_maths_ou_illisible():
    assert classify_source_name("Bac C PC 2019 sn.pdf", C) == (None, "pas des maths")
    assert classify_source_name("Bac C 2019 SN sn.pdf", ["bac c", "Science naturelle"]) == (None, None)
    assert classify_source_name("Bac C 2014 MA (Elhady).pdf", C) == (None, None)  # session absente
    assert classify_source_name("Bac 2019 sn.pdf", [M]) == (None, None)  # série absente


@pytest.fixture
def client(tmp_path: Path) -> TestClient:
    (tmp_path / "C").mkdir()
    for f in ("MATH_C_2019_sn_sujet.pdf", "MATH_C_2019_sn_corrige.pdf", "MATH_C_recueil_2016-2025.pdf", "PC_C_2019_sn_sujet.pdf"):
        (tmp_path / "C" / f).write_bytes(PDF)
    app = FastAPI()
    app.include_router(build_annales_maths_router(tmp_path, KEY))
    return TestClient(app)


def test_routes(client: TestClient):
    d = client.get("/catalog/annales-maths?filiere=C", headers=H).json()
    sn = d["years"][0]["sessions"][0]
    assert [x["file"] for x in sn["sujets"]] == ["MATH_C_2019_sn_sujet.pdf"]
    assert [x["file"] for x in sn["corriges"]] == ["MATH_C_2019_sn_corrige.pdf"]
    assert d["recueils"][0]["annees"] == "2016-2025"
    assert client.get("/catalog/annales-maths/file/MATH_C_2019_sn_sujet.pdf", headers=H).status_code == 200
    assert client.get("/catalog/annales-maths/file/PC_C_2019_sn_sujet.pdf", headers=H).status_code == 404
    assert client.get("/catalog/annales-maths?filiere=C").status_code == 401


def test_rangement(tmp_path: Path):
    from ranger_annales_pc import plan
    from ranger_annales_svt import collect

    src = tmp_path / M
    (src / "bac c" / "les corrigee").mkdir(parents=True)
    (src / "bac c" / "Bac C 2016 MA sn.pdf").write_bytes(PDF)
    (src / "bac c" / "les corrigee" / "Bac C 2016 sn corrigé.pdf").write_bytes(PDF + b"c")
    (src / "bac c" / "Bac C 2014 MA (Elhady).pdf").write_bytes(PDF)
    dest = tmp_path / "annales_maths"
    found, skipped = collect([src], dest, classify_source_name)
    assert sorted(d.name for _, d in plan(found, dest)) == ["MATH_C_2016_sn_corrige.pdf", "MATH_C_2016_sn_sujet.pdf"]
    assert [p.name for p, _ in skipped] == ["Bac C 2014 MA (Elhady).pdf"]
