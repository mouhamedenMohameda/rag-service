"""Lecture partagée des JSON : une seule lecture tant que le fichier ne change pas,
jamais de contenu périmé, et aucune route élève ne modifie l'objet partagé.

Lancer depuis rag-service/ :  python -m pytest tests/test_json_cache.py -q
"""
from __future__ import annotations

import copy
import json
import sys
import threading
import time
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from fastapi import FastAPI  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402

from admin_api import AdminStore  # noqa: E402
from admin_chapters import (  # noqa: E402
    PublicationsStore,
    RegistryStore,
    build_chapters_routers,
    chapter_key,
)
from admin_courses import CoursesStore  # noqa: E402
from json_cache import load_shared  # noqa: E402

H = {"X-Api-Key": "k"}
ENONCE = "Soit la suite définie par u0 = 1 et u(n+1) = 2 u(n) + 3. Étudier sa convergence et calculer sa somme."


def exo(annee: int) -> dict:
    return {
        "id": f"bac-c-{annee}-sn-math-ex1", "filiere_id": "C", "matiere_id": "math", "annee": annee,
        "session": "Normale", "exercice_numero": 1, "chapitre": "Suites", "chapitres": ["Suites"],
        "notion_ids": ["n1"], "ennonce_complet": ENONCE, "correction": "On pose v(n).",
        "validated_by_admin": True,
    }


@pytest.fixture()
def world(tmp_path: Path):
    b = tmp_path / "backups"
    store = AdminStore(json_path=tmp_path / "json_bac.json", backup_dir=b)
    courses = CoursesStore(path=tmp_path / "cours.json", backup_dir=b)
    pubs = PublicationsStore(tmp_path / "publications.json", b)
    reg = RegistryStore(tmp_path / "notions_registry.json", b)
    store.save([exo(2019)])
    courses.save({"n1": {"content": "Cours", "validated_by_admin": True}})
    reg.save({"n1": {"label": "Suites arithmético-géométriques", "keywords": ["suite"]}})
    pubs.save({chapter_key("C", "math", "Suites"): {
        "status": "published", "filiere_id": "C", "matiere_id": "math", "chapitre": "Suites", "notion_ids": ["n1"]}})
    app = FastAPI()
    for r in build_chapters_routers(store, courses, pubs, reg, api_key="k"):
        app.include_router(r)
    return store, courses, pubs, reg, TestClient(app)


def test_une_seule_lecture_puis_relecture_si_le_fichier_change(tmp_path: Path):
    p, reads = tmp_path / "x.json", []

    def load():
        reads.append(1)
        return json.loads(p.read_text())

    p.write_text("[1]")
    assert load_shared(p, load) is load_shared(p, load)
    assert len(reads) == 1
    tmp = tmp_path / "x.tmp"
    tmp.write_text("[2]")  # même taille : l'inode et la date suffisent
    tmp.replace(p)
    assert load_shared(p, load) == [2]
    assert len(reads) == 2


def test_demandes_simultanees_une_seule_lecture(tmp_path: Path):
    p, reads = tmp_path / "x.json", []
    p.write_text("[1]")

    def load():
        reads.append(1)
        time.sleep(0.05)
        return [1]

    ts = [threading.Thread(target=load_shared, args=(p, load)) for _ in range(20)]
    for t in ts:
        t.start()
    for t in ts:
        t.join()
    assert len(reads) == 1


def test_erreur_pas_gardee(tmp_path: Path):
    p = tmp_path / "x.json"
    p.write_text("[1]")

    def boom():
        raise ValueError("corrompu")

    with pytest.raises(ValueError):
        load_shared(p, boom)
    assert load_shared(p, lambda: [1]) == [1]


def test_enregistrement_admin_visible_tout_de_suite(world):
    store, _, pubs, _, c = world
    url = "/catalog/annales?filiere=C"
    assert [y["annee"] for y in c.get(url, headers=H).json()["years"]] == [2019]
    store.save([exo(2019), exo(2020)])
    assert [y["annee"] for y in c.get(url, headers=H).json()["years"]] == [2020, 2019]
    # Un chapitre dépublié disparaît aussi tout de suite.
    pubs.save({})
    ex = c.get(url + "&annee=2020", headers=H).json()["sessions"][0]["exercises"][0]
    assert ex["available"] is False and "correction" not in ex


def test_les_routes_eleves_ne_modifient_pas_l_objet_partage(world):
    *stores, c = world
    before = [copy.deepcopy(s.load_shared()) for s in stores]
    assert c.post("/catalog/analyze", json={"filiere": "C", "text": ENONCE}, headers=H).json()["status"] == "matched"
    for r in (
        c.post("/catalog/search", json={"query": "suites 2019", "filiere": "C"}, headers=H),
        c.post("/catalog/questions", json={"filiere": "C", "matiere": "math", "text": ENONCE}, headers=H),
        c.get("/catalog/annales?filiere=C&annee=2019", headers=H),
        c.get("/catalog/chapter?filiere=C&matiere=math&chapitre=Suites", headers=H),
    ):
        assert r.status_code == 200, r.text
    assert [s.load_shared() for s in stores] == before
