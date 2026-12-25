"""Étape 2 : fiches de cours choisies pour un exercice (content/fiches_cours.json)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import manques_cours  # noqa: E402,F401  (modules web vides si absents)
import fiches_cours as fc  # noqa: E402


def test_budget_et_bonnes_fiches_complexes():
    c = fc.choisir("math", ["Résoudre dans C l'équation z^2 - 2z + 5 = 0.",
                            "Déterminer la nature du triangle ABC."], "Nombres complexes")
    refs = [f["ref"] for f in c.fiches]
    assert refs[:2] == ["complexes#10", "complexes#13"]
    assert c.tokens <= fc.BUDGET


def test_notion_absente_renvoyee_sans_fiche():
    c = fc.choisir("svt", ["Expliquer le rôle de l'ARN messager dans la traduction."],
                   "Génétique classique et humaine")
    assert "svt.gen.expression" in c.sans_fiche


def test_fiches_sans_exemples():
    data = fc.charger()
    for cours, notions in data["fiches"].items():
        for f in notions:
            assert "\\begin{aubac}" not in fc.rendre(f, cours)
            assert fc.tokens(fc.rendre(f, cours)) <= fc.BUDGET
