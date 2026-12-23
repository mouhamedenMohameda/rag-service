"""Énoncés — maths série C, session complémentaire 2010 (exercices 1 à 4).

Exercices 1, 2 et 4 : retranscrits depuis un recueil d'annales C (texte), puis relus
le 22/12/2026 contre le scan du sujet officiel du recueil IPN « Annales du Baccalauréat
National, Mathématiques séries C & TMGM 2000-2012 » (MATH_C_recueil_2002-2012_corrige.pdf,
pages 17-18) : identiques. Exercice 3 : retranscrit depuis ce même scan, lu deux fois
et comparé à une lecture OCR.
"""
ENONCES: dict[str, dict] = {}
CPLX = "Nombres complexes"
FN = "Fonctions Logarithmes et Exponentielles"
IN = "Intégration et Primitives"
SRC = ("Relu sur le sujet officiel (scan du recueil IPN C & TMGM 2000-2012, p. 17-18).")
SIM = "Similitudes planes directes"


def _add(eid, chapitre, enonce, chapitres=None, note=""):
    ENONCES[eid] = {"chapitre": chapitre, "chapitres": [chapitre] + [c for c in (chapitres or []) if c != chapitre],
                    "enonce": enonce.strip(), "note": (note + " " + SRC).strip(), "replace_ocr": True}


_add("bac-c-2010-sc-math-ex1", FN, r"""
**Exercice 1 (4 points)**

Pour tout réel $t$ et pour tout entier naturel $n \geq 1$ on pose : $G_0(t) = \displaystyle\int_0^t e^x\,dx$ et $G_n(t) = \displaystyle\int_0^t x^n e^x\,dx$.

**1. a)** Démontrer que $G_n(t)$ existe pour tout entier naturel $n$ et donner l'expression de $G_0(t)$ et de $G_1(t)$ en fonction de $t$.

**b)** Démontrer que pour tout réel $t \geq 0$ on a : $\dfrac{1}{2}t^2 \leq G_1(t) \leq \dfrac{1}{2}t^2e^t$.

**c)** Démontrer que pour tout réel $t \leq 0$ on a : $\dfrac{1}{2}t^2e^t \leq G_1(t) \leq \dfrac{1}{2}t^2$.

**d)** En déduire le calcul de la limite : $\displaystyle\lim_{t \to 0} \dfrac{te^t - e^t + 1}{t(e^t - 1)}$.

**2.** Pour tout entier naturel $n \geq 1$ on pose : $I_n = G_n(1) = \displaystyle\int_0^1 x^n e^x\,dx$.

**a)** Montrer, à l'aide d'une intégration par parties, que pour tout entier naturel $n \geq 1$ on a : $G_n(t) = t^ne^t - nG_{n-1}(t)$. En déduire $I_n$ en fonction de $I_{n-1}$ pour $n \geq 1$.

**b)** Montrer que la suite $(I_n)$ est décroissante et positive. Que peut-on en déduire ?

**c)** Donner un encadrement de $I_n$ qui permet de calculer $\displaystyle\lim_{n \to +\infty} I_n$ et calculer cette limite.
""", chapitres=[IN, "Suites numériques"])

_add("bac-c-2010-sc-math-ex2", CPLX, r"""
**Exercice 2 (4 points)**

Le plan complexe est muni d'un repère orthonormé $(O ; \vec{u}, \vec{v})$. Pour tout nombre complexe $z$ on pose : $P(z) = z^3 - (4 + 6i)z^2 + (-6 + 16i)z + 12 - 4i$.

**1. a)** Calculer $P(1 + i)$.

**b)** Déterminer deux nombres $a$ et $b$ tels que pour tout nombre complexe $z$ on a : $P(z) = (z - 1 - i)(z^2 + az + b)$.

**c)** Déterminer les solutions de l'équation $P(z) = 0$.

**2. a)** Placer les points $A$, $B$ et $C$ images des solutions de l'équation $P(z) = 0$ sachant que $|z_A| \leq |z_B| \leq |z_C|$. Déterminer la nature du triangle $ABC$.

**b)** Montrer qu'il existe une unique similitude directe $s$ de centre $A$ qui transforme $C$ en $B$.

**c)** Donner l'expression complexe de $s$. Déterminer le rapport et un angle de $s$.

**3.** On considère la transformation $f$ qui à tout point $M$ d'affixe $z$ associe le point $M'$ d'affixe $z'$ tel que : $z' = \dfrac{1 - i}{2}z + i$. Pour tout entier naturel $n$ on pose : $f^1 = f$ et $f^n = f \circ f^{n-1}$. On définit une suite de points $(M_n)$ par $M_0 = C$ et $M_n = f^n(M_0)$.

**a)** Reconnaître la transformation $f$ et déterminer ses éléments caractéristiques.

**b)** Déterminer la nature du triangle $AM_nM_{n+1}$.

**c)** Calculer en fonction de $n$ la somme : $S_n = M_0M_1 + M_1M_2 + \cdots + M_nM_{n+1}$.

**d)** Calculer la limite $\displaystyle\lim_{n \to +\infty} S_n$ et l'interpréter.
""", chapitres=["Similitudes planes directes", "Suites numériques"])

_add("bac-c-2010-sc-math-ex4", FN, r"""
**Exercice 4 (7 points)**

**I.** On considère la fonction numérique $g$ définie par : $g(x) = \dfrac{2x^2 + 3x + 2}{x + 1}$.

**1.** Vérifier que pour tout réel $x > -1$ on a : $g(x) > 0$.

**2.** Déterminer les réels $a$, $b$ et $c$ tels que pour tout réel $x > -1$ on a : $g(x) = ax + b + \dfrac{c}{x + 1}$.

**3.** Déterminer la primitive $G$ de la fonction $g$ sur l'intervalle $I = ]-1 ; +\infty[$ et qui vérifie : $G(0) = 1$.

**II.** On considère la fonction numérique $f$ définie sur l'intervalle $I = ]-1 ; +\infty[$ par : $f(x) = x^2 + x + 1 + \ln(x + 1)$. Soit $(C)$ sa courbe représentative dans un repère orthonormé $(O ; \vec{\imath}, \vec{\jmath})$ d'unité $1$ cm.

**1. a)** Calculer $\displaystyle\lim_{x \to -1^+} f(x)$, $\displaystyle\lim_{x \to +\infty} f(x)$ et $\displaystyle\lim_{x \to +\infty} \dfrac{f(x)}{x}$. Donner une interprétation graphique.

**b)** Dresser le tableau de variation de $f$.

**2. a)** Montrer que la fonction $f$ réalise une bijection de $I = ]-1 ; +\infty[$ sur un intervalle $J$ que l'on déterminera.

**b)** Montrer que l'équation $f(x) = 0$ admet une unique solution $\alpha$. Vérifier que $-0{,}53 < \alpha < -0{,}52$.

**3. a)** Montrer que pour tout réel $x > 0$ on a : $f(x) \geq x + 1$. Interprétation graphique.

**b)** Montrer que les courbes $(C)$ et $(C')$, représentant respectivement la fonction $f$ et sa réciproque $f^{-1}$ dans le repère $(O ; \vec{\imath}, \vec{\jmath})$, se coupent en un unique point dont l'abscisse $\beta$ vérifie $-0{,}81 < \beta < -0{,}80$.

**c)** Démontrer que : $(f^{-1})'(\beta) = \dfrac{\beta + 1}{2\beta^2 + 3\beta + 2}$.

**4. a)** Déterminer tous les points de la courbe $(C)$ en lesquels les tangentes sont parallèles à la droite d'équation $y = 2x$.

**b)** Discuter suivant les valeurs du paramètre réel $k$ le nombre de solutions de l'équation : $x^2 - x + 1 + \ln(x + 1) = k$.

**c)** Construire les courbes $(C)$ et $(C')$.

**5.** Soit $\mathcal{A}$ l'aire du domaine plan limité par les courbes $(C)$ et $(C')$ et les axes des coordonnées.

**a)** Montrer que : $\mathcal{A} = \alpha^2 + \displaystyle\int_\beta^\alpha \left(2x^2 + 2 + 2\ln(x + 1)\right)dx$.

**b)** Calculer $\mathcal{A}$ en fonction de $\alpha$ et de $\beta$ (on pourra utiliser une intégration par parties).
""", chapitres=[IN])


_add("bac-c-2010-sc-math-ex3", SIM, r"""
**Exercice 3 (5 points)**

Dans le plan orienté on considère un triangle équilatéral direct $ABC$ de côté $a$ $(a > 0)$. Soient $I$, $J$ et $K$ les milieux respectifs des segments $[AB]$, $[BC]$ et $[CA]$.

**1.** Faire une figure illustrant les données précédentes que l'on complétera au fur et à mesure.

**2. a)** Montrer qu'il existe une unique rotation $r_1$ qui transforme $I$ en $C$ et $B$ en $J$.

**b)** Préciser l'angle et le centre $\Omega$ de $r_1$.

**3.** Soit $t$ la translation de vecteur $\overrightarrow{CK}$. On pose : $r_2 = t \circ r_1$.

**a)** Déterminer la nature de la composée $r_2 = t \circ r_1$. Préciser $r_2(I)$ et $r_2(B)$. Caractériser $r_2$.

**b)** Déterminer une droite $\Delta$ telle que $s_\Delta \circ r_2 = s_{(AJ)}$. En déduire une autre décomposition de $r_2$.

**4.** On considère les similitudes directes $s_1$ et $s_2$ de centres respectifs $A$ et $C$ telles que : $s_1(B) = K$ et $s_2(K) = B$.

**a)** Déterminer un angle et le rapport de chacune des similitudes directes $s_1$ et $s_2$.

**b)** Déterminer la nature de la composée $f = s_2 \circ s_1$ et la caractériser.

**5.** Dans cette question, $M$ est un point variable du plan. On pose $r_1(M) = M_1$ et $r_2(M) = M_2$.

**a)** Démontrer que si $M$ est distinct de $J$ et de $\Omega$ alors on a : $(\overrightarrow{M\Omega}, \overrightarrow{MJ}) = (\overrightarrow{MM_1}, \overrightarrow{MM_2})\ [2\pi]$.

**b)** En déduire le lieu géométrique du point $M$ lorsque les points $M$, $M_1$ et $M_2$ sont alignés.

**c)** Démontrer que pour toute position du point $M$ dans le plan, la distance $M_1M_2$ reste constante et la préciser et que la droite $(M_1M_2)$ possède une direction fixe à préciser.
""")
