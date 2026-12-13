"""Énoncés — maths série C, session normale 2011 (exercices 1 à 3).

Source : recueil « Annales du Bac C, Mathématiques 2000-2026 » (texte du sujet).
L'exercice 4 (similitudes) est déjà dans ``similitudes_c``. Tout reste en brouillon
tant que le PDF officiel n'a pas été comparé.
"""
ENONCES: dict[str, dict] = {}
CPLX = "Nombres complexes"
FN = "Fonctions Logarithmes et Exponentielles"
IN = "Intégration et Primitives"
SRC = "Retranscrit depuis le recueil d'annales C (texte) ; à confirmer sur le PDF officiel."


def _add(eid, chapitre, enonce, chapitres=None, note=""):
    ENONCES[eid] = {"chapitre": chapitre, "chapitres": [chapitre] + [c for c in (chapitres or []) if c != chapitre],
                    "enonce": enonce.strip(), "note": (note + " " + SRC).strip(), "replace_ocr": True}


_add("bac-c-2011-sn-math-ex1", CPLX, r"""
**Exercice 1 (4 points)**

Pour tout nombre complexe $z$ on pose : $P(z) = z^3 - (1 + 2\cos\theta)z^2 + (1 + 2\cos\theta)z - 1$ où $\theta \in [0 ; 2\pi[$.

**1.** Calculer $P(1)$ puis déterminer les solutions $z_0$, $z_1$ et $z_2$ de l'équation $P(z) = 0$ sachant que $z_0$ est réel, et $\operatorname{Im} z_1 \geq 0$ si $\sin\theta \geq 0$.

**2.** Dans le plan complexe muni d'un repère orthonormé $(O ; \vec{u}, \vec{v})$ on considère les points $M_0$, $M_1$ et $M_2$ d'affixes respectives $z_0$, $z_1$ et $z_2$. Déterminer, lorsque $\theta$ décrit l'intervalle $[0 ; 2\pi[$, le lieu géométrique $\Gamma_1$ des points $M_1$ et $M_2$.

**3.** Soit le point $G$ barycentre du système $S = \{(M_0, 1) ; (M_1, 1) ; (M_2, -3)\}$.

**a)** Démontrer que si $\theta$ décrit l'intervalle $[0 ; 2\pi[$, alors le lieu géométrique $\Gamma$ du point $G$ est une ellipse dont on donnera une équation cartésienne.

**b)** Déterminer, dans le repère $(O ; \vec{u}, \vec{v})$, les coordonnées du centre et des sommets, puis calculer l'excentricité de l'ellipse $\Gamma$. Construire $\Gamma$ dans ce repère.

**4.** On suppose dans cette question que $\theta = \dfrac{\pi}{2}$.

**a)** Déterminer les coordonnées des points $M_0$, $M_1$, $M_2$ et $G$. Placer ces points sur la figure précédente. Quelle est la particularité de $G$ dans ce cas ?

**b)** Déterminer puis construire l'ensemble $\Gamma'$ des points $M$ du plan tels que : $MM_0^2 + MM_1^2 - 3MM_2^2 = 6$.
""")

_add("bac-c-2011-sn-math-ex2", FN, r"""
**Exercice 2 (4 points)**

Soit $f$ la fonction numérique définie par : $f(x) = x(1 - \ln x)$ si $x > 0$ et $f(0) = 0$. Soit $(C)$ la courbe représentative de $f$ dans un repère orthonormal $(O ; \vec{u}, \vec{v})$.

**1. a)** Étudier la continuité et la dérivabilité de $f$ à droite de $x_0 = 0$, interpréter graphiquement.

**b)** Dresser le tableau de variations de $f$.

**c)** Calculer $\displaystyle\lim_{x \to +\infty} \dfrac{f(x)}{x}$. Construire la courbe $(C)$.

**2.** Pour tout entier $n \geq 1$, on pose : $f_n(x) = x^n(1 - \ln x)$ si $x > 0$ et $f_n(0) = 0$. Soit $(C_n)$ la courbe représentative de la fonction $f_n$ dans le repère orthonormal $(O ; \vec{u}, \vec{v})$.

**a)** Pour $n \geq 2$, étudier la dérivabilité de $f_n$ à droite de $x_0 = 0$. Interpréter graphiquement.

**b)** Dresser le tableau de variation de $f_n$.

**3. a)** Montrer que toutes les courbes $(C_n)$ passent par trois points communs que l'on déterminera.

**b)** Étudier la position relative de $(C_n)$ et $(C_{n+1})$.

**4.** Pour tout entier naturel $n \geq 1$ on pose : $U_n = \displaystyle\int_{1/e}^{1} f_n(x)\,dx$.

**a)** Donner une interprétation géométrique de l'intégrale $U_n$.

**b)** Justifier, sans calcul, que la suite $(U_n)$ est positive et décroissante.

**c)** Donner l'expression de $U_n$ en fonction de $n$ et calculer $\displaystyle\lim_{n \to +\infty} U_n$.
""", chapitres=[IN, "Suites numériques"], note="La borne inférieure de $U_n$ est lue $\\frac{1}{e}$ (le recueil l'écrit « 1 sur e » sur deux lignes).")

_add("bac-c-2011-sn-math-ex3", FN, r"""
**Exercice 3 (5 points)**

On considère la fonction $f$ définie sur $\mathbb{R}$ par : $f(x) = \dfrac{e^x - e^{-x}}{e^x + e^{-x}}$.

**1. a)** Calculer $\displaystyle\lim_{x \to -\infty} f(x)$, $\displaystyle\lim_{x \to +\infty} f(x)$. Interpréter graphiquement.

**b)** Vérifier que $f$ est impaire, puis dresser son tableau de variation.

**c)** Tracer la courbe représentative $(C)$ de $f$ dans un repère orthonormé $(O ; \vec{\imath}, \vec{\jmath})$ d'unité $1$ cm.

**d)** Calculer l'aire $\mathcal{A}$ du domaine plan limité par $(C)$, l'axe des abscisses et les droites d'équation $x = 0$ et $x = \ln 3$.

**2.** On considère la suite numérique $(U_n)$ définie par : $U_0 = \ln 3$ et, pour tout entier naturel $n \geq 1$ : $U_n = \displaystyle\int_0^{\ln 3} \big(f(t)\big)^n\,dt$.

**a)** Calculer $U_1$.

**b)** Montrer que pour tout entier naturel $n$, on a : $0 \leq U_n \leq \left(\dfrac{4}{5}\right)^n\ln 3$. En déduire $\displaystyle\lim_{n \to +\infty} U_n$.

**c)** Vérifier que pour tout $x \geq 0$ on a : $1 - f'(x) = \big(f(x)\big)^2$. Montrer que pour tout $n \geq 0$ : $U_{n+2} - U_n = \dfrac{-1}{n + 1}\left(\dfrac{4}{5}\right)^{n+1}$.

**d)** En déduire que pour tout entier naturel $n \geq 1$ : $U_{2n} = \ln 3 - \displaystyle\sum_{p=1}^{n} \dfrac{1}{2p - 1}\left(\dfrac{4}{5}\right)^{2p-1}$ et $U_{2n+1} = \ln\dfrac{5}{3} - \displaystyle\sum_{p=1}^{n} \dfrac{1}{2p}\left(\dfrac{4}{5}\right)^{2p}$.

**e)** Pour tout entier naturel $n \geq 1$, on pose : $S_n = \dfrac{4}{5} + \dfrac{1}{2}\left(\dfrac{4}{5}\right)^2 + \dfrac{1}{3}\left(\dfrac{4}{5}\right)^3 + \cdots + \dfrac{1}{2n}\left(\dfrac{4}{5}\right)^{2n} = \displaystyle\sum_{p=1}^{2n} \dfrac{1}{p}\left(\dfrac{4}{5}\right)^p$. Calculer $\displaystyle\lim_{n \to +\infty} S_n$.
""", chapitres=[IN, "Suites numériques"])
