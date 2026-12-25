"""Interrupteur des fiches de cours (éteint par défaut) et fiches renvoyées."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import manques_cours  # noqa: E402,F401  (modules web vides si absents)
import reglages_correcteur as rc  # noqa: E402


def test_eteint_par_defaut_puis_allume(tmp_path):
    st = rc.ReglagesStore(tmp_path / "correcteur_reglages.json")
    assert st.load() == {"fiches_cours": False}
    assert st.save({"fiches_cours": True}) == {"fiches_cours": True}
    assert st.load()["fiches_cours"] is True
    assert st.save({"fiches_cours": None})["fiches_cours"] is True  # absent : inchangé


def test_fiches_pour_un_exercice():
    texte = "1) Résoudre dans C l'équation z^2 - 2z + 5 = 0.\n2) Déterminer la nature du triangle ABC."
    f = rc.fiches_pour(texte, "math", "Nombres complexes")
    assert [r["ref"] for r in f["refs"]][:2] == ["complexes#10", "complexes#13"]
    assert f["tokens"] <= 800 and "Équation du second degré" in f["texte"]
    assert rc.fiches_pour(texte, None, None) is None


def test_fiches_pour_donne_questions_et_liste_fermee():
    texte = "1) Résoudre dans C l'équation z^2 - 2z + 5 = 0.\n2) Déterminer la nature du triangle ABC."
    f = rc.fiches_pour(texte, "math", "Nombres complexes")
    assert len(f["questions"]) == 2 and all(len(q) <= rc.QUESTION_MAX for q in f["questions"])
    assert f["liste"] and all(n["id"].startswith("math.cx.") for n in f["liste"])
    assert f["etiquetees"] == 0
    f2 = rc.fiches_pour(texte, "math", "Nombres complexes", [["math.cx.equation-2"], ["hors-liste"]])
    assert f2["etiquetees"] == 1
