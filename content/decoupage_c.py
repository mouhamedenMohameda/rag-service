"""Énoncés recoupés (Maths C) : exercices dont le texte OCR en base mélangeait
deux exercices (fin du précédent + début du suivant, marqué « Exercice N »).

Chaque entrée remet l'énoncé exact du sujet (lu sur le PDF officiel). Les
corrections de ces exercices seront ajoutées avec leur chapitre ; en attendant
ils restent en brouillon (jamais montrés aux élèves).
"""

ENONCES = {}

_FN = "Fonctions Logarithmes et Exponentielles"
_IN = "Intégration et Primitives"

ENONCES["bac-c-2011-sc-math-ex4"] = {
    "chapitre": _FN,
    "chapitres": [_FN, _IN],
    "replace_ocr": True,
    "note": "Bac C 2011 SC, exercice 4 (le texte en base commençait par la fin de l'exercice 3).",
    "enonce": r"""
**Exercice 4 (6,5 points)**

Soit $f$ la fonction définie sur l'intervalle $]-1 ; +\infty[$ par $f(x) = x\ln(x + 1)$. Soit $(C)$ sa courbe représentative dans un repère orthonormal $(O ; \vec{u}, \vec{v})$.

**1. a)** Calculer $\displaystyle\lim_{x \to -1^+} f(x)$, $\displaystyle\lim_{x \to +\infty} f(x)$ et $\displaystyle\lim_{x \to +\infty} \dfrac{f(x)}{x}$. Interpréter graphiquement.

**b)** Montrer que la fonction $f$ est strictement décroissante sur l'intervalle $]-1 ; 0]$ et strictement croissante sur l'intervalle $[0 ; +\infty[$.

**c)** Dresser le tableau de variations de $f$ et construire la courbe $(C)$.

**2. a)** Déterminer trois réels $a$, $b$ et $c$ tels que, pour tout $x \neq -1$, $\dfrac{x^2}{x + 1} = ax + b + \dfrac{c}{x + 1}$.

**b)** À l'aide d'une intégration par parties, calculer, en unités d'aires, l'aire $\mathcal{A}$ de la partie du plan limitée par la courbe $(C)$, l'axe des abscisses et les droites d'équations $x = 0$ et $x = 1$.

**3)** Pour tout entier $n \geq 1$, on pose $U_n = \displaystyle\int_0^1 x^n\ln(x + 1)\,dx$.

**a)** Montrer que l'écriture précédente définit bien une suite numérique $(U_n)$.

**b)** Calculer $U_1$ et en donner une interprétation graphique.

**c)** Montrer que la suite $(U_n)$ est décroissante. La suite $(U_n)$ converge-t-elle ? Justifier.

**d)** Démontrer que pour tout entier $n \geq 1$, $0 \leq U_n \leq \dfrac{\ln 2}{n + 1}$. En déduire la limite de la suite $(U_n)$.

**4)** Pour tout entier $n \geq 1$, on pose $V_n = \displaystyle\int_0^1 \dfrac{x^{n+1}}{x + 1}\,dx$.

**a)** Vérifier que $U_n = \dfrac{\ln 2}{n + 1} - \dfrac{1}{n + 1}V_n$.

**b)** Démontrer que $\dfrac{1}{2(n + 2)} \leq V_n \leq \dfrac{1}{n + 2}$. En déduire la limite de la suite $(V_n)$.

**c)** Démontrer que pour tout entier $n \geq 1$, $V_n = (-1)^n\left(1 - \dfrac{1}{2} + \dfrac{1}{3} - \cdots + \dfrac{(-1)^n}{n + 1} - \ln 2\right)$.

**d)** En déduire que $\displaystyle\lim_{n \to +\infty}\left(1 - \dfrac{1}{2} + \dfrac{1}{3} - \dfrac{1}{4} + \cdots + \dfrac{(-1)^n}{n + 1}\right) = \ln 2$.
""",
}
