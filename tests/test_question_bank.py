"""Banque des questions du bac (question_bank.py), définitions (content/definitions_bac.py),
route /catalog/questions et CLI hors ligne (scripts/questions_offline.py).

Lancer depuis rag-service/ :  python -m pytest tests/test_question_bank.py -q
Tourne sans les données du serveur : l'index est construit depuis content/.
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import question_bank as qb  # noqa: E402

sys.path.insert(0, str(ROOT / "content"))
import definitions_bac as defs  # noqa: E402


@pytest.fixture(scope="module")
def exos():
    return qb.load_content_exercises()


@pytest.fixture(scope="module")
def bank(exos):
    return qb.QuestionBank(exos)


def _ex(exos, eid):
    return next(e for e in exos if e["id"] == eid)


def _plain(t: str) -> str:
    return t.replace("**", "")


# ── Découpage ────────────────────────────────────────────────────────────────

def test_sans_numero_une_seule_question():
    pre, qs = qb.split_student("Définir une base forte et une base faible.")
    assert pre == "" and len(qs) == 1 and qs[0].key == ""
    assert qs[0].text == "Définir une base forte et une base faible."


def test_numeros_sous_questions_et_heritage():
    t = ("On dose 10 mL d'acide.\n1. a) Calculer x.\nb) En déduire y.\n"
         "2-1) Donner le nom.\n3° Justifier. 4.2 Tracer la courbe.\n2 moles de soude sont ajoutées.")
    pre, qs = qb.split_student(t)
    assert pre == "On dose 10 mL d'acide."
    assert [q.key for q in qs] == ["1.a", "1.b", "2.1", "3", "4.2"]
    assert qs[-1].text.endswith("2 moles de soude sont ajoutées.")  # « 2 moles » n'est pas un numéro


def test_numeros_en_gras_des_annales():
    t = "**1.** Soit $f$.\n\n**a)** $\\lim f$ ;\n**b)** Montrer que $f$ est continue.\n\n**2. a)** Calculer $x$."
    _, qs = qb.split_student(t)
    assert [q.key for q in qs] == ["1", "1.a", "1.b", "2.a"]


def test_couples_annale(exos):
    e = _ex(exos, "bac-c-2024-sn-pc-ex2")
    _, ps = qb.annale_pairs(e["ennonce_complet"], e["correction"])
    keys = [k for k, _, _ in ps]
    assert "1.1" in keys and "1.2" in keys
    q, a = next((q, a) for k, q, a in ps if k == "1.1")
    assert "nom systématique" in q and "butano" in a


@pytest.mark.parametrize("q,t", [
    ("Définir une base forte.", "definir"),
    ("Qu'appelle-t-on satellite géostationnaire ?", "definir"),
    ("Nommer le composé E.", "nommer"),
    ("Écrire l'équation-bilan de la réaction.", "equation"),
    ("Calculer la concentration $C_A$.", "calculer"),
    ("Montrer que $f'(x) = 2x$.", "montrer"),
    ("En déduire la valeur de $V_E$.", "deduire"),
    ("Justifier que la suite est croissante.", "justifier"),
    ("Quelle courbe correspond au dosage de l'acide fort ?", "identifier_courbe"),
    ("Dresser le tableau de variation de $f$.", "variations"),
    ("Résoudre dans $\\mathbb{C}$ l'équation.", "resoudre"),
    ("Discuter graphiquement suivant $m$ le nombre de solutions.", "discussion"),
    ("Tracer $(C)$.", "tracer"),
    ("Soit $g$ la fonction.", "autre"),
])
def test_types(q, t):
    assert qb.question_type(q) == t
    assert t in qb.QUESTION_TYPES


# ── Reconnaissance ───────────────────────────────────────────────────────────

def test_partie_d_une_annale_reconnue(exos, bank):
    e = _ex(exos, "bac-c-2024-sn-pc-ex2")
    en = _plain(e["ennonce_complet"])
    part = en[: en.index("(0,75 pt)") + 9]  # préambule + 1.1 + 1.2
    out = qb.match_questions(part, "C", bank=bank)
    ms = [q["match"] for q in out["questions"] if q["match"]]
    assert ms, out
    m = ms[0]
    assert m["id"] == e["id"] and m["key"] == "1.1"
    assert m["annee"] == 2024 and m["session"] == "normale" and m["serie"] == "C"
    assert m["officielle"] is True and "butano" in m["answer"]
    assert set(m) == {"id", "key", "annee", "session", "serie", "exercice_numero",
                      "question", "answer", "officielle", "score"}


def test_donnee_changee_pas_reconnue(exos, bank):
    e = _ex(exos, "bac-c-2024-sn-pc-ex2")
    en = _plain(e["ennonce_complet"])
    assert "330" in en
    out = qb.match_questions(en.replace("330", "340"), "C", bank=bank)
    assert not any(q["match"] for q in out["questions"])


def test_exclu_autre_serie_ou_matiere(exos, bank):
    e = _ex(exos, "bac-c-2024-sn-pc-ex2")
    en = _plain(e["ennonce_complet"])
    assert any(q["match"] for q in qb.match_questions(en, "C", bank=bank)["questions"])
    assert not any(q["match"] for q in qb.match_questions(en, "C", exclude_ids=[e["id"]], bank=bank)["questions"])
    assert not any(q["match"] for q in qb.match_questions(en, "C", "math", bank=bank)["questions"])
    # même sujet en série D (autre id) : jamais servi depuis la série C
    for q in qb.match_questions(en, "D", bank=bank)["questions"]:
        assert q["match"] is None or q["match"]["serie"] == "D"


def test_question_sans_donnees_pas_reconnue(bank):
    out = qb.match_questions("Calculer la vitesse de la réaction à $t = 15$ min.", "C", bank=bank)
    assert out["questions"][0]["match"] is None


def test_visibilite(exos, bank):
    e = _ex(exos, "bac-c-2024-sn-pc-ex2")
    en = _plain(e["ennonce_complet"])
    out = qb.match_questions(en, "C", bank=bank, visible=lambda x: False)
    assert not any(q["match"] for q in out["questions"])


def test_question_de_cours_reconnue_sur_le_concept(bank):
    out = qb.match_questions("Qu'appelle-t-on effet photoélectrique ?", "C", bank=bank)
    m = out["questions"][0]["match"]
    assert m and m["id"] == "bac-c-2024-sc-pc-ex6" and m["answer"].startswith("L'effet photoélectrique est")
    # concept différent : rien
    out = qb.match_questions("Définir l'effet Hall.", "C", bank=bank)
    assert out["questions"][0]["match"] is None


def test_non_officiels(exos):
    off = {e["id"]: e["correction_officielle"] for e in exos}
    assert off["bac-d-2026-sn-pc-ex3"] is False
    assert off["bac-c-2023-sn-pc-ex2"] is False
    assert off["bac-c-2023-sn-math-ex2"] is False
    assert off["bac-c-2013-sc-pc-ex5"] is False  # corrigé BacUp
    assert off["bac-c-2024-sn-pc-ex2"] is True
    assert off["bac-d-2023-sn-pc-ex2"] is True


def test_leave_one_out_aucune_fausse_reconnaissance(bank):
    """Un exercice retiré de l'index : aucune de ses questions à données n'est
    reconnue dans un autre exercice (échantillon ; mesure complète : --eval)."""
    by_id = {be.exo["id"]: be for be in bank.exercises}
    for be in bank.exercises[::6]:
        e = be.exo
        out = qb.match_questions(_plain(e["ennonce_complet"]), e["filiere_id"], exclude_ids=[e["id"]], bank=bank)
        for q in out["questions"]:
            m = q["match"]
            if m:
                it = next(i for i in by_id[m["id"]].questions if i.key == m["key"])
                assert it.cours, (e["id"], q["label"], m["id"], m["key"])


# ── Définitions ──────────────────────────────────────────────────────────────

def test_definitions_forme():
    assert len(defs.DEFINITIONS) >= 30
    for d in defs.DEFINITIONS:
        assert set(d) == {"concept", "mots_cles", "definition", "source", "officielle"}
        assert d["mots_cles"] and d["definition"].strip() and d["source"].strip()
        assert d["definition"].count(". ") <= 2, d["concept"]  # une ou deux phrases
        assert d["definition"].count("$") % 2 == 0
        if d["source"] == defs.BACUP:
            assert d["officielle"] is False


def test_base_forte_officielle():
    out = defs.find_definitions("1-1) Définir une base forte et une base faible.")
    assert [d["concept"] for d in out] == ["base forte et base faible"]
    d = out[0]
    assert d["officielle"] is True and "réagit totalement avec l'eau en donnant OH⁻" in d["definition"]
    assert "Kb" not in d["definition"] and "Brønsted" not in d["definition"]


def test_definitions_demandees_seulement():
    assert defs.find_definitions("On dose une base forte par un acide fort.") == []
    got = [d["concept"] for d in defs.find_definitions("Définir la vitesse volumique de la réaction.")]
    assert got == ["vitesse volumique de la réaction"]
    got = [d["concept"] for d in defs.find_definitions("Énoncer la loi de Lenz. Calculer i.")]
    assert got == ["loi de Lenz"]


def test_definitions_dans_la_reponse(bank):
    out = qb.match_questions("Définir une base forte et une base faible.", "D", bank=bank)
    assert out["questions"][0]["type"] == "definir"
    assert out["definitions"][0]["concept"] == "base forte et base faible"
    assert set(out["definitions"][0]) == {"concept", "definition", "source", "officielle"}


# ── CLI hors ligne ───────────────────────────────────────────────────────────

def test_cli_hors_ligne(tmp_path, exos):
    e = _ex(exos, "bac-c-2024-sn-pc-ex2")
    f = tmp_path / "exo.txt"
    f.write_text(_plain(e["ennonce_complet"]), encoding="utf-8")
    cmd = [sys.executable, str(ROOT / "scripts" / "questions_offline.py"), "--filiere", "C", "--text-file", str(f)]
    out = json.loads(subprocess.run(cmd, check=True, capture_output=True, text=True).stdout)
    assert set(out) == {"questions", "definitions"}
    assert any(q["match"] and q["match"]["id"] == e["id"] for q in out["questions"])
    out = json.loads(subprocess.run(cmd + ["--exclude", e["id"]], check=True, capture_output=True, text=True).stdout)
    assert not any(q["match"] for q in out["questions"])


# ── Route /catalog/questions ─────────────────────────────────────────────────

def test_route(tmp_path, exos):
    pytest.importorskip("fastapi")
    pytest.importorskip("httpx")
    from fastapi import FastAPI
    from fastapi.testclient import TestClient

    from admin_api import AdminStore
    from admin_chapters import PublicationsStore, RegistryStore, build_chapters_routers, chapter_key
    from admin_courses import CoursesStore

    e = dict(_ex(exos, "bac-c-2024-sn-pc-ex2"), chapitre="Chimie Organique", chapitres=[])
    e.pop("_module", None)
    unvalidated = dict(_ex(exos, "bac-c-2024-sn-pc-ex3"), validated_by_admin=False, chapitre="Chimie Organique")
    unvalidated.pop("_module", None)
    (tmp_path / "json_bac.json").write_text(json.dumps([e, unvalidated], ensure_ascii=False), encoding="utf-8")
    backups = tmp_path / "bk"
    store = AdminStore(json_path=tmp_path / "json_bac.json", backup_dir=backups)
    pubs = PublicationsStore(tmp_path / "publications.json", backups)
    reg = RegistryStore(tmp_path / "notions_registry.json", backups)
    courses = CoursesStore(path=tmp_path / "cours.json", backup_dir=backups)
    _, catalog = build_chapters_routers(store, courses, pubs, reg, api_key="k")
    app = FastAPI()
    app.include_router(catalog)
    cl = TestClient(app)
    body = {"filiere": "C", "text": _plain(e["ennonce_complet"])}

    assert cl.post("/catalog/questions", json=body).status_code == 401
    assert cl.post("/catalog/questions", json=body, headers={"X-Api-Key": "bad"}).status_code == 401
    H = {"X-Api-Key": "k"}
    assert cl.post("/catalog/questions", json={**body, "filiere": "X"}, headers=H).status_code == 400
    assert cl.post("/catalog/questions", json={**body, "matiere": "svt"}, headers=H).status_code == 400

    # chapitre en brouillon : aucune réponse servie
    r = cl.post("/catalog/questions", json=body, headers=H)
    assert r.status_code == 200
    assert not any(q["match"] for q in r.json()["questions"])

    pubs.save({chapter_key("C", "pc", "Chimie Organique"): {
        "filiere_id": "C", "matiere_id": "pc", "chapitre": "Chimie Organique", "status": "published"}})
    out = cl.post("/catalog/questions", json={**body, "matiere": "chimie"}, headers=H).json()
    assert any(q["match"] and q["match"]["id"] == e["id"] for q in out["questions"])
    assert all(q["type"] in qb.QUESTION_TYPES for q in out["questions"])
    # exercice non validé : jamais servi, même publié
    out = cl.post("/catalog/questions", json={"filiere": "C", "text": _plain(unvalidated["ennonce_complet"])},
                  headers=H).json()
    assert not any(q["match"] for q in out["questions"])
