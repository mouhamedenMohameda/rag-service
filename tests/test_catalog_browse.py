"""Parcourir les annales (GET /catalog/annales) sur des données fictives.

Lancer depuis rag-service/ :  python -m pytest tests/test_catalog_browse.py -q
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from fastapi import FastAPI  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402

import catalog_browse  # noqa: E402
from admin_chapters import build_chapters_routers, chapter_key  # noqa: E402

KEY = "k"
H = {"X-Api-Key": KEY}


def ex(id_, annee, session, num, chapitre, validated=True, matiere="math", filiere="C", **kw):
    return {
        "id": id_, "filiere_id": filiere, "matiere_id": matiere, "annee": annee, "session": session,
        "exercice_numero": num, "chapitre": chapitre, "validated_by_admin": validated,
        "ennonce_complet": f"Énoncé {id_}", "correction": f"Correction {id_}", **kw,
    }


DATA = [
    ex("c19n2", 2019, "Normale", 2, "Suites"),
    ex("c19n1", 2019, "Normale", 1, "Nombres complexes"),
    ex("c19n10", 2019, "Normale", 10, "Suites"),
    ex("c19c1", 2019, "Complémentaire", 1, "Suites", validated=False),
    ex("c19svt", 2019, "Normale", 3, "Génétique", matiere="svt"),
    ex("c19pc", 2019, "Normale", 4, "Ondes", matiere="pc"),
    ex("c19sk", 2019, "Normale", 5, "Suites", is_skeleton=True),
    ex("c18n1", 2018, "normale", 1, "Arithmétique"),  # chapitre non publié
    ex("c18n2", 2018, "Normale", 2, "Suites", correction=""),
    ex("d19n1", 2019, "Normale", 1, "Suites", filiere="D"),
    ex("cnoyear", None, "Normale", 1, "Suites"),
]

PUBS = {
    chapter_key("C", "math", "Suites"): {"status": "published", "chapitre": "Suites"},
    chapter_key("C", "math", "Nombres complexes"): {"status": "published", "chapitre": "Nombres complexes"},
    chapter_key("C", "math", "Arithmétique"): {"status": "draft", "chapitre": "Arithmétique"},
}


class _Store:
    def __init__(self, v):
        self.v = v

    def load(self):
        return self.v

    load_shared = load

    def get(self, *a):
        return None


def client() -> TestClient:
    app = FastAPI()
    _, cat = build_chapters_routers(_Store(DATA), _Store({}), _Store(PUBS), _Store({}), api_key=KEY)
    app.include_router(cat)
    return TestClient(app)


def test_session_key() -> None:
    assert catalog_browse.session_key("Complémentaire") == "complementaire"
    assert catalog_browse.session_key("complementaire") == "complementaire"
    assert catalog_browse.session_key("Normale") == "normale"
    assert catalog_browse.session_key(None) == "normale"


def test_auth_and_filiere() -> None:
    cl = client()
    assert cl.get("/catalog/annales", params={"filiere": "C"}).status_code == 401
    assert cl.get("/catalog/annales", params={"filiere": "X"}, headers=H).status_code == 400


def test_index() -> None:
    out = client().get("/catalog/annales", params={"filiere": "c"}, headers=H).json()
    assert out["filiere_id"] == "C"
    assert [y["annee"] for y in out["years"]] == [2019, 2018]
    y19 = out["years"][0]["sessions"]
    assert y19 == [
        {"session": "normale", "total": 3, "available": 3},
        {"session": "complementaire", "total": 1, "available": 0},
    ]
    assert out["years"][1]["sessions"] == [{"session": "normale", "total": 2, "available": 1}]


def test_year() -> None:
    out = client().get("/catalog/annales", params={"filiere": "C", "annee": 2019}, headers=H).json()
    norm, comp = out["sessions"]
    assert norm["session"] == "normale"
    assert [e["id"] for e in norm["exercises"]] == ["c19n1", "c19n2", "c19n10"]  # maths seulement, dans l'ordre
    e1 = norm["exercises"][0]
    assert e1["available"] and e1["enonce"] == "Énoncé c19n1" and e1["correction"] == "Correction c19n1"
    assert e1["chapitre"] == "Nombres complexes" and e1["has_correction"] is True
    # non validé : listé, sans texte
    c1 = comp["exercises"][0]
    assert c1 == {"id": "c19c1", "exercice_numero": 1, "chapitre": "Suites", "available": False}


def test_year_unpublished_and_no_correction() -> None:
    out = client().get("/catalog/annales", params={"filiere": "C", "annee": 2018}, headers=H).json()
    rows = out["sessions"][0]["exercises"]
    assert rows[0]["id"] == "c18n1" and rows[0]["available"] is False and "enonce" not in rows[0]
    assert rows[1]["available"] is True and rows[1]["correction"] is None and rows[1]["has_correction"] is False


def test_year_empty() -> None:
    out = client().get("/catalog/annales", params={"filiere": "D", "annee": 2001}, headers=H).json()
    assert out["sessions"] == []
