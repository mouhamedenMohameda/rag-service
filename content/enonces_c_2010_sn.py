"""Énoncés — maths série C, session normale 2010 (exercices 1 à 4).

Exercices 1 à 3 : retranscrits depuis un recueil d'annales C (texte), puis relus le
22/12/2026 contre le scan du sujet officiel du recueil IPN « Annales du Baccalauréat
National, Mathématiques séries C & TMGM 2000-2012 » (MATH_C_recueil_2002-2012_corrige.pdf,
pages 15-16) : identiques. Exercice 4 : retranscrit depuis ce même scan (page 16),
lu deux fois et comparé à une lecture OCR.
"""
ENONCES: dict[str, dict] = {}
CPLX = "Nombres complexes"
FN = "Fonctions Logarithmes et Exponentielles"
IN = "Intégration et Primitives"
SRC = ("Relu sur le sujet officiel (scan du recueil IPN C & TMGM 2000-2012, p. 15-16).")
SIM = "Similitudes planes directes"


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


_add("bac-c-2010-sn-math-ex4", SIM, r"""
**Exercice 4 (8 points)**

Dans le plan orienté on considère un carré direct $ABCD$ de côté $a$ $(a > 0)$. Soient $I$, $J$, $K$ et $L$ les milieux respectifs des segments $[AB]$, $[BC]$, $[CD]$ et $[DA]$. Le point $E$ est le symétrique de $C$ par rapport à $D$ et $F$ celui de $B$ par rapport à $A$.

**1.** Faire une figure illustrant les données précédentes.

**2. a)** Montrer qu'il existe une unique rotation $r$ qui transforme $D$ en $F$ et $C$ en $E$. Préciser son angle et son centre.

**b)** Déterminer deux droites $\Delta_1$ et $\Delta_2$ telles que $r = s_{\Delta_1} \circ s_{AC}$ et $r = s_{AB} \circ s_{\Delta_2}$.

**c)** Déterminer la nature de la composée $\sigma = s_{AB} \circ s_{AD} \circ s_{AC}$ puis la caractériser.

**3. a)** Prouver qu'il existe une unique similitude $s_1$ qui transforme $D$ en $L$ et $C$ en $D$. Préciser son angle et son rapport.

**b)** Soit $R$ le centre de la similitude $s_1$. Vérifier que le point $R$ est commun aux cercles de diamètres $[DL]$ et $[CD]$ puis le préciser. Vérifier que $R$ est le point d'intersection des deux droites $(CL)$ et $(DI)$.

**c)** On considère l'homothétie $h$ de centre $C$ et de rapport $\dfrac{1}{2}$. Soit $f = h \circ r$. Préciser la nature de $f$ et déterminer $f(D)$ et $f(C)$. Que peut-on remarquer ?

**d)** Donner la forme réduite de la similitude $s_1$.

**4.** On considère la similitude directe $s_2$ qui transforme $F$ en $B$ et $B$ en $C$.

**a)** Déterminer l'angle et le rapport de $s_2$.

**b)** Soit $Q$ le centre de $s_2$. Vérifier que $Q$ est le point d'intersection des deux droites $(CL)$ et $(BK)$.

**5.** Soient les points : $P$ intersection des droites $(AJ)$ et $(BK)$ ; $S$ intersection de $(AJ)$ et $(DI)$.

**a)** Démontrer que : $Q = \operatorname{bar}\{(A, -1) ; (B, 2) ; (C, 1) ; (D, 3)\}$.

**b)** Donner des expressions semblables pour les points $P$, $R$ et $S$.

**c)** Démontrer que $PQRS$ est un carré puis calculer son aire en fonction de $a$.

**6.** Soit $\Gamma$ l'ensemble des similitudes directes de centre $O$ (centre du carré $ABCD$), et qui transforment $ABCD$ au carré $PQRS$.

**a)** Prouver que ces similitudes sont de même rapport puis le déterminer.

**b)** Soit $g$ une similitude de l'ensemble $\Gamma$ dont l'angle $\theta \in \left]0, \dfrac{\pi}{2}\right[$. Donner les valeurs exactes de chacun des nombres $\sin\theta$ et $\cos\theta$.

**c)** Donner en fonction de $\theta$ les angles possibles des autres éléments de l'ensemble $\Gamma$.
""")
