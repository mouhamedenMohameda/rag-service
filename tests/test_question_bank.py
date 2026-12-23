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
                      "question", "answer", "officielle", "score", "donnees_identiques"}
    assert m["donnees_identiques"] is True
    assert out["chapitre"] == "Chimie Organique"
    assert out["methode"] and any("chimie organique" in l.lower() for l in out["methode"])


def test_donnee_changee_seules_les_questions_dependantes_perdues(exos, bank):
    e = _ex(exos, "bac-c-2024-sn-pc-ex2")
    en = _plain(e["ennonce_complet"])
    assert "330" in en
    out = qb.match_questions(en.replace("330", "340"), "C", bank=bank)
    by_key = {q["key"]: q["match"] for q in out["questions"]}
    assert by_key["1.3"] is None  # la masse 330 g est dans la question
    assert by_key["1.1"] and by_key["1.1"]["key"] == "1.1"  # nom : indépendant de la donnée
    assert by_key["1.1"]["donnees_identiques"] is False


def test_parties_I_et_II_pas_de_decalage(exos, bank):
    e = _ex(exos, "bac-d-2022-sn-math-ex4")
    out = qb.match_questions(_plain(e["ennonce_complet"]), "D", bank=bank)
    by_key = {q["key"]: q["match"] for q in out["questions"]}
    assert "I.2" in by_key and "II.2.b" in by_key
    for k, m in by_key.items():
        if m:
            assert m["id"] == e["id"] and m["key"] == k, (k, m["key"])
    assert by_key["II.2.b"] and "tableau" in by_key["II.2.b"]["question"].lower()


def test_ligne_generique_sans_contexte_pas_reconnue(bank):
    t = "1. a) Calculer $\\lim_{x\\to-\\infty} f(x)$ et $\\lim_{x\\to-\\infty} \\dfrac{f(x)}{x}$ puis interpréter graphiquement."
    out = qb.match_questions(t, "D", bank=bank)
    assert out["questions"][0]["match"] is None


def test_bruit_ocr(exos, bank):
    """Photo mal lue : $ perdus, accents perdus, « 1.1. » → « 1-1 »."""
    import unicodedata
    e = _ex(exos, "bac-c-2024-sn-pc-ex2")
    t = _plain(e["ennonce_complet"]).replace("$", "").replace("1.1.", "1-1")
    t = "".join(c for c in unicodedata.normalize("NFD", t) if unicodedata.category(c) != "Mn")
    out = qb.match_questions(t, "C", bank=bank)
    m = next(q["match"] for q in out["questions"] if q["key"] == "1.1")
    assert m and m["id"] == e["id"] and m["key"] == "1.1"


def test_qcm_en_tableau_et_en_liste():
    t = ("Pour chaque question, indiquer la réponse exacte.\n"
         "| N° | Question | A | B | C |\n|---|---|---|---|---|\n"
         "| 1 | La limite de $f$ en $+\\infty$ est | $0$ | $1$ | $+\\infty$ |\n"
         "| 2 | La dérivée de $f$ est | $e^x$ | $xe^x$ | $1$ |\n")
    _, qs = qb.split_student(t)
    assert [q.key for q in qs] == ["1", "2"]
    assert all(qb.question_type(q.text) == "qcm" for q in qs)
    _, qs = qb.split_student("1. La limite est : A) 0 ; B) 1 ; C) 2.\n2. La dérivée est : A) 1 ; B) x ; C) 0.")
    assert [q.key for q in qs] == ["1", "2"]


def test_numero_apres_titre_et_figure():
    _, qs = qb.split_student("Exercice 2 — 1-1 Définir une base forte.")
    assert [(q.label, q.key) for q in qs] == [("1-1", "1.1")]
    _, qs = qb.split_student("1. On considère le circuit (fig. 1). Calculer I.\n2. Calculer U.")
    assert [q.key for q in qs] == ["1", "2"]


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


def test_question_de_cours_servie_par_les_definitions(bank):
    out = qb.match_questions("Qu'appelle-t-on effet photoélectrique ?", "C", bank=bank)
    assert [d["concept"] for d in out["definitions"]] == ["effet photoélectrique"]
    assert out["definitions"][0]["officielle"] is True
    # concept différent : rien
    out = qb.match_questions("Définir l'effet Hall.", "C", bank=bank)
    assert out["questions"][0]["match"] is None and out["definitions"] == []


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
        excl = [x["id"] for x in exos_same_group(bank, be)]
        out = qb.match_questions(_plain(e["ennonce_complet"]), e["filiere_id"], exclude_ids=excl, bank=bank)
        for q in out["questions"]:
            m = q["match"]
            if m:  # seule une réponse identique peut venir d'un autre sujet
                own = next((i for i in be.questions if i.key == q["key"]), None)
                it = next(i for i in by_id[m["id"]].questions if i.key == m["key"])
                assert own is not None and qb._same_answer(own.answer, it.answer), (e["id"], q["label"], m["id"])


def exos_same_group(bank, be):
    return [x.exo for x in bank.exercises if bank.same_group(x.exo, be.exo)]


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
    assert [d["concept"] for d in out] == ["base forte", "base faible"]
    d = out[0]
    assert d["officielle"] is True and "réagit totalement avec l'eau en donnant OH⁻" in d["definition"]
    assert "Kb" not in d["definition"] and "Brønsted" not in d["definition"]


def test_definition_demandee_a_moitie():
    assert [d["concept"] for d in defs.find_definitions("Définir un acide faible.")] == ["acide faible"]
    assert [d["concept"] for d in defs.find_definitions("Définir une base faible.")] == ["base faible"]


def test_definitions_exclues_avec_l_exercice():
    q = "Définir l'effet photoélectrique."
    assert defs.find_definitions(q)[0]["source"] == "bac-c-2024-sc-pc-ex6"
    d = defs.find_definitions(q, exclude=["bac-c-2024-sc-pc-ex6"])
    assert d and d[0]["source"] != "bac-c-2024-sc-pc-ex6"
    every = {x["source"] for x in defs.DEFINITIONS if x["concept"] == "effet photoélectrique"}
    assert defs.find_definitions(q, exclude=every - {defs.BACUP}) [0]["source"] == defs.BACUP


@pytest.mark.parametrize("q,concept", [
    ("Énoncer la deuxième loi de Newton.", "deuxième loi de Newton"),
    ("Énoncer la 2e loi de Newton.", "deuxième loi de Newton"),
    ("Énoncer le théorème du centre d'inertie.", "théorème du centre d'inertie"),
    ("Énoncer le théorème de l'énergie cinétique.", "théorème de l'énergie cinétique"),
    ("Énoncer la loi de Faraday.", "loi de Faraday"),
    ("Énoncer la troisième loi de Kepler.", "troisième loi de Kepler"),
    ("Énoncer la loi de décroissance radioactive.", "loi de décroissance radioactive"),
])
def test_lois_et_theoremes(q, concept):
    got = defs.find_definitions(q)
    assert [d["concept"] for d in got] == [concept], got
    if got[0]["source"] == defs.BACUP:
        assert got[0]["officielle"] is False


def test_officielle_seulement_pour_un_corrige_officiel(exos):
    off = {e["id"]: e["correction_officielle"] for e in exos}
    for d in defs.DEFINITIONS:
        if d["source"] in off:
            assert d["officielle"] == (off[d["source"]] is not False), d["concept"]


def test_definitions_demandees_seulement():
    assert defs.find_definitions("On dose une base forte par un acide fort.") == []
    got = [d["concept"] for d in defs.find_definitions("Définir la vitesse volumique de la réaction.")]
    assert got == ["vitesse volumique de la réaction"]
    got = [d["concept"] for d in defs.find_definitions("Énoncer la loi de Lenz. Calculer i.")]
    assert got == ["loi de Lenz"]


def test_definitions_dans_la_reponse(bank):
    out = qb.match_questions("Définir une base forte et une base faible.", "D", bank=bank)
    assert out["questions"][0]["type"] == "definir"
    assert [d["concept"] for d in out["definitions"]] == ["base forte", "base faible"]
    assert set(out["definitions"][0]) == {"concept", "definition", "source", "officielle"}


# ── CLI hors ligne ───────────────────────────────────────────────────────────

def test_cli_hors_ligne(tmp_path, exos):
    e = _ex(exos, "bac-c-2024-sn-pc-ex2")
    f = tmp_path / "exo.txt"
    f.write_text(_plain(e["ennonce_complet"]), encoding="utf-8")
    cmd = [sys.executable, str(ROOT / "scripts" / "questions_offline.py"), "--filiere", "C", "--text-file", str(f)]
    out = json.loads(subprocess.run(cmd, check=True, capture_output=True, text=True).stdout)
    assert {"questions", "definitions"} <= set(out)
    assert "chapitre" in out and isinstance(out["methode"], list)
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
    assert cl.post("/catalog/questions", json={**body, "matiere": "bio"}, headers=H).status_code == 400
    # SVT : acceptée ; seulement les sujets vérifiés contre leur PDF ; réponse si corrigé
    import svt_sujets
    # un exercice à questions numérotées (certains ne sont qu'un tableau à compléter)
    sv = next(r for r in svt_sujets.rows()
              if sum(q.kind == "q" for q in qb.split_student(r["ennonce_complet"])[1]) >= 2)
    r = cl.post("/catalog/questions", json={"filiere": sv["filiere_id"], "text": sv["ennonce_complet"],
                                             "matiere": "svt"}, headers=H)
    assert r.status_code == 200
    qs = r.json()["questions"]
    assert any(q["tombee"] and q["tombee"]["id"] == sv["id"] for q in qs)
    # Réponse servie seulement depuis le corrigé (content/svt_corriges), quand il en a une
    assert all(q["match"]["id"] == sv["id"] for q in qs if q["match"])
    assert any(q["match"] for q in qs) == bool((sv.get("correction") or "").strip())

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


def test_donnee_changee_reponse_chiffree_jamais_servie(exos, bank):
    """Donnée de l'élève ≠ annale : aucune réponse chiffrée de l'annale n'est servie
    (elle porterait les anciens chiffres)."""
    e = _ex(exos, "bac-c-2024-sn-pc-ex2")
    out = qb.match_questions(_plain(e["ennonce_complet"]).replace("330", "340"), "C", bank=bank)
    for q in out["questions"]:
        m = q["match"]
        if m and not m["donnees_identiques"]:
            assert not qb._numeric_answer(m["answer"]), (q["key"], m["answer"][:80])


def test_reponse_chiffree():
    assert qb._numeric_answer("$T_0 = 20$ ms")
    assert qb._numeric_answer("$n = 3{,}75$ mol")
    assert not qb._numeric_answer("Chaîne de 4 atomes de carbone : **acide butanoïque**.")
    assert not qb._numeric_answer("$CH_3COOH + H_2O$")


# ── Badge « tombée au bac » : champ tombee ──────────────────────────────────

def test_tombee_question_reconnue(exos, bank):
    e = _ex(exos, "bac-c-2024-sn-pc-ex2")
    out = qb.match_questions(_plain(e["ennonce_complet"]), "C", bank=bank)
    q = next(q for q in out["questions"] if q["key"] == "1.1")
    t = q["tombee"]
    assert set(t) == {"id", "key", "annee", "session", "serie", "exercice_numero", "donnees_identiques"}
    assert t["id"] == e["id"] and t["key"] == "1.1" and t["annee"] == 2024
    assert t["session"] == "normale" and t["serie"] == "C" and t["donnees_identiques"] is True
    assert "answer" not in t and "question" not in t
    # même annale que la réponse servie
    for q in out["questions"]:
        if q["match"]:
            assert q["tombee"] and q["tombee"]["id"] == q["match"]["id"] and q["tombee"]["key"] == q["match"]["key"]


def test_tombee_meme_quand_la_reponse_chiffree_est_retenue(exos, bank):
    """Donnée changée : la réponse chiffrée n'est pas servie, mais la question
    reste reconnue (badge « même question, avec d'autres données »)."""
    e = _ex(exos, "bac-d-2017-sn-math-ex1")
    en = _plain(e["ennonce_complet"])
    assert "150" in en
    out = qb.match_questions(en.replace("150", "151"), "D", bank=bank)
    retenues = [q for q in out["questions"] if q["tombee"] and not q["match"]]
    assert retenues, [(q["key"], bool(q["match"]), bool(q["tombee"])) for q in out["questions"]]
    for q in retenues:
        assert q["tombee"]["donnees_identiques"] is False and q["tombee"]["id"] == e["id"]
    # question qui contient la donnée changée : ni réponse, ni badge
    e = _ex(exos, "bac-c-2024-sn-pc-ex2")
    out = qb.match_questions(_plain(e["ennonce_complet"]).replace("330", "340"), "C", bank=bank)
    q13 = next(q for q in out["questions"] if q["key"] == "1.3")
    assert q13["match"] is None and q13["tombee"] is None


def test_tombee_absente_sans_reconnaissance(bank):
    out = qb.match_questions("Calculer la vitesse de la réaction à $t = 15$ min.", "C", bank=bank)
    assert out["questions"][0]["tombee"] is None
