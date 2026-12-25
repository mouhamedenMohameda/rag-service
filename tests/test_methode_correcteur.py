"""Forme du correcteur (content/methode_correcteur.py) : habitudes des correcteurs
du bac mauritanien par matière (docs/habitudes-correcteurs.md).

Lancer depuis rag-service/ :  python -m pytest -q tests/test_methode_correcteur.py
"""
import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "content"))
sys.path.insert(0, str(ROOT / "scripts"))

import question_bank as qb  # noqa: E402
import svt_sujets  # noqa: E402
import methode_correcteur as mc  # noqa: E402


# ─── Types de questions de SVT ──────────────────────────────────────────────

@pytest.mark.parametrize("question, attendu", [
    ("La parathormone assure : a- la baisse de la calcémie ; b- l'augmentation de la glycémie ; c- la baisse de l'insulinémie ; d- l'augmentation de la calcémie.", "qcm"),
    ("Quels sont les allèles des gènes (A) et (B) portés par le parent brun ?", "genetique"),
    ("Déterminez si le gène est porté ou non par un chromosome sexuel. Justifiez votre réponse.", "genetique"),
    ("Précisez les génotypes des parents et celui de la F1.", "genetique"),
    ("Légendez les figures, donnez-leur un titre.", "legender"),
    ("Définir le réflexe inné. (0.5pt)", "definir"),
    ("Analysez le document 2 puis déduisez le rôle de l'hormone.", "analyser"),
    ("Comparez les enregistrements a et b. (0.5pt)", "analyser"),
    ("Expliquez l'origine probable de la stérilité de cette femme.", "expliquer"),
    ("Proposez deux hypothèses concernant le mode d'action de la substance X.", "hypothese"),
    ("Que pouvez-vous en déduire concernant la structure de ce nerf ?", "deduire"),
    ("Calculez la ou les vitesses de l'influx nerveux.", "calculer"),
    ("Identifiez les hormones X et Y.", "nommer"),
    ("Schématisez la synapse.", "schematiser"),
    ("Complétez le tableau 1.", "completer"),
])
def test_svt_question_type(question, attendu):
    assert mc.svt_question_type(question) == attendu


_BAREME = re.compile(r"\(\s*\d+(?:[.,]\s*\d+)?\s*p(?:ts?|oints?)?\s*\)", re.I)


def test_types_svt_couvrent_les_sujets():
    """Presque toutes les questions notées (« (1 pt) ») des sujets de SVT vérifiés
    ont un type ; « autre » reste pour les fragments (« III2 soit atteint »)."""
    types = []
    for e in svt_sujets.rows():
        _, sqs = qb.split_student(e["ennonce_complet"])
        types += [mc.svt_question_type(q.text) for q in sqs if q.kind == "q" and _BAREME.search(q.text)]
    assert len(types) > 1500
    assert set(types) <= set(mc.SVT_TYPES)
    assert types.count("autre") / len(types) < 0.06
    # chaque type qui a une forme existe dans la liste des types
    assert set(mc.SVT_FORMES) <= set(mc.SVT_TYPES)


# ─── Exemples : texte réel des corrigés officiels ───────────────────────────

_SRC_SVT = re.compile(r"\(corrigé officiel ([CD]) (\d{4}) (SN|SC), ex\. (\d+), ([^)]+)\)$")


def _norm_ws(s):
    return re.sub(r"\s+", " ", s).strip()


@pytest.mark.parametrize("t", sorted(mc.SVT_FORMES))
def test_exemples_svt_officiels_verbatim(t):
    """Un exemple donné comme « corrigé officiel » est copié du corrigé officiel."""
    forme, ex = mc.SVT_FORMES[t]
    m = _SRC_SVT.search(ex)
    if not m:
        assert "officiel" not in ex
        return
    serie, annee, session, num, _q = m.groups()
    corr = svt_sujets.parse_corrige(svt_sujets.CORRIGES_DIR / f"SVT_{serie}_{annee}_{session.lower()}.md")
    exo = corr["exercices"][int(num)]
    assert exo["source"] == "officiel", (t, m.group(0))
    cite = re.search(r"« (.+) »", ex).group(1)
    texte = _norm_ws(exo["texte"].replace("**", ""))
    for part in cite.split("…"):
        assert _norm_ws(part).strip(" .") in texte, (t, part)


_SRC_MATHS = re.compile(r"\(corrigé officiel (bac-c-20(?:0\d|10)-s[nc]-math-ex\d+), ([^)]+)\)$")


def _exemples_maths():
    out = [(k, v[1]) for k, v in mc.PAIRES.items() if "corrigé officiel bac-" in v[1] and "-math-ex" in v[1]]
    out += [(rx, ex) for rx, _l, ex in mc.MOTIFS["math"] if ex]
    return out


@pytest.mark.parametrize("k, ex", _exemples_maths(), ids=lambda x: str(x)[:30])
def test_exemples_maths_officiels_existent(k, ex):
    """Un exemple de maths « corrigé officiel » vient d'un exercice transcrit des
    corrigés officiels IPN (C 2001-2010) et sa question y a une réponse."""
    import corrections_c_2001_2009 as c01
    import corrections_c_2010_sc as c10c
    import corrections_c_2010_sn as c10n

    m = _SRC_MATHS.search(ex)
    assert m, ex
    eid, q = m.groups()
    corr = {**c01.CORRECTIONS, **c10c.CORRECTIONS, **c10n.CORRECTIONS}
    assert eid in corr, eid
    label = q.split(",")[0].strip()
    # « 2.b » → « **2. … b)** » : la question est numérotée dans le corrigé
    head = label.split(".")[0]
    assert re.search(rf"\*\*{re.escape(head)}\.", corr[eid]["correction"]), (eid, label)


_SRC_PC = re.compile(r"\(corrigé officiel (bac-[cd]-20\d\d-s[nc]-pc-ex\d+), ([^)]+)\)$")


def _exemples_pc():
    out = [(k, v[1]) for k, v in mc.PAIRES.items() if "corrigé officiel bac-" in v[1] and "-pc-ex" in v[1]]
    out += [(rx, ex) for rx, _l, ex in mc.MOTIFS["pc"] if ex]
    return out


@pytest.mark.parametrize("k, ex", _exemples_pc(), ids=lambda x: str(x)[:30])
def test_exemples_pc_officiels_existent(k, ex):
    """Un exemple de PC « corrigé officiel » vient d'un corrigé transcrit des
    annales de l'IPN (content/pc_corriges_AAAA.py), et la question y est corrigée."""
    import importlib

    import habitudes_correcteurs as hc

    m = _SRC_PC.search(ex)
    assert m, ex
    eid, q = m.groups()
    assert hc._pc_origines().get(eid) is True, eid
    mod = importlib.import_module(f"pc_corriges_{eid.split('-')[2]}")
    corr = mod.CORRECTIONS[eid]
    assert not corr["note"].startswith("Corrigé BacUp"), eid
    head = q.split(",")[0].strip().split(".")[0]
    assert re.search(rf"\*\*{re.escape(head)}[.)]", corr["correction"]), (eid, q)


# ─── Méthode servie par la matière ──────────────────────────────────────────

def test_principes_par_matiere():
    assert all(len(mc.principes(m)) == 5 for m in ("math", "svt", "pc"))
    assert mc.principes(None) == [] and mc.principes("autre") == []
    assert all(len(l) < 260 for m in ("math", "svt", "pc") for l in mc.principes(m))
    # la SVT ne reçoit aucun vocabulaire de maths ou de PC, et inversement
    svt = " ".join(mc.principes("svt"))
    assert "⟹" not in svt and "bijection" not in svt
    assert "phénotype" not in " ".join(mc.principes("math"))


def test_methode_svt_formes_et_chapitre():
    lines = mc.methode_lines(["analyser", "genetique", "analyser", "deduire"], "Génétique classique et humaine", "svt")
    assert lines[0].startswith("Analyser") and lines[1].startswith("Génétique : conclusions")
    assert lines[-1].startswith("Génétique : notations")
    assert len(lines) == 4 and sum(len(l) for l in lines) <= 900
    # pas de forme de maths ou de PC pour la SVT
    assert not any("Montrer" in l or "équation" in l.lower() for l in lines)
    assert mc.methode_lines(["autre"], None, "svt") == []


@pytest.mark.parametrize("texte, debut", [
    ("Montrer que f réalise une bijection de ]0 ; 1[ sur ℝ.", "Bijection"),
    ("Calculer la limite de f en +∞ et interpréter graphiquement le résultat.", "Limite"),
    ("Démontrer par récurrence que u_n > 0.", "Récurrence"),
    ("À l'aide d'une intégration par parties, calculer I.", "Intégration par parties"),
    ("Déterminer l'ensemble des points M tels que MA = 2MB.", "Lieu géométrique"),
])
def test_motifs_maths_en_premier(texte, debut):
    types = [qb.question_type(texte)]
    lines = mc.methode_lines(types, "Fonctions Logarithmes et Exponentielles", "math", texte=texte)
    assert lines and lines[0].startswith(debut), lines


def test_motifs_par_matiere():
    assert mc.motif_lines("Calculer la limite de la vitesse", "pc") == []
    assert mc.motif_lines("Calculer la limite", None) == []
    assert mc.motif_lines("Déterminer le réactif limitant", "math") == []
    pc = mc.motif_lines("Déterminer le réactif limitant puis lire l'amplitude sur l'oscillogramme.", "pc")
    assert pc[0].startswith("Réactif limitant") and pc[1].startswith("Lecture d'un oscillogramme")


# ─── /catalog/questions : la SVT reçoit sa méthode ──────────────────────────

@pytest.fixture(scope="module")
def bank():
    others = [e for e in qb.load_content_exercises() if e["matiere_id"] != "svt"]
    return qb.QuestionBank(svt_sujets.rows() + others)


def test_catalog_svt_methode_et_principes(bank):
    r = next(e for e in svt_sujets.rows() if e["id"] == "bac-d-2015-sn-svt-ex4")
    res = qb.match_questions(r["ennonce_complet"], "D", "svt", bank=bank)
    assert res["definitions"] == []
    assert res["principes"] == mc.principes("svt")
    assert any(l.startswith("Génétique") for l in res["methode"]), res["methode"]
    types = {q["type"] for q in res["questions"]}
    assert "genetique" in types and types <= set(mc.SVT_TYPES)


def test_catalog_maths_principes_et_motifs(bank):
    text = ("Soit f la fonction définie sur ]-1 ; 1[ par f(x) = ln((1+x)/(1-x)).\n"
            "1) Calculer les limites de f aux bornes de son ensemble de définition.\n"
            "2) Montrer que f réalise une bijection de ]-1 ; 1[ sur ℝ.")
    res = qb.match_questions(text, "C", "math", bank=bank)
    assert res["principes"] == mc.principes("math")
    assert res["methode"][0].startswith("Bijection") and res["methode"][1].startswith("Limite")


def test_catalog_pc_principes_et_motifs(bank):
    res = qb.match_questions("1) Écrire les demi-équations des couples redox.\n2) Déterminer le réactif limitant.", "C", "pc", bank=bank)
    assert res["principes"] == mc.principes("pc")
    assert res["methode"][0].startswith("Réactif limitant") and res["methode"][1].startswith("Oxydoréduction")


@pytest.mark.parametrize("chapitre, debut", [
    ("Radioactivité et réactions nucléaires", "Radioactivité"),
    ("Ondes mécaniques", "Ondes"),
    ("Induction et auto-induction électromagnétique", "Induction"),
    ("Circuits RLC (Régime transitoire et sinusoïdal)", "Circuit RLC"),
    ("Mouvements dans des champs uniformes", "Force dans un champ"),
])
def test_lignes_chapitre_pc(chapitre, debut):
    lines = mc.methode_lines(["calculer"], chapitre, "pc")
    assert lines[-1].startswith(debut), lines
