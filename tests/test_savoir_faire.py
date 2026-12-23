"""Savoir-faire des annales : taxonomie, rattachement des questions, API admin.

Données : les annales de content/ (comme test_question_bank) et le registre
des notions du dépôt. Lancer depuis rag-service/ :
    python -m pytest tests/test_savoir_faire.py -q
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from fastapi import FastAPI  # noqa: E402
from fastapi.testclient import TestClient  # noqa: E402

import question_bank  # noqa: E402
import savoir_faire as sf  # noqa: E402
from admin_api import AdminStore  # noqa: E402
from admin_chapters import RegistryStore  # noqa: E402

KEY = "test-key"
H = {"X-Api-Key": KEY}


@pytest.fixture(scope="module")
def exos():
    return question_bank.load_content_exercises()


@pytest.fixture(scope="module")
def bank(exos):
    return question_bank.QuestionBank(exos)


@pytest.fixture(scope="module")
def tax():
    return sf.Taxonomy(sf.load_base("math"))


# ─── Taxonomie ──────────────────────────────────────────────────────────────


def test_taxonomie_coherente(tax):
    data = sf.load_base("math")
    ids = [s["id"] for s in data["skills"]]
    assert len(ids) == len(set(ids))
    assert 80 <= len(ids) <= 130, "une centaine de savoir-faire en maths"
    assert all(s.get("statut") == "valide" for s in data["skills"]), "relus face au programme"
    for s in data["skills"]:
        assert s["chapitre"] in data["chapitres"], s["id"]
        assert s["motifs"], s["id"]
    for nid, sk in data["notions"].items():
        assert all(x in tax.skills for x in sk), nid
    # Toutes les notions de maths du registre du dépôt sont classées
    reg = json.loads((ROOT / "notions_registry.json").read_text(encoding="utf-8"))
    maths = [n for n, e in reg.items() if sf.matiere_of_notion(n, e) == "math"]
    sans = [n for n in maths if not tax.notion_skills(n, reg[n].get("label", ""))[0]]
    assert not sans


@pytest.mark.parametrize("texte,attendu", [
    ("Montrer, à l'aide d'une intégration par parties, que $I_{n+1} = (n+1)I_n - 1$.", "math.in.ipp"),
    ("Dresser le tableau de variation de $f$.", "math.fn.variations"),
    ("Montrer que la suite $(U_n)$ est convergente et calculer sa limite.", "math.su.limite"),
    ("Résoudre dans $\\mathbb{Z}^2$ l'équation diophantienne $17x - 6y = 1$.", "math.ar.diophantienne"),
    ("Montrer que $f$ est une symétrie glissante et donner sa forme réduite.", "math.si.isometries"),
    ("Calculer $\\displaystyle\\lim_{x \\to +\\infty} f(x)$.", "math.fn.limites"),
    ("Déterminer le plus petit entier naturel $p$ vérifiant $V_p \\geq 2020$.", "math.su.seuil"),
    ("La probabilité $p_A(B)$ est :", "math.pr.conditionnelle"),
    ("Calculer $P(1)$ et en déduire les solutions de l'équation $P(z) = 0$.", "math.cx.polynome"),
])
def test_classement(tax, texte, attendu):
    assert attendu in tax.classify(texte)


def test_limite_de_suite_n_est_pas_limite_de_fonction(tax):
    r = tax.classify("Montrer que la suite $(U_n)$ est convergente et calculer sa limite.")
    assert "math.fn.limites" not in r


def test_remap_par_chapitre(tax):
    t = "Montrer que le triangle $ABC$ est rectangle isocèle."
    assert "math.ge.configurations" in tax.classify(t)
    assert "math.cx.geometrie" in tax.classify(t, "Nombres complexes")


def test_generique_seulement_si_rien_d_autre(tax):
    assert tax.classify("Soit la suite $(u_n)$.") == ["math.su.general"]
    assert "math.su.general" not in tax.classify("Calculer la somme des termes de la suite géométrique.")


# ─── Questions des annales ──────────────────────────────────────────────────


def test_couverture_des_questions(bank, tax):
    links = sf.link_questions(bank, tax)
    assert len(links) > 2000
    src = Counter(ln.source for ln in links)
    direct = src["motifs"] / len(links)
    total = 1 - src["aucun"] / len(links)
    assert direct >= 0.93, src
    assert total == 1.0, src  # questions restantes classées à la main dans maths.json
    # Chaque question ne pointe que vers des savoir-faire actifs
    assert all(s in tax.skills for ln in links for s in ln.skills)


@pytest.mark.parametrize("texte,attendu,absent", [
    ("calculer l'aire du domaine plan limité par la courbe (C) et l'axe des abscisses.", "math.in.aire", "math.fn.limites"),
    ("Montrer que $f(\\alpha) = \\dfrac{2(1-\\alpha)^2}{\\alpha}$.", "math.fn.tvi", None),
    ("Résoudre l'équation différentielle (E) : $y'' - 4y' + 3y = 0$.", "math.ed.second-ordre", "math.ed.premier-ordre"),
    ("Déterminer deux entiers relatifs u et v tels que 25u + 9v = 1 ; en déduire une solution particulière (x ; y).",
     "math.ar.diophantienne", "math.ed.second-membre"),
    ("Faire une figure illustrant les données précédentes.", "math.ge.figure", None),
    ("Calculer $\\lim\\limits_{x \\to +\\infty} f(x)$ et interpréter graphiquement.", "math.fn.limites", None),
])
def test_relecture(tax, texte, attendu, absent):
    r = tax.classify(texte)
    assert attendu in r
    assert absent not in r


def test_seulement_par_chapitre(tax):
    t = "Montrer que pour tout réel $x > -1$ : $\\ln(1 + x) \\le x$."
    assert "math.fn.inegalite" in tax.classify(t, "Fonctions Logarithmes et Exponentielles")
    assert "math.fn.inegalite" not in tax.classify(t, "Nombres complexes")


def test_heritage_meme_numero():
    prev = [("3.a", ["math.su.limite"]), ("4.a", ["math.in.ipp"])]
    assert sf._inherit("4.b", prev) == ["math.in.ipp"]
    assert sf._inherit("3.c", prev[:1]) == ["math.su.limite"]
    assert sf._inherit("5", prev) == []


def test_sujet():
    assert sf.sujet_of("bac-c-2013-sn-math-ex4") == "bac-c-2013-sn-math"


# ─── Physique-chimie et SVT ─────────────────────────────────────────────────


@pytest.fixture(scope="module")
def tax_pc():
    return sf.Taxonomy(sf.load_base("pc"))


@pytest.fixture(scope="module")
def tax_svt():
    return sf.Taxonomy(sf.load_base("svt"))


@pytest.mark.parametrize("matiere,mini,maxi", [("pc", 55, 80), ("svt", 35, 55)])
def test_taxonomie_pc_svt(matiere, mini, maxi):
    data = sf.load_base(matiere)
    tax = sf.Taxonomy(data)
    ids = [s["id"] for s in data["skills"]]
    assert len(ids) == len(set(ids))
    assert mini <= len(ids) <= maxi
    assert all(i.startswith(matiere + ".") for i in ids)
    assert all(s.get("statut") == "valide" for s in data["skills"]), "relus face au programme"
    for s in data["skills"]:
        assert s["chapitre"] in data["chapitres"], s["id"]
        assert s["motifs"], s["id"]
    for nid, sk in data["notions"].items():
        assert sk and all(x in tax.skills for x in sk), nid
    for key, sk in data["questions"].items():
        assert all(x in tax.skills for x in sk), key


def test_notions_pc_svt_rangees_une_fois(tax_pc, tax_svt):
    """Chaque notion de PC ou de SVT du registre est classée dans une seule des deux matières."""
    reg = json.loads((ROOT / "notions_registry.json").read_text(encoding="utf-8"))
    for nid, e in reg.items():
        if sf.matiere_of_notion(nid, e) not in ("pc", "svt"):
            continue
        dans = [t for t in (tax_pc, tax_svt) if t.owns(nid, e)]
        assert len(dans) == 1, nid
        assert dans[0].notion_skills(nid, e.get("label", ""))[0], nid
    # Notions rangées dans la mauvaise matière par le registre
    assert tax_svt.owns("pc.regulation-de-la-fsh-par-gnrh-et-testosterone")
    assert not tax_pc.owns("pc.regulation-de-la-fsh-par-gnrh-et-testosterone")
    assert tax_pc.owns("svt.courant-induit-et-sens-du-courant")


@pytest.mark.parametrize("texte,attendu,absent", [
    ("Calculer la constante de temps $\\tau$ du dipôle RC.", "pc.rlc.transitoire", None),
    ("Écrire l'équation de la désintégration du polonium 210.", "pc.nucleaire.desintegrations", None),
    ("Calculer le $pK_a$ du couple acide/base.", "pc.acide-base.pka", None),
    ("Déterminer la célérité de l'onde le long de la corde.", "pc.ondes.propagation", None),
    ("Calculer la période de révolution du satellite.", "pc.gravitation.periode-kepler", "pc.oscillateurs.periode"),
    ("Calculer la vitesse de la réaction à l'instant t = 3,5 h.", "pc.cinetique.vitesse", "pc.newton.cinematique"),
    ("Calculer les intensités du courant induit dans le cadre.", "pc.induction.fem", None),
])
def test_classement_pc(tax_pc, texte, attendu, absent):
    r = tax_pc.classify(texte)
    assert attendu in r
    assert absent not in r


@pytest.mark.parametrize("texte,attendu,absent", [
    ("Analysez l'arbre généalogique et précisez si l'allèle responsable est dominant ou récessif.",
     "svt.gen.genealogie", None),
    ("Décrivez les phases du potentiel d'action enregistré.", "svt.neu.potentiels", None),
    ("Expliquez le rôle de la progestérone sur l'endomètre.", "svt.rep.cycles", None),
    ("Définir une nappe captive.", "svt.geo.eaux", None),
    ("Vitesse de l'influx sur les fibres nerveuses F1 et F2.", "svt.neu.propagation", "svt.gen.monohybridisme"),
])
def test_classement_svt(tax_svt, texte, attendu, absent):
    r = tax_svt.classify(texte)
    assert attendu in r
    assert absent not in r


def test_couverture_pc(bank, tax_pc):
    links = sf.link_questions(bank, tax_pc)
    assert len(links) > 500
    src = Counter(ln.source for ln in links)
    assert src["motifs"] / len(links) >= 0.9, src
    assert src["aucun"] == 0, src


def test_couverture_svt(tax_svt):
    import svt_sujets
    links = sf.link_questions(question_bank.QuestionBank(svt_sujets.with_verified_svt([])), tax_svt)
    assert len(links) > 2000
    src = Counter(ln.source for ln in links)
    assert src["motifs"] / len(links) >= 0.88, src
    assert src["aucun"] == 0, src


def test_heritage_dans_l_exercice(tax_svt):
    def ln(key, skills, source):
        return sf.QuestionLink(exo={}, key=key, question="", skills=skills, source=source)
    links = [ln("1", ["svt.neu.reflexe"], "motifs"), ln("2", ["svt.meth.analyse"], "motifs"),
             ln("3", [], "aucun"), ln("3.b", ["svt.neu.synapse"], "motifs"), ln("4", ["svt.meth.analyse"], "herite")]
    sf._inherit_from_exercise(links, tax_svt)
    assert links[2].skills == ["svt.neu.synapse"] and links[2].source == "herite"  # question suivante du même numéro
    assert links[4].skills in (["svt.neu.reflexe"], ["svt.neu.synapse"])  # savoir-faire propre à l'exercice


# ─── Corrections de l'admin ─────────────────────────────────────────────────


def test_corrections_admin_passent_avant(bank):
    base = sf.load_base("math")
    edits = {
        "skills": {"math.in.ipp": {"label": "IPP", "statut": "valide"},
                   "math.in.changement-variable": {"fusionne_dans": "math.in.calcul"}},
        "notions": {next(iter(base["notions"])): ["math.ar.pgcd"]},
    }
    tax = sf.Taxonomy(base, edits)
    assert tax.skills["math.in.ipp"].label == "IPP"
    assert tax.skills["math.in.ipp"].statut == "valide"
    assert tax.resolve("math.in.changement-variable") == "math.in.calcul"
    assert "math.in.changement-variable" not in {s.id for s in tax.active()}
    assert tax.classify("par changement de variable $x = \\tan t$") == ["math.in.calcul"]
    nid = next(iter(base["notions"]))
    assert tax.notion_skills(nid) == (["math.ar.pgcd"], "admin")


# ─── API ────────────────────────────────────────────────────────────────────


@pytest.fixture()
def client(tmp_path, exos, bank):
    (tmp_path / "json_bac.json").write_text(json.dumps(exos, ensure_ascii=False), encoding="utf-8")
    (tmp_path / "notions_registry.json").write_bytes((ROOT / "notions_registry.json").read_bytes())
    backups = tmp_path / "json_backups"
    store = AdminStore(json_path=tmp_path / "json_bac.json", backup_dir=backups)
    reg = RegistryStore(tmp_path / "notions_registry.json", backups)
    edits = sf.EditsStore(tmp_path / "savoir_faire_edits.json", backups)
    app = FastAPI()
    app.include_router(sf.build_savoir_faire_router(store, reg, edits, api_key=KEY, bank_getter=lambda _s: bank))
    return TestClient(app), tmp_path


def test_api(client):
    cl, tmp = client
    assert cl.get("/admin/savoir-faire").status_code == 401
    r = cl.get("/admin/savoir-faire", headers=H)
    assert r.status_code == 200, r.text
    ov = r.json()
    chap = {c["chapitre"] for c in ov["chapitres"]}
    assert "Nombres complexes" in chap and "Intégration et Primitives" in chap
    assert ov["totaux"]["notions_sans"] == 0
    ipp = next(s for c in ov["chapitres"] for s in c["skills"] if s["id"] == "math.in.ipp")
    assert ipp["questions"] > 10 and ipp["sujets"] > 5 and ipp["notions"] > 5

    d = cl.get("/admin/savoir-faire/detail", params={"id": "math.in.ipp"}, headers=H).json()
    assert d["skill"]["chapitre"] == "Intégration et Primitives"
    assert d["notions"] and d["questions"]
    q = d["questions"][0]

    # Renommer et remettre en « proposé »
    assert ipp["statut"] == "valide"
    assert cl.put("/admin/savoir-faire/skill", json={"id": "math.in.ipp", "label": "Intégrer par parties",
                                                      "statut": "propose"}, headers=H).status_code == 200
    assert cl.put("/admin/savoir-faire/skill", json={"id": "math.in.ipp", "statut": "bof"},
                  headers=H).status_code == 400
    # Corriger une question, puis une notion
    r = cl.put("/admin/savoir-faire/question", json={"exo_id": q["exo_id"], "key": q["key"],
                                                    "skills": ["math.in.calcul"]}, headers=H)
    assert r.status_code == 200, r.text
    assert cl.put("/admin/savoir-faire/question", json={"exo_id": "x", "key": "1", "skills": []},
                  headers=H).status_code == 404
    nid = d["notions"][0]["id"]
    assert cl.put("/admin/savoir-faire/notion", json={"notion_id": nid, "skills": ["math.in.calcul"]},
                  headers=H).status_code == 200
    assert cl.put("/admin/savoir-faire/notion", json={"notion_id": nid, "skills": ["math.nimporte"]},
                  headers=H).status_code == 400
    d2 = cl.get("/admin/savoir-faire/detail", params={"id": "math.in.calcul"}, headers=H).json()
    assert any(x["exo_id"] == q["exo_id"] and x["key"] == q["key"] and x["source"] == "admin"
               for x in d2["questions"])
    assert any(n["id"] == nid and n["source"] == "admin" for n in d2["notions"])

    # Créer, fusionner
    r = cl.post("/admin/savoir-faire/skill", json={"chapitre": "Coniques", "label": "Tracer une ellipse"}, headers=H)
    new_id = r.json()["id"]
    assert new_id.startswith("math.co.")
    assert cl.post("/admin/savoir-faire/merge", json={"source": new_id, "target": "math.co.general"},
                   headers=H).status_code == 200
    assert cl.get("/admin/savoir-faire/detail", params={"id": new_id}, headers=H).status_code == 409
    ov2 = cl.get("/admin/savoir-faire", headers=H).json()
    assert ov2["totaux"]["valides"] == ov2["totaux"]["skills"] - 1
    assert all(s["id"] != new_id for c in ov2["chapitres"] for s in c["skills"])

    saved = json.loads((tmp / "savoir_faire_edits.json").read_text(encoding="utf-8"))
    assert saved["math"]["skills"]["math.in.ipp"]["statut"] == "propose"

    ac = cl.get("/admin/savoir-faire/a-classer", headers=H).json()
    assert ac["notions"] == [] and ac["questions_total"] == 0
    assert cl.get("/admin/savoir-faire", params={"matiere": "anglais"}, headers=H).status_code == 404


def test_api_pc_et_svt(client):
    cl, _tmp = client
    for m, chapitre in (("pc", "Cinétique chimique"), ("svt", "Neurophysiologie")):
        ov = cl.get("/admin/savoir-faire", params={"matiere": m}, headers=H).json()
        assert ov["matiere"] == m
        assert chapitre in {c["chapitre"] for c in ov["chapitres"]}
        assert ov["totaux"]["notions_sans"] == 0
        assert ov["totaux"]["valides"] == ov["totaux"]["skills"]
    # Une notion de SVT notée « pc. » dans le registre se range en SVT, pas en PC
    nid = "pc.regulation-de-la-fsh-par-gnrh-et-testosterone"
    d = cl.get("/admin/savoir-faire/detail", params={"id": "svt.rep.hormones-homme", "matiere": "svt"}, headers=H).json()
    assert any(n["id"] == nid for n in d["notions"])
    ac = cl.get("/admin/savoir-faire/a-classer", params={"matiere": "pc"}, headers=H).json()
    assert nid not in {n["id"] for n in ac["notions"]}
    assert ac["questions_total"] == 0
