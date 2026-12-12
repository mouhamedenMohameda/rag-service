"""Énoncés — maths série C, session complémentaire 2014 (exercices 1, 2, 3 et 5).

Source : recueil « Annales du Bac C, Mathématiques 2000-2026 » (texte du sujet).
L'exercice 4 (similitudes) est déjà dans ``similitudes_c``. Tout reste en brouillon
tant que le PDF officiel n'a pas été comparé.
"""
ENONCES: dict[str, dict] = {}
CPLX = "Nombres complexes"
FN = "Fonctions Logarithmes et Exponentielles"
IN = "Intégration et Primitives"
AR = "Arithmétique"
SRC = "Retranscrit depuis le recueil d'annales C (texte) ; à confirmer sur le PDF officiel."


def _add(eid, chapitre, enonce, chapitres=None, note=""):
    ENONCES[eid] = {"chapitre": chapitre, "chapitres": [chapitre] + [c for c in (chapitres or []) if c != chapitre],
                    "enonce": enonce.strip(), "note": (note + " " + SRC).strip(), "replace_ocr": True}


_add("bac-c-2014-sc-math-ex1", AR, r"""
**Exercice 1 (3 points)**

On considère l'équation $(E) : 11x + 9y = 19$, où $x$ et $y$ sont des entiers relatifs.

**1. a)** Vérifier que $(-4 ; 7)$ est une solution particulière de $(E)$.

**b)** Déterminer l'ensemble des solutions de $(E)$.

**2.** Une variable aléatoire réelle $X$ ne prend que trois valeurs : $-4$, $7$ et $8$, avec les probabilités respectives :
$$p_1 = \dfrac{x - 4}{9}, \qquad p_2 = \dfrac{2x - y - 8}{9}, \qquad p_3 = \dfrac{8x + 10y + 2}{9}.$$

**a)** Démontrer qu'il existe un unique couple d'entiers $(x, y)$ tel que ces coordonnées soient acceptables. Le préciser.

**b)** Montrer que l'espérance mathématique de $X$ est $E(X) = 6$.

**c)** Calculer la variance de $X$.
""", chapitres=["Probabilités"], note="La question 2.bis (équation complexe $(11-9i)z + (11+9i)\\bar z = 38$) est réservée à la série TMGM : elle n'est pas reprise ici.")

_add("bac-c-2014-sc-math-ex2", CPLX, r"""
**Exercice 2 (4 points)**

**1.** Dans l'ensemble des nombres complexes $\mathbb{C}$, on pose : $P(z) = z^3 + (2 - 2i)z^2 + (-2 - 8i)z - 8 + 4i$.

**a)** Calculer $P(2i)$.

**b)** Résoudre l'équation $P(z) = 0$.

**2.** Dans le plan complexe muni d'un repère orthonormé $(O ; \vec{u}, \vec{v})$, on considère la transformation $f$ d'expression $z' = \dfrac{1}{3}iz + \dfrac{2}{3} + 2i$.

**a)** Montrer que $f$ est une similitude directe. Préciser le centre $A$, le rapport et un angle de $f$.

**b)** Calculer l'affixe $z_C$ du point $C$ image de $B(-3, -1)$ par $f$. Placer les points $A$, $B$ et $C$ sur la figure et montrer que le triangle $ABC$ est rectangle.

**c)** Calculer l'affixe $z_G$ du point $G$ barycentre du système $S = \{(A, -4) ; (B, 1) ; (C, 6)\}$. Vérifier que les points $A$, $B$, $C$ et $G$ sont cocycliques.

**3.** Déterminer puis construire les ensembles $\Gamma_1$ et $\Gamma_2$ des points $M$ du plan définis par :

**a)** $M \in \Gamma_1 \iff -4MA^2 + MB^2 + 6MC^2 = 30$ ;

**b)** $M \in \Gamma_2 \iff MB^2 - MC^2 = 16$.
""", chapitres=["Similitudes planes directes"])

_add("bac-c-2014-sc-math-ex3", FN, r"""
**Exercice 3 (4 points)**

**1.** Soit $g$ la fonction définie sur l'intervalle $]0 ; +\infty[$ par : $g(x) = -x^2 - \ln x$.

**a)** Dresser le tableau de variation de $g$.

**b)** Montrer que l'équation $g(x) = 0$ admet dans $]0 ; +\infty[$ une unique solution $\alpha$. Vérifier que $\dfrac{1}{e} < \alpha < 1$. En déduire le signe de $g(x)$.

**2.** Soit $f$ la fonction définie sur l'intervalle $]0 ; +\infty[$ par : $f(x) = -x + 1 + \dfrac{1}{x}(1 + \ln x)$.

**a)** Montrer que $\displaystyle\lim_{x \to 0^+} f(x) = -\infty$. Interpréter graphiquement.

**b)** Calculer $\displaystyle\lim_{x \to +\infty}\big(f(x) - (1 - x)\big)$. Interpréter graphiquement.

**c)** Vérifier que $f'(x) = \dfrac{g(x)}{x^2}$ et dresser le tableau de variation de $f$.

**d)** Construire la courbe représentative de $f$.

**3.** Soit $f_m$ la fonction définie sur l'intervalle $]0 ; +\infty[$ par : $f_m(x) = -x + 1 + \dfrac{m^2}{x}(1 + \ln x - \ln m)$, où $m$ est un paramètre réel strictement positif.

**a)** Montrer que les courbes $(C_m)$ représentatives des fonctions $f_m$ dans un repère cartésien admettent les mêmes asymptotes, dont on précisera le point d'intersection, noté $G$.

**b)** Montrer que $(C_m)$ est l'image de $(C_1)$ par une homothétie de centre $G$ dont on précisera le rapport.

**c)** Déduire le tableau de variation de $f_m$ à partir de celui de $f$.
""")

_add("bac-c-2014-sc-math-ex5", FN, r"""
**Exercice 5 (4 points)**

On considère la fonction numérique $f$ définie sur $\mathbb{R}$ par : $f(x) = \dfrac{e^x}{e^x - x}$. Soit $\Gamma$ sa courbe représentative dans un nouveau repère orthonormé $(O ; \vec{\imath}, \vec{\jmath})$.

**1. a)** Montrer que $\displaystyle\lim_{x \to +\infty} f(x) = 1$. Donner une interprétation graphique.

**b)** Calculer $\displaystyle\lim_{x \to -\infty} f(x)$. Donner une interprétation graphique.

**c)** Dresser le tableau de variation de $f$ et construire sa courbe $\Gamma$ (on remarquera que le domaine de définition de $f$ est $\mathbb{R}$).

**2.** Soit $\mathcal{A}$ l'aire du domaine plan limité par la courbe $\Gamma$, l'axe des abscisses et les droites d'équations $x = 0$ et $x = 1$. Montrer que $1 \leq \mathcal{A} \leq \dfrac{e}{e - 1}$. On ne cherche pas à calculer la valeur exacte de $\mathcal{A}$.

**3.** Pour tout entier naturel $n$, on pose : $I_n = \displaystyle\int_0^1 x^n e^{-nx}\,dx$ pour $n \in \mathbb{N}^*$, et $I_0 = 1$.

**a)** Montrer que $I_1 = 1 - 2e^{-1}$ (on pourra utiliser une intégration par parties).

**b)** Montrer que pour tout entier naturel $n \geq 1$, on a $0 \leq I_n \leq \dfrac{1}{n + 1}$. En déduire $\displaystyle\lim_{n \to +\infty} I_n$.

**4.** On pose pour tout entier naturel $n$ : $S_n = I_0 + I_1 + \cdots + I_n$.

**a)** Justifier que : $S_n = \displaystyle\int_0^1 \dfrac{1 - (xe^{-x})^{n+1}}{1 - xe^{-x}}\,dx$.

**b)** Montrer que : $\mathcal{A} - S_n = \displaystyle\int_0^1 \dfrac{(xe^{-x})^{n+1}}{1 - xe^{-x}}\,dx$.

**c)** Montrer que : $0 \leq \mathcal{A} - S_n \leq \dfrac{2}{n + 2}$. En déduire que $\displaystyle\lim_{n \to +\infty} S_n = \mathcal{A}$.

**d)** Déterminer un entier naturel $n_0$ tel que pour tout $n > n_0$, $S_n$ soit une valeur approchée de $\mathcal{A}$ à $10^{-2}$ près.
""", chapitres=[IN, "Suites numériques"])
