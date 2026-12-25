"""Alertes « cours à revoir » (étape 5), sur les exemples de l'étape 4, sans IA."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import manques_cours  # noqa: E402,F401  (modules web vides si absents)
import alertes_cours as ac  # noqa: E402

EXO_SVT = "2) Définir la rhéobase. 3) Expliquer le rôle de l'ARNm dans la synthèse des protéines."


def test_ia_et_code_regroupes_par_notion(tmp_path):
    st = ac.AlertesStore(tmp_path / "alertes_cours.json")
    st.enregistrer("svt", "Génétique classique et humaine", None, EXO_SVT,
                   [{"question": "2", "notion": "rhéobase, chronaxie et temps utile", "statut": "absente"},
                    {"question": "3", "notion": "transcription et traduction", "statut": "absente"}],
                   ["svt.gen.expression"])
    rows = st.lister()
    notions = {a["notion"]: a for a in rows}
    # La ligne de l'IA « transcription et traduction » est rangée sous le savoir-faire vu par le code.
    expr = notions["Expliquer l'expression d'un gène (transcription, traduction, mutation)"]
    assert expr["sources"] == ["code", "ia"] and expr["nb_exercices"] == 1
    # La rhéobase est plus fine que son savoir-faire (qui a des fiches) : ses mots sont gardés.
    assert notions["rhéobase, chronaxie et temps utile"]["chapitre"] == "Neurophysiologie"
    assert all(a["statut"] == "nouvelle" for a in rows)
    assert expr["cours"] == [{"dossier": "svt-genetique", "pdf": "genetique-svt-bacup.pdf"}]


def test_compteur_par_exercice_et_statuts(tmp_path):
    st = ac.AlertesStore(tmp_path / "alertes_cours.json")
    m = [{"question": "4.b", "notion": "plus petit entier n tel que q^n > A", "statut": "trop peu"}]
    a1 = st.enregistrer("math", "Suites numériques", "bac-d-2024-sn-math-ex4", "", m, [])
    st.enregistrer("math", "Suites numériques", "bac-d-2024-sn-math-ex4", "", m, [])  # même exercice
    st.enregistrer("math", "Suites numériques", None, "Un autre énoncé de suite.", m, [])
    a = st.lister()[0]
    assert a["nb_exercices"] == 2 and a["statut_cours"] == "trop peu" and len(a["exemples"]) == 2
    assert st.changer_statut(a1[0], "corrigee")["statut"] == "corrigee"
    st.enregistrer("math", "Suites numériques", None, "Encore un énoncé.", m, [])
    assert st.lister()[0]["statut"] == "nouvelle"  # le manque revient
    assert st.changer_statut(a1[0], "faux_signal")["statut"] == "faux_signal"


def test_chapitre_sans_cours_une_seule_alerte(tmp_path):
    st = ac.AlertesStore(tmp_path / "alertes_cours.json")
    sf = ac._taxonomie("svt")
    geol = [s.id for s in sf.skills.values() if s.chapitre == "Géologie"]
    st.enregistrer("svt", "Géologie", "bac-d-2005-sn-svt-ex7", "", [], geol)
    rows = st.lister()
    assert len(rows) == 1 and rows[0]["notion"] == "cours absent" and rows[0]["chapitre"] == "Géologie"


def test_rien_a_signaler(tmp_path):
    st = ac.AlertesStore(tmp_path / "alertes_cours.json")
    assert st.enregistrer("pc", "Ondes mécaniques", None, "x", [], []) == []
    assert st.lister() == []
