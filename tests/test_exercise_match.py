"""Tests de la reconnaissance « même exercice » : python -m pytest tests/test_exercise_match.py"""
from __future__ import annotations

import json
import sys
import tempfile
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import exercise_match as M  # noqa: E402

# Bac C 2018, exercice d'arithmétique : tel que tapé dans les annales…
TYPED = r"""1° On considère l'équation (E) : $25x-49y=5$, où x et y sont des entiers relatifs.
a) Déterminer le pgcd de 49 et 25 à l'aide de l'algorithme d'Euclide et en déduire que l'équation (E) admet des solutions entières.
b) Vérifier que le couple $(10 ; 5)$ est une solution particulière de (E). Résoudre l'équation (E).
c) Montrer qu'il existe un unique entier p compris entre 1960 et 2018 tel que : $25p\equiv 5[49]$.
2° a) Justifier que si $(x,y)$ est une solution de (E) alors $5x\equiv 1[7]$ et $y\equiv 0[5]$.
b) Montrer que $5x\equiv 1[7]$ si et seulement si $x\equiv 3[7]$.
3° a) Soit x un entier relatif. Quels sont les restes de $x^2$ dans la division euclidienne par 7 ?
b) Existe-t-il un couple $(x,y)$ d'entiers relatifs tels que $(x^2,y^2)$ soit solution de (E) ?"""

# … et tel qu'une photo le lit (un seul bloc, autre écriture LaTeX).
PHOTO = r"""$1^\circ$ On considère l’équation (E) : $25x - 49y = 5$, où $x$ et $y$ sont des entiers relatifs. a) Déterminer le pgcd de 49 et 25 à l’aide de l’algorithme d’Euclide et en déduire que l’équation (E) admet des solutions entières. b) Vérifier que le couple $\left(10;5\right)$ est une solution particulière de (E). Résoudre l’équation (E). c) Montrer qu’il existe un unique entier p compris entre 1960 et 2018 tel que : $25p \equiv 5\,[49]$. $2^\circ$ a) Justifier que si $(x, y)$ est une solution de (E) alors $5x \equiv 1[7]$ et $y \equiv 0[5]$. b) Montrer que $5x\equiv1[7]$ si et seulement si $x \equiv 3[7]$. $3^{\circ}$ a) Soit $x$ un entier relatif. Quels sont les restes de $x^{2}$ dans la division euclidienne par 7 ? b) Existe-t-il un couple $(x,y)$ d'entiers relatifs tels que $(x^{2},y^{2})$ soit solution de (E) ?"""


def test_questions_of_the_exercise():
    assert M.questions(TYPED) == ["1.a", "1.b", "1.c", "2.a", "2.b", "3.a", "3.b"]
    assert M.questions(PHOTO) == M.questions(TYPED)


def test_same_exercise_from_a_photo_is_recognised():
    v = M.compare(M.fingerprint(PHOTO), M.fingerprint(TYPED))
    assert v["ok"], v


@pytest.mark.parametrize("change", [
    ("25x-49y=5", "25x-47y=5"),          # un coefficient
    ("(10 ; 5)", "(10 ; 6)"),            # une valeur
    ("entre 1960 et 2018", "entre 1960 et 2019"),
    ("par 7 ?", "par 5 ?"),
])
def test_a_variant_is_never_the_same_exercise(change):
    other = TYPED.replace(*change)
    assert other != TYPED
    assert not M.compare(M.fingerprint(other), M.fingerprint(TYPED))["ok"]


def test_missing_question_is_not_the_same_exercise():
    other = TYPED.replace("\nc) Montrer qu'il existe un unique entier p compris entre 1960 et 2018 tel que : $25p\\equiv 5[49]$.", "")
    v = M.compare(M.fingerprint(other), M.fingerprint(TYPED))
    assert not v["ok"]


def test_extra_student_work_is_not_the_same_exercise():
    # Une photo où l'élève a écrit sa réponse sous l'énoncé.
    other = TYPED + "\nOn a 49 = 1×25 + 24 ; 25 = 1×24 + 1 donc pgcd = 1."
    assert not M.compare(M.fingerprint(other), M.fingerprint(TYPED))["ok"]


def test_store_register_lookup_delete_and_no_text_kept():
    with tempfile.TemporaryDirectory() as d:
        st = M.ExerciseIndexStore(Path(d) / "idx", log_text=False)
        assert st.lookup(M.fingerprint(TYPED)) is None
        eid = st.register(M.fingerprint(TYPED))
        assert len(eid) == 32
        hit = st.lookup(M.fingerprint(PHOTO))
        assert hit and hit[0] == eid
        # Un nouveau magasin relit les fichiers.
        st2 = M.ExerciseIndexStore(Path(d) / "idx", log_text=False)
        assert st2.lookup(M.fingerprint(PHOTO))[0] == eid
        # Aucun texte n'est écrit sur le disque.
        for f in (Path(d) / "idx").glob("*/*.json"):
            raw = f.read_text(encoding="utf-8")
            assert "pgcd" not in raw and "Euclide" not in raw
            assert set(json.loads(raw)) == {"exact", "skeleton", "skeleton_len", "questions", "shingles",
                                             "id", "created_ts", "created_at"}
        st2.log({"event": "resolve", "decision": "match"}, TYPED)
        assert "Euclide" not in (Path(d) / "idx" / "match_log.jsonl").read_text(encoding="utf-8")
        assert st2.delete(eid) and st2.lookup(M.fingerprint(PHOTO)) is None


def test_few_formulas_need_identical_text():
    a = "Une urne contient des boules rouges et des boules noires. Calculer la probabilité de tirer une boule rouge."
    b = a.replace("noires", "blanches")
    assert not M.compare(M.fingerprint(a), M.fingerprint(b))["ok"]
    assert M.compare(M.fingerprint(a), M.fingerprint(a.upper().lower()))["ok"]


def test_router_end_to_end():
    pytest.importorskip("fastapi")
    pytest.importorskip("httpx")
    from fastapi import FastAPI
    from fastapi.testclient import TestClient

    with tempfile.TemporaryDirectory() as d:
        st = M.ExerciseIndexStore(Path(d) / "idx", log_text=False)
        app = FastAPI()
        app.include_router(M.build_exercise_match_router(st, api_key="k"))
        cl = TestClient(app)
        H = {"X-Api-Key": "k"}
        assert cl.post("/exercises/resolve", json={"text": TYPED}).status_code == 401
        r = cl.post("/exercises/resolve", headers=H, json={"text": PHOTO}).json()
        assert r["id"] is None and not r["matched"]
        r = cl.post("/exercises/resolve", headers=H, json={"text": PHOTO, "register": True}).json()
        eid = r["id"]
        assert r["created"]
        r = cl.post("/exercises/resolve", headers=H, json={"text": TYPED}).json()
        assert r["matched"] and r["id"] == eid
        assert cl.post("/exercises/events", headers=H, json={"event": "would_serve", "id": eid}).status_code == 200
        assert cl.get("/exercises-stats", headers=H).json()["entries"] == 1
        assert cl.delete("/exercises/xyz", headers=H).status_code == 400
        assert cl.delete(f"/exercises/{eid}", headers=H).status_code == 200
        assert cl.delete(f"/exercises/{eid}", headers=H).status_code == 404
