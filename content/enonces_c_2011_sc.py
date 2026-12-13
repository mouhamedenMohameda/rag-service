"""Énoncés — maths série C, session complémentaire 2011 (exercices 1 et 2).

Source : recueil « Annales du Bac C, Mathématiques 2000-2026 » (texte du sujet).
Les exercices 3 (similitudes) et 4 (déjà dans ``decoupage_c``) sont traités ailleurs.
Tout reste en brouillon tant que le PDF officiel n'a pas été comparé.
"""
ENONCES: dict[str, dict] = {}
CPLX = "Nombres complexes"
FN = "Fonctions Logarithmes et Exponentielles"
SRC = "Retranscrit depuis le recueil d'annales C (texte) ; à confirmer sur le PDF officiel."


def _add(eid, chapitre, enonce, chapitres=None, note=""):
    ENONCES[eid] = {"chapitre": chapitre, "chapitres": [chapitre] + [c for c in (chapitres or []) if c != chapitre],
                    "enonce": enonce.strip(), "note": (note + " " + SRC).strip(), "replace_ocr": True}


_add("bac-c-2011-sc-math-ex1", CPLX, r"""
**Exercice 1 (4 points)**

Dans l'ensemble des nombres complexes $\mathbb{C}$, on pose : $P(z) = z^3 - (6 - 2i)z^2 + (10 - 8i)z - 4 + 8i$.

**1. a)** Calculer $P(2)$.

**b)** Résoudre l'équation $P(z) = 0$.

**2.** Dans le plan muni d'un repère orthonormé $(O ; \vec{u}, \vec{v})$, on considère les points $A$, $B$ et $C$ images des solutions de l'équation $P(z) = 0$ avec $|z_A| < |z_B| < |z_C|$. Placer les points $A$, $B$ et $C$. Montrer que le triangle $ABC$ est rectangle isocèle et que le quadrilatère $OACB$ est un parallélogramme.

**3.** Soit $s$ la transformation qui associe à tout point $M$ d'affixe $z$ le point $M'$ d'affixe $z' = \dfrac{1 + i}{2}z - i$.

**a)** Justifier que $s$ est une similitude directe du plan.

**b)** Déterminer les éléments caractéristiques de $s$.

**c)** Vérifier que $s(C) = B$.
""", chapitres=["Similitudes planes directes"])

_add("bac-c-2011-sc-math-ex2", FN, r"""
**Exercice 2 (4 points)**

**1.** On considère la fonction $g$ définie sur $\mathbb{R}$ par : $g(x) = -x^3 - x^2 - 2x + 2$.

**a)** Dresser le tableau de variations de $g$.

**b)** Montrer que $g$ réalise une bijection de $\mathbb{R}$ sur $\mathbb{R}$.

**c)** Montrer que l'équation $g(x) = 0$ admet dans $\mathbb{R}$ une unique solution $\alpha$ telle que $0{,}6 \leq \alpha \leq 0{,}7$.

**2.** On considère la fonction $f$ définie sur $\mathbb{R}$ par : $f(x) = \dfrac{2xe^{-x}}{x^2 + 2}$.

**a)** Calculer $f'(x)$, puis vérifier que $f'(x) = \dfrac{2g(x)e^{-x}}{(x^2 + 2)^2}$.

**b)** Dresser le tableau de variation de $f$.

**c)** Tracer la courbe représentative $(C)$ de $f$ dans un repère orthogonal $(O ; \vec{\imath}, \vec{\jmath})$ avec $\|\vec{\imath}\| = 1$ cm, $\|\vec{\jmath}\| = 5$ cm.

**3.** On considère la suite numérique $(U_n)$ définie pour tout entier naturel $n \geq 1$ par : $U_n = \displaystyle\int_n^{n+1} f(t)\,dt$. On ne cherche pas à calculer l'intégrale $U_n$.

**a)** Montrer que pour tout entier naturel $n \geq 1$ : $0 \leq U_n \leq \left(1 - \dfrac{1}{e}\right)e^{-n}$. En déduire $\displaystyle\lim_{n \to +\infty} U_n$.

**b)** Déterminer un entier naturel $n_0$ tel que pour tout $n \geq n_0$, $0 \leq U_n \leq 10^{-5}$.
""", chapitres=["Suites numériques", "Intégration et Primitives"])
