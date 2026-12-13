"""Énoncés — maths série C, session normale 2010 (exercices 1 à 3).

Source : recueil « Annales du Bac C, Mathématiques 2000-2026 » (texte du sujet).
L'exercice 4 (géométrie : rotation, similitudes, barycentres) est traité à part.
Tout reste en brouillon tant que le PDF officiel n'a pas été comparé.
"""
ENONCES: dict[str, dict] = {}
CPLX = "Nombres complexes"
FN = "Fonctions Logarithmes et Exponentielles"
IN = "Intégration et Primitives"
SRC = "Retranscrit depuis le recueil d'annales C (texte) ; à confirmer sur le PDF officiel."


def _add(eid, chapitre, enonce, chapitres=None, note=""):
    ENONCES[eid] = {"chapitre": chapitre, "chapitres": [chapitre] + [c for c in (chapitres or []) if c != chapitre],
                    "enonce": enonce.strip(), "note": (note + " " + SRC).strip(), "replace_ocr": True}


_add("bac-c-2010-sn-math-ex1", FN, r"""
**Exercice 1 (3 points)**

**1.** On considère la fonction numérique $f$ définie sur $\mathbb{R}$ par $f(x) = e^x - x - 1$.

**a)** Dresser le tableau de variation de $f$.

**b)** En déduire que pour tout réel $x$ : $e^x \geq x + 1$.

**2. a)** Montrer que pour tout réel $x > -1$ : $\ln(1 + x) \leq x$.

**b)** Montrer que pour tout réel $x < 1$ : $\ln(1 - x) \leq -x$.

**3.** On considère la suite numérique $(S_n)$ définie pour tout entier naturel $n \geq 1$ par son terme général : $S_n = \displaystyle\sum_{k=1}^{n} \dfrac{1}{k}$, c'est-à-dire $S_n = 1 + \dfrac{1}{2} + \dfrac{1}{3} + \cdots + \dfrac{1}{n}$.

**a)** En utilisant la question 2, montrer que pour tout $n \geq 1$ : $S_n \geq \ln(n + 1)$.

**b)** En déduire $\displaystyle\lim_{n \to +\infty} S_n$.

**4.** Pour tout entier naturel $n \geq 1$ on pose : $U_n = S_n - \ln n$.

**a)** Montrer que pour tout $n > 1$ : $U_n - U_{n-1} = \dfrac{1}{n} + \ln\left(1 - \dfrac{1}{n}\right)$. En déduire le sens de variation de la suite $(U_n)$.

**b)** En déduire que la suite $(U_n)$ est convergente vers un réel $\gamma$, puis vérifier que : $0 < \gamma < 1$. ($\gamma$ est appelé la constante d'Euler.)
""", chapitres=["Suites numériques"])

_add("bac-c-2010-sn-math-ex2", CPLX, r"""
**Exercice 2 (4 points)**

Pour tout nombre complexe $z$ on pose : $P(z) = z^3 - (6\cos\theta + i)z^2 + \left(4 + 5\cos^2\theta + 6i\cos\theta\right)z - \left(4 + 5\cos^2\theta\right)i$ où $\theta \in [0 ; 2\pi]$.

**1. a)** Vérifier que $z_0 = i$ est une solution de l'équation $P(z) = 0$. Déterminer deux nombres $a$ et $b$ tels que pour tout nombre complexe $z$ on a : $P(z) = (z - i)(z^2 + az + b)$.

**b)** Déterminer les deux autres solutions $z_1$ et $z_2$ de l'équation $P(z) = 0$ sachant que si $\sin\theta \geq 0$, $\operatorname{Im} z_1 \geq 0$.

**2.** Dans le plan complexe muni d'un repère orthonormé $(O ; \vec{u}, \vec{v})$ on considère les points $M_0$, $M_1$ et $M_2$ d'affixes respectives $z_0$, $z_1$ et $z_2$. Soit $G$ le centre de gravité du triangle $M_0M_1M_2$.

**a)** Démontrer que si $\theta$ décrit l'intervalle $[0 ; 2\pi]$, alors l'affixe du point $G$ est $z_G = 2\cos\theta + \dfrac{1}{3}i$.

**b)** Déterminer puis construire le lieu géométrique $\Gamma$ du point $G$.

**3. a)** Démontrer que si $\theta$ décrit l'intervalle $[0 ; 2\pi]$, alors le lieu géométrique $\Gamma'$ des points $M_1$ et $M_2$ est une ellipse dont on déterminera une équation cartésienne.

**b)** Déterminer le centre et les sommets puis calculer l'excentricité de l'ellipse $\Gamma'$. Construire $\Gamma'$ dans le repère précédent.
""")

_add("bac-c-2010-sn-math-ex3", FN, r"""
**Exercice 3 (5 points)**

**1.** On considère la fonction $u$ définie sur $]0 ; +\infty[$ par : $u(x) = x - 2 + \ln x$.

**a)** Dresser le tableau de variation de la fonction $u$.

**b)** Montrer que $u$ réalise une bijection de $]0 ; +\infty[$ sur un intervalle que l'on déterminera.

**c)** Montrer que l'équation $u(x) = 0$ admet une unique solution $\alpha$ puis vérifier que : $1 \leq \alpha \leq 2$.

**d)** En déduire le signe de $u(x)$ sur $]0 ; +\infty[$.

**2.** Soit $f$ la fonction numérique définie par : $f(x) = -\dfrac{3}{4}x^2 + x - \dfrac{1}{2}x^2\ln x$ si $x > 0$ et $f(0) = 0$. Soit $(C)$ la courbe représentative de $f$ dans un repère orthonormé $(O ; \vec{\imath}, \vec{\jmath})$ d'unité $1$ cm.

**a)** Démontrer que $f$ est continue à droite de $x_0 = 0$.

**b)** Démontrer que $f$ est dérivable à droite de $x_0 = 0$. Préciser $f_d'(0)$ et interpréter graphiquement.

**c)** Montrer que pour tout réel $x$ strictement positif on a : $f'(x) = x\,u\!\left(\dfrac{1}{x}\right)$, où $u$ est la fonction définie à la question 1. En déduire le signe de $f'(x)$.

**d)** Dresser le tableau de variation de $f$. Montrer que l'équation $f(x) = 0$ admet dans l'intervalle $]0 ; +\infty[$ une unique solution $\beta$ et vérifier que : $1 \leq \beta \leq 2$.

**e)** Tracer la courbe $(C)$.

**3.** Pour tout entier naturel $n \geq 1$ on pose : $I_n = \displaystyle\int_{1/n}^{\beta} f(x)\,dx$.

**a)** Exprimer $I_n$ en fonction de $\beta$ et de $n$ (on pourra utiliser une intégration par parties).

**b)** Calculer $\displaystyle\lim_{n \to +\infty} I_n$ et donner une interprétation géométrique de cette limite.
""", chapitres=[IN, "Suites numériques"])
