"""Énoncés — maths série C, session normale 2014 (exercices 1 à 3).

Source : recueil « Annales du Bac C, Mathématiques 2000-2026 » (texte du sujet).
Les barres de conjugaison perdues dans le texte sont rétablies d'après le corrigé.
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


_add("bac-c-2014-sn-math-ex1", CPLX, r"""
**Exercice 1 (4 points)**

Pour tout nombre complexe $z$ on pose : $P(z) = z^3 + (1 - 2i)z^2 + (1 - 2i)z - 2i$.

**1.** Calculer $P(2i)$ et déterminer les solutions $z_0$, $z_1$ et $z_2$ de l'équation $P(z) = 0$ sachant que $\operatorname{Im} z_0 \geq \operatorname{Im} z_1 \geq \operatorname{Im} z_2$.

**2.** Dans le plan complexe muni d'un repère orthonormé $(O ; \vec{u}, \vec{v})$, on considère les points $A$, $B$ et $C$ d'affixes respectives $z_0$, $z_1$ et $z_2$. On pose $z' = f(z) = \dfrac{1}{z^2 + z + 1}$. On note $M$ et $M'$ les points d'affixes respectives $z$ et $z'$.

**a)** Vérifier qu'une équation cartésienne de la droite $(BC)$ est $2x + 1 = 0$.

**b)** Démontrer que si $M$ décrit la droite $(BC)$ privée de $B$ et $C$, alors $M'$ est situé sur l'axe des abscisses (on pourra remarquer que $z^2 + z + 1 = \left(z + \dfrac{1}{2}\right)^2 + \dfrac{3}{4}$).

**3. a)** Démontrer que si $|z| = 1$, alors $f(z) = \dfrac{\bar{z}}{1 + z + \bar{z}}$.

**b)** Vérifier que si $z = e^{i\theta}$ avec $\theta \in [-\pi ; \pi] \setminus \left\{-\dfrac{2\pi}{3} ; \dfrac{2\pi}{3}\right\}$, alors $f(z) = \dfrac{\cos\theta - i\sin\theta}{1 + 2\cos\theta}$.

**4. a)** Démontrer que si $M$ décrit le cercle unité privé de $B$ et $C$, alors $M'$ est situé sur la courbe $\Gamma$ d'équation cartésienne $x^2 + y^2 = (2x - 1)^2$ dans le repère $(O ; \vec{u}, \vec{v})$.

**b)** Démontrer que $\Gamma$ est une hyperbole. Déterminer le centre et les sommets puis calculer l'excentricité de $\Gamma$. Construire $\Gamma$ dans le repère précédent.
""", note="Le texte du recueil écrit « privé de A et C » en 4.a, mais A (d'affixe 2i) n'est pas sur le cercle unité : ce sont B et C qui y sont (et qu'il faut exclure, car 1 + 2cos θ = 0 pour θ = ±2π/3). Corrigé en « B et C ».")

_add("bac-c-2014-sn-math-ex2", FN, r"""
**Exercice 2 (5 points)**

Soit la fonction $f$ définie sur $\mathbb{R}$ par $f(x) = xe^x$. Soit $(C)$ la courbe représentative de $f$ dans un repère orthonormé $(O ; \vec{\imath}, \vec{\jmath})$.

**1. a)** Dresser le tableau de variation de $f$.

**b)** Tracer la courbe $(C)$.

**c)** Vérifier que la fonction $f$ est solution de l'équation différentielle $y'' - 2y' + y = 0$.

**d)** Calculer l'aire du domaine plan limité par la courbe $(C)$, l'axe des abscisses et les droites d'équations $x = 0$ et $x = 1$.

**2.** On considère la suite numérique $(I_n)$ définie pour tout entier naturel $n \geq 1$ par $I_n = (-1)^n \displaystyle\int_0^1 x^n e^x\,dx$.

**a)** Montrer que $I_1 = -1$.

**b)** Montrer que pour tout entier naturel $n \geq 1$, $\dfrac{1}{n+1} \leq |I_n| \leq \dfrac{e}{n+1}$. En déduire $\displaystyle\lim_{n \to +\infty} I_n$.

**c)** Montrer, à l'aide d'une intégration par parties, que pour tout entier naturel $n \geq 1$ : $I_{n+1} = (-1)^{n+1} e + (n + 1) I_n$.

**d)** En déduire le calcul de l'intégrale $J = \displaystyle\int_0^1 \dfrac{(x^3 + 4x^2 - 3x - 6)e^x}{x + 1}\,dx$. Donner la valeur de $J$ sous la forme $ae + b$ où $a$ et $b$ sont des entiers relatifs.
""", chapitres=[IN, "Équations différentielles"])

_add("bac-c-2014-sn-math-ex3", FN, r"""
**Exercice 3 (5 points)**

**1.** On considère la fonction numérique $f$ définie sur $[0 ; +\infty[$ par : $f(x) = x\ln\left(1 + \dfrac{1}{x}\right)$ si $x > 0$ et $f(0) = 0$.

**a)** Montrer que $f$ est continue à droite de zéro (on pourra écrire $f(x) = x\ln(x + 1) - x\ln x$).

**b)** Étudier la dérivabilité de $f$ à droite de zéro. Donner une interprétation graphique.

**c)** Montrer que $\displaystyle\lim_{x \to +\infty} f(x) = 1$ (on pourra poser $t = \dfrac{1}{x}$). Interpréter graphiquement.

**2. a)** Vérifier que $f''(x) = \dfrac{-1}{x(x + 1)^2}$. En déduire le signe de $f'(x)$.

**b)** Dresser le tableau de variation de $f$.

**c)** Construire la courbe de $f$.

**3.** Pour tout entier naturel $n \geq 1$, on pose : $f_n(x) = x^n\ln\left(1 + \dfrac{1}{x}\right)$ si $x > 0$ et $f_n(0) = 0$, et $A_n = \displaystyle\int_0^1 f_n(x)\,dx$.

**a)** Montrer que l'écriture précédente définit bien une suite numérique $(A_n)$.

**b)** Montrer que pour tout $x \in [0 ; 1]$, on a $0 \leq x^{n-1} f(x) \leq x^{n-1}$ où $f$ est la fonction définie dans la question 1).

**c)** Justifier que $0 \leq A_n \leq \dfrac{1}{n}$. En déduire $\displaystyle\lim_{n \to +\infty} A_n$.

**4.** On pose $I_n(\alpha) = \displaystyle\int_\alpha^1 x^n \ln x\,dx$, $I_n = \displaystyle\lim_{\alpha \to 0^+} I_n(\alpha)$ et $J_n = \displaystyle\int_0^1 x^n\ln(x + 1)\,dx$.

**a)** À l'aide d'une intégration par parties, exprimer $I_n(\alpha)$ en fonction de $\alpha$ et de $n$.

**b)** Montrer que $\displaystyle\lim_{\alpha \to 0^+} I_n(\alpha) = \dfrac{-1}{(n+1)^2}$.

**c)** En utilisant une intégration par parties, montrer que $J_{n+1} = \dfrac{2\ln 2}{n + 2} - \dfrac{1}{(n+2)^2} - \dfrac{n+1}{n+2}\,J_n$.
""", chapitres=[IN])
