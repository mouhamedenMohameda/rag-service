"""Énoncés — maths série C, session normale 2013 (exercices 1 à 3).

Source : recueil « Annales du Bac C, Mathématiques 2000-2026 » (texte du sujet).
Tout reste en brouillon tant que le PDF officiel n'a pas été comparé.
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


_add("bac-c-2013-sn-math-ex1", AR, r"""
**Exercice 1 (3 points)**

On considère l'équation $(E) : 25x - 9y = 5$, où $x$ et $y$ sont des entiers relatifs.

**1. a)** En utilisant l'algorithme d'Euclide, déterminer deux entiers relatifs $u$ et $v$ tels que $25u + 9v = 1$. En déduire une solution particulière $(x_0 ; y_0)$ de $(E)$.

**b)** Déterminer l'ensemble des solutions de $(E)$.

**2.** On désigne par $d$ le PGCD de $x$ et $y$ où $(x ; y)$ est une solution particulière de $(E)$.

**a)** Quelles sont les valeurs possibles de $d$ ?

**b)** Quelles sont les solutions $(x ; y)$ de $(E)$ telles que $x$ et $y$ soient premiers entre eux ?

**c)** Peut-on trouver un couple $(x ; y)$ d'entiers relatifs tel que $(x^2 ; y^2)$ soit solution de $(E)$ ? Justifier votre réponse.
""")

_add("bac-c-2013-sn-math-ex2", CPLX, r"""
**Exercice 2 (3,5 points)**

Le plan complexe est muni d'un repère orthonormé $(O ; \vec{u}, \vec{v})$. Pour tout nombre complexe $z$ on pose : $P(z) = z^3 - (9 - i)z^2 + (28 - 5i)z - 32 + 4i$.

**1. a)** Calculer $P(4)$ et déterminer deux nombres $a$ et $b$ tels que pour tout nombre complexe $z$ on a : $P(z) = (z - 4)(z^2 + az + b)$.

**b)** En déduire l'ensemble des solutions de l'équation $P(z) = 0$.

**2.** On considère les points $A$, $B$ et $C$ images des solutions de l'équation $P(z) = 0$ tels que $z_A = 4$, $\operatorname{Im} z_B > 0$ et $\operatorname{Im} z_C < 0$.

**a)** Donner l'expression complexe de la similitude directe $s$ de centre $C$ qui transforme $A$ en $B$.

**b)** Déterminer le rapport et un angle de $s$.

**3.** Pour tout nombre complexe $z$ on pose : $Q(z) = z^2 - (5 - i)z + 8 - i$. On note $\Gamma$ l'ensemble des points $M$ d'affixe $z$ tels que $Q(z)$ soit imaginaire pur (ou nul).

**a)** En posant $z = x + iy$, donner une équation cartésienne de $\Gamma$ et montrer que $\Gamma$ est une hyperbole de centre $\Omega\left(\dfrac{5}{2} ; -\dfrac{1}{2}\right)$.

**b)** Préciser les sommets et les asymptotes de $\Gamma$ puis la construire.
""", chapitres=["Similitudes planes directes"])

_add("bac-c-2013-sn-math-ex3", FN, r"""
**Exercice 3 (4 points)**

Soit la fonction $f$ définie sur $\mathbb{R}$ par $f(x) = (3 - x)e^x$. Soit $(C)$ la courbe représentative de $f$ dans un repère orthonormé $(O ; \vec{\imath}, \vec{\jmath})$.

**1. a)** Justifier et interpréter graphiquement les limites suivantes : $\displaystyle\lim_{x \to -\infty} f(x) = 0$, $\displaystyle\lim_{x \to +\infty} f(x) = -\infty$ et $\displaystyle\lim_{x \to +\infty} \dfrac{f(x)}{x} = -\infty$.

**b)** Dresser le tableau de variation de $f$.

**c)** Tracer la courbe $(C)$.

**d)** Vérifier que la fonction $f$ est solution de l'équation différentielle $y' - y = -e^x$ et calculer l'aire du domaine plan limité par la courbe $(C)$, l'axe des abscisses et les droites d'équations $x = 0$ et $x = 3$.

**2.** On considère la suite numérique $(U_n)$ définie pour tout entier naturel $n \geq 1$ par : $U_n = \dfrac{3^n}{n!}$.

**a)** Montrer que pour tout entier naturel $n \geq 3$, $0 \leq \dfrac{U_{n+1}}{U_n} \leq \dfrac{3}{4}$.

**b)** Montrer que pour tout entier naturel $n \geq 3$, $0 \leq U_n \leq \dfrac{9}{2}\left(\dfrac{3}{4}\right)^{n-3}$. En déduire $\displaystyle\lim_{n \to +\infty} U_n$.

**3.** Pour tout entier naturel $n \geq 1$, on pose $I_n = \dfrac{1}{n!}\displaystyle\int_0^3 (3 - x)^n e^x\,dx$ et $S_n = \displaystyle\sum_{k=0}^{n} \dfrac{3^k}{k!} = 1 + 3 + \dfrac{3^2}{2!} + \dfrac{3^3}{3!} + \cdots + \dfrac{3^n}{n!}$.

**a)** Justifier que $I_1 = e^3 - 4$.

**b)** Montrer que pour tout entier naturel $n \geq 1$, $0 \leq I_n \leq (e^3 - 1)U_n$. En déduire $\displaystyle\lim_{n \to +\infty} I_n$.

**c)** En utilisant une intégration par parties, montrer que $I_{n+1} = I_n - U_{n+1}$.

**d)** Démontrer par récurrence que pour tout entier naturel $n \geq 1$, $e^3 = 1 + 3 + \dfrac{3^2}{2!} + \dfrac{3^3}{3!} + \cdots + \dfrac{3^n}{n!} + I_n$. En déduire que $\displaystyle\lim_{n \to +\infty} S_n = e^3$.
""", chapitres=[IN, "Suites numériques", "Équations différentielles"])

_add("bac-c-2013-sn-math-ex4", FN, r"""
**Exercice 4 (4,5 points)**

**1.** On considère la fonction $g$ définie sur $[0 ; +\infty[$ par $g(x) = 1 + x^3 - 3x^3\ln x$ si $x > 0$ et $g(0) = 1$.

**a)** Montrer que $g$ est continue en $0^+$ et que $\displaystyle\lim_{x \to +\infty} g(x) = -\infty$.

**b)** Dresser le tableau de variation de $g$.

**c)** Montrer que l'équation $g(x) = 0$ admet dans $]0 ; +\infty[$ une unique solution $\alpha$ et que $1 < \alpha < 2$. En déduire le signe de $g(x)$ sur $[0 ; +\infty[$.

**2.** On considère la fonction $f$ définie sur $]0 ; +\infty[$ par $f(x) = \dfrac{\ln x}{1 + x^3}$.

**a)** Calculer $\displaystyle\lim_{x \to 0^+} f(x)$ et $\displaystyle\lim_{x \to +\infty} f(x)$.

**b)** Vérifier que pour tout $x \in ]0 ; +\infty[$, $f'(x) = \dfrac{g(x)}{x(1 + x^3)^2}$. En déduire le tableau de variation de $f$.

**3.** Pour tout $x \in ]1 ; +\infty[$, on pose $F(x) = \displaystyle\int_1^x f(t)\,dt$.

**a)** Montrer que $F$ est dérivable sur $[1 ; +\infty[$. Calculer $F'(x)$ et déterminer le sens de variation de $F$.

**b)** Vérifier que pour tout $t$ de $[1 ; +\infty[$, on a : $\dfrac{\ln t}{(1 + t)^3} \leq f(t) \leq \dfrac{\ln t}{t^3}$.

**c)** En utilisant une intégration par parties, calculer $\displaystyle\int_1^x \dfrac{\ln t}{t^3}\,dt$.

**d)** Déterminer les réels $a$, $b$ et $c$ tels que pour tout $t > 0$ : $\dfrac{1}{t(1 + t)^2} = \dfrac{a}{t} + \dfrac{b}{1 + t} + \dfrac{c}{(1 + t)^2}$.

**4. a)** En utilisant les résultats précédents, déduire que pour tout $x \in ]1 ; +\infty[$ :
$$-\dfrac{\ln x}{2(1 + x)^2} - \dfrac{1}{2}\ln\left(\dfrac{x + 1}{x}\right) + \dfrac{1}{2(x + 1)} - \dfrac{1 - 2\ln 2}{4} \leq F(x) \leq \dfrac{1}{4} - \dfrac{1}{4x^2} - \dfrac{\ln x}{2x^2}.$$

**b)** On admet que $\displaystyle\lim_{x \to +\infty} F(x) = \ell$. Montrer que : $-\dfrac{1}{4} + \dfrac{1}{2}\ln 2 \leq \ell \leq \dfrac{1}{4}$.

**c)** Tracer l'allure générale de la courbe de $F$.
""", chapitres=[IN])
