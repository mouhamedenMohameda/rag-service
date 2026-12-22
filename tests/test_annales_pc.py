"""Annales de physique-chimie en PDF : classement des noms et routes /catalog/annales-pc.

Lancer depuis rag-service/ :  python -m pytest tests/test_annales_pc.py -q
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

from annales_pc import Exam, Recueil, build_annales_pc_router, classify_source_name, filiere_of_folder  # noqa: E402
from annales_pc import is_pc_folder as r_pc  # noqa: E402

KEY = "k"
H = {"X-Api-Key": KEY}
PDF = b"%PDF-1.4\n" + b"x" * 6000


@pytest.mark.parametrize("name,expected", [
    # Noms de la chaîne Telegram de la série C
    ("Bac C 2006 PC sn.pdf", Exam("C", 2006, "sn", "sujet")),
    ("Bac C 2013 PC sc.pdf", Exam("C", 2013, "sc", "sujet")),
    ("Bac C PC 2019 sn.pdf", Exam("C", 2019, "sn", "sujet")),
    ("BacC2023PCSN.pdf", Exam("C", 2023, "sn", "sujet")),
    ("Bac C PC 2017 sn corrigé.pdf", Exam("C", 2017, "sn", "corrige")),
    ("Bac C PC 2024 sn corr.pdf.pdf", Exam("C", 2024, "sn", "corrige")),
    ("Correction Bac C 2025 PC sn.pdf", Exam("C", 2025, "sn", "corrige")),
    ("Bac C PC 2016 corr sc.pdf", Exam("C", 2016, "sc", "corrige")),
    ("Bac C PC 2018 corr SC.pdf", Exam("C", 2018, "sc", "corrige")),
    ("Corrigé Bac C 2020 PC sc.pdf", Exam("C", 2020, "sc", "corrige")),
    ("Correction Bac 2024 PC sc.pdf", Exam("C", 2024, "sc", "corrige")),
    ("Annales Physique - Chimie C.pdf", Recueil("C", None, None)),
    # Noms de la chaîne de la série D
    ("Bac D PC 2016 sc corrigé.pdf", Exam("D", 2016, "sc", "corrige")),
    ("Correction Bac D PC sc 2020.pdf", Exam("D", 2020, "sc", "corrige")),
    ("Correction Bac D 2022 PC sc.pdf", Exam("D", 2022, "sc", "corrige")),
    ("corr Bac D PC 2025 sn.pdf", Exam("D", 2025, "sn", "corrige")),
    ("Bac D PC 2023 sn corrigé 1.pdf", Exam("D", 2023, "sn", "corrige")),
    ("Bac D 2018 PC sc.pdf", Exam("D", 2018, "sc", "sujet")),
    ("Bac D PC 2026 sc.pdf", Exam("D", 2026, "sc", "sujet")),
    ("correction bac 2024 physique chimie .pdf", Exam("D", 2024, "sn", "corrige")),
    ("Bac D PC 2005 - 2014 sn & sc corrigés.pdf", Recueil("D", (2005, 2014), "corrige")),
    # Noms du Mac (normalisation NFD de macOS comprise)
    ("Bac C 2024 P.C SN.pdf", Exam("C", 2024, "sn", "sujet")),
    ("Bac C PC 2022 SC (1).pdf", Exam("C", 2022, "sc", "sujet")),
    ("Bac C PC 2002 a 2012 corrige\u0301.pdf", Recueil("C", (2002, 2012), "corrige")),
    ("bac D PC 2023 sn.pdf", Exam("D", 2023, "sn", "sujet")),
    # Ce qui n'est pas une annale de PC classable
    ("Bac C PC 2015 a 2019 corrigé.pdf", None),
    ("Bac C 2021 MA sc + correction.pdf", None),
    ("Bac_C_science_2022_SC.pdf", None),
    ("AnnaleMathsBacC2016_2025VFinal.pdf", None),
    ("extraits du bacNEUROPHYSIOLOGIE.pdf", None),
    ("Joussour PC 7D&C.pdf", None),
    ("Livre physique (Centre Itqan).pdf", None),
    ("Bac C PC 2019.pdf", None),
])
def test_classify(name, expected):
    assert classify_source_name(name) == expected


def test_serie_du_dossier_si_absente_du_nom():
    assert classify_source_name("Bac PC 2021 corrigé sn.pdf") is None
    hint = filiere_of_folder(["les corrigee", "bac d", "phisique et chimie"])
    assert hint == "D"
    assert classify_source_name("Bac PC 2021 corrigé sn.pdf", hint) == Exam("D", 2021, "sn", "corrige")
    # « PC » absent du nom : le dossier de physique-chimie suffit, sauf pour une autre matière
    parents = ["bac c", "phisique et chimie", "annals"]
    assert classify_source_name("Bac C 2019 corr SC.pdf") is None
    assert classify_source_name("Bac C 2019 corr SC.pdf", "C", r_pc(parents)) == Exam("C", 2019, "sc", "corrige")
    assert classify_source_name("Bac C 2021 MA sc + correction.pdf", "C", True) is None
    assert classify_source_name("Bac_C_science_2022_SC.pdf", "C", True) is None
    assert classify_source_name("Bac C 2022 sc.pdf", "C", r_pc(["bac c", "math", "annals"])) is None
    # la série du nom l'emporte sur celle du dossier
    assert classify_source_name("Bac C PC 2020 sn corrigé.pdf", "D") == Exam("C", 2020, "sn", "corrige")


def test_noms_canoniques():
    assert Exam("C", 2019, "sc", "corrige").canonical() == "PC_C_2019_sc_corrige.pdf"
    assert Exam("C", 2019, "sc", "corrige").canonical(2) == "PC_C_2019_sc_corrige_2.pdf"
    assert Recueil("D", (2005, 2014), "corrige").canonical() == "PC_D_recueil_2005-2014_corrige.pdf"
    assert Recueil("C", None, None).canonical() == "PC_C_recueil_annales.pdf"


@pytest.fixture
def client(tmp_path: Path) -> TestClient:
    for f in ("PC_C_2019_sn_sujet.pdf", "PC_C_2019_sn_corrige.pdf", "PC_C_2019_sn_corrige_2.pdf",
              "PC_C_2019_sc_sujet.pdf", "PC_C_2020_sn_sujet.pdf", "PC_C_recueil_2002-2012_corrige.pdf",
              "notes.pdf"):
        (tmp_path / "C").mkdir(exist_ok=True)
        (tmp_path / "C" / f).write_bytes(PDF)
    (tmp_path / "C" / "PC_C_2021_sn_sujet.pdf").write_bytes(b"%PDF-1.4\n")  # vide
    (tmp_path / "D").mkdir()
    (tmp_path / "D" / "PC_D_2024_sn_sujet.pdf").write_bytes(PDF)
    app = FastAPI()
    app.include_router(build_annales_pc_router(tmp_path, KEY))
    return TestClient(app)


def test_index(client: TestClient):
    d = client.get("/catalog/annales-pc?filiere=c", headers=H).json()
    assert d["filiere_id"] == "C"
    assert [y["annee"] for y in d["years"]] == [2020, 2019]
    y19 = d["years"][1]
    assert [s["session"] for s in y19["sessions"]] == ["normale", "complementaire"]
    sn = y19["sessions"][0]
    assert [x["file"] for x in sn["sujets"]] == ["PC_C_2019_sn_sujet.pdf"]
    assert [x["file"] for x in sn["corriges"]] == ["PC_C_2019_sn_corrige.pdf", "PC_C_2019_sn_corrige_2.pdf"]
    assert y19["sessions"][1]["corriges"] == []
    assert d["recueils"][0]["file"] == "PC_C_recueil_2002-2012_corrige.pdf"
    assert d["recueils"][0]["annees"] == "2002-2012"
    d2 = client.get("/catalog/annales-pc?filiere=D", headers=H).json()
    assert [y["annee"] for y in d2["years"]] == [2024]


def test_fichier(client: TestClient):
    r = client.get("/catalog/annales-pc/file/PC_C_2019_sn_sujet.pdf", headers=H)
    assert r.status_code == 200
    assert r.headers["content-type"] == "application/pdf"
    assert r.content == PDF
    for bad in ("notes.pdf", "PC_C_2021_sn_sujet.pdf", "PC_D_2019_sn_sujet.pdf", "..%2FC%2FPC_C_2019_sn_sujet.pdf"):
        assert client.get(f"/catalog/annales-pc/file/{bad}", headers=H).status_code == 404


def test_fichier_deja_chez_l_eleve(client: TestClient):
    """Même version : 304 sans un octet de PDF. ``v`` de l'index = ETag."""
    url = "/catalog/annales-pc/file/PC_C_2019_sn_sujet.pdf"
    etag = client.get(url, headers=H).headers["etag"]
    d = client.get("/catalog/annales-pc?filiere=C", headers=H).json()
    y19 = next(y for y in d["years"] if y["annee"] == 2019)
    assert etag == f'"{y19["sessions"][0]["sujets"][0]["v"]}"'
    for sent in (etag, f"W/{etag}", f'"autre", {etag}'):
        r = client.get(url, headers={**H, "If-None-Match": sent})
        assert (r.status_code, r.content) == (304, b"")
    assert client.get(url, headers={**H, "If-None-Match": '"autre"'}).content == PDF


@pytest.mark.parametrize("sent,start,end", [
    ("bytes=0-99", 0, 99),
    ("bytes=6000-", 6000, len(PDF) - 1),
    ("bytes=-10", len(PDF) - 10, len(PDF) - 1),
    ("bytes=0-999999", 0, len(PDF) - 1),
])
def test_fichier_par_morceaux(client: TestClient, sent, start, end):
    url = "/catalog/annales-pc/file/PC_C_2019_sn_sujet.pdf"
    r = client.get(url, headers={**H, "Range": sent})
    assert r.status_code == 206
    assert r.content == PDF[start:end + 1]
    assert r.headers["content-range"] == f"bytes {start}-{end}/{len(PDF)}"
    assert r.headers["content-length"] == str(end - start + 1)


def test_fichier_plage_refusee_ou_ignoree(client: TestClient):
    url = "/catalog/annales-pc/file/PC_C_2019_sn_sujet.pdf"
    assert client.get(url, headers={**H, "Range": "bytes=999999-"}).status_code == 416
    for sent in ("bytes=0-1,5-6", "octets=0-1", "bytes=-", "bytes=9-2"):
        assert client.get(url, headers={**H, "Range": sent}).status_code == 200
    # Le PDF a été remplacé pendant un téléchargement : on renvoie tout.
    r = client.get(url, headers={**H, "Range": "bytes=5-", "If-Range": '"ancienne"'})
    assert (r.status_code, r.content) == (200, PDF)


def test_cle_et_serie(client: TestClient):
    assert client.get("/catalog/annales-pc?filiere=C").status_code == 401
    assert client.get("/catalog/annales-pc/file/PC_C_2019_sn_sujet.pdf").status_code == 401
    assert client.get("/catalog/annales-pc?filiere=A", headers=H).status_code == 400


def test_sans_dossier():
    app = FastAPI()
    app.include_router(build_annales_pc_router(None, KEY))
    c = TestClient(app)
    assert c.get("/catalog/annales-pc?filiere=C", headers=H).json() == {"filiere_id": "C", "years": [], "recueils": []}


def test_script_range_sans_rien_effacer(tmp_path: Path):
    import ranger_annales_pc as r

    dl = tmp_path / "Downloads"
    mac = tmp_path / "annals" / "phisique et chimie" / "bac d" / "les corrigee"
    dl.mkdir()
    mac.mkdir(parents=True)
    (dl / "Bac C PC 2019 sn.pdf").write_bytes(PDF)
    (dl / "Bac C PC 2019 sn (1).pdf").write_bytes(PDF)  # copie identique
    (dl / "Bac C PC 2019 sn corrigé.pdf").write_bytes(PDF + b"a")
    (dl / "Corrigé Bac C 2019 PC sn.pdf").write_bytes(PDF + b"bb")  # second corrigé
    (dl / "Bac D PC 2024 sn corrigé.pdf").write_bytes(b"%PDF-1.4\n")  # vide
    (dl / "Bac C 2021 MA sc.pdf").write_bytes(PDF)  # maths
    (mac / "Bac PC 2021 corrigé sn.pdf").write_bytes(PDF + b"c")
    (mac.parent / "Bac D 2019 corr SC.pdf").write_bytes(PDF + b"d")  # « PC » absent du nom
    (mac.parent / "Bac D MA 2019 sc.pdf").write_bytes(PDF)  # maths rangées là par erreur
    dest = tmp_path / "annales_pc"

    found, skipped = r.collect([dl, tmp_path / "annals"], dest)
    assert [why for _, why in skipped] == ["vide"]
    todo = r.plan(found, dest)
    assert sorted(d.name for _, d in todo) == [
        "PC_C_2019_sn_corrige.pdf", "PC_C_2019_sn_corrige_2.pdf", "PC_C_2019_sn_sujet.pdf",
        "PC_D_2019_sc_corrige.pdf", "PC_D_2021_sn_corrige.pdf",
    ]
    for s, d in todo:
        d.parent.mkdir(parents=True, exist_ok=True)
        d.write_bytes(s.read_bytes())
    # le plus lourd en premier
    assert (dest / "C" / "PC_C_2019_sn_corrige.pdf").read_bytes() == PDF + b"bb"
    # relancer ne recopie rien, et les originaux sont toujours là
    assert r.plan(r.collect([dl, tmp_path / "annals"], dest)[0], dest) == []
    assert (dl / "Bac C PC 2019 sn.pdf").exists()
    t = r.table(dest, [])
    assert "2019   normale        oui    oui (2)" in t
    assert "sujet 2019 complémentaire" in t
