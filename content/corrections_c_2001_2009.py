"""Corrections — maths série C, sessions 2001 à 2009 (normales et complémentaires).

Transcrites des corrigés officiels publiés dans le recueil de l'IPN « Annales du
Baccalauréat National, Mathématiques séries C & TMGM » (IPN/Mr/2012-2013),
MATH_C_recueil_2002-2012_corrige.pdf (pages 99 à 195), dans leur forme : méthode,
étapes et notations des correcteurs. Les coquilles et erreurs du corrigé sont
corrigées et signalées dans la note de l'exercice ; une question que le corrigé
officiel ne traite pas est rédigée dans le même style et signalée comme complément.
Chaque résultat est contrôlé par le calcul (CHECKS).

Les énoncés viennent de enonces_c_2001_2009 (sujets officiels, non réécrits).
"""
from enonces_c_2001_2009 import ENONCES as _E

CORRECTIONS: dict[str, dict] = {}
CHECKS: dict[str, list[str]] = {}
CPLX = "Nombres complexes"
FN = "Fonctions Logarithmes et Exponentielles"
IN = "Intégration et Primitives"
SIM = "Similitudes planes directes"
CON = "Coniques"


def _add(eid, _chapitre, correction, note="", checks=None):
    assert eid in _E and eid not in CORRECTIONS, eid
    CORRECTIONS[eid] = {"enonce": _E[eid]["enonce"], "correction": correction.strip() + "\n", "note": note}
    CHECKS[eid] = list(checks or [])


_add("bac-c-2009-sn-math-ex1", CPLX, r"""
**1. a)** $E_{\frac{\pi}{2}}$ : $z^2 - 2(1 + i)z + 2i = 0$ ;

$\Delta' = (1 + i)^2 - 2i = 2i - 2i = 0 \Rightarrow z = 1 + i$ (solution double).

$E_\pi$ : $z^2 - 2z = 0 \iff z(z - 2) = 0 \iff z = 0$ ou $z = 2$.

**b)** $\Delta = 4(1 + i\sin\theta)^2 - 4(2i\sin\theta) = 4(1 + 2i\sin\theta - \sin^2\theta) - 8i\sin\theta = 4(1 - \sin^2\theta) = 4\cos^2\theta \Rightarrow$

$$z' = \dfrac{2(1 + i\sin\theta) + 2\cos\theta}{2} = 1 + \cos\theta + i\sin\theta \ ; \quad z'' = \dfrac{2(1 + i\sin\theta) - 2\cos\theta}{2} = 1 - \cos\theta + i\sin\theta$$

(si $\cos\theta \geq 0$, on a bien $\operatorname{Re} z' \geq \operatorname{Re} z''$).

**2. a)** $z' - 1 = \cos\theta + i\sin\theta = e^{i\theta}$ et $z'' - 1 = -\cos\theta + i\sin\theta = -e^{-i\theta} = e^{i(\pi - \theta)}$.

Donc $|z' - 1| = 1$ et $|z'' - 1| = 1$ ; puis $\arg(z' - 1) = \theta$ et $\arg(z'' - 1) = \pi - \theta$. D'où, avec $A(1)$ :

$AM' = 1$ ; $(\vec{u}, \overrightarrow{AM'}) = \theta$, $\theta \in [0 ; 2\pi[$ et $AM'' = 1$ ; $(\vec{u}, \overrightarrow{AM''}) = \pi - \theta$.

Donc le lieu géométrique $\Gamma$ des points $M'$ et $M''$ est le cercle de centre $A(1)$ et de rayon $1$.

**b)** $z_{\overrightarrow{M''M'}} = z' - z'' = 2\cos\theta \in \mathbb{R}$.

Donc, si $M' \neq M''$, la direction de $(M'M'')$ est la direction fixe de l'axe réel.

**c)** Construction : le cercle $\Gamma$ de centre $A(1 ; 0)$ et de rayon $1$ ; pour $\theta = \dfrac{\pi}{6}$, $M'\left(1 + \dfrac{\sqrt{3}}{2} ; \dfrac{1}{2}\right)$ et $M''\left(1 - \dfrac{\sqrt{3}}{2} ; \dfrac{1}{2}\right)$.

**3. a)** $z_G = \dfrac{3z' + 2z''}{5} = \dfrac{3 + 3i\sin\theta + 3\cos\theta + 2 + 2i\sin\theta - 2\cos\theta}{5} = 1 + \dfrac{1}{5}\cos\theta + i\sin\theta$.

**b)** $G(x ; y)$ ; on a : $x = 1 + \dfrac{1}{5}\cos\theta$ et $y = \sin\theta$.

Donc $\Gamma'$ : $\big(5(x - 1)\big)^2 + y^2 = 1$, soit $\dfrac{(x - 1)^2}{\frac{1}{25}} + y^2 = 1$ ; d'où $\Gamma'$ est une ellipse.

**c)** Les éléments caractéristiques demandés :

- Centre : $A(1 ; 0)$.
- Sommets : $\left(\dfrac{6}{5} ; 0\right)$ ; $\left(\dfrac{4}{5} ; 0\right)$ ; $(1 ; 1)$ ; $(1 ; -1)$.
- Excentricité : le grand axe est porté par la droite $x = 1$, avec $a = 1$ et $b = \dfrac{1}{5}$ ; $c = \sqrt{a^2 - b^2} = \sqrt{1 - \dfrac{1}{25}} = \dfrac{2\sqrt{6}}{5}$, d'où $e = \dfrac{c}{a} = \dfrac{2\sqrt{6}}{5}$.

Construction : $\Gamma'$ est tracée dans le repère précédent, à l'intérieur du cercle $\Gamma$, tangente à $\Gamma$ en $(1 ; 1)$ et $(1 ; -1)$.
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 99). Compléments rédigés (absents du corrigé officiel) : "
           "l'excentricité en 3.c) et la description des constructions (les figures du corrigé ne sont pas reproduites)."),
   checks=[
    "close(((1 + I)**2 - 2*I), 0)",
    "all(close(w**2 - 2*(1 + I*sin(t))*w + 2*I*sin(t), 0) for t in [0.3, 2.1, 4.4] for w in [1 + cos(t) + I*sin(t), 1 - cos(t) + I*sin(t)])",
    "all(close((3*(1 + cos(t) + I*sin(t)) + 2*(1 - cos(t) + I*sin(t)))/5, 1 + cos(t)/5 + I*sin(t)) for t in [0.3, 2.1])",
    "all(close((5*(cos(t)/5))**2 + sin(t)**2, 1) for t in [0.3, 2.1])",
    "close(sqrt(1 - Rational(1, 25)), 2*sqrt(6)/5)",
])

_add("bac-c-2009-sn-math-ex2", FN, r"""
**1. a)** $f'(x) = 2x\ln(x + 1) + x^2\left(\dfrac{1}{x + 1}\right) = 2x\ln(x + 1) + \dfrac{x^2}{x + 1}$.

Or :
- $x > -1$ ; $x + 1 > 0$ ; $\dfrac{x^2}{x + 1} \geq 0$ ;
- $-1 < x \leq 0 \iff 0 < x + 1 \leq 1 \iff \ln(x + 1) \leq 0$ et $2x\ln(x + 1) \geq 0$ ;
- $0 \leq x \iff 1 \leq x + 1 \iff \ln(x + 1) \geq 0$ et $2x\ln(x + 1) \geq 0$.

Donc $\forall x \in ]-1 ; +\infty[$, $f'(x) \geq 0$ (et $f'$ ne s'annule qu'en $0$). D'où $f$ est strictement croissante sur $]-1 ; +\infty[$.

**b)** $T$ : $y = f'(0)(x - 0) + f(0)$ ; $T$ : $y = 0$ et on a $f(x) - y = f(x) = x^2\ln(x + 1)$.

| $x$ | $-1$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $x^2$ | | $+$ | $0$ | $+$ | |
| $\ln(x + 1)$ | | $-$ | $0$ | $+$ | |
| $f(x) - y$ | | $-$ | $0$ | $+$ | |
| Position | | $T$ au-dessus de $C_f$ | | $C_f$ au-dessus de $T$ | |

La courbe traverse sa tangente en $O$ : $O$ est un point d'inflexion de $(C)$.

**c)** $\lim\limits_{x \to -1^+} f(x) = -\infty$ (car $x^2 \to 1$ et $\ln(x + 1) \to -\infty$) et $\lim\limits_{x \to +\infty} f(x) = +\infty$.

| $x$ | $-1$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $+$ | |
| $f(x)$ | $-\infty$ | $\nearrow$ | $0$ | $\nearrow$ | $+\infty$ |

**2. a)** Comme $f$ est continue et strictement croissante, alors $f$ réalise une bijection de $]-1 ; +\infty[$ sur $\mathbb{R}$, d'où $f$ admet une fonction réciproque $g$.

**b)** $(C)$ et $(C')$ sont symétriques par rapport à la droite $y = x$ et $f$ est croissante : leurs points communs sont sur cette droite.

$f(x) = x \iff x^2\ln(x + 1) = x \iff x\big(x\ln(x + 1) - 1\big) = 0 \iff x = 0$ ou $\varphi(x) = 0$, où $\varphi(x) = x\ln(x + 1) - 1$ ;

$\varphi'(x) = \ln(x + 1) + \dfrac{x}{x + 1}$ ; $x + 1 > 0$.

| $x$ | $-1$ | | $\alpha$ | | $0$ | | $\beta$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|---|---|
| $x$ | | $-$ | | $-$ | $0$ | $+$ | | $+$ | |
| $\ln(x + 1)$ | | $-$ | | $-$ | $0$ | $+$ | | $+$ | |
| $\varphi'(x)$ | | $-$ | | $-$ | $0$ | $+$ | | $+$ | |
| $\varphi(x)$ | $+\infty$ | $\searrow$ | $0$ | $\searrow$ | $-1$ | $\nearrow$ | $0$ | $\nearrow$ | $+\infty$ |

Le tableau de variation de $\varphi$ montre que l'équation $\varphi(x) = 0$ admet deux solutions $\alpha$ et $\beta$ telles que $\alpha \in ]-1 ; 0[$ ($\alpha$ strictement négative) et $\beta > 0$. Les courbes $(C)$ et $(C')$ se coupent donc en trois points d'abscisses $\alpha$, $0$ et $\beta$. On a : $\varphi(-0{,}8) > 0$ et $\varphi(-0{,}7) < 0$, d'où $-0{,}8 < \alpha < -0{,}7$.

**c)** Calcul de limites :

- $\lim\limits_{x \to +\infty} \dfrac{f(x)}{x} = \lim\limits_{x \to +\infty} x\ln(x + 1) = +\infty \Rightarrow (C)$ admet une branche parabolique de direction $(Oy)$ en $+\infty$.
- $\lim\limits_{x \to -1^+} f(x) = -\infty \Rightarrow x = -1$ est asymptote verticale.

En plus, $(C)$ et $(C')$ sont symétriques par rapport à la droite $y = x$. (La figure du corrigé n'est pas reproduite.)

**3. a)** On divise $x^3$ par $x + 1$ (schéma de Horner) :

Donc $\forall x \in ]-1 ; +\infty[$ : $\dfrac{x^3}{x + 1} = x^2 - x + 1 - \dfrac{1}{x + 1}$, d'où $a = 1$ ; $b = -1$ ; $c = 1$ et $d = -1$.

**b)** Sur $[\alpha ; 0]$, $(C)$ est au-dessus de la droite $y = x$ ; par symétrie, l'aire cherchée est

$$\mathcal{A} = 2\int_\alpha^0 \big(f(x) - x\big)\,dx = 2\int_\alpha^0 x^2\ln(x + 1)\,dx - \int_\alpha^0 2x\,dx.$$

Par parties ($u = \ln(x + 1)$, $v' = x^2$) :

$$2\int_\alpha^0 x^2\ln(x + 1)\,dx = 2\left[\dfrac{1}{3}x^3\ln(x + 1)\right]_\alpha^0 - \dfrac{2}{3}\int_\alpha^0 \dfrac{x^3}{x + 1}\,dx = -\dfrac{2}{3}\alpha^3\ln(\alpha + 1) - \dfrac{2}{3}\left[\dfrac{1}{3}x^3 - \dfrac{1}{2}x^2 + x - \ln(x + 1)\right]_\alpha^0$$

$$= -\dfrac{2}{3}\alpha^3\ln(\alpha + 1) + \dfrac{2}{9}\alpha^3 - \dfrac{1}{3}\alpha^2 + \dfrac{2}{3}\alpha - \dfrac{2}{3}\ln(\alpha + 1),$$

et $-\displaystyle\int_\alpha^0 2x\,dx = -\left[x^2\right]_\alpha^0 = \alpha^2$. D'où

$$\mathcal{A} = \dfrac{2}{9}\alpha^3 + \dfrac{2}{3}\alpha^2 + \dfrac{2}{3}\alpha - \dfrac{2}{3}(\alpha^3 + 1)\ln(\alpha + 1).$$

Or $f(\alpha) = \alpha \iff \alpha^2\ln(\alpha + 1) = \alpha \iff \ln(\alpha + 1) = \dfrac{1}{\alpha}$. Donc $\dfrac{2}{3}(\alpha^3 + 1)\ln(\alpha + 1) = \dfrac{2}{3}\alpha^2 + \dfrac{2}{3\alpha}$ et

$$\mathcal{A} = \left(\dfrac{2}{9}\alpha^3 + \dfrac{2}{3}\alpha - \dfrac{2}{3\alpha}\right) \times 4\ \text{cm}^2.$$
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 99-100). Le calcul d'aire du corrigé contient des erreurs de signe "
           "et aboutit à (2α³/9 + 4α²/3 + α/3 − 2/(3α)) × 4 cm², qui vaut environ 1,29 unité d'aire pour α ≈ −0,741 ; l'aire vraie est 0,316 unité d'aire : "
           "le calcul est refait selon la même méthode. Compléments rédigés : le tableau de variation 1.c), l'interprétation en 1.b) "
           "et la justification que les points communs à (C) et (C') sont sur y = x."),
   checks=[
    "same(diff(x**2*log(x + 1), x), 2*x*log(x + 1) + x**2/(x + 1))",
    "same(x**3/(x + 1), x**2 - x + 1 - 1/(x + 1))",
    "(-Rational(8, 10))*log(Rational(2, 10)) - 1 > 0 and (-Rational(7, 10))*log(Rational(3, 10)) - 1 < 0",
    "racine(x*log(x + 1) - 1, -0.8, -0.7)",
    "close(2*Integral(x**2*log(x + 1) - x, (x, nsolve(x*log(x + 1) - 1, x, -0.75), 0)).evalf(), (lambda a: 2*a**3/9 + 2*a/3 - 2/(3*a))(nsolve(x*log(x + 1) - 1, x, -0.75)), 1e-8)",
])

_add("bac-c-2009-sn-math-ex3", FN, r"""
**1. a)** $f_1(x) = xe^{-x}$ ; $D_f = \mathbb{R}$.

- Limites aux bornes de $D_f$ : $\lim\limits_{x \to -\infty} f_1(x) = -\infty$ ; $\lim\limits_{x \to +\infty} f_1(x) = 0 \Rightarrow y = 0$ est asymptote horizontale ; $\lim\limits_{x \to -\infty} \dfrac{f_1(x)}{x} = +\infty \Rightarrow C_1$ admet une branche parabolique de direction $(Oy)$ en $-\infty$.
- Dérivée et sens de variation : $f_1'(x) = e^{-x} - xe^{-x} = (1 - x)e^{-x}$ ; $f_1'(x) \geq 0$ pour $x \leq 1$ ; $f_1'(x) \leq 0$ pour $x \geq 1$.
- Tableau de variations :

| $x$ | $-\infty$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f_1'(x)$ | | $+$ | $0$ | $-$ | |
| $f_1(x)$ | $-\infty$ | $\nearrow$ | $e^{-1}$ | $\searrow$ | $0$ |

- Représentation de $C_1$ : elle passe par $O$, monte jusqu'à $\left(1 ; \dfrac{1}{e}\right)$ puis se rapproche de l'axe des abscisses (figure du corrigé non reproduite).

**b)** Calcul d'aire : $\mathcal{A} = \displaystyle\int_0^1 f_1(x)\,dx = \int_0^1 xe^{-x}\,dx$. On pose $u(x) = x$, $v'(x) = e^{-x} \Rightarrow u'(x) = 1$, $v(x) = -e^{-x}$ :

$$\int_0^1 f_1(x)\,dx = -\left[xe^{-x}\right]_0^1 + \int_0^1 e^{-x}\,dx = \left[-xe^{-x} - e^{-x}\right]_0^1 = \left(-\dfrac{1}{e} - \dfrac{1}{e}\right) + (0 + 1) = 1 - \dfrac{2}{e}\ \text{u.a.}$$

**2. a)** $f_n(x)$ est indépendante de $n \iff x^n$ est indépendant de $n \iff x = 0$ ou $x = 1$. D'où les points cherchés ont pour coordonnées $(0 ; 0)$ et $\left(1 ; \dfrac{1}{e}\right)$.

**b)** $f_{n+1}(x) - f_n(x) = (x^{n+1} - x^n)e^{-x} = x^n(x - 1)e^{-x}$. On distingue deux cas.

- $n$ pair :

| $x$ | $-\infty$ | | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $x^n$ | | $+$ | $0$ | $+$ | | $+$ | |
| $x - 1$ | | $-$ | | $-$ | $0$ | $+$ | |
| $f_{n+1}(x) - f_n(x)$ | | $-$ | $0$ | $-$ | $0$ | $+$ | |
| Position | | $C_n$ au-dessus de $C_{n+1}$ | | $C_n$ au-dessus de $C_{n+1}$ | | $C_{n+1}$ au-dessus de $C_n$ | |

- $n$ impair :

| $x$ | $-\infty$ | | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $x^n$ | | $-$ | $0$ | $+$ | | $+$ | |
| $x - 1$ | | $-$ | | $-$ | $0$ | $+$ | |
| $f_{n+1}(x) - f_n(x)$ | | $+$ | $0$ | $-$ | $0$ | $+$ | |
| Position | | $C_{n+1}$ au-dessus de $C_n$ | | $C_n$ au-dessus de $C_{n+1}$ | | $C_{n+1}$ au-dessus de $C_n$ | |

**3. a)** On a : $I_1 = \displaystyle\int_0^1 f_1(x)\,dx = 1 - \dfrac{2}{e} = 1 - 2e^{-1}$ (question 1.b).

**b)** $I_{n+1} = \displaystyle\int_0^1 x^{n+1}e^{-x}\,dx$ ; on pose $u(x) = x^{n+1}$, $v'(x) = e^{-x} \Rightarrow u'(x) = (n + 1)x^n$, $v(x) = -e^{-x}$ :

$$I_{n+1} = \left[-e^{-x}x^{n+1}\right]_0^1 + (n + 1)\int_0^1 x^ne^{-x}\,dx = -e^{-1} + (n + 1)I_n.$$

**c)** On a : $0 \leq x \leq 1 \Rightarrow -1 \leq -x \leq 0 \Rightarrow e^{-1} \leq e^{-x} \leq 1 \Rightarrow 0 \leq x^ne^{-x} \leq x^n \Rightarrow 0 \leq \displaystyle\int_0^1 x^ne^{-x}\,dx \leq \int_0^1 x^n\,dx$

$$\Rightarrow 0 \leq I_n \leq \left[\dfrac{1}{n + 1}x^{n+1}\right]_0^1 \Rightarrow 0 \leq I_n \leq \dfrac{1}{n + 1}.$$

$\lim\limits_{n \to +\infty} I_n = 0$, d'après le théorème des gendarmes.

**4. a)** On a : $I_{n+1} = -e^{-1} + (n + 1)I_n \Rightarrow eI_{n+1} = -1 + e(n + 1)I_n \Rightarrow eI_{n+1} - e(n + 1)I_n = -1 \Rightarrow$

$$\dfrac{eI_{n+1}}{(n + 1)!} - \dfrac{e(n + 1)I_n}{(n + 1)!} = \dfrac{-1}{(n + 1)!} \Rightarrow J_{n+1} - \dfrac{eI_n}{n!} = \dfrac{-1}{(n + 1)!} \Rightarrow J_{n+1} - J_n = \dfrac{-1}{(n + 1)!}\ ;\ \forall n \in \mathbb{N}^*.$$

**b)** On a, d'après la relation précédente : $J_2 - J_1 = \dfrac{-1}{2!}$ ; $J_3 - J_2 = \dfrac{-1}{3!}$ ; … ; $J_n - J_{n-1} = \dfrac{-1}{n!}$.

En sommant membre à membre et après simplification : $J_n - J_1 = -\left(\dfrac{1}{2!} + \dfrac{1}{3!} + \cdots + \dfrac{1}{n!}\right)$. Or

$$J_1 = \dfrac{e}{1!}I_1 = e(1 - 2e^{-1}) = e - 2 = e - \left(\dfrac{1}{0!} + \dfrac{1}{1!}\right).$$

Donc on en déduit que : $J_n = e - \left(\dfrac{1}{0!} + \dfrac{1}{1!} + \dfrac{1}{2!} + \dfrac{1}{3!} + \cdots + \dfrac{1}{n!}\right)$.

**c)** On a : $0 \leq J_n = \dfrac{e}{n!}I_n \leq \dfrac{e}{n!(n + 1)}$, donc $\lim\limits_{n \to +\infty} J_n = 0$. Or $\dfrac{1}{0!} + \dfrac{1}{1!} + \cdots + \dfrac{1}{n!} = e - J_n \Rightarrow$

$$\lim\limits_{n \to +\infty}\left(\dfrac{1}{0!} + \dfrac{1}{1!} + \dfrac{1}{2!} + \cdots + \dfrac{1}{n!}\right) = e.$$
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 101-102). Corrigé : dans les tableaux, la borne de gauche est −∞ (le corrigé écrit 0 ou −1). "
           "Compléments : la réponse de 3.a) renvoie à 1.b), et en 4.c) l'encadrement de J_n remplace « lim e/n! × lim I_n = 0 × 0 »."),
   checks=[
    "same(diff(x*exp(-x), x), (1 - x)*exp(-x))",
    "integ(x*exp(-x), 0, 1, 1 - 2/E)",
    "all(close(Integral(x**(k + 1)*exp(-x), (x, 0, 1)).evalf(), -exp(-1) + (k + 1)*Integral(x**k*exp(-x), (x, 0, 1)).evalf(), 1e-12) for k in [1, 2, 5])",
    "all(close(E/factorial(k)*Integral(x**k*exp(-x), (x, 0, 1)).evalf(), E - sum(1/factorial(j) for j in range(k + 1)), 1e-12) for k in [1, 3, 6])",
])

_add("bac-c-2009-sn-math-ex4", SIM, r"""
**1. a)** Comme $AC = BD$ et $\overrightarrow{AC} \neq \overrightarrow{BD}$, il existe une unique rotation $r_1$ telle que $r_1(A) = B$ et $r_1(C) = D$ ; l'angle de $r_1$ est $(\overrightarrow{AC}, \overrightarrow{BD}) = \dfrac{\pi}{2}$.

On a : $(\overrightarrow{PA}, \overrightarrow{PB}) = (\overrightarrow{PC}, \overrightarrow{PD}) = \dfrac{\pi}{2} \Rightarrow P \in \Gamma_1$ et $P \in \Gamma_3$.

**b)** Comme $r_2(A) = D$ et $r_2(C) = B$, l'angle de $r_2$ est $(\overrightarrow{AC}, \overrightarrow{DB}) = (\overrightarrow{AC}, \overrightarrow{BD}) - \pi = \dfrac{\pi}{2} - \pi = -\dfrac{\pi}{2}$.

Donc $(\overrightarrow{QA}, \overrightarrow{QD}) = (\overrightarrow{QC}, \overrightarrow{QB}) = -\dfrac{\pi}{2} \Rightarrow Q \in \Gamma_2 \cap \Gamma_4$.

**c)** Par conservation du milieu :

- $r_1(M) = N \Rightarrow PMN$ est isocèle rectangle en $P$ ;
- $r_2(M) = N \Rightarrow QMN$ est isocèle rectangle en $Q$.

$\Rightarrow PMQN$ est un carré.

**2. a)** Comme $PAP_1B$ et $PCP_2D$ sont des carrés directs : $(\overrightarrow{PA}, \overrightarrow{PP_1}) = (\overrightarrow{PC}, \overrightarrow{PP_2}) = \dfrac{\pi}{4}$ et $\dfrac{PP_1}{PA} = \dfrac{PP_2}{PC} = \dfrac{1}{\cos\frac{\pi}{4}} = \sqrt{2}$. Or $A \neq C$ et $P_1 \neq P_2 \Rightarrow$ il existe une similitude directe unique $s_1$ telle que $s_1(A) = P_1$ et $s_1(C) = P_2$.

Le centre de $s_1$ est $P$ ; son rapport est $\sqrt{2}$ et son angle est $\dfrac{\pi}{4}$.

**b)** Comme $(\overrightarrow{PM}, \overrightarrow{PQ}) = \dfrac{\pi}{4}$ et $\dfrac{PQ}{PM} = \dfrac{1}{\cos\frac{\pi}{4}} = \sqrt{2} \Rightarrow s_1(M) = Q$. Or $M$ est le milieu de $[AC]$, donc par conservation du milieu $Q$ est le milieu de $[P_1P_2]$.

Puis on a $H \in \Gamma_1 \cap \Gamma_3$ (car $(AC) \perp (BD)$), d'où :

$$(\overrightarrow{HP_1}, \overrightarrow{HP_2}) = (\overrightarrow{HP_1}, \overrightarrow{HP}) + (\overrightarrow{HP}, \overrightarrow{HP_2}) = \dfrac{\pi}{2} + \dfrac{\pi}{2} = \pi$$

$\Rightarrow$ les points $P_1$, $P_2$, $Q$ et $H$ sont alignés.

**3. a)** Comme $QBQ_1C$ et $QDQ_2A$ sont des carrés directs, alors :

$(\overrightarrow{QQ_1}, \overrightarrow{QC}) = (\overrightarrow{QQ_2}, \overrightarrow{QA}) = (\overrightarrow{QP}, \overrightarrow{QM}) = \dfrac{\pi}{4}$ et $\dfrac{QC}{QQ_1} = \dfrac{QA}{QQ_2} = \dfrac{QM}{QP} = \cos\dfrac{\pi}{4} = \dfrac{\sqrt{2}}{2} = \dfrac{1}{\sqrt{2}}$

$\Rightarrow s_2(Q_1) = C$, $s_2(Q_2) = A$ et $s_2(P) = M$.

**b)** Or $s_2^{-1}$ conserve le milieu, d'où $P$ est le milieu de $[Q_1Q_2]$ ; en plus $H \in \Gamma_2 \cap \Gamma_4$, d'où les points $Q_1$, $Q_2$, $P$ et $H$ sont alignés.

**4. a)** $\sigma$ est une similitude directe car elle est la composée de deux similitudes directes. Ses éléments caractéristiques sont :

- l'angle : $\dfrac{\pi}{4} + \dfrac{\pi}{4} = \dfrac{\pi}{2}$ ;
- le rapport : $\sqrt{2} \times \dfrac{1}{\sqrt{2}} = 1$ : $\sigma$ est une rotation d'angle $\dfrac{\pi}{2}$ ;
- le centre : le point $N$, car $\sigma$ est une rotation d'angle $\dfrac{\pi}{2}$ et $\sigma(P) = s_1 \circ s_2(P) = s_1(M) = Q$ ; dans le carré $PMQN$, $NP = NQ$ et $(\overrightarrow{NP}, \overrightarrow{NQ}) = \dfrac{\pi}{2}$.

**b)** Comme $\sigma(Q_1) = s_1\big(s_2(Q_1)\big) = s_1(C) = P_2$ et $\sigma(Q_2) = s_1\big(s_2(Q_2)\big) = s_1(A) = P_1$, $\sigma$ étant une rotation d'angle $\dfrac{\pi}{2}$ :

$$P_1P_2 = Q_1Q_2 \quad \text{et} \quad (\overrightarrow{Q_1Q_2}, \overrightarrow{P_2P_1}) = \dfrac{\pi}{2},\ \text{d'où}\ (\overrightarrow{P_1P_2}, \overrightarrow{Q_1Q_2}) = \dfrac{\pi}{2}\ [2\pi].$$

**5. a)** $r$ est une rotation d'angle $(\overrightarrow{P_1P_2}, \overrightarrow{Q_1Q_2}) = \dfrac{\pi}{2}$. Or, par conservation du milieu, on a $r(Q) = P$ ; d'où le centre de $r$ est $M$ (car $MQ = MP$ et $(\overrightarrow{MQ}, \overrightarrow{MP}) = \dfrac{\pi}{2}$ dans le carré $PMQN$).

**b)** Comme $r(P_2) = Q_2$, donc $(\overrightarrow{MP_2}, \overrightarrow{MQ_2}) = \dfrac{\pi}{2}$.

Or $(\overrightarrow{HP_2}, \overrightarrow{HQ_2}) = (\overrightarrow{HQ}, \overrightarrow{HQ_2}) = (\overrightarrow{AQ}, \overrightarrow{AQ_2}) = \dfrac{\pi}{2}$ $\Rightarrow (\overrightarrow{MP_2}, \overrightarrow{MQ_2}) = (\overrightarrow{HP_2}, \overrightarrow{HQ_2})$ $\Rightarrow$ les points $M$, $H$, $P_2$ et $Q_2$ sont cocycliques.

**c)** De même, les points $M$, $H$, $P_1$, $Q_1$ ; et $N$, $H$, $P_1$, $Q_2$ ; et $N$, $H$, $P_2$, $Q_1$ sont cocycliques.

**d)** D'après le théorème de la médiane appliqué aux triangles $P_2AC$ et $Q_2AC$ ($M$ milieu de $[AC]$), on trouve :

$$P_2A^2 + P_2C^2 = 2P_2M^2 + \dfrac{AC^2}{2} \quad \text{et} \quad Q_2A^2 + Q_2C^2 = 2Q_2M^2 + \dfrac{AC^2}{2}.$$

Or $P_2M = Q_2M$ (car $r(P_2) = Q_2$), d'où $P_2A^2 + P_2C^2 = Q_2A^2 + Q_2C^2$.

**e)** Relations semblables :

- $P_1A^2 + P_1C^2 = Q_1A^2 + Q_1C^2$ ;
- $P_1B^2 + P_1D^2 = Q_2B^2 + Q_2D^2$ ;
- $P_2B^2 + P_2D^2 = Q_1B^2 + Q_1D^2$.
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 102-103). Coquille du corrigé corrigée : en 5.c) il écrit « N₁ ; H ; P₂ ; Q₁ » pour N ; H ; P₂ ; Q₁. "
           "Compléments rédigés : la justification du centre N de σ en 4.a), celle du centre M de r en 5.a) et celle de P₂M = Q₂M en 5.d). Ces résultats sont vérifiés par le calcul sur une figure (A = 0, C = 2, B = 0,5 − 0,6i, D = B + 2i)."),
   checks=[
    # Figure de contrôle : A = 0, C = 2, B = 1/2 - 3i/5, D = B + 2i ; P, Q centres de r1, r2.
    "(lambda A, C, B: (lambda D: (lambda P, Q: abs(abs(P - (A + B)/2) - abs(A - B)/2) < 1e-12 and abs(abs(Q - (B + C)/2) - abs(B - C)/2) < 1e-12)((B - I*A)/(1 - I), (D + I*A)/(1 + I)))(B + 2*I))(0, 2, Rational(1, 2) - 3*I/5)",
    "(lambda A, C, B: (lambda D: (lambda P, Q: close(P + sqrt(2)*exp(I*pi/4)*((A + C)/2 - P), Q))((B - I*A)/(1 - I), (D + I*A)/(1 + I)))(B + 2*I))(0, 2, Rational(1, 2) - 3*I/5)",
    "(lambda A, C, B: (lambda D: (lambda P, Q: close(abs((C + D - P) - (A + B - P)), abs((D + A - Q) - (B + C - Q))) and close(((D + A - Q) - (B + C - Q))/((C + D - P) - (A + B - P)), I))((B - I*A)/(1 - I), (D + I*A)/(1 + I)))(B + 2*I))(0, 2, Rational(1, 2) - 3*I/5)",
    "(lambda A, C, B: (lambda D: (lambda P, Q: close(abs(C + D - P - A)**2 + abs(C + D - P - C)**2, abs(D + A - Q - A)**2 + abs(D + A - Q - C)**2))((B - I*A)/(1 - I), (D + I*A)/(1 + I)))(B + 2*I))(0, 2, Rational(1, 2) - 3*I/5)",
])

_add("bac-c-2009-sc-math-ex1", CPLX, r"""
**1. a)** $f_{\frac{\sqrt{3}}{2}}$ : $z \mapsto z'$ tel que $z' = \left(\dfrac{1}{2} + i\dfrac{\sqrt{3}}{2}\right)z + 1 - \sqrt{3}\,i$.

$\dfrac{1}{2} + \dfrac{\sqrt{3}}{2}i = e^{i\frac{\pi}{3}} \Rightarrow f_{\frac{\sqrt{3}}{2}}$ est une rotation d'angle $\dfrac{\pi}{3}$ et de centre le point d'affixe $\dfrac{1 - i\sqrt{3}}{1 - \left(\frac{1}{2} + i\frac{\sqrt{3}}{2}\right)}$.

Comme $\dfrac{1 - i\sqrt{3}}{1 - \left(\frac{1}{2} + i\frac{\sqrt{3}}{2}\right)} = \dfrac{1 - i\sqrt{3}}{\frac{1}{2} - i\frac{\sqrt{3}}{2}} = 2$, le centre est le point d'affixe $2$.

**b)** $f_{-\frac{1}{2}i}$ : $z \mapsto z'$ tel que $z' = z \Rightarrow f_{-\frac{1}{2}i}$ est l'identité du plan.

**c)** $f_{1 + \frac{1}{2}i}$ : $z \mapsto z'$ tel que $z' = iz + 2 - 2i$.

On a : $i = e^{i\frac{\pi}{2}}$ et $\dfrac{2 - 2i}{1 - i} = 2 \Rightarrow f_{1 + \frac{1}{2}i}$ est la rotation d'angle $\dfrac{\pi}{2}$ et de centre le point d'affixe $2$.

**d)** $f_{2i}$ : $z \mapsto z'$ tel que $z' = -\dfrac{3}{2}z + 5$.

On a : $-\dfrac{3}{2} \in \mathbb{R}^* \setminus \{1\}$ et $\dfrac{5}{1 - \left(-\frac{3}{2}\right)} = \dfrac{5}{\frac{5}{2}} = 2 \Rightarrow f_{2i}$ est l'homothétie de rapport $-\dfrac{3}{2}$ et de centre le point d'affixe $2$.

**2. a)** Calcul de $z_1$ : $z_1 = f(z_0) = f(3) = \left(\dfrac{1}{2} + \omega i\right)3 + 1 - 2\omega i = \dfrac{3}{2} + 3\omega i + 1 - 2\omega i = \dfrac{5}{2} + \omega i$.

$z_2 = f(z_1) = \left(\dfrac{1}{2} + \omega i\right)\left(\dfrac{5}{2} + \omega i\right) + 1 - 2\omega i = \dfrac{9}{4} - \omega^2 + \omega i$.

**b)** Démontrons par récurrence que $z_n = 2 + \left(\dfrac{1}{2\cos\theta}\right)^n e^{in\theta}$.

- Initialisation : vérifions avec $n = 0$ : $z_0 = 2 + (1)e^{i0} = 3$, c'est vrai.
- Hérédité : supposons, pour $n$ donné, que $z_n = 2 + \left(\dfrac{1}{2\cos\theta}\right)^n e^{in\theta}$ et montrons que cela entraîne $z_{n+1} = 2 + \left(\dfrac{1}{2\cos\theta}\right)^{n+1} e^{i(n+1)\theta}$. On a :

$$z_{n+1} = f(z_n) = \left(\dfrac{1}{2} + \omega i\right)\left(2 + \left(\dfrac{1}{2\cos\theta}\right)^n e^{in\theta}\right) + 1 - 2\omega i = 2 + \left(\dfrac{1}{2} + \omega i\right)\left(\dfrac{1}{2\cos\theta}\right)^n e^{in\theta}.$$

Or $\theta = \arg\left(\dfrac{1}{2} + \omega i\right)$, d'où $\cos\theta = \dfrac{\frac{1}{2}}{\left|\frac{1}{2} + \omega i\right|} \Rightarrow \left|\dfrac{1}{2} + \omega i\right| = \dfrac{1}{2\cos\theta} \Rightarrow \dfrac{1}{2} + \omega i = \dfrac{1}{2\cos\theta}e^{i\theta}$.

Donc $z_{n+1} = 2 + \left(\dfrac{1}{2\cos\theta}\right)^{n+1} e^{i(n+1)\theta}$.

Conclusion : $\forall n \in \mathbb{N}$, $z_n = 2 + \left(\dfrac{1}{2\cos\theta}\right)^n e^{in\theta}$.

**c)** $V_n = \left|\left(\dfrac{1}{2\cos\theta}\right)^n e^{in\theta}\right| = \left(\dfrac{1}{2\cos\theta}\right)^n$, car $\cos\theta > 0$.

Donc $(V_n)$ est une suite géométrique de raison $q = \dfrac{1}{2\cos\theta}$.

$(V_n)$ est convergente $\iff -1 < q \leq 1 \iff 0 < \dfrac{1}{2\cos\theta} \leq 1 \iff \cos\theta \geq \dfrac{1}{2} \iff \theta \in \left[-\dfrac{\pi}{3} ; \dfrac{\pi}{3}\right]$.

**d)** $d_n = |z_{n+1} - z_n| = \left(\dfrac{1}{2\cos\theta}\right)^n \left|\dfrac{1}{2\cos\theta}e^{i\theta} - 1\right| = \left(\dfrac{1}{2\cos\theta}\right)^{n+1}\left|e^{i\theta} - 2\cos\theta\right| = V_{n+1}\left|-e^{-i\theta}\right| \Rightarrow d_n = V_{n+1}$.

$S_n = d_0 + d_1 + \cdots + d_n = V_1 + V_2 + \cdots + V_{n+1}$ ; pour $q \neq 1$ :

$$S_n = V_1\,\dfrac{1 - q^{n+1}}{1 - q} = \dfrac{\frac{1}{2\cos\theta}}{1 - \frac{1}{2\cos\theta}}\left(1 - \left(\dfrac{1}{2\cos\theta}\right)^{n+1}\right),$$

et pour $q = 1$ ($\theta = \pm\dfrac{\pi}{3}$), $S_n = n + 1$.

$S_n$ est la longueur de la ligne brisée reliant les points $M_0$, $M_1$, …, $M_{n+1}$.
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 104). Coquilles du corrigé corrigées : en 2.b) il écrit « Zₙ = 2 + 2(…) » et « cos θ = 1/(2|1 + ωi|) » "
           "pour |1/2 + ωi| ; en 2.d) il écrit « Sₙ = V₁ + … + Vₙ » alors que sa formule (en q^{n+1}) est celle de V₁ + … + V_{n+1}. Complément : le cas q = 1."),
   checks=[
    "close((1 - sqrt(3)*I)/(1 - (Rational(1, 2) + sqrt(3)*I/2)), 2)",
    "close(Rational(1, 2) + (-I/2)*I, 1) and close(1 - 2*(-I/2)*I, 0)",
    "close(Rational(1, 2) + (1 + I/2)*I, I) and close(1 - 2*(1 + I/2)*I, 2 - 2*I) and close((2 - 2*I)/(1 - I), 2)",
    "close(Rational(1, 2) + 2*I*I, -Rational(3, 2)) and close(1 - 2*(2*I)*I, 5) and close(5/(1 + Rational(3, 2)), 2)",
    "all(close((Rational(1, 2) + w*I)*(Rational(5, 2) + w*I) + 1 - 2*w*I, Rational(9, 4) - w**2 + w*I) for w in [Rational(1, 3), 2])",
    "all(close(2 + (Rational(1, 2) + w*I)**k, 2 + (1/(2*cos(atan(2*w))))**k*exp(I*k*atan(2*w))) for w in [Rational(1, 3), -2] for k in [1, 4])",
    "all(close(Abs((2 + (Rational(1, 2) + w*I)**(k + 1)) - (2 + (Rational(1, 2) + w*I)**k)), Abs(Rational(1, 2) + w*I)**(k + 1)) for w in [Rational(1, 3), -2] for k in [0, 3])",
])

_add("bac-c-2009-sc-math-ex2", FN, r"""
**1. a)** Étude de $f_0$ : $f_0(x) = \dfrac{e^x}{1 + e^x}$ ; $D_{f_0} = ]-\infty ; +\infty[$.

Limites aux bornes : $\lim\limits_{x \to -\infty} f_0(x) = 0$ ; $\lim\limits_{x \to +\infty} f_0(x) = 1$.

Dérivée et sens de variation : $f_0'(x) = \dfrac{e^x(1 + e^x) - e^x(e^x)}{(1 + e^x)^2} = \dfrac{e^x}{(1 + e^x)^2} > 0$, $\forall x \in \mathbb{R}$.

| $x$ | $-\infty$ | | $+\infty$ |
|---|---|---|---|
| $f_0'(x)$ | | $+$ | |
| $f_0(x)$ | $0$ | $\nearrow$ | $1$ |

**b)** Comme $\lim\limits_{x \to -\infty} f_0(x) = 0$ et $\lim\limits_{x \to +\infty} f_0(x) = 1$, $C_0$ admet deux asymptotes horizontales dont les équations sont $y = 0$ et $y = 1$.

**c)** $f_0\big(2(0) - x\big) + f_0(x) = f_0(-x) + f_0(x) = \dfrac{e^{-x}}{1 + e^{-x}} + \dfrac{e^x}{1 + e^x} = \dfrac{1}{e^x + 1} + \dfrac{e^x}{1 + e^x} = 1 = 2\left(\dfrac{1}{2}\right)$

$\Rightarrow \Omega\left(0 ; \dfrac{1}{2}\right)$ est un centre de symétrie de $C_0$. (Figure du corrigé non reproduite : $C_0$ croît de $y = 0$ à $y = 1$ en passant par $\Omega$.)

**2. a)** $f_1(x) = \dfrac{1}{1 + e^x} = \dfrac{e^{-x}}{e^{-x} + 1} = f_0(-x) \Rightarrow C_1$ est l'image de $C_0$ par la réflexion d'axe $(Oy)$.

**b)** $f_1(x) = \dfrac{1}{1 + e^x} = \dfrac{1 + e^x - e^x}{1 + e^x} = 1 - \dfrac{e^x}{1 + e^x} = 1 - f_0(x)$, d'où $\dfrac{f_1(x) + f_0(x)}{2} = \dfrac{1}{2}$. Donc $C_1$ est l'image de $C_0$ par la réflexion d'axe la droite d'équation $y = \dfrac{1}{2}$.

**c)** $C_1$ se construit à partir de $C_0$ par l'une ou l'autre de ces réflexions (figure du corrigé).

**3. a)** $U_0 = \displaystyle\int_0^1 f_0(x)\,dx = \int_0^1 \dfrac{e^x}{1 + e^x}\,dx \Rightarrow U_0 = \left[\ln(1 + e^x)\right]_0^1 = \ln(1 + e) - \ln 2 = \ln\dfrac{1 + e}{2}$.

$U_1 = \displaystyle\int_0^1 f_1(x)\,dx = \int_0^1 \big(1 - f_0(x)\big)\,dx = \int_0^1 dx - U_0 = 1 - \ln\left(\dfrac{1 + e}{2}\right)$.

**b)** $\forall x \in [0 ; 1]$ : $1 + e^x > 1$, d'où $0 < \dfrac{1}{1 + e^x} < 1 \Rightarrow 0 < f_n(x) < e^{(1-n)x} \Rightarrow 0 < \displaystyle\int_0^1 f_n(x)\,dx < \int_0^1 e^{(1-n)x}\,dx$ ;

$$0 < U_n < \left[\dfrac{1}{1 - n}e^{(1-n)x}\right]_0^1 \Rightarrow 0 < U_n < \dfrac{1}{n - 1} - \dfrac{e^{1-n}}{n - 1} \Rightarrow 0 < U_n < \dfrac{1}{n - 1}.$$

$\lim\limits_{n \to +\infty} U_n = 0$, d'après le théorème des gendarmes.

**4. a)** $U_{n+1} + U_n = \displaystyle\int_0^1 \dfrac{e^{-nx} + e^{(1-n)x}}{e^x + 1}\,dx = \int_0^1 \dfrac{e^{-nx}(1 + e^x)}{e^x + 1}\,dx = \int_0^1 e^{-nx}\,dx = \left[\dfrac{-1}{n}e^{-nx}\right]_0^1 = \dfrac{-1}{ne^n} + \dfrac{1}{n} = \dfrac{1}{n}\left(1 - \dfrac{1}{e^n}\right)$.

Donc $U_{n+1} + U_n = |V_n|$.

**b)** Comme $V_n > 0$ si $n$ est pair et $V_n < 0$ si $n$ est impair :

$V_0 = U_1 + U_0$ ; $V_1 = -U_2 - U_1$ ; $V_2 = U_3 + U_2$ ; … ; $V_n = \begin{cases} U_{n+1} + U_n & \text{si } n \text{ est pair} \\ -U_{n+1} - U_n & \text{si } n \text{ est impair} \end{cases}$

En sommant (les termes se simplifient deux à deux) : $S_n = \begin{cases} U_0 + U_{n+1} & \text{si } n \text{ est pair} \\ U_0 - U_{n+1} & \text{si } n \text{ est impair} \end{cases}$

$\Rightarrow S_n - U_0 = U_{n+1}$ ou $S_n - U_0 = -U_{n+1} \Rightarrow |S_n - U_0| = |U_{n+1}|$.

Or $\lim\limits_{n \to +\infty} U_{n+1} = 0 \Rightarrow \lim\limits_{n \to +\infty} S_n = U_0 = \ln\left(\dfrac{1 + e}{2}\right)$.
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 105). Coquilles du corrigé corrigées : en 4.a) il écrit e^{−(1−nx)} pour e^{(1−n)x} ; "
           "en 4.b) « V₁ = −U₂ − U₀ » pour −U₂ − U₁. Le corrigé démontre U₀ + U₁ = V₀ = 1 sans le dire : on a bien U₀ + U₁ = ∫₀¹ 1 dx = 1."),
   checks=[
    "same(diff(exp(x)/(1 + exp(x)), x), exp(x)/(1 + exp(x))**2)",
    "same(exp(-x)/(1 + exp(-x)) + exp(x)/(1 + exp(x)), 1)",
    "integ(exp(x)/(1 + exp(x)), 0, 1, log((1 + E)/2))",
    "integ(1/(1 + exp(x)), 0, 1, 1 - log((1 + E)/2))",
    "all(close(Integral((exp((1 - k)*x) + exp(-k*x))/(1 + exp(x)), (x, 0, 1)).evalf(), (1 - exp(-k))/k, 1e-12) for k in [1, 2, 5])",
    "all(close(sum((-1)**j/j*(1 - exp(-j)) for j in range(1, k + 1)) + 1 - log((1 + E)/2), (-1)**k*Integral(exp(-k*x)/(1 + exp(x)), (x, 0, 1)).evalf(), 1e-12) for k in [1, 2, 3, 6])",
])

_add("bac-c-2009-sc-math-ex3", SIM, r"""
**1.** Figure illustrant les données et répondant à certaines questions : le triangle $ABC$, le point $D$ (symétrique de $A$ par rapport à $C$), le centre $E$ de $r$, le cercle de centre $C$ passant par $A$, $B$, $D$, $E$, et les cercles de la question 5 (figure du corrigé non reproduite).

**2. a)** Comme $AB = AC$ et $AC = CD$, on a $AB = CD$ ; or $\overrightarrow{AB} \neq \overrightarrow{CD}$ $\Rightarrow$ il existe une unique rotation $r$ telle que $r(A) = C$ et $r(B) = D$.

**b)** L'angle de $r$ est $(\overrightarrow{AB}, \overrightarrow{CD}) = (\overrightarrow{AB}, \overrightarrow{AC}) = \dfrac{\pi}{3}$.

Comme $EA = EC$ et $(\overrightarrow{EA}, \overrightarrow{EC}) = \dfrac{\pi}{3}$, alors $EAC$ est équilatéral direct. D'autre part, $E$ est le centre de $r$.

**3.** Comme $CA = CB = CD = CE = a$, les points $A$, $B$, $D$ et $E$ sont cocycliques ; leur cercle a pour centre $C$ et pour rayon $a$.

**4. a)** Un angle de $s$ est : $(\overrightarrow{BD}, \overrightarrow{BC}) = (\overrightarrow{BD}, \overrightarrow{BA}) + (\overrightarrow{BA}, \overrightarrow{BC}) = \dfrac{1}{2}(\overrightarrow{CD}, \overrightarrow{CA}) - \dfrac{\pi}{3} = \dfrac{\pi}{2} - \dfrac{\pi}{3} = \dfrac{\pi}{6}$ (angle inscrit dans le cercle de centre $C$).

Le rapport de $s$ est : $\dfrac{BC}{BD} = \dfrac{a}{a\sqrt{3}} = \dfrac{\sqrt{3}}{3}$.

**b)** $s \circ s(B) = s(B) = B$ ; $s \circ s(D) = s(C)$. Or $(\overrightarrow{BC}, \overrightarrow{BG}) = \dfrac{\pi}{6}$ et $\dfrac{BG}{BC} = \dfrac{\frac{2}{3} \cdot a\frac{\sqrt{3}}{2}}{a} = \dfrac{\sqrt{3}}{3}$. Alors $s(C) = G$ et $s \circ s(D) = G$.

$s \circ s(E) = s(A)$ ; or $ABC$ et $ACE$ sont équilatéraux, d'où $(\overrightarrow{BE}, \overrightarrow{BA}) = \dfrac{\pi}{6}$ et $\dfrac{BA}{BE} = \dfrac{a}{2 \cdot \frac{a\sqrt{3}}{2}} = \dfrac{1}{\sqrt{3}} = \dfrac{\sqrt{3}}{3}$ : $s(E) = A$, et $s(A) = G'$ où $G'$ est le symétrique de $G$ par rapport à $(AB)$ ; d'où $s \circ s(E) = G'$.

Donc l'image du triangle $BDE$ par $s \circ s$ est le triangle $BGG'$.

**5. a)**
- $f(B) = r \circ s(B) = r(B) = D$ ;
- $g(B) = s \circ r(B) = s(D) = C$ ;
- $f(E) = r \circ s(E) = r(A) = C$ ;
- $g(A) = s \circ r(A) = s(C) = G$.

**b)** Comme $\dfrac{\pi}{3} + \dfrac{\pi}{6} = \dfrac{\pi}{2}$ et $1 \times \dfrac{\sqrt{3}}{3} = \dfrac{\sqrt{3}}{3}$ ($r$ est une similitude d'angle $\dfrac{\pi}{3}$ et de rapport $1$), $f$ et $g$ sont des similitudes directes d'angle $\dfrac{\pi}{2}$ et de rapport $\dfrac{\sqrt{3}}{3}$.

Le centre de $f$ est un point $\Omega_1$ d'intersection des cercles de diamètres $[BD]$ et $[EC]$ (car $f(B) = D$ et $f(E) = C$ avec un angle de $\dfrac{\pi}{2}$).

Le centre de $g$ est un point $\Omega_2$ d'intersection des cercles de diamètres $[BC]$ et $[AG]$ (car $g(B) = C$ et $g(A) = G$).

**c)** Le triangle $\Omega_2EC$ est rectangle en $\Omega_2$ et le triangle $\Omega_2BD$ est rectangle aussi en $\Omega_2$ $\Rightarrow \Omega_2$ est un point commun des cercles de diamètres respectifs $[AG]$, $[BC]$, $[CE]$ et $[BD]$. Particularité : ce point est le centre de $g$, et c'est le milieu de $[AC]$.
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 106). Compléments : la précision « angle inscrit » en 4.a) et la raison du choix des cercles en 5.b). "
           "Le milieu de [AC] est bien le centre de g et appartient aux quatre cercles (contrôlé par le calcul)."),
   checks=[
    "(lambda C: close((2*C - C)/(1 - 0), C))(exp(I*pi/3))",
    "(lambda C: close(1 + (C - 1)/(2*C - 1)*(C - 1), (1 + C)/3))(exp(I*pi/3))",
    "(lambda C: (lambda s, E: (lambda g: close(g(1), C) and close(g(0), (1 + C)/3) and (lambda a, b: close(b/(1 - a), C/2))(g(1) - g(0), g(0)))(lambda z: 1 + s*(E + C*(z - E) - 1)))((C - 1)/(2*C - 1), C/(1 - C)*(1 - 1) + (C - C*0)/(1 - C)))(exp(I*pi/3))",
    "(lambda C: close(Abs((C - 1)/(2*C - 1)), sqrt(3)/3) and close(arg((C - 1)/(2*C - 1)), pi/6))(exp(I*pi/3))",
])

_add("bac-c-2009-sc-math-ex4", FN, r"""
**1. a)** Comme le discriminant de $x^2 - 2x + 2$ est négatif ($\Delta = 4 - 8 = -4$), alors $\forall x \in \mathbb{R}$ : $x^2 - 2x + 2 > 0$ ; or $\forall x \in \mathbb{R}$, $x^2 \geq 0$, donc $f(x)$ existe $\iff x \neq 0 \iff D_f = \mathbb{R}^*$.

**b)** $\lim\limits_{x \to 0} f(x) = +\infty$ (car $\dfrac{x^2 - 2x + 2}{x^2} \to +\infty$) $\Rightarrow x = 0$ est une asymptote verticale de $(C)$.

**c)** $\lim\limits_{x \to -\infty} f(x) = -\infty$ ; $\lim\limits_{x \to +\infty} f(x) = +\infty$ (car $\dfrac{x^2 - 2x + 2}{x^2} \to 1$).

**d)** $\lim\limits_{|x| \to +\infty} \big(f(x) - (2x - 3)\big) = \lim\limits_{|x| \to +\infty} \ln\left(\dfrac{x^2 - 2x + 2}{x^2}\right) = 0 \Rightarrow y = 2x - 3$ est une asymptote oblique de $(C)$. Les deux asymptotes sont $x = 0$ et $D$ : $y = 2x - 3$.

On a $D$ : $y = 2x - 3$, alors $f(x) - y = \ln\left(\dfrac{x^2 - 2x + 2}{x^2}\right)$, qui a le même signe que $\dfrac{x^2 - 2x + 2}{x^2} - 1 = \dfrac{-2x + 2}{x^2}$, qui a le même signe que $-2x + 2$ ; d'où le tableau suivant :

| $x$ | $-\infty$ | | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $f(x) - y$ | | $+$ | ‖ | $+$ | $0$ | $-$ | |
| Position | | $(C)$ au-dessus de $D$ | ‖ | $(C)$ au-dessus de $D$ | | $D$ au-dessus de $(C)$ | |

**2. a)** $f'(x) = 2 + \dfrac{(2x - 2)x^2 - 2x(x^2 - 2x + 2)}{x^4} \times \dfrac{x^2}{x^2 - 2x + 2} = 2\left(1 + \dfrac{x - 2}{x(x^2 - 2x + 2)}\right)$

$$= 2\left(\dfrac{x^3 - 2x^2 + 3x - 2}{x(x^2 - 2x + 2)}\right) = \dfrac{2(x - 1)(x^2 - x + 2)}{x(x^2 - 2x + 2)} = \dfrac{2(x - 1)}{x}\varphi(x)\ ;\ \text{où}\ \varphi(x) = \dfrac{x^2 - x + 2}{x^2 - 2x + 2}.$$

Or le discriminant de $x^2 - x + 2$ est négatif, d'où $x^2 - x + 2 > 0 \Rightarrow \varphi(x) > 0$, $\forall x \neq 0$.

**b)** Le tableau de variation de $f$ :

| $x$ | $-\infty$ | | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $x - 1$ | | $-$ | | $-$ | $0$ | $+$ | |
| $x$ | | $-$ | $0$ | $+$ | | $+$ | |
| $f'(x)$ | | $+$ | ‖ | $-$ | $0$ | $+$ | |
| $f(x)$ | $-\infty$ | $\nearrow$ | $+\infty$ ‖ $+\infty$ | $\searrow$ | $-1$ | $\nearrow$ | $+\infty$ |

**c)** D'après le tableau de variation de $f$ et la continuité de $f$ sur $]-\infty ; 0[$ et $]0 ; +\infty[$, l'équation $f(x) = 0$ admet trois solutions $\alpha$, $\beta$, $\gamma$. Puis on a :

- $f(-0{,}5) < 0$, d'où $-0{,}5 < \alpha < 0$ ;
- $f(0{,}5) < 0$, d'où $0 < \beta < 0{,}5$ ;
- $f(1{,}5) < 0$ et $f(2) > 0$, d'où $1{,}5 < \gamma < 2$.

**d)** Courbe : $(C)$ admet les asymptotes $x = 0$ et $D$, et une tangente horizontale au point $(1 ; -1)$ (figure du corrigé non reproduite).

**3. a)** On a : $\dfrac{2x - 2}{x^2 - 2x + 2} - \dfrac{2}{1 + (x - 1)^2} = \dfrac{2x - 2}{x^2 - 2x + 2} - \dfrac{2}{x^2 - 2x + 2} = \dfrac{2x - 4}{x^2 - 2x + 2}$, d'où $\forall x \in \mathbb{R}$ :

$$\dfrac{2x - 4}{x^2 - 2x + 2} = \dfrac{2x - 2}{x^2 - 2x + 2} - \dfrac{2}{1 + (x - 1)^2}.$$

**b)** $A = \displaystyle\int_2^{1+\sqrt{3}} \dfrac{2x - 2}{x^2 - 2x + 2}\,dx = \left[\ln(x^2 - 2x + 2)\right]_2^{1+\sqrt{3}} = \ln(1 + 2\sqrt{3} + 3 - 2 - 2\sqrt{3} + 2) - \ln 2 = \ln 4 - \ln 2 = \ln 2$.

**c)** $B = \displaystyle\int_2^{1+\sqrt{3}} \dfrac{2}{1 + (x - 1)^2}\,dx$ ; où $x = 1 + \tan t$, $t \in \left[0 ; \dfrac{\pi}{2}\right[$, d'où $x = 2 \iff \tan t = 1 \Rightarrow t = \dfrac{\pi}{4}$ ; $x = 1 + \sqrt{3} \iff \tan t = \sqrt{3} \Rightarrow t = \dfrac{\pi}{3}$ ; $dx = (1 + \tan^2 t)\,dt$ $\Rightarrow$

$$B = \int_{\frac{\pi}{4}}^{\frac{\pi}{3}} \dfrac{2(1 + \tan^2 t)}{1 + \tan^2 t}\,dt = \int_{\frac{\pi}{4}}^{\frac{\pi}{3}} 2\,dt = 2\left[\dfrac{\pi}{3} - \dfrac{\pi}{4}\right] = \dfrac{\pi}{6}.$$

**d)** Sur $[2 ; 1 + \sqrt{3}]$, $x > 1$ donc $(C)$ est au-dessous de $D$ (question 1.d) :

$$S = \int_2^{1+\sqrt{3}} \big((2x - 3) - f(x)\big)\,dx = -\int_2^{1+\sqrt{3}} \ln\left(\dfrac{x^2 - 2x + 2}{x^2}\right)dx.$$

On pose $u(x) = \ln\left(\dfrac{x^2 - 2x + 2}{x^2}\right) \Rightarrow u'(x) = \dfrac{2x - 4}{x(x^2 - 2x + 2)}$ ; $v'(x) = 1 \Rightarrow v(x) = x$, d'où

$$\int_2^{1+\sqrt{3}} \ln\left(\dfrac{x^2 - 2x + 2}{x^2}\right)dx = \left[x\ln\left(\dfrac{x^2 - 2x + 2}{x^2}\right)\right]_2^{1+\sqrt{3}} - \int_2^{1+\sqrt{3}} \dfrac{2x - 4}{x^2 - 2x + 2}\,dx$$

$$= (1 + \sqrt{3})\ln\left(\dfrac{4}{(1 + \sqrt{3})^2}\right) + 2\ln 2 - A + B = (1 + \sqrt{3})\ln\left(\dfrac{4}{(1 + \sqrt{3})^2}\right) + \ln 2 + \dfrac{\pi}{6}.$$

Donc $S = \left((1 + \sqrt{3})\ln\left(\dfrac{(1 + \sqrt{3})^2}{4}\right) - \ln 2 - \dfrac{\pi}{6}\right)$ u.a. $\approx 0{,}49$ u.a.
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 106-107). Corrigé : l'énoncé imprime « + » en 3.a) (coquille signalée dans l'énoncé) ; "
           "en 3.c) le corrigé écrit « tan t = 2 ⇒ t = π/2 » pour tan t = 1 ⇒ t = π/4 ; en 3.d), il calcule ∫(f(x) − (2x − 3)) dx, qui est négatif car (C) est sous D sur [2 ; 1 + √3], "
           "et fait une erreur de signe (2 ln 2 − A = + ln 2) : son résultat (≈ −1,87) est remplacé par S = (1 + √3) ln((1 + √3)²/4) − ln 2 − π/6 ≈ 0,49 u.a. "
           "Compléments : le détail de 1.c), 1.d) et la description de la courbe."),
   checks=[
    "same(diff(2*x - 3 + log((x**2 - 2*x + 2)/x**2), x), 2*(x - 1)*(x**2 - x + 2)/(x*(x**2 - 2*x + 2)))",
    "close(2*(-Rational(1, 2)) - 3 + log(13), -4 + log(13)) and -4 + log(13) < 0 and -2 + log(5) < 0 and log(Rational(5, 9)) < 0 and 1 + log(Rational(1, 2)) > 0",
    "racine(2*x - 3 + log((x**2 - 2*x + 2)/x**2), -0.5, -0.01) and racine(2*x - 3 + log((x**2 - 2*x + 2)/x**2), 0.01, 0.5) and racine(2*x - 3 + log((x**2 - 2*x + 2)/x**2), 1.5, 2)",
    "integ((2*x - 2)/(x**2 - 2*x + 2), 2, 1 + sqrt(3), log(2))",
    "integ(2/(1 + (x - 1)**2), 2, 1 + sqrt(3), pi/6)",
    "integ(-log((x**2 - 2*x + 2)/x**2), 2, 1 + sqrt(3), (1 + sqrt(3))*log((1 + sqrt(3))**2/4) - log(2) - pi/6)",
])

_add("bac-c-2008-sn-math-ex1", FN, r"""
$f(x) = x + \dfrac{1}{e^x + 1}$ ; $x \in \mathbb{R}$.

**1. a)** Étude de $f$.

- $D_f = \mathbb{R}$.
- Limites aux bornes : $\lim\limits_{x \to -\infty} f(x) = -\infty$ ; $\lim\limits_{x \to +\infty} f(x) = +\infty$.
- Dérivée et sens de variation : $f'(x) = 1 - \dfrac{e^x}{(e^x + 1)^2} = \dfrac{(e^x + 1)^2 - e^x}{(e^x + 1)^2} = \dfrac{e^{2x} + e^x + 1}{(e^x + 1)^2} > 0$.
- Tableau de variations :

| $x$ | $-\infty$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | | $+$ | |
| $f(x)$ | $-\infty$ | $\nearrow$ | $+\infty$ |

**b)** D'après le tableau de variation de $f$ : $f$ est continue et strictement croissante de $\mathbb{R}$ vers $\mathbb{R}$, alors $f$ réalise une bijection de $\mathbb{R}$ sur $J = \mathbb{R}$.

**2. a)** $\lim\limits_{x \to -\infty} \big(f(x) - (x + 1)\big) = \lim\limits_{x \to -\infty} \left(\dfrac{1}{e^x + 1} - 1\right) = 1 - 1 = 0$. Donc la droite $D$ d'équation $y = x + 1$ est une asymptote oblique de $(C)$ en $-\infty$.

**b)** $\lim\limits_{x \to +\infty} \big(f(x) - x\big) = \lim\limits_{x \to +\infty} \dfrac{1}{e^x + 1} = 0 \Rightarrow$ la droite $D'$ d'équation $y = x$ est une asymptote oblique de $(C)$ en $+\infty$.

**c)** $f(x) - x = \dfrac{1}{e^x + 1} > 0 \Rightarrow x < f(x)$ ;

$f(x) - (x + 1) = \dfrac{1}{e^x + 1} - 1 = \dfrac{-e^x}{e^x + 1} < 0 \Rightarrow f(x) < x + 1$ ;

$\Rightarrow x \leq f(x) \leq x + 1$. Donc $(C)$ est au-dessus de $D'$ et au-dessous de $D$, c'est-à-dire $(C)$ est située entre $D$ et $D'$.

**d)** $f(-x) + f(x) = -x + \dfrac{1}{e^{-x} + 1} + x + \dfrac{1}{e^x + 1} = \dfrac{1}{e^{-x} + 1} + \dfrac{1}{e^x + 1} = \dfrac{e^x}{1 + e^x} + \dfrac{1}{e^x + 1} = \dfrac{1 + e^x}{1 + e^x} = 1$

$\Rightarrow (C)$ admet un centre de symétrie : $\Omega\left(0 ; \dfrac{1}{2}\right)$.

**e)** $f(-0{,}7) \times f(-0{,}6) < 0$ par le calcul ($f(-0{,}7) \approx -0{,}03$ et $f(-0{,}6) \approx 0{,}05$) ; d'où $(C)$ coupe l'axe des abscisses en un point $A$ d'abscisse $x_0$ où $-0{,}7 < x_0 < -0{,}6$.

**3.** Représentation graphique de $(C)$ : la courbe, croissante, est comprise entre les droites $y = x + 1$ et $y = x$, passe par $\Omega\left(0 ; \dfrac{1}{2}\right)$ et par $A$ (figure du corrigé non reproduite).
""", note="Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 108). Complément : les valeurs approchées de f(−0,7) et f(−0,6).",
   checks=[
    "same(diff(x + 1/(exp(x) + 1), x), (exp(2*x) + exp(x) + 1)/(exp(x) + 1)**2)",
    "same(1/(exp(-x) + 1) + 1/(exp(x) + 1), 1)",
    "racine(x + 1/(exp(x) + 1), -0.7, -0.6)",
])

_add("bac-c-2008-sn-math-ex2", IN, r"""
$\forall n \in \mathbb{N}^*$, $U_n = \displaystyle\int_1^e x^3(\ln x)^n\,dx$.

**1. a)** $U_1 = \displaystyle\int_1^e x^3\ln x\,dx$ ; on pose $u'(x) = x^3$, $v(x) = \ln x \Rightarrow u(x) = \dfrac{1}{4}x^4$, $v'(x) = \dfrac{1}{x}$ :

$$U_1 = \left[\dfrac{x^4}{4}\ln x\right]_1^e - \int_1^e \dfrac{x^4}{4} \times \dfrac{1}{x}\,dx = \dfrac{e^4}{4} - \dfrac{1}{4}\int_1^e x^3\,dx = \dfrac{e^4}{4} - \dfrac{e^4}{16} + \dfrac{1}{16} \Rightarrow U_1 = \dfrac{3e^4 + 1}{16}.$$

**b)** $U_{n+1} - U_n = \displaystyle\int_1^e x^3(\ln x)^{n+1}\,dx - \int_1^e x^3(\ln x)^n\,dx = \int_1^e x^3(\ln x)^n(\ln x - 1)\,dx$.

On a : $1 \leq x \leq e \Rightarrow 0 \leq \ln x \leq 1 \Rightarrow \ln x - 1 \leq 0 \Rightarrow x^3(\ln x)^n(\ln x - 1) \leq 0 \Rightarrow \displaystyle\int_1^e x^3(\ln x)^n(\ln x - 1)\,dx \leq 0 \iff U_{n+1} - U_n \leq 0 \iff (U_n)$ est décroissante.

D'autre part : $1 \leq x \leq e \Rightarrow 0 \leq \ln x \leq 1 \Rightarrow x^3(\ln x)^n \geq 0 \Rightarrow U_n = \displaystyle\int_1^e x^3(\ln x)^n\,dx \geq 0$.

$(U_n)$ est décroissante et minorée par $0$ ; on peut en déduire que $(U_n)$ est convergente.

**2. a)** $U_n = \displaystyle\int_1^e x^3(\ln x)^n\,dx$ ; on pose $u'(x) = x^3$, $v(x) = (\ln x)^n \Rightarrow u(x) = \dfrac{1}{4}x^4$, $v'(x) = \dfrac{n(\ln x)^{n-1}}{x}$ :

$$U_n = \left[\dfrac{x^4}{4}(\ln x)^n\right]_1^e - \dfrac{n}{4}\int_1^e x^3(\ln x)^{n-1}\,dx \Rightarrow U_n = \dfrac{e^4}{4} - \dfrac{n}{4}U_{n-1} \iff 4U_n = e^4 - nU_{n-1} \iff 4U_n + nU_{n-1} = e^4.$$

**b)** $4U_2 + 2U_1 = e^4 \iff U_2 = \dfrac{e^4 - 2U_1}{4} \iff U_2 = \dfrac{e^4 - \frac{3e^4 + 1}{8}}{4} = \dfrac{5e^4 - 1}{32}$.

$4U_3 + 3U_2 = e^4 \iff U_3 = \dfrac{e^4 - 3U_2}{4} \iff U_3 = \dfrac{e^4 - \frac{15e^4 - 3}{32}}{4} = \dfrac{17e^4 + 3}{128}$.

**3. a)** $U_n \leq U_{n-1}$ car $(U_n)$ est décroissante $\Rightarrow nU_n \leq nU_{n-1} \iff 4U_n + nU_n \leq 4U_n + nU_{n-1} \iff (4 + n)U_n \leq e^4 \iff U_n \leq \dfrac{e^4}{4 + n}$ $\quad (1)$.

- $4U_{n+1} + (n + 1)U_n = e^4$ ; $U_{n+1} \leq U_n \iff 4U_{n+1} \leq 4U_n \iff 4U_{n+1} + (n + 1)U_n \leq 4U_n + (n + 1)U_n \iff e^4 \leq (n + 5)U_n \iff \dfrac{e^4}{n + 5} \leq U_n$ $\quad (2)$.

De (1) et (2) on a : $\forall n \in \mathbb{N}^*$, $\dfrac{e^4}{n + 5} \leq U_n \leq \dfrac{e^4}{4 + n}$.

**b)** $\lim\limits_{n \to +\infty} \dfrac{e^4}{n + 5} = \lim\limits_{n \to +\infty} \dfrac{e^4}{n + 4} = 0 \Rightarrow \lim\limits_{n \to +\infty} U_n = 0$.

On a : $\dfrac{ne^4}{n + 5} \leq nU_n \leq \dfrac{ne^4}{4 + n}$ ; $\lim\limits_{n \to +\infty} \dfrac{ne^4}{n + 5} = \lim\limits_{n \to +\infty} \dfrac{ne^4}{n + 4} = e^4 \Rightarrow \lim\limits_{n \to +\infty} nU_n = e^4$.
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 108-109). Coquille du corrigé corrigée : en 2.a) l'intégrale restante est écrite avec x au lieu de x³. "
           "Pour n = 1, l'inégalité (1) utilise U₀ = ∫₁ᵉ x³ dx = (e⁴ − 1)/4 ; elle se vérifie directement : U₁ = (3e⁴ + 1)/16 ≤ e⁴/5."),
   checks=[
    "integ(x**3*log(x), 1, E, (3*E**4 + 1)/16)",
    "integ(x**3*log(x)**2, 1, E, (5*E**4 - 1)/32)",
    "integ(x**3*log(x)**3, 1, E, (17*E**4 + 3)/128)",
    "all(E**4/(k + 5) <= Integral(x**3*log(x)**k, (x, 1, E)).evalf() <= E**4/(k + 4) for k in [1, 2, 3, 10])",
])

_add("bac-c-2008-sn-math-ex3", CPLX, r"""
$P(z) = z^3 - (5 + 6i)z^2 + (-4 + 14i)z + 8 - 8i$.

**1. a)** $P(1) = 1 - 5 - 6i - 4 + 14i + 8 - 8i = 9 - 9 + 14i - 14i = 0$.

**b)** Le tableau suivant (schéma de Horner) donne les coefficients cherchés :

| | $1$ | $-5 - 6i$ | $-4 + 14i$ | $8 - 8i$ |
|---|---|---|---|---|
| $1$ | | $1$ | $-4 - 6i$ | $-8 + 8i$ |
| | $1$ | $-4 - 6i$ | $-8 + 8i$ | $0$ |

Donc $P(z) = (z - 1)\big(z^2 - (4 + 6i)z - 8 + 8i\big)$.

$P(z) = 0 \iff (z - 1)\big(z^2 - (4 + 6i)z - 8 + 8i\big) = 0 \iff z - 1 = 0 \iff z = 1$ ou $z^2 - (4 + 6i)z - 8 + 8i = 0$ ;

$\Delta = (4 + 6i)^2 - 4(-8 + 8i) = 16 + 48i - 36 + 32 - 32i = 12 + 16i = (4 + 2i)^2$ ;

$z_1 = \dfrac{4 + 6i - 4 - 2i}{2} = \dfrac{4i}{2} = 2i$ ; $\quad z_2 = \dfrac{4 + 6i + 4 + 2i}{2} = 4 + 4i$.

$S = \{1 ; 2i ; 4 + 4i\}$.

**2. a)** $z_G = \dfrac{2z_A - 2z_B - z_C}{2 - 2 - 1} \iff 2z_A - 2z_B - z_C = -z_G \iff 2(2i) - 2(1) - z_C = -6 \iff z_C = 4 + 4i$.

$\dfrac{z_C - z_A}{z_B - z_A} = \dfrac{4 + 4i - 2i}{1 - 2i} = \dfrac{4 + 2i}{1 - 2i} = \dfrac{2i(1 - 2i)}{1 - 2i} = 2i \Rightarrow \arg\left(\dfrac{z_C - z_A}{z_B - z_A}\right) = \arg(2i) = \dfrac{\pi}{2}\ [2\pi]$

$\Rightarrow$ le triangle $ABC$ est rectangle en $A$. (Figure : $A(0 ; 2)$, $B(1 ; 0)$, $C(4 ; 4)$, $G(6 ; 0)$.)

**b)** $M \in \Gamma_1 \iff 2MA^2 - 2MB^2 - MC^2 = -10$ ; or, $G$ étant le barycentre de $\{(A, 2), (B, -2), (C, -1)\}$ (somme des coefficients $-1$) :

$2MA^2 - 2MB^2 - MC^2 = -MG^2 + 2GA^2 - 2GB^2 - GC^2$.

$GA^2 = |z_G - z_A|^2 = |6 - 2i|^2 = 36 + 4 = 40$ ; $GB^2 = |z_G - z_B|^2 = |6 - 1|^2 = 25$ ; $GC^2 = |z_G - z_C|^2 = |6 - 4 - 4i|^2 = |2 - 4i|^2 = 20$ ;

$2MA^2 - 2MB^2 - MC^2 = -MG^2 + 10$.

$M \in \Gamma_1 \iff -MG^2 + 10 = -10 \iff MG^2 = 20 \iff MG = 2\sqrt{5}$.

Donc $\Gamma_1$ est le cercle de centre $G$ passant par $C$ (de rayon $2\sqrt{5}$).

$M \in \Gamma_2 \iff MA^2 - MB^2 = -5 \iff \overrightarrow{MA}^2 - \overrightarrow{MB}^2 = -5 \iff (\overrightarrow{MA} - \overrightarrow{MB}) \cdot (\overrightarrow{MA} + \overrightarrow{MB}) = -5 \iff 2\overrightarrow{MI} \cdot \overrightarrow{BA} = -5$ avec $I$ milieu de $[AB]$ $\iff \overrightarrow{MI} \cdot \overrightarrow{BA} = -\dfrac{5}{2}$.

$\Gamma_2$ est donc une droite perpendiculaire à $(AB)$ ; comme $CA^2 - CB^2 = 20 - 25 = -5$, $C \in \Gamma_2$. Donc $\Gamma_2$ est la droite passant par $C$ et perpendiculaire à $(AB)$, c'est-à-dire $(AC)$.

**c)** $\overrightarrow{AC}\begin{pmatrix} 4 \\ 2 \end{pmatrix}$ ; $\overrightarrow{GC}\begin{pmatrix} -2 \\ 4 \end{pmatrix}$ ; $\overrightarrow{AC} \cdot \overrightarrow{GC} = -8 + 8 = 0 \Rightarrow (AC) \perp (GC)$.

Donc $\Gamma_1$ et $\Gamma_2$ sont tangents en $C$ ; c'est-à-dire $\Gamma_2$ est la tangente à $\Gamma_1$ en $C$.
""", note="Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 109-110). Complément : la vérification C ∈ Γ₂ (CA² − CB² = −5), que le corrigé affirme sans la faire.",
   checks=[
    "close(abs(4 + 2*I - 2*I*(1 - 2*I)), 0)",
    "close(2*abs(6 - 2*I)**2 - 2*abs(6 - 1)**2 - abs(6 - 4 - 4*I)**2, 10)",
    "close(abs(4 + 4*I - 2*I)**2 - abs(4 + 4*I - 1)**2, -5)",
    "close(re((4 + 4*I - 2*I)*conjugate(4 + 4*I - 6)), 0)",
])

_add("bac-c-2008-sn-math-ex4", FN, r"""
**1)** Étude des variations de $u$.

- $D_u = ]1 ; +\infty[$.
- Limites aux bornes de $D_u$ : $\lim\limits_{x \to 1^+} u(x) = \dfrac{1}{0^+} = +\infty$ ; $\lim\limits_{x \to +\infty} u(x) = 0$.
- Dérivée et sens de variation : $u'(x) = \dfrac{-\frac{1}{x}}{(\ln x)^2} = \dfrac{-1}{x\ln^2 x} < 0$, $\forall x \in D_u$.
- Tableau de variations :

| $x$ | $1$ | | $+\infty$ |
|---|---|---|---|
| $u'(x)$ | | $-$ | |
| $u(x)$ | $+\infty$ | $\searrow$ | $0$ |

**2)** $f(x) = e^{u(x)} = e^{\frac{1}{\ln x}}$ ; $x \in ]1 ; +\infty[$ ;

$f'(x) = u'(x)e^{u(x)} < 0$ car $u'(x) < 0 \Rightarrow f$ est strictement décroissante sur $]1 ; +\infty[$.

$\lim\limits_{x \to 1^+} f(x) = +\infty$ ; $\lim\limits_{x \to +\infty} f(x) = e^0 = 1$.

| $x$ | $1$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | | $-$ | |
| $f(x)$ | $+\infty$ | $\searrow$ | $1$ |

**3)** $\forall n \in \mathbb{N}^*$, $F_n(x) = \displaystyle\int_x^{x+n} f(t)\,dt$ ; $x > 1$.

**a)** $x \in ]1 ; +\infty[$ ; on a $x \leq t \leq x + n$ et $f$ est décroissante $\Rightarrow f(x + n) \leq f(t) \leq f(x) \iff \displaystyle\int_x^{x+n} f(x + n)\,dt \leq \int_x^{x+n} f(t)\,dt \leq \int_x^{x+n} f(x)\,dt$

$\iff f(x + n)\big[t\big]_x^{x+n} \leq F_n(x) \leq f(x)\big[t\big]_x^{x+n} \iff nf(x + n) \leq F_n(x) \leq nf(x)$.

$\lim\limits_{x \to +\infty} nf(x + n) = n \times 1 = n$ ; $\lim\limits_{x \to +\infty} nf(x) = n \times 1 = n \Rightarrow \lim\limits_{x \to +\infty} F_n(x) = n$.

**b)** Soit $v(x) = e^x - 1 - x$, $\forall x > 0$ ; on a $v'(x) = e^x - 1 > 0$, $\forall x > 0$.

| $x$ | $0$ | | $+\infty$ |
|---|---|---|---|
| $v'(x)$ | | $+$ | |
| $v(x)$ | $0$ | $\nearrow$ | $+\infty$ |

D'après le tableau de variations de $v$ on a : $\forall x > 0$, $v(x) > 0 \iff e^x - 1 - x > 0 \iff e^x > 1 + x$.

On pose $t = 1 + x \iff x = t - 1$. On a donc : $e^{t-1} > t \Rightarrow t - 1 > \ln t$ ;

$x > 0 \Rightarrow x + 1 > 1 \iff t > 1 \iff \ln t > 0$. Donc : $t - 1 > \ln t > 0 \iff 0 < \ln t < t - 1$.

**c)** $\ln t < t - 1 \Rightarrow \dfrac{1}{\ln t} > \dfrac{1}{t - 1} \Rightarrow e^{\frac{1}{\ln t}} > e^{\frac{1}{t-1}} > 1 + \dfrac{1}{t - 1} \Rightarrow \displaystyle\int_x^{x+n} e^{\frac{1}{\ln t}}\,dt > \int_x^{x+n}\left(1 + \dfrac{1}{t - 1}\right)dt$

$\iff F_n(x) > \big[t + \ln(t - 1)\big]_x^{x+n} \iff F_n(x) > x + n + \ln(x + n - 1) - x - \ln(x - 1) \iff F_n(x) > n + \ln\left(\dfrac{x + n - 1}{x - 1}\right)$

$\iff F_n(x) - n > \ln\left(\dfrac{x + n - 1}{x - 1}\right)$.

$\lim\limits_{x \to 1^+} \ln\left(\dfrac{x + n - 1}{x - 1}\right) = +\infty \Rightarrow \lim\limits_{x \to 1^+} F_n(x) = +\infty$.

**d)** $F_n'(x) = f(x + n) - f(x) < 0$ ($f$ strictement décroissante).

| $x$ | $1$ | | $+\infty$ |
|---|---|---|---|
| $F_n'(x)$ | | $-$ | |
| $F_n(x)$ | $+\infty$ | $\searrow$ | $n$ |

**e)** Une allure de $F_1$ : la courbe décroît de $+\infty$ (asymptote $x = 1$) vers l'asymptote horizontale $y = 1$ ; elle passe par un point proche de $(2 ; 2)$ (figure du corrigé non reproduite).
""", note="Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 110-111). Coquille du corrigé corrigée : le tableau de variation de u commence à −∞ au lieu de 1.",
   checks=[
    "same(diff(1/log(x), x).subs(x, x + 2), (-1/(x*log(x)**2)).subs(x, x + 2))",
    "all(Integral(exp(1/log(x)), (x, v, v + 1)).evalf() > 1 + log(v/(v - 1)) for v in [1.1, 2, 5])",
    "all(exp(1/log(v + 1)) <= Integral(exp(1/log(x)), (x, v, v + 1)).evalf() <= exp(1/log(v)) for v in [1.5, 3])",
])

_add("bac-c-2008-sn-math-ex5", SIM, r"""
**1. a)** Figure illustrant les données et répondant à certaines questions : le triangle $ABE$, le carré $AEFG$, les milieux $I$, $O$, $C$, le point $J$, le centre $\Omega$ de $s$ et les cercles des questions 3 et 4 (figure du corrigé non reproduite ; avec $(AB)$ horizontale, $E$ est au-dessus de $A$ et le carré $AEFG$ est à gauche de $(AE)$).

**b)** $AE = BA \neq 0$ et $\overrightarrow{AE} \neq \overrightarrow{BA}$, donc il existe une unique rotation $r$ telle que $r(A) = B$ et $r(E) = A$.

**c)** L'angle de $r$ est $\alpha$ tel que $\alpha = (\overrightarrow{AE}, \overrightarrow{BA}) = (\overrightarrow{AE}, \overrightarrow{AG}) = \dfrac{\pi}{2}\ [2\pi]$.

Le centre de $r$ est le point d'intersection des médiatrices des segments $[AB]$ et $[AE]$, c'est-à-dire le point $O$.

**d)** $r(I)$ est le symétrique de $C$ par rapport à $O$, et $r(J) = C$.

**2. a)** $C \neq A$ et $A \neq B$, donc il existe une unique similitude directe $s$ qui transforme $C$ en $A$ et $A$ en $B$.

**b)** L'angle de $s$ est : $(\overrightarrow{CA}, \overrightarrow{AB}) = \dfrac{\pi}{2}\ [2\pi]$. Le rapport de $s$ est : $\dfrac{AB}{CA} = 2$.

**c)** $E$ est le symétrique de $A$ par rapport à $C$, alors $s(E)$ est le symétrique de $s(A)$ par rapport à $s(C)$, c'est-à-dire $s(E)$ est le symétrique de $B$ par rapport à $A$ ; donc $s(E) = G$.

De même $s(O) = E$ et $s(J) = F$ ; l'image du carré $COJE$ est le carré $AEFG$.

**3. a)** D'après les données on a :

- $s(E) = G \Rightarrow (\overrightarrow{\Omega E}, \overrightarrow{\Omega G}) = \dfrac{\pi}{2}\ [2\pi] \Rightarrow \Omega$ appartient au cercle de diamètre $[EG]$ ;
- $s(C) = A \Rightarrow (\overrightarrow{\Omega C}, \overrightarrow{\Omega A}) = \dfrac{\pi}{2}\ [2\pi] \Rightarrow \Omega$ appartient au cercle de diamètre $[CA]$ ;
- $s(A) = B \Rightarrow (\overrightarrow{\Omega A}, \overrightarrow{\Omega B}) = \dfrac{\pi}{2}\ [2\pi] \Rightarrow \Omega$ appartient au cercle de diamètre $[AB]$ ;
- $s(J) = F \Rightarrow (\overrightarrow{\Omega J}, \overrightarrow{\Omega F}) = \dfrac{\pi}{2}\ [2\pi] \Rightarrow \Omega$ appartient au cercle de diamètre $[JF]$.

**b)** $s \circ s = h(\Omega ; -4) \Rightarrow s \circ s(C) = s(A) = B \Rightarrow h(C) = B \iff \overrightarrow{\Omega B} = -4\overrightarrow{\Omega C} \Rightarrow \Omega \in (BC)$.

Les points $B$, $C$ et $F$ sont alignés $\Rightarrow B$, $\Omega$ et $F$ sont alignés.

Soit $I'$ le milieu de $[FJ]$ ; on a $(AB) \parallel (FJ)$. Soit $h_1$ l'homothétie de centre $\Omega$ qui transforme $B$ en $F$ ; alors $h_1(A) = J$, car $\overrightarrow{\Omega F} = -\dfrac{3}{2}\overrightarrow{\Omega B}$ et $\overrightarrow{FJ} = -\dfrac{3}{2}\overrightarrow{BA}$, c'est-à-dire $\dfrac{\overline{\Omega F}}{\overline{\Omega B}} = \dfrac{\overline{FJ}}{\overline{BA}} = k$ ($k$ rapport de $h_1$).

Donc $h_1$ transforme le cercle de diamètre $[AB]$ en le cercle de diamètre $[JF]$ ; alors $h_1(I) = I' \Rightarrow I$, $\Omega$ et $I'$ sont alignés, et puisque $\Omega$ appartient aux deux cercles, les cercles de diamètres $[AB]$ et $[JF]$ sont tangents en $\Omega$.

**4. a)** L'image de $\Gamma$ par $s$ est le cercle de centre $s(A)$ et passant par $s(\Omega)$, c'est-à-dire le cercle de centre $B$ et passant par $\Omega$. Donc $s(\Gamma) = \Gamma'$.

$(\overrightarrow{DA}, \overrightarrow{DB}) = (\overrightarrow{DA}, \overrightarrow{D\Omega}) + (\overrightarrow{D\Omega}, \overrightarrow{DB})\ [\pi]$ ;

$(\overrightarrow{DA}, \overrightarrow{D\Omega}) = (\overrightarrow{\Omega D}, \overrightarrow{\Omega A})\ [\pi]$ (car le triangle $\Omega AD$ est isocèle en $A$) ;

$(\overrightarrow{D\Omega}, \overrightarrow{DB}) = (\overrightarrow{\Omega B}, \overrightarrow{\Omega D})\ [\pi]$ (car le triangle $\Omega DB$ est isocèle en $B$). Donc :

$(\overrightarrow{DA}, \overrightarrow{DB}) = (\overrightarrow{\Omega D}, \overrightarrow{\Omega A}) + (\overrightarrow{\Omega B}, \overrightarrow{\Omega D})\ [\pi] = (\overrightarrow{\Omega B}, \overrightarrow{\Omega A})\ [\pi] = -\dfrac{\pi}{2}\ [\pi] = \dfrac{\pi}{2}\ [\pi] = (\overrightarrow{\Omega A}, \overrightarrow{\Omega B})\ [\pi]$

$\Rightarrow$ les points $\Omega$, $A$, $B$ et $D$ sont cocycliques.

**b)** $M \in \Gamma$ et $M' = s(M)$. On a :

$(\overrightarrow{DM}, \overrightarrow{DM'}) = (\overrightarrow{DM}, \overrightarrow{D\Omega}) + (\overrightarrow{D\Omega}, \overrightarrow{DM'})\ [\pi] = \dfrac{1}{2}(\overrightarrow{AM}, \overrightarrow{A\Omega}) + \dfrac{1}{2}(\overrightarrow{B\Omega}, \overrightarrow{BM'})\ [\pi]$ (angles inscrits).

$s$ : $A \mapsto B$, $\Omega \mapsto \Omega$, $M \mapsto M'$ $\Rightarrow (\overrightarrow{B\Omega}, \overrightarrow{BM'}) = (\overrightarrow{A\Omega}, \overrightarrow{AM})$ $\Rightarrow$

$(\overrightarrow{DM}, \overrightarrow{DM'}) = \dfrac{1}{2}\left[(\overrightarrow{AM}, \overrightarrow{A\Omega}) + (\overrightarrow{A\Omega}, \overrightarrow{AM})\right]\ [\pi] \Rightarrow (\overrightarrow{DM}, \overrightarrow{DM'}) = 0\ [\pi] \Rightarrow D$, $M$ et $M'$ sont alignés.
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 111-112). Coquille du corrigé corrigée : en 4.a) il écrit (ΩD ; ΩA) + (ΩB ; ΩD) à la place de (DA ; DΩ) + (DΩ ; DB) à la première ligne. "
           "Complément : s(O) = E et s(J) = F, pour l'image du carré en 2.c). Résultats contrôlés sur la figure A = 0, B = 2, E = 2i."),
   checks=[
    "close((1 + I) + I*(0 - (1 + I)), 2) and close((1 + I) + I*(2*I - (1 + I)), 0) and close((1 + I) + I*(1 + 2*I - (1 + I)), I)",
    "close(2*I*(2*I - I), -2) and close(2*I*(1 + I - I), 2*I) and close(2*I*(1 + 2*I - I), -2 + 2*I)",
    "close(2/(1 - 2*I), Rational(2, 5) + Rational(4, 5)*I)",
    "close(((-2 + 2*I) - (Rational(2, 5) + Rational(4, 5)*I))/(2 - (Rational(2, 5) + Rational(4, 5)*I)), -Rational(3, 2))",
    "close(Abs((Rational(2, 5) - Rational(4, 5)*I) - 1), Abs((Rational(2, 5) + Rational(4, 5)*I) - 1))",
])

_add("bac-c-2008-sc-math-ex1", CPLX, r"""
**1. a)** $P(2i) = -8i + 4(4 + 8i) - 32i - 40 + 24 + 8i = -8i + 16 + 32i - 32i - 16 + 8i = 0$.

**b)** À l'aide du tableau suivant (schéma de Horner) on détermine les coefficients cherchés :

| | $1$ | $-4 - 8i$ | $-16 + 20i$ | $24 + 8i$ |
|---|---|---|---|---|
| $2i$ | | $2i$ | $-8i + 12$ | $-8i - 24$ |
| | $1$ | $-4 - 6i$ | $-4 + 12i$ | $0$ |

Donc : $\alpha = -4 - 6i$ ; $\beta = -4 + 12i$.

$P(z) = 0 \iff z - 2i = 0 \Rightarrow z = 2i$ ou $z^2 - (4 + 6i)z - 4 + 12i = 0$ ;

$\Delta = (4 + 6i)^2 - 4(-4 + 12i) = 16 + 48i - 36 + 16 - 48i$ ; $\Delta = -4 = (2i)^2 \Rightarrow$

$z = \dfrac{4 + 6i + 2i}{2} = 2 + 4i$ ou $z = \dfrac{4 + 6i - 2i}{2} = 2 + 2i$.

Donc les solutions sont $S = \{2i ; 2 + 4i ; 2 + 2i\}$.

**2. a)** Avec $I$ milieu de $[OA]$, on a : $IM = \dfrac{OA}{2}$, $z_I = \dfrac{2 + 2i}{2} = 1 + i$ et $\dfrac{OA}{2} = \dfrac{|2 + 2i|}{2} = \dfrac{2\sqrt{2}}{2} = \sqrt{2}$ $\Rightarrow |m - 1 - i| = \sqrt{2}$.

(Figure du corrigé non reproduite : le cercle $\Gamma$ de centre $I(1 ; 1)$ passant par $O$, $A(2 ; 2)$ et $B(0 ; 2)$.)

**b)** On a la rotation :

- de centre $A$, d'angle $-\dfrac{\pi}{2}$, qui transforme $M$ en $E$ ;
- de centre $O$, d'angle $\dfrac{\pi}{2}$, qui transforme $M$ en $F$.

Donc : $e - 2 - 2i = e^{-i\frac{\pi}{2}}(m - 2 - 2i) = -i(m - 2 - 2i)$ $\Rightarrow e - 2 - 2i = -im + 2i - 2$ $\Rightarrow e = -im + 2i - 2 + 2 + 2i \Rightarrow e = -im + 4i$.

- $f = e^{i\frac{\pi}{2}}m = im \Rightarrow f = im$.
- $g = \dfrac{z_O + z_A + z_M}{3} = \dfrac{0 + 2 + 2i + m}{3} \Rightarrow g = \dfrac{1}{3}m + \dfrac{2 + 2i}{3}$.

**c)** Comme $\dfrac{e + f}{2} = \dfrac{4i}{2} = 2i = z_B \Rightarrow H = B$. Or $|z_B - 1 - i| = |2i - 1 - i| = |-1 + i| = \sqrt{2} \Rightarrow B \in \Gamma$ ; donc $H$ est un point fixe de $\Gamma$ indépendant de la position du point $M$ sur $\Gamma$.

**d)** Les lieux géométriques demandés :

- celui de $E$ est le cercle image de $\Gamma$ par la rotation de centre $A$ d'angle $-\dfrac{\pi}{2}$ ;
- celui de $F$ est le cercle image de $\Gamma$ par la rotation de centre $O$ et d'angle $\dfrac{\pi}{2}$.

Ces deux cercles ont pour diamètres respectifs $[AO']$ et $[OA']$, tels que $AOO'$ est isocèle rectangle indirect en $A$ et $OAA'$ est isocèle rectangle direct en $O$ ;

- celui de $G$ est le cercle image de $\Gamma$ par l'homothétie de rapport $\dfrac{1}{3}$ et de centre le point d'affixe $\dfrac{\frac{2 + 2i}{3}}{1 - \frac{1}{3}} = 1 + i$, qui est $I$, centre de $\Gamma$.

Donc le lieu géométrique de $G$ est le cercle de centre $I$ et de rayon $\dfrac{1}{3}IA$.

**e)** Comme $B \in (EF)$ et $B \in \Gamma$, on a : $(EF)$ est tangente à $\Gamma \iff E \neq F$ et $\overrightarrow{EF} \perp \overrightarrow{IB}$. Or $\overrightarrow{EF} \perp \overrightarrow{IB} \iff \dfrac{f - e}{2i - 1 - i} \in i\mathbb{R}$. Or

$$\dfrac{f - e}{2i - 1 - i} = \dfrac{2im - 4i}{-1 + i} = \dfrac{(2im - 4i)(-1 - i)}{2} = (im - 2i)(-1 - i)\ ;\ \text{avec}\ M(x ; y)\ :\ \dfrac{f - e}{-1 + i} = (x + y - 2) + i(y - x + 2).$$

Donc $\overrightarrow{EF} \perp \overrightarrow{IB} \iff x + y - 2 = 0$, c'est-à-dire $y = -x + 2$. Or la droite d'équation $y = -x + 2$ coupe $\Gamma$ en deux points : $B$ et le point d'affixe $2$. Or pour $M$ d'affixe $2$ on a : $E = F = B$.

Donc $B$ est la position de $M$ pour laquelle la droite $(EF)$ est tangente au cercle $\Gamma$, d'où $e = -i(2i) + 4i = 2 + 4i$.
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 113-114). Coquille du corrigé corrigée : en 2.e) il écrit le vecteur directeur de (IB) « 1 + i − 2i » "
           "(c'est z_I − z_B) mais calcule ensuite avec 1 − i ; le calcul est repris avec z_B − z_I = −1 + i, ce qui donne la même droite y = −x + 2. Résultats contrôlés."),
   checks=[
    "all(close(w**3 - (4 + 8*I)*w**2 + (-16 + 20*I)*w + 24 + 8*I, 0) for w in [2*I, 2 + 4*I, 2 + 2*I])",
    "all(close(((-I*w + 4*I) + I*w)/2, 2*I) for w in [1 + I + sqrt(2)*exp(I*Rational(1, 3)), 1 + I + sqrt(2)*exp(2*I)])",
    "close(re((I*2*I - (-I*2*I + 4*I))*conjugate(2*I - (1 + I))), 0) and close(Abs(2*I - 1 - I), sqrt(2))",
    "close((-I*2*I + 4*I) + I*(2*I - (-I*2*I + 4*I))*0, 2 + 4*I)",
])

_add("bac-c-2008-sc-math-ex2", IN, r"""
**1. a)** Avec $x = \tan t$ ; $t \in \left[0 ; \dfrac{\pi}{2}\right[$ ; on a : $x = 0 \iff \tan t = 0 \iff t = 0$ ; $x = 1 \iff \tan t = 1 \iff t = \dfrac{\pi}{4}$ $\Rightarrow$

$$U_0 = \int_0^{\frac{\pi}{4}} \dfrac{1}{1 + \tan^2 t}(1 + \tan^2 t)\,dt = \int_0^{\frac{\pi}{4}} dt = 1\left(\dfrac{\pi}{4} - 0\right) = \dfrac{\pi}{4}.$$

**b)** $\forall x \in [0 ; 1]$ : $\dfrac{1}{1 + x^2} > 0$ et $\dfrac{x^{2n}}{1 + x^2} \geq 0 \Rightarrow U_0 \geq 0$ et, pour $n \in \mathbb{N}^*$, $U_n \geq 0$. Puis $\forall x \in [0 ; 1]$ : $x^{2n+2} \leq x^{2n} \leq 1$, d'où $\forall x \in [0 ; 1]$ :

$$\dfrac{x^{2n+2}}{1 + x^2} \leq \dfrac{x^{2n}}{1 + x^2} \leq \dfrac{1}{1 + x^2} \Rightarrow \forall n \in \mathbb{N} : U_{n+1} \leq U_n \leq U_0.$$

D'où $(U_n)$ est positive et décroissante, donc $(U_n)$ est convergente (car elle est minorée et décroissante).

**c)** $U_{n+1} + U_n = \displaystyle\int_0^1 \dfrac{x^{2n+2} + x^{2n}}{1 + x^2}\,dx = \int_0^1 \dfrac{x^{2n}(x^2 + 1)}{1 + x^2}\,dx = \int_0^1 x^{2n}\,dx = \left[\dfrac{1}{2n + 1}x^{2n+1}\right]_0^1 = \dfrac{1}{2n + 1}$.

- $n = 0$ : $U_1 + U_0 = 1 \Rightarrow U_1 = 1 - U_0 = 1 - \dfrac{\pi}{4}$.
- $n = 1$ : $U_2 + U_1 = \dfrac{1}{3} \Rightarrow U_2 = \dfrac{1}{3} - U_1 = \dfrac{1}{3} - 1 + \dfrac{\pi}{4} = -\dfrac{2}{3} + \dfrac{\pi}{4}$.

**d)** On a : $\forall n \in \mathbb{N}$, $U_n \geq 0$, d'où $\forall n \in \mathbb{N}$ : $U_{n+1} + U_n \geq U_n$, donc $\forall n \in \mathbb{N}$ : $0 \leq U_n \leq \dfrac{1}{2n + 1}$ $\Rightarrow \lim\limits_{n \to +\infty} U_n = 0$, d'après le théorème des gendarmes.

**2. a)** $V_0 = \displaystyle\int_0^1 \ln(1 + x^2)\,dx$ ; on pose $u(x) = \ln(1 + x^2) \Rightarrow u'(x) = \dfrac{2x}{1 + x^2}$ ; $v'(x) = 1 \Rightarrow v(x) = x$ :

$$V_0 = \left[x\ln(1 + x^2)\right]_0^1 - 2\int_0^1 \dfrac{x^2}{1 + x^2}\,dx = \ln 2 - 2U_1.$$

$\forall n \geq 1$, $V_n = \displaystyle\int_0^1 (2n + 1)x^{2n}\ln(1 + x^2)\,dx$ ; on pose $u(x) = \ln(1 + x^2) \Rightarrow u'(x) = \dfrac{2x}{1 + x^2}$ ; $v'(x) = (2n + 1)x^{2n} \Rightarrow v(x) = x^{2n+1}$ :

$$V_n = \left[x^{2n+1}\ln(1 + x^2)\right]_0^1 - 2\int_0^1 \dfrac{x^{2n+2}}{1 + x^2}\,dx = \ln 2 - 2U_{n+1}.$$

**b)** $\displaystyle\int_0^1 \ln(1 + x^2)\,dx = V_0 = \ln 2 - 2U_1 = \ln 2 - 2\left(1 - \dfrac{\pi}{4}\right) = \ln 2 - 2 + \dfrac{\pi}{2}$.

**c)** Comme $(U_n)$ est décroissante et $V_n = \ln 2 - 2U_{n+1}$, alors $(V_n)$ est croissante.

$\lim\limits_{n \to +\infty} V_n = \lim\limits_{n \to +\infty}(\ln 2 - 2U_{n+1}) = \ln 2 - 2(0) = \ln 2$.
""", note="Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 114). Coquilles du corrigé corrigées : en 1.a) et 1.b) il note I₀ pour U₀ ; en 1.c) il écrit « U₂ = 1 − U₀ » pour U₂ = 1/3 − U₁.",
   checks=[
    "integ(1/(1 + x**2), 0, 1, pi/4)",
    "integ(x**2/(1 + x**2), 0, 1, 1 - pi/4)",
    "integ(x**4/(1 + x**2), 0, 1, pi/4 - Rational(2, 3))",
    "integ(log(1 + x**2), 0, 1, log(2) - 2 + pi/2)",
    "all(close(Integral((2*k + 1)*x**(2*k)*log(1 + x**2), (x, 0, 1)).evalf(), log(2) - 2*Integral(x**(2*k + 2)/(1 + x**2), (x, 0, 1)).evalf(), 1e-12) for k in [1, 3])",
])

_add("bac-c-2008-sc-math-ex3", FN, r"""
**1)** Étude de $f$.

- $D_f = \mathbb{R}_+^* = ]0 ; +\infty[$.
- Limites aux bornes : $\lim\limits_{x \to 0^+} f(x) = -\infty$ ; $\lim\limits_{x \to +\infty} f(x) = 0$.
- Dérivée et sens de variation : $f'(x) = \dfrac{\frac{1}{x}x^2 - 2x\ln x}{x^4} = \dfrac{1 - 2\ln x}{x^3}$. Soit $f'(x) = 0 \iff \ln x = \dfrac{1}{2} \iff x = e^{\frac{1}{2}}$ ; $f\left(e^{\frac{1}{2}}\right) = \dfrac{\frac{1}{2}}{e} = \dfrac{1}{2e}$.

$0 < x < e^{\frac{1}{2}} \Rightarrow f'(x) > 0$ ; $x > e^{\frac{1}{2}} \Rightarrow f'(x) < 0$.

- Tableau de variations :

| $x$ | $0$ | | $e^{\frac{1}{2}}$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | |
| $f(x)$ | $-\infty$ | $\nearrow$ | $\dfrac{1}{2e}$ | $\searrow$ | $0$ |

- Représentation graphique de $f$ : la courbe coupe l'axe des abscisses en $(1 ; 0)$, admet un maximum en $\left(\sqrt{e} ; \dfrac{1}{2e}\right)$, puis tend vers $0$ (figure du corrigé non reproduite).

**2. a)** $\lim\limits_{x \to 0^+} f_k(x) = -\infty$ ; $\lim\limits_{x \to +\infty} f_k(x) = \begin{cases} 0 & \text{si } k = 0 \\ -\infty & \text{si } k \in ]0 ; 1] \end{cases}$

On a les cas suivants :

| Si | alors |
|---|---|
| $k = 0$ | $C_k = C_f$ a 2 asymptotes : $x = 0$ et $y = 0$ |
| $k \in ]0 ; 1]$ | $\lim\limits_{x \to +\infty} \dfrac{f_k(x)}{x} = -k$ et $\lim\limits_{x \to +\infty}\big(f_k(x) + kx\big) = 0$ : $C_k$ a deux asymptotes, $x = 0$ et la droite $y = -kx$ |

**b)** $\varphi_k(x) = 1 - kx^3 - 2\ln x$ ; $\lim\limits_{x \to 0^+} \varphi_k(x) = +\infty$ ; $\lim\limits_{x \to +\infty} \varphi_k(x) = -\infty$ ;

$\varphi_k'(x) = -3kx^2 - \dfrac{2}{x} < 0$, $\forall x \in \mathbb{R}_+^*$, $\forall k \in [0 ; 1]$.

| $x$ | $0$ | | $\alpha_k$ | | $+\infty$ |
|---|---|---|---|---|---|
| $\varphi_k'(x)$ | | $-$ | | $-$ | |
| $\varphi_k(x)$ | $+\infty$ | $\searrow$ | $0$ | $\searrow$ | $-\infty$ |

D'après le tableau de variation de $\varphi_k$ et sa continuité sur $\mathbb{R}_+^*$, l'équation $1 - kx^3 - 2\ln x = 0$ admet une solution unique $\alpha_k$. Or $\varphi_k(1) = 1 - k \geq 0$ et $\varphi_k(\sqrt{e}) = -ke^{\frac{3}{2}} \leq 0$, d'où $1 \leq \alpha_k \leq \sqrt{e}$.

**c)** $f_k'(x) = \dfrac{1 - 2\ln x}{x^3} - k = \dfrac{\varphi_k(x)}{x^3}$ a le même signe que $1 - kx^3 - 2\ln x$, d'où le tableau de variation de $f_k$ :

| $x$ | $0$ | | $\alpha_k$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f_k'(x)$ | | $+$ | $0$ | $-$ | |
| $f_k(x)$ | $-\infty$ | $\nearrow$ | $f_k(\alpha_k)$ | $\searrow$ | $-\infty$ (ou $0$ si $k = 0$) |

**3. a)** $0 \leq k < k' \leq 1$ alors : $-k' < -k$ ; d'où $-k'x < -kx$, $\forall x \in \mathbb{R}_+^*$ $\Rightarrow f_{k'}(x) < f_k(x)$, $\forall x \in \mathbb{R}_+^*$ ; alors on en déduit :

| $x$ | $0$ | | $+\infty$ |
|---|---|---|---|
| Position relative | | $C_k$ au-dessus de $C_{k'}$ | |

**b)** $C_0 = (E)$ ; $C_{0,2} = (F)$ ; $C_{0,8} = (I)$.

**4)** $M_k(x ; y)$ avec $x = \alpha_k$ et $y = f_k(\alpha_k) = \dfrac{\ln\alpha_k}{\alpha_k^2} - k\alpha_k$. Or $1 - k\alpha_k^3 - 2\ln\alpha_k = 0$, alors $k = \dfrac{1 - 2\ln\alpha_k}{\alpha_k^3}$ $\Rightarrow$

$$y = \dfrac{\ln\alpha_k}{\alpha_k^2} - \dfrac{1 - 2\ln\alpha_k}{\alpha_k^2} = \dfrac{3\ln\alpha_k - 1}{\alpha_k^2} = \dfrac{3\ln x - 1}{x^2}.$$

Donc l'équation cartésienne de $(\Gamma)$ est $y = \dfrac{3\ln x - 1}{x^2}$.
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 114-116). Coquilles du corrigé corrigées : en 2.b) il écrit φ_k(x) = −kx³ − 2 ln x (le « 1 » manque) "
           "et intitule les lignes du tableau f′ et f au lieu de φ′_k et φ_k. Erreur corrigée en 2.a) : pour k ∈ ]0 ; 1], le corrigé donne lim f_k(x)/x = 0 et une seule asymptote ; "
           "en fait lim f_k(x)/x = −k et la droite y = −kx est asymptote oblique (f_k(x) + kx = ln x/x² → 0). La réponse 3.b) dépend de la figure du sujet (non reproduite)."),
   checks=[
    "same(diff(log(x)/x**2, x), (1 - 2*log(x))/x**3)",
    "close(log(sqrt(E))/E, 1/(2*E))",
    "all(1 <= nsolve(1 - k*x**3 - 2*log(x), x, 1.3) <= sqrt(E) for k in [Rational(1, 5), Rational(1, 2), 1])",
    "all(close((log(a)/a**2 - ((1 - 2*log(a))/a**3)*a), (3*log(a) - 1)/a**2) for a in [Rational(11, 10), Rational(3, 2)])",
    "lim(log(x)/x**2, oo, 0)",
])

_add("bac-c-2008-sc-math-ex4", SIM, r"""
**1)** Figure illustrant les données et répondant à certaines questions : le carré $ABCD$, les points $E$, $F$, $G$, $H$, le carré $EFGH$, le centre $O$ et les points $I$, $J$, $K$, $L$ (figure du corrigé non reproduite).

**2. a)** Comme $AE = \dfrac{1}{3}AB$ ; $BF = \dfrac{1}{3}BC$ et $AB = BC$, d'où $AE = BF$ ; or $\overrightarrow{AE} \neq \overrightarrow{BF}$, donc il existe une rotation unique $r$ telle que $A \mapsto B$ et $E \mapsto F$.

**b)** L'angle de $r$ est : $(\overrightarrow{AE}, \overrightarrow{BF}) = (\overrightarrow{AB}, \overrightarrow{AD}) = \dfrac{\pi}{2}$. Or avec $O$ le centre de $ABCD$ on a : $OA = OB$ et $(\overrightarrow{OA}, \overrightarrow{OB}) = \dfrac{\pi}{2}$, donc $O$ est le centre de $r$.

**c)** On a $r$ : $A \mapsto B$, $B \mapsto C$, $C \mapsto D$, $D \mapsto A$ et $E = \operatorname{bar}\{(A ; 2) ; (B ; 1)\}$, $F = \operatorname{bar}\{(B ; 2) ; (C ; 1)\}$, $G = \operatorname{bar}\{(C ; 2) ; (D ; 1)\}$, $H = \operatorname{bar}\{(D ; 2) ; (A ; 1)\}$ ; donc, $r$ conservant le barycentre, $r$ : $E \mapsto F$, $F \mapsto G$, $G \mapsto H$, $H \mapsto E$ $\Rightarrow$ les triangles $OEF$, $OFG$, $OGH$ et $OHE$ sont des triangles isocèles rectangles en $O$, d'où $EFGH$ est un carré. L'aire de $EFGH$ est :

$$EF^2 = BE^2 + BF^2 = \left(\dfrac{2}{3}a\right)^2 + \left(\dfrac{1}{3}a\right)^2 = \dfrac{5}{9}a^2.$$

**3. a)** Comme $r$ : $O \mapsto O$, $A \mapsto B$, $E \mapsto F$ $\Rightarrow (\overrightarrow{OB}, \overrightarrow{OF}) = (\overrightarrow{OA}, \overrightarrow{OE})$ et $\dfrac{OF}{OB} = \dfrac{OE}{OA}$.

Donc $s(B) = F$. Or $ABCD$ et $EFGH$ sont des carrés directs de centre $O$, d'où $s(C) = G$ et $s(D) = H$.

**b)** On a : $s$ : $ABCD \to EFGH$, donc le carré du rapport de $s$ est : $\dfrac{\text{aire}(EFGH)}{\text{aire}(ABCD)} = \dfrac{\frac{5}{9}a^2}{a^2} = \dfrac{5}{9}$, d'où le rapport de $s$ est $\dfrac{\sqrt{5}}{3}$.

**c)** Comme $s$ : $A \mapsto E$, $B \mapsto F$, l'angle de $s$ est $(\overrightarrow{AB}, \overrightarrow{EF}) = (\overrightarrow{EB}, \overrightarrow{EF})$. Or le triangle $EBF$ est rectangle en $B$, d'où

$$\cos\alpha = \dfrac{EB}{EF} = \dfrac{\frac{2}{3}a}{a\frac{\sqrt{5}}{3}} = \dfrac{2}{\sqrt{5}}.$$

**4. a)** Comme $r$ : $[AG] \mapsto [BH]$ ; $[BH] \mapsto [CE]$ ; $[CE] \mapsto [DF]$ ; $[DF] \mapsto [AG]$.

Donc, par conservation des points d'intersection, $r$ : $I \mapsto J$ ; $J \mapsto K$ ; $K \mapsto L$ ; $L \mapsto I$, d'où $IJKL$ est un carré.

**b)** Soit $M = \operatorname{bar}\{(D ; 4) ; (F ; 9)\}$. On a : $M \in (DF)$. Or

$M = \operatorname{bar}\{(D ; 4) ; (B ; 6) ; (C ; 3)\}$ (car $F = \operatorname{bar}\{(B ; 2) ; (C ; 1)\}$)

$= \operatorname{bar}\{(A ; 4) ; (B ; -4) ; (C ; 4) ; (B ; 6) ; (C ; 3)\}$ (car $\overrightarrow{AD} = \overrightarrow{BC}$)

$= \operatorname{bar}\{(A ; 4) ; (B ; 2) ; (C ; 7)\} = \operatorname{bar}\{(E ; 6) ; (C ; 7)\}$.

Donc $M \in (CE)$ ; ainsi $M = K$, d'où $K = \operatorname{bar}\{(D ; 4) ; (F ; 9)\} = \operatorname{bar}\{(C ; 7) ; (E ; 6)\}$.

**c)** On a : $\overrightarrow{CK} = \dfrac{6}{13}\overrightarrow{CE}$. Or $r^{-1}$ conserve le barycentre, d'où $J = \operatorname{bar}\{(C ; 4) ; (E ; 9)\}$, alors $\overrightarrow{CJ} = \dfrac{9}{13}\overrightarrow{CE} \Rightarrow \overrightarrow{KJ} = \dfrac{3}{13}\overrightarrow{CE} \Rightarrow KJ = \dfrac{3}{13}CE$.

Or l'aire de $IJKL$ est $KJ^2$, où $KJ^2 = \dfrac{9}{169}CE^2 = \dfrac{9}{169}\left(\dfrac{4a^2}{9} + a^2\right)$. Donc l'aire de $IJKL$ est $\dfrac{a^2}{13}$.
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 115-116). Coquille du corrigé corrigée : en 3.c) il écrit cos α = BF/EF = (2a/3)/(a√5/3) ; "
           "le côté adjacent à l'angle en E est EB = 2a/3 (BF = a/3), d'où cos α = EB/EF = 2/√5. Résultats contrôlés sur le carré unité."),
   checks=[
    "close(Rational(4, 9) + Rational(1, 9), Rational(5, 9))",
    "close((4*(I) + 9*(1 + I/3))/13, (7*(1 + I) + 6*Rational(1, 3))/13)",
    "close(Abs((1 + I) - (7*(1 + I) + 6*Rational(1, 3))/13)/Abs((1 + I) - Rational(1, 3)), Rational(6, 13))",
    "close(Rational(9, 169)*(Rational(4, 9) + 1), Rational(1, 13))",
    "close(re((1 + I/3 - Rational(1, 3))/1)/Abs(1 + I/3 - Rational(1, 3)), 2/sqrt(5))",
])

_add("bac-c-2008-sc-math-ex5", SIM, r"""
**1)** Figure illustrant les données et répondant à certaines questions : le triangle $ABC$, les points $D$ et $E$ (symétriques de $A$ et $B$ par rapport à $C$), le rectangle $ABDE$, le point $I$, un point $M$ de $(DE)$ et son image $M'$, le centre $\Omega$ de $f$ et les cercles de la question 4 (figure du corrigé non reproduite).

**2. a)** Comme $B \neq D$ et $B \neq A$, il existe une unique similitude directe $s_1$ de centre $B$ qui transforme $D$ en $A$.

**b)** L'angle de $s_1$ est $(\overrightarrow{BD}, \overrightarrow{BA})$. Or les segments $[AD]$ et $[BE]$ ont le même milieu $C$ et ont la même longueur ($2a$), donc $ABDE$ est un rectangle direct, d'où $(\overrightarrow{BD}, \overrightarrow{BA}) = \dfrac{\pi}{2}$ ; donc l'angle de $s_1$ est $\dfrac{\pi}{2}$.

Le rapport de $s_1$ est $\dfrac{BA}{BD} = \dfrac{a}{\sqrt{(2a)^2 - a^2}} = \dfrac{a}{\sqrt{3a^2}} = \dfrac{a}{a\sqrt{3}} = \dfrac{1}{\sqrt{3}}$.

**c)** Comme $s_1(D) = A$ et l'angle de $s_1$ est $\dfrac{\pi}{2}$, l'image de la droite $(DE)$ est la perpendiculaire à $(DE)$ passant par $A$, qui est la droite $(AE)$.

Donc le lieu géométrique de $M'$ est la droite $(AE)$ privée des points $A$ et $E' = s_1(E)$ ; $M'$ est le point d'intersection de $(AE)$ avec la perpendiculaire à $(BM)$ en $B$.

Comme les triangles $BMM'$ et $EMM'$ sont rectangles de même hypoténuse $[MM']$, les points $M'$, $M$, $B$ et $E$ sont cocycliques.

**3. a)** L'angle de $s_2$ est : $(\overrightarrow{IE}, \overrightarrow{BD}) = (\overrightarrow{BE}, \overrightarrow{BD}) = (\overrightarrow{BC}, \overrightarrow{BA}) + (\overrightarrow{BA}, \overrightarrow{BD}) = \dfrac{\pi}{3} - \dfrac{\pi}{2} = -\dfrac{\pi}{6}$.

Le rapport de $s_2$ est : $\dfrac{BD}{IE} = \dfrac{a\sqrt{3}}{\frac{3}{2}a} = \dfrac{2\sqrt{3}}{3}$.

**b)** On a : $(\overrightarrow{AI}, \overrightarrow{AB}) = -\dfrac{\pi}{6}$ et $\dfrac{AB}{AI} = \dfrac{a}{\frac{a\sqrt{3}}{2}} = \dfrac{2}{\sqrt{3}} = \dfrac{2\sqrt{3}}{3}$ ; $(\overrightarrow{AE}, \overrightarrow{AD}) = -\dfrac{\pi}{6}$ et $\dfrac{AD}{AE} = \dfrac{2a}{a\sqrt{3}} = \dfrac{2}{\sqrt{3}} = \dfrac{2\sqrt{3}}{3}$.

La similitude de centre $A$, d'angle $-\dfrac{\pi}{6}$ et de rapport $\dfrac{2\sqrt{3}}{3}$ transforme donc $I$ en $B$ et $E$ en $D$ : c'est $s_2$. Donc le centre de $s_2$ est $A$.

**4. a)** Comme $f$ est la composée de deux similitudes directes, $f$ est une similitude directe ; son angle est la somme des angles : $\dfrac{\pi}{2} - \dfrac{\pi}{6} = \dfrac{\pi}{3}$ ; son rapport est le produit des rapports : $\dfrac{1}{\sqrt{3}} \times \dfrac{2\sqrt{3}}{3} = \dfrac{2}{3}$.

**b)** On a : $f(E) = s_1 \circ s_2(E) = s_1(D) = A$. Avec $\Omega$ centre de $f$, on a : $(\overrightarrow{\Omega E}, \overrightarrow{\Omega A}) = \dfrac{\pi}{3}$. Or $(\overrightarrow{DE}, \overrightarrow{DA}) = \dfrac{\pi}{3}$, d'où $(\overrightarrow{\Omega E}, \overrightarrow{\Omega A}) = (\overrightarrow{DE}, \overrightarrow{DA})$.

Donc les points $\Omega$, $E$, $A$, $D$ sont cocycliques, d'où $\Omega$ appartient au cercle de diamètre $[AD]$, qui est le cercle de diamètre $[BE]$.

On a : $f(I) = s_1 \circ s_2(I) = s_1(B) = B \Rightarrow (\overrightarrow{\Omega I}, \overrightarrow{\Omega B}) = \dfrac{\pi}{3}$. Or $(\overrightarrow{BI}, \overrightarrow{BA}) = \dfrac{\pi}{3}$, d'où $(\overrightarrow{\Omega I}, \overrightarrow{\Omega B}) = (\overrightarrow{BI}, \overrightarrow{BA})$ ; donc $\Omega$ appartient au cercle $\Gamma$ passant par $I$ et $B$ et tangent à la droite $(AB)$ en $B$.

Le centre de $f$ est le point d'intersection, autre que $B$, du cercle de diamètre $[BE]$ et du cercle $\Gamma$.
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 116-117). Coquille du corrigé corrigée : en 3.b) il écrit AI = a√2/2 au lieu de a√3/2 (le résultat 2/√3 est juste). "
           "Compléments : la phrase de conclusion sur s₂ en 3.b) et celle sur le centre de f en 4.b). Résultats contrôlés par le calcul (A = 0, B = 1, C = e^{iπ/3})."),
   checks=[
    "(lambda C: close((0 - 1)/((2*C) - 1), I/sqrt(3)))(exp(I*pi/3))",
    "(lambda C: close((2*C - 1 - 0)/(2*C - 1 - 0)*0 + (2*C - 0)/((2*C - 1) - 0), 2*exp(-I*pi/6)/sqrt(3)) and close((1 - 0)/((1 + C)/2 - 0), 2*exp(-I*pi/6)/sqrt(3)))(exp(I*pi/3))",
    "close(I/sqrt(3)*2*exp(-I*pi/6)/sqrt(3), Rational(2, 3)*exp(I*pi/3))",
])

_add("bac-c-2007-sn-math-ex1", CPLX, r"""
**A. 1. Méthode 1 : utilisation des nombres complexes**

(Figure du corrigé non reproduite : le triangle $ABC$ et le triangle $A'B'C'$ qui l'entoure.)

**a)** On a : $AA' = BC$ et $(\overrightarrow{BC}, \overrightarrow{AA'}) = \dfrac{\pi}{2}\ [2\pi]$ ; ces deux égalités se traduisent par :

$$\begin{cases} \arg\dfrac{a' - a}{c - b} = \dfrac{\pi}{2}\ [2\pi] \\ |c - b| = |a' - a| \end{cases} \quad \text{d'où} \quad \dfrac{a' - a}{c - b} = e^{i\frac{\pi}{2}} = i.$$

D'où : $a' - a = i(c - b)$, donc $a' = a - ib + ic$.

**b)** De même on peut écrire : $b' - b = i(a - c)$ et $c' - c = i(b - a)$, d'où $b' = b - ic + ia$ et $c' = c - ia + ib$.

**c)** Soit $G$ le centre de gravité de $ABC$ et $g$ son affixe ; il est défini par : $g = \dfrac{a + b + c}{3}$.

On a : $g' = \dfrac{a' + b' + c'}{3}$ est l'affixe du centre de gravité de $A'B'C'$. Or

$$\dfrac{a' + b' + c'}{3} = \dfrac{a - ib + ic + b + ia - ic + c + ib - ia}{3} = \dfrac{a + b + c}{3} = g.$$

D'où $ABC$ et $A'B'C'$ ont même centre de gravité $G$.

**A. 2. Méthode 2 : utilisation d'une rotation vectorielle**

**a)** On a $(\overrightarrow{AA'}, \overrightarrow{BC}) = -\dfrac{\pi}{2}\ [2\pi]$ et $AA' = BC$ $\iff \varphi(\overrightarrow{AA'}) = \overrightarrow{BC}$.

De même on remarque que : $\varphi(\overrightarrow{BB'}) = \overrightarrow{CA}$ et $\varphi(\overrightarrow{CC'}) = \overrightarrow{AB}$. D'après les propriétés de $\varphi$ (linéarité) on a :

$$\varphi(\overrightarrow{AA'} + \overrightarrow{BB'} + \overrightarrow{CC'}) = \varphi(\overrightarrow{AA'}) + \varphi(\overrightarrow{BB'}) + \varphi(\overrightarrow{CC'}) = \overrightarrow{BC} + \overrightarrow{CA} + \overrightarrow{AB} = \vec{0}.$$

**b)** De la question précédente on a : $\varphi(\overrightarrow{AA'} + \overrightarrow{BB'} + \overrightarrow{CC'}) = \vec{0} \iff \overrightarrow{AA'} + \overrightarrow{BB'} + \overrightarrow{CC'} = \vec{0}$ ; d'où, en introduisant $G$ :

$$\overrightarrow{AG} + \overrightarrow{GA'} + \overrightarrow{BG} + \overrightarrow{GB'} + \overrightarrow{CG} + \overrightarrow{GC'} = \vec{0} \Rightarrow \overrightarrow{GA'} + \overrightarrow{GB'} + \overrightarrow{GC'} = \vec{0}$$

(car $\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} = \vec{0}$).

**c)** Il en résulte que $G$ est aussi le centre de gravité de $A'B'C'$.

**B. 1. Méthode 1 : utilisation des nombres complexes**

**a)** On a :

$$\dfrac{c - b'}{c - a'} = \dfrac{c - ia - b + ic}{c - a + ib - ic} = \dfrac{-ia - b + (1 + i)c}{-a + ib + (1 - i)c} = \dfrac{i\big(-a + ib + (1 - i)c\big)}{-a + ib + (1 - i)c},$$

d'où $\dfrac{c - b'}{c - a'} = i$. Il en découle que :

$\arg\dfrac{c - b'}{c - a'} = \arg i = \dfrac{\pi}{2}\ [2\pi]$ et $|c - b'| = |c - a'| \iff (\overrightarrow{CA'}, \overrightarrow{CB'}) = \dfrac{\pi}{2}\ [2\pi]$ et $CA' = CB'$.

Donc le triangle $A'B'C$ est rectangle isocèle en $C$.

**b)** Comme $\dfrac{a - c'}{a - b'} = i$ et $\dfrac{b - a'}{b - c'} = i$, on en déduit que les triangles $AB'C'$ et $A'BC'$ sont respectivement rectangles et isocèles en $A$ et $B$.

**B. 2. Méthode 2 : utilisation d'une rotation vectorielle**

**a)** On a $\varphi(\overrightarrow{CB'}) = \varphi(\overrightarrow{CB} + \overrightarrow{BB'}) = \varphi(\overrightarrow{CB}) + \varphi(\overrightarrow{BB'}) = \overrightarrow{AA'} + \overrightarrow{CA}$ (car $\varphi(\overrightarrow{AA'}) = \overrightarrow{BC}$ et $\varphi \circ \varphi = -\mathrm{Id}$, donc $\varphi(\overrightarrow{BC}) = -\overrightarrow{AA'}$, soit $\varphi(\overrightarrow{CB}) = \overrightarrow{AA'}$), d'où $\varphi(\overrightarrow{CB'}) = \overrightarrow{CA'}$. Il résulte que :

$$\begin{cases} (\overrightarrow{CB'}, \overrightarrow{CA'}) = -\dfrac{\pi}{2}\ [2\pi] \\ CA' = CB' \end{cases}$$

c'est-à-dire que $A'CB'$ est un triangle rectangle et isocèle en $C$.

**b)** Par analogie avec le résultat précédent, on trouve que : $\varphi(\overrightarrow{BA'}) = \overrightarrow{BC'}$ et $\varphi(\overrightarrow{AC'}) = \overrightarrow{AB'}$, et par conséquent les triangles $BC'A'$ et $AB'C'$ sont rectangles et isocèles respectivement en $B$ et $A$.

**3.** Il suffit de procéder comme suit : à partir d'un triangle $A'B'C'$, construire le point $A$ tel que $B'C'A$ soit direct, rectangle et isocèle en $A$ ($A$ est le sommet de l'angle droit, du côté de $A'$). Cette construction est valable aussi pour $B$ (triangle $C'A'B$ rectangle isocèle en $B$) et pour $C$ (triangle $A'B'C$ rectangle isocèle en $C$).
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 118-119). Coquilles du corrigé corrigées : en A.1.a) il écrit (a′ − a)/(b − c) pour (a′ − a)/(c − b) ; "
           "en A.2.c) « G′ » pour G. En B.2.a), le corrigé écrit φ(CB′) = AA′ + CA sans justifier φ(CB) = AA′ ; la justification (φ est un quart de tour indirect : "
           "si φ(AA′) = BC, alors φ(BC) = −AA′, donc φ(CB) = AA′) est ajoutée. Formules contrôlées par le calcul."),
   checks=[
    "(lambda a, b, c: close((c - (b + I*(a - c)))/(c - (a + I*(c - b))), I))(Rational(3, 10) + I/5, Rational(3, 2) - 2*I/5, 1 + 13*I/10)",
    "(lambda a, b, c: close((a - (c + I*(b - a)))/(a - (b + I*(a - c))), I) and close((b - (a + I*(c - b)))/(b - (c + I*(b - a))), I))(Rational(3, 10) + I/5, Rational(3, 2) - 2*I/5, 1 + 13*I/10)",
    "(lambda a, b, c: close((a + I*(c - b)) + (b + I*(a - c)) + (c + I*(b - a)), a + b + c))(Rational(3, 10) + I/5, Rational(3, 2) - 2*I/5, 1 + 13*I/10)",
])

_add("bac-c-2007-sn-math-ex2", SIM, r"""
**1. a)** Figure illustrant les données et répondant à certaines questions : le losange $ABCD$ (avec $(BD)$ horizontale), les cercles $\Gamma_1$, $\Gamma_2$, $\Gamma_3$, les points $E$, $F$ et le centre $\Omega$ de $r$ (figure du corrigé non reproduite).

**b)** $E = \operatorname{bar}\{(B ; 1) ; (C ; 2)\} \Rightarrow \overrightarrow{BE} = \dfrac{2}{3}\overrightarrow{BC}$ ; $F = \operatorname{bar}\{(B ; 1) ; (C ; -2)\} \Rightarrow \overrightarrow{BF} = 2\overrightarrow{BC}$, d'où la construction de $E$ et $F$.

**2. a)** On a $CI = a$ et $BI = 2a \Rightarrow \dfrac{BI}{IC} = 2 \Rightarrow I \in \Gamma_3$. D'autre part :

- $\overrightarrow{EB} + 2\overrightarrow{EC} = \vec{0} \Rightarrow EB = 2EC \Rightarrow \dfrac{EB}{EC} = 2 \Rightarrow E \in \Gamma_3$ ;
- $\overrightarrow{FB} - 2\overrightarrow{FC} = \vec{0} \Rightarrow FB = 2FC \Rightarrow \dfrac{FB}{FC} = 2 \Rightarrow F \in \Gamma_3$.

Donc les points $I$, $E$ et $F$ appartiennent à $\Gamma_3$.

**b)** $M \in \Gamma_3 \iff \dfrac{MB}{MC} = 2 \iff MB^2 - 4MC^2 = 0$ ; d'où $(\overrightarrow{MB} - 2\overrightarrow{MC}) \cdot (\overrightarrow{MB} + 2\overrightarrow{MC}) = 0 \iff -\overrightarrow{MF} \cdot 3\overrightarrow{ME} = 0$.

Donc $\Gamma_3$ est le cercle de diamètre $[EF]$.

**3.** On a $CA = BI \neq 0$ et $\overrightarrow{CA} \neq \overrightarrow{BI}$, d'où l'existence d'une unique rotation $r$ transformant $C$ en $B$ et $A$ en $I$. L'angle de $r$ est déterminé par :

$$(\overrightarrow{CA}, \overrightarrow{BI}) = (\overrightarrow{IA}, \overrightarrow{ID}) = -\dfrac{\pi}{2}\ [2\pi].$$

Le centre $\Omega$ est le point de concours des médiatrices des segments $[BC]$ et $[AI]$.

**4. a)** On a $CA \neq 0$ et $BD \neq 0$, d'où l'existence d'une unique similitude directe $s$ qui transforme $C$ en $B$ et $A$ en $D$.

**b)** Étant donnée la conservation du milieu d'un segment par une similitude, on constate que $s(I) = I$ ($I$ est le milieu de $[CA]$ et de $[BD]$).

**c)** Éléments caractéristiques de $s$ :

- le centre : $I$ ;
- l'angle : $(\overrightarrow{CA}, \overrightarrow{BD}) = (\overrightarrow{IA}, \overrightarrow{ID}) = -\dfrac{\pi}{2}\ [2\pi]$ ;
- le rapport : $\dfrac{BD}{CA} = \dfrac{BI}{CI} = 2$.

**d)** D'après les propriétés des similitudes on a : $s(\Gamma_1)$ est le cercle de centre $s(C) = B$ et de rayon $2a$, c'est-à-dire $\Gamma_2$.

**5. a)** $f = h \circ r$ est une similitude directe car c'est la composée d'une homothétie et d'une rotation. En plus, nous avons :

$$\begin{cases} f(C) = h\big(r(C)\big) = h(B) = B = s(C) \\ f(A) = h\big(r(A)\big) = h(I) = D = s(A) \end{cases}$$

Or une similitude directe est déterminée par l'image de deux points, d'où $f$ est identique à $s$.

**b)** Il s'agit de déterminer $h'$ et $r'$ de même centre tels que : $s = h' \circ r' = r' \circ h'$. Cette écriture est vérifiée pour $h'$ l'homothétie de centre $I$ et de rapport $2$, tandis que $r'$ est la rotation de même centre et d'angle $-\dfrac{\pi}{2}$.

**6. a)** Comme le rayon de $\Gamma_1$ est $a$ et celui de $\Gamma_2$ est $2a$, le rapport $k'$ de $s'$ est égal à $2$. D'où toutes les similitudes transformant $\Gamma_1$ en $\Gamma_2$ ont le même rapport $k' = 2$.

**b)** Soit $s'$ une similitude de centre $M$ vérifiant $s'(\Gamma_1) = \Gamma_2$ $\iff s'$ : $C \mapsto B$, $M \mapsto M$ $\Rightarrow \dfrac{MB}{MC} = 2 \iff M \in \Gamma_3$.

D'où le lieu géométrique des centres des similitudes $s'$ est $\Gamma_3$.

**c)** $s'$ est une homothétie $\iff (\overrightarrow{MC}, \overrightarrow{MB}) = \pi\ [2\pi]$ ou $(\overrightarrow{MC}, \overrightarrow{MB}) = 0\ [2\pi] \iff M = E$ ou $M = F$, et par conséquent :

- si $M = E$ : $h(C) = B \iff \overrightarrow{EB} = -2\overrightarrow{EC}$, d'où le rapport de $s'$ est $-2$ ;
- si $M = F$ : $h(C) = B \iff \overrightarrow{FB} = 2\overrightarrow{FC}$, d'où le rapport de $s'$ est $2$.
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 119-120). Compléments : le centre I dans la liste des éléments de s en 4.c), "
           "et la précision « s(C) = B » en 6.b) (le centre de Γ₁ va sur celui de Γ₂). Résultats contrôlés sur la figure I = 0, A = i, B = −2, C = −i, D = 2."),
   checks=[
    "close(Abs((-2 - 2*I)/3 - (-2))/Abs((-2 - 2*I)/3 - (-I)), 2)",
    "close(Abs((2 - 2*I) - (-2))/Abs((2 - 2*I) - (-I)), 2)",
    "close(re((0 - (-2 - 2*I)/3)*conjugate(0 - (2 - 2*I))), 0)",
    "close(-2*I*(-I), -2) and close(-2*I*I, 2)",
    "close(-I*(-I) - 1, -2) and close(-I*I - 1, 0)",
    "close(2*(-I*(1 + 3*I) - 1) + 2, -2*I*(1 + 3*I))",
])

_add("bac-c-2007-sn-math-ex3", FN, r"""
**Partie A**

**1. a)** Calcul des limites :

$\lim\limits_{x \to 0}\left|\dfrac{x}{x - 1}\right| = 0^+ \Rightarrow \lim\limits_{x \to 0} f(x) = -\infty$ ; $\quad \lim\limits_{x \to +\infty}\left|\dfrac{x}{x - 1}\right| = 1 \Rightarrow \lim\limits_{x \to +\infty} f(x) = 0$ ;

$\lim\limits_{x \to 1}\left|\dfrac{x}{x - 1}\right| = +\infty \Rightarrow \lim\limits_{x \to 1} f(x) = +\infty$ ; $\quad \lim\limits_{x \to -\infty}\left|\dfrac{x}{x - 1}\right| = 1 \Rightarrow \lim\limits_{x \to -\infty} f(x) = 0$.

La courbe $(C)$ admet trois asymptotes d'équations respectives $x = 0$, $x = 1$ et $y = 0$.

**b)** $f'(x) = \dfrac{\frac{-1}{(x - 1)^2}}{\frac{x}{x - 1}} = \dfrac{-1}{x(x - 1)}$.

**c)** Tableau de variations :

| $x$ | $-\infty$ | | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | ‖ | $+$ | ‖ | $-$ | |
| $f(x)$ | $0$ | $\searrow$ | $-\infty$ ‖ $-\infty$ | $\nearrow$ | $+\infty$ ‖ $+\infty$ | $\searrow$ | $0$ |

**2. a)** On a : $f(x) + f(1 - x) = \ln\left|\dfrac{x}{x - 1}\right| + \ln\left|\dfrac{1 - x}{-x}\right| = \ln\left|\dfrac{x}{x - 1} \times \dfrac{1 - x}{-x}\right| = \ln 1 = 0$.

Ce résultat veut dire que le point de coordonnées $\left(\dfrac{1}{2} ; 0\right)$ est un centre de symétrie de la courbe $(C)$.

**b)** Graphique de $f$ : la courbe a pour asymptotes $x = 0$, $x = 1$ et $y = 0$, et pour centre de symétrie $\left(\dfrac{1}{2} ; 0\right)$ (figure du corrigé non reproduite).

**3. a)** On a $x \neq 0 \Rightarrow 1 - x \neq 1$ et $x \neq 1 \Rightarrow 1 - x \neq 0$, d'où $\forall x \in \mathbb{R} \setminus \{0 ; 1\}$, $\left(2 \times \dfrac{1}{2} - x\right) \in \mathbb{R} \setminus \{0 ; 1\}$, et par conséquent on peut écrire

$$f_k\left(2 \times \dfrac{1}{2} - x\right) = f_k(1 - x) = \ln\left|\dfrac{k(1 - x)}{-x}\right|.$$

D'autre part :

$$2\ln|k| - \ln\left|\dfrac{kx}{x - 1}\right| = 2\ln|k| - \ln|k| - \ln\left|\dfrac{x}{x - 1}\right| = \ln|k| + \ln\left|\dfrac{x - 1}{x}\right| = \ln\left|\dfrac{k(x - 1)}{x}\right|,$$

d'où $f_k\left(2 \times \dfrac{1}{2} - x\right) = 2\ln|k| - f_k(x)$. Donc le point $\Omega\left(\dfrac{1}{2} ; \ln|k|\right)$ est un centre de symétrie de $C_k$.

**b)** Soient $M(x ; y) \in C$ et $M_k(x ; y_k) \in C_k$ : $\begin{cases} y = f(x) \\ y_k = \ln|k| + f(x) \end{cases} \iff C_k = t_{\vec{u}_k}(C)$, d'où $C_k$ est l'image de $C$ par la translation de vecteur $\vec{u}_k\begin{pmatrix} 0 \\ \ln|k| \end{pmatrix}$.

**c)** Comme $f_k(x) = f_{-k}(x)$, on en déduit que $C_k$ et $C_{-k}$ sont confondues.

**d)** On pose $f_k(x) = f_{k'}(x)$, ce qui veut dire que : $\ln|k| + f(x) = \ln|k'| + f(x) \iff \ln|k| = \ln|k'|$. Alors, si $|k| \neq |k'|$, $C_k$ et $C_{k'}$ n'ont pas de points communs.

**e)** Tableau de variations de $f_e$ ($f_e = 1 + f$) :

| $x$ | $-\infty$ | | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $f_e'(x)$ | | $-$ | ‖ | $+$ | ‖ | $-$ | |
| $f_e(x)$ | $1$ | $\searrow$ | $-\infty$ ‖ $-\infty$ | $\nearrow$ | $+\infty$ ‖ $+\infty$ | $\searrow$ | $1$ |

La courbe $C_e$ se déduit de $C$ par la translation de vecteur $\vec{\jmath}$ (figure du corrigé non reproduite).

**4. a)** D'après le tableau de variations de $f$, on constate que $h$ est continue et strictement croissante sur $]0 ; 1[$ vers $]-\infty ; +\infty[$, d'où $h$ réalise une bijection $h$ : $]0 ; 1[ \to J = ]-\infty ; +\infty[$.

**b)** On en déduit le tableau de variations de $h^{-1}$ à partir de celui de $h$ :

| $x$ | $-\infty$ | | $+\infty$ |
|---|---|---|---|
| $(h^{-1})'(x)$ | | $+$ | |
| $h^{-1}(x)$ | $0$ | $\nearrow$ | $1$ |

Soit $y = h(x) \iff y = \ln\left(\dfrac{x}{1 - x}\right) \iff e^y = \dfrac{x}{1 - x} \iff (1 - x)e^y = x \iff (e^y + 1)x = e^y \iff x = \dfrac{e^y}{e^y + 1}$.

$\forall x \in \mathbb{R}$, $h^{-1}(x) = \dfrac{e^x}{e^x + 1}$.

**c)** $h(x) = x \iff h(x) - x = 0$. Soit $v(x) = h(x) - x$ ; cette fonction est dérivable sur $]0 ; 1[$, de dérivée

$$v'(x) = h'(x) - 1 = \dfrac{1}{x(1 - x)} - 1 = \dfrac{x^2 - x + 1}{x(1 - x)} > 0.$$

En plus $\lim\limits_{x \to 0^+} v(x) = -\infty$ et $\lim\limits_{x \to 1^-} v(x) = +\infty$, donc $v$ est continue et strictement croissante, et elle change de signe sur $]0 ; 1[$ : l'équation $v(x) = 0$ admet une unique solution $\alpha$ de cet intervalle.

En plus on a : $v(0{,}5) = -0{,}5$ et $\lim\limits_{x \to 1^-} v(x) = +\infty$, d'où $0{,}5 < \alpha < 1$.

**Partie B**

**1. a)** On remarque que $\forall x \in \mathbb{R}$, $g(x) = h^{-1}(x) = \dfrac{e^x}{e^x + 1}$, d'où $h \circ g(x) = h\big(h^{-1}(x)\big) = x$. Ce résultat veut dire simplement que $g$ est la fonction réciproque de $h$.

**b)** Calcul de la dérivée de $g$ : $\forall x \in \mathbb{R}$,

$$g'(x) = \dfrac{e^x(e^x + 1) - e^xe^x}{(e^x + 1)^2} = \dfrac{e^x}{(e^x + 1)^2}\ ;\quad g'(x) = \dfrac{e^x(1 + e^x) - e^{2x}}{(e^x + 1)^2} = \dfrac{e^x}{e^x + 1} - \left(\dfrac{e^x}{e^x + 1}\right)^2.$$

Donc $g'(x) = \dfrac{e^x}{e^x + 1} - \left(\dfrac{e^x}{e^x + 1}\right)^2$, avec $a = 1$ et $b = -1$.

**c)** De la question b) on a : $g'(x) = g(x) - g^2(x)$ ; en dérivant membre à membre : $g''(x) = g'(x) - 2g(x)g'(x)$.

**2. a)** Calcul de $I_1$, où $I_1 = \displaystyle\int_0^\alpha g(t)\,dt$ :

$$\int_0^\alpha g(t)\,dt = \int_0^\alpha \dfrac{e^t}{e^t + 1}\,dt = \left[\ln|e^t + 1|\right]_0^\alpha = \ln|e^\alpha + 1| - \ln 2\ ;\ \text{d'où}\ I_1 = \ln\left(\dfrac{e^\alpha + 1}{2}\right).$$

**b)** En utilisant 1.c) on a : $g'(x) = g(x) - g^2(x) \Rightarrow$ pour tout $n \neq 0$, $g'(x)g^{n-1}(x) = g^n(x) - g^{n+1}(x)$ ; en intégrant membre à membre on trouve :

$$\int_0^\alpha g'(x)g^{n-1}(x)\,dx = \int_0^\alpha g^n(x)\,dx - \int_0^\alpha g^{n+1}(x)\,dx \Rightarrow \dfrac{1}{n}\left[g(x)^n\right]_0^\alpha = I_n - I_{n+1}$$

$$\Rightarrow \dfrac{1}{n}\left[g(\alpha)^n - g(0)^n\right] = I_n - I_{n+1}.$$

Or $g(\alpha) = \alpha$ (car $h(\alpha) = \alpha$) et $g(0) = \dfrac{1}{2}$. Finalement, $\forall n \in \mathbb{N}^*$ : $I_{n+1} - I_n = \dfrac{1}{n}\left[\dfrac{1}{2^n} - \alpha^n\right]$.

*Remarque : on pourra utiliser une intégration par parties sur $I_{n+1} = \displaystyle\int_0^\alpha g^{n+1}(t)\,dt$.*

**c)** On a $\dfrac{1}{2} \leq \alpha \Rightarrow \dfrac{1}{2^n} \leq \alpha^n \Rightarrow I_{n+1} - I_n \leq 0$ ; d'où $(I_n)$ est décroissante.

Comme $g$ est positive sur $[0 ; \alpha]$, il en découle que $g^n(x)$ l'est aussi, ce qui justifie que $\displaystyle\int_0^\alpha g^n(x)\,dx \geq 0$, d'où $I_n \geq 0$.

Donc $(I_n)$ est décroissante et minorée, d'où sa convergence.

**3. a)** Comme $g$ est croissante sur $[0 ; \alpha]$, on a : $\forall n \in \mathbb{N}^*$, $0 \leq t \leq \alpha \Rightarrow g(0) \leq g(t) \leq g(\alpha) \Rightarrow \dfrac{1}{2} \leq g(t) \leq \alpha \Rightarrow \dfrac{1}{2^n} \leq g(t)^n \leq \alpha^n$ ; en intégrant on trouve :

$$\dfrac{1}{2^n}\big[t\big]_0^\alpha \leq \int_0^\alpha g^n(t)\,dt \leq \alpha^{n+1} \Rightarrow \dfrac{\alpha}{2^n} \leq I_n \leq \alpha^{n+1}.$$

**b)** Il en résulte que : $\lim\limits_{n \to +\infty} I_n = 0$ (car $0 < \alpha < 1$).

**4. a)** En utilisant la formule de récurrence trouvée en 2.b) et en additionnant membre à membre :

$$I_n - I_{n-1} = \dfrac{1}{n - 1}\left[\dfrac{1}{2^{n-1}} - \alpha^{n-1}\right] ;\ I_{n-1} - I_{n-2} = \dfrac{1}{n - 2}\left[\dfrac{1}{2^{n-2}} - \alpha^{n-2}\right] ;\ \ldots ;\ I_2 - I_1 = \dfrac{1}{2} - \alpha.$$

$$I_n - I_1 = \sum_{k=1}^{n-1} \dfrac{1}{k}\left(\dfrac{1}{2^k} - \alpha^k\right) ;\ \forall n > 1,\ I_n = I_1 + \sum_{k=1}^{n-1} \dfrac{1}{k}\left(\dfrac{1}{2^k} - \alpha^k\right) = \ln\left(\dfrac{e^\alpha + 1}{2}\right) + \sum_{k=1}^{n-1} \dfrac{1}{k}\left(\dfrac{1}{2^k} - \alpha^k\right).$$

Or $h(\alpha) = \alpha$, d'où $\alpha = \ln\left(\dfrac{\alpha}{1 - \alpha}\right) \iff e^\alpha = \dfrac{\alpha}{1 - \alpha}$. Donc

$$I_1 = \ln\left(\dfrac{e^\alpha + 1}{2}\right) = \ln\left(\dfrac{\frac{\alpha}{1 - \alpha} + 1}{2}\right) = \ln\left(\dfrac{\frac{1}{1 - \alpha}}{2}\right) = \ln\dfrac{1}{2(1 - \alpha)} = -\ln\big(2(1 - \alpha)\big).$$

Ce qui rend $I_n = -\ln\big(2(1 - \alpha)\big) + \displaystyle\sum_{k=1}^{n-1} \dfrac{1}{k}\left(\dfrac{1}{2^k} - \alpha^k\right)$.

**b)** On en déduit clairement, puisque $\lim\limits_{n \to +\infty} I_n = 0$, que : $\lim\limits_{n \to +\infty} \displaystyle\sum_{k=1}^{n-1} \dfrac{1}{k}\left(\dfrac{1}{2^k} - \alpha^k\right) = \ln\big(2(1 - \alpha)\big)$.
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 120-123). Erreurs du corrigé corrigées : en A.1.c) et A.3.e) les tableaux font partir f (et f_e) de +∞ en −∞, "
           "alors que f → 0 (et f_e → 1) en −∞ ; en A.4.c) le corrigé dérive g au lieu de h et conclut que v est décroissante (incompatible avec ses limites −∞ et +∞) : "
           "v′(x) = 1/(x(1 − x)) − 1 > 0, v est croissante ; en B.1.b) le premier terme de g′ est écrit e^x/(e^x + 1)² au lieu de e^x/(e^x + 1). "
           "Compléments : la justification de g(α) = α et de « 0 < α < 1 » en 3.b) et 4.b)."),
   checks=[
    "same(diff(log(x/(x - 1)), x), -1/(x*(x - 1)))",
    "same(log(Abs(x/(x - 1))) + log(Abs((1 - x)/(-x))), 0)",
    "racine(log(x/(1 - x)) - x, 0.5, 0.99)",
    "same(diff(exp(x)/(exp(x) + 1), x), exp(x)/(exp(x) + 1) - (exp(x)/(exp(x) + 1))**2)",
    "(lambda a: close(Integral(exp(x)/(exp(x) + 1), (x, 0, a)).evalf(), -log(2*(1 - a)), 1e-10))(nsolve(log(x/(1 - x)) - x, x, 0.7))",
    "(lambda a: all(close(Integral((exp(x)/(exp(x) + 1))**(k + 1), (x, 0, a)).evalf() - Integral((exp(x)/(exp(x) + 1))**k, (x, 0, a)).evalf(), (Rational(1, 2**k) - a**k)/k, 1e-10) for k in [1, 2, 4]))(nsolve(log(x/(1 - x)) - x, x, 0.7))",
])

_add("bac-c-2007-sc-math-ex1", SIM, r"""
**1. a)** Détermination des points cherchés (figure du corrigé non reproduite : le carré $ABCD$, le point $E$ et le cercle $\Gamma_1$ de centre $D$ passant par $A$).

- $M \in \Gamma_1 \iff \left\|\overrightarrow{MA} - \overrightarrow{MB} + \overrightarrow{MC}\right\| = a \iff \left\|\overrightarrow{MD} + \underbrace{\overrightarrow{DA} - \overrightarrow{DB} + \overrightarrow{DC}}_{\vec{0}}\right\| = a \iff \left\|\overrightarrow{MD}\right\| = a \iff MD = a$
$\iff M \in \mathscr{C}_{(D ; A)}$ : $\Gamma_1$ est le cercle de centre $D$ passant par $A$.

- $M \in \Gamma_2 \iff MA^2 - MB^2 + MC^2 = a^2 \iff MD^2 + DA^2 - DB^2 + DC^2 = a^2 \iff MD^2 = a^2 \iff MD = a \iff M \in \mathscr{C}_{(D ; A)} \iff \Gamma_2 = \Gamma_1$.

- $M \in \Gamma_3 \iff \left(\overrightarrow{MA} - \overrightarrow{MB} - \overrightarrow{MD}\right) \cdot \left(2\overrightarrow{MA} - 2\overrightarrow{MB} + \overrightarrow{MC}\right) = 0$.
On a : $C = \operatorname{bar}\{(A ; -1) ; (B ; 1) ; (D ; 1)\}$, d'où $\overrightarrow{MA} - \overrightarrow{MB} - \overrightarrow{MD} = -\overrightarrow{MC}$ (car $\overrightarrow{CA} - \overrightarrow{CB} - \overrightarrow{CD} = \overrightarrow{BA} - \overrightarrow{CD} = \vec{0}$) ;
$E = \operatorname{bar}\{(D ; 2) ; (C ; -1)\}$ et $D = \operatorname{bar}\{(A ; 2) ; (B ; -2) ; (C ; 2)\} \Rightarrow E = \operatorname{bar}\{(A ; 2) ; (B ; -2) ; (C ; 1)\} \Rightarrow 2\overrightarrow{MA} - 2\overrightarrow{MB} + \overrightarrow{MC} = \overrightarrow{ME}$.
Donc $M \in \Gamma_3 \iff \overrightarrow{MC} \cdot \overrightarrow{ME} = 0 \iff M$ appartient au cercle de diamètre $[CE] \iff M \in \mathscr{C}_{(D ; A)} \iff \Gamma_3 = \Gamma_1$.

- $M \in \Gamma_4 \iff \left\|\overrightarrow{MA} - \overrightarrow{MB} - \overrightarrow{ME}\right\| = \left\|\overrightarrow{MD} - \overrightarrow{MC}\right\|$. Or $ABDE$ est un parallélogramme ($\overrightarrow{AB} = \overrightarrow{ED}$) $\Rightarrow \overrightarrow{MA} - \overrightarrow{MB} - \overrightarrow{ME} = -\overrightarrow{MD}$, et $\overrightarrow{MD} - \overrightarrow{MC} = \overrightarrow{CD}$.
$M \in \Gamma_4 \iff \left\|\overrightarrow{MD}\right\| = \left\|\overrightarrow{CD}\right\| \iff MD = CD = a \iff M \in \mathscr{C}_{(D ; A)} \iff \Gamma_4 = \Gamma_1$.

**b)** On a : $\Gamma_1 = \Gamma_2 = \Gamma_3 = \Gamma_4$.

**2.** $f_k$ : $M \mapsto M'$ tel que $\overrightarrow{MM'} = \overrightarrow{MA} - \overrightarrow{MB} + (1 - k)\overrightarrow{MC}$.

**a)** $f_k$ est une translation $\iff$ le vecteur $\overrightarrow{MA} - \overrightarrow{MB} + (1 - k)\overrightarrow{MC}$ est constant, c'est-à-dire la somme des coefficients associés à $A$, $B$ et $C$ est nulle : $1 - 1 + 1 - k = 0 \iff k = 1$. Donc si $k = 1$, $f_k$ est la translation de vecteur $\overrightarrow{BA}$.

**b)** $k \in \mathbb{R}^* \setminus \{1\}$ ; $M$ est invariant par $f_k \iff M' = M \iff \overrightarrow{MM'} = \vec{0} \iff \overrightarrow{MA} - \overrightarrow{MB} + (1 - k)\overrightarrow{MC} = \vec{0}$.

Or il existe un unique point $\Omega_k$ tel que $\overrightarrow{\Omega_kA} - \overrightarrow{\Omega_kB} + (1 - k)\overrightarrow{\Omega_kC} = \vec{0}$, où $\Omega_k = \operatorname{bar}\{(A ; 1) ; (B ; -1) ; (C ; 1 - k)\}$ ; donc $M = \Omega_k$.

Donc $f_k$ admet un unique point invariant $\Omega_k = \operatorname{bar}\{(A ; 1) ; (B ; -1) ; (C ; 1 - k)\}$. De plus :

$$\overrightarrow{MM'} = \overrightarrow{MA} - \overrightarrow{MB} + (1 - k)\overrightarrow{MC} \iff \overrightarrow{M\Omega_k} + \overrightarrow{\Omega_kM'} = (1 - 1 + 1 - k)\overrightarrow{M\Omega_k} \iff \overrightarrow{\Omega_kM'} = (1 - k)\overrightarrow{M\Omega_k} - \overrightarrow{M\Omega_k} \iff \overrightarrow{\Omega_kM'} = k\overrightarrow{\Omega_kM}$$

$\iff M' = h_{(\Omega_k ; k)}(M) \Rightarrow f_k$ est l'homothétie de centre $\Omega_k$ et de rapport $k$.

**c)** $\Omega_k = \operatorname{bar}\{(A ; 1) ; (B ; -1) ; (C ; 1 - k)\} \Rightarrow \overrightarrow{C\Omega_k} = \dfrac{1}{1 - k}\left(\overrightarrow{CA} - \overrightarrow{CB}\right) \iff \overrightarrow{C\Omega_k} = \dfrac{1}{1 - k}\overrightarrow{BA}$ :

$\Omega_k$ appartient à la droite passant par $C$ et parallèle à $(AB)$ $\iff \Omega_k \in (CD)$.

Donc le lieu géométrique des points $\Omega_k$ est la droite $(CD)$ privée de $C$ et $D$ lorsque $k$ décrit $\mathbb{R}^* \setminus \{1\}$ ($\Omega_k = D \iff \dfrac{1}{1 - k} = 1 \iff k = 0$, et $\dfrac{1}{1 - k} \neq 0$).

**d)** $k = \dfrac{1}{2} \Rightarrow \Omega_{\frac{1}{2}} = \operatorname{bar}\left\{(A ; 1) ; (B ; -1) ; \left(C ; \dfrac{1}{2}\right)\right\} \Rightarrow M' = h_{\left(\Omega ; \frac{1}{2}\right)}(M)$, avec $\overrightarrow{C\Omega_{\frac{1}{2}}} = \dfrac{1}{1 - \frac{1}{2}}\overrightarrow{BA} = 2\overrightarrow{BA} = 2\overrightarrow{CD} \Rightarrow \Omega_{\frac{1}{2}} = E$.

Soit $I = [M * M']$ (milieu de $[MM']$) ; $\overrightarrow{EM'} = \dfrac{1}{2}\overrightarrow{EM} \iff \overrightarrow{EI} = \dfrac{3}{4}\overrightarrow{EM} \iff I = h_{\left(E ; \frac{3}{4}\right)}(M) = h_1(M)$ ; or $\overrightarrow{DG} = \dfrac{2}{3}\overrightarrow{DI} \iff G = h_{\left(D ; \frac{2}{3}\right)}(I) = h_2(I) \Rightarrow G = h_2 \circ h_1(M)$.

Le lieu géométrique des points $G$ est donc l'image de $\Gamma$ par $h_2 \circ h_1$ : c'est un cercle de rayon $\dfrac{2}{3} \times \dfrac{3}{4} \times a = \dfrac{a}{2}$, de centre le point $D'$ tel que $\overrightarrow{DD'} = \dfrac{1}{6}\overrightarrow{DE}$ (voir figure).
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 124-125). Coquilles du corrigé corrigées : en 1.a) le parallélogramme est ABDE (le corrigé écrit « AEBD ») ; "
           "en 2.b) le corrigé termine par « ΩM′ = k MΩ », il faut ΩM′ = −k MΩ = k ΩM. Le corrigé écrit en 1.a) « C = bar{(A ; 1) ; (B ; 1) ; (D ; −1)} », poids faux : "
           "on a A − B − D = −C, d'où MA − MB − MD = −MC, justifié ici. Complément : en 2.d) le corrigé ne donne que le rayon a/2 ; le centre D′ (DD′ = DE/6, image de D par h₂∘h₁) est ajouté. "
           "Résultats contrôlés sur le carré A = 0, B = 1, C = 1 + i, D = i, E = −1 + i."),
   checks=[
    "close(0 - 1 + (1 + I), I)",
    "close(2*0 - 2*1 + (1 + I), -1 + I) and close(2*I - (1 + I), -1 + I)",
    "close(1 + (-1 + I) - 0, I)",
    "close(1 + 2*(0 - 1), -1 + I - I) and close((1 + I) + 2*(0 - 1), -1 + I)",
    "close(Abs(-1 + I - I), 1) and close(Abs((1 + I) - I), 1)",
    "(lambda m: close(m + (0 - m) - (1 - m) + Rational(1, 2)*((1 + I) - m), (-1 + I) + Rational(1, 2)*(m - (-1 + I))))(Rational(3, 7) - 2*I)",
    "(lambda h1D: close(I + Rational(2, 3)*(h1D - I), I + (-1 + I - I)/6))((-1 + I) + Rational(3, 4)*(I - (-1 + I)))",
])

_add("bac-c-2007-sc-math-ex2", SIM, r"""
**1. a)** Figure illustrant les données et répondant à certaines questions : le carré $ABCD$, les milieux $I$, $J$, $K$, $L$, le cercle de diamètre $[AB]$, l'arc du cercle de centre $C$ passant par $B$ et $D$, et le point $F$ (figure du corrigé non reproduite).

**b)** $AI = \dfrac{a}{2}$ ; $OK = \dfrac{a}{2} \Rightarrow AI = OK$ et $\overrightarrow{AI} \neq \overrightarrow{OK}$ $\Rightarrow$ il existe une unique rotation $r$ telle que : $r(A) = O$ et $r(I) = K$.

**c)** $(\overrightarrow{AI}, \overrightarrow{OK}) = \left(\dfrac{1}{2}\overrightarrow{AB}, \dfrac{1}{2}\overrightarrow{AD}\right) = (\overrightarrow{AB}, \overrightarrow{AD}) = \dfrac{\pi}{2}\ (2\pi)$, d'où $\dfrac{\pi}{2}$ est un angle de $r$.

Le centre de $r$ est le point d'intersection des médiatrices des segments $[AO]$ et $[IK]$, c'est-à-dire le point $L$ $\Rightarrow r = r_{\left(L ; \frac{\pi}{2}\right)}$.

**2. a)** $S_{(OJ)} \circ S_{(LI)} = r_{\left(L ; 2(\overrightarrow{LI}, \overrightarrow{OJ})\right)} = r_{\left(L ; \frac{\pi}{2}\right)}$ ; $\quad S_{(DA)} \circ S_{(LK)} = r_{\left(L ; 2(\overrightarrow{LK}, \overrightarrow{DA})\right)} = r_{\left(L ; \frac{\pi}{2}\right)}$

$\Rightarrow S_{(OJ)} \circ S_{(LI)} = S_{(DA)} \circ S_{(LK)} = r$.

**b)** $g = S_{(OJ)} \circ S_{(LI)} \circ S_{(LK)} = r \circ S_{(LK)} = S_{(DA)} \circ S_{(LK)} \circ S_{(LK)} = S_{(DA)}$ $\Rightarrow g$ est la réflexion d'axe $(DA)$.

**3. a)** $O \neq C$ et $I \neq B$, donc il existe une unique similitude directe $s_1$ telle que : $s_1(O) = I$ et $s_1(C) = B$.

**b)** Le rapport de $s_1$ est : $\dfrac{IB}{OC} = \dfrac{\frac{1}{2}AB}{\frac{1}{2}AC} = \dfrac{AB}{AC} = \dfrac{1}{\sqrt{2}}$.

L'angle de $s_1$ : $(\overrightarrow{OC}, \overrightarrow{IB}) = (\overrightarrow{AO}, \overrightarrow{AI}) = -\dfrac{\pi}{4}\ (2\pi)$.

**c)** On a : $\begin{cases} \dfrac{AI}{AO} = \dfrac{1}{\sqrt{2}} \\ (\overrightarrow{AO}, \overrightarrow{AI}) = -\dfrac{\pi}{4}\ (2\pi) \end{cases} \Rightarrow A$ est le centre d'une similitude directe d'angle $-\dfrac{\pi}{4}$ et de rapport $\dfrac{1}{\sqrt{2}}$ qui transforme $O$ en $I$ ; cette similitude directe est $s_1$ (même rapport, même angle et même image de $O$), donc $A$ est le centre de $s_1$, c'est-à-dire $s_1(A) = A$.

**4. a)** Le rapport de $s_2$ : $\dfrac{OD}{AB} = \dfrac{\sqrt{2}}{2}$ ; l'angle de $s_2$ : $(\overrightarrow{AB}, \overrightarrow{OD}) = (\overrightarrow{OJ}, \overrightarrow{OD}) = \dfrac{3\pi}{4}\ (2\pi)$.

**b)** Le centre $T$ de $s_2$ vérifie $s_2(B) = D$, donc $(\overrightarrow{TB}, \overrightarrow{TD}) = \dfrac{3\pi}{4}$ et $2(\overrightarrow{TB}, \overrightarrow{TD}) = \dfrac{3\pi}{2} = -\dfrac{\pi}{2}\ (2\pi)$ $\Rightarrow (\overrightarrow{CB}, \overrightarrow{CD}) = 2(\overrightarrow{TB}, \overrightarrow{TD})\ (2\pi)$ $\Rightarrow$ $T$ appartient au cercle de centre $C$ passant par $B$ et $D$, c'est-à-dire $(C_1)$.

- De même $s_2(A) = O$, donc $2(\overrightarrow{TA}, \overrightarrow{TO}) = -\dfrac{\pi}{2}\ (2\pi) \Rightarrow (\overrightarrow{IA}, \overrightarrow{IO}) = 2(\overrightarrow{TA}, \overrightarrow{TO}) \Rightarrow$ $T$ appartient au cercle de centre $I$ passant par $A$ et $O$, c'est-à-dire le cercle $(C_2)$ de diamètre $[AB]$.

**5.** $h = s_2 \circ s_1^{-1}$ ; $s_1(M) = M'$ et $s_2(M) = M''$.

**a)** $h$ est la composée de deux similitudes directes dont le produit des deux rapports est $1$ ($\sqrt{2} \times \dfrac{\sqrt{2}}{2}$) et la somme des deux angles est $\pi$ ($\dfrac{\pi}{4} + \dfrac{3\pi}{4}$), d'où $h$ est une symétrie centrale.

$h(A) = s_2\big(s_1^{-1}(A)\big) = s_2(A) = O$ $\Rightarrow$ le centre de $h$ est le milieu du segment $[AO]$ ; donc $F$ est le milieu du segment $[AO]$.

$h(M') = s_2 \circ s_1^{-1}(M') = s_2(M) = M'' \Rightarrow F = [M' * M'']$ et encore $F = [A * O]$ $\Rightarrow$ les diagonales $[M'M'']$ et $[AO]$ du quadrilatère $AM'OM''$ ont même milieu $F$, donc $AM'OM''$ est un parallélogramme.

**b)** $AIOL$ est un carré de centre $F$, donc $F$ est aussi le milieu de $[IL]$ et $h(I) = L$. Or $h(I) = L \iff s_2 \circ s_1^{-1}(I) = L \iff s_2(O) = L$ (car $s_1(O) = I$).

**c)** $2(\overrightarrow{TA}, \overrightarrow{TL}) = 2(\overrightarrow{TA}, \overrightarrow{TO}) + 2(\overrightarrow{TO}, \overrightarrow{TL})\ (2\pi) = 2(\overrightarrow{BA}, \overrightarrow{BO}) + 2 \times \dfrac{3\pi}{4}\ (2\pi) = -\dfrac{\pi}{2} + \dfrac{3\pi}{2} = \pi\ (2\pi)$

($T$, $A$, $B$, $O$ sont sur le cercle de diamètre $[AB]$, et $(\overrightarrow{TO}, \overrightarrow{TL}) = \dfrac{3\pi}{4}$ car $s_2(O) = L$).

- $2(\overrightarrow{FA}, \overrightarrow{FL}) = \pi\ (2\pi) \Rightarrow 2(\overrightarrow{TA}, \overrightarrow{TL}) = 2(\overrightarrow{FA}, \overrightarrow{FL})\ (2\pi)$ $\Rightarrow$ les points $A$, $F$, $T$ et $L$ sont cocycliques.

**6. a)**

- Si $M = A \Rightarrow \begin{cases} M' = A \\ M'' = O \end{cases}$

- Si $M = F \Rightarrow \begin{cases} M' = [A * I] \\ M'' = [O * L] \end{cases}$ (milieux de $[AI]$ et de $[OL]$)

- Si $M = T \Rightarrow \begin{cases} M' = S_F(T) \\ M'' = T \end{cases}$

- Si $M = L \Rightarrow \begin{cases} M' = F \\ M'' = F \end{cases}$

**b)** On a : $s_1(M) = M' \Rightarrow \begin{cases} AM' = \dfrac{1}{\sqrt{2}}AM \\ (\overrightarrow{AM}, \overrightarrow{AM'}) = -\dfrac{\pi}{4}\ (2\pi) \end{cases}$

Le triangle $AMM'$ est rectangle isocèle en $M'$, car :

$$MM'^2 = AM^2 + AM'^2 - 2AM \cdot AM'\cos(\overrightarrow{AM}, \overrightarrow{AM'}) = AM^2 + \dfrac{1}{2}AM^2 - 2\dfrac{AM^2}{\sqrt{2}} \cdot \dfrac{1}{\sqrt{2}} = \dfrac{1}{2}AM^2 \Rightarrow MM' = \dfrac{1}{\sqrt{2}}AM \Rightarrow MM' = AM'$$

et $AM'^2 + MM'^2 = \dfrac{1}{2}AM^2 + \dfrac{1}{2}AM^2 = AM^2$. Le triangle $AMM'$ est isocèle en $M'$ et rectangle.

Donc $(\overrightarrow{MM'}, \overrightarrow{MA}) = -\dfrac{\pi}{4}\ (2\pi)$ ; d'autre part :

$$(\overrightarrow{MM'}, \overrightarrow{MF}) = (\overrightarrow{MM'}, \overrightarrow{MA}) + (\overrightarrow{MA}, \overrightarrow{MF})\ (\pi) \Rightarrow (\overrightarrow{MM'}, \overrightarrow{MF}) = -\dfrac{\pi}{4} + (\overrightarrow{MA}, \overrightarrow{MF})\ (\pi).$$

**c)** $M'$, $M''$ et $F$ sont alignés car $F = [M' * M'']$ ; donc $M$, $M'$ et $M''$ sont alignés $\iff (\overrightarrow{MM'}, \overrightarrow{MF}) = 0\ (\pi) \iff (\overrightarrow{MA}, \overrightarrow{MF}) = \dfrac{\pi}{4}\ (\pi) \iff$ $M$ appartient au cercle circonscrit au triangle $AFL$ (car $(\overrightarrow{LA}, \overrightarrow{LF}) = \dfrac{\pi}{4}\ (\pi)$), c'est-à-dire le cercle de diamètre $[AL]$ (le triangle $AFL$ est rectangle en $F$).

Les points $A$, $L$, $F$ et $T$ de ce cercle conviennent aussi (d'après 6.a), les trois points sont alignés ou deux d'entre eux sont confondus) : $\Gamma$ est le cercle de diamètre $[AL]$.
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 125-126). Coquilles du corrigé corrigées : en 3.a) le corrigé note la similitude S₁ (s₁ dans l'énoncé) ; "
           "en 6.a) il écrit « M′ = B′ = [A∗I] » (B′ ne désigne rien) ; en 5.b) il passe de h(I) = L à s₂(O) = L sans justifier h(I) = L. "
           "Compléments : la justification de h(I) = L (F milieu de [IL]) en 5.b), la raison pour laquelle T, A, B, O sont cocycliques en 5.c), "
           "et la dernière phrase de 6.c) (les quatre points exclus en 6.b) sont aussi sur Γ). "
           "Contrôlé sur A = 0, B = 1, C = 1 + i, D = i : s₁(z) = (1 − i)z/2, s₂(z) = (−1 + i)z/2 + (1 + i)/2, T = (1 + 2i)/5, F = (1 + i)/4."),
   checks=[
    "close(I/2 + I*(0 - I/2), (1 + I)/2) and close(I/2 + I*(Rational(1, 2) - I/2), Rational(1, 2) + I)",
    "close((1 - I)/2*(1 + I)/2, Rational(1, 2)) and close((1 - I)/2*(1 + I), 1)",
    "close(Abs((-1 + I)/2), sqrt(2)/2) and close(arg((-1 + I)/2), 3*pi/4) and close(arg((1 - I)/2), -pi/4)",
    "close(((1 + I)/2)/(1 - (-1 + I)/2), (1 + 2*I)/5) and close(Abs((1 + 2*I)/5 - (1 + I)), 1) and close(Abs((1 + 2*I)/5 - Rational(1, 2)), Rational(1, 2))",
    "close((-1 + I)/2*((1 + I)/2) + (1 + I)/2, I/2)",
    "(lambda s1, s2: close(s1((1 + I)/4), Rational(1, 4)) and close(s2((1 + I)/4), Rational(1, 4) + I/2) and close(s1(I/2), (1 + I)/4) and close(s2(I/2), (1 + I)/4))(lambda z: (1 - I)/2*z, lambda z: (-1 + I)/2*z + (1 + I)/2)",
    "close(Abs((1 + 2*I)/5 - I/4), Rational(1, 4)) and close(Abs((1 + I)/4 - I/4), Rational(1, 4))",
    "(lambda m: close(im(((1 - I)/2*m - m)*conjugate((-1 + I)/2*m + (1 + I)/2 - m)), 0))(I/4 + exp(I*Rational(7, 10))/4)",
])

_add("bac-c-2007-sc-math-ex3", FN, r"""
**Partie A**

**1. a)** $f_1(x) = x - \ln x$.

- $D_{f_1} = ]0 ; +\infty[$
- Limite à droite de $0$ : $\lim\limits_{x \to 0^+} f_1(x) = +\infty \Rightarrow x = 0$ est une asymptote verticale.

**b)** $\lim\limits_{x \to +\infty} f_1(x) = +\infty$ ; $\lim\limits_{x \to +\infty} \dfrac{f_1(x)}{x} = 1$ ;

- $\lim\limits_{x \to +\infty} \big(f_1(x) - x\big) = \lim\limits_{x \to +\infty} (-\ln x) = -\infty \Rightarrow$ la courbe $C_1$ admet une branche parabolique de direction $y = x$ au voisinage de $+\infty$.

**c)** $f_1'(x) = 1 - \dfrac{1}{x} = \dfrac{x - 1}{x}$.

- Tableau de variations :

| $x$ | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f_1'(x)$ | | $-$ | $0$ | $+$ | |
| $f_1(x)$ | $+\infty$ | $\searrow$ | $1$ | $\nearrow$ | $+\infty$ |

**d)** Représentation graphique de $C_1$ : asymptote $x = 0$, minimum $1$ en $x = 1$, branche parabolique de direction $y = x$ (figure du corrigé non reproduite, qui porte aussi $C_2$).

**2. a)** $f_n'(x) = 1 - \dfrac{n}{x} = \dfrac{x - n}{x}$.

Tableau de variations :

| $x$ | $0$ | | $n$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f_n'(x)$ | | $-$ | $0$ | $+$ | |
| $f_n(x)$ | $+\infty$ | $\searrow$ | $n(1 - \ln n)$ | $\nearrow$ | $+\infty$ |

**b)** $M(x ; y)$ appartient à $C_n$ et à $C_{n+1} \iff f_{n+1}(x) = f_n(x) \iff x - (n + 1)\ln x = x - n\ln x \iff (n + 1 - n)\ln x = 0 \iff \ln x = 0 \iff x = 1$, d'où $f_n(1) = 1$ : donc le point $(1 ; 1)$ est le seul point commun à toutes les courbes $(C_n)$.

$f_{n+1}(x) - f_n(x) = -\ln x$ :

| $x$ | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f_{n+1}(x) - f_n(x)$ | | $+$ | $0$ | $-$ | |
| Position relative | | $C_{n+1}$ au-dessus de $C_n$ | point commun | $C_n$ au-dessus de $C_{n+1}$ | |

**c)** Soit $T_n$ la tangente à $(C_n)$ en $x_0 = e$ :

$$T_n : y = f_n'(e)(x - e) + f_n(e) = \dfrac{e - n}{e}(x - e) + e - n \iff y = \dfrac{e - n}{e}x - e + n + e - n \iff y = \left(\dfrac{e - n}{e}\right)x$$

$\Rightarrow T_n$ passe par l'origine $O$ du repère $(O ; \vec{\imath}, \vec{\jmath})$.

**3. a)** $f_n(x) - f_0(x) = x - n\ln x - x = -n\ln x = n(x - \ln x - x)$, donc $f_n(x) - f_0(x) = n\big(f_1(x) - f_0(x)\big)$.

**b)** $\overrightarrow{M_0M_n} = (x - x)\vec{\imath} + \big(f_n(x) - f_0(x)\big)\vec{\jmath} = (x - x)\vec{\imath} + n\big(f_1(x) - f_0(x)\big)\vec{\jmath} = n\Big((x - x)\vec{\imath} + \big(f_1(x) - f_0(x)\big)\vec{\jmath}\Big) = n\overrightarrow{M_0M_1}$.

**c)** $M_n = h_{(M_0 ; n)}(M_1)$ : donc à partir d'un point $M_0$ de $C_0$ (la droite $y = x$) et du point $M_1$ de $C_1$ de même abscisse, on peut construire le point $M_n$ de $C_n$ comme étant l'image de $M_1$ par l'homothétie de centre $M_0$ et de rapport $n$ (voir figure : pour $C_2$, $M_2$ est le symétrique de $M_0$ par rapport à $M_1$).

**Partie B**

**1. a)** $\forall x \in ]0 ; +\infty[$, $f_1(x) \geq 1 \neq 0$ (A.1.c) et $g(0) = 0 \Rightarrow D_g = [0 ; +\infty[$.

**b)** Pour $x \in ]0 ; +\infty[$, $g$ représente le rapport de deux fonctions $x \mapsto x$ et $x \mapsto f_1(x)$ qui sont continues sur $]0 ; +\infty[$ (le dénominateur ne s'annule pas), donc $g$ est continue sur cet intervalle. En plus on a :

$$\lim\limits_{x \to 0^+} g(x) = \lim\limits_{x \to 0^+} \dfrac{x}{x - \ln x} = 0 = g(0) \Rightarrow g \text{ est continue en } x_0 = 0.$$

Conclusion : $g$ est continue sur $[0 ; +\infty[$.

**2. a)** $\lim\limits_{x \to +\infty} g(x) = \lim\limits_{x \to +\infty} \dfrac{x}{x\left(1 - \frac{\ln x}{x}\right)} = \lim\limits_{x \to +\infty} \dfrac{1}{1 - \frac{\ln x}{x}} = 1$, d'où $y = 1$ est une asymptote horizontale de $\Gamma$.

**b)** $\lim\limits_{x \to 0^+} \dfrac{g(x)}{x} = \lim\limits_{x \to 0^+} \dfrac{1}{x - \ln x} = 0 \Rightarrow g$ est dérivable à droite de $x_0 = 0$ et la courbe $\Gamma$ admet une demi-tangente horizontale en $x_0 = 0$.

**3. a)** $g'(x) = \dfrac{x - \ln x - x\left(1 - \frac{1}{x}\right)}{(x - \ln x)^2} \iff g'(x) = \dfrac{1 - \ln x}{(x - \ln x)^2}$.

**b)** Tableau de variations :

| $x$ | $0$ | | $e$ | | $+\infty$ |
|---|---|---|---|---|---|
| $g'(x)$ | | $+$ | $0$ | $-$ | |
| $g(x)$ | $0$ | $\nearrow$ | $\dfrac{e}{e - 1}$ | $\searrow$ | $1$ |

Représentation graphique de $g$ : demi-tangente horizontale à l'origine, maximum $\dfrac{e}{e - 1}$ en $x = e$, asymptote $y = 1$ (figure du corrigé non reproduite).

**4.** $1 \leq x \leq e \Rightarrow 1 \leq g(x) \leq \dfrac{e}{e - 1}$ ($g$ croissante sur $[1 ; e]$, $g(1) = 1$) $\iff \dfrac{e - 1}{e} \leq \dfrac{1}{g(x)} \leq 1$

$\iff 1 - \dfrac{1}{e} \leq \dfrac{x - \ln x}{x} \leq 1 \iff 1 - \dfrac{1}{e} \leq 1 - \dfrac{\ln x}{x} \leq 1 \iff -\dfrac{1}{e} \leq -\dfrac{\ln x}{x} \leq 0 \iff 0 \leq \dfrac{\ln x}{x} \leq \dfrac{1}{e}$.

**5. a)** $U_0 = \displaystyle\int_1^e dx = \big[x\big]_1^e = e - 1$ ; $\quad U_1 = \displaystyle\int_1^e \dfrac{\ln x}{x}\,dx = \left[\dfrac{1}{2}(\ln x)^2\right]_1^e = \dfrac{1}{2}$.

**b)** $\forall x \in [1 ; e]$, $\left(\dfrac{\ln x}{x}\right)^n \geq 0 \Rightarrow U_n \geq 0$.

$U_{n+1} - U_n = \displaystyle\int_1^e \left(\dfrac{\ln x}{x}\right)^n\left(\dfrac{\ln x}{x} - 1\right)dx$ ; $\dfrac{\ln x}{x} \leq \dfrac{1}{e} \leq 1 \Rightarrow \dfrac{\ln x}{x} - 1 \leq 0 \Rightarrow U_{n+1} - U_n \leq 0$.

- $(U_n)$ est décroissante et minorée par $0$ ; alors $(U_n)$ est convergente.

**c)** On a : $0 \leq \dfrac{\ln x}{x} \leq \dfrac{1}{e} \Rightarrow 0 \leq \displaystyle\int_1^e \left(\dfrac{\ln x}{x}\right)^n dx \leq \dfrac{1}{e^n}\int_1^e dx \iff 0 \leq U_n \leq \dfrac{e - 1}{e^n}$ ; or $\lim\limits_{n \to +\infty} \dfrac{e - 1}{e^n} = 0 \Rightarrow \lim\limits_{n \to +\infty} U_n = 0$.

**6. a)** $S_n = \displaystyle\int_1^e \left(1 + \left(\dfrac{\ln x}{x}\right) + \left(\dfrac{\ln x}{x}\right)^2 + \cdots + \left(\dfrac{\ln x}{x}\right)^n\right)dx \iff S_n = \int_1^e \dfrac{1 - \left(\frac{\ln x}{x}\right)^{n+1}}{1 - \frac{\ln x}{x}}\,dx$

(car c'est la somme des termes d'une suite géométrique de raison $\dfrac{\ln x}{x} \neq 1$).

**b)** $I - S_n = \displaystyle\int_1^e \left(\dfrac{x}{x - \ln x} - \dfrac{x - x\left(\frac{\ln x}{x}\right)^{n+1}}{x - \ln x}\right)dx = \int_1^e \dfrac{x\left(\frac{\ln x}{x}\right)^{n+1}}{x - \ln x}\,dx$.

**c)** $1 \leq g(x) \leq \dfrac{e}{e - 1}$ et $0 \leq \left(\dfrac{\ln x}{x}\right)^{n+1} \leq \dfrac{1}{e^{n+1}} \Rightarrow 0 \leq g(x)\left(\dfrac{\ln x}{x}\right)^{n+1} \leq \dfrac{1}{(e - 1)e^n}$

$\Rightarrow 0 \leq \displaystyle\int_1^e g(x)\left(\dfrac{\ln x}{x}\right)^{n+1} dx \leq \dfrac{1}{(e - 1)e^n}\int_1^e dx \iff 0 \leq I - S_n \leq \dfrac{1}{e^n} \leq \dfrac{1}{e^{n-1}}$ ; $\lim\limits_{n \to +\infty} \dfrac{1}{e^{n-1}} = 0 \Rightarrow \lim\limits_{n \to +\infty} S_n = I$.

**d)** $I - S_n \geq 0 \iff I \geq S_n \iff S_n \leq I \quad (1)$

Or $I - S_n \leq \dfrac{1}{e^n} \leq \dfrac{1}{e^{n-1}} \iff I \leq S_n + \dfrac{1}{e^{n-1}} \quad (2)$

De (1) et (2) on a : $S_n \leq I \leq S_n + \dfrac{1}{e^{n-1}}$.

**e)** $S_n$ est une valeur approchée de $I$ à $10^{-2}$ près dès que $\dfrac{1}{e^{n-1}} \leq 10^{-2} \iff e^{n-1} \geq 100 \iff n - 1 \geq \ln 10^2 \iff n \geq 1 + 2\ln 10$ ($\approx 5{,}6$).

Donc à partir de $n = E(1 + 2\ln 10) + 1 = 6$.
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 126-128). Coquilles du corrigé corrigées : en A.1.c) et A.2.a) la ligne des valeurs des tableaux est titrée f′ au lieu de f ; "
           "en B.1.b) la conclusion « g est continue sur ]0 ; +∞[ » devient [0 ; +∞[ (c'est ce que la question demande et ce que le calcul en 0 vient de montrer). "
           "Compléments : en A.3.c) la remarque sur C₂ (M₂ symétrique de M₀ par rapport à M₁) et en B.6.e) la valeur n = 6 ; "
           "l'énoncé de 6.c) (borne 1/e^(n−1)) est celui relu sur le sujet."),
   checks=[
    "lim(x - log(x), 0, oo) and lim((x - log(x))/x, oo, 1) and lim(-log(x), oo, -oo)",
    "same(diff(x - 5*log(x), x), (x - 5)/x) and close(5 - 5*log(5), 5*(1 - log(5)))",
    "same((x - 4*log(x)) - (x - 3*log(x)), -log(x))",
    "same(diff(x - 3*log(x), x).subs(x, E)*(x - E) + (E - 3), (E - 3)/E*x)",
    "same((x - 7*log(x)) - x, 7*((x - log(x)) - x))",
    "same(diff(x/(x - log(x)), x), (1 - log(x))/(x - log(x))**2) and close(E/(E - log(E)), E/(E - 1))",
    "lim(x/(x - log(x)), oo, 1) and lim(1/(x - log(x)), 0, 0)",
    "integ(1, 1, E, E - 1) and integ(log(x)/x, 1, E, Rational(1, 2))",
    "(lambda In: all(0 <= (In - sum(Integral((log(x)/x)**k, (x, 1, E)).evalf(30) for k in range(m + 1))) <= exp(-m) for m in [0, 1, 3, 6]))(Integral(x/(x - log(x)), (x, 1, E)).evalf(30))",
    "floor(1 + 2*log(10)) + 1 == 6 and exp(5) >= 100 and exp(4) < 100",
])

_add("bac-c-2006-sn-math-ex1", CON, r"""
Illustration des données et réponses à certaines questions : la parabole $(P)$, les droites $(D) : y = 4$, $(\Delta) : y = 2$ et $(D') : y = -\dfrac{1}{2}$, le cercle de diamètre $[AB]$ et l'ellipse $(E)$ (figure du corrigé non reproduite).

**1. a)** Soit $H'$ le projeté orthogonal de $M$ sur $(D)$ :

- $M \in (P) \iff MF = MH'$ ;
- $MH' = MH + HH' = MH + 2$ (les points $M$, $H$ et $H'$ sont alignés, $M$ étant d'ordonnée inférieure à $2$) $\iff MF = MH + 2$, c'est-à-dire $MF - MH = 2$.

**b)** Le cercle de diamètre $[AB]$ a pour rayon $r = 2$. Le cercle de centre $M$ passant par $H$ a pour rayon $r' = MH$.

$M$ est le centre du cercle $\mathscr{C}_{(M ; r')}$ et $F$ est le centre du cercle de diamètre $[AB]$.

On a : $MF = MH + 2 \iff MF = r' + r \Rightarrow \mathscr{C}_{(M ; r')}$ et $\mathscr{C}_{[AB]}$ sont tangents (extérieurement).

**2. a)** L'équation de $(P)$ :

$$MF = MH' \iff MF^2 = MH'^2 \iff (0 - x)^2 + (2 - y)^2 = (x - x)^2 + (4 - y)^2 \iff x^2 + 4 - 4y + y^2 = 16 - 8y + y^2 \iff x^2 = 12 - 4y$$

$\iff x^2 = 4(3 - y) = -4(y - 3)$.

**b)** $(D_m) : y = mx + 2$ ; $(D_m) \cap (P) = \{S ; T\}$ où $(P) : y = \dfrac{12 - x^2}{4}$ ; $\Rightarrow \dfrac{12 - x^2}{4} = mx + 2 \iff x^2 + 4mx - 4 = 0$.

$\Delta' = 4m^2 + 4 > 0$ :

$$x_1 = -2m + 2\sqrt{m^2 + 1}\ ;\quad x_2 = -2m - 2\sqrt{m^2 + 1}$$

$\Rightarrow y_1 = -2m^2 + 2m\sqrt{m^2 + 1} + 2$ ; $\quad y_2 = -2m^2 - 2m\sqrt{m^2 + 1} + 2$ ;

$I = [S * T] \Rightarrow I(-2m ; -2m^2 + 2)$.

On pose : $\begin{cases} x = -2m \\ y = -2m^2 + 2 \end{cases} \Rightarrow y = -2\left(\dfrac{x}{2}\right)^2 + 2 \iff y = -\dfrac{1}{2}x^2 + 2$.

Donc $I$ appartient à une parabole $(P')$ d'équation $y = -\dfrac{1}{2}x^2 + 2$ dans le repère $(O ; \vec{\imath}, \vec{\jmath})$.

**3.** $(E)$ : foyer $F(0 ; 2)$, $e = \dfrac{1}{3}$, directrice $(D) : y = 4$.

**a)** Si $M \in (P) \cap (E)$ : $\begin{cases} MF = MH' \\ MF = \dfrac{1}{3}MH' \end{cases} \Rightarrow MH' = \dfrac{1}{3}MH' \iff \dfrac{2}{3}MH' = 0 \iff MH' = 0$ (impossible, car $M \notin (D)$).

Donc $(P)$ et $(E)$ n'ont pas de points communs.

**b)** Équation de $(E)$ dans le repère $(O ; \vec{\imath}, \vec{\jmath})$ :

$$M \in (E) \iff MF = \dfrac{1}{3}MH' \iff MF^2 = \dfrac{1}{9}MH'^2 \iff x^2 + (2 - y)^2 = \dfrac{1}{9}(y - 4)^2 = \dfrac{1}{9}(y^2 - 8y + 16)$$

$\iff 9x^2 + 36 - 36y + 9y^2 = y^2 - 8y + 16 \iff 9x^2 + 8\left(y^2 - \dfrac{7}{2}y\right) + 20 = 0 \iff 9x^2 + 8\left(y - \dfrac{7}{4}\right)^2 - \dfrac{9}{2} = 0$

$$\iff 2x^2 + \dfrac{16}{9}\left(y - \dfrac{7}{4}\right)^2 = 1 \iff \dfrac{x^2}{\left(\frac{1}{\sqrt{2}}\right)^2} + \dfrac{\left(y - \frac{7}{4}\right)^2}{\left(\frac{3}{4}\right)^2} = 1.$$

**c)** Détermination des éléments de $(E)$ :

- $x = 0 \Rightarrow \left(y - \dfrac{7}{4}\right)^2 = \dfrac{9}{16} \iff y = \dfrac{5}{2}$ ou $y = 1$ $\Rightarrow$ les sommets de l'axe focal sont $B_1\left(0 ; \dfrac{5}{2}\right)$ et $B_2(0 ; 1)$ ;
- $y = \dfrac{7}{4} \Rightarrow x^2 = \dfrac{1}{2} \iff x = \dfrac{1}{\sqrt{2}}$ ou $x = -\dfrac{1}{\sqrt{2}}$ $\Rightarrow$ les sommets du petit axe sont $A_1\left(\dfrac{1}{\sqrt{2}} ; \dfrac{7}{4}\right)$ et $A_2\left(-\dfrac{1}{\sqrt{2}} ; \dfrac{7}{4}\right)$.

Le centre de $(E)$ est le point $O' = [B_1 * B_2] \Rightarrow O'\left(0 ; \dfrac{7}{4}\right)$ ;

- le $2^{\text{e}}$ foyer $F'$ est le symétrique de $F$ par rapport à $O'$ : $\dfrac{x_{F'} + 0}{2} = 0 \Rightarrow x_{F'} = 0$ et $\dfrac{y_{F'} + 2}{2} = \dfrac{7}{4} \iff y_{F'} = \dfrac{3}{2} \Rightarrow F'\left(0 ; \dfrac{3}{2}\right)$ ;
- la $2^{\text{e}}$ directrice : $(D') = S_{O'}\big((D)\big) \Rightarrow (D') : y = -\dfrac{1}{2}$.

**d)** Tracé de $F'$, $(D')$ et $(E)$ : voir la figure.
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 129-130). Coquilles du corrigé corrigées : en 1.a) il appelle H le projeté de M sur (D) (c'est H′, H étant sur Δ) ; "
           "en 2.b) il écrit x₁ = (−4m + √(m² + 1))/4 au lieu de (−4m + 4√(m² + 1))/2 = −2m + 2√(m² + 1) (le résultat qu'il donne ensuite est juste) ; "
           "en 3.b) il écrit 9x² + 8(y − 7y/4)² au lieu de 9x² + 8(y − 7/4)². La figure du corrigé étiquette D′ « y = 0,5 », le texte donne y = −1/2 (juste)."),
   checks=[
    "same(x**2 + ((12 - x**2)/4 - 2)**2, ((12 - x**2)/4 - 4)**2)",
    "same((-2*x + 2*sqrt(x**2 + 1))**2 + 4*x*(-2*x + 2*sqrt(x**2 + 1)) - 4, 0) and same((-2*x - 2*sqrt(x**2 + 1))**2 + 4*x*(-2*x - 2*sqrt(x**2 + 1)) - 4, 0)",
    "same(x*(-2*x) + 2, -(-2*x)**2/2 + 2)",
    "simplify(9*x**2 + 9*(t - 2)**2 - (t - 4)**2 - (9*x**2 + 8*(t - Rational(7, 4))**2 - Rational(9, 2))) == 0",
    "close(Rational(9, 16) - Rational(1, 2), Rational(1, 16)) and close(Rational(7, 4) - Rational(1, 4), Rational(3, 2)) and close(Rational(7, 4) - Rational(9, 16)/Rational(1, 4), -Rational(1, 2)) and close(Rational(7, 4) + Rational(9, 16)/Rational(1, 4), 4)",
])

_add("bac-c-2006-sn-math-ex2", SIM, r"""
**1.** $f$ : $D \mapsto A$, $J \mapsto I$ ; $AI = DJ = \dfrac{1}{2}AB$.

Il existe un antidéplacement unique $f$ qui transforme $D$ en $A$ et $J$ en $I$.

$S_{(DB)} \circ t_{\overrightarrow{JK}}$ est un antidéplacement qui vérifie : $S_{(DB)} \circ t_{\overrightarrow{JK}}(D) = S_{(DB)}(C) = A$ ; $S_{(DB)} \circ t_{\overrightarrow{JK}}(J) = S_{(DB)}(K) = I$ $\Rightarrow f = S_{(DB)} \circ t_{\overrightarrow{JK}}$.

**2. a)** $t_{\overrightarrow{JK}} = t_{\overrightarrow{JI} + \overrightarrow{IK}}$ ; $t_{\overrightarrow{JI}} \circ t_{\overrightarrow{IK}} = t_{\overrightarrow{JK}} = t_{\overrightarrow{IK}} \circ t_{\overrightarrow{JI}}$, et $t_{\overrightarrow{IK}} = S_{(DB)} \circ S_{(JI)}$ (les droites $(JI)$ et $(DB)$ sont parallèles et $\overrightarrow{IK}$ est le double du vecteur qui envoie $(JI)$ sur $(DB)$) $\Rightarrow$

$$f = S_{(DB)} \circ t_{\overrightarrow{IK}} \circ t_{\overrightarrow{JI}} = S_{(DB)} \circ \big(S_{(DB)} \circ S_{(JI)}\big) \circ t_{\overrightarrow{JI}} \iff f = S_{(JI)} \circ t_{\overrightarrow{JI}}.$$

Donc $f$ est une symétrie glissante de vecteur $\overrightarrow{JI}$ et d'axe $(JI)$.

**b)** L'écriture complexe de $f$ est de la forme : $z' = a\bar{z} + b$ ; $a, b \in \mathbb{C}$ et $|a| = 1$.

$z_A = 0$ ; $z_D = 2i$ ; $z_I = 1$ ; $z_J = i$ $\Rightarrow \begin{cases} 0 = -2ia + b \\ 1 = -ia + b \end{cases} \Rightarrow \begin{cases} a = -i \\ b = 2 \end{cases} \Rightarrow z' = -i\bar{z} + 2$.

$f \circ f(M) = M''$ ; $f(M) = M'$ ;

$f \circ f$ : $z'' = -i\overline{z'} + 2 = -i\,\overline{(-i\bar{z} + 2)} + 2 = -i(iz + 2) + 2 = z - 2i + 2$ $\Rightarrow f \circ f$ est une translation de vecteur d'affixe $2 - 2i$ $\Rightarrow f \circ f = t_{2\vec{u}}$, avec $\vec{u}$ d'affixe $1 - i$ : c'est le vecteur de la symétrie glissante.

Son axe $\Delta$ contient les milieux des segments $[Mf(M)]$ : $N \in \Delta \Rightarrow z_N = \dfrac{z' + z}{2}$ ; $z = 0 \Rightarrow z_N = 1 \iff N(1 ; 0) \in \Delta$ ; $\vec{u}\begin{pmatrix} 1 \\ -1 \end{pmatrix}$ est un vecteur directeur de $\Delta$ ;

donc $\Delta$ a pour équation $y = -x + b$ ; $N(1 ; 0) \in \Delta \Rightarrow 0 = -1 + b \iff b = 1 \iff \Delta : y = -x + 1$ (c'est la droite $(JI)$).

**3.** $f(A) = S_{(DB)} \circ t_{\overrightarrow{JK}}(A) = S_{(DB)}(B) = B$.

**4.** $g = S_{(AI)} \circ f$ ; $g$ est la composée de deux antidéplacements, donc $g$ est un déplacement.

$g = S_{(AI)} \circ S_{(DB)} \circ t_{\overrightarrow{JK}} = r_{\left(B ; \frac{\pi}{2}\right)} \circ t_{\overrightarrow{JK}} \Rightarrow g$ est une rotation d'angle $\dfrac{\pi}{2}$. Or $g(O) = S_{(AI)}\big(f(O)\big) = S_{(AI)}(O') = O$, où $O' = f(O)$ a pour affixe $-i(1 - i) + 2 = 1 - i$ $\Rightarrow g = r_{\left(O ; \frac{\pi}{2}\right)}$.

**5. a)** $S$ : $D \mapsto O$, $C \mapsto I$ $\Rightarrow k = \dfrac{OI}{DC} = \dfrac{1}{2}$ et $\theta = (\overrightarrow{DC}, \overrightarrow{OI}) = (\overrightarrow{DC}, \overrightarrow{DJ}) = -\dfrac{\pi}{2}\ [2\pi]$.

**b)** $S\big((BC)\big)$ est la droite perpendiculaire à $(BC)$ passant par $S(C) = I$. Donc $S\big((BC)\big) = (AB)$ ; puis $S\big((DB)\big)$ est la perpendiculaire à $(DB)$ passant par $S(D) = O$, donc $S\big((DB)\big) = (AC)$ ;

$B = (DB) \cap (BC) \Rightarrow S(B) = (AC) \cap (AB) \iff S(B) = A$.

**c)** $S\big((AB)\big)$ est la perpendiculaire à $(AB)$ passant par $S(B) = A$, c'est-à-dire $(AD)$ ; $S\big((AD)\big)$ est la perpendiculaire à $(AD)$ passant par $S(D) = O$, c'est-à-dire $(JK)$. $A = (AB) \cap (AD) \Rightarrow S(A) = (AD) \cap (JK) = J$.

**d)** $S$ : $\Omega \mapsto \Omega$, $D \mapsto O$, $C \mapsto I$, $A \mapsto J$, $B \mapsto A$ ;

$(\overrightarrow{\Omega C}, \overrightarrow{\Omega I}) = -\dfrac{\pi}{2} = (\overrightarrow{BC}, \overrightarrow{BI})\ [\pi] \Rightarrow \Omega$, $I$, $C$ et $B$ sont cocycliques.

**6. a)** $S \circ S = S''\left(\Omega ; \pi ; \dfrac{1}{4}\right) \iff S \circ S = h_{\left(\Omega ; -\frac{1}{4}\right)}$.

**b)** $S \circ S(B) = S\big[S(B)\big] = S(A) = J \iff h(B) = J \Rightarrow \overrightarrow{\Omega J} = -\dfrac{1}{4}\overrightarrow{\Omega B} \iff 4\overrightarrow{\Omega J} + \overrightarrow{\Omega B} = \vec{0} \iff \Omega = \operatorname{bar}\{(B ; 1) ; (J ; 4)\}$.

**7.** $S'$ : $B \mapsto B$, $C \mapsto E$ $\Rightarrow k' = \dfrac{BE}{BC} = 2$ et $\theta' = (\overrightarrow{BC}, \overrightarrow{BE}) = \dfrac{\pi}{2}\ [2\pi]$ ;

$S \circ S'$ a pour rapport $\dfrac{1}{2} \times 2 = 1$ et pour angle $-\dfrac{\pi}{2} + \dfrac{\pi}{2} = 0$ $\Rightarrow S \circ S'$ est une translation ; $S \circ S'(B) = S(B) = A \Rightarrow S \circ S' = t_{\overrightarrow{BA}}$.

$\left.\begin{aligned} S \circ S'(C) &= S\big(S'(C)\big) = S(E) \\ S \circ S'(C) &= t_{\overrightarrow{BA}}(C) = D \end{aligned}\right\} \Rightarrow S(E) = D \Rightarrow (\overrightarrow{\Omega E}, \overrightarrow{\Omega D}) = -\dfrac{\pi}{2}\ [2\pi]$ et $\Omega D = \dfrac{1}{2}\Omega E$,

c'est-à-dire $\Omega E = 2\Omega D$ et $(\Omega E) \perp (\Omega D)$.
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 130). Erreurs du corrigé corrigées : en 6.b) il conclut Ω = bar{(B ; 1) ; (I ; 4)} au lieu de (J ; 4) (son calcul porte sur J) ; "
           "en 7) il écrit (ΩE, ΩD) = π/2 et ΩD = 2ΩE, alors que S(E) = D donne (ΩE, ΩD) = −π/2 (angle de S) et ΩD = ΩE/2 ; "
           "en 5.c) il justifie S(A) = J par « A = (AC) ∩ (DA) », remplacé par A = (AB) ∩ (AD). "
           "Compléments : en 2.a) la décomposition t(IK) = S(DB)∘S(JI) que le corrigé utilise sans la dire, en 2.b) le lien axe = (JI), en 4) le calcul de g(O) = O, en 7) le rapport et l'angle de S∘S′. "
           "Contrôlé dans le repère (A ; AI, AJ) : f(z) = −i z̄ + 2, S(z) = −(i/2)z + i, Ω = (2 + 4i)/5, E = −2."),
   checks=[
    "(lambda f: close(f(2*I), 0) and close(f(I), 1) and close(f(0), 2) and close(f(f(Rational(3, 7) + 2*I)), Rational(3, 7) + 2*I + 2 - 2*I))(lambda z: -I*conjugate(z) + 2)",
    "(lambda f: close(conjugate(f(Rational(5, 3) - I/4)), I*(Rational(5, 3) - I/4) + 2) and close(conjugate(f(1 + I)), 1 + I))(lambda z: -I*conjugate(z) + 2)",
    "(lambda S: close(S(2*I), 1 + I) and close(S(2 + 2*I), 1) and close(S(2), 0) and close(S(0), I) and close(S((2 + 4*I)/5), (2 + 4*I)/5))(lambda z: -I*z/2 + I)",
    "close((1*2 + 4*I)/(1 + 4), (2 + 4*I)/5) and close(((2 + 4*I)/5 - I)/(2 - (2 + 4*I)/5), -Rational(1, 4)*(-1))",
    "close(re(((2 + 2*I) - (2 + 4*I)/5)*conjugate(1 - (2 + 4*I)/5)), 0) and close(re((2 + 2*I - 2)*conjugate(1 - 2)), 0)",
    "(lambda S: close(S(-2), 2*I) and close(((2*I) - (2 + 4*I)/5)/((-2) - (2 + 4*I)/5), -I/2))(lambda z: -I*z/2 + I)",
])

_add("bac-c-2006-sn-math-ex3", FN, r"""
**Partie A**

$f(x) = \begin{cases} \dfrac{e^x}{e^{2x} + 1} & ;\ x \geq 0 \\ \dfrac{-\ln(1 - x)}{2x} & ;\ x < 0 \end{cases}$

**1.** Continuité de $f$ en $0$ :

$\lim\limits_{x \to 0^+} f(x) = \dfrac{1}{2} = f(0)$ ; $\quad \lim\limits_{x \to 0^-} f(x) = \lim\limits_{x \to 0^-} \dfrac{1}{2} \cdot \dfrac{\ln(1 - x)}{-x} = \dfrac{1}{2} = f(0) \Rightarrow f$ est continue en $0$.

**2.** $f$ est le rapport de fonctions dérivables sur $]-\infty ; 0[$ et $[0 ; +\infty[$ (dénominateurs non nuls), alors $f$ est dérivable sur $]-\infty ; 0[$ et sur $[0 ; +\infty[$.

$$\lim_{x \to 0^+} \dfrac{f(x) - f(0)}{x} = \lim_{x \to 0^+} \dfrac{\frac{e^x}{e^{2x} + 1} - \frac{1}{2}}{x} = \lim_{x \to 0^+} \dfrac{2e^x - e^{2x} - 1}{2x(e^{2x} + 1)}$$

$$\lim_{x \to 0^+} \dfrac{f(x) - f(0)}{x} = \lim_{x \to 0^+} \left[\dfrac{e^x - 1}{x} \cdot \dfrac{1}{2(e^{2x} + 1)} + \dfrac{e^x}{2(e^{2x} + 1)} \cdot \dfrac{1 - e^x}{x}\right] = \dfrac{1}{4} - \dfrac{1}{4} = 0 = f'_d(0).$$

**3.** $h < 0$ ; $u(x) = \left(\dfrac{\ln(1 - h) + h}{h^2}\right)x^2 - \ln(1 - x) - x$, $x \in ]-\infty ; 0]$.

**a)** $u(h) = 0$ ; $u(0) = 0$ ; $u$ est continue sur $[h ; 0]$ et dérivable sur $]h ; 0[$, alors il existe $c \in ]h ; 0[$ tel que : $u'(c) = 0$.

$u'(x) = 2\left(\dfrac{\ln(1 - h) + h}{h^2}\right)x + \dfrac{1}{1 - x} - 1$ ;

$u'(c) = 0 \Rightarrow 2\left(\dfrac{\ln(1 - h) + h}{h^2}\right)c = 1 - \dfrac{1}{1 - c} = \dfrac{-c}{1 - c} \Rightarrow \dfrac{\ln(1 - h) + h}{h^2} = \dfrac{1}{2(c - 1)}$ (car $c \neq 0$).

**b)** $h \to 0^- \Rightarrow c \to 0^-$ ; $\lim\limits_{h \to 0^-} \dfrac{\ln(1 - h) + h}{h^2} = \lim\limits_{c \to 0^-} \dfrac{1}{2(c - 1)} = -\dfrac{1}{2}$.

**c)** $\lim\limits_{x \to 0^-} \dfrac{f(x) - f(0)}{x} = \lim\limits_{x \to 0^-} \left(\dfrac{-\ln(1 - x)}{2x^2} - \dfrac{1}{2x}\right) = \lim\limits_{x \to 0^-} \dfrac{-\ln(1 - x) - x}{2x^2} = \lim\limits_{x \to 0^-} -\dfrac{1}{2}\left(\dfrac{\ln(1 - x) + x}{x^2}\right) = \dfrac{1}{4}$

$\Rightarrow f$ est dérivable à gauche en $0$ et $f'_g(0) = \dfrac{1}{4}$.

**d)** $f'_d(0) = 0$ et $f'_g(0) = \dfrac{1}{4} \Rightarrow f'_d(0) \neq f'_g(0) \Rightarrow f$ n'est pas dérivable en $0$.

**4. a)** $x > 0$ : $f'(x) = \dfrac{-e^{3x} + e^x}{(e^{2x} + 1)^2} = \dfrac{e^x(1 - e^{2x})}{(e^{2x} + 1)^2} < 0$, $\forall x \in ]0 ; +\infty[$ $\Rightarrow f$ est décroissante sur $[0 ; +\infty[$.

**b)** $x < 0$ : $f'(x) = \dfrac{\frac{2x}{1 - x} + 2\ln(1 - x)}{4x^2}$ ;

$$f'(x) = \dfrac{1}{2x(1 - x)} + \dfrac{\ln(1 - x)}{2x^2} = \dfrac{x + (1 - x)\ln(1 - x)}{2x^2(1 - x)}.$$

**c)** $x \leq 0$ ; $v(x) = x + (1 - x)\ln(1 - x)$ ; $v'(x) = 1 - \ln(1 - x) - 1 = -\ln(1 - x) < 0$, $\forall x < 0$ ; $v(0) = 0$ ; $\lim\limits_{x \to -\infty} v(x) = +\infty$.

Tableau de variations :

| $x$ | $-\infty$ | | $0$ |
|---|---|---|---|
| $v'(x)$ | | $-$ | |
| $v(x)$ | $+\infty$ | $\searrow$ | $0$ |

Le signe de $f'(x)$ lorsque $x < 0$ : d'après le tableau de variations de $v$ on a, $\forall x < 0$, $v(x) > 0$ et donc, $\forall x < 0$, $f'(x) = \dfrac{v(x)}{2x^2(1 - x)} > 0$.

**d)** Tableau de variations :

| $x$ | $-\infty$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | ‖ | $-$ | |
| $f(x)$ | $0$ | $\nearrow$ | $\dfrac{1}{2}$ | $\searrow$ | $0$ |

- $\lim\limits_{x \to -\infty} f(x) = \lim\limits_{x \to -\infty} \dfrac{-\ln(1 - x)}{1 - x} \times \dfrac{1 - x}{2x} = 0$ ;
- $\lim\limits_{x \to +\infty} f(x) = \lim\limits_{x \to +\infty} \dfrac{e^x}{e^{2x} + 1} = \lim\limits_{x \to +\infty} \dfrac{1}{e^x} = 0$.

**5.** Représentation graphique : $(C_f)$ admet l'axe des abscisses pour asymptote en $-\infty$ et en $+\infty$, un point anguleux en $\left(0 ; \dfrac{1}{2}\right)$ (demi-tangente horizontale à droite, de coefficient directeur $\dfrac{1}{4}$ à gauche) (figure du corrigé non reproduite).

**Partie B**

**1.** $f$ est continue sur $[0 ; +\infty[$, donc $f$ admet des primitives sur $[0 ; +\infty[$.

**2.** $x \in \left[\dfrac{\pi}{4} ; \dfrac{\pi}{2}\right[$ ; $G(x) = \displaystyle\int_0^{\ln(\tan x)} f(t)\,dt$.

**a)** $G\left(\dfrac{\pi}{4}\right) = \displaystyle\int_0^0 f(t)\,dt = 0$.

- $G'(x) = \big(\ln(\tan x)\big)' f\big(\ln(\tan x)\big) = \dfrac{1 + \tan^2 x}{\tan x} \times \dfrac{\tan x}{1 + \tan^2 x} = 1$.

**b)** $G(x) = x + c$ et $G\left(\dfrac{\pi}{4}\right) = 0 \Rightarrow c = -\dfrac{\pi}{4} \Rightarrow G(x) = x - \dfrac{\pi}{4}$, $\forall x \in I = \left[\dfrac{\pi}{4} ; \dfrac{\pi}{2}\right[$.

**c)** On pose $w(x) = \ln(\tan x)$, $x \in \left[\dfrac{\pi}{4} ; \dfrac{\pi}{2}\right[$ ; $w'(x) = \dfrac{1 + \tan^2 x}{\tan x} > 0$, $\forall x \in I$.

| $x$ | $\dfrac{\pi}{4}$ | | $\dfrac{\pi}{2}$ |
|---|---|---|---|
| $w'(x)$ | | $+$ | |
| $w(x)$ | $0$ | $\nearrow$ | $+\infty$ |

$w$ réalise une bijection de $I$ sur $[0 ; +\infty[$, donc pour tout $\beta \in \mathbb{R}_+$, il existe $\alpha \in I$ ($\alpha$ unique) tel que $\beta = w(\alpha) \iff \beta = \ln(\tan\alpha)$.

**d)** $A(\beta) = \displaystyle\int_0^\beta f(x)\,dx = G(\alpha) = \left(\alpha - \dfrac{\pi}{4}\right) \times 4\ \text{cm}^2$.

$\lim\limits_{\beta \to +\infty} A(\beta) = \lim\limits_{\alpha \to \frac{\pi}{2}} \left(\alpha - \dfrac{\pi}{4}\right) \times 4\ \text{cm}^2 = \pi\ \text{cm}^2$.

**Partie C**

$g$ est la restriction de $f$ sur $[0 ; +\infty[$.

**1. a)** $g$ est continue et strictement décroissante sur $[0 ; +\infty[$ (voir tableau de variations de $f$) $\Rightarrow g$ est une bijection de $[0 ; +\infty[$ sur $J = \left]0 ; \dfrac{1}{2}\right]$.

**b)** $C_{g^{-1}}$ est l'image de $C_g$ par la symétrie orthogonale d'axe la droite $\Delta$ d'équation $y = x$ (voir figure).

**c)** Détermination de $g^{-1}(x)$ : $g(x) = y \iff \dfrac{e^x}{e^{2x} + 1} = y \iff ye^{2x} + y = e^x \iff ye^{2x} - e^x + y = 0$ ; soit $X = e^x$ :

$\iff yX^2 - X + y = 0 \Rightarrow \Delta = 1 - 4y^2 \Rightarrow X_1 = \dfrac{1 - \sqrt{1 - 4y^2}}{2y}$ ; $X_2 = \dfrac{1 + \sqrt{1 - 4y^2}}{2y}$.

On a $0 \leq 1 - 4y^2 < 1$ et $X_1X_2 = 1$, alors $X_1 \leq 1 \leq X_2$ ; or $x \geq 0 \iff X = e^x \geq 1$ : on retient $X_2$, d'où $x = \ln\left(\dfrac{1 + \sqrt{1 - 4y^2}}{2y}\right) \geq 0$, donc

$$g^{-1}(x) = \ln\left(\dfrac{1 + \sqrt{1 - 4x^2}}{2x}\right),\ \forall x \in \left]0 ; \dfrac{1}{2}\right].$$

**2.** $h_n(x) = \displaystyle\int_1^{f(x)} t(\ln t)^n\,dt$ ;

**a)** $h_1(x) = \displaystyle\int_1^{f(x)} t\ln t\,dt$ ; on pose : $\begin{cases} u'(t) = t \\ v(t) = \ln t \end{cases} \Rightarrow \begin{cases} u(t) = \dfrac{t^2}{2} \\ v'(t) = \dfrac{1}{t} \end{cases} \Rightarrow$

$$h_1(x) = \left[\dfrac{1}{2}t^2\ln t\right]_1^{f(x)} - \int_1^{f(x)} \dfrac{1}{2}t\,dt = \left[\dfrac{1}{2}t^2\ln t\right]_1^{f(x)} - \left[\dfrac{1}{4}t^2\right]_1^{f(x)}$$

$\Rightarrow h_1(x) = \dfrac{1}{2}\big(f(x)\big)^2\ln\big(f(x)\big) - \dfrac{\big(f(x)\big)^2}{4} + \dfrac{1}{4} \Rightarrow \lim\limits_{x \to -\infty} h_1(x) = \dfrac{1}{4}$ (car $\lim\limits_{x \to -\infty} f(x) = 0^+$ et $\lim\limits_{X \to 0^+} X^2\ln X = 0$).

**b)** $n \geq 1$ ; en utilisant une intégration par parties : $h_{n+1}(x) = \displaystyle\int_1^{f(x)} t(\ln t)^{n+1}\,dt$ ; on pose :

$\begin{cases} u'(t) = t \\ v(t) = (\ln t)^{n+1} \end{cases} \Rightarrow \begin{cases} u(t) = \dfrac{t^2}{2} \\ v'(t) = (n + 1)\dfrac{(\ln t)^n}{t} \end{cases}$

$$h_{n+1}(x) = \left[\dfrac{1}{2}t^2(\ln t)^{n+1}\right]_1^{f(x)} - \int_1^{f(x)} \dfrac{1}{2}t^2(n + 1)\dfrac{(\ln t)^n}{t}\,dt = \dfrac{1}{2}f^2(x)\big(\ln f(x)\big)^{n+1} - \dfrac{n + 1}{2}\int_1^{f(x)} t(\ln t)^n\,dt$$

$\iff h_{n+1}(x) = \dfrac{1}{2}f^2(x)\big(\ln f(x)\big)^{n+1} - \dfrac{n + 1}{2}h_n(x)$.

$k_n(x) = \displaystyle\int_1^{f(x)} t^n\ln t\,dt$ ; on pose : $\begin{cases} u'(t) = t^n \\ v(t) = \ln t \end{cases} \Rightarrow \begin{cases} u(t) = \dfrac{t^{n+1}}{n + 1} \\ v'(t) = \dfrac{1}{t} \end{cases} \Rightarrow$

$$k_n(x) = \left[\dfrac{t^{n+1}}{n + 1}\ln t\right]_1^{f(x)} - \int_1^{f(x)} \dfrac{t^n}{n + 1}\,dt \iff k_n(x) = \dfrac{1}{n + 1}\big[f(x)\big]^{n+1}\ln\big(f(x)\big) - \dfrac{1}{n + 1}\left[\dfrac{t^{n+1}}{n + 1}\right]_1^{f(x)}$$

$\iff k_n(x) = \dfrac{1}{n + 1}\big[f(x)\big]^{n+1}\ln\big(f(x)\big) - \dfrac{1}{(n + 1)^2}\Big(\big[f(x)\big]^{n+1} - 1\Big)$.

**c)** On démontre par récurrence que $h_n$ converge en $-\infty$ vers une limite non nulle $L_n$.

On a : $\lim\limits_{x \to -\infty} h_1(x) = \dfrac{1}{4} \neq 0$.

On suppose que $\lim\limits_{x \to -\infty} h_n(x) = L_n \neq 0$ ; alors, comme $\lim\limits_{x \to -\infty} f^2(x)\big(\ln f(x)\big)^{n+1} = 0$, $\lim\limits_{x \to -\infty} h_{n+1}(x) = -\dfrac{n + 1}{2}L_n \neq 0$.

Conclusion : $h_n$ admet une limite finie $L_n \neq 0$.

Démontrons que $L_n = (-1)^{n+1}\dfrac{n!}{2^{n+1}}$ ; on a : $L_{n+1} = -\dfrac{n + 1}{2}L_n \Rightarrow$

$$L_2 = -\dfrac{2}{2}L_1,\quad L_3 = -\dfrac{3}{2}L_2,\quad \ldots,\quad L_{n-1} = -\dfrac{n - 1}{2}L_{n-2},\quad L_n = -\dfrac{n}{2}L_{n-1}$$

En multipliant membre à membre : $L_n = (-1)^{n-1}\dfrac{n!}{2^{n-1}}L_1 = (-1)^{n+1}\dfrac{n!}{2^{n+1}}$, car $L_1 = \dfrac{1}{4}$.

**d)** Comme $\lim\limits_{x \to -\infty} \big[f(x)\big]^{n+1}\ln\big(f(x)\big) = 0$ et $\lim\limits_{x \to -\infty} \big[f(x)\big]^{n+1} = 0$ : $\lim\limits_{x \to -\infty} k_n(x) = \dfrac{1}{(n + 1)^2}$.

**Partie D**

$t \in \left]0 ; \dfrac{\pi}{2}\right]$ ; $\Phi(t) = \dfrac{\frac{t^2}{\pi} - t}{\sin t}$ ; $\Phi(0) = -1$.

**1.** $\Phi'$ est continue sur l'intervalle fermé $\left[0 ; \dfrac{\pi}{2}\right]$, alors $\Phi'$ est bornée, d'où il existe un réel $M$ tel que : $|\Phi'(t)| \leq M$, $\forall t \in \left[0 ; \dfrac{\pi}{2}\right]$.

**2.** $I_n = \displaystyle\int_0^{\frac{\pi}{2}} \Phi(t)\sin\big((2n + 1)t\big)\,dt$.

**a)** On pose : $\begin{cases} u'(t) = \sin\big((2n + 1)t\big) \\ v(t) = \Phi(t) \end{cases} \Rightarrow \begin{cases} u(t) = \dfrac{-1}{2n + 1}\cos\big((2n + 1)t\big) \\ v'(t) = \Phi'(t) \end{cases}$

$$I_n = \left[\dfrac{-1}{2n + 1}\cos\big((2n + 1)t\big)\Phi(t)\right]_0^{\frac{\pi}{2}} + \dfrac{1}{2n + 1}\int_0^{\frac{\pi}{2}} \Phi'(t)\cos\big((2n + 1)t\big)\,dt$$

$\Rightarrow I_n = \dfrac{-1}{2n + 1} + \dfrac{1}{2n + 1}\displaystyle\int_0^{\frac{\pi}{2}} \Phi'(t)\cos\big((2n + 1)t\big)\,dt$ (car $\cos\left((2n + 1)\dfrac{\pi}{2}\right) = 0$ et $\Phi(0) = -1$).

**b)** $|I_n| \leq \dfrac{1}{2n + 1} + \dfrac{1}{2n + 1}\left|\displaystyle\int_0^{\frac{\pi}{2}} \Phi'(t)\cos\big((2n + 1)t\big)\,dt\right|$ ; $|\Phi'(t)| \leq M$ et $|\cos\big((2n + 1)t\big)| \leq 1$, d'où

$$|I_n| \leq \dfrac{1}{2n + 1} + \dfrac{1}{2n + 1}\int_0^{\frac{\pi}{2}} M\,dt \iff |I_n| \leq \dfrac{1}{2n + 1}\left[1 + \dfrac{\pi}{2}M\right].$$

$0 \leq \lim\limits_{n \to +\infty} |I_n| \leq \lim\limits_{n \to +\infty} \dfrac{1}{2n + 1}\left[1 + \dfrac{\pi}{2}M\right] = 0$ ; $\lim\limits_{n \to +\infty} |I_n| = 0 \Rightarrow \lim\limits_{n \to +\infty} I_n = 0$.

**3.** $x \in \left]0 ; \dfrac{\pi}{2}\right]$ ; $n \geq 1$.

**a)** $e^{i(2x)} \neq 1$, donc :

$$\sum_{k=1}^{n} e^{i(2kx)} = e^{i(2x)}\dfrac{1 - \left(e^{i(2x)}\right)^n}{1 - e^{i(2x)}} = \dfrac{e^{i(2x)} - e^{i2(n+1)x}}{1 - e^{i(2x)}}\ ;\quad e^{i\alpha} - e^{i\beta} = 2i\sin\left(\dfrac{\alpha - \beta}{2}\right)e^{i\frac{\alpha + \beta}{2}} \Rightarrow$$

$$\sum_{k=1}^{n} e^{i(2kx)} = \dfrac{2i\sin(-nx)e^{i(n+2)x}}{2i\sin(-x)e^{ix}} = \dfrac{\sin(nx)}{\sin x}e^{i(n+1)x}.$$

**b)** $\displaystyle\sum_{k=1}^{n} \cos(2kx) = \operatorname{Re}\left[\sum_{k=1}^{n} e^{i2kx}\right]$ ;

$$\sum_{k=1}^{n} \cos(2kx) = \dfrac{\sin(nx)}{\sin x}\cos\big((n + 1)x\big) = \dfrac{\sin\big((2n + 1)x\big) + \sin(-x)}{2\sin x}\ ;\quad \sum_{k=1}^{n} \cos(2kx) = \dfrac{\sin\big((2n + 1)x\big)}{2\sin x} - \dfrac{1}{2}.$$

**4. a)** $\displaystyle\int_0^{\frac{\pi}{2}} \left(\dfrac{t^2}{\pi} - t\right)\cos(2kt)\,dt$ ; on pose :

$\begin{cases} u(t) = \dfrac{t^2}{\pi} - t \\ v'(t) = \cos(2kt) \end{cases} \Rightarrow \begin{cases} u'(t) = \dfrac{2t}{\pi} - 1 \\ v(t) = \dfrac{1}{2k}\sin(2kt) \end{cases} \Rightarrow \displaystyle\int_0^{\frac{\pi}{2}} \left(\dfrac{t^2}{\pi} - t\right)\cos(2kt)\,dt = \left[\dfrac{1}{2k}\left(\dfrac{t^2}{\pi} - t\right)\sin(2kt)\right]_0^{\frac{\pi}{2}} - \dfrac{1}{2k}\int_0^{\frac{\pi}{2}} \left(\dfrac{2t}{\pi} - 1\right)\sin(2kt)\,dt$

On pose : $\begin{cases} u(t) = \dfrac{2t}{\pi} - 1 \\ v'(t) = \sin(2kt) \end{cases} \Rightarrow \begin{cases} u'(t) = \dfrac{2}{\pi} \\ v(t) = \dfrac{-1}{2k}\cos(2kt) \end{cases} \Rightarrow$

$$\int_0^{\frac{\pi}{2}} \left(\dfrac{t^2}{\pi} - t\right)\cos(2kt)\,dt = \left[\dfrac{1}{2k}\left(\dfrac{t^2}{\pi} - t\right)\sin(2kt)\right]_0^{\frac{\pi}{2}} - \dfrac{1}{2k}\left[\left[-\dfrac{1}{2k}\left(\dfrac{2t}{\pi} - 1\right)\cos(2kt)\right]_0^{\frac{\pi}{2}} - \int_0^{\frac{\pi}{2}} \dfrac{-1}{k\pi}\cos(2kt)\,dt\right]$$

$$\int_0^{\frac{\pi}{2}} \left(\dfrac{t^2}{\pi} - t\right)\cos(2kt)\,dt = \dfrac{1}{4k^2} - \dfrac{1}{2k^2\pi}\left[\dfrac{1}{2k}\sin(2kt)\right]_0^{\frac{\pi}{2}} = \dfrac{1}{4k^2}.$$

**b)** En sommant pour $k$ de $1$ à $n$ : $\displaystyle\int_0^{\frac{\pi}{2}} \left(\dfrac{t^2}{\pi} - t\right)\sum_{k=1}^{n} \cos(2kt)\,dt = \dfrac{1}{4}S_n \iff \int_0^{\frac{\pi}{2}} \left(\dfrac{t^2}{\pi} - t\right)\left[\dfrac{\sin\big((2n + 1)t\big)}{2\sin t} - \dfrac{1}{2}\right]dt = \dfrac{1}{4}S_n$

$$\iff \dfrac{1}{2}\int_0^{\frac{\pi}{2}} \dfrac{\frac{t^2}{\pi} - t}{\sin t}\sin\big((2n + 1)t\big)\,dt - \dfrac{1}{2}\left[\dfrac{1}{3\pi}t^3 - \dfrac{1}{2}t^2\right]_0^{\frac{\pi}{2}} = \dfrac{1}{4}S_n$$

$$\iff \dfrac{1}{2}I_n - \dfrac{1}{2} \times \left(-\dfrac{\pi^2}{12}\right) = \dfrac{1}{4}S_n \iff \dfrac{1}{2}I_n + \dfrac{\pi^2}{24} = \dfrac{1}{4}S_n \iff S_n = 2I_n + \dfrac{\pi^2}{6}.$$

Donc $\lim\limits_{n \to +\infty} S_n = \lim\limits_{n \to +\infty} \left(2I_n + \dfrac{\pi^2}{6}\right) = \dfrac{\pi^2}{6}$.
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 131-134), conforme à l'énoncé corrigé (L_n = (−1)^(n+1) n!/2^(n+1), k_n avec ln f(x)). "
           "Coquilles du corrigé corrigées : en A.3.c) il écrit −½·(ln(1 − x) + x)/(2x²) (un 2 de trop) ; en B.2.d) « ∫₀^β f = G(α) » est gardé ; en C.1.c) il note X₁ = ln(…) au lieu de x = ln X ; "
           "en C.2.b) il écrit « x ≥ 1 » pour n ≥ 1 ; en C.2.c) « on suppose lim h_n ≠ l_n » pour lim h_n = L_n ≠ 0 ; en D.3.a) le dénominateur 2i sin(x)e^{ix} devient 2i sin(−x)e^{ix} ; "
           "en D.4.b) l'étape « −½·(π² − 3π)/24 » est fausse : ∫₀^{π/2}(t²/π − t)dt = −π²/12, d'où le terme +π²/24 que le corrigé retrouve ensuite. "
           "Compléments : en A.3.a) le théorème utilisé est celui de Rolle (u(h) = u(0) = 0), la dérivabilité de u est précisée ; justifications des limites en C.2.a), c), d) ; tracé décrit en A.5."),
   checks=[
    "lim(exp(x)/(exp(2*x) + 1), 0, Rational(1, 2)) and lim(-log(1 - x)/(2*x), 0, Rational(1, 2), '-')",
    "lim((exp(x)/(exp(2*x) + 1) - Rational(1, 2))/x, 0, 0, '+') and lim((-log(1 - x)/(2*x) - Rational(1, 2))/x, 0, Rational(1, 4), '-')",
    "lim((log(1 - x) + x)/x**2, 0, -Rational(1, 2), '-')",
    "same(diff(exp(x)/(exp(2*x) + 1), x), exp(x)*(1 - exp(2*x))/(exp(2*x) + 1)**2)",
    "same(diff(-log(1 - x)/(2*x), x), (x + (1 - x)*log(1 - x))/(2*x**2*(1 - x)))",
    "same(diff(x + (1 - x)*log(1 - x), x), -log(1 - x)) and lim(x + (1 - x)*log(1 - x), -oo, oo) and lim(-log(1 - x)/(2*x), -oo, 0)",
    "integ(exp(x)/(exp(2*x) + 1), 0, log(tan(pi/3)), pi/3 - pi/4) and integ(exp(x)/(exp(2*x) + 1), 0, oo, pi/4)",
    "all(close((lambda y: exp(y)/(exp(2*y) + 1))(log((1 + sqrt(1 - 4*p**2))/(2*p))), p) and log((1 + sqrt(1 - 4*p**2))/(2*p)) >= 0 for p in [Rational(1, 10), Rational(3, 10), Rational(9, 20), Rational(1, 2)])",
    "integ(x*log(x), 1, 0, Rational(1, 4)) and integ(x*log(x)**2, 1, 0, -Rational(1, 4)) and integ(x*log(x)**3, 1, 0, Rational(3, 8))",
    "all(Rational((-1)**(k + 2)*factorial(k + 1), 2**(k + 2)) == -Rational(k + 1, 2)*Rational((-1)**(k + 1)*factorial(k), 2**(k + 1)) for k in range(1, 9)) and Rational(factorial(1), 2**2) == Rational(1, 4)",
    "all(integ(x**k*log(x), 1, 0, Rational(1, (k + 1)**2)) for k in [1, 2, 5])",
    "same(sum(cos(2*k*x) for k in range(1, 6)), sin(11*x)/(2*sin(x)) - Rational(1, 2))",
    "all(integ((x**2/pi - x)*cos(2*k*x), 0, pi/2, Rational(1, 4*k**2)) for k in [1, 2, 3]) and integ(x**2/pi - x, 0, pi/2, -pi**2/12)",
    "close(2*Integral((x**2/pi - x)/sin(x)*sin(7*x), (x, 0, pi/2)).evalf(30) + pi**2/6, 1 + Rational(1, 4) + Rational(1, 9))",
])

_add("bac-c-2006-sc-math-ex1", SIM, r"""
**1. a)** $s_t$ : $z_t = f(t)e^{it}z$.

Donc $s_t$ est une similitude directe de centre $O$, de rapport $f(t)$ et d'angle $t$.

**b)** $s_t$ : $z_t = f(t)e^{it}z$ ; soit $z = x + iy$ et $z_t = x_t + iy_t$ avec $x, y, x_t, y_t \in \mathbb{R}$ $\Rightarrow$

$$x_t + iy_t = f(t)(\cos t + i\sin t)(x + iy) = f(t)\big[(x\cos t - y\sin t) + i(y\cos t + x\sin t)\big] \Rightarrow \begin{cases} x_t = f(t)(x\cos t - y\sin t) \\ y_t = f(t)(y\cos t + x\sin t) \end{cases}$$

$s_t^{-1}$ est une similitude directe de centre $O$, de rapport $\dfrac{1}{f(t)}$ et d'angle $(-t)$. Donc $s_t^{-1}$ admet une écriture complexe de la forme : $z' = \dfrac{1}{f(t)}e^{-it}z$.

Soit $z' = x' + iy'$ et $z = x + iy$, avec $x', y', x, y \in \mathbb{R}$ $\Rightarrow x' + iy' = \dfrac{1}{f(t)}\big((x\cos t + y\sin t) + i(y\cos t - x\sin t)\big)$

$$\Rightarrow s_t^{-1} : \begin{cases} x' = \dfrac{1}{f(t)}(x\cos t + y\sin t) \\ y' = \dfrac{1}{f(t)}(y\cos t - x\sin t) \end{cases}$$

**2.** $f(t) = \dfrac{1}{\cos t}$ ; $t \in \left]-\dfrac{\pi}{2} ; \dfrac{\pi}{2}\right[$.

**a)** Pour $t \neq 0$ (si $t = 0$, $M_t = M$) :

$$(\overrightarrow{MO}, \overrightarrow{MM_t}) = \arg\dfrac{z_t - z}{-z}\ (2\pi) = \arg\left(\dfrac{z - z_t}{z}\right) = \arg\dfrac{z - f(t)e^{it}z}{z} = \arg\big(1 - f(t)e^{it}\big) = \arg\left(1 - \dfrac{1}{\cos t}(\cos t + i\sin t)\right)$$

$$= \arg(1 - 1 - i\tan t) = \arg(-i\tan t) = \pm\dfrac{\pi}{2}\ (2\pi).$$

Donc le triangle $OMM_t$ est rectangle en $M$.

**b)** Si $M$ est fixe, alors $M_t$ décrit la droite perpendiculaire en $M$ à $(OM)$ ($z_t = z(1 + i\tan t)$ et $\tan t$ décrit $\mathbb{R}$).

**c)** $M \in (D) \Rightarrow M(a ; y) \Rightarrow M_t = s_t(M)$ a pour coordonnées :

$$\begin{cases} x_t = \dfrac{1}{\cos t}(a\cos t - y\sin t) = a - y\tan t \\ y_t = \dfrac{1}{\cos t}(y\cos t + a\sin t) = y + a\tan t \end{cases} \Rightarrow x_t + y_t\tan t = a + a\tan^2 t.$$

Donc l'image de $(D)$ par $s_t$ est une droite $(D_t)$ d'équation : $x + y\tan t = a(1 + \tan^2 t)$.

**3. a)** $f(t) = \cos t$ ; pour $t \neq 0$ :

$$(\overrightarrow{M_tO}, \overrightarrow{M_tM}) = \arg\left(\dfrac{z - z_t}{-z_t}\right)\ (2\pi) = \arg\left(\dfrac{z_t - z}{z_t}\right) = \arg\left(\dfrac{\cos t(\cos t + i\sin t)z - z}{\cos t(\cos t + i\sin t)z}\right) = \arg\dfrac{-\sin^2 t + i\cos t\sin t}{\cos t(\cos t + i\sin t)}$$

$$= \arg\dfrac{i\sin t(\cos t + i\sin t)}{\cos t(\cos t + i\sin t)} = \arg(i\tan t) = \pm\dfrac{\pi}{2}\ (2\pi).$$

Le triangle $OMM_t$ est rectangle en $M_t$.

**b)** Si $M$ est fixe, on a, $\forall M \neq O$ : $(\overrightarrow{M_tO}, \overrightarrow{M_tM}) = \pm\dfrac{\pi}{2}\ (2\pi)$ pour $t \neq 0$ $\Rightarrow M_t$ décrit le cercle de diamètre $[OM]$ privé de $O$ (pour $t = 0$, $M_t = M$ ; $M_t = O$ n'est jamais atteint car $\cos t \neq 0$).

**4. a)** $(\overrightarrow{AM}, \overrightarrow{A_tM_t}) = \arg\dfrac{z_t - z_{A_t}}{z - z_A}\ (2\pi) = \arg\left(\dfrac{\cos t\,e^{it}z - \cos t\,e^{it}a}{z - a}\right)\ (2\pi) = \arg(\cos t\,e^{it})\ (2\pi) = t\ (2\pi)$ (car $\cos t > 0$).

**b)** $(\overrightarrow{H_tA}, \overrightarrow{H_tA_t}) = (\overrightarrow{AM}, \overrightarrow{A_tM_t})\ (\pi) = t\ (\pi)$.

D'autre part : $(\overrightarrow{OA}, \overrightarrow{OA_t}) = \arg\dfrac{\cos t\,e^{it}a}{a} = \arg(\cos t\,e^{it}) = t\ (\pi)$ $\Rightarrow (\overrightarrow{H_tA}, \overrightarrow{H_tA_t}) = (\overrightarrow{OA}, \overrightarrow{OA_t})\ (\pi)$ $\Rightarrow O$, $H_t$, $A$ et $A_t$ sont cocycliques.

**c)** $(\overrightarrow{OM}, \overrightarrow{OM_t}) = \arg\dfrac{z_t}{z}\ (\pi) = \arg\big(f(t)e^{it}\big)\ (\pi) = t\ (\pi)$ ;

$(\overrightarrow{H_tM}, \overrightarrow{H_tM_t}) = (\overrightarrow{AM}, \overrightarrow{A_tM_t})\ (\pi) = t\ (\pi) \Rightarrow (\overrightarrow{OM}, \overrightarrow{OM_t}) = (\overrightarrow{H_tM}, \overrightarrow{H_tM_t})\ (\pi)$ $\Rightarrow O$, $M$, $M_t$, $H_t$ sont cocycliques

$\Rightarrow (\overrightarrow{H_tO}, \overrightarrow{H_tM}) = (\overrightarrow{M_tO}, \overrightarrow{M_tM})\ (\pi)$. Or le triangle $OMM_t$ est rectangle en $M_t$ (3.a), donc $(\overrightarrow{H_tO}, \overrightarrow{H_tM}) = \dfrac{\pi}{2}\ (\pi)$ : le projeté orthogonal de $O$ sur la droite $(AM)$ est le point $H_t$.

**d)** Prenons $M \in (D)$, $M \neq A$ : alors $(AM) = (D)$ et $(A_tM_t) = (D_t)$, donc $H_t = (D) \cap (D_t)$. D'après c), $H_t$ est le projeté orthogonal de $O$ sur $(D)$, c'est-à-dire $A$. Donc $A$ est le point d'intersection de $(D)$ et $(D_t)$ ; d'où $(D_t)$ passe par le point fixe $A$ lorsque $t$ varie.
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 135-136). Coquilles du corrigé corrigées : en 2.a) « arg(1 − 1 − i tan t) = arg(i tan t) » devient arg(−i tan t) (même conclusion ±π/2) ; "
           "en 2.c) la ligne x_t + y_t tan t = a − a tan²t devient a + a tan²t (le corrigé conclut juste a(1 + tan²t)) ; en 3.a) le signe du quotient est remis d'accord avec l'angle écrit ; "
           "en 3.b) le corrigé dit « cercle privé de O et M », or M est atteint pour t = 0 : le cercle est privé de O seulement ; "
           "en 4.c) « le triangle H_tOM est rectangle en M_t » devient « OMM_t est rectangle en M_t » ; en 4.d) la droite notée Δ est (D), et le choix M ∈ (D) est précisé. "
           "Complément : le cas t = 0 (M_t = M) en 2.a) et 3.a). Contrôlé numériquement (a = 2, z = 1,3 + 0,7i, t = 0,6)."),
   checks=[
    "(lambda z, s: close((z - z*exp(I*s)/cos(s))/z, -I*tan(s)))(Rational(13, 10) + 7*I/10, Rational(3, 5))",
    "(lambda a, y, s: (lambda w: close(re(w) + im(w)*tan(s), a*(1 + tan(s)**2)))((a + I*y)*exp(I*s)/cos(s)))(2, Rational(-7, 3), Rational(3, 5))",
    "(lambda z, s: close((cos(s)*exp(I*s)*z - z)/(cos(s)*exp(I*s)*z), I*tan(s)) and close(cos(s)*exp(I*s)*z, z/2 + z/2*exp(2*I*s)))(Rational(13, 10) + 7*I/10, Rational(3, 5))",
    "(lambda z, a, s: close(arg((cos(s)*exp(I*s)*(z - a))/(z - a)), s))(Rational(13, 10) + 7*I/10, 2, Rational(3, 5))",
    "(lambda z, a, s: (lambda P: close(im((P - cos(s)*exp(I*s)*a)/(cos(s)*exp(I*s)*(z - a))), 0))(a + re((0 - a)*conjugate(z - a))/Abs(z - a)**2*(z - a)))(Rational(13, 10) + 7*I/10, 2, Rational(3, 5))",
    "(lambda a, s: close(re(a/(cos(s)*exp(I*s))), a))(2, Rational(3, 5))",
])

_add("bac-c-2006-sc-math-ex2", CPLX, r"""
**1. a)** $(E_2)$ : $(iz)^2 = (z + 2i)^2 \iff -z^2 = z^2 + 4iz - 4 \iff 2z^2 + 4iz - 4 = 0 \iff z^2 + 2iz - 2 = 0$ ;

$\Delta = -4 + 8 = 4 \Rightarrow z_1 = \dfrac{-2i - 2}{2} = -1 - i$ ; $z_2 = \dfrac{-2i + 2}{2} = 1 - i$ $\Rightarrow$

$$z_1 = \sqrt{2}\left(\cos\dfrac{5\pi}{4} + i\sin\dfrac{5\pi}{4}\right)\ ;\quad z_2 = \sqrt{2}\left(\cos\left(-\dfrac{\pi}{4}\right) + i\sin\left(-\dfrac{\pi}{4}\right)\right).$$

**b)** $u = -\dfrac{\sqrt{2}}{2}z_1 = -\dfrac{\sqrt{2}}{2} \times \sqrt{2}e^{i\frac{5\pi}{4}} = -e^{i\pi} \times e^{i\frac{\pi}{4}} = \cos\dfrac{\pi}{4} + i\sin\dfrac{\pi}{4}$ ;

$u^p + \bar{u}^p = e^{i\frac{p\pi}{4}} + e^{-i\frac{p\pi}{4}} = 2\cos\left(\dfrac{p\pi}{4}\right)$.

**c)** $\dfrac{1}{2}\left[(1 + uz)^n + (1 + \bar{u}z)^n\right] = \dfrac{1}{2}\left[\displaystyle\sum_{p=0}^{n} C_n^p u^pz^p + \sum_{p=0}^{n} C_n^p \bar{u}^pz^p\right] = \dfrac{1}{2}\left[\sum_{p=0}^{n} C_n^p z^p(u^p + \bar{u}^p)\right] = \dfrac{1}{2}\sum_{p=0}^{n} C_n^p z^p\left(2\cos\dfrac{p\pi}{4}\right) = f(z)$.

**d)** $f(z) = 0 \iff (1 + uz)^n + (1 + \bar{u}z)^n = 0 \iff (1 + uz)^n = -(1 + \bar{u}z)^n$ ;

$1 + \bar{u}z = 0$ donnerait $1 + uz = 0$, impossible ($u \neq \bar{u}$) ; donc $\dfrac{(1 + uz)^n}{(1 + \bar{u}z)^n} = -1 \iff \left(\dfrac{1 + uz}{1 + \bar{u}z}\right)^n = -1$.

Soit $w = \dfrac{1 + uz}{1 + \bar{u}z} \iff z = \dfrac{w - 1}{u - \bar{u}w}$ (pour $w \neq \dfrac{u}{\bar{u}} = i$) $\Rightarrow w^n = -1 \iff w = e^{i\left(\frac{\pi + 2k\pi}{n}\right)}$, $0 \leq k \leq n - 1$ $\iff$

$$z = \dfrac{e^{i\left(\frac{\pi + 2k\pi}{n}\right)} - 1}{u - \bar{u}e^{i\left(\frac{\pi + 2k\pi}{n}\right)}},\quad 0 \leq k \leq n - 1$$

(en écartant, lorsque $n \equiv 2\ [4]$, la valeur de $k$ pour laquelle $e^{i\frac{\pi + 2k\pi}{n}} = i$, qui ne donne pas de solution).

**2. a)** $z$ est solution de $(E_n) \iff (iz)^n = (z + 2i)^n \Rightarrow |iz|^n = |z + 2i|^n \iff |i|^n|z|^n = |z + 2i|^n \iff |z| = |z + 2i| = |z - (-2i)| \iff OM = AM$.

**b)** $z$ est solution de $(E_n) \Rightarrow M \in$ médiatrice de $[OA]$ $\Rightarrow \operatorname{Im}(z) = -1$ (la médiatrice de $[OA]$ est la droite d'équation $y = -1$) $\Rightarrow z = a - i$, $a \in \mathbb{R}$.

**3. a)** $z = -2i$ n'est pas solution ($(2)^n \neq 0$) ; $(iz)^n = (z + 2i)^n \iff \left(\dfrac{iz}{z + 2i}\right)^n = 1$.

Soit $T = \dfrac{iz}{z + 2i} \iff z = \dfrac{2iT}{i - T}$ (pour $T \neq i$) $\Rightarrow T^n = 1 \Rightarrow T = e^{i\frac{2k\pi}{n}}$, $0 \leq k \leq n - 1$ (en écartant $T = i$, qui ne donne pas de solution) $\Rightarrow$

$$z = \dfrac{2ie^{i\frac{2k\pi}{n}}}{i - e^{i\frac{2k\pi}{n}}} = \dfrac{2ie^{i\frac{2k\pi}{n}}}{i\left(1 + ie^{i\frac{2k\pi}{n}}\right)} = \dfrac{2e^{i\frac{2k\pi}{n}}}{1 + e^{i\left(\frac{2k\pi}{n} + \frac{\pi}{2}\right)}} \iff z = \dfrac{2e^{i\frac{2k\pi}{n}}}{e^{i\left(\frac{k\pi}{n} + \frac{\pi}{4}\right)} \times 2\cos\left(\dfrac{k\pi}{n} + \dfrac{\pi}{4}\right)}$$

$$\iff z = \dfrac{e^{i\left(\frac{k\pi}{n} - \frac{\pi}{4}\right)}}{\cos\left(\frac{k\pi}{n} + \frac{\pi}{4}\right)} \iff z = \dfrac{\cos\left(\frac{k\pi}{n} - \frac{\pi}{4}\right) + i\sin\left(\frac{k\pi}{n} - \frac{\pi}{4}\right)}{\cos\left(\frac{k\pi}{n} + \frac{\pi}{4}\right)}\ ;$$

or $\dfrac{k\pi}{n} + \dfrac{\pi}{4} = \left(\dfrac{k\pi}{n} - \dfrac{\pi}{4}\right) + \dfrac{\pi}{2}$ et $\cos\left(x + \dfrac{\pi}{2}\right) = -\sin x \Rightarrow \cos\left(\dfrac{k\pi}{n} + \dfrac{\pi}{4}\right) = -\sin\left(\dfrac{k\pi}{n} - \dfrac{\pi}{4}\right)$

$$\Rightarrow z = \dfrac{\cos\left(\frac{k\pi}{n} - \frac{\pi}{4}\right) + i\sin\left(\frac{k\pi}{n} - \frac{\pi}{4}\right)}{-\sin\left(\frac{k\pi}{n} - \frac{\pi}{4}\right)} \iff z = -i - \dfrac{\cos\left(\frac{k\pi}{n} - \frac{\pi}{4}\right)}{\sin\left(\frac{k\pi}{n} - \frac{\pi}{4}\right)} \iff z = -i - \cot\left(\dfrac{k\pi}{n} - \dfrac{\pi}{4}\right),\ k \in \{0 ; 1 ; \ldots ; n - 1\}.$$

**b)** $-\cot\left(\dfrac{k\pi}{n} - \dfrac{\pi}{4}\right) = \tan\left(\dfrac{k\pi}{n} - \dfrac{\pi}{4} + \dfrac{\pi}{2}\right) = \tan\left(\dfrac{\pi}{4} + \dfrac{k\pi}{n}\right)$ ; en remplaçant $k$ par $n - k$ (qui décrit aussi $\{0 ; \ldots ; n - 1\}$ modulo $n$), $\tan\left(\dfrac{\pi}{4} + \dfrac{(n - k)\pi}{n}\right) = \tan\left(\dfrac{\pi}{4} - \dfrac{k\pi}{n} + \pi\right) = \tan\left(\dfrac{\pi}{4} - \dfrac{k\pi}{n}\right)$.

Les solutions de $(E_n)$ s'écrivent donc $z_k = -i + \tan\left(\dfrac{\pi}{4} - \dfrac{k\pi}{n}\right)$, $k \in \{0, 1, \ldots, n - 1\}$ (lorsque $n$ est multiple de $4$, la valeur de $k$ pour laquelle la tangente n'est pas définie est écartée : $(E_n)$ a alors $n - 1$ solutions).
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 136). Erreurs du corrigé corrigées : en 1.a) il écrit z₂ = √2(cos 3π/4 + i sin 3π/4), qui vaut −1 + i ; z₂ = 1 − i = √2 e^{−iπ/4} ; "
           "en 3.a) il prend T = e^{i(π + 2kπ)/n} (racines de −1) alors que T^n = 1 donne T = e^{2ikπ/n} ; la suite de son calcul (et son résultat z = −i − cot(kπ/n − π/4)) correspond bien à T = e^{2ikπ/n}. "
           "Compléments : en 1.d) et 3.a) les valeurs exclues (1 + ūz ≠ 0, w ≠ i, T ≠ i) ; en 3.b), que le corrigé ne traite pas, le passage à la forme −i + tan(π/4 − kπ/n) de l'énoncé. "
           "Contrôlé numériquement pour n = 3, 4, 5, 6, 8."),
   checks=[
    "close((-1 - I)**2 + 2*I*(-1 - I) - 2, 0) and close((1 - I)**2 + 2*I*(1 - I) - 2, 0) and close(sqrt(2)*exp(5*I*pi/4), -1 - I) and close(sqrt(2)*exp(-I*pi/4), 1 - I)",
    "close(-sqrt(2)/2*(-1 - I), exp(I*pi/4)) and all(close(exp(I*pi*p/4) + exp(-I*pi*p/4), 2*cos(p*pi/4)) for p in range(9))",
    "(lambda z, m: close(sum(binomial(m, p)*z**p*cos(p*pi/4) for p in range(m + 1)), ((1 + exp(I*pi/4)*z)**m + (1 + exp(-I*pi/4)*z)**m)/2))(Rational(2, 3) - I/5, 5)",
    "all((lambda w: close(sum(binomial(5, p)*((w - 1)/(exp(I*pi/4) - exp(-I*pi/4)*w))**p*cos(p*pi/4) for p in range(6)), 0))(exp(I*(pi + 2*k*pi)/5)) for k in range(5))",
    "all(close((I*(-I + tan(pi/4 - k*pi/m)))**m, (-I + tan(pi/4 - k*pi/m) + 2*I)**m) for m in [3, 5, 6] for k in range(m))",
    "all(close(-I - cot(k*pi/m - pi/4), -I + tan(pi/4 + k*pi/m)) for m in [3, 5] for k in range(m))",
])

_add("bac-c-2006-sc-math-ex3", FN, r"""
**Partie A**

$f(x) = \dfrac{1}{2}\ln\left(\dfrac{1 + x}{1 - x}\right)$.

**1. a)** $f$ est définie $\iff \dfrac{1 + x}{1 - x} > 0 \iff x \in ]-1 ; 1[ \Rightarrow D_f = ]-1 ; 1[$.

**b)** $\forall x \in D_f$, $-x \in D_f$ ; $f(-x) = \dfrac{1}{2}\ln\left(\dfrac{1 - x}{1 + x}\right) = -\dfrac{1}{2}\ln\dfrac{1 + x}{1 - x} = -f(x) \Rightarrow f$ est impaire.

**c)** Tableau de variations de $f$ :

$$f'(x) = \dfrac{1}{2} \times \dfrac{\left(\frac{1 + x}{1 - x}\right)'}{\frac{1 + x}{1 - x}} = \dfrac{1}{2} \times \dfrac{1 - x}{1 + x} \times \dfrac{1 - x + 1 + x}{(1 - x)^2} = \dfrac{1}{1 - x^2}\ ;\quad f'(x) = \dfrac{1}{1 - x^2} > 0,\ \forall x \in D_f.$$

| $x$ | $-1$ | | $1$ |
|---|---|---|---|
| $f'(x)$ | | $+$ | |
| $f(x)$ | $-\infty$ | $\nearrow$ | $+\infty$ |

**d)** Représentation graphique de $C_f$ : asymptotes $x = -1$ et $x = 1$, tangente $y = x$ en $O$ (centre de symétrie) (figure du corrigé non reproduite, qui porte aussi $C'$).

**2. a)** $f$ est continue et strictement croissante sur $]-1 ; 1[$, donc $f$ réalise une bijection de $]-1 ; 1[$ sur $\mathbb{R}$.

**b)** On pose $y = f(x) = \dfrac{1}{2}\ln\left(\dfrac{1 + x}{1 - x}\right) \iff 2y = \ln\left(\dfrac{1 + x}{1 - x}\right) \iff e^{2y} = \dfrac{1 + x}{1 - x} \iff e^{2y} - xe^{2y} = 1 + x$

$\iff e^{2y} - 1 = xe^{2y} + x = (e^{2y} + 1)x \iff x = \dfrac{e^{2y} - 1}{e^{2y} + 1} = \dfrac{e^y(e^y - e^{-y})}{e^y(e^y + e^{-y})} = \dfrac{e^y - e^{-y}}{e^y + e^{-y}}$.

Donc $g$ est définie sur $\mathbb{R}$ par : $g(x) = \dfrac{e^x - e^{-x}}{e^x + e^{-x}}$.

- $2^{\text{e}}$ méthode :

$$f\left(\dfrac{e^x - e^{-x}}{e^x + e^{-x}}\right) = \dfrac{1}{2}\ln\left(\dfrac{1 + \frac{e^x - e^{-x}}{e^x + e^{-x}}}{1 - \frac{e^x - e^{-x}}{e^x + e^{-x}}}\right) = \dfrac{1}{2}\ln\left(\dfrac{e^x + e^{-x} + e^x - e^{-x}}{e^x + e^{-x} - e^x + e^{-x}}\right) = \dfrac{1}{2}\ln\left(\dfrac{2e^x}{2e^{-x}}\right) = \dfrac{1}{2}\ln e^{2x}$$

$f\left(\dfrac{e^x - e^{-x}}{e^x + e^{-x}}\right) = \dfrac{1}{2}(2x) = x \Rightarrow f^{-1}(x) = \dfrac{e^x - e^{-x}}{e^x + e^{-x}} \iff g(x) = \dfrac{e^x - e^{-x}}{e^x + e^{-x}}$.

**c)** $(C')$ est l'image de $(C)$ par la symétrie orthogonale d'axe $\Delta : y = x$ (voir figure).

**3.** Soit $\mathscr{A}$ l'aire cherchée. Par symétrie (par rapport à $O$ et à la droite $y = x$), la partie se compose de quatre morceaux de même aire que celui compris entre $(C')$ et la droite $y = x$ pour $0 \leq x \leq 1$. On a :

$$\mathscr{A} = 4\int_0^1 \big(x - g(x)\big)\,dx = 4\int_0^1 \left(x - \dfrac{e^x - e^{-x}}{e^x + e^{-x}}\right)dx = 4\left[\dfrac{x^2}{2} - \ln(e^x + e^{-x})\right]_0^1 = 4\left[\dfrac{1}{2} - \ln(e + e^{-1}) + \ln 2\right]$$

$$= 4\left[\dfrac{1}{2} - \ln\dfrac{e^2 + 1}{e} + \ln 2\right] = 4\left[\dfrac{1}{2} - \ln(e^2 + 1) + 1 + \ln 2\right] = 4\left[\dfrac{3}{2} + \ln 2 - \ln(e^2 + 1)\right] = 4\left[\dfrac{3}{2} + \ln\left(\dfrac{2}{e^2 + 1}\right)\right]\ \text{u.a.}$$

soit, avec $1$ u.a. $= 16$ cm², $\mathscr{A} = 64\left[\dfrac{3}{2} + \ln\left(\dfrac{2}{e^2 + 1}\right)\right]$ cm² $\approx 4{,}24$ cm².

**Partie B**

**1. a)** $t \mapsto [g(t)]^n$ est continue sur $\mathbb{R}$ $\Rightarrow I_n(x) = \displaystyle\int_0^x [g(t)]^n\,dt$ existe $\forall n \in \mathbb{N}$ et $\forall x \geq 0$.

**b)** $I_0(x) = \displaystyle\int_0^x 1\,dt = [t]_0^x = x$ ;

$I_1(x) = \displaystyle\int_0^x g(t)\,dt = \left[\ln(e^t + e^{-t})\right]_0^x = \ln(e^x + e^{-x}) - \ln 2 \iff I_1(x) = \ln\left(\dfrac{e^x + e^{-x}}{2}\right)$.

**c)** $\forall p \geq 1$ et $\forall x \geq 0$, on a : $0 \leq t \leq x$ et $g$ est croissante $\Rightarrow g(0) \leq g(t) \leq g(x) \iff 0 \leq [g(t)]^{2p} \leq [g(x)]^{2p}$ $\Rightarrow$

$$0 \leq \int_0^x [g(t)]^{2p}\,dt \leq \int_0^x [g(x)]^{2p}\,dt \iff 0 \leq I_{2p}(x) \leq x[g(x)]^{2p}.$$

**d)** $\forall x \in \mathbb{R}_+$, $g(x) \in [0 ; 1[ \Rightarrow \lim\limits_{p \to +\infty} [g(x)]^{2p} = 0$. Donc $\big(I_{2p}(x)\big)$ est convergente et on a : $\lim\limits_{p \to +\infty} I_{2p}(x) = 0$.

**2. a)** $g'(t) = \dfrac{(e^t + e^{-t})^2 - (e^t - e^{-t})^2}{(e^t + e^{-t})^2} \iff g'(t) = \dfrac{(e^t + e^{-t})^2}{(e^t + e^{-t})^2} - \dfrac{(e^t - e^{-t})^2}{(e^t + e^{-t})^2}$

$\iff g'(t) = 1 - [g(t)]^2 \iff [g(t)]^2 = 1 - g'(t)$, $\forall t \in \mathbb{R}$.

**b)** $I_{n+2}(x) = \displaystyle\int_0^x [g(t)]^{n+2}\,dt = \int_0^x [g(t)]^2[g(t)]^n\,dt = \int_0^x \big(1 - g'(t)\big)[g(t)]^n\,dt = \int_0^x 1 \times \big(g(t)\big)^n\,dt - \int_0^x g'(t)\big(g(t)\big)^n\,dt$

$= I_n(x) - \left[\dfrac{1}{n + 1}[g(t)]^{n+1}\right]_0^x = I_n(x) - \dfrac{1}{n + 1}g(x)^{n+1}$.

**c)** D'après 2.b) on a :

- si $n = 0$ : $I_2(x) = I_0(x) - g(x)$ ;
- si $n = 2$ : $I_4(x) = I_2(x) - \dfrac{1}{3}[g(x)]^3$ ;
- si $n = 4$ : $I_6(x) = I_4(x) - \dfrac{1}{5}[g(x)]^5$ ;
- $\ldots$
- si $n = 2p - 2$ : $I_{2p}(x) = I_{2p-2}(x) - \dfrac{1}{2p - 1}[g(x)]^{2p-1}$.

En sommant membre à membre :

$I_2(x) + I_4(x) + \cdots + I_{2p}(x) = I_0(x) + I_2(x) + \cdots + I_{2p-2}(x) - \left[g(x) + \dfrac{1}{3}[g(x)]^3 + \cdots + \dfrac{1}{2p - 1}[g(x)]^{2p-1}\right]$

$\iff I_{2p}(x) = I_0(x) - \left[g(x) + \dfrac{1}{3}[g(x)]^3 + \cdots + \dfrac{1}{2p - 1}[g(x)]^{2p-1}\right] \iff I_{2p}(x) = x - \left[g(x) + \dfrac{1}{3}[g(x)]^3 + \cdots + \dfrac{1}{2p - 1}[g(x)]^{2p-1}\right]$.

**d)** $f\left(\dfrac{1}{3}\right) = \dfrac{1}{2}\ln 2 = \ln\sqrt{2} \Rightarrow g(\ln\sqrt{2}) = \dfrac{1}{3}$ $\Rightarrow$

$I_{2p}(\ln\sqrt{2}) = \ln\sqrt{2} - \left[g(\ln\sqrt{2}) + \dfrac{1}{3}[g(\ln\sqrt{2})]^3 + \cdots + \dfrac{1}{2p - 1}[g(\ln\sqrt{2})]^{2p-1}\right]$

$\iff I_{2p}(\ln\sqrt{2}) = \ln\sqrt{2} - \left[\dfrac{1}{3} + \dfrac{1}{3}\left(\dfrac{1}{3}\right)^3 + \cdots + \dfrac{1}{2p - 1}\left(\dfrac{1}{3}\right)^{2p-1}\right]$. Comme $\lim\limits_{p \to +\infty} I_{2p}(\ln\sqrt{2}) = 0$ $\Rightarrow$

$$\lim_{p \to +\infty} \left[\dfrac{1}{3} + \dfrac{1}{3}\left(\dfrac{1}{3}\right)^3 + \cdots + \dfrac{1}{2p - 1}\left(\dfrac{1}{3}\right)^{2p-1}\right] = \ln\sqrt{2}.$$

**Partie C**

$h(x) = \displaystyle\int_0^x \dfrac{t^2}{1 - t^2}\,dt$ ; $x \in ]-1 ; 1[$.

*La numérotation des questions qui suivent 1.c) est celle du corrigé officiel (elle manque sur la page rognée du sujet).*

**1. a)** La fonction $t \mapsto \dfrac{t^2}{1 - t^2}$ est continue sur $]-1 ; 1[$, qui contient $0$ ; donc $h$ est bien définie sur $]-1 ; 1[$.

**b)** $\forall t \in \mathbb{R} \setminus \{-1 ; 1\}$, on a :

$$\dfrac{t^2}{1 - t^2} = \dfrac{t^2 - 1}{1 - t^2} + \dfrac{1}{1 - t^2} = -1 + \dfrac{1}{2}\left[\dfrac{(1 + t) + (1 - t)}{(1 + t)(1 - t)}\right] = -1 + \dfrac{1}{2}\left(\dfrac{1}{1 - t}\right) + \dfrac{1}{2}\left(\dfrac{1}{1 + t}\right) \iff \dfrac{t^2}{1 - t^2} = -1 + \dfrac{\frac{1}{2}}{1 - t} + \dfrac{\frac{1}{2}}{1 + t}$$

$\Rightarrow a = -1$ ; $b = \dfrac{1}{2}$ ; $c = \dfrac{1}{2}$.

**c)** $h(x) = \displaystyle\int_0^x \left(-1 + \dfrac{\frac{1}{2}}{1 - t} + \dfrac{\frac{1}{2}}{1 + t}\right)dt = \left[-t - \dfrac{1}{2}\ln(1 - t) + \dfrac{1}{2}\ln(1 + t)\right]_0^x = \left[-t + \dfrac{1}{2}\big(\ln(1 + t) - \ln(1 - t)\big)\right]_0^x = \left[-t + \dfrac{1}{2}\ln\left(\dfrac{1 + t}{1 - t}\right)\right]_0^x$

$\iff h(x) = -x + f(x)$.

**d)** $h'(x) = -1 + f'(x) = -1 + \dfrac{1}{1 - x^2} = \dfrac{x^2}{1 - x^2} \geq 0$ ; $\lim\limits_{x \to -1^+} h(x) = -\infty$, $\lim\limits_{x \to 1^-} h(x) = +\infty$.

- Tableau de variations :

| $x$ | $-1$ | | $0$ | | $1$ |
|---|---|---|---|---|---|
| $h'(x)$ | | $+$ | $0$ | $+$ | |
| $h(x)$ | $-\infty$ | $\nearrow$ | $0$ | $\nearrow$ | $+\infty$ |

- Représentation graphique de $(C'')$ : asymptotes $x = -1$ et $x = 1$, tangente horizontale (point d'inflexion) en $O$ (figure du corrigé non reproduite).

**2.** $\forall x > 0$, $\forall k \in \mathbb{N}^*$ ; on pose : $u(x) = \ln x - \dfrac{x}{k} + 1 - \ln k$ ; $u'(x) = \dfrac{1}{x} - \dfrac{1}{k} = \dfrac{k - x}{kx}$.

- Tableau de variations :

| $x$ | $0$ | | $k$ | | $+\infty$ |
|---|---|---|---|---|---|
| $u'(x)$ | | $+$ | $0$ | $-$ | |
| $u(x)$ | | $\nearrow$ | $u(k)$ | $\searrow$ | |

$u(k) = \ln k - \dfrac{k}{k} + 1 - \ln k = 0 \Rightarrow \forall x > 0$, $\forall k \in \mathbb{N}^*$ : $u(x) \leq u(k) = 0 \iff \ln x - \dfrac{x}{k} + 1 - \ln k \leq 0 \iff \ln x \leq \dfrac{x}{k} - 1 + \ln k$.

**3. a)** On a : $\ln x \leq \dfrac{x}{k} - 1 + \ln k \Rightarrow$

$$\int_{k-\frac{1}{2}}^{k+\frac{1}{2}} \ln x\,dx \leq \int_{k-\frac{1}{2}}^{k+\frac{1}{2}} \left(\dfrac{x}{k} - 1 + \ln k\right)dx \iff \int_{k-\frac{1}{2}}^{k+\frac{1}{2}} \ln x\,dx \leq \left[\dfrac{x^2}{2k} - x + (\ln k)x\right]_{k-\frac{1}{2}}^{k+\frac{1}{2}}$$

$$\iff \int_{k-\frac{1}{2}}^{k+\frac{1}{2}} \ln x\,dx \leq \dfrac{\left(k + \frac{1}{2}\right)^2}{2k} - k - \dfrac{1}{2} + (\ln k)\left(k + \dfrac{1}{2}\right) - \dfrac{\left(k - \frac{1}{2}\right)^2}{2k} + k - \dfrac{1}{2} - (\ln k)\left(k - \dfrac{1}{2}\right)$$

$$\iff \int_{k-\frac{1}{2}}^{k+\frac{1}{2}} \ln x\,dx \leq 1 - 1 + \ln k \iff \int_{k-\frac{1}{2}}^{k+\frac{1}{2}} \ln x\,dx \leq \ln k.$$

**b)**

- si $k = 1$ : $\displaystyle\int_{\frac{1}{2}}^{\frac{3}{2}} \ln x\,dx \leq \ln 1$ ;
- si $k = 2$ : $\displaystyle\int_{\frac{3}{2}}^{\frac{5}{2}} \ln x\,dx \leq \ln 2$ ;
- $\ldots$
- si $k = n$ : $\displaystyle\int_{n-\frac{1}{2}}^{n+\frac{1}{2}} \ln x\,dx \leq \ln n$.

En additionnant membre à membre : $\displaystyle\int_{\frac{1}{2}}^{\frac{3}{2}} \ln x\,dx + \int_{\frac{3}{2}}^{\frac{5}{2}} \ln x\,dx + \cdots + \int_{n-\frac{1}{2}}^{n+\frac{1}{2}} \ln x\,dx \leq \ln(1 \times 2 \times \cdots \times n) \iff \int_{\frac{1}{2}}^{n+\frac{1}{2}} \ln x\,dx \leq \ln(n!)$.

**c)** Donc $\ln(n!) \geq \displaystyle\int_{\frac{1}{2}}^{n+\frac{1}{2}} \ln x\,dx$ ; or

$$\int_{\frac{1}{2}}^{n+\frac{1}{2}} \ln x\,dx = \big[x\ln x - x\big]_{\frac{1}{2}}^{n+\frac{1}{2}} = \left(n + \dfrac{1}{2}\right)\ln\left(n + \dfrac{1}{2}\right) - \left(n + \dfrac{1}{2}\right) - \dfrac{1}{2}\ln\dfrac{1}{2} + \dfrac{1}{2} = \left(n + \dfrac{1}{2}\right)\ln\left(n + \dfrac{1}{2}\right) - n + \dfrac{1}{2}\ln 2$$

$\Rightarrow \ln(n!) \geq \left(n + \dfrac{1}{2}\right)\ln\left(n + \dfrac{1}{2}\right) - n + \dfrac{1}{2}\ln 2$.

**4.** $U_n = \ln(n!) - \left(n + \dfrac{1}{2}\right)\ln(n) + n$ ;

**a)** $U_n - U_{n+1} = \ln(n!) - \left(n + \dfrac{1}{2}\right)\ln(n) + n - \ln\big((n + 1)!\big) + \left(n + \dfrac{3}{2}\right)\ln(n + 1) - n - 1$

$= -\ln(n + 1) + \left(n + \dfrac{3}{2}\right)\ln(n + 1) - 1 - \left(n + \dfrac{1}{2}\right)\ln(n)$

$= \left(n + \dfrac{1}{2}\right)\big(\ln(n + 1) - \ln(n)\big) - 1 = (2n + 1)\dfrac{1}{2}\ln\left(\dfrac{n + 1}{n}\right) - 1$ ; or

$$f\left(\dfrac{1}{2n + 1}\right) = \dfrac{1}{2}\ln\left(\dfrac{1 + \frac{1}{2n + 1}}{1 - \frac{1}{2n + 1}}\right) = \dfrac{1}{2}\ln\left(\dfrac{n + 1}{n}\right) \Rightarrow U_n - U_{n+1} = (2n + 1)f\left(\dfrac{1}{2n + 1}\right) - 1.$$

- $U_n - U_{n+1} = (2n + 1)\left(f\left(\dfrac{1}{2n + 1}\right) - \dfrac{1}{2n + 1}\right) = (2n + 1)\,h\left(\dfrac{1}{2n + 1}\right) \geq 0$, car $h(x) \geq 0$, $\forall x \geq 0$ $\Rightarrow (U_n)$ est décroissante.

**b)** On a : $\ln(n!) \geq \left(n + \dfrac{1}{2}\right)\ln\left(n + \dfrac{1}{2}\right) - n + \dfrac{1}{2}\ln 2$ et $\left(n + \dfrac{1}{2}\right)\ln\left(n + \dfrac{1}{2}\right) \geq \left(n + \dfrac{1}{2}\right)\ln(n)$ $\Rightarrow$

$\ln(n!) \geq \left(n + \dfrac{1}{2}\right)\ln(n) - n + \dfrac{\ln 2}{2} \iff \ln(n!) - \left(n + \dfrac{1}{2}\right)\ln(n) + n \geq \dfrac{\ln 2}{2} \iff U_n \geq \dfrac{\ln 2}{2}$.

**c)** $(U_n)$ est convergente car elle est décroissante et minorée par $\dfrac{\ln 2}{2}$.
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 137-140). La numérotation de la partie C après 1.c) suit le corrigé (page du sujet rognée). "
           "Coquilles du corrigé corrigées : en A.3) il écrit « 𝒜 = ∫₀¹(x − g(x))dx = 4∫₀¹… » (le facteur 4 compte les quatre morceaux symétriques) ; en C) il écrit t²/(1 + t²) au lieu de t²/(1 − t²) ; "
           "en C.2) le tableau de u va de 0 à « 1 » au lieu de +∞ et il écrit u(k) = ln k − k/x + … pour − k/k. "
           "Compléments : la justification de la symétrie et l'aire en cm² (unité 4 cm) en A.3), les limites de h et le tracé décrit en C.1.d)."),
   checks=[
    "same(diff(log((1 + x)/(1 - x))/2, x), 1/(1 - x**2))",
    "same(log((1 + (exp(x) - exp(-x))/(exp(x) + exp(-x)))/(1 - (exp(x) - exp(-x))/(exp(x) + exp(-x))))/2, x)",
    "integ(x - (exp(x) - exp(-x))/(exp(x) + exp(-x)), 0, 1, Rational(3, 2) + log(2) - log(E**2 + 1)) and close(64*(Rational(3, 2) + log(2/(E**2 + 1))), 4.2386, 1e-3)",
    "integ((exp(x) - exp(-x))/(exp(x) + exp(-x)), 0, Rational(4, 5), log((exp(Rational(4, 5)) + exp(-Rational(4, 5)))/2))",
    "same(diff(tanh(x), x), 1 - tanh(x)**2)",
    "all(close(Integral(tanh(x)**(m + 2), (x, 0, Rational(4, 5))).evalf(30), Integral(tanh(x)**m, (x, 0, Rational(4, 5))).evalf(30) - tanh(Rational(4, 5))**(m + 1)/(m + 1)) for m in [0, 1, 2, 3])",
    "close(Integral(tanh(x)**6, (x, 0, Rational(4, 5))).evalf(30), Rational(4, 5) - (tanh(Rational(4, 5)) + tanh(Rational(4, 5))**3/3 + tanh(Rational(4, 5))**5/5))",
    "close(log((1 + Rational(1, 3))/(1 - Rational(1, 3)))/2, log(sqrt(2))) and close(sum(Rational(1, 3)**(2*k - 1)/(2*k - 1) for k in range(1, 40)), log(sqrt(2)))",
    "same(x**2/(1 - x**2), -1 + Rational(1, 2)/(1 - x) + Rational(1, 2)/(1 + x))",
    "close(Integral(x**2/(1 - x**2), (x, 0, Rational(3, 5))).evalf(30), -Rational(3, 5) + log((1 + Rational(3, 5))/(1 - Rational(3, 5)))/2)",
    "integ(x/3 - 1 + log(3), Rational(5, 2), Rational(7, 2), log(3)) and integ(log(x), Rational(1, 2), Rational(11, 2), Rational(11, 2)*log(Rational(11, 2)) - 5 + log(2)/2)",
    "all(close((log(factorial(m)) - (m + Rational(1, 2))*log(m) + m) - (log(factorial(m + 1)) - (m + Rational(3, 2))*log(m + 1) + m + 1), (2*m + 1)*(-Rational(1, 2*m + 1) + log((1 + Rational(1, 2*m + 1))/(1 - Rational(1, 2*m + 1)))/2)) for m in [1, 2, 7])",
    "all(log(factorial(m)) - (m + Rational(1, 2))*log(m) + m >= log(2)/2 for m in [1, 2, 5, 20])",
])

_add("bac-c-2005-sn-math-ex1", CPLX, r"""
**1. a)** Soit $z_0 = ib$, $b \in \mathbb{R}$ ; $z_0$ est solution de $P(z) = 0$ $\iff (ib)^3 - (5 + 7i)(ib)^2 + (-6 + 26i)(ib) + 24 - 24i = 0$

$\iff -ib^3 + 5b^2 + 7ib^2 - 6ib - 26b + 24 - 24i = 0 \iff 5b^2 - 26b + 24 + i(-b^3 + 7b^2 - 6b - 24) = 0$

$$\iff \begin{cases} 5b^2 - 26b + 24 = 0 & (1) \\ -b^3 + 7b^2 - 6b - 24 = 0 & (2) \end{cases}$$

La résolution de l'équation (1) donne : $b = 4$ ou $b = 1{,}2$ ; $b = 1{,}2$ ne vérifie pas (2) (à rejeter), et $b = 4$ la vérifie ($-64 + 112 - 24 - 24 = 0$). Donc $z_0 = 4i$.

**b)** Tableau de Horner :

| | $1$ | $-5 - 7i$ | $-6 + 26i$ | $24 - 24i$ |
|---|---|---|---|---|
| $4i$ | | $4i$ | $12 - 20i$ | $-24 + 24i$ |
| | $1$ | $-5 - 3i$ | $6 + 6i$ | $0$ |

$\Rightarrow P(z) = (z - 4i)\big(z^2 - (5 + 3i)z + 6 + 6i\big)$ ;

$P(z) = 0 \iff z - 4i = 0 \iff z = 4i$, ou $z^2 - (5 + 3i)z + 6 + 6i = 0$ ;

$\Delta = 25 - 9 + 30i - 24 - 24i = -8 + 6i = (1 + 3i)^2 \Rightarrow z = \dfrac{5 + 3i + 1 + 3i}{2} = 3 + 3i$ ou $z = \dfrac{5 + 3i - 1 - 3i}{2} = 2$

$\Rightarrow S = \{4i ; 3 + 3i ; 2\}$.

**2. a)** $|2| < |4i| < |3 + 3i|$ ($2 < 4 < 3\sqrt{2}$) : $z_A = 2$ ; $z_B = 4i$ ; $z_C = 3 + 3i$.

$(\overrightarrow{OA}, \overrightarrow{OB}) = \arg\dfrac{4i}{2} = \arg 2i = \dfrac{\pi}{2}\ (\pi)$ ;

$(\overrightarrow{CA}, \overrightarrow{CB}) = \arg\dfrac{4i - 3 - 3i}{2 - 3 - 3i} = \arg\dfrac{-3 + i}{-1 - 3i} = \arg(-i) = -\dfrac{\pi}{2}\ (2\pi)$.

D'où $(\overrightarrow{OA}, \overrightarrow{OB}) = (\overrightarrow{CA}, \overrightarrow{CB})\ (\pi) \Rightarrow O$, $A$, $B$ et $C$ sont cocycliques (car $O$, $A$, $B$ et $C$ ne sont pas alignés).

(Figure du corrigé non reproduite : les points $O$, $A$, $B$, $C$, $G$, le cercle $\Gamma$ et l'ellipse $\Gamma'$.)

**b)** $z_G = \dfrac{5 \times 0 - 3z_A + 4z_C}{5 - 3 + 4} = \dfrac{-3 \times 2 + 4 \times (3 + 3i)}{6} \Rightarrow z_G = 1 + 2i$ ;

- $\dfrac{z_A + z_B}{2} = \dfrac{2 + 4i}{2} = 1 + 2i = z_G \Rightarrow G = [A * B]$.

**c)** $M \in \mathcal{C} \iff \dfrac{z - 2}{z - 4i} = 0$ ou $\arg\left(\dfrac{z - 2}{z - 4i}\right) = \dfrac{\pi}{2}\ (\pi)$ $\iff M = A$ ou $(\overrightarrow{MB}, \overrightarrow{MA}) = \dfrac{\pi}{2}\ (\pi)$ ;

donc $\mathcal{C}$ est le cercle de diamètre $[AB]$ privé de $B$.

**3. a)** $\varphi(M) = 6MG^2 + 5GO^2 - 3GA^2 + 4GC^2 = 6MG^2 + 5 \times 5 - 3 \times 5 + 4 \times 5 = 6MG^2 + 30$ (car $GO^2 = GA^2 = GC^2 = 5$) ;

$M \in \Gamma_k \iff 6MG^2 + 30 = k \iff 6MG^2 = k - 30$ ;

- si $k < 30$ : $\Gamma_k = \varnothing$ ;
- si $k = 30$ : $\Gamma_k = \{G\}$ ;
- si $k > 30$ : $\Gamma_k$ est le cercle de centre $G$ et de rayon $\sqrt{\dfrac{k - 30}{6}}$.

**b)** $M \in \Gamma_{60} \iff MG^2 = 5 \iff MG = \sqrt{5}$ ; donc $\Gamma_{60}$ est le cercle de centre $G$ et de rayon $\sqrt{5}$ passant par les points $O$, $A$, $B$ et $C$ (voir figure).

**4.** $f$ : $M(z) \mapsto M'(z')$ / $z' = \dfrac{3z - \bar{z}}{4}$ ; $\Gamma : (x - 1)^2 + (y - 2)^2 = 5$.

**a)** $x' + iy' = \dfrac{3(x + iy) - (x - iy)}{4} \iff \begin{cases} x' = \dfrac{1}{2}x \\ y' = y \end{cases}$

**b)** $\Gamma' = f(\Gamma)$ ; $M' \in \Gamma' \iff M(2x' ; y') \in \Gamma \iff (2x' - 1)^2 + (y' - 2)^2 = 5 \iff 4\left(x' - \dfrac{1}{2}\right)^2 + (y' - 2)^2 = 5$ ;

donc $\Gamma'$ admet une équation de la forme : $4\left(x - \dfrac{1}{2}\right)^2 + (y - 2)^2 = 5$.

**c)** Soit $\begin{cases} X = x - \dfrac{1}{2} \\ Y = y - 2 \end{cases}$ et $\Omega\left(\dfrac{1}{2} ; 2\right)$. Dans le repère $(\Omega ; \vec{u}, \vec{v})$, $\Gamma'$ a pour équation :

$$4X^2 + Y^2 = 5 \iff \dfrac{X^2}{\left(\frac{\sqrt{5}}{2}\right)^2} + \dfrac{Y^2}{\left(\sqrt{5}\right)^2} = 1.$$

Donc $\Gamma'$ est l'ellipse de centre $\Omega\left(\dfrac{1}{2} ; 2\right)$, d'axe focal parallèle à $(O ; \vec{v})$, de sommets :

$$\left(\dfrac{1 + \sqrt{5}}{2} ; 2\right) ;\ \left(\dfrac{1 - \sqrt{5}}{2} ; 2\right) ;\ \left(\dfrac{1}{2} ; 2 + \sqrt{5}\right) ;\ \left(\dfrac{1}{2} ; 2 - \sqrt{5}\right)$$

et d'excentricité $e = \dfrac{c}{a} = \dfrac{\sqrt{5 - \frac{5}{4}}}{\sqrt{5}} = \dfrac{\frac{\sqrt{15}}{2}}{\sqrt{5}} = \dfrac{\sqrt{3}}{2}$ ; elle passe par $O$ et $B$.

**5.** Voir la figure.
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 141-142). Erreur du corrigé corrigée : en 4.c) il donne l'excentricité e = c/b = 1/√2 ; "
           "le demi-grand axe est a = √5 (axe vertical) et c = √(5 − 5/4) = √15/2, d'où e = c/a = √3/2. "
           "Coquilles corrigées : dans le tableau de Horner il écrit « −20i + 12 » et « 24i − 24 » (ordre des termes) ; en 1.a) le rejet de b = 1,2 est justifié par l'équation (2) (complément). "
           "Contrôlé par le calcul."),
   checks=[
    "(lambda P: close(P(4*I), 0) and close(P(3 + 3*I), 0) and close(P(2), 0))(lambda z: z**3 - (5 + 7*I)*z**2 + (-6 + 26*I)*z + 24 - 24*I)",
    "close((-3 + I)/(-1 - 3*I), -I) and close((-3*2 + 4*(3 + 3*I))/6, 1 + 2*I)",
    "(lambda g: close(Abs(g)**2, 5) and close(Abs(g - 2)**2, 5) and close(Abs(g - 3 - 3*I)**2, 5) and close(Abs(g - 4*I)**2, 5))(1 + 2*I)",
    "(lambda z: close(5*Abs(z)**2 - 3*Abs(z - 2)**2 + 4*Abs(z - 3 - 3*I)**2, 6*Abs(z - 1 - 2*I)**2 + 30))(Rational(7, 3) - 5*I/4)",
    "(lambda z: close((3*z - conjugate(z))/4, re(z)/2 + I*im(z)))(Rational(7, 3) - 5*I/4)",
    "close(4*(0 - Rational(1, 2))**2 + (0 - 2)**2, 5) and close(sqrt(5 - Rational(5, 4))/sqrt(5), sqrt(3)/2)",
])

_add("bac-c-2005-sn-math-ex2", FN, r"""
$n \in \mathbb{N}^*$ ; $f_n(x) = \dfrac{\ln x}{x^n}$ ; $x \in ]0 ; +\infty[$.

**1.** $f_n'(x) = \dfrac{x^{n-1} - nx^{n-1}\ln x}{x^{2n}} = \dfrac{x^{n-1}(1 - n\ln x)}{x^{2n}}$ ; $f_n'(x) = \dfrac{1 - n\ln x}{x^{n+1}}$ ; $f_n'(x) = 0 \iff 1 - n\ln x = 0 \iff x = e^{\frac{1}{n}}$.

- Limites aux bornes : $\lim\limits_{x \to 0^+} f_n(x) = -\infty$ ; $\lim\limits_{x \to +\infty} f_n(x) = 0$.

- Tableau de variations :

| $x$ | $0$ | | $e^{\frac{1}{n}}$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f_n'(x)$ | | $+$ | $0$ | $-$ | |
| $f_n(x)$ | $-\infty$ | $\nearrow$ | $\dfrac{1}{ne}$ | $\searrow$ | $0$ |

**2. a)** $C_{n+1} \cap C_n$ : $\begin{cases} y = f_{n+1}(x) = \dfrac{\ln x}{x^{n+1}} \\ y = f_n(x) = \dfrac{\ln x}{x^n} \end{cases} \iff \dfrac{\ln x}{x^{n+1}} = \dfrac{\ln x}{x^n} \iff \dfrac{\ln x}{x^{n+1}} - \dfrac{\ln x}{x^n} = 0 \iff \dfrac{(\ln x)(1 - x)}{x^{n+1}} = 0$

$\iff x = 1$ ; $f_n(1) = 0$. Donc toutes les courbes $(C_n)$ passent par un point fixe $A(1 ; 0)$.

$f_n'(1) = 1$ et $f_{n+1}'(1) = \lim\limits_{x \to 1} \dfrac{f_{n+1}(x) - f_{n+1}(1)}{x - 1} = \lim\limits_{x \to 1} \dfrac{\ln x}{x - 1} \times \dfrac{1}{x^{n+1}} = 1$

$\Rightarrow \begin{cases} f_n'(1) = f_{n+1}'(1) = 1 \\ f_n(1) = f_{n+1}(1) = 0 \end{cases}$ Donc les courbes $(C_n)$ admettent la même tangente $y = x - 1$ en $A(1 ; 0)$.

**b)** $f_{n+1}(x) - f_n(x) = \dfrac{(\ln x)(1 - x)}{x^{n+1}} \leq 0$ ($\ln x$ et $1 - x$ sont de signes contraires) $\Rightarrow C_n$ est au-dessus de $C_{n+1}$ (elles se coupent seulement en $A$).

**c)** $M_n\left(e^{\frac{1}{n}} ; \dfrac{1}{ne}\right)$ ; on pose $X = e^{\frac{1}{n}}$ et $Y = \dfrac{1}{ne}$ $\Rightarrow \ln X = \dfrac{1}{n} \Rightarrow Y = \dfrac{\ln X}{e}$.

Donc les points $M_n$ sont situés sur la branche de la courbe d'équation $y = \dfrac{\ln x}{e}$ correspondant à $x \in ]1 ; e]$.

**3.** Représentation de $C_3$ : maximum $\dfrac{1}{3e}$ en $x = e^{\frac{1}{3}}$, tangente $y = x - 1$ en $A(1 ; 0)$, asymptotes $x = 0$ et $y = 0$ (figure du corrigé non reproduite).

**4. a)** $f$ est décroissante sur $\left[e^{\frac{1}{3}} ; +\infty\right[$ ; $\forall k \geq 2$, $[k ; k + 1] \subset \left[e^{\frac{1}{3}} ; +\infty\right[$ $\Rightarrow \forall x \in [k ; k + 1]$, $f(k + 1) \leq f(x) \leq f(k)$ $\Rightarrow$

$$\int_k^{k+1} f(k + 1)\,dx \leq \int_k^{k+1} f(x)\,dx \leq \int_k^{k+1} f(k)\,dx \iff f(k + 1) \leq \int_k^{k+1} f(x)\,dx \leq f(k).$$

**b)** On a : $f(3) \leq \displaystyle\int_2^3 f(x)\,dx \leq f(2)$ ; $f(4) \leq \displaystyle\int_3^4 f(x)\,dx \leq f(3)$ ; $\ldots$ ; $f(n) \leq \displaystyle\int_{n-1}^{n} f(x)\,dx \leq f(n - 1)$.

En additionnant membre à membre : $S_n - f(2) \leq \displaystyle\int_2^n f(x)\,dx \leq S_n - f(n)$

$\iff S_n - \dfrac{\ln 2}{8} \leq \displaystyle\int_2^n f(x)\,dx \leq S_n - \dfrac{\ln n}{n^3}$, $\forall n \geq 2$ (pour $n = 2$ les trois membres sont nuls).

**c)** $\displaystyle\int_2^n f(x)\,dx \leq S_n - \dfrac{\ln n}{n^3} \iff \int_2^n f(x)\,dx + \dfrac{\ln n}{n^3} \leq S_n$ ;

- $S_n - \dfrac{\ln 2}{8} \leq \displaystyle\int_2^n f(x)\,dx \iff S_n \leq \int_2^n f(x)\,dx + \dfrac{\ln 2}{8}$ ;

donc $\forall n \geq 2$, on a : $\displaystyle\int_2^n f(x)\,dx + \dfrac{\ln n}{n^3} \leq S_n \leq \int_2^n f(x)\,dx + \dfrac{\ln 2}{8}$.

**d)** $\displaystyle\int_2^n f(x)\,dx = \int_2^n \dfrac{\ln x}{x^3}\,dx$ ; on pose : $\begin{cases} u(x) = \ln x \\ v'(x) = \dfrac{1}{x^3} \end{cases} \Rightarrow \begin{cases} u'(x) = \dfrac{1}{x} \\ v(x) = \dfrac{-1}{2x^2} \end{cases} \Rightarrow$

$$\int_2^n f(x)\,dx = \left[\dfrac{-\ln x}{2x^2}\right]_2^n - \int_2^n \dfrac{-1}{2x^3}\,dx = \dfrac{-\ln n}{2n^2} + \dfrac{\ln 2}{8} + \dfrac{1}{2}\int_2^n \dfrac{1}{x^3}\,dx = \dfrac{-\ln n}{2n^2} + \dfrac{\ln 2}{8} - \dfrac{1}{4n^2} + \dfrac{1}{16}$$

$\lim\limits_{n \to +\infty} \displaystyle\int_2^n f(x)\,dx = \dfrac{1 + 2\ln 2}{16}$ et $\lim\limits_{n \to +\infty} \dfrac{\ln n}{n^3} = 0$.

$(S_n)$ est croissante ($S_{n+1} - S_n = f(n + 1) > 0$) et, comme $\displaystyle\int_2^n f(x)\,dx \leq \dfrac{1 + 2\ln 2}{16}$ ($f \geq 0$ sur $[2 ; +\infty[$, l'intégrale croît vers sa limite), elle est majorée par $\dfrac{1 + 2\ln 2}{16} + \dfrac{\ln 2}{8}$ : alors $(S_n)$ est convergente.

**e)** Par passage à la limite dans c) : $\dfrac{1 + 2\ln 2}{16} \leq \lambda \leq \dfrac{1 + 2\ln 2}{16} + \dfrac{\ln 2}{8}$

$$\iff \dfrac{2\ln e^{\frac{1}{2}} + 2\ln 2}{16} \leq \lambda \leq \dfrac{1 + 4\ln 2}{16} \iff \dfrac{\ln(2\sqrt{e})}{8} \leq \lambda \leq \dfrac{\ln(4\sqrt{e})}{8}.$$

Les inégalités sont strictes : $f$ étant strictement décroissante sur $[2 ; +\infty[$, celles de a) sont strictes ; la suite $d_n = S_n - \displaystyle\int_2^n f(x)\,dx$ est donc strictement décroissante ($d_{n+1} - d_n = f(n + 1) - \int_n^{n+1} f < 0$), d'où $\lambda - \dfrac{1 + 2\ln 2}{16} = \lim d_n < d_2 = \dfrac{\ln 2}{8}$ ; et la suite $e_n = d_n - f(n)$ est strictement croissante ($e_{n+1} - e_n = f(n) - \int_n^{n+1} f > 0$), d'où $\lambda - \dfrac{1 + 2\ln 2}{16} = \lim e_n > e_2 = 0$.

Donc $\dfrac{\ln(2\sqrt{e})}{8} < \lambda < \dfrac{\ln(4\sqrt{e})}{8}$.
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 142-143). Erreurs du corrigé corrigées : en 2.c) il conclut que les M_n sont sur la courbe « Y = 1/(nXⁿ) », "
           "qui dépend encore de n ; de X = e^(1/n) on tire n = 1/ln X, d'où Y = (ln X)/e ; en 4.d) il justifie la convergence par « encadrée par 2 suites convergentes », "
           "ce qui ne suffit pas : (S_n) est croissante et majorée. Coquilles : en 4.b) « ∫₂³ » et « ∀n ≥ 1 » pour ∫₂ⁿ et n ≥ 2 ; en 4.d) « −ln n/(2n³) » pour −ln n/(2n²). "
           "Complément : en 4.e) le corrigé obtient des inégalités larges, l'énoncé les demande strictes ; la stricte inégalité est justifiée. λ ≈ 0,198."),
   checks=[
    "same(diff(log(x)/x**4, x), (1 - 4*log(x))/x**5) and close(log(exp(Rational(1, 4)))/exp(Rational(1, 4))**4, 1/(4*E))",
    "same(log(x)/x**5 - log(x)/x**4, log(x)*(1 - x)/x**5) and close(diff(log(x)/x**6, x).subs(x, 1), 1)",
    "all(close(1/(k*E), log(exp(Rational(1, k)))/E) for k in [1, 2, 5])",
    "integ(log(x)/x**3, 2, 7, -log(7)/(2*49) + log(2)/8 - Rational(1, 4*49) + Rational(1, 16)) and integ(log(x)/x**3, 2, oo, (1 + 2*log(2))/16)",
    "close(log(2*sqrt(E))/8, (1 + 2*log(2))/16) and close(log(4*sqrt(E))/8, (1 + 4*log(2))/16)",
    "(lambda lam: (1 + 2*log(2))/16 < lam < (1 + 4*log(2))/16)(Sum(log(n)/n**3, (n, 2, oo)).evalf(20))",
])

_add("bac-c-2005-sn-math-ex3", SIM, r"""
**Partie A**

**1.** Figure illustrant les données : le carré $ABCD$, le point $M$ de $[AC]$, ses projetés $E$, $F$, $G$, $H$, les droites $(DM)$, $(CE)$, $(AF)$ concourantes en $P$, et le point $\Omega$ (figure du corrigé non reproduite).

**2. a)** $h_1\big((AD)\big)$ est la droite passant par $F = h_1(A)$ et parallèle à $(AD)$, donc $h_1\big((AD)\big) = (CB)$.

**b)** $h_2\big((BC)\big)$ est la droite passant par $E = h_2(C)$ et parallèle à $(BC)$ : $h_2\big((BC)\big) = (EG)$.

**c)** $h_2 \circ h_1\big((AD)\big) = h_2\big((BC)\big) = (EG)$.

**d)** $h_1 \circ h_2\big((DC)\big) = h_1\big((AB)\big) = (FH)$ ($h_2\big((DC)\big)$ est la parallèle à $(DC)$ passant par $E$, c'est-à-dire $(AB)$, et $h_1\big((AB)\big)$ est la parallèle à $(AB)$ passant par $F$, c'est-à-dire $(FH)$).

**e)** $h_2 \circ h_1 = h_1 \circ h_2$ ($h_1$ et $h_2$ ont le même centre). Donc : $h_1 \circ h_2$ : $\begin{cases} (AD) \to (EG) \\ (DC) \to (FH) \end{cases} \Rightarrow h_1 \circ h_2\big((AD) \cap (DC)\big) = (EG) \cap (FH)$

$\Rightarrow h_1 \circ h_2(D) = M$. Or $h_1 \circ h_2$ est une homothétie de centre $P$ ; alors $P \in (DM)$.

Conclusion : les droites $(DM)$, $(CE)$ et $(AF)$ sont concourantes $\forall M \in [AC]$.

**3. a)** $\overrightarrow{DE} = \overrightarrow{DA} + \overrightarrow{AE} \Rightarrow \varphi(\overrightarrow{DE}) = \varphi(\overrightarrow{DA}) + \varphi(\overrightarrow{AE}) = \overrightarrow{DC} + \overrightarrow{AH} = \overrightarrow{AB} + \overrightarrow{AH} = \overrightarrow{AF}$ ;

$\varphi(\overrightarrow{DE}) = \overrightarrow{AF} \iff \begin{cases} \left\|\overrightarrow{DE}\right\| = \left\|\overrightarrow{AF}\right\| \\ (\overrightarrow{DE}, \overrightarrow{AF}) = \dfrac{\pi}{2}\ (2\pi) \end{cases} \Rightarrow (DE) \perp (AF)$.

**b)** $\varphi(\overrightarrow{DF}) = \varphi(\overrightarrow{DC} + \overrightarrow{CF}) = \varphi(\overrightarrow{DC}) + \varphi(\overrightarrow{CF}) = \varphi(\overrightarrow{AB}) + \varphi(\overrightarrow{GM}) = \overrightarrow{AD} + \overrightarrow{GC} = \overrightarrow{EG} + \overrightarrow{GC} = \overrightarrow{EC}$ $\Rightarrow \varphi(\overrightarrow{DF}) = \overrightarrow{EC}$ ;

- $\varphi(\overrightarrow{DM}) = \varphi(\overrightarrow{DG} + \overrightarrow{GM}) = \varphi(\overrightarrow{DG}) + \varphi(\overrightarrow{GM}) = \varphi(\overrightarrow{AE}) + \overrightarrow{GC} = \overrightarrow{AH} + \overrightarrow{GC} = \overrightarrow{EM} + \overrightarrow{MF} = \overrightarrow{EF}$ $\Rightarrow \varphi(\overrightarrow{DM}) = \overrightarrow{EF}$ ;

- $\varphi(\overrightarrow{DF}) = \overrightarrow{EC} \Rightarrow (DF) \perp (EC)$ ;
- $\varphi(\overrightarrow{DM}) = \overrightarrow{EF} \Rightarrow (DM) \perp (EF)$ ;
- $(FA) \perp (DE) \Rightarrow (FA)$ est la hauteur issue de $F$ dans le triangle $FED$ ;
- $(EC) \perp (DF) \Rightarrow (EC)$ est la hauteur issue de $E$ dans le triangle $FED$ ;
- $(DM) \perp (EF) \Rightarrow (DM)$ est la hauteur issue de $D$ dans le triangle $FED$.

Donc pour tout $M$ de $[AC]$, les droites $(FA)$, $(EC)$ et $(DM)$ sont les hauteurs issues de $F$, $E$ et $D$ du triangle $FED$ ; alors $(FA)$, $(EC)$ et $(DM)$ sont concourantes en un seul point, qui est l'orthocentre du triangle $FED$.

**4.** On considère la réflexion $S_{(AC)}$ ; elle échange $B$ et $D$, $E$ et $H$, $F$ et $G$, et laisse fixes $A$, $C$ et $M$ ; on a :

$$S_{(AC)} : \begin{cases} (DM) \to (BM) \\ (CE) \to (CH) \\ (AF) \to (AG) \end{cases}$$

$(DM)$, $(CE)$ et $(AF)$ sont concourantes $\Rightarrow (BM)$, $(CH)$ et $(AG)$ sont concourantes.

**Partie B**

**1. a)** $\Omega \neq M$ et $\Omega \neq F$ ; donc il existe une unique similitude directe $s$ de centre $\Omega$ qui transforme $M$ en $F$.

**b)** L'angle de $s$ : $(\overrightarrow{\Omega M}, \overrightarrow{\Omega F}) = -\dfrac{\pi}{2}\ (2\pi)$ (car $(DM) \perp (EF)$).

$s$ : $\begin{cases} (EF) \to (DM) \\ (EM) \to (FM) \end{cases}$ (l'image de $(EF)$, qui passe par $\Omega$, est la perpendiculaire à $(EF)$ en $\Omega$, c'est-à-dire $(DM)$ ; l'image de $(EM)$ est la perpendiculaire à $(EM)$ passant par $s(M) = F$, c'est-à-dire $(FM)$) $\Rightarrow$

$s\big((EF) \cap (EM)\big) = (DM) \cap (FM) \Rightarrow s(E) = M$.

**2.** L'image du carré $AEMH$ est le carré $GMFC$, c'est-à-dire : $s$ : $\begin{cases} A \to G \\ E \to M \\ M \to F \\ H \to C \end{cases}$

**3.** $s(M) = F \Rightarrow (\overrightarrow{\Omega M}, \overrightarrow{\Omega F}) = -\dfrac{\pi}{2}\ (2\pi) \Rightarrow \Omega \in \Gamma_1$ ;

$s(E) = M \Rightarrow (\overrightarrow{\Omega E}, \overrightarrow{\Omega M}) = -\dfrac{\pi}{2}\ (2\pi) \Rightarrow \Omega \in \Gamma_2$ ;

$s(A) = G \Rightarrow (\overrightarrow{\Omega A}, \overrightarrow{\Omega G}) = -\dfrac{\pi}{2}\ (2\pi) \Rightarrow \Omega \in \Gamma_3$ ;

$s(H) = C \Rightarrow (\overrightarrow{\Omega H}, \overrightarrow{\Omega C}) = -\dfrac{\pi}{2}\ (2\pi) \Rightarrow \Omega \in \Gamma_4$.

Donc $\forall M$ de $[AC]$, les cercles $\Gamma_1$, $\Gamma_2$, $\Gamma_3$ et $\Gamma_4$ sont concourants en $\Omega$.

**4.** $S_{(AC)}$ : $\begin{cases} [FM] \to [GM] \\ [ME] \to [MH] \\ [GA] \to [FA] \\ [CH] \to [CE] \end{cases}$

Donc les cercles de diamètres $[GM]$, $[MH]$, $[FA]$ et $[CE]$ restent concourants (en $S_{(AC)}(\Omega)$) quelle que soit la position de $M$ sur $[AC]$.

**Partie C**

**1.** Figure illustrant les données et répondant à certaines questions (figure du corrigé non reproduite).

$O_2I = IO_1 = O_1J = JO_2 = \dfrac{1}{2}AB$ ; $\overrightarrow{O_2I} = \dfrac{1}{2}\overrightarrow{AB}$ et $\overrightarrow{IO_1} = \dfrac{1}{2}\overrightarrow{BC}$ ; $(AB) \perp (BC) \Rightarrow (O_2I) \perp (IO_1) \Rightarrow O_2IO_1J$ est un carré.

$2^{\text{e}}$ méthode : on considère l'homothétie $h_{\left(M ; \frac{1}{2}\right)}$ ; on a $h$ : $\begin{cases} A \to O_2 \\ B \to I \\ C \to O_1 \\ D \to J \end{cases}$ ; $ABCD$ est un carré $\Rightarrow O_2IO_1J$ est un carré ; puis

$$\text{Aire}(O_2IO_1J) = \dfrac{1}{4} \times \text{Aire}(ABCD) = \dfrac{a^2}{4},$$

constante quelle que soit la position de $M$ sur $[AC]$.

**2.** $h'_{\left(D ; \frac{1}{2}\right)}$ : $M \mapsto J$ ; donc si $M$ décrit $[AC]$ (privé de $A$ et $C$), alors le lieu géométrique du point $J$ est le segment $[A'C']$ privé de ses extrémités, avec $A' = [D * A]$ et $C' = [D * C]$.

**3. a)** Soit $O = [A * C]$. La rotation $r_{\left(O ; \frac{\pi}{2}\right)}$ transforme $G$ en $H$ ($OG = OH$ et $(\overrightarrow{OG}, \overrightarrow{OH}) = \dfrac{\pi}{2}$) et la rotation $r'_{\left(S ; \frac{\pi}{2}\right)}$ transforme $G$ en $H$ ($SGTH$ est un carré direct) ; alors $S = O$ : $S$ est le centre du carré $ABCD$, fixe.

**b)** Le centre du carré $SGTH$ est le milieu de $[GH]$, c'est-à-dire $J$ ($GH$ et $DM$ sont les diagonales du rectangle $DGMH$) ; donc $T = S_J(S)$, c'est-à-dire $T = h_{(O ; 2)}(J)$.

Soit $A'' = S_{A'}(S)$ et $C'' = S_{C'}(S)$ ; alors le lieu géométrique de $T$ est le segment $[A''C'']$ (image de $[A'C']$ par $h_{(O ; 2)}$), privé de ses extrémités.

**4. a)** $HG^2 = HM^2 + GM^2 = x^2 + (a - x)^2$ ; $\quad \text{Aire}(SGTH) = SG^2 = \left(\dfrac{HG}{\sqrt{2}}\right)^2 = \dfrac{1}{2}\big(x^2 + (a - x)^2\big)$.

**b)** Le sommet $J$ du carré $O_2IO_1J$ est le centre du carré $SGTH$, et l'angle droit du carré $O_2IO_1J$ en $J$ découpe dans $SGTH$ une partie de même aire que le triangle $JSG$ (un quart du carré) :

$$f(x) = \text{Aire}(JSG) = \dfrac{1}{4}\text{Aire}(SGTH) \iff f(x) = \dfrac{1}{8}\big(x^2 + (a - x)^2\big).$$

**c)** $f'(x) = \dfrac{1}{8}\big(2x - 2(a - x)\big) = \dfrac{1}{8}(4x - 2a)$ ; $f'(x) = 0 \iff x = \dfrac{a}{2}$.

- Tableau de variations :

| $x$ | $0$ | | $\dfrac{a}{2}$ | | $a$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $\dfrac{a^2}{8}$ | $\searrow$ | $\dfrac{a^2}{16}$ | $\nearrow$ | $\dfrac{a^2}{8}$ |

$f$ est minimale lorsque $x = \dfrac{a}{2}$, c'est-à-dire $M = [A * C]$.

**Partie D**

**1. a)** Figure illustrant les données et répondant à certaines questions (figure du corrigé non reproduite).

Le foyer de $\mathcal{P}$ est le point $A$ ($H$ est le milieu de $[AD]$, et $D$ est le projeté de $H$ sur la directrice $(CD)$) ; $BA = BC = d\big(B ; (CD)\big) \Rightarrow B \in \mathcal{P}$.

**b)** $MA + MB = 2MA = AC = \sqrt{2}\,a \Rightarrow M \in \mathcal{E}$ ; $(ME) \perp (AB)$ ($E$ est le milieu de $[AB]$, centre de $\mathcal{E}$) $\Rightarrow M$ est un sommet de $\mathcal{E}$.

Le $2^{\text{e}}$ sommet du petit axe est le symétrique de $M$ par rapport à $(AB)$.

Les sommets de l'axe focal sont les points d'intersection de la droite $(AB)$ avec le cercle de centre $E = [A * B]$ et de rayon $MA = \dfrac{a}{\sqrt{2}}$ (demi-grand axe) (voir figure).

**2.** $(FH)$ = médiatrice de $[AD]$ $\Rightarrow (FH)$ est tangente à $\mathcal{P}$ en $H$.

$(FH)$ passe par $M$ et est parallèle à $(AB)$ $\Rightarrow (FH)$ est tangente à $\mathcal{E}$ en $M$. Donc $(FH)$ est une tangente commune à $\mathcal{P}$ et à $\mathcal{E}$.

**3. a)** Soit $A'$ le symétrique de $A$ par rapport à $\Delta$ ($A' \in (DC)$, car $A' = S_F(A)$ et $F$ est à mi-hauteur) $\Rightarrow \Delta$ = médiatrice de $[AA']$.

Soit $A_0$ le point d'intersection de $\Delta$ avec la perpendiculaire en $A'$ à $(DC)$ ; on a $A_0A = A_0A'$ = distance de $A_0$ à $(DC)$, donc $A_0 \in \mathcal{P}$, alors $\Delta$ est tangente à $\mathcal{P}$ en $A_0$.

**b)** $(ABA'C)$ est un parallélogramme $\Rightarrow (BA') \parallel (AC)$. D'autre part $(BN) \perp (DB)$ et $(AC) \perp (DB) \Rightarrow (BN) \parallel (AC) \Rightarrow (BA') \parallel (BN) \iff N \in (BA')$.

De plus on a : $BA' = AC = a\sqrt{2}$ ; or $BA' = NB + NA'$ et $NA' = NA$ ; donc $NA + NB = a\sqrt{2} \Rightarrow N \in \mathcal{E}$.

Encore : $\widehat{A'NF} = \widehat{FNA}$ car $\Delta$ = médiatrice de $[AA']$, et $\widehat{A_0NB} = \widehat{A'NF}$ (angles opposés par le sommet) $\Rightarrow \widehat{A_0NB} = \widehat{FNA}$ $\Rightarrow \Delta$ est la bissectrice extérieure de l'angle $(\overrightarrow{NA}, \overrightarrow{NB}) \Rightarrow \Delta$ est tangente à $\mathcal{E}$ en $N$.

**c)** Voir la figure précédente.
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 143-145). Erreur du corrigé corrigée : en B.4) il écrit [FM] → [GH] ; la réflexion d'axe (AC) envoie F sur G et fixe M, "
           "donc [FM] → [GM], et le cercle concourant est celui de diamètre [GM] (vérifié : le cercle de diamètre [GH] ne passe pas par le point commun). "
           "Coquilles : en A.4) « (AE) → (AG) » et « (SE) » pour (AF) → (AG) et (CE) ; en C.4.a) « (x² + (a − x))² » pour x² + (a − x)² ; le tableau de C.4.c) finit en « +∞ » au lieu de a. "
           "Compléments : la justification des images de droites en A.2.d) et B.1.b), l'action de S(AC) en A.4), le centre J de SGTH et l'homothétie h(O ; 2) en C.3.b), "
           "la justification de f(x) = ¼ Aire(SGTH) en C.4.b) (aire de la partie commune vérifiée par le calcul), les extrémités exclues des lieux en C.2) et C.3.b), le foyer A en D.1.a). "
           "Contrôlé sur A = 0, B = 1, C = 1 + i, D = i, M = (m ; m)."),
   checks=[
    "(lambda m: close(I*(m - I), 1 + m*I) and close(I*(1 + m*I - I), 1 + I - m) and close(I*(m + m*I - I), 1 + m*I - m))(Rational(3, 10))",
    "(lambda m: (lambda Om: close(arg((1 + m*I - Om)/(m + m*I - Om)), -pi/2) and close(Om + (1 + m*I - Om)/(m + m*I - Om)*(m - Om), m + m*I) and close(Om + (1 + m*I - Om)/(m + m*I - Om)*(0 - Om), m + I) and close(Om + (1 + m*I - Om)/(m + m*I - Om)*(m*I - Om), 1 + I))((lambda P: P.x + I*P.y)(Line(Point(0, 1), Point(m, m)).intersection(Line(Point(m, 0), Point(1, m)))[0])))(Rational(3, 10))",
    "(lambda m: (lambda W: close(Abs(W - (m + I + m + m*I)/2), Abs(m + I - m - m*I)/2) and close(Abs(W - (m + m*I + m*I)/2), Abs(m + m*I - m*I)/2) and close(Abs(W - (1 + m*I)/2), Abs(1 + m*I)/2) and close(Abs(W - (1 + I + m)/2), Abs(1 + I - m)/2) and not close(Abs(W - (m + I + m*I)/2), Abs(m + I - m*I)/2))((lambda P: P.y + I*P.x)(Line(Point(0, 1), Point(m, m)).intersection(Line(Point(m, 0), Point(1, m)))[0])))(Rational(3, 10))",
    "(lambda m: close(I*((m + I) - (1 + I)/2) + (1 + I)/2, m*I) and close(((m + I) + m*I)/2, (I + m + m*I)/2) and close((m + I) + m*I - (1 + I)/2, 2*(I + m + m*I)/2 - (1 + I)/2))(Rational(3, 10))",
    "same((x**2 + (1 - x)**2)/8, ((x**2 + (1 - x)**2)/2)/4) and same(diff((x**2 + (1 - x)**2)/8, x), (4*x - 2)/8)",
    "close(Abs(2 - Rational(3, 2)*I), 1 - (-Rational(3, 2))) and close(Abs(Rational(7, 6) + I/6) + Abs(Rational(7, 6) + I/6 - 1), sqrt(2)) and close(2 + (-Rational(3, 2))/2, Rational(5, 4))",
])

_add("bac-c-2005-sc-math-ex1", CPLX, r"""
$(E)$ : $z^2 - 2z + 1 - e^{2i\theta} = 0$ ; $\theta \in [0 ; 2\pi[$.

**1. a)** $\Delta' = 1 - (1 - e^{2i\theta}) = e^{2i\theta} = (e^{i\theta})^2$ (soit $\Delta = 4 - 4(1 - e^{2i\theta}) = 4e^{2i\theta} = (2e^{i\theta})^2$) ;

$$z_1 = \dfrac{2 + 2e^{i\theta}}{2} = 1 + e^{i\theta}\ ;\quad z_2 = \dfrac{2 - 2e^{i\theta}}{2} = 1 - e^{i\theta}.$$

**b)** $z_1 = 1 + e^{i\theta} = 2\cos\left(\dfrac{\theta}{2}\right)e^{i\frac{\theta}{2}}$ ; $\quad z_2 = 1 - e^{i\theta} = -2i\sin\left(\dfrac{\theta}{2}\right)e^{i\frac{\theta}{2}} = 2\sin\left(\dfrac{\theta}{2}\right)e^{i\left(\frac{\theta}{2} - \frac{\pi}{2}\right)}$.

Si $\theta = \pi \Rightarrow z_1 = 0$ ; si $\theta = 0 \Rightarrow z_2 = 0$ (pas d'argument). Donc :

- pour $z_1$ : $|z_1| = 2\cos\dfrac{\theta}{2}$ et $\arg z_1 = \dfrac{\theta}{2}\ (2\pi)$ si $0 \leq \theta < \pi$ ; $\quad |z_1| = -2\cos\dfrac{\theta}{2}$ et $\arg z_1 = \dfrac{\theta}{2} + \pi\ (2\pi)$ si $\pi < \theta < 2\pi$ ;
- pour $z_2$ : $|z_2| = 2\sin\dfrac{\theta}{2}$ et $\arg z_2 = \dfrac{\theta}{2} - \dfrac{\pi}{2}\ (2\pi)$ si $0 < \theta < 2\pi$ ($\sin\dfrac{\theta}{2} > 0$).

**2. a)** $M_1 \to z_1 = 1 + e^{i\theta}$ ; $M_2 \to z_2 = 1 - e^{i\theta}$. Soit $A$ le point d'affixe $1$.

$AM_1 = |z_1 - 1| = |e^{i\theta}| = 1$ ; $\quad AM_2 = |z_2 - 1| = |-e^{i\theta}| = 1$.

Donc si $\theta$ décrit $[0 ; 2\pi[$, alors $M_1$ et $M_2$ décrivent un cercle $\Gamma$ de centre $A(1 ; 0)$ et de rayon $1$.

$\dfrac{z_1 + z_2}{2} = 1 \Rightarrow A = [M_1 * M_2]$, alors $(M_1M_2)$ passe par le point fixe $A$.

**b)** Si $\theta = \dfrac{\pi}{3}$ : $z_1 = \dfrac{3}{2} + i\dfrac{\sqrt{3}}{2}$ ; $z_2 = \dfrac{1}{2} - i\dfrac{\sqrt{3}}{2}$ ($M_1$ et $M_2$ sont diamétralement opposés sur $\Gamma$ ; figure du corrigé non reproduite).

**3.** $(E_n)$ : $(z - 1)^n - e^{2i\theta} = 0$ ; $\theta \in [0 ; 2\pi[$.

**a)** $(z - 1)^n = e^{2i\theta}$ ; soit $w = z - 1 \iff z = w + 1$, d'où $w^n = e^{2i\theta}$. On pose $w = re^{i\alpha}$, $r > 0$ et $\alpha \in \mathbb{R}$ ; $w^n = r^ne^{in\alpha}$. Donc

$$w^n = e^{2i\theta} \iff r^ne^{in\alpha} = e^{2i\theta} \iff \begin{cases} r^n = 1 \\ n\alpha = 2\theta + 2k\pi\ ;\ k \in \mathbb{Z} \end{cases} \iff \begin{cases} r = 1 \\ \alpha = \dfrac{2\theta}{n} + \dfrac{2k\pi}{n}\ ;\ 0 \leq k \leq n - 1 \end{cases}$$

$\iff w = e^{i\left(\frac{2\theta}{n} + \frac{2k\pi}{n}\right)}$ ; $0 \leq k \leq n - 1 \iff z = 1 + e^{i\left(\frac{2\theta}{n} + \frac{2k\pi}{n}\right)}$ ; $0 \leq k \leq n - 1$.

Conclusion : les solutions de $(E_n)$ sont les nombres $z_k = 1 + e^{i\left(\frac{2\theta}{n} + \frac{2k\pi}{n}\right)}$ ; $0 \leq k \leq n - 1$.

**b)** $z_0 + z_1 + \cdots + z_{n-1} = 1 + e^{i\frac{2\theta}{n}} + 1 + e^{i\frac{2\theta}{n}}e^{i\frac{2\pi}{n}} + \cdots + 1 + e^{i\frac{2\theta}{n}}e^{i\frac{2(n-1)\pi}{n}}$

$$= n + e^{i\frac{2\theta}{n}}\left(1 + e^{i\frac{2\pi}{n}} + \left(e^{i\frac{2\pi}{n}}\right)^2 + \cdots + \left(e^{i\frac{2\pi}{n}}\right)^{n-1}\right) = n + e^{i\frac{2\theta}{n}}\left(\dfrac{1 - \left(e^{i\frac{2\pi}{n}}\right)^n}{1 - e^{i\frac{2\pi}{n}}}\right) = n + 0 = n$$

(car $e^{i\frac{2\pi}{n}} \neq 1$ et $\left(e^{i\frac{2\pi}{n}}\right)^n = 1$). D'où $z_0 + z_1 + \cdots + z_{n-1} = n$.

**c)** $M_k$ : $z_k = 1 + e^{i\left(\frac{2\theta}{n} + \frac{2k\pi}{n}\right)}$ ; $AM_k = |z_k - 1| = \left|e^{i\left(\frac{2\theta}{n} + \frac{2k\pi}{n}\right)}\right| = 1 \iff M_k \in \Gamma$.

**d)** $S_n = M_0M_1 + M_1M_2 + \cdots + M_{n-1}M_n$ (avec $M_n = M_0$, car $z_n = z_0$) ;

$$M_{k-1}M_k = |z_k - z_{k-1}| = \left|e^{i\frac{2\theta}{n}}\left(e^{i\frac{2k\pi}{n}} - e^{i\frac{2(k-1)\pi}{n}}\right)\right| = \left|e^{i\frac{2\theta}{n}}\right|\left|e^{i\frac{2k\pi}{n}}\left(1 - e^{-i\frac{2\pi}{n}}\right)\right| = \left|2i\sin\dfrac{\pi}{n}\,e^{-i\frac{\pi}{n}}\right| = 2\sin\dfrac{\pi}{n}$$

$\Rightarrow S_n = M_0M_1 + M_1M_2 + \cdots + M_{n-1}M_n = 2\sin\dfrac{\pi}{n} + 2\sin\dfrac{\pi}{n} + \cdots + 2\sin\dfrac{\pi}{n}$ ($n$ termes)

$$\Rightarrow S_n = 2n\sin\dfrac{\pi}{n} \Rightarrow \lim_{n \to +\infty} 2n\sin\dfrac{\pi}{n} = \lim_{n \to +\infty} 2\pi\dfrac{\sin\frac{\pi}{n}}{\frac{\pi}{n}} = 2\pi.$$

- Interprétation : $S_n$ est le périmètre du polygone régulier $M_0M_1\ldots M_{n-1}$ inscrit dans $\Gamma$ ; lorsque $n$ est assez grand, il tend vers le périmètre $2\pi$ du cercle $\Gamma(A ; 1)$.
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 146). Erreurs du corrigé corrigées : en 2.b) il écrit deux fois « z₁ » et donne z = 3/2 − i√3/2 pour la seconde solution ; "
           "z₂ = 1 − e^{iπ/3} = 1/2 − i√3/2 (c'est le point placé sur sa figure). Coquilles : l'équation recopiée « z² + 2z + … » (l'énoncé et le calcul portent sur z² − 2z + …) ; "
           "en 1.b) « π < θ ≤ 2π » pour π < θ < 2π. Complément : la ligne sur z₂ que le corrigé laisse en pointillés, et le polygone régulier dans l'interprétation de 3.d)."),
   checks=[
    "(lambda s: close((1 + exp(I*s))**2 - 2*(1 + exp(I*s)) + 1 - exp(2*I*s), 0) and close((1 - exp(I*s))**2 - 2*(1 - exp(I*s)) + 1 - exp(2*I*s), 0))(Rational(7, 5))",
    "(lambda s: close(1 + exp(I*s), 2*cos(s/2)*exp(I*s/2)) and close(1 - exp(I*s), 2*sin(s/2)*exp(I*(s/2 - pi/2))))(Rational(7, 5))",
    "close(1 + exp(I*pi/3), Rational(3, 2) + I*sqrt(3)/2) and close(1 - exp(I*pi/3), Rational(1, 2) - I*sqrt(3)/2)",
    "(lambda s, m: close(sum(1 + exp(I*(2*s + 2*k*pi)/m) for k in range(m)), m) and all(close((exp(I*(2*s + 2*k*pi)/m))**m, exp(2*I*s)) for k in range(m)))(Rational(7, 5), 7)",
    "(lambda s, m: close(sum(Abs(exp(I*(2*s + 2*k*pi)/m) - exp(I*(2*s + 2*(k - 1)*pi)/m)) for k in range(1, m + 1)), 2*m*sin(pi/m)))(Rational(7, 5), 7) and lim(2*sin(pi*x)/x, 0, 2*pi)",
])

_add("bac-c-2005-sc-math-ex2", SIM, r"""
**1. a)** Figure illustrant les données et répondant à certaines questions : le triangle $ABC$, les points $I$, $J$, $K$, $D$, $F$, le cercle $\Gamma_1$ de diamètre $[BC]$ et le cercle de diamètre $[JD]$ (figure du corrigé non reproduite).

**b)** $r(B) = C$ ; $r(J) = D$ (car $AJ = AD = \dfrac{AB}{2}$ et $(\overrightarrow{AJ}, \overrightarrow{AD}) = \dfrac{\pi}{2}$) $\Rightarrow \begin{cases} BJ = CD \\ (\overrightarrow{BJ}, \overrightarrow{CD}) = \dfrac{\pi}{2}\ (2\pi) \end{cases} \Rightarrow (BJ) \perp (CD)$.

**c)** $s = s_{\left(A ; \frac{\pi}{2} ; \frac{1}{2}\right)}$ ; $s(B) = J$ et $s(C) = D$ $\Rightarrow \begin{cases} JD = \dfrac{1}{2}BC \\ (\overrightarrow{BC}, \overrightarrow{JD}) = \dfrac{\pi}{2}\ (2\pi) \end{cases} \Rightarrow (BC) \perp (JD)$.

**d)** $(BJ) \perp (CD) \Rightarrow (BJ)$ est la hauteur issue de $B$ dans le triangle $BCD$.

- $(DJ) \perp (BC) \Rightarrow (DJ)$ est la hauteur issue de $D$ dans le triangle $BCD$.

$J$ appartient à deux hauteurs du triangle $BCD$, donc $J$ est l'orthocentre du triangle $BCD$.

**2.** Les triangles $AJD$ et $DFJ$ sont rectangles en $A$ et $F$ respectivement et de même hypoténuse $[JD]$, donc les points $A$, $J$, $F$ et $D$ sont cocycliques.

Les triangles $ABC$ et $FBC$ sont rectangles en $A$ et $F$ respectivement et de même hypoténuse $[BC]$, donc les points $A$, $B$, $C$ et $F$ sont cocycliques.

**3.** $I = [B * C] \Rightarrow s(I) = s\big([B * C]\big) \iff s(I) = [J * D]$ ; $\Gamma_1$ est le cercle de diamètre $[BC]$ $\Rightarrow s(\Gamma_1)$ est le cercle de diamètre $[JD]$ $\Rightarrow$ le lieu géométrique du point $M'$ est le cercle de diamètre $[JD]$ lorsque $M$ décrit $\Gamma_1$.

**4. a)** Le triangle $AMM'$ est rectangle en $A$ ($(\overrightarrow{AM}, \overrightarrow{AM'}) = \dfrac{\pi}{2}$), d'où $MM'^2 = AM^2 + AM'^2 = AM^2 + \dfrac{1}{4}AM^2 = \dfrac{5}{4}AM^2$ ; $N$ est le milieu de l'hypoténuse, donc

$$AN = \dfrac{1}{2}MM' = \dfrac{\sqrt{5}}{4}AM \iff \dfrac{AN}{AM} = \dfrac{\sqrt{5}}{4}.$$

D'après Al-Kashi on a, avec $MN = \dfrac{1}{2}MM' = \dfrac{\sqrt{5}}{4}AM$ :

$MN^2 = AM^2 + AN^2 - 2AM \cdot AN\cos(\overrightarrow{AM}, \overrightarrow{AN}) \iff \dfrac{5}{16}AM^2 = AM^2 + \dfrac{5}{16}AM^2 - 2AM \cdot \dfrac{\sqrt{5}}{4}AM\cos(\overrightarrow{AM}, \overrightarrow{AN})$

$\iff \dfrac{\sqrt{5}}{2}\cos(\overrightarrow{AM}, \overrightarrow{AN}) = 1 \iff \cos(\overrightarrow{AM}, \overrightarrow{AN}) = \dfrac{2}{\sqrt{5}}$ ;

comme $N$ est sur le segment $[MM']$ et $(\overrightarrow{AM}, \overrightarrow{AM'}) = \dfrac{\pi}{2}$, la mesure $\alpha \in \left]0 ; \dfrac{\pi}{2}\right[$ de l'angle $(\overrightarrow{AM}, \overrightarrow{AN})$ est constante.

**b)** $\cos\alpha = \dfrac{2}{\sqrt{5}} = \dfrac{2\sqrt{5}}{5}$.

**c)** On a : $\begin{cases} AN = \dfrac{\sqrt{5}}{4}AM \\ (\overrightarrow{AM}, \overrightarrow{AN}) = \alpha\ (2\pi) \end{cases}$

Donc $N$ est l'image de $M$ par la similitude directe $\sigma$ de centre $A$, de rapport $\dfrac{\sqrt{5}}{4}$ et d'angle $\alpha$.

**d)** Le lieu géométrique $\Gamma$ de $N$ lorsque $M$ décrit $\Gamma_1$ est le cercle $\sigma(\Gamma_1)$ : il passe par $A = \sigma(A)$, par $I' = [C * D] = \sigma(C)$ et par $[B * J] = \sigma(B)$ ; c'est aussi le cercle passant par $A$, $I$ et $I'$ (voir figure).
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 147). Erreurs du corrigé corrigées : en 4.a) il écrit, dans Al-Kashi, MN² = (5/4)AM² et AN² = (5/4)AM² au lieu de (5/16)AM² "
           "(les deux erreurs se compensent, d'où le bon résultat) et « AN/AM = (√5/4)AM² » ; en 4.d) il donne comme troisième point du cercle Γ le milieu de [J J₁] (J₁ milieu de [AD]), "
           "qui n'est pas sur Γ : c'est l'image de J, et J n'est pas sur Γ₁. Coquille : en 2) le triangle « DFD » est DFJ. "
           "Compléments : la justification r(J) = D, celle de AN par la médiane, le signe de α en 4.a), et les points A et [B∗J] de Γ en 4.d). Contrôlé sur A = 0, B = 1, C = i, D = −1/2 : σ(z) = (2 + i)z/4."),
   checks=[
    "close(I*1, I) and close(I*(I/2), -Rational(1, 2)) and close(I/2*1, I/2) and close(I/2*I, -Rational(1, 2))",
    "(lambda F: close(re((F - I/2)*conjugate(F + Rational(1, 2))), 0) and close(re((F - 1)*conjugate(F - I)), 0))((lambda P: P.x + I*P.y)(Line(Point(1, 0), Point(0, Rational(1, 2))).intersection(Line(Point(0, 1), Point(-Rational(1, 2), 0)))[0]))",
    "(lambda m: close((m + I*m/2)/2, (2 + I)*m/4) and close(Abs((2 + I)/4), sqrt(5)/4) and close(cos(arg(2 + I)), 2*sqrt(5)/5))(Rational(3, 7) + 2*I)",
    "(lambda c, r: close(Abs(0 - c), r) and close(Abs((1 + I)/2 - c), r) and close(Abs((I - Rational(1, 2))/2 - c), r) and close(Abs((1 + I/2)/2 - c), r) and not close(Abs((I/2 - Rational(1, 4))/2 - c), r))((2 + I)/4*(1 + I)/2, sqrt(5)/4*sqrt(2)/2)",
])

_add("bac-c-2005-sc-math-ex3", FN, r"""
**Partie A**

$S_n(x) = 1 - x + x^2 + \cdots + (-1)^nx^n$.

**1. a)** $x \mapsto x - \dfrac{1}{2}x^2 + \dfrac{1}{3}x^3 + \cdots + \dfrac{(-1)^n}{n + 1}x^{n+1}$ est une primitive sur $\mathbb{R}$ de $S_n$.

**b)** $\forall x \neq -1$ ; $\forall n \geq 2$ ; $S_{n-1}(x)$ est la somme de $n$ termes d'une suite géométrique de $1^{\text{er}}$ terme $1$ et de raison $-x \neq 1$, donc on a :

$$S_{n-1}(x) = \dfrac{1 - (-x)^n}{1 - (-x)} = \dfrac{1 - (-1)^nx^n}{1 + x} \iff S_{n-1}(x) = \dfrac{1}{1 + x} - \dfrac{(-1)^nx^n}{1 + x}\quad [1].$$

**2. a)** $S_{n-1}(t) = \dfrac{1}{1 + t} - \dfrac{(-1)^nt^n}{1 + t} \iff \dfrac{1}{1 + t} = 1 - t + t^2 + \cdots + (-1)^{n-1}t^{n-1} + \dfrac{(-1)^nt^n}{1 + t}$ ; pour $x > -1$, en intégrant sur $[0 ; x]$ (ou $[x ; 0]$) :

$$\int_0^x \dfrac{1}{1 + t}\,dt = \int_0^x \big(1 - t + t^2 + \cdots + (-1)^{n-1}t^{n-1}\big)dt + \int_0^x \dfrac{(-1)^nt^n}{1 + t}\,dt$$

$$\iff \big[\ln(1 + t)\big]_0^x = \left[t - \dfrac{t^2}{2} + \dfrac{t^3}{3} + \cdots + \dfrac{(-1)^{n-1}}{n}t^n\right]_0^x + (-1)^n\int_0^x \dfrac{t^n}{1 + t}\,dt$$

$$\iff \ln(1 + x) = x - \dfrac{x^2}{2} + \dfrac{x^3}{3} + \cdots + \dfrac{(-1)^{n-1}}{n}x^n + (-1)^n\int_0^x \dfrac{t^n}{1 + t}\,dt\quad [2].$$

**b)** $\forall x > 0$, on a :

- si $n = 2$ : $\ln(1 + x) = x - \dfrac{1}{2}x^2 + \displaystyle\int_0^x \dfrac{t^2}{1 + t}\,dt \Rightarrow \ln(1 + x) - \left(x - \dfrac{x^2}{2}\right) = \int_0^x \dfrac{t^2}{1 + t}\,dt \geq 0$, d'où $x - \dfrac{x^2}{2} \leq \ln(1 + x)$ ;
- si $n = 3$ : $\ln(1 + x) = x - \dfrac{x^2}{2} + \dfrac{x^3}{3} - \displaystyle\int_0^x \dfrac{t^3}{1 + t}\,dt \Rightarrow \ln(1 + x) - \left(x - \dfrac{x^2}{2} + \dfrac{x^3}{3}\right) = -\int_0^x \dfrac{t^3}{1 + t}\,dt \leq 0$, d'où $\ln(1 + x) \leq x - \dfrac{x^2}{2} + \dfrac{x^3}{3}$.

Donc : $x - \dfrac{x^2}{2} \leq \ln(1 + x) \leq x - \dfrac{x^2}{2} + \dfrac{x^3}{3}$ $\quad [3]$.

- $\forall x \in ]-1 ; 0[$ : $\ln(1 + x) - \left(x - \dfrac{1}{2}x^2\right) = \displaystyle\int_0^x \dfrac{t^2}{1 + t}\,dt = -\int_x^0 \dfrac{t^2}{1 + t}\,dt \leq 0$ (car $x < 0$) $\Rightarrow \ln(1 + x) \leq x - \dfrac{1}{2}x^2$.

- L'inégalité de gauche de $[4]$, telle qu'elle est imprimée, est fausse : pour $x = -\dfrac{1}{2}$, $x - \dfrac{x^2}{2} + \dfrac{x^3}{3} = -\dfrac{2}{3} \approx -0{,}667$ alors que $\ln\dfrac{1}{2} \approx -0{,}693$. En effet, pour $x \in ]-1 ; 0[$, $\ln(1 + x) - \left(x - \dfrac{x^2}{2} + \dfrac{x^3}{3}\right) = -\displaystyle\int_0^x \dfrac{t^3}{1 + t}\,dt = \int_x^0 \dfrac{t^3}{1 + t}\,dt \leq 0$ ($t^3 \leq 0$ sur $[x ; 0]$), ce qui donne l'inégalité dans l'autre sens.

  Un encadrement juste, qui suffit pour c) : pour $t \in [x ; 0]$, $0 < 1 + x \leq 1 + t \leq 1$, donc $t^2 \leq \dfrac{t^2}{1 + t} \leq \dfrac{t^2}{1 + x}$ et $-\dfrac{x^3}{3} \leq \displaystyle\int_x^0 \dfrac{t^2}{1 + t}\,dt \leq -\dfrac{x^3}{3(1 + x)}$, d'où

$$\forall x \in ]-1 ; 0[ :\quad x - \dfrac{1}{2}x^2 + \dfrac{x^3}{3(1 + x)} \leq \ln(1 + x) \leq x - \dfrac{1}{2}x^2 + \dfrac{1}{3}x^3 \leq x - \dfrac{1}{2}x^2\quad [4'].$$

**c)** Si $x > 0$, on a, d'après $[3]$ :

$$-\dfrac{1}{2}x^2 \leq \ln(1 + x) - x \leq -\dfrac{1}{2}x^2 + \dfrac{1}{3}x^3 \iff -\dfrac{1}{2} \leq \dfrac{\ln(1 + x) - x}{x^2} \leq -\dfrac{1}{2} + \dfrac{1}{3}x \Rightarrow \lim_{x \to 0^+} \dfrac{\ln(1 + x) - x}{x^2} = -\dfrac{1}{2}.$$

- Si $x \in ]-1 ; 0[$, d'après $[4']$ :

$$-\dfrac{1}{2} + \dfrac{x}{3(1 + x)} \leq \dfrac{\ln(1 + x) - x}{x^2} \leq -\dfrac{1}{2} + \dfrac{1}{3}x \Rightarrow \lim_{x \to 0^-} \dfrac{\ln(1 + x) - x}{x^2} = -\dfrac{1}{2}.$$

Donc $\lim\limits_{x \to 0} \dfrac{\ln(1 + x) - x}{x^2} = -\dfrac{1}{2}$.

**Partie B**

$f(x) = \dfrac{\ln(1 + x)}{x}$ ; $x \in ]-1 ; 0[ \cup ]0 ; +\infty[$ ; $f(0) = 1$.

**1. a)** $\lim\limits_{x \to 0} f(x) = \lim\limits_{x \to 0} \dfrac{\ln(1 + x)}{x} = 1 = f(0)$ ; donc $f$ est continue en $x_0 = 0$.

**b)** $\lim\limits_{x \to 0} \dfrac{f(x) - f(0)}{x - 0} = \lim\limits_{x \to 0} \dfrac{\frac{\ln(1 + x)}{x} - 1}{x} = \lim\limits_{x \to 0} \dfrac{\ln(1 + x) - x}{x^2} = -\dfrac{1}{2}$.

Donc $f$ est dérivable en $x_0 = 0$ et $f'(0) = -\dfrac{1}{2}$.

**2.** $u(x) = x - (x + 1)\ln(x + 1)$, $x > -1$.

**a)** $u'(x) = 1 - \left[\ln(1 + x) + (x + 1) \times \dfrac{1}{x + 1}\right] \iff u'(x) = 1 - \ln(1 + x) - 1 = -\ln(1 + x)$.

- Tableau de variations :

| $x$ | $-1$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $u'(x)$ | | $+$ | $0$ | $-$ | |
| $u(x)$ | | $\nearrow$ | $0$ | $\searrow$ | |

D'après le tableau de variations de $u$, on a : $\forall x > -1$, $u(x) \leq u(0) = 0$.

**b)** $\forall x \in ]-1 ; 0[ \cup ]0 ; +\infty[$ :

$$f'(x) = \dfrac{\frac{1}{1 + x} \times x - 1 \times \ln(1 + x)}{x^2} = \dfrac{\frac{x}{1 + x} - \ln(1 + x)}{x^2} \iff f'(x) = \dfrac{x - (1 + x)\ln(1 + x)}{x^2(1 + x)} \iff f'(x) = \dfrac{u(x)}{x^2(1 + x)}.$$

**c)** $f'(x) < 0$ pour $x \neq 0$ ($u(x) < 0$ pour $x \neq 0$) et $f'(0) = -\dfrac{1}{2}$ ; $\lim\limits_{x \to -1^+} f(x) = +\infty$ ; $\lim\limits_{x \to +\infty} f(x) = 0$. Tableau de variations de $f$ :

| $x$ | $-1$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | | $-$ | |
| $f(x)$ | $+\infty$ | $\searrow$ | $0$ |

**Partie C**

$g(x) = f\left(\dfrac{1}{x}\right) = x\ln\left(\dfrac{1 + x}{x}\right)$ ; $x \neq 0$ ; $g(0) = 0$.

**1. a)** $\dfrac{1 + x}{x} > 0 \iff x \in ]-\infty ; -1[ \cup ]0 ; +\infty[$ et $g(0) = 0$ ; donc $D_g = ]-\infty ; -1[ \cup [0 ; +\infty[$.

**b)** $\lim\limits_{x \to 0^+} g(x) = \lim\limits_{x \to 0^+} \dfrac{\ln\left(1 + \frac{1}{x}\right)}{\frac{1}{x}}$ ; soit $X = \dfrac{1}{x}$ ; $x \to 0^+ \iff X \to +\infty$, d'où

$\lim\limits_{x \to 0^+} g(x) = \lim\limits_{X \to +\infty} \dfrac{\ln(1 + X)}{X} = 0 = g(0)$. Donc $g$ est continue à droite en $x_0 = 0$.

$$\lim_{x \to 0^+} \dfrac{g(x) - g(0)}{x - 0} = \lim_{x \to 0^+} \dfrac{x\ln\left(\frac{1 + x}{x}\right)}{x} = \lim_{x \to 0^+} \ln\left(\dfrac{1 + x}{x}\right) = +\infty.$$

Donc $g$ n'est pas dérivable à droite en $x_0 = 0$ : la courbe $(C)$ admet en $O$ une demi-tangente verticale.

**2. a)** $g'(x) = -\dfrac{1}{x^2}f'\left(\dfrac{1}{x}\right) > 0$ (car $f' < 0$) ; donc $g$ est croissante sur $D_g$.

**b)** Tableau de variations de $g$ ($\lim\limits_{x \to \pm\infty} g(x) = f(0) = 1$ ; $\lim\limits_{x \to -1^-} g(x) = \lim\limits_{X \to -1^+} f(X) = +\infty$) :

| $x$ | $-\infty$ | | $-1$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $g'(x)$ | | $+$ | ‖ | ////// | ‖ | $+$ | |
| $g(x)$ | $1$ | $\nearrow$ | $+\infty$ ‖ | ////// | ‖ $0$ | $\nearrow$ | $1$ |

**c)** Représentation graphique de $(C)$ : asymptotes $y = 1$ (en $-\infty$ et en $+\infty$) et $x = -1$, demi-tangente verticale en $O$ (figure du corrigé non reproduite).

**3.** $(C)$ : $y = g(x) = x\ln\left(\dfrac{1 + x}{x}\right)$.

**a)** On a : $\begin{cases} x = -x' - 1 \\ y = y' \end{cases}$ ; $C' = \sigma(C)$ $\Rightarrow y' = (-x' - 1)\ln\left(\dfrac{1 - x' - 1}{-x' - 1}\right) \iff y' = -(x' + 1)\ln\left(\dfrac{x'}{x' + 1}\right) \iff y' = (x' + 1)\ln\left(\dfrac{x' + 1}{x'}\right)$.

Donc $h(x) = (x + 1)\ln\left(\dfrac{x + 1}{x}\right)$, définie sur $]-\infty ; -1] \cup ]0 ; +\infty[$ (avec $h(-1) = 0$) ;

$g(-x - 1) = (-x - 1)\ln\left(\dfrac{1 - x - 1}{-x - 1}\right) = -(x + 1)\ln\left(\dfrac{x}{x + 1}\right) = (x + 1)\ln\left(\dfrac{x + 1}{x}\right) \Rightarrow h(x) = g(-x - 1)$.

**b)** $h'(x) = -g'(-x - 1) < 0$. Tableau de variations :

| $x$ | $-\infty$ | | $-1$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $h'(x)$ | | $-$ | ‖ | ////// | ‖ | $-$ | |
| $h(x)$ | $1$ | $\searrow$ | $0$ ‖ | ////// | ‖ $+\infty$ | $\searrow$ | $1$ |

**c)** On a : $x' + iy' = -x + iy - 1 \iff z' = -\bar{z} - 1$, et c'est l'écriture complexe de $\sigma$.

$M' = M \iff z' = z \iff z = -\bar{z} - 1 \iff z + \bar{z} = -1 \iff 2x = -1 \iff x = -\dfrac{1}{2}$.

L'ensemble des points invariants par $\sigma$ est la droite d'équation $x = -\dfrac{1}{2}$, et $\sigma$ est un antidéplacement d'après son écriture complexe. Donc $\sigma$ est la réflexion d'axe $\Delta$ d'équation $x = -\dfrac{1}{2}$ $\Rightarrow (C')$ est l'image de $(C)$ par la symétrie orthogonale d'axe $\Delta : x = -\dfrac{1}{2}$ (voir figure).

**4.** $U_n = \left(1 + \dfrac{1}{n}\right)^n$ ; $V_n = \left(1 + \dfrac{1}{n}\right)^{n+1}$ ; $\forall n \geq 2$.

**a)** D'après le tableau de variations de $g$ on a : $\forall n \geq 2$, $g(n) \leq 1$ et d'après celui de $h$ on a : $\forall n \geq 2$, $h(n) \geq 1$, donc :

$\forall n \geq 2$ : $g(n) \leq 1 \leq h(n) \Rightarrow n\ln\left(\dfrac{1 + n}{n}\right) \leq 1 \leq (n + 1)\ln\left(\dfrac{n + 1}{n}\right) \iff n\ln\left(\dfrac{1 + n}{n}\right) \leq \ln e \leq (n + 1)\ln\left(\dfrac{n + 1}{n}\right)$

$\iff \left(1 + \dfrac{1}{n}\right)^n \leq e \leq \left(1 + \dfrac{1}{n}\right)^{n+1} \iff U_n \leq e \leq V_n$.

**b)** $\forall n \geq 2$, on a : $1 \leq \dfrac{e}{U_n} \leq \dfrac{V_n}{U_n} \iff 1 \leq \dfrac{e}{U_n} \leq \dfrac{\left(1 + \frac{1}{n}\right)^{n+1}}{\left(1 + \frac{1}{n}\right)^n} \iff 1 \leq \dfrac{e}{U_n} \leq 1 + \dfrac{1}{n} \Rightarrow \lim\limits_{n \to +\infty} \dfrac{e}{U_n} = 1$, donc $\lim\limits_{n \to +\infty} U_n = e$.

**c)** $U_n = e^{g(n)}$ avec $g$ croissante, donc $(U_n)$ est croissante ; $V_n = e^{h(n)}$ avec $h$ décroissante sur $]0 ; +\infty[$, donc $(V_n)$ est décroissante ; d'une part, et $V_n - U_n = \dfrac{U_n}{n}$ tend vers $0$ (car $U_n \leq e$) d'autre part : donc $(U_n)$ et $(V_n)$ sont adjacentes (de limite commune $e$).
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 147-150). Erreur du sujet : l'inégalité de gauche de [4] (x − x²/2 + x³/3 ≤ ln(1 + x) pour x ∈ ]−1 ; 0[) "
           "est fausse (contre-exemple x = −1/2) ; le corrigé officiel la « démontre » avec un signe faux. On le signale et on donne un encadrement juste [4′], qui suffit pour la limite de c). "
           "Erreurs du corrigé corrigées : en C.1.b) il conclut que g est dérivable en 0 alors que la limite du taux est +∞ (demi-tangente verticale) ; en C.4.c) il affirme sans le justifier "
           "que (U_n) croît, que (V_n) décroît, et ne montre pas que V_n − U_n → 0. Coquilles : en A.1.a) « x³/2 » pour x³/3 ; en B.2) « u(x) = x − (x + 1)ln x + 1) » et le tableau de u commençant en 0 ; "
           "en C.4) « U_n = (1 + 1/n)^(n+1) » pour (1 + 1/n)^n. Compléments : limites de f, g et h aux bornes, ensemble de définition de h. Contrôlé par le calcul."),
   checks=[
    "same(diff(x - x**2/2 + x**3/3 - x**4/4 + x**5/5, x), 1 - x + x**2 - x**3 + x**4)",
    "same(1 - x + x**2 - x**3, 1/(1 + x) - x**4/(1 + x))",
    "close(log(1 + Rational(7, 10)), Rational(7, 10) - Rational(49, 200) + Integral(x**2/(1 + x), (x, 0, Rational(7, 10))).evalf(30))",
    "log(Rational(1, 2)) < -Rational(1, 2) - Rational(1, 8) - Rational(1, 24)",
    "all(x0 - x0**2/2 + x0**3/(3*(1 + x0)) <= log(1 + x0) <= x0 - x0**2/2 + x0**3/3 for x0 in [-Rational(9, 10), -Rational(1, 2), -Rational(1, 10)])",
    "lim((log(1 + x) - x)/x**2, 0, -Rational(1, 2), '+') and lim((log(1 + x) - x)/x**2, 0, -Rational(1, 2), '-')",
    "same(diff(log(1 + x)/x, x), (x - (x + 1)*log(x + 1))/(x**2*(x + 1))) and same(diff(x - (x + 1)*log(x + 1), x), -log(1 + x))",
    "lim(x*log((1 + x)/x), 0, 0, '+') and lim(log((1 + x)/x), 0, oo, '+') and lim(x*log((1 + x)/x), oo, 1) and lim(x*log((1 + x)/x), -oo, 1)",
    "same((-x - 1)*log((1 - x - 1)/(-x - 1)), (x + 1)*log((x + 1)/x))",
    "all(m*log(1 + Rational(1, m)) < 1 < (m + 1)*log(1 + Rational(1, m)) for m in [2, 3, 10, 100])",
])

_add("bac-c-2004-sn-math-ex1", SIM, r"""
**1.** Figure illustrant les données et répondant à certaines questions : le carré $ABCD$, les milieux $I$, $J$, $K$, $L$, le point $H$, les cercles de diamètres $[AI]$ et $[JD]$ et le centre $\Omega$ de $r_1$ (figure du corrigé non reproduite).

**2. a)** Comme : $AJ^2 = AB^2 + BJ^2 = AD^2 + AI^2 = ID^2$, donc $AJ = ID$ ; or $\overrightarrow{AJ} \neq \overrightarrow{ID}$, d'où il existe une unique rotation $r_1$ telle que $r_1$ : $\begin{cases} A \mapsto I \\ J \mapsto D \end{cases}$

**b)** $R(\overrightarrow{AJ}) = R(\overrightarrow{AB} + \overrightarrow{BJ}) = R(\overrightarrow{AB}) + R(\overrightarrow{BJ}) = \overrightarrow{AD} + \overrightarrow{IA} = \overrightarrow{ID}$.

Donc $(\overrightarrow{AJ}, \overrightarrow{ID}) = \dfrac{\pi}{2}$, d'où l'angle de $r_1$ est $\dfrac{\pi}{2}$.

**c) i) Méthode 1 :** $(\overrightarrow{\Omega A}, \overrightarrow{\Omega I}) = \dfrac{\pi}{2}$ (angle de $r_1$) et $(AJ) \perp (DI)$ (d'après b)) donne $(\overrightarrow{HA}, \overrightarrow{HI}) = \pm\dfrac{\pi}{2}$ : le cercle de diamètre $[AI]$ contient $H$ et $\Omega$ ;

de même $(\overrightarrow{\Omega J}, \overrightarrow{\Omega D}) = \dfrac{\pi}{2}$ et $(\overrightarrow{HJ}, \overrightarrow{HD}) = \pm\dfrac{\pi}{2}$ : le cercle de diamètre $[JD]$ contient $H$ et $\Omega$.

Donc $\Omega$, $A$, $H$, $I$ d'une part et $\Omega$, $J$, $H$, $D$ d'autre part sont cocycliques ; cela donne la position de $\Omega$ : c'est le second point d'intersection des deux cercles, car $\Omega \neq H$.

**ii) Méthode 2 :** comme $LA = BJ = \dfrac{a}{2}$ et $R(\overrightarrow{AL}) = R(\overrightarrow{BJ}) = \overrightarrow{BI} = \overrightarrow{IA}$, on a $r_1(L) = A$ ($r_1(A) = I$ et $\overrightarrow{r_1(L)r_1(A)} = R(\overrightarrow{LA})$) ;

$r_1 \circ r_1(L) = r_1(A) = I$. Or $r_1 \circ r_1$ est une rotation d'angle $\pi$ de centre $\Omega$ (une symétrie centrale), donc $\Omega$ est le milieu de $[IL]$ ; c'est-à-dire $\Omega \in (IL)$.

**iii) Méthode 3 :** on a $r_1 = S_{(AC)} \circ S_{(\Delta)} \iff S_{(\Delta)} = S_{(AC)} \circ r_1$. Or $S_{(AC)} \circ r_1(A) = S_{(AC)}(I) = L$, donc $\Delta$ est la médiatrice de $[AL]$ (et elle fait avec $(AC)$ l'angle $\dfrac{\pi}{4}$ : $2(\Delta, AC) = \dfrac{\pi}{2}$, angle de $r_1$).

D'autre part : $\Delta \parallel (DC)$ ; $\Delta$ coupe $(AD)$ en $\operatorname{bar}\{(A ; 2) ; (L ; 2)\} = \operatorname{bar}\{(A ; 3) ; (D ; 1)\}$ et $\Delta \cap (AC) = \Omega$, d'où $\Omega = \operatorname{bar}\{(A ; 3) ; (C ; 1)\}$ ($\alpha = 3$ ; $\gamma = 1$ par exemple).

**3. a)** Comme $r_1$ : $\begin{cases} A \mapsto I \\ B \mapsto K \\ J \mapsto D \\ L \mapsto A \end{cases}$ ($r_1(B) = K$ car $IK = AB$ et $(\overrightarrow{AB}, \overrightarrow{IK}) = \dfrac{\pi}{2}$), l'image du rectangle $ABJL$ par $r_1$ est le rectangle $IKDA$.

**b)** $CK = CJ$ et la réflexion $S_{(AC)}$ transforme $K$ en $J$ et laisse $C$ invariant ; un antidéplacement étant déterminé par les images de deux points distincts, $g$ est la réflexion $S_{(AC)}$. Or $g$ : $\begin{cases} A \mapsto A \\ B \mapsto D \\ J \mapsto K \\ L \mapsto I \end{cases}$

Donc l'image du rectangle $ABJL$ par $g$ est le rectangle $ADKI$.

**c)** Comme $\begin{cases} (JL) \cap (AC) = O \\ 2(\overrightarrow{AC}, \overrightarrow{JL}) = 2(\overrightarrow{OC}, \overrightarrow{OJ}) = -\dfrac{\pi}{2}\ (2\pi) \end{cases}$

$r_2 = S_{(JL)} \circ S_{(AC)}$ est la rotation de centre $O$ et d'angle $-\dfrac{\pi}{2}$.

Or, $r_2$ : $\begin{cases} A \mapsto D \\ B \mapsto A \\ J \mapsto I \\ L \mapsto K \end{cases}$ $\Rightarrow$ l'image du rectangle $ABJL$ par $r_2$ est le rectangle $DAIK$.
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 151). Erreur du corrigé corrigée : en 3.a) il donne r₁ : B ↦ A et J ↦ I (impossible pour une rotation, I étant déjà l'image de A) ; "
           "les images sont B ↦ K, J ↦ D, L ↦ A, ce qui donne bien le rectangle IKDA qu'il conclut. "
           "Compléments : en 2.c.i) la justification des deux cocyclicités, en 2.c.ii) celle de r₁(L) = A, en 3.a) celle de r₁(B) = K, en 3.b) pourquoi g = S(AC). "
           "Contrôlé sur A = 0, B = 1, C = 1 + i, D = i : r₁(z) = iz + 1/2, Ω = (1 + i)/4, H = (2 + i)/5."),
   checks=[
    "(lambda r: close(r(0), Rational(1, 2)) and close(r(1 + I/2), I) and close(r(I/2), 0) and close(r(1), Rational(1, 2) + I) and close(r((1 + I)/4), (1 + I)/4))(lambda z: I*z + Rational(1, 2))",
    "close(Abs((2 + I)/5 - Rational(1, 4)), Rational(1, 4)) and close(Abs((1 + I)/4 - Rational(1, 4)), Rational(1, 4)) and close(Abs((2 + I)/5 - (Rational(1, 2) + 3*I/4)), sqrt(5)/4) and close(Abs((1 + I)/4 - (Rational(1, 2) + 3*I/4)), sqrt(5)/4)",
    "close((3*0 + 1*(1 + I))/4, (1 + I)/4) and close((I/2)/2, I/4) and close(im((1 + I)/4), Rational(1, 4))",
    "close(I*conjugate(Rational(1, 2) + I), 1 + I/2) and close(I*conjugate(1), I) and close(I*conjugate(I/2), Rational(1, 2))",
    "(lambda r: close(r(0), I) and close(r(1), 0) and close(r(1 + I/2), Rational(1, 2)) and close(r(I/2), Rational(1, 2) + I))(lambda z: -I*(z - (1 + I)/2) + (1 + I)/2)",
])

_add("bac-c-2004-sn-math-ex2", SIM, r"""
**1.** Figure illustrant les données et répondant à certaines questions : le triangle $ABC$, les points $H$, $E$, $J$, $K$, $I$, $L$, les cercles de diamètres $[AE]$ et $[IK]$, le centre $\Omega$ de $s$, les foyers $F_1$, $F_2$ et les paraboles $(P_1)$, $(P_2)$, $(P_1')$ (figure du corrigé non reproduite).

**2. a)** Comme : $\begin{cases} AE = AH = \dfrac{1}{2}AB = AC \\ (\overrightarrow{AE}, \overrightarrow{AC}) = (\overrightarrow{AB}, \overrightarrow{AC}) - \pi = -\dfrac{\pi}{2} \end{cases}$

donc $r(E) = C$, d'où l'image de la droite $(EK)$ par $r$ est la perpendiculaire à $(EK)$ passant par $C$, qui est la droite $(BC)$.

**b)** Comme le quadrilatère $AIKJ$ a trois angles droits, $(AI) \perp (AJ)$. Or $r(A) = A$, d'où l'image de la droite $(AI)$ par $r$ est la droite $(AJ)$ ; or $\{I\} = (EK) \cap (AI)$ et $\{J\} = (BC) \cap (AJ)$.

Donc $r(I) = J$.

**c)** Comme : $\begin{cases} AC = \dfrac{1}{2}AB = AH \\ (\overrightarrow{AC}, \overrightarrow{AH}) = (\overrightarrow{AC}, \overrightarrow{AB}) = -\dfrac{\pi}{2} \end{cases}$

donc $r(C) = H$ ; or $C \in (BC)$, d'où l'image de la droite $(BC)$ par $r$ est la droite $\Delta$ perpendiculaire à $(BC)$ passant par $H$.

**d)** Comme $\{K\} = (EK) \cap (BC)$, donc $\{L\} = r(EK) \cap r(BC) = (BC) \cap \Delta$.

Puis $\overrightarrow{BH} = \dfrac{1}{3}\overrightarrow{BE}$ et $(HL) \parallel (EK)$ (toutes deux perpendiculaires à $(BC)$), et $B$, $L$, $K$ alignés, d'où (Thalès) $\overrightarrow{BL} = \dfrac{1}{3}\overrightarrow{BK}$.

**3.** Comme $\overrightarrow{BE} = \dfrac{3}{2}\overrightarrow{BA}$, le rapport de $h$ est $\dfrac{3}{2}$.

En plus : $(AJ) \parallel (EK)$, d'où $h\big((AJ)\big) = (EK)$ ; or $h\big((BC)\big) = (BC)$, d'où $h(J) = K$.

**4. a)** Comme $r$ est une similitude directe et $h$ est une similitude directe, $s$ est une similitude directe.

En plus le rapport de $r$ est $1$, son angle est $-\dfrac{\pi}{2}$ ; le rapport de $h$ est $\dfrac{3}{2}$, son angle est $0$ ; d'où le rapport de $s$ est $\dfrac{3}{2}$ et son angle est $-\dfrac{\pi}{2}$.

**b)** On a : $s(I) = h \circ r(I) = h(J) = K$ ; $s(A) = h \circ r(A) = h(A) = E$ ; d'où

$(\overrightarrow{\Omega I}, \overrightarrow{\Omega K}) = (\overrightarrow{\Omega A}, \overrightarrow{\Omega E}) = -\dfrac{\pi}{2}$, donc $\Omega$ appartient aux deux cercles de diamètres respectifs $[AE]$ et $[IK]$ (voir figure).

**5. a)** Soit $F$ le foyer d'une parabole $(P)$ de directrice $(BC)$ passant par $A$ et $I$ : $FA = d\big(A ; (BC)\big) = AJ$ et $FI = d\big(I ; (BC)\big) = IK$. L'ensemble des foyers des paraboles passant par :

- $A$, de directrice $(BC)$, est le cercle de centre $A$ et de rayon $AJ$ privé de $J$ ;
- $I$, de directrice $(BC)$, est le cercle de centre $I$ et de rayon $IK$ privé de $K$.

Or $AIKJ$ est un carré ($AI = AJ$ d'après 2.b) et $AI < AJ + IK$, d'où les deux cercles ont deux points d'intersection $F_1$ et $F_2$ ; d'où il existe deux paraboles $(P_1)$ et $(P_2)$ de foyers $F_1$ et $F_2$, de directrice $(BC)$, solutions du problème. $F_1$ et $F_2$ sont sur la médiatrice de $[AI]$, qui est perpendiculaire à $(BC)$ ; $F_1$ est celui qui est du côté de $(BC)$.

**b)** *(Complément : le corrigé officiel ne traite pas cette question.)* L'axe focal d'une parabole est la perpendiculaire à la directrice passant par le foyer : l'axe focal commun de $(P_1)$ et $(P_2)$ est la médiatrice de $[AI]$ (elle passe par $F_1$ et $F_2$ et elle est perpendiculaire à $(BC)$, car $(AI) \parallel (BC)$). Soit $D_0$ son point d'intersection avec $(BC)$ (c'est le milieu de $[JK]$, qui est le point $C$) : le sommet $S_1$ de $(P_1)$ est le milieu de $[F_1D_0]$ et le sommet $S_2$ de $(P_2)$ est le milieu de $[F_2D_0]$, car le sommet est le point de l'axe équidistant du foyer et de la directrice.

**c)** Le foyer, le sommet et la directrice de la parabole $(P_1')$ sont les images par $s$ du foyer, du sommet et de la directrice de la parabole $(P_1)$ : $s(F_1)$, $s(S_1)$ et $s\big((BC)\big)$. Avec $J' = s(J)$ et $K' = s(K)$ ($KEJ'K'$ est un carré direct), la directrice de $(P_1')$ est la droite $(J'K')$.
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 151-152). La question 5.b) n'est pas traitée par le corrigé : elle est rédigée ici comme complément, dans le même style. "
           "Coquilles du corrigé corrigées : en 2.b) « (BL) ∩ (AJ) » pour (BC) ∩ (AJ) ; en 5.c) « [J′K′] » pour la droite (J′K′). Compléments : la justification de s(J) = J′ et s(K) = K′ en 5.c), "
           "les raisons de la position de F₁ et F₂ en 5.a). Contrôlé sur A = 0, B = 2, C = i : J = (2 + 4i)/5, K = (−2 + 6i)/5, I = (−4 + 2i)/5, s(z) = −3iz/2 − 1, Ω = (−4 + 6i)/13."),
   checks=[
    "close(-I*(-1), I) and close(-I*I, 1) and close(-I*(-4 + 2*I)/5, (2 + 4*I)/5) and close(-I*(-2 + 6*I)/5, (6 + 2*I)/5)",
    "close((6 + 2*I)/5 - 2, ((-2 + 6*I)/5 - 2)/3) and close(re((6 + 2*I)/5) + 2*im((6 + 2*I)/5), 2)",
    "close(2 + Rational(3, 2)*(0 - 2), -1) and close(2 + Rational(3, 2)*((2 + 4*I)/5 - 2), (-2 + 6*I)/5)",
    "(lambda s: close(s((-4 + 2*I)/5), (-2 + 6*I)/5) and close(s(0), -1) and close(s((-4 + 6*I)/13), (-4 + 6*I)/13) and close(Abs((-4 + 6*I)/13 + Rational(1, 2)), Rational(1, 2)))(lambda z: -3*I*z/2 - 1)",
    "(lambda F1: close(Abs(F1), 2/sqrt(5)) and close(Abs(F1 - (-4 + 2*I)/5), 2/sqrt(5)) and close(Abs(re(F1) + 2*im(F1) - 2)/sqrt(5), (2 - sqrt(3))/sqrt(5)) and close(((-4 + 2*I)/5 + 0)/2 + (1 + 2*I)*Rational(2, 5), I))((-2 + sqrt(3))/5 + I*(1 + 2*sqrt(3))/5)",
    "(lambda s: close(s((2 + 4*I)/5), (1 - 3*I)/5) and close(s((-2 + 6*I)/5), (4 + 3*I)/5) and close(((1 - 3*I)/5 - (-1))/((-2 + 6*I)/5 - (-1)), -I))(lambda z: -3*I*z/2 - 1)",
])

_add("bac-c-2004-sn-math-ex3", FN, r"""
**Partie A**

**1.** $n = 1$ :

- Continuité de $f_1$ : $\lim\limits_{x \to 0^+} f_1(x) = \lim\limits_{x \to 0^+} x(1 + \ln x) = \lim\limits_{x \to 0^+} [x + x\ln x] = 0 = f_1(0)$. Donc $f_1$ est continue en $x_0 = 0$.
- Dérivabilité de $f_1$ : $\lim\limits_{x \to 0^+} \dfrac{f_1(x) - f_1(0)}{x - 0} = \lim\limits_{x \to 0^+} (1 + \ln x) = -\infty$, donc $f_1$ n'est pas dérivable à droite de $x_0 = 0$ et $C_1$ admet une demi-tangente verticale au point d'abscisse $0$.

$n > 1$ :

- Continuité de $f_n$ : $\lim\limits_{x \to 0^+} f_n(x) = \lim\limits_{x \to 0^+} (x^n + x^n\ln x) = 0 = f_n(0)$. Donc $f_n$ est continue à droite en $x_0 = 0$.
- Dérivabilité de $f_n$ : $\lim\limits_{x \to 0^+} \dfrac{f_n(x) - f_n(0)}{x - 0} = \lim\limits_{x \to 0^+} (x^{n-1} + x^{n-1}\ln x) = 0$, donc $f_n$ est dérivable à droite de $x_0 = 0$ et $C_n$ admet une demi-tangente horizontale au point d'abscisse $0$.

**2.** $\lim\limits_{x \to +\infty} f_n(x) = +\infty$.

- $n = 1$ : $f_1'(x) = 1(1 + \ln x) + x \cdot \dfrac{1}{x} = 2 + \ln x$ ; $f_1'(x) = 0 \iff \ln x = -2 \iff x = e^{-2}$.

Tableau de variations de $f_1$ :

| $x$ | $0$ | | $e^{-2}$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f_1'(x)$ | ‖ | $-$ | $0$ | $+$ | |
| $f_1(x)$ | $0$ | $\searrow$ | $-e^{-2}$ | $\nearrow$ | $+\infty$ |

- $n > 1$ : $f_n'(x) = nx^{n-1}(1 + \ln x) + x^n\left(\dfrac{1}{x}\right) = x^{n-1}(n\ln x + n + 1)$ ; $f_n'(x) = 0 \iff x = 0$ ou $\ln x = -\left(\dfrac{n + 1}{n}\right) \iff x = e^{-\left(1 + \frac{1}{n}\right)}$.

Tableau de variations de $f_n$ :

| $x$ | $0$ | | $e^{-\left(1 + \frac{1}{n}\right)}$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f_n'(x)$ | $0$ | $-$ | $0$ | $+$ | |
| $f_n(x)$ | $0$ | $\searrow$ | $-\dfrac{1}{n}e^{-(n+1)}$ | $\nearrow$ | $+\infty$ |

**3.** L'ordonnée d'un point d'abscisse $x$ de $C_n$ est indépendante de $n$ si et seulement si $x^n$ est indépendant de $n$ ou $1 + \ln x = 0$, c'est-à-dire $x = 0$ ou $x = 1$ ou $x = \dfrac{1}{e}$ ; d'où $C_n$ passe par trois points fixes qui sont $O(0 ; 0)$, $A(1 ; 1)$ et $B(e^{-1} ; 0)$.

**4.** $f_{n+1}(x) - f_n(x) = (x^{n+1} - x^n)(1 + \ln x) = x^n(x - 1)(1 + \ln x)$.

Le tableau suivant donne la position relative :

| $x$ | $0$ | | $e^{-1}$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $x^n$ | $0$ | $+$ | | $+$ | | $+$ | |
| $x - 1$ | | $-$ | | $-$ | $0$ | $+$ | |
| $1 + \ln x$ | | $-$ | $0$ | $+$ | | $+$ | |
| $f_{n+1}(x) - f_n(x)$ | $0$ | $+$ | $0$ | $-$ | $0$ | $+$ | |
| Position | | $C_{n+1}$ au-dessus de $C_n$ | | $C_n$ au-dessus de $C_{n+1}$ | | $C_{n+1}$ au-dessus de $C_n$ | |

**5.** Tableau de correspondance :

| Courbe | Fonction |
|---|---|
| $(E)$ | $f_1$ |
| $(F)$ | $f_2$ |
| $(G)$ | $f_3$ |

Justification (complément) : sur $\left]\dfrac{1}{e} ; 1\right[$, on a $f_1 > f_2 > f_3$ d'après 4), et $(E)$ est au-dessus de $(F)$, elle-même au-dessus de $(G)$ ; de plus seule $f_1$ descend nettement sous l'axe des abscisses (minimum $-e^{-2} \approx -0{,}14$, contre $-\dfrac{e^{-3}}{2} \approx -0{,}02$ pour $f_2$).

**Partie B**

**1.** $y_n = f_n(x_n) = x_n^n(1 + \ln x_n) = e^{-(n+1)}\left(1 - 1 - \dfrac{1}{n}\right) = -\dfrac{1}{n}e^{-(n+1)}$.

On a : $M_n(x_n ; y_n)$ où $x_n = e^{-\left(1 + \frac{1}{n}\right)}$ et $y_n = -\dfrac{1}{n}e^{-(n+1)}$.

Or $x = e^{-\left(1 + \frac{1}{n}\right)} \iff -1 - \dfrac{1}{n} = \ln x \iff -\dfrac{1}{n} = 1 + \ln x$ et $n = \dfrac{-1}{1 + \ln x}$, d'où

$$y = (1 + \ln x)e^{\frac{1}{1 + \ln x} - 1} = (1 + \ln x)e^{\frac{-\ln x}{1 + \ln x}} ;$$

donc le point $M_n$ appartient à une branche de la courbe de la fonction $\varphi(x) = (1 + \ln x)e^{\frac{-\ln x}{1 + \ln x}}$ (la partie d'abscisses $x \in \left[e^{-2} ; e^{-1}\right[$).

**2.** On a : $n + 1 \geq n$ ; $\dfrac{1}{n + 1} \leq \dfrac{1}{n} \Rightarrow 1 + \dfrac{1}{n + 1} \leq 1 + \dfrac{1}{n} \Rightarrow -\left(1 + \dfrac{1}{n + 1}\right) \geq -\left(1 + \dfrac{1}{n}\right) \Rightarrow e^{-\left(1 + \frac{1}{n+1}\right)} \geq e^{-\left(1 + \frac{1}{n}\right)} \Rightarrow x_{n+1} \geq x_n$, d'où $(x_n)$ est croissante.

En plus, on a : $-\left(1 + \dfrac{1}{n}\right) \leq -1$, d'où $x_n \leq e^{-1}$. Donc $(x_n)$ est majorée par $e^{-1}$ (et par $1$).

**3.** $\lim\limits_{n \to +\infty} x_n = e^{-1}$ (car $-\left(1 + \dfrac{1}{n}\right) \to -1$) ; $\lim\limits_{n \to +\infty} y_n = 0$ $\Rightarrow$ quand $n$ tend vers $+\infty$, le point $M_n$ tend vers le point $B\left(\dfrac{1}{e} ; 0\right)$.

**4. a)** $U_n = \displaystyle\int_{e^{-1}}^1 f_n(x)\,dx = \int_{e^{-1}}^1 x^n(1 + \ln x)\,dx$ ($f_n \geq 0$ sur $[e^{-1} ; 1]$) ; on pose : $\begin{cases} u(x) = 1 + \ln x \Rightarrow u'(x) = \dfrac{1}{x} \\ v'(x) = x^n \Rightarrow v(x) = \dfrac{1}{n + 1}x^{n+1} \end{cases}$

$$U_n = \left[\dfrac{1}{n + 1}x^{n+1}(1 + \ln x)\right]_{e^{-1}}^1 - \dfrac{1}{n + 1}\left[\dfrac{1}{n + 1}x^{n+1}\right]_{e^{-1}}^1 = \dfrac{1}{n + 1} - 0 - \dfrac{1}{(n + 1)^2} + \dfrac{1}{(n + 1)^2}e^{-(n+1)}$$

$$U_n = \dfrac{1}{n + 1} - \dfrac{1}{(n + 1)^2} + \dfrac{1}{(n + 1)^2}e^{-(n+1)} \Rightarrow \lim_{n \to +\infty} U_n = 0.$$

Interprétation : sur $[e^{-1} ; 1]$, l'aire comprise entre $C_n$ et l'axe des abscisses tend vers $0$ : les courbes $C_n$ se rapprochent de l'axe $(Ox)$ sur cet intervalle.

**b)** $\forall x \in [e^{-1} ; 1]$ : $f_{n+1}(x) - f_n(x) \leq 0 \iff f_{n+1}(x) \leq f_n(x) \Rightarrow U_{n+1} \leq U_n \Rightarrow (U_n)$ est décroissante.

D'autre part, $\forall x \in [e^{-1} ; 1]$ : $1 + \ln x \geq 0 \Rightarrow f_n(x) \geq 0 \Rightarrow U_n \geq 0$.

Interprétation : sur $[e^{-1} ; 1]$, $C_{n+1}$ est en dessous de $C_n$ et au-dessus de l'axe des abscisses : le domaine de $U_{n+1}$ est contenu dans celui de $U_n$.

**Partie C**

**1.** $\lim\limits_{x \to \left(\frac{1}{e}\right)^-} g(x) = 0$ : en effet, $1 + \ln x \to 0^-$ et $\dfrac{-\ln x}{1 + \ln x} \to -\infty$, donc $e^{\frac{-\ln x}{1 + \ln x}} \to 0$ et $g(x) \to 0 = g\left(\dfrac{1}{e}\right)$. Donc $g$ est continue à gauche de $\dfrac{1}{e}$.

$\lim\limits_{x \to \left(\frac{1}{e}\right)^+} g(x)$ est une forme indéterminée. On pose $X = \dfrac{-\ln x}{1 + \ln x}$ ; on a : $X \to +\infty$ et $X + X\ln x = -\ln x$, d'où $\ln x = \dfrac{-X}{1 + X}$ et $1 + \ln x = \dfrac{1}{1 + X}$ $\Rightarrow$

$$\lim_{x \to \left(\frac{1}{e}\right)^+} g(x) = \lim_{X \to +\infty} \left(1 - \dfrac{X}{1 + X}\right)e^X = \lim_{X \to +\infty} \dfrac{e^X}{1 + X} = \lim_{X \to +\infty} \dfrac{e^X}{X} \cdot \dfrac{1}{\frac{1}{X} + 1} = +\infty.$$

Donc $g$ n'est pas continue, ni dérivable à droite en $\dfrac{1}{e}$ (la droite $x = \dfrac{1}{e}$ est asymptote à $\Gamma$ à droite).

Par contre $g$ est dérivable à gauche en $\dfrac{1}{e}$ car on a :

$$\lim_{x \to \left(\frac{1}{e}\right)^-} \dfrac{g(x) - g\left(\frac{1}{e}\right)}{x - \frac{1}{e}} = \lim_{x \to \left(\frac{1}{e}\right)^-} \left[\left(\dfrac{\ln x - \ln\frac{1}{e}}{x - \frac{1}{e}}\right)e^{\frac{-\ln x}{1 + \ln x}}\right] = \dfrac{1}{\frac{1}{e}} \times 0 = 0.$$

D'où $\Gamma$ admet une demi-tangente horizontale au point d'abscisse $\dfrac{1}{e}$ (à gauche).

**2.** $\lim\limits_{x \to +\infty} g(x) = \lim\limits_{x \to +\infty} (1 + \ln x)e^{\frac{-1}{\frac{1}{\ln x} + 1}} = (+\infty)(e^{-1}) = +\infty$ ;

$\lim\limits_{x \to +\infty} \dfrac{g(x)}{x} = \lim\limits_{x \to +\infty} \left(\dfrac{1}{x} + \dfrac{\ln x}{x}\right)e^{\frac{-1}{\frac{1}{\ln x} + 1}} = (0)(e^{-1}) = 0$.

Donc $\Gamma$ a une branche parabolique de direction $(Ox)$ lorsque $x$ tend vers $+\infty$.

$\lim\limits_{x \to 0^+} g(x) = \lim\limits_{x \to 0^+} (1 + \ln x)e^{\frac{-1}{\frac{1}{\ln x} + 1}} = (-\infty)(e^{-1}) = -\infty$ ; d'où $x = 0$ est une asymptote verticale à $\Gamma$.

**3.** Avec $\left(\dfrac{-\ln x}{1 + \ln x}\right)' = \dfrac{-\frac{1}{x}(1 + \ln x) - \frac{1}{x}(-\ln x)}{(1 + \ln x)^2} = \dfrac{-1}{x(1 + \ln x)^2}$ :

$$g'(x) = \dfrac{1}{x}e^{\frac{-\ln x}{1 + \ln x}} + (1 + \ln x)\left(\dfrac{-1}{x(1 + \ln x)^2}\right)e^{\frac{-\ln x}{1 + \ln x}} = \left(\dfrac{1}{x} - \dfrac{1}{x(1 + \ln x)}\right)e^{\frac{-\ln x}{1 + \ln x}} = \dfrac{\ln x}{x(1 + \ln x)}e^{\frac{-\ln x}{1 + \ln x}}.$$

$g'(x) = 0 \iff \ln x = 0 \iff x = 1$ ; or $x > 0$ et $e^{\frac{-\ln x}{1 + \ln x}} > 0$, d'où le tableau de signes suivant :

| $x$ | $0$ | | $e^{-1}$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $\ln x$ | | $-$ | | $-$ | $0$ | $+$ | |
| $1 + \ln x$ | | $-$ | $0$ | $+$ | | $+$ | |
| $g'(x)$ | | $+$ | ‖ | $-$ | $0$ | $+$ | |

**4.** Tableau de variations de $g$ :

| $x$ | $0$ | | $e^{-1}$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $g'(x)$ | | $+$ | ‖ | $-$ | $0$ | $+$ | |
| $g(x)$ | $-\infty$ | $\nearrow$ | $0$ ‖ $+\infty$ | $\searrow$ | $1$ | $\nearrow$ | $+\infty$ |

Représentation graphique de $\Gamma$ : asymptote $x = 0$, point $\left(\dfrac{1}{e} ; 0\right)$ avec demi-tangente horizontale à gauche, asymptote $x = \dfrac{1}{e}$ à droite, minimum $1$ en $x = 1$, branche parabolique de direction $(Ox)$ (figure du corrigé non reproduite).

**5. a)** $f_n(x) = g(x) \iff (1 + \ln x)\left(x^n - e^{\frac{-\ln x}{1 + \ln x}}\right) = 0 \iff 1 + \ln x = 0$ ou $x^n = e^{\frac{-\ln x}{1 + \ln x}}$

$\iff x = e^{-1}$ ou $n\ln x = \dfrac{-\ln x}{1 + \ln x}$ ; $\quad n\ln x = \dfrac{-\ln x}{1 + \ln x} \iff (\ln x)\left(n + \dfrac{1}{1 + \ln x}\right) = 0$

$\iff \ln x = 0$ ou $n + \dfrac{1}{1 + \ln x} = 0 \iff x = 1$ ou $\ln x = -\left(1 + \dfrac{1}{n}\right) \iff x = e^{-\left(1 + \frac{1}{n}\right)}$.

Or $f_n(e^{-1}) = 0$ ; $f_n(1) = 1$ ; $f_n\left(e^{-\left(1 + \frac{1}{n}\right)}\right) = -\dfrac{1}{n}e^{-(n+1)}$. Finalement on a :

$$\Gamma \cap C_n = \left\{\left(e^{-1} ; 0\right) ; (1 ; 1) ; \left(e^{-\left(1 + \frac{1}{n}\right)} ; -\dfrac{1}{n}e^{-(n+1)}\right)\right\}.$$

**b)** Le troisième point est le point $M_n$ de la partie B (et $g = \varphi$).

- Si $n = 1$, alors $M_1\left(e^{-2} ; -e^{-2}\right)$ et $M_1 \in \Gamma$ ;
- si $n = 2$, alors $M_2\left(e^{-\frac{3}{2}} ; -\dfrac{1}{2}e^{-3}\right)$ et $M_2 \in \Gamma$.
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 152-155), dans la numérotation de l'énoncé (le corrigé numérote A.1.a), A.1.b), 2), 3), 4)). "
           "Erreurs du corrigé corrigées : en B.3) il écrit lim x_n = e^(−∞) = 0 et conclut M_n → O ; or −(1 + 1/n) → −1, donc x_n → 1/e et M_n → B(1/e ; 0) ; "
           "en B.1) la première ligne donne y_n = (1/n)e^(−(n+1)) (signe oublié, corrigé à la ligne suivante) ; en B.2) il parle de (V_n) et (U_n) pour (x_n). "
           "En C.1) il écrit pour la limite à gauche « 0·e^(1/0) = 0(0) » : la justification (exposant → −∞) est réécrite. "
           "Compléments : la justification de la correspondance des courbes en A.5), les interprétations graphiques de B.4.b), le tracé décrit en C.4), et les ordonnées de M₁ et M₂ en C.5.b). Contrôlé par le calcul."),
   checks=[
    "lim(x*(1 + log(x)), 0, 0) and lim(1 + log(x), 0, -oo, '+') and lim(x*(1 + log(x)), 0, 0, '+') and lim(x**2*(1 + log(x))/x, 0, 0, '+')",
    "same(diff(x**4*(1 + log(x)), x), x**3*(4*log(x) + 5)) and close((exp(-Rational(5, 4)))**4*(1 - Rational(5, 4)), -exp(-5)/4)",
    "same(x**4*(1 + log(x)) - x**3*(1 + log(x)), x**3*(x - 1)*(1 + log(x)))",
    "close(-exp(-2), exp(-2)*(1 + log(exp(-2)))) and close(-exp(-3)/2, exp(-3)*(1 + log(exp(-Rational(3, 2)))))",
    "all(close(exp(-(1 + Rational(1, k)))**k*(1 + log(exp(-(1 + Rational(1, k))))), (1 + log(exp(-(1 + Rational(1, k)))))*exp(-log(exp(-(1 + Rational(1, k))))/(1 + log(exp(-(1 + Rational(1, k))))))) for k in [1, 2, 5])",
    "all(integ(x**k*(1 + log(x)), exp(-1), 1, Rational(1, k + 1) - Rational(1, (k + 1)**2) + exp(-(k + 1))/(k + 1)**2) for k in [1, 2, 4])",
    "lim((1 + log(x))*exp(-log(x)/(1 + log(x))), oo, oo) and lim((1 + log(x))*exp(-log(x)/(1 + log(x)))/x, oo, 0) and lim((1 + log(x))*exp(-log(x)/(1 + log(x))), 0, -oo, '+')",
    "same(diff((1 + log(x))*exp(-log(x)/(1 + log(x))), x), log(x)/(x*(1 + log(x)))*exp(-log(x)/(1 + log(x))))",
    "close(((1 + log(x))*exp(-log(x)/(1 + log(x)))).subs(x, exp(-1) - Rational(1, 10**6)), 0, 1e-6) and close(((1 + log(x))*exp(-log(x)/(1 + log(x)))).subs(x, 1), 1)",
])

_add("bac-c-2004-sc-math-ex2", SIM, r"""
**1. a)** Figure illustrant les données et répondant à certaines questions : le triangle $ABC$, le point $D$, le cercle $(F)$, la droite $(G)$ et leurs images par $s^{-1}$ (figure du corrigé non reproduite).

**b)** $D = \operatorname{bar}\{(A ; -1) ; (B ; -2) ; (C ; 2)\} \iff \overrightarrow{AD} = 2\overrightarrow{AB} - 2\overrightarrow{AC}$

$\iff -\overrightarrow{DA} - 2\overrightarrow{DB} + 2\overrightarrow{DC} = \vec{0} \iff -\overrightarrow{DA} + 2\overrightarrow{BC} = \vec{0}$

$\iff \overrightarrow{DA} = 2\overrightarrow{BC}$ : $\overrightarrow{DA}$ et $\overrightarrow{BC}$ sont colinéaires, d'où $(BC) \parallel (AD)$.

**c)** $\overrightarrow{BA} \cdot \overrightarrow{BD} = \overrightarrow{BA} \cdot (\overrightarrow{BA} - 2\overrightarrow{BC}) = BA^2 - 2BA \times BC\cos\dfrac{\pi}{3} = a^2 - a^2 = 0$ (car $\overrightarrow{BD} = \overrightarrow{BA} + \overrightarrow{AD} = \overrightarrow{BA} - 2\overrightarrow{BC}$)

$\Rightarrow ABD$ est rectangle en $B$.

**2. a)** $f(A) = -0 - 2AB^2 + 2AC^2 = -2a^2 + 2a^2 = 0$, donc $A \in (F)$.

**b)** $f(M)$ est une fonction scalaire de Leibniz avec $D = \operatorname{bar}\{(A ; -1) ; (B ; -2) ; (C ; 2)\}$ :

$f(M) = (-1 - 2 + 2)MD^2 + f(D) = -MD^2 + f(D)$.

Comme $D = \operatorname{bar}\{(A ; -1) ; (B ; -2) ; (C ; 2)\}$ :

$$f(D) = \dfrac{(-1)(-2)AB^2 + (-1)(2)AC^2 + (-2)(2)BC^2}{-1} = \dfrac{2AB^2 - 2AC^2 - 4BC^2}{-1} = 4a^2 \Rightarrow f(M) = -MD^2 + 4a^2.$$

**c)** $f(M) = 0 \iff MD = 2a = DA$, donc $(F)$ est le cercle de centre $D$ passant par $A$.

**3. a)** $g(M) = a^2 \iff 2\overrightarrow{MA} \cdot \overrightarrow{DB} = 0 \iff \overrightarrow{MA} \cdot \overrightarrow{DB} = 0$.

D'où $(G)$ est la perpendiculaire à $(BD)$ passant par $A$, qui est la droite $(AB)$ (car $(AB) \perp (BD)$).

**b)** Comme $E \in (F) \Rightarrow DE = DA$ ; or $(DB) \perp (AE)$ (car $E \in (G)$), donc $(DB)$ est la médiatrice de $[AE]$ (et la bissectrice de l'angle $\widehat{ADE}$). Or

$$(\overrightarrow{DB}, \overrightarrow{DA}) = (\overrightarrow{DB}, \overrightarrow{BC}) = (\overrightarrow{BD}, \overrightarrow{BC}) + \pi = -\dfrac{\pi}{2} - \dfrac{\pi}{3} + \pi = \dfrac{\pi}{6} \Rightarrow (\overrightarrow{DE}, \overrightarrow{DA}) = 2(\overrightarrow{DB}, \overrightarrow{DA}) = \dfrac{\pi}{3}$$

$\Rightarrow$ le triangle $ADE$ (isocèle en $D$, d'angle $\dfrac{\pi}{3}$) est équilatéral.

**c)** Comme $E \in (G)$, $(BD) \perp (AB)$ et $E \in (F)$, donc $B$ est le milieu de $[EA]$. Or $BA = BC$, d'où $BA = BC = BE$ : $C$ est sur le cercle de diamètre $[AE]$, donc le triangle $ACE$ est rectangle en $C$.

**4. a)** L'angle de $s$ est : $(\overrightarrow{AB}, \overrightarrow{AD}) = (\overrightarrow{AB}, \overrightarrow{CB}) = (\overrightarrow{BA}, \overrightarrow{BC}) = -\dfrac{\pi}{3}$.

Le rapport de $s$ est : $\dfrac{AD}{AB} = \dfrac{2BC}{BC} = 2$.

**b)** Comme $s$ : $\begin{cases} A \mapsto A \\ B \mapsto D \\ C \mapsto C' \end{cases}$ et $ABC$ est équilatéral direct, d'où $ADC'$ est équilatéral direct.

Or $ADE$ est équilatéral direct ($(\overrightarrow{AD}, \overrightarrow{AE}) = \dfrac{\pi}{3}$), donc $C' = E$ : l'image du triangle $ABC$ par $s$ est le triangle $ADE$.

**c)** Comme $s^{-1}$ : $\begin{cases} A \mapsto A \\ D \mapsto B \\ E \mapsto C \end{cases}$

$(F') = s^{-1}\big((F)\big)$ est le cercle de centre $B$ passant par $A$, et $(G') = s^{-1}\big((G)\big)$ est la droite $(AC)$ (image de la droite $(AE) = (G)$).
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 156-157 ; l'exercice 1 de ce sujet, de géométrie dans l'espace, n'est pas encore dans la base). "
           "Compléments : en 3.b) le passage de (DB, DA) = π/6 à (DE, DA) = π/3, que le corrigé saute ; en 3.c) la raison pour laquelle C est sur le cercle de diamètre [AE] ; "
           "en 4.b) le sens direct de ADE. Contrôlé sur A = 0, B = 1, C = e^{iπ/3} : D = 1 − i√3, E = 2."),
   checks=[
    "(lambda C: close((0 + 2 - 2*C)/(-1)*(-1), 2 - 2*C) and close(2 - 2*C, 1 - I*sqrt(3)))(exp(I*pi/3))",
    "close(re((0 - 1)*conjugate(1 - I*sqrt(3) - 1)), 0) and close(im((0 - (1 - I*sqrt(3)))/(exp(I*pi/3) - 1)), 0)",
    "(lambda M, C: close(-Abs(M)**2 - 2*Abs(M - 1)**2 + 2*Abs(M - C)**2, -Abs(M - 1 + I*sqrt(3))**2 + 4))(Rational(3, 10) + 7*I/10, exp(I*pi/3))",
    "close(Abs(2 - (1 - I*sqrt(3))), 2) and close(Abs(2), 2) and close(arg((0 - (1 - I*sqrt(3)))/(2 - (1 - I*sqrt(3)))), pi/3)",
    "(lambda C: close(re((0 - C)*conjugate(2 - C)), 0) and close((1 - I*sqrt(3))*C, 2) and close(Abs(1 - I*sqrt(3)), 2) and close(arg(1 - I*sqrt(3)), -pi/3))(exp(I*pi/3))",
])

_add("bac-c-2004-sc-math-ex3", FN, r"""
**Partie I**

**1. a)** Étude des variations de $f$ :

- $D_f = ]-\infty ; +\infty[$ ;
- limites aux bornes de $D_f$ : $\lim\limits_{x \to -\infty} f(x) = -\infty - 0 = -\infty$ ; $\lim\limits_{x \to +\infty} f(x) = \lim\limits_{x \to +\infty} \left[x\left(1 - \left(\dfrac{e^x}{x}\right)e^{-1}\right)\right] = (+\infty)(-\infty) = -\infty$ ;
- dérivée de $f$ : $f'(x) = 1 - e^{x-1}$ ; $f'(x) = 0 \iff x - 1 = \ln 1 = 0 \iff x = 1$.

Tableau de variations :

| $x$ | $-\infty$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | |
| $f(x)$ | $-\infty$ | $\nearrow$ | $0$ | $\searrow$ | $-\infty$ |

**b)** $\lim\limits_{x \to -\infty} \big(f(x) - x\big) = -\lim\limits_{x \to -\infty} e^{x-1} = 0 \Rightarrow \Delta$ est une asymptote à $(C)$ ; $f(x) - x = -e^{x-1} < 0$, donc $(C)$ est au-dessous de $\Delta$.

**c)** Représentation graphique de $(C)$ et de $(\Delta)$ (figure du corrigé non reproduite, qui porte aussi $(\Delta_1)$, la partie $P$ et la courbe $(\Gamma)$).

**2. a)** $f(x) - (x - 3) = -e^{x-1} + 3$ ; $-e^{x-1} + 3 = 0 \iff x - 1 = \ln 3 \iff x = 1 + \ln 3$.

| $x$ | $-\infty$ | | $1 + \ln 3$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f(x) - (x - 3)$ | | $+$ | $0$ | $-$ | |
| Position relative | | $(C)$ au-dessus de $(\Delta_1)$ | | $(\Delta_1)$ au-dessus de $(C)$ | |

**b)** $\mathcal{A} = \displaystyle\int_1^{1+\ln 3} \big(f(x) - (x - 3)\big)dx = \int_1^{1+\ln 3} (-e^{x-1} + 3)\,dx = \left[-e^{x-1} + 3x\right]_1^{1+\ln 3} = [-3 + 3 + 3\ln 3] - [-1 + 3]$

$= 3\ln 3 - 2$ u.a. $= 4(3\ln 3 - 2)$ cm² $\approx 5{,}18$ cm².

**Partie II**

**1.** Comme $-\dfrac{1}{2}(1 + i) \in \mathbb{C}^* \setminus \{1\}$, donc $s$ est une similitude directe de centre le point d'affixe :

$$\dfrac{2}{1 + \frac{1}{2}(1 + i)} = \dfrac{4}{3 + i} = \dfrac{2}{5}(3 - i) ;$$

or $-\dfrac{1}{2}(1 + i) = -\dfrac{1}{2}\left(\sqrt{2}e^{i\frac{\pi}{4}}\right) = \dfrac{\sqrt{2}}{2}e^{i\left(\frac{\pi}{4} - \pi\right)} = \dfrac{\sqrt{2}}{2}e^{-i\frac{3\pi}{4}}$, d'où le rapport de $s$ est $\dfrac{\sqrt{2}}{2}$ et son angle est $-\dfrac{3\pi}{4}\ (2\pi)$.

**2.** $z' = -\dfrac{1}{2}(1 + i)z + 2 \iff x' + iy' = -\dfrac{1}{2}(1 + i)(x + iy) + 2 = -\dfrac{1}{2}(x + iy + ix - y) + 2 \iff$

$$\begin{cases} x' = -\dfrac{1}{2}x + \dfrac{1}{2}y + 2 \\ y' = -\dfrac{1}{2}x - \dfrac{1}{2}y \end{cases} \Rightarrow x' + y' = -x + 2 \iff x = 2 - x' - y' ;$$

or $2y' = -x - y$, d'où $y = -x - 2y' = -2 + x' + y' - 2y' \Rightarrow y = -2 + x' - y'$.

Donc on a : $\begin{cases} x = 2 - x' - y' \\ y = -2 + x' - y' \end{cases}$

**3.** $s\big((\Delta_0)\big)$ a pour équation : $2 - x' - y' = 1$, qui est $y' = 1 - x'$, ou $y = -x + 1$ ;

$s\big((\Delta_1)\big)$ a pour équation : $-2 + x' - y' = 2 - x' - y' - 3$, qui est $x' = \dfrac{1}{2}$, ou $x = \dfrac{1}{2}$.

**4. a)** $M(x ; y) \in (C) \iff y = x - e^{x-1} \Rightarrow -2 + x' - y' = 2 - x' - y' - e^{1 - x' - y'}$, d'où :

$e^{1 - x' - y'} = 4 - 2x'$. Donc $4 - 2x' > 0$, d'où $x' < 2$ ; et $1 - x' - y' = \ln(4 - 2x')$, donc $y' = 1 - x' - \ln(4 - 2x')$ : d'où $x' < 2$ et $M' \in (\Gamma)$.

**b)** $M'(x' ; y') \in (\Gamma) \iff y' = 1 - x' - \ln(4 - 2x')$ avec $x' < 2$. Soit $M(x ; y) = s^{-1}(M')$ ; en remplaçant $x' = -\dfrac{1}{2}x + \dfrac{1}{2}y + 2$ et $y' = -\dfrac{1}{2}x - \dfrac{1}{2}y$ (d'où $4 - 2x' = x - y$) :

$$-\dfrac{1}{2}x - \dfrac{1}{2}y = 1 + \dfrac{1}{2}x - \dfrac{1}{2}y - 2 - \ln(x - y) \Rightarrow \ln(x - y) = x - 1,$$

d'où $x - y = e^{x-1} \Rightarrow y = x - e^{x-1}$. Donc $M(x ; y) \in (C)$ et $s(M) = M'$.

**c)** D'après l'étude faite en 4.a) et 4.b), on a : $s\big((C)\big) = (\Gamma)$.

**Partie III**

**1.** $\lim\limits_{x \to -\infty} g(x) = +\infty - \infty$ (F.I.) ; soit $X = 4 - 2x$ $\Rightarrow \begin{cases} X \to +\infty \\ x = 2 - \dfrac{1}{2}X \end{cases}$ alors

$$\lim_{x \to -\infty} g(x) = \lim_{X \to +\infty} \left[-1 + \dfrac{1}{2}X - \ln X\right] = \lim_{X \to +\infty} \left[-1 + X\left(\dfrac{1}{2} - \dfrac{\ln X}{X}\right)\right] = +\infty.$$

- $\lim\limits_{x \to 2^-} g(x) = +\infty$ (car $\ln(4 - 2x) \to -\infty$).

$g'(x) = -1 - \left(\dfrac{-2}{4 - 2x}\right) = -1 + \dfrac{2}{4 - 2x} = \dfrac{2x - 2}{4 - 2x}$.

- Tableau de variations de $g$ :

| $x$ | $-\infty$ | | $1$ | | $2$ |
|---|---|---|---|---|---|
| $g'(x)$ | | $-$ | $0$ | $+$ | ‖ |
| $g(x)$ | $+\infty$ | $\searrow$ | $-\ln 2$ | $\nearrow$ | $+\infty$ ‖ |

**2.** $h'(x) = 2 - e^{x-1} + \dfrac{-2}{4 - 2x} = 2 - e^{x-1} - \dfrac{1}{2 - x} = 2 - e^{x-1} + \dfrac{1}{x - 2}$ ;

$h''(x) = -e^{x-1} + \left(\dfrac{-1}{(x - 2)^2}\right) = -e^{x-1} - \dfrac{1}{(x - 2)^2}$.

**3. a)** Comme $\forall x \in ]-\infty ; 2[$, $h''(x) < 0$ $\Rightarrow h'$ est strictement décroissante sur $]-\infty ; 2[$. $h'(1) = 2 - 1 - 1 = 0$.

**b)** Donc $h'(x) > 0$ sur $]-\infty ; 1[$ et $h'(x) < 0$ sur $]1 ; 2[$. Tableau de variations de $h$ :

| $x$ | $-\infty$ | | $1$ | | $2$ |
|---|---|---|---|---|---|
| $h'(x)$ | | $+$ | $0$ | $-$ | ‖ |
| $h(x)$ | $-\infty$ | $\nearrow$ | $\ln 2$ | $\searrow$ | $-\infty$ ‖ |

$\lim\limits_{x \to -\infty} h(x) = \lim\limits_{x \to -\infty} (f - g) = -\infty - \infty = -\infty$ ; $\quad \lim\limits_{x \to 2^-} h(x) = \lim\limits_{x \to 2^-} (f - g) = f(2) - \infty = -\infty$ ; $\quad h(1) = f(1) - g(1) = \ln 2$.

*Les questions suivantes ne sont pas traitées par le corrigé officiel ; elles sont rédigées ici comme complément, dans le même style.*

**c)** $h$ est continue et strictement croissante sur $]-\infty ; 1]$ à valeurs dans $]-\infty ; \ln 2]$, qui contient $0$ : l'équation $h(x) = 0$ admet une unique solution $\alpha$ dans $]-\infty ; 1]$ ; de même, $h$ est continue et strictement décroissante sur $[1 ; 2[$ à valeurs dans $]-\infty ; \ln 2]$ : une unique solution $\beta$ dans $[1 ; 2[$. Donc $h(x) = 0$ admet exactement deux solutions $\alpha < \beta$.

De plus $h(-0{,}1) \approx -0{,}098 < 0$ et $h(0) = -1 - e^{-1} + \ln 4 \approx 0{,}018 > 0$ $\Rightarrow -0{,}1 < \alpha < 0$ ;

$h(1{,}6) \approx 0{,}155 > 0$ et $h(1{,}7) \approx -0{,}125 < 0$ $\Rightarrow 1{,}6 < \beta < 1{,}7$.

**d)** $h = f - g$ :

| $x$ | $-\infty$ | | $\alpha$ | | $\beta$ | | $2$ |
|---|---|---|---|---|---|---|---|
| $h(x)$ | | $-$ | $0$ | $+$ | $0$ | $-$ | ‖ |
| Position | | $(\Gamma)$ au-dessus de $(C)$ | | $(C)$ au-dessus de $(\Gamma)$ | | $(\Gamma)$ au-dessus de $(C)$ | |

**4.** Représentation graphique de $(\Gamma)$ : $(\Gamma) = s\big((C)\big)$ ; asymptote verticale $x = 2$, minimum $-\ln 2$ en $x = 1$, branche parabolique en $-\infty$ ; elle coupe $(C)$ aux points d'abscisses $\alpha$ et $\beta$ (figure du corrigé non reproduite).

**5.** $s$ est une similitude de rapport $\dfrac{\sqrt{2}}{2}$ ; elle multiplie les aires par $\left(\dfrac{\sqrt{2}}{2}\right)^2 = \dfrac{1}{2}$. La partie $P$ est transformée en $P'$ (délimitée par $(\Gamma) = s(C)$, $y = -x + 1$ et $x = \dfrac{1}{2}$, images de $(\Delta_0)$ et $(\Delta_1)$), donc

$$\mathcal{A}' = \dfrac{1}{2}\mathcal{A} = \dfrac{3\ln 3 - 2}{2}\ \text{u.a.} = 2(3\ln 3 - 2)\ \text{cm}^2 \approx 2{,}59\ \text{cm}^2.$$
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 157-159). Le corrigé s'arrête à III.3.b) : les questions III.3.c), 3.d), 4) et 5) sont rédigées en complément, "
           "dans le même style, et contrôlées par le calcul (α ≈ −0,016 ; β ≈ 1,660). Coquilles du corrigé corrigées : le tableau de I.2.a) commence en « +∞ » au lieu de −∞ ; "
           "en I.2.b) l'aire est donnée sans unité (ajouté : 4(3 ln 3 − 2) cm², unité 2 cm) ; en II.4.b) « S(M = M′ » ; le tableau de h en III.3.b) est donné sans les valeurs α et β "
           "qui ne sont introduites qu'en 3.c)."),
   checks=[
    "same(diff(x - exp(x - 1), x), 1 - exp(x - 1)) and lim(x - exp(x - 1) - x, -oo, 0) and lim(x - exp(x - 1), oo, -oo)",
    "integ(3 - exp(x - 1), 1, 1 + log(3), 3*log(3) - 2)",
    "close(2/(1 + (1 + I)/2), 2*(3 - I)/5) and close(Abs(-(1 + I)/2), sqrt(2)/2) and close(arg(-(1 + I)/2), -3*pi/4)",
    "(lambda z: close(-(1 + I)/2*z + 2, (-re(z)/2 + im(z)/2 + 2) + I*(-re(z)/2 - im(z)/2)) and close(re(z), 2 - re(-(1 + I)/2*z + 2) - im(-(1 + I)/2*z + 2)) and close(im(z), -2 + re(-(1 + I)/2*z + 2) - im(-(1 + I)/2*z + 2)))(Rational(3, 7) - 5*I/4)",
    "(lambda w: close(im(w), 1 - re(w)))(-(1 + I)/2*(1 + I*Rational(5, 3)) + 2) and (lambda w: close(re(w), Rational(1, 2)))(-(1 + I)/2*(Rational(7, 3) + I*(Rational(7, 3) - 3)) + 2)",
    "(lambda t: (lambda w: close(im(w), 1 - re(w) - log(4 - 2*re(w))) and re(w) < 2)(-(1 + I)/2*(t + I*(t - exp(t - 1))) + 2))(Rational(3, 2))",
    "same(diff(1 - x - log(4 - 2*x), x), (2*x - 2)/(4 - 2*x)) and lim(1 - x - log(4 - 2*x), -oo, oo) and lim(1 - x - log(4 - 2*x), 2, oo, '-') and close(1 - 1 - log(2), -log(2))",
    "same(diff(2*x - 1 - exp(x - 1) + log(4 - 2*x), x), 2 - exp(x - 1) + 1/(x - 2)) and same(diff(2*x - 1 - exp(x - 1) + log(4 - 2*x), x, 2), -exp(x - 1) - 1/(x - 2)**2)",
    "racine(2*x - 1 - exp(x - 1) + log(4 - 2*x), -Rational(1, 10), 0) and racine(2*x - 1 - exp(x - 1) + log(4 - 2*x), Rational(8, 5), Rational(17, 10)) and close(2 - 1 - 1 + log(2), log(2))",
    "close((3*log(3) - 2)/2*4, 2*(3*log(3) - 2))",
])

_add("bac-c-2003-sn-math-ex1", FN, r"""
**1.** $f$ est la fonction définie par : $f(x) = \dfrac{1}{\ln x}$ ; $D_f = ]1 ; +\infty[$.

- Limites aux bornes : $\lim\limits_{x \to 1^+} f(x) = +\infty$ ; $\lim\limits_{x \to +\infty} f(x) = 0$ ; $x = 1$ est asymptote verticale et $y = 0$ est asymptote horizontale.
- Dérivée et sens de variation : $f'(x) = \dfrac{-\frac{1}{x}}{(\ln x)^2} = \dfrac{-1}{x(\ln x)^2} < 0$, $\forall x \in ]1 ; +\infty[$.
- Tableau de variations :

| $x$ | $1$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | | $-$ | |
| $f(x)$ | $+\infty$ | $\searrow$ | $0$ |

**2. a)** $\forall t > 1$ ; $0 < \ln t$ $\quad (1)$. On pose : $\varphi(t) = t - 1 - \ln t$ pour $t > 1$ ;

$\varphi'(t) = 1 - \dfrac{1}{t} = \dfrac{t - 1}{t} > 0$ pour tout $t > 1$, d'où le tableau de variations de $\varphi$ :

| $t$ | $1$ | | $+\infty$ |
|---|---|---|---|
| $\varphi'(t)$ | | $+$ | |
| $\varphi(t)$ | $0$ | $\nearrow$ | $+\infty$ |

Donc $\forall t > 1$ ; $\varphi(t) > 0$, d'où $\ln t < t - 1$ $\quad (2)$ ; de (1) et (2) on trouve : $\forall t > 1$ ; $0 < \ln t < t - 1$.

D'après la double inégalité précédente on a : $\dfrac{1}{\ln t} > \dfrac{1}{t - 1}$ ; d'une part, et d'autre part en intégrant sur l'intervalle $[x ; 2x]$ tel que $x > 1$, on obtient :

$$\int_x^{2x} \dfrac{1}{\ln t}\,dt > \int_x^{2x} \dfrac{1}{t - 1}\,dt\ ;\ \text{d'où}\ g_2(x) > \big[\ln(t - 1)\big]_x^{2x} \iff g_2(x) > \ln\dfrac{2x - 1}{x - 1}.$$

**b)** On peut écrire $g_n(x) = \displaystyle\int_x^{2x} f(t)\,dt + \int_{2x}^{nx} f(t)\,dt$ ; d'où $g_n(x) = g_2(x) + \displaystyle\int_{2x}^{nx} f(t)\,dt$ ; $\forall n \geq 2$.

Or $f$ est positive et puisque $nx \geq 2x$, $\forall n \geq 2$, on a alors : $\displaystyle\int_{2x}^{nx} f(t)\,dt \geq 0$, d'où $\forall n \geq 2$ ; $g_n(x) \geq g_2(x)$.

On a : $g_n(x) \geq g_2(x) > \ln\dfrac{2x - 1}{x - 1}$ ; or $\lim\limits_{x \to 1^+} \ln\dfrac{2x - 1}{x - 1} = +\infty$ ; d'où $\lim\limits_{x \to 1^+} g_n(x) = +\infty$.

**3. a)** $f$ étant décroissante sur tout intervalle de son domaine $D_f$, en particulier sur $[x ; nx]$ tel que $x > 1$ et $n \geq 2$, on a donc $\forall t \in [x ; nx]$ :

$\dfrac{1}{\ln(nx)} \leq f(t) \leq \dfrac{1}{\ln(x)}$ ; en intégrant on a :

$$\int_x^{nx} \dfrac{1}{\ln(nx)}\,dt \leq \int_x^{nx} f(t)\,dt \leq \int_x^{nx} \dfrac{1}{\ln(x)}\,dt \Rightarrow \dfrac{1}{\ln(nx)}\big[t\big]_x^{nx} \leq g_n(x) \leq \dfrac{1}{\ln(x)}\big[t\big]_x^{nx},$$

d'où $\dfrac{(n - 1)x}{\ln(nx)} \leq g_n(x) \leq \dfrac{(n - 1)x}{\ln(x)}$.

**b)** Comme $\lim\limits_{x \to +\infty} \dfrac{(n - 1)x}{\ln(nx)} = +\infty$, alors $\lim\limits_{x \to +\infty} g_n(x) = +\infty$ ; puis

$$\lim_{x \to +\infty} \dfrac{\frac{(n - 1)x}{\ln(nx)}}{x} = \lim_{x \to +\infty} \dfrac{n - 1}{\ln(nx)} = 0\ \text{et}\ \lim_{x \to +\infty} \dfrac{\frac{(n - 1)x}{\ln(x)}}{x} = \lim_{x \to +\infty} \dfrac{n - 1}{\ln(x)} = 0,$$

d'où $0 \leq \lim\limits_{x \to +\infty} \dfrac{g_n(x)}{x} \leq 0 \Rightarrow \lim\limits_{x \to +\infty} \dfrac{g_n(x)}{x} = 0$.

**4. a)** $g_n(x) = \displaystyle\int_x^{nx} f(t)\,dt \Rightarrow g_n'(x) = nf(nx) - f(x) \Rightarrow g_n'(x) = n\dfrac{1}{\ln(nx)} - \dfrac{1}{\ln x}$ ; alors $\forall x > 1$ :

$$g_n'(x) = \dfrac{n\ln(x) - \ln(nx)}{\ln(nx)\ln(x)}.$$

Soit $g_n'(x) = 0 \Rightarrow n\ln(x) - \ln(nx) = 0$ ; $x > 1 \Rightarrow \ln(x^n) = \ln(nx) \Rightarrow x^n = nx$ ; $x > 1 \Rightarrow x^{n-1} = n \Rightarrow x = \sqrt[n-1]{n}$.

Posons $x_n = n^{\frac{1}{n-1}}$ et $y_n = g_n\left(n^{\frac{1}{n-1}}\right)$ ; alors d'après 3.a) (avec $\ln x_n = \dfrac{\ln n}{n - 1}$ et $\ln(nx_n) = \dfrac{n\ln n}{n - 1}$) on obtient un encadrement de $y_n$ qui donne après calcul :

$$\dfrac{(n - 1)^2n^{\frac{-n+2}{n-1}}}{\ln(n)} \leq y_n \leq \dfrac{(n - 1)^2n^{\frac{1}{n-1}}}{\ln(n)}.$$

- Tableau de variations ($n\ln x - \ln(nx) = (n - 1)\ln x - \ln n$ est négatif pour $x < x_n$ et positif pour $x > x_n$) :

| $x$ | $1$ | | $x_n$ | | $+\infty$ |
|---|---|---|---|---|---|
| $g_n'(x)$ | | $-$ | $0$ | $+$ | |
| $g_n(x)$ | $+\infty$ | $\searrow$ | $y_n$ | $\nearrow$ | $+\infty$ |

**b)** Le point $\Omega_2$ de $(C_2)$ en lequel la tangente à $(C_2)$ est parallèle à l'axe des abscisses a pour abscisse $x_2 = 2$ et pour ordonnée $y_2$ qui vérifie : $\dfrac{1}{\ln(2)} \leq y_2 \leq \dfrac{2}{\ln(2)}$, soit $1{,}44 \leq y_2 \leq 2{,}89$.

On peut prendre la valeur moyenne $\dfrac{1}{2} \times \dfrac{3}{\ln(2)} \approx 2{,}16$ comme valeur approximative de cette ordonnée (la valeur exacte, $y_2 = \displaystyle\int_2^4 \dfrac{dt}{\ln t}$, est voisine de $1{,}92$).

- L'allure de $C_2$ : asymptote verticale $x = 1$, minimum $\Omega_2$ en $x = 2$, branche parabolique de direction $(Ox)$ en $+\infty$ (figure du corrigé non reproduite).
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 160-161). Erreurs du corrigé corrigées : en 4.b) il calcule « (1/2)(3/ln 2) ≈ (1/2)(30/6) = 2,5 » (ln 2 pris égal à 0,6) ; "
           "(1/2)(3/ln 2) ≈ 2,16, et la valeur exacte de y₂ est ≈ 1,92 (précisée) ; en 1) il écrit f′(x) « > 0 » alors que −1/(x ln²x) < 0 (son tableau est juste) ; "
           "le tableau de 4.a) a ses lignes g_n et g_n′ inversées ; en 3.a) il écrit g_n(t) pour g_n(x). Compléments : les valeurs de ln x_n et ln(n x_n) qui donnent l'encadrement de y_n, "
           "le signe de g_n′ et l'allure de C₂ décrite. Contrôlé par le calcul."),
   checks=[
    "same(diff(1/log(x), x), -1/(x*log(x)**2))",
    "all(0 < log(t0) < t0 - 1 for t0 in [Rational(11, 10), 2, 5]) and integ(1/(x - 1), 3, 6, log(Rational(5, 2)))",
    "(lambda m, x0: Integral(1/log(x), (x, x0, m*x0)).evalf(30) >= (m - 1)*x0/log(m*x0) and Integral(1/log(x), (x, x0, m*x0)).evalf(30) <= (m - 1)*x0/log(x0))(3, Rational(5, 2))",
    "same(3/log(3*x) - 1/log(x), (3*log(x) - log(3*x))/(log(3*x)*log(x)))",
    "all(close(m*log(m**(Rational(1, m - 1))) - log(m*m**(Rational(1, m - 1))), 0) for m in [2, 3, 5])",
    "all(close((m - 1)*m**(Rational(1, m - 1))/log(m*m**(Rational(1, m - 1))), (m - 1)**2*m**(Rational(2 - m, m - 1))/log(m)) and close((m - 1)*m**(Rational(1, m - 1))/log(m**(Rational(1, m - 1))), (m - 1)**2*m**(Rational(1, m - 1))/log(m)) for m in [2, 3, 5])",
    "1/log(2) < Integral(1/log(x), (x, 2, 4)).evalf(20) < 2/log(2) and close(Integral(1/log(x), (x, 2, 4)).evalf(20), 1.9224, 1e-3) and close(3/(2*log(2)), 2.164, 1e-3)",
])

_add("bac-c-2003-sn-math-ex2", IN, r"""
**1. a)** $W_n = \displaystyle\sum_{p=1}^{n} \dfrac{1}{p}$ ; on pose $\varphi(x) = \dfrac{1}{x}$ ; $x > 0$ ; $\varphi$ est décroissante sur $[p ; p + 1]$ où $p \in \mathbb{N}^*$.

Donc $\forall p \in \mathbb{N}^*$, $\forall t \in [p ; p + 1]$ : $\varphi(p + 1) \leq \varphi(t) \leq \varphi(p)$ ; en intégrant on trouve :

$$\dfrac{1}{p + 1}\int_p^{p+1} dt \leq \int_p^{p+1} \varphi(t)\,dt \leq \dfrac{1}{p}\int_p^{p+1} dt,$$

d'où $\forall p \in \mathbb{N}^*$ ; $\dfrac{1}{p + 1} \leq \ln(p + 1) - \ln p \leq \dfrac{1}{p}$ $\quad (1)$.

**b)** D'après (1) :

$$\begin{cases} \dfrac{1}{2} \leq \ln(2) - \ln 1 \leq 1 \\ \dfrac{1}{3} \leq \ln(3) - \ln 2 \leq \dfrac{1}{2} \\ \ldots \\ \dfrac{1}{n + 1} \leq \ln(n + 1) - \ln n \leq \dfrac{1}{n} \end{cases}$$

En additionnant membre à membre on trouve : $\displaystyle\sum_{p=2}^{n+1} \dfrac{1}{p} \leq \ln(n + 1) \leq \sum_{p=1}^{n} \dfrac{1}{p}$ ;

on peut écrire : $-1 + \displaystyle\sum_{p=1}^{n} \dfrac{1}{p} + \dfrac{1}{n + 1} \leq \ln(n + 1) \leq \sum_{p=1}^{n} \dfrac{1}{p}$, d'où $-1 + W_n + \dfrac{1}{n + 1} \leq \ln(n + 1) \leq W_n$.

On a d'une part : $\ln(n + 1) \leq W_n$ ; et d'autre part : $-1 + W_n + \dfrac{1}{n + 1} \leq \ln(n + 1)$, d'où $W_n + \dfrac{1}{n + 1} \leq 1 + \ln(n + 1)$ ; or $W_n \leq W_n + \dfrac{1}{n + 1} \Rightarrow W_n \leq 1 + \ln(n + 1)$.

Donc $\forall n \in \mathbb{N}^*$ : $\ln(n + 1) \leq W_n \leq 1 + \ln(n + 1)$ $\quad (2)$.

D'après (2) et puisque $\lim\limits_{n \to +\infty} \ln(n + 1) = +\infty$, on en déduit que : $\lim\limits_{n \to +\infty} W_n = +\infty$.

**2. a)** On a : $0 \leq x \leq 1 \Rightarrow e^0 \leq e^x \leq e^1$, d'où $1 \leq e^x \Rightarrow 2 \leq 1 + e^x \Rightarrow \dfrac{1}{2} \geq \dfrac{1}{1 + e^x}$ ; d'autre part : $1 \leq e^x \Rightarrow 1 + e^x \leq 2e^x \Rightarrow \dfrac{1}{1 + e^x} \geq \dfrac{1}{2e^x} \Rightarrow \dfrac{1}{1 + e^x} \geq \dfrac{e^{-x}}{2}$.

Donc $\forall x \in [0 ; 1]$ ; $\dfrac{e^{-x}}{2} \leq \dfrac{1}{1 + e^x} \leq \dfrac{1}{2}$ $\quad (3)$.

**b)** Nous avons : $\displaystyle\int_0^1 e^{-nx}\,dx = \dfrac{-1}{n}\left[e^{-nx}\right]_0^1 = \dfrac{-e^{-n} + e^0}{n} = \dfrac{1 - e^{-n}}{n} = V_n$.

On a (en multipliant (3) par $e^{-nx} > 0$) : $\dfrac{e^{-(n+1)x}}{2} \leq \dfrac{e^{-nx}}{1 + e^x} \leq \dfrac{e^{-nx}}{2}$ ; en intégrant on obtient : $\dfrac{1}{2}V_{n+1} \leq U_n \leq \dfrac{1}{2}V_n$.

**c)** De b) on a $\dfrac{1}{2}\lim\limits_{n \to +\infty} V_{n+1} \leq \lim\limits_{n \to +\infty} U_n \leq \dfrac{1}{2}\lim\limits_{n \to +\infty} V_n$, et puisque $\lim\limits_{n \to +\infty} V_n = \lim\limits_{n \to +\infty} \dfrac{1 - e^{-n}}{n} = 0$, on en déduit que $\lim\limits_{n \to +\infty} U_n = 0$.

D'autre part on a : $\dfrac{1}{2}nV_{n+1} \leq nU_n \leq \dfrac{1}{2}nV_n$ ; et puisque $\lim\limits_{n \to +\infty} nV_n = \lim\limits_{n \to +\infty} (1 - e^{-n}) = 1$ et $\lim\limits_{n \to +\infty} nV_{n+1} = \lim\limits_{n \to +\infty} \dfrac{n}{n + 1}(1 - e^{-n-1}) = 1$, alors $\lim\limits_{n \to +\infty} nU_n = \dfrac{1}{2}$.

**3. a)** En remarquant que : $\forall p > 0$ (entier) $\Rightarrow p \geq 1 \Rightarrow \dfrac{1}{p} \leq 1 \Rightarrow \dfrac{e^{-p}}{p} \leq e^{-p}$, on peut écrire : $\displaystyle\sum_{p=1}^{n} \dfrac{e^{-p}}{p} \leq \sum_{p=1}^{n} e^{-p}$ ; or $\displaystyle\sum_{p=1}^{n} e^{-p}$ est la somme des $n$ premiers termes d'une suite géométrique de premier terme $e^{-1}$ et de raison $e^{-1}$. D'où :

$$\sum_{p=1}^{n} e^{-p} = e^{-1}\dfrac{1 - (e^{-1})^n}{1 - e^{-1}} = \dfrac{e^{-1}}{1 - e^{-1}} - \dfrac{e^{-(n+1)}}{1 - e^{-1}} = \dfrac{1}{e - 1} - \dfrac{e^{-(n+1)}}{1 - e^{-1}} \leq \dfrac{1}{e - 1}.$$

Donc $0 \leq \displaystyle\sum_{p=1}^{n} \dfrac{e^{-p}}{p} \leq \dfrac{1}{e - 1}$.

**b)** On a : $V_n = \dfrac{1 - e^{-n}}{n}$ et $T_n = \displaystyle\sum_{p=1}^{n} V_p = \sum_{p=1}^{n} \dfrac{1}{p} - \sum_{p=1}^{n} \dfrac{e^{-p}}{p}$ ; d'où $T_n = W_n - \displaystyle\sum_{p=1}^{n} \dfrac{e^{-p}}{p}$ ; de la relation précédente, et comme $\lim\limits_{n \to +\infty} W_n = +\infty$, on en déduit que $\lim\limits_{n \to +\infty} T_n = +\infty$.

D'après 3.a), en multipliant par $-1$ on obtient : $-\dfrac{1}{e - 1} \leq -\displaystyle\sum_{p=1}^{n} \dfrac{e^{-p}}{p} \leq 0$ ; d'où

$W_n - \dfrac{1}{e - 1} \leq W_n - \displaystyle\sum_{p=1}^{n} \dfrac{e^{-p}}{p} \leq W_n \Rightarrow W_n - \dfrac{1}{e - 1} \leq T_n \leq W_n \Rightarrow \dfrac{W_n}{\ln(n)} - \dfrac{1}{(e - 1)\ln(n)} \leq \dfrac{T_n}{\ln(n)} \leq \dfrac{W_n}{\ln(n)}$ (pour $n \geq 2$).

En utilisant (2) : $\forall n \geq 2$ ; $\ln(n + 1) \leq W_n \leq 1 + \ln(n + 1) \Rightarrow \dfrac{\ln(n + 1)}{\ln(n)} \leq \dfrac{W_n}{\ln(n)} \leq \dfrac{1}{\ln(n)} + \dfrac{\ln(n + 1)}{\ln(n)}$ ;

or $\lim\limits_{n \to +\infty} \dfrac{\ln(n + 1)}{\ln(n)} = 1$, d'où $\lim\limits_{n \to +\infty} \dfrac{W_n}{\ln(n)} = 1$, puis $\lim\limits_{n \to +\infty} \dfrac{T_n}{\ln(n)} = 1$, d'après le théorème des gendarmes.

**c)** On a $S_n = \displaystyle\sum_{p=1}^{n} U_p$ et $\dfrac{1}{2}V_{p+1} \leq U_p \leq \dfrac{1}{2}V_p$ ; d'où

$$\dfrac{1}{2}\sum_{p=2}^{n+1} V_p \leq \sum_{p=1}^{n} U_p \leq \dfrac{1}{2}\sum_{p=1}^{n} V_p \Rightarrow \dfrac{1}{2}\big[T_{n+1} - V_1\big] \leq S_n \leq \dfrac{1}{2}T_n.$$

Or $\lim\limits_{n \to +\infty} T_n = +\infty$ ; on en déduit que $\lim\limits_{n \to +\infty} S_n = +\infty$ (et même $\lim\limits_{n \to +\infty} \dfrac{S_n}{\ln n} = \dfrac{1}{2}$).
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 161-162). Coquilles du corrigé corrigées : en 3.c) il écrit « ½V_{n−1} ≤ U_n » pour ½V_{n+1}, "
           "« ½[Σ T_{n+1} − V₁] » puis « ½T_{n+1} ≤ S_n » (le −V₁ disparaît ; la conclusion reste juste) ; en 3.b) les quotients par ln n supposent n ≥ 2. "
           "Complément : la limite de S_n/ln n en 3.c). Contrôlé par le calcul."),
   checks=[
    "all(Rational(1, k + 1) <= log(k + 1) - log(k) <= Rational(1, k) for k in [1, 2, 7])",
    "all(log(m + 1) <= harmonic(m) <= 1 + log(m + 1) for m in [1, 5, 40])",
    "all(exp(-x0)/2 <= 1/(1 + exp(x0)) <= Rational(1, 2) for x0 in [0, Rational(1, 3), 1])",
    "integ(exp(-4*x), 0, 1, (1 - exp(-4))/4) and (lambda U: (1 - exp(-5))/10 <= U <= (1 - exp(-4))/8)(Integral(exp(-4*x)/(1 + exp(x)), (x, 0, 1)).evalf(30))",
    "close(sum(exp(-k) for k in range(1, 9)), 1/(E - 1) - exp(-9)/(1 - exp(-1))) and sum(exp(-k)/k for k in range(1, 30)) <= 1/(E - 1)",
    "close(500*Integral(exp(-500*x)/(1 + exp(x)), (x, 0, 1)).evalf(30), Rational(1, 2), 2e-3)",
])

_add("bac-c-2003-sn-math-ex3", CPLX, r"""
**Partie A**

**1.** Figure illustrant les données : le triangle $ABC$, les triangles $ACQ$, $BAR$, $CBP$ et les points $P'$, $Q'$, $R'$ (figure du corrigé non reproduite).

**2. a)** Le triangle $P'CB$ est direct, rectangle isocèle en $P'$, donc $\begin{cases} (\overrightarrow{P'C}, \overrightarrow{P'B}) = \dfrac{\pi}{2}\ [2\pi] \\ P'C = P'B \end{cases} \Rightarrow \dfrac{p' - b}{p' - c} = e^{i\frac{\pi}{2}} \Rightarrow$

$p' - b = i(p' - c) \Rightarrow (1 - i)p' = b - ic \Rightarrow p' = \dfrac{b - ic}{1 - i}$.

De façon analogue en utilisant les triangles $Q'AC$ et $R'BA$, on obtient : $q' = \dfrac{c - ia}{1 - i}$ et $r' = \dfrac{a - ib}{1 - i}$.

**b)** $p' + q' + r' = \dfrac{b - ic}{1 - i} + \dfrac{c - ia}{1 - i} + \dfrac{a - ib}{1 - i} = \dfrac{(1 - i)(a + b + c)}{1 - i} = a + b + c$.

Le centre de gravité du triangle $ABC$ a pour affixe le nombre $\dfrac{a + b + c}{3}$ ; le centre de gravité du triangle $P'Q'R'$ a pour affixe le nombre $\dfrac{p' + q' + r'}{3}$. Puisque $a + b + c = p' + q' + r'$, alors les triangles $ABC$ et $P'Q'R'$ ont même centre de gravité $G$ d'affixe $g = \dfrac{a + b + c}{3}$.

**3.** Le triangle $CBP$ est direct, rectangle isocèle en $C$, donc : $\begin{cases} (\overrightarrow{CB}, \overrightarrow{CP}) = \dfrac{\pi}{2}\ [2\pi] \\ CB = CP \end{cases} \Rightarrow \dfrac{p - c}{b - c} = e^{i\frac{\pi}{2}} \Rightarrow p - c = i(b - c) \Rightarrow p = ib + (1 - i)c$.

- De façon analogue en utilisant les triangles $ACQ$ et $BAR$ rectangles et isocèles respectivement en $A$ et $B$, on obtient : $q = ic + (1 - i)a$ ; $r = ia + (1 - i)b$.

Le centre de gravité du triangle $PQR$ a pour affixe le nombre $\dfrac{p + q + r}{3}$ et on a :

$$\dfrac{p + q + r}{3} = \dfrac{ib + (1 - i)c + (1 - i)a + ia + (1 - i)b + ic}{3} = \dfrac{a + b + c}{3}.$$

Donc les triangles $ABC$ et $PQR$ ont même centre de gravité $G$.

**Partie B**

**1. a)** Le triangle $CQA$ est direct, rectangle isocèle en $A$, d'où $\begin{cases} (\overrightarrow{CQ}, \overrightarrow{CA}) = \dfrac{\pi}{4}\ [2\pi] \\ \dfrac{CA}{CQ} = \dfrac{1}{\sqrt{2}} \end{cases}$

Donc la similitude directe $s_1$ de centre $C$ transformant $Q$ en $A$ a pour angle $\dfrac{\pi}{4}$ et pour rapport $\dfrac{1}{\sqrt{2}}$ ; on obtient (triangle $CP'B$ rectangle isocèle en $P'$) : $\begin{cases} (\overrightarrow{CB}, \overrightarrow{CP'}) = \dfrac{\pi}{4}\ [2\pi] \\ \dfrac{CP'}{CB} = \dfrac{1}{\sqrt{2}} \end{cases} \Rightarrow s_1(B) = P'$.

**b)** De façon analogue, en utilisant le triangle $AQ'Q$ direct, rectangle isocèle en $Q'$, on obtient : $\begin{cases} (\overrightarrow{AQ'}, \overrightarrow{AQ}) = \dfrac{\pi}{4}\ [2\pi] \\ \dfrac{AQ}{AQ'} = \sqrt{2} \end{cases}$

Donc le rapport de la similitude $s_2$ de centre $A$ transformant $Q'$ en $Q$ est $\sqrt{2}$ et son angle est $\dfrac{\pi}{4}$.

On a (triangle $AR'B$ rectangle isocèle en $R'$) $\begin{cases} (\overrightarrow{AR'}, \overrightarrow{AB}) = \dfrac{\pi}{4}\ [2\pi] \\ \dfrac{AB}{AR'} = \sqrt{2} \end{cases} \Rightarrow s_2(R') = B$.

**2. a)** La composée $\sigma = s_1 \circ s_2$ de deux similitudes directes est une similitude directe dont le rapport est le produit des deux rapports et l'angle la somme des deux angles. Comme le rapport est égal à $1$, $\sigma$ est un déplacement ; comme son angle est $\dfrac{\pi}{2}$, on en déduit qu'il s'agit d'une rotation d'angle $\dfrac{\pi}{2}$.

**b)** On a : $Q' \xrightarrow{s_2} Q \xrightarrow{s_1} A$ et $R' \xrightarrow{s_2} B \xrightarrow{s_1} P'$ $\Rightarrow \sigma : \begin{cases} Q' \mapsto A \\ R' \mapsto P' \end{cases}$ et comme $\sigma$ est une rotation d'angle $\dfrac{\pi}{2}$, alors :

$$\begin{cases} P'A = R'Q' \\ (\overrightarrow{R'Q'}, \overrightarrow{P'A}) = \dfrac{\pi}{2}\ [2\pi] \end{cases}$$

**c)** En utilisant les affixes, on a :

$$\dfrac{a - p'}{q' - r'} = \dfrac{a - \frac{b - ic}{1 - i}}{\frac{c - ia}{1 - i} - \frac{a - ib}{1 - i}} = \dfrac{(1 - i)a - b + ic}{c - ia - a + ib} = \dfrac{(1 - i)a - b + ic}{-(1 + i)a + ib + c} = \dfrac{(1 - i)a - b + ic}{-i\big[(1 - i)a - b + ic\big]}$$

$$\dfrac{a - p'}{q' - r'} = -\dfrac{1}{i} = i \Rightarrow \begin{cases} P'A = R'Q' \\ (\overrightarrow{R'Q'}, \overrightarrow{P'A}) = \dfrac{\pi}{2}\ [2\pi] \end{cases}$$

**d)** On peut en déduire (par permutation circulaire) les relations suivantes :

$$\begin{cases} R'B = Q'P' \\ (\overrightarrow{Q'P'}, \overrightarrow{R'B}) = \dfrac{\pi}{2}\ [2\pi] \end{cases} \text{et} \begin{cases} Q'C = P'R' \\ (\overrightarrow{P'R'}, \overrightarrow{Q'C}) = \dfrac{\pi}{2}\ [2\pi] \end{cases}$$

**3. a)** Comme $P'A = R'Q'$, le point $A$ appartient au cercle de centre $P'$ et de rayon $R'Q'$ ; et comme $(\overrightarrow{R'Q'}, \overrightarrow{P'A}) = \dfrac{\pi}{2}\ [2\pi]$, le point $A$ appartient à la demi-droite d'origine $P'$ perpendiculaire à $(R'Q')$ et de vecteur directeur l'image de $\overrightarrow{R'Q'}$ par le quart de tour direct. L'intersection d'un cercle et d'une demi-droite dont l'origine est le centre de ce cercle est unique, d'où l'unicité du point $A$ (voir la figure du corrigé).

**b)** Pour construire les points $B$ et $C$ à partir des points $A$, $P'$, $Q'$ et $R'$ : on remarque que le triangle $AR'B$ est direct, rectangle isocèle en $R'$, d'où $B$ est l'image de $A$ par la rotation de centre $R'$ et d'angle $-\dfrac{\pi}{2}$.

Aussi le triangle $ACQ'$ est direct, rectangle isocèle en $Q'$, d'où $C$ est l'image de $A$ par la rotation de centre $Q'$ et d'angle $+\dfrac{\pi}{2}$.

**c)** Étant donnés l'existence et l'unicité de $A$ à partir des points $P'$, $Q'$ et $R'$, et l'existence et l'unicité des points $B$ et $C$ à partir des points $A$, $P'$, $Q'$ et $R'$, on en déduit l'existence et l'unicité du triangle $ABC$ solution du problème à partir d'un triangle $P'Q'R'$ donné.

**Partie C**

**1.** Figure illustrant les données et répondant à certaines questions (figure du corrigé non reproduite).

**2. a)** On considère la rotation $r\left(G ; \dfrac{2\pi}{3}\right)$ où $G$ est le centre de gravité du triangle $ABC$ ; $ABC$ est équilatéral direct, donc $r(B) = C$ et $r(C) = A$.

Posons $P'' = r(P')$ ; la rotation $r$ transforme le triangle $BP'C$ direct, isocèle rectangle en $P'$, en un triangle $CP''A$ direct, isocèle rectangle en $P''$. Puisque $CQ'A$ est un triangle direct isocèle rectangle en $Q'$, alors $P''$ coïncide avec $Q'$, d'où $r(P') = Q'$. De la même façon on démontre que $r(Q') = R'$ ($r(C) = A$, $r(A) = B$).

**b)** Les deux triangles $BPC$ et $CQA$ sont isométriques de même sens avec $r(B) = C$ et $r(C) = A$, alors $r(P) = Q$. De même, les deux triangles $CQA$ et $ARB$ sont isométriques de même sens avec $r(C) = A$ et $r(A) = B$, alors $r(Q) = R$.

**c)** On montre de même que $r(R') = P'$ et $r(R) = P$ ; donc $r$ : $P' \mapsto Q' \mapsto R' \mapsto P'$ et $P \mapsto Q \mapsto R \mapsto P$.

Chacun des deux triangles $P'Q'R'$ et $PQR$ est globalement invariant par $r\left(G ; \dfrac{2\pi}{3}\right)$, dont le centre est leur centre de gravité ; donc ces triangles sont équilatéraux.

**3. a)** Calcul de $GP'$ : soit $A'$ le milieu de $[BC]$ ; puisque $P'B = P'C$, $P'$ est un point de la médiatrice de $[BC]$, donc les points $G$, $A'$, $P'$ sont alignés et $A' \in [GP']$ ; donc :

$$GP' = GA' + A'P' = \dfrac{1}{3}AA' + A'B = \dfrac{1}{3} \times \dfrac{\sqrt{3}}{2}a + \dfrac{1}{2}a = \left(\dfrac{\sqrt{3}}{6} + \dfrac{1}{2}\right)a = \left(\dfrac{3 + \sqrt{3}}{6}\right)a.$$

- Caractérisation de $\sigma_1$ : la similitude $\sigma_1$ de centre $G$ transforme $(B ; C ; A)$ en $(P' ; Q' ; R')$ ; le rapport de $\sigma_1$ est $k_1 = \dfrac{GP'}{GB}$ :

$$k_1 = \dfrac{\frac{3 + \sqrt{3}}{6}a}{\frac{2}{3} \times \frac{\sqrt{3}}{2}a} = \dfrac{3 + \sqrt{3}}{2\sqrt{3}} \Rightarrow k_1 = \dfrac{1 + \sqrt{3}}{2}.$$

- L'angle $\theta_1$ de $\sigma_1$ est : $\theta_1 = (\overrightarrow{GB}, \overrightarrow{GP'}) = (\overrightarrow{GB}, \overrightarrow{GA'}) = \dfrac{\pi}{3}$.

**b)** Calcul de $GP$ : d'après le théorème de la médiane, et puisque $P'$ est le milieu de $[BP]$, on a :

$$2GP'^2 = GP^2 + GB^2 - \dfrac{BP^2}{2} \Rightarrow GP^2 = 2 \times \left(\dfrac{3 + \sqrt{3}}{6}\right)^2a^2 - \left(\dfrac{\sqrt{3}}{3}\right)^2a^2 + \dfrac{2a^2}{2} \Rightarrow GP^2 = \dfrac{4 + \sqrt{3}}{3}a^2 \Rightarrow GP = a\sqrt{\dfrac{4 + \sqrt{3}}{3}}.$$

- Caractérisation de $\sigma_2$ : la similitude directe $\sigma_2$ de centre $G$ transforme $(B ; C ; A)$ en $(P ; Q ; R)$ ; son rapport est

$$k_2 = \dfrac{GP}{GB} = \dfrac{a\sqrt{\frac{4 + \sqrt{3}}{3}}}{\frac{2}{3} \times \frac{\sqrt{3}}{2}a} = \dfrac{a\sqrt{\frac{4 + \sqrt{3}}{3}}}{a\sqrt{\frac{1}{3}}} \Rightarrow k_2 = \sqrt{4 + \sqrt{3}}.$$

- L'angle $\theta_2$ de $\sigma_2$ est $\theta_2 = (\overrightarrow{GB}, \overrightarrow{GP})$ ; d'après Al-Kashi :

$$\cos\theta_2 = \dfrac{GB^2 + GP^2 - BP^2}{2\,GB \cdot GP} = \dfrac{\frac{1}{3}a^2 + \frac{4 + \sqrt{3}}{3}a^2 - 2a^2}{2 \times \frac{1}{\sqrt{3}}a \times a\sqrt{\frac{4 + \sqrt{3}}{3}}} = \dfrac{\frac{\sqrt{3} - 1}{3}}{\frac{2}{3}\sqrt{4 + \sqrt{3}}} \Rightarrow \cos\theta_2 = \dfrac{\sqrt{3} - 1}{2\sqrt{4 + \sqrt{3}}}.$$

**c)** Aires des triangles $PQR$ et $P'Q'R'$ en fonction de celle du triangle $ABC$ :

- puisque la similitude directe $\sigma_1$ de rapport $k_1 = \dfrac{1 + \sqrt{3}}{2}$ transforme le triangle $ABC$ en $P'Q'R'$, alors : $\text{Aire}(P'Q'R') = \left(\dfrac{1 + \sqrt{3}}{2}\right)^2\text{Aire}(ABC) = \dfrac{2 + \sqrt{3}}{2}\text{Aire}(ABC)$ ;
- puisque la similitude directe $\sigma_2$ de rapport $k_2 = \sqrt{4 + \sqrt{3}}$ transforme le triangle $ABC$ en $PQR$, alors : $\text{Aire}(PQR) = \left(\sqrt{4 + \sqrt{3}}\right)^2\text{Aire}(ABC) = (4 + \sqrt{3})\,\text{Aire}(ABC)$.

**4.** $f = \sigma_1 \circ r$ est la composée de deux similitudes directes, c'est une similitude directe.

- $\sigma_1$ et $r$ ont même centre $G$, donc $G$ est le centre de $f$.
- Le rapport de $f$ est celui de $\sigma_1$, donc il est égal à $\dfrac{1 + \sqrt{3}}{2}$.
- L'angle $\theta$ de $f$ est la somme des angles de $\sigma_1$ et de $r$ : $\theta = \dfrac{\pi}{3} + \dfrac{2\pi}{3} = \pi$.

On en déduit donc que $f$ est l'homothétie de centre $G$ et de rapport $k' = \dfrac{-1 - \sqrt{3}}{2}$.

Images par $f$ des points demandés : $A \xrightarrow{r} B \xrightarrow{\sigma_1} P'$, $B \xrightarrow{r} C \xrightarrow{\sigma_1} Q'$, $C \xrightarrow{r} A \xrightarrow{\sigma_1} R'$, donc $f$ : $A \mapsto P'$, $B \mapsto Q'$, $C \mapsto R'$.

$\text{Aire}(P'Q'R') = \left(\dfrac{-1 - \sqrt{3}}{2}\right)^2 \times \text{Aire}(ABC) = \dfrac{2 + \sqrt{3}}{2} \times \text{Aire}(ABC)$.

On peut remarquer que :

- pour une autre raison, $(P' ; Q' ; R')$ est un triangle équilatéral ;
- $G$, $A$, $P'$ sont alignés ; $G$, $B$, $Q'$ sont alignés ; $G$, $C$, $R'$ sont alignés ;
- $(AB) \parallel (P'Q')$, $(BC) \parallel (Q'R')$, $(AC) \parallel (P'R')$, car les triangles $ABC$ et $P'Q'R'$ sont homothétiques.
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 162-166). Erreurs du corrigé corrigées : en C.3.b) il écrit cos θ₂ = (GB² + GP² − BP²)/(GB·GP) en oubliant le facteur 2 "
           "d'Al-Kashi, d'où cos θ₂ = (√3 − 1)/√(4 + √3) au lieu de (√3 − 1)/(2√(4 + √3)) ≈ 0,153 ; en C.4) il donne Aire(P′Q′R′) = (2 + √3) Aire(ABC), "
           "or ((1 + √3)/2)² = (2 + √3)/2. Coquilles : en B.1.b) le triangle « AQ′Q rectangle isocèle en A » l'est en Q′, et « S₂ transformant Q en Q′ » pour Q′ en Q. "
           "Complément : en B.3.a) le sens de la demi-droite. Contrôlé sur un triangle quelconque et sur le triangle équilatéral A = 0, B = 1, C = e^{iπ/3}."),
   checks=[
    "(lambda a, b, c: close((b + I*(c - b) - b)/((b - I*c)/(1 - I) - c)*0 + ((b - I*c)/(1 - I) - b)/((b - I*c)/(1 - I) - c), I) and close((b - I*c)/(1 - I), (b + (I*b + (1 - I)*c))/2))(Rational(1, 5) + I/10, Rational(21, 10) + 3*I/10, Rational(9, 10) + 17*I/10)",
    "(lambda a, b, c: close((b - I*c)/(1 - I) + (c - I*a)/(1 - I) + (a - I*b)/(1 - I), a + b + c) and close(I*b + (1 - I)*c + I*c + (1 - I)*a + I*a + (1 - I)*b, a + b + c))(Rational(1, 5) + I/10, Rational(21, 10) + 3*I/10, Rational(9, 10) + 17*I/10)",
    "(lambda a, b, c: (lambda pp, qq, rr: close((a - pp)/(qq - rr), I) and close((b - qq)/(rr - pp), I) and close((c - rr)/(pp - qq), I) and close(rr - I*(a - rr), b) and close(qq + I*(a - qq), c))((b - I*c)/(1 - I), (c - I*a)/(1 - I), (a - I*b)/(1 - I)))(Rational(1, 5) + I/10, Rational(21, 10) + 3*I/10, Rational(9, 10) + 17*I/10)",
    "(lambda a, b, c: (lambda q: close((a - c)/(q - c), exp(I*pi/4)/sqrt(2)) and close(c + (a - c)/(q - c)*(b - c), (b - I*c)/(1 - I)))(I*c + (1 - I)*a))(Rational(1, 5) + I/10, Rational(21, 10) + 3*I/10, Rational(9, 10) + 17*I/10)",
    "(lambda c: (lambda g, pp, p: close(Abs(pp - g), (3 + sqrt(3))/6) and close((pp - g)/(1 - g), (1 + sqrt(3))/2*exp(I*pi/3)) and close(Abs(p - g)**2, (4 + sqrt(3))/3) and close(Abs((p - g)/(1 - g)), sqrt(4 + sqrt(3))) and close(cos(arg((p - g)/(1 - g))), (sqrt(3) - 1)/(2*sqrt(4 + sqrt(3)))))((1 + c)/3, (1 - I*c)/(1 - I), I + (1 - I)*c))(exp(I*pi/3))",
    "close(((1 + sqrt(3))/2)**2, (2 + sqrt(3))/2) and (lambda c: (lambda g: close(g - (1 + sqrt(3))/2*(0 - g), (1 - I*c)/(1 - I)))((1 + c)/3))(exp(I*pi/3))",
])

_add("bac-c-2003-sc-math-ex1", CON, r"""
**1.** $z^2 - (4\cos t)z + 4 + 5\sin^2 t = 0$ où $t \in [0 ; \pi[$.

$\Delta = (4\cos t)^2 - 4(4 + 5\sin^2 t) = 16\cos^2 t - 16 - 20\sin^2 t = 16(\cos^2 t - 1) - 20\sin^2 t = -36\sin^2 t = (6i\sin t)^2$.

Les solutions de l'équation $(E)$ sont :

$$z_1 = \dfrac{4\cos t + 6i\sin t}{2} = 2\cos t + 3i\sin t\ ;\quad z_2 = \dfrac{4\cos t - 6i\sin t}{2} = 2\cos t - 3i\sin t.$$

($\operatorname{Im}(z_1) = 3\sin t \geq 0$ pour $t \in [0 ; \pi[$.)

**2. a)** Soient $M_1(x ; y)$ et $M_2$ les points d'affixes $z_1$ et $z_2$. Alors

$$\begin{cases} x = 2\cos t \\ y = 3\sin t \end{cases} ;\ t \in [0 ; \pi[ \iff \begin{cases} \dfrac{x}{2} = \cos t \\ \dfrac{y}{3} = \sin t \end{cases} \Rightarrow \begin{cases} \dfrac{x^2}{2^2} = \cos^2 t \\ \dfrac{y^2}{3^2} = \sin^2 t \end{cases} \Rightarrow \dfrac{x^2}{2^2} + \dfrac{y^2}{3^2} = 1.$$

Donc lorsque $t$ décrit $[0 ; \pi[$, le point $M_1$ décrit la demi-ellipse $\Gamma_1$ (d'ordonnées positives) de l'ellipse $\Gamma$ d'équation cartésienne : $\dfrac{x^2}{2^2} + \dfrac{y^2}{3^2} = 1$.

Comme $z_2 = \bar{z}_1$, alors $M_2$ est le symétrique de $M_1$ par rapport à l'axe des abscisses, d'où $M_2$ décrit l'autre moitié $\Gamma_2$ de l'ellipse $\Gamma$ (ensemble, $M_1$ et $M_2$ décrivent $\Gamma$ privée du point $(-2 ; 0)$, obtenu seulement pour $t = \pi$).

**b)** Éléments caractéristiques de $\Gamma$ dans le repère $(O ; \vec{u}, \vec{v})$ :

- équation cartésienne : $\dfrac{x^2}{2^2} + \dfrac{y^2}{3^2} = 1$ ;
- centre : $O(0 ; 0)$ ;
- sommets : $A(2 ; 0)$ ; $A'(-2 ; 0)$ ; $B(0 ; 3)$ ; $B'(0 ; -3)$ ;
- axe focal : $(Oy)$ ;
- foyers : $F(0 ; \sqrt{5})$ ; $F'(0 ; -\sqrt{5})$ ($c^2 = 9 - 4 = 5$) ;
- excentricité : $e = \dfrac{\sqrt{5}}{3}$.

**c)** Pour $t = \dfrac{\pi}{6}$ : $z_1 = \sqrt{3} + \dfrac{3}{2}i$ et $z_2 = \sqrt{3} - \dfrac{3}{2}i$ (voir figure).

**3. a)** $f$ est l'application définie par $z' = \dfrac{5z + \bar{z}}{4}$ ; à partir de l'expression de $f$ on a :

$$x' + iy' = \dfrac{5(x + iy) + (x - iy)}{4}\ \text{d'où}\ \begin{cases} x' = \dfrac{3}{2}x \\ y' = y \end{cases}$$

**b)** D'après 3.a) on a $\begin{cases} x = \dfrac{2}{3}x' \\ y = y' \end{cases}$ ; en remplaçant dans l'équation de $\Gamma$ on trouve $\dfrac{\left(\frac{2}{3}x'\right)^2}{2^2} + \dfrac{y'^2}{3^2} = 1$, d'où $x'^2 + y'^2 = 9 \Rightarrow \Gamma' = \mathscr{C}_{(O ; 3)}$ : le cercle de centre $O$ et de rayon $3$.

- Figure illustrant les données et répondant à certaines questions : $\Gamma$, $\Gamma'$, le cercle $\Gamma''$ de centre $O$ et de rayon $2$, les points $M_1$, $M_2$ (figure du corrigé non reproduite).

**c)** On prend un point $M'(x' ; y')$ du cercle $\Gamma'$. Soient $N$ et $P$ ses projetés orthogonaux respectifs sur les axes $(Ox)$ et $(Oy)$. On peut construire le point $M(x ; y)$ antécédent de $M'(x' ; y')$ par l'application $f$ par deux méthodes :

**Méthode 1 :** puisque $\begin{cases} x = \dfrac{2}{3}x' \\ y = y' \end{cases}$, $M(x ; y)$ est le point du segment $[PM']$ qui vérifie : $\overrightarrow{PM} = \dfrac{2}{3}\overrightarrow{PM'}$.

**Méthode 2 :** utilisation des deux cercles $\Gamma'$ et $\Gamma''$ de centre $O$ et de rayons respectifs $3$ et $2$. Soient $D$ la droite passant par $P$ et orthogonale à $(Oy)$, et $D'$ la droite passant par le point d'intersection de $\Gamma''$ et de $[OM']$ et orthogonale à $(Ox)$. Alors $M(x ; y)$ est le point d'intersection des droites $D$ et $D'$.
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 167-168). Coquilles du corrigé corrigées : le sommet B′ écrit (−3 ; 0) au lieu de (0 ; −3) ; "
           "t ∈ [0 ; π] au lieu de [0 ; π[ ; en 3.c) le point noté Q (non défini) est le projeté P de M′ sur (Oy), et la phrase finale de la méthode 2, qui répète la méthode 1, est supprimée. "
           "Compléments : le point (−2 ; 0) non atteint en 2.a), les affixes de M₁ et M₂ pour t = π/6 en 2.c). Contrôlé par le calcul."),
   checks=[
    "(lambda s: close((2*cos(s) + 3*I*sin(s))**2 - 4*cos(s)*(2*cos(s) + 3*I*sin(s)) + 4 + 5*sin(s)**2, 0) and close((2*cos(s) - 3*I*sin(s))**2 - 4*cos(s)*(2*cos(s) - 3*I*sin(s)) + 4 + 5*sin(s)**2, 0))(Rational(7, 5))",
    "same((2*cos(x))**2/4 + (3*sin(x))**2/9, 1) and close(sqrt(9 - 4)/3, sqrt(5)/3)",
    "close(2*cos(pi/6) + 3*I*sin(pi/6), sqrt(3) + 3*I/2)",
    "(lambda z: close((5*z + conjugate(z))/4, 3*re(z)/2 + I*im(z)))(Rational(7, 3) - 5*I/4)",
    "same((3*cos(x)*2/3)**2/4 + (3*sin(x))**2/9, 1)",
])

_add("bac-c-2003-sc-math-ex2", SIM, r"""
**1.** Figure illustrant les données : les cercles $\Gamma_1$, $\Gamma_2$, $\Gamma_3$ de centres $M$, $N$, $P$, le point $K$ et les points $A$, $B$, $C$ (figure du corrigé non reproduite).

**2. a)** On a : $r_1 = s_{(KB)} \circ s_{(KA)}$ ; $r_2 = s_{(KP)} \circ s_{(KC)}$ et $f = s_{(KB)} \circ s_{(KA)} \circ s_{(KC)}$.

Chacune des transformations $r_1$ et $r_2$ est un déplacement, car c'est la composée de deux antidéplacements ; ce sont deux rotations de même centre $K$ (les axes se coupent en $K$).

**b)** Les droites $(KA)$, $(KB)$ et $(KC)$ sont les médiatrices respectives des segments $[MN]$, $[NP]$ et $[PM]$ (cordes communes de deux cercles de même rayon). Donc :

$r_1(M) = s_{(KB)}\big(s_{(KA)}(M)\big) = s_{(KB)}(N) = P$ ; $\quad r_2(M) = s_{(KP)}\big(s_{(KC)}(M)\big) = s_{(KP)}(P) = P$.

On remarque que $r_1(M) = r_2(M)$ d'une part, et d'autre part $r_1$ et $r_2$ ont même centre $K$ (et $M \neq K$), donc $r_1 = r_2$.

**c)** Comme $r_1 = r_2$, on obtient : $s_{(KB)} \circ s_{(KA)} = s_{(KP)} \circ s_{(KC)}$, d'où $s_{(KB)} \circ s_{(KA)} \circ s_{(KC)} = s_{(KP)}$ ; donc $f$ est la réflexion d'axe $(KP)$.

**3. a)** On remarque que les droites $(KA)$, $(KB)$ et $(KC)$ sont les médiatrices respectives des segments $[MN]$, $[NP]$ et $[PM]$ ; en plus on peut écrire :

$(\overrightarrow{KA}, \overrightarrow{KB}) = (\overrightarrow{KA}, \overrightarrow{KC}) + (\overrightarrow{KC}, \overrightarrow{KP}) + (\overrightarrow{KP}, \overrightarrow{KB})\ [\pi]$, et on a :

$$(\overrightarrow{KA}, \overrightarrow{KC}) = (\overrightarrow{KA}, \overrightarrow{KM}) + (\overrightarrow{KM}, \overrightarrow{KC})\ [\pi] = \dfrac{1}{2}(\overrightarrow{KN}, \overrightarrow{KM}) + \dfrac{1}{2}(\overrightarrow{KM}, \overrightarrow{KP})\ [\pi] = \dfrac{1}{2}(\overrightarrow{KN}, \overrightarrow{KP})\ [\pi] ;$$

$(\overrightarrow{KP}, \overrightarrow{KB}) = \dfrac{1}{2}(\overrightarrow{KP}, \overrightarrow{KN})\ [\pi]$ $\Rightarrow (\overrightarrow{KA}, \overrightarrow{KB}) = \dfrac{1}{2}(\overrightarrow{KN}, \overrightarrow{KP}) + (\overrightarrow{KC}, \overrightarrow{KP}) + \dfrac{1}{2}(\overrightarrow{KP}, \overrightarrow{KN})\ [\pi]$,

d'où $(\overrightarrow{KA}, \overrightarrow{KB}) = (\overrightarrow{KC}, \overrightarrow{KP})\ [\pi]$ $\quad (1)$.

De façon analogue (par permutation circulaire) on obtient les deux relations suivantes :

$(\overrightarrow{KB}, \overrightarrow{KC}) = (\overrightarrow{KA}, \overrightarrow{KM})\ [\pi]$ $\quad (2)$ ; $\quad (\overrightarrow{KC}, \overrightarrow{KA}) = (\overrightarrow{KB}, \overrightarrow{KN})\ [\pi]$ $\quad (3)$.

**b)** On a : $(\overrightarrow{KA}, \overrightarrow{BC}) = (\overrightarrow{KA}, \overrightarrow{KB}) + (\overrightarrow{KB}, \overrightarrow{BC})\ [\pi]$.

Comme $(\overrightarrow{KA}, \overrightarrow{KB}) = (\overrightarrow{KC}, \overrightarrow{KP})\ [\pi]$ et $(\overrightarrow{KB}, \overrightarrow{BC}) = \dfrac{1}{2}(\overrightarrow{PK}, \overrightarrow{PC}) = (\overrightarrow{KP}, \overrightarrow{PM})\ [\pi]$, alors en sommant on obtient :

$(\overrightarrow{KA}, \overrightarrow{KB}) + (\overrightarrow{KB}, \overrightarrow{BC}) = (\overrightarrow{KC}, \overrightarrow{PM})\ [\pi]$. Or $(\overrightarrow{KC}, \overrightarrow{PM}) = \dfrac{\pi}{2}\ [\pi]$ ($(KC)$ est la médiatrice de $[PM]$) ; alors

$(\overrightarrow{KA}, \overrightarrow{BC}) = \dfrac{\pi}{2}\ [\pi]$ $\quad (1')$.

**c)** On démontre de même façon que : $(\overrightarrow{KB}, \overrightarrow{CA}) = \dfrac{\pi}{2}\ [\pi]$ $\quad (2')$ et $(\overrightarrow{KC}, \overrightarrow{AB}) = \dfrac{\pi}{2}\ [\pi]$ $\quad (3')$.

D'après $(1')$, $(2')$ et $(3')$, on en déduit que le point $K$ est l'orthocentre du triangle $ABC$.

**4.** $\Gamma_4$ et $\Gamma_5$ sont les deux cercles circonscrits aux triangles $ABC$ et $MNP$. Pour montrer que les cinq cercles $\Gamma_1$, $\Gamma_2$, $\Gamma_3$, $\Gamma_4$ et $\Gamma_5$ sont de même rayon, on note $r$ le rayon des cercles $\Gamma_1$, $\Gamma_2$, $\Gamma_3$ et $r'$ celui de $\Gamma_4$.

D'une part, parce que le point $K$ appartient aux cercles $\Gamma_1$, $\Gamma_2$, $\Gamma_3$ de même rayon $r$ et de centres respectifs $M$, $N$ et $P$, on a $MK = NK = PK = r$ ; donc les points $M$, $N$ et $P$ appartiennent au même cercle de centre $K$ et de rayon $r$, autrement dit le cercle $\Gamma_5$ circonscrit au triangle $MNP$ ; d'où les cercles $\Gamma_1$, $\Gamma_2$, $\Gamma_3$ et $\Gamma_5$ sont de même rayon $r$.

D'autre part, utilisons les propriétés du rayon d'un cercle circonscrit :

- dans le triangle $BKC$ on a : $BC = 2r\sin\widehat{BKC}$, où $r$ est le rayon du cercle $\Gamma_3$ de centre $P$ passant par $B$, $K$ et $C$ ;
- dans le triangle $ABC$ on a : $BC = 2r'\sin\widehat{BAC}$, où $r'$ est le rayon du cercle $\Gamma_4$ circonscrit au triangle $ABC$.

Soit $K'$ le symétrique du point $K$, orthocentre du triangle $ABC$, par rapport à $(BC)$ ; alors $K' \in \Gamma_4$. Comme $\sin\widehat{BAC} = \sin\widehat{BK'C}$ et $\sin\widehat{BK'C} = \sin\widehat{BKC}$, alors $\sin\widehat{BAC} = \sin\widehat{BKC}$, d'où $r = r'$, et par conséquent $\Gamma_4$ et $\Gamma_3$ sont de même rayon.

Conclusion : les cinq cercles $\Gamma_1$, $\Gamma_2$, $\Gamma_3$, $\Gamma_4$ et $\Gamma_5$ sont de même rayon.
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 168-169). Coquilles du corrigé corrigées : en 3.a) la relation (2) est imprimée « (KA, KC) = (KA, KM) » ; "
           "par permutation circulaire c'est (KB, KC) = (KA, KM) (vérifié par le calcul) ; en 4) « les cercles Γ₂, Γ₃, Γ₄ et Γ₅ » pour Γ₁, Γ₂, Γ₃ et Γ₅. "
           "Compléments : la raison pour laquelle (KA), (KB), (KC) sont médiatrices, et M ≠ K en 2.b). Contrôlé sur K = 0, M = e^{2,3i}, N = e^{0,4i}, P = e^{−1,7i} (A = M + N, B = N + P, C = P + M)."),
   checks=[
    "(lambda M, N, P: close(Abs(M + N - M), 1) and close(Abs(N + P - P), 1) and close(conjugate(M)*(M + N)/Abs(M + N)**2*(M + N), N) and close(conjugate(N)*(N + P)/Abs(N + P)**2*(N + P), P))(exp(Rational(23, 10)*I), exp(Rational(2, 5)*I), exp(-Rational(17, 10)*I))",
    "(lambda M, N, P: close(im((N + P)*(P + M)/((M + N)*P)), 0) and close(im((P + M)*(M + N)/((N + P)*M)), 0) and close(im((M + N)*(N + P)/((P + M)*N)), 0) and not close(im((P + M)*(M + N)/((M + N)*M)), 0))(exp(Rational(23, 10)*I), exp(Rational(2, 5)*I), exp(-Rational(17, 10)*I))",
    "(lambda M, N, P: close(re((M + N)*conjugate((P + M) - (N + P))), 0) and close(re((N + P)*conjugate((M + N) - (P + M))), 0) and close(re((P + M)*conjugate((N + P) - (M + N))), 0))(exp(Rational(23, 10)*I), exp(Rational(2, 5)*I), exp(-Rational(17, 10)*I))",
    "(lambda M, N, P: close(Abs((M + N) - (M + N + P)), 1) and close(Abs((N + P) - (M + N + P)), 1) and close(Abs((P + M) - (M + N + P)), 1))(exp(Rational(23, 10)*I), exp(Rational(2, 5)*I), exp(-Rational(17, 10)*I))",
])

_add("bac-c-2003-sc-math-ex3", FN, r"""
**Partie A**

Étude et représentation graphique de la fonction $f_1$ : $f_1(x) = f(x) = (2 + \sin x)e^{1+x}$.

**1. a)** On peut écrire : $\forall x \in \mathbb{R}$,

$$\cos x + \sin x = \sqrt{2}\left(\dfrac{1}{\sqrt{2}}\cos x + \dfrac{1}{\sqrt{2}}\sin x\right) = \sqrt{2}\left(\cos\dfrac{\pi}{4}\cos x + \sin\dfrac{\pi}{4}\sin x\right),\ \text{d'où}\ \cos x + \sin x = \sqrt{2}\cos\left(x - \dfrac{\pi}{4}\right).$$

**b)** $f'(x) = (2 + \sin x + \cos x)e^{1+x}$ ; or d'après 1.a) on en déduit que : $f'(x) = \left(2 + \sqrt{2}\cos\left(x - \dfrac{\pi}{4}\right)\right)e^{1+x}$.

On a : $\forall x \in \mathbb{R}$, $2 + \sqrt{2}\cos\left(x - \dfrac{\pi}{4}\right) \geq 2 - \sqrt{2} > 0 \Rightarrow f'(x) > 0$, d'où $f$ est strictement croissante.

**2. a)** On a : $\forall x \in \mathbb{R}$, $-1 \leq \sin x \leq 1 \Rightarrow 1 \leq 2 + \sin x \leq 3$, d'où $\forall x \in \mathbb{R}$ : $e^{1+x} \leq f(x) \leq 3e^{1+x}$ $\quad [1]$.

**b)** Calcul de limites :

- comme $\lim\limits_{x \to -\infty} 3e^{1+x} = 0$, et selon $[1]$ : $\lim\limits_{x \to -\infty} f(x) = 0$ ;
- comme $\lim\limits_{x \to +\infty} e^{1+x} = +\infty$, et selon $[1]$ : $\lim\limits_{x \to +\infty} f(x) = +\infty$ ;
- comme $\lim\limits_{x \to +\infty} \dfrac{e^{1+x}}{x} = +\infty$, et selon $[1]$ (pour $x > 0$, $\dfrac{f(x)}{x} \geq \dfrac{e^{1+x}}{x}$) : $\lim\limits_{x \to +\infty} \dfrac{f(x)}{x} = +\infty$.

Interprétation géométrique :

- la courbe représentative de $f$ admet une asymptote horizontale d'équation $y = 0$ au voisinage de $-\infty$ ;
- la courbe représentative de $f$ admet au voisinage de $+\infty$ une branche parabolique de direction $(Oy)$.

**3.** Tableau de variations de $f$ :

| $x$ | $-\infty$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | | $+$ | |
| $f(x)$ | $0$ | $\nearrow$ | $+\infty$ |

La fonction $f$ est continue et strictement croissante sur $\mathbb{R}$ et $f(\mathbb{R}) = ]0 ; +\infty[$, donc $f$ réalise une bijection de $\mathbb{R}$ sur $\mathbb{R}_+^*$.

**4.** On a : $f'(x) = (2 + \sin x + \cos x)e^{1+x}$ ; d'où

$$f''(x) = (-\sin x + \cos x)e^{1+x} + (2 + \sin x + \cos x)e^{1+x} = (2 + 2\cos x)e^{1+x},\ \text{d'où}\ f''(x) = 2(1 + \cos x)e^{1+x}\ ;\ \forall x \in \mathbb{R}.$$

**5. a)** D'après $[1]$ : $\forall x \in \mathbb{R}$, $e^{1+x} \leq f(x) \leq 3e^{1+x}$, d'où $C_1$ est située entre les courbes $\Gamma_1$ et $\Gamma_2$ représentatives respectivement de $g$ et $h$ définies par : $g(x) = 3e^{1+x}$ ; $h(x) = e^{1+x}$ ; et comme $h(x) \leq f(x) \leq g(x)$, alors $\Gamma_1$ est au-dessus de $\Gamma_2$.

**b)** Pour déterminer les points de contact de $(C_1)$ avec $\Gamma_1$, il suffit de résoudre l'équation :

$g(x) = f(x) \iff 3e^{1+x} = (2 + \sin x)e^{1+x} \iff \sin x = 1 \iff x = \dfrac{\pi}{2} + 2k\pi$ ; $k \in \mathbb{Z}$, d'où les points de contact de $(C_1)$ avec $\Gamma_1$ sont de type : $M_k\left(\dfrac{\pi}{2} + 2k\pi ; 3e^{1+\frac{\pi}{2}+2k\pi}\right)$ avec $k \in \mathbb{Z}$.

Pour déterminer les points de contact de $(C_1)$ avec $\Gamma_2$, il suffit de résoudre l'équation :

$h(x) = f(x) \iff e^{1+x} = (2 + \sin x)e^{1+x} \iff \sin x = -1 \iff x = -\dfrac{\pi}{2} + 2k\pi$ ; $k \in \mathbb{Z}$ ; d'où les points de contact de $(C_1)$ avec $\Gamma_2$ sont de type : $N_k\left(-\dfrac{\pi}{2} + 2k\pi ; e^{1-\frac{\pi}{2}+2k\pi}\right)$ avec $k \in \mathbb{Z}$.

- Nous savons que deux courbes sont tangentes en un point si elles admettent la même tangente en ce point.

On a : $\forall x \in \mathbb{R}$, $f'(x) = (2 + \sin x + \cos x)e^{1+x}$, d'où $f'\left(-\dfrac{\pi}{2} + 2k\pi\right) = e^{1-\frac{\pi}{2}+2k\pi}$. Puis $\forall x \in \mathbb{R}$, $h'(x) = e^{1+x}$, donc $h'\left(-\dfrac{\pi}{2} + 2k\pi\right) = e^{1-\frac{\pi}{2}+2k\pi}$.

Puisque $f'\left(-\dfrac{\pi}{2} + 2k\pi\right) = h'\left(-\dfrac{\pi}{2} + 2k\pi\right)$, les deux tangentes ont le même coefficient directeur et passent par le même point $N_k$, donc les deux tangentes sont confondues ; d'où les courbes $(C_1)$ et $\Gamma_2$ sont tangentes en leurs points de contact.

De façon analogue ($f'\left(\dfrac{\pi}{2} + 2k\pi\right) = 3e^{1+\frac{\pi}{2}+2k\pi} = g'\left(\dfrac{\pi}{2} + 2k\pi\right)$), on démontre que les courbes $(C_1)$ et $\Gamma_1$ sont tangentes en leurs points de contact.

**6.** Courbes représentatives demandées : $(C_1)$, $\Gamma_1$ et $\Gamma_2$ sur $[-\pi ; \pi]$ (figure du corrigé non reproduite).

**7.** Calcul d'aire : soit $A$ l'aire du domaine plan limité par la courbe $(C_1)$, l'axe des abscisses et les droites d'équations respectives $x = 0$ et $x = 1$. Alors ($f > 0$) :

$$A = \int_0^1 f(x)\,dx\ \text{u.a.} = \int_0^1 (2 + \sin x)e^{1+x}\,dx = \int_0^1 2e^{1+x}\,dx + \int_0^1 (\sin x)e^{1+x}\,dx = \left[2e^{1+x}\right]_0^1 + \int_0^1 (\sin x)e^{1+x}\,dx\quad (1).$$

On utilise une intégration par parties pour calculer $\displaystyle\int_0^1 (\sin x)e^{1+x}\,dx$. On pose : $\begin{cases} u(x) = \sin x \\ v'(x) = e^{1+x} \end{cases} \Rightarrow \begin{cases} u'(x) = \cos x \\ v(x) = e^{1+x} \end{cases}$, d'où

$$\int_0^1 (\sin x)e^{1+x}\,dx = \left[(\sin x)e^{1+x}\right]_0^1 - \int_0^1 e^{1+x}\cos x\,dx\quad (2).$$

On utilise une deuxième intégration par parties pour calculer $\displaystyle\int_0^1 (\cos x)e^{1+x}\,dx$ en posant : $\begin{cases} u(x) = \cos x \\ v'(x) = e^{1+x} \end{cases} \Rightarrow \begin{cases} u'(x) = -\sin x \\ v(x) = e^{1+x} \end{cases}$, d'où

$$\int_0^1 (\cos x)e^{1+x}\,dx = \left[(\cos x)e^{1+x}\right]_0^1 + \int_0^1 (\sin x)e^{1+x}\,dx\quad (3).$$

On remplace dans (2), on trouve : $\displaystyle\int_0^1 (\sin x)e^{1+x}\,dx = \left[(\sin x)e^{1+x}\right]_0^1 - \left[(\cos x)e^{1+x}\right]_0^1 - \int_0^1 (\sin x)e^{1+x}\,dx$,

d'où $2\displaystyle\int_0^1 (\sin x)e^{1+x}\,dx = \left[(\sin x)e^{1+x}\right]_0^1 - \left[(\cos x)e^{1+x}\right]_0^1$ ;

$$\int_0^1 (\sin x)e^{1+x}\,dx = \dfrac{1}{2}\left[(\sin x - \cos x)e^{1+x}\right]_0^1 = \dfrac{1}{2}\left[(\sin 1 - \cos 1)e^2 - (\sin 0 - \cos 0)e^1\right] = \dfrac{1}{2}\left[(\sin 1 - \cos 1)e^2 + e\right].$$

On remplace dans (1), on trouve : $A = \left[2e^{1+x}\right]_0^1 + \dfrac{1}{2}\left[(\sin 1 - \cos 1)e^2 + e\right] = 2e^2 - 2e + \dfrac{1}{2}\left[(\sin 1 - \cos 1)e^2 + e\right]$, d'où

$$A = \dfrac{1}{2}\left[(4 + \sin 1 - \cos 1)e^2 - 3e\right]\ \text{u.a.}\ (\approx 11{,}81\ \text{u.a.}).$$

**Partie B**

Calcul d'une intégrale.

**1.** On a : $A_n = \displaystyle\int_0^1 f_n(x)\,dx = \int_0^1 (2 + \sin nx)e^{1+nx}\,dx = \int_0^1 2e^{1+nx}\,dx + \int_0^1 (\sin nx)e^{1+nx}\,dx = \left[\dfrac{2e^{1+nx}}{n}\right]_0^1 + \int_0^1 (\sin nx)e^{1+nx}\,dx$,

d'où $A_n = \dfrac{2}{n}e^{1+n} - \dfrac{2}{n}e + \displaystyle\int_0^1 \sin(nx)e^{1+nx}\,dx$.

**2. a)** $I_n = \displaystyle\int_0^1 (\sin nx)e^{1+nx}\,dx$ et $J_n = \displaystyle\int_0^1 (\cos nx)e^{1+nx}\,dx$. On utilise une intégration par parties :

- pour $I_n$, on pose $\begin{cases} u(x) = \sin nx \\ v'(x) = e^{1+nx} \end{cases} \Rightarrow \begin{cases} u'(x) = n\cos nx \\ v(x) = \dfrac{1}{n}e^{1+nx} \end{cases}$ ; en remplaçant dans l'expression de $I_n$, on trouve $I_n = \left[\dfrac{1}{n}(\sin nx)e^{1+nx}\right]_0^1 - \displaystyle\int_0^1 (\cos nx)e^{1+nx}\,dx$. On obtient la relation : $I_n = \dfrac{\sin n}{n}e^{1+n} - J_n$ $\quad (1)$ ;

- pour $J_n$, on pose $\begin{cases} u(x) = \cos nx \\ v'(x) = e^{1+nx} \end{cases} \Rightarrow \begin{cases} u'(x) = -n\sin nx \\ v(x) = \dfrac{1}{n}e^{1+nx} \end{cases}$, d'où $J_n = \dfrac{\cos n}{n}e^{1+n} - \dfrac{e}{n} + I_n$ $\quad (2)$.

**b)** De a), on obtient le système :

$$\begin{cases} I_n + J_n = \dfrac{\sin n}{n}e^{1+n} & (1) \\ -I_n + J_n = \dfrac{\cos n}{n}e^{1+n} - \dfrac{e}{n} & (2) \end{cases}$$

$(1) - (2) \Rightarrow I_n = \dfrac{1}{2n}\left[(\sin n - \cos n)e^{1+n} + e\right]$ ; $\quad (1) + (2) \Rightarrow J_n = \dfrac{1}{2n}\left[(\sin n + \cos n)e^{1+n} - e\right]$.

**3. a)** D'après B.1) on a : $A_n = \dfrac{2}{n}e^{1+n} - \dfrac{2}{n}e + I_n$, d'où

$$A_n = \dfrac{2}{n}e^{1+n} - \dfrac{2}{n}e + \dfrac{1}{2n}\left[(\sin n - \cos n)e^{1+n} + e\right] = \dfrac{1}{2n}\left[(\sin n - \cos n)e^{1+n} + 4e^{1+n} - 4e + e\right],$$

d'où $A_n = \dfrac{1}{2n}\left[(4 + \sin n - \cos n)e^{1+n} - 3e\right]$.

**b)** Calcul de $A_1$ : d'après le résultat précédent, $A_1 = \dfrac{1}{2}\left[(4 + \sin 1 - \cos 1)e^2 - 3e\right]$, et c'est le même résultat trouvé en A.7).
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 169-171). Erreur du corrigé corrigée : en B.3.a) et b) il conclut A_n = [(4 − sin n − cos n)e^(1+n) − 3e]/(2n) ; "
           "sa ligne précédente donne bien (4 + sin n − cos n), et c'est ce signe qui redonne l'aire de A.7). Coquilles : en A.3) f(ℝ) écrit [0 ; +∞[ (c'est ]0 ; +∞[) ; "
           "en A.5.b) l'exposant de g′(π/2 + 2kπ) écrit 1 − π/2 + 2kπ. Complément : la valeur approchée de l'aire. Contrôlé par le calcul."),
   checks=[
    "same(cos(x) + sin(x), sqrt(2)*cos(x - pi/4)) and same(diff((2 + sin(x))*exp(1 + x), x), (2 + sqrt(2)*cos(x - pi/4))*exp(1 + x))",
    "same(diff((2 + sin(x))*exp(1 + x), x, 2), 2*(1 + cos(x))*exp(1 + x))",
    "lim((2 + sin(x))*exp(1 + x), -oo, 0) and 2 - sqrt(2) > 0",
    "all(close(diff((2 + sin(x))*exp(1 + x), x).subs(x, s0), diff(c0*exp(1 + x), x).subs(x, s0)) and close(((2 + sin(x))*exp(1 + x)).subs(x, s0), c0*exp(1 + s0)) for s0, c0 in [(pi/2, 3), (-pi/2, 1), (5*pi/2, 3), (-5*pi/2, 1)])",
    "integ((2 + sin(x))*exp(1 + x), 0, 1, ((4 + sin(1) - cos(1))*E**2 - 3*E)/2)",
    "all(integ(sin(k*x)*exp(1 + k*x), 0, 1, ((sin(k) - cos(k))*exp(1 + k) + E)/(2*k)) and integ(cos(k*x)*exp(1 + k*x), 0, 1, ((sin(k) + cos(k))*exp(1 + k) - E)/(2*k)) for k in [1, 3])",
    "all(integ((2 + sin(k*x))*exp(1 + k*x), 0, 1, ((4 + sin(k) - cos(k))*exp(1 + k) - 3*E)/(2*k)) for k in [1, 2, 5])",
])

_add("bac-c-2002-sn-math-ex2", SIM, r"""
**1. a)** Figure illustrant les données et répondant à certaines questions : le triangle $ABC$, les cercles $\Sigma$ et $\Gamma$, le point $G$, le point $D$, les carrés $M'GMR$ et $N'GNS$ (figure du corrigé non reproduite).

**b)** $ABGC$ est un carré (car c'est un losange ayant un angle droit : $BA = BG = CA = CG$ et $\widehat{BAC} = \dfrac{\pi}{2}$). On a $GA = GD$ et $(\overrightarrow{GA}, \overrightarrow{GD}) = \dfrac{\pi}{2}\ [2\pi]$, ainsi que $GC = GB$ et $(\overrightarrow{GC}, \overrightarrow{GB}) = \dfrac{\pi}{2}\ [2\pi]$ ; comme $AC = DB$ et $\overrightarrow{AC} \neq \overrightarrow{DB}$, il existe une unique rotation $r$ transformant $A$ en $D$ et $C$ en $B$ : d'où $r$ est la rotation de centre $G$ et d'angle $\dfrac{\pi}{2}$.

**2. a)** $s$ est la similitude directe transformant $M$ en $R$ et $N$ en $S$. Les quadrilatères $M'GMR$ et $N'GNS$ étant des carrés (avec $M' = r(M)$ et $N' = r(N)$), nous en déduisons que $s$ est la similitude de centre $G$, de rapport $\sqrt{2}$ et d'angle $\dfrac{\pi}{4}$ ($\overrightarrow{GR} = \overrightarrow{GM} + \overrightarrow{GM'}$ et $\overrightarrow{GS} = \overrightarrow{GN} + \overrightarrow{GN'}$).

**b)** Nous savons que $(MN)$ passe par un point fixe qui est $C$, car $M$ et $N$ appartiennent à $\Gamma$ et le triangle $MNG$ est rectangle en $G$ ($(GM) \perp (GM')$) : $[MN]$ est un diamètre de $\Gamma$.

De plus, on a $s\big((MN)\big) = (RS)$, donc $(RS)$ passe par un point fixe qui est le point $s(C)$. Or $s(C) = A$, car le triangle $GCA$ est rectangle isocèle en $C$ ($GA = \sqrt{2}\,GC$ et $(\overrightarrow{GC}, \overrightarrow{GA}) = \dfrac{\pi}{4}$). Donc $(RS)$ passe par $A$.

**3. a)** On a : $s'$ : $\begin{cases} D \mapsto B \\ B \mapsto C \\ I \mapsto I \end{cases}$ ; alors le rapport de $s'$ est : $k = \dfrac{BC}{DB} = \sqrt{2}$ ; son angle a une mesure $\alpha = (\overrightarrow{DB}, \overrightarrow{BC}) = (\overrightarrow{BA}, \overrightarrow{BC}) = -\dfrac{\pi}{4}$.

**b)** On a : $\begin{cases} (\overrightarrow{ID}, \overrightarrow{IB}) = -\dfrac{\pi}{4}\ [2\pi] \\ (\overrightarrow{GD}, \overrightarrow{GB}) = -\dfrac{\pi}{4}\ [2\pi] \end{cases} \Rightarrow (\overrightarrow{ID}, \overrightarrow{IB}) = (\overrightarrow{GD}, \overrightarrow{GB})\ [\pi]$ ;

comme $(\overrightarrow{ID}, \overrightarrow{IB}) = -\dfrac{\pi}{4}\ [2\pi]$ et $(\overrightarrow{IB}, \overrightarrow{IC}) = -\dfrac{\pi}{4}\ [2\pi]$ ($s'(B) = C$) :

$(\overrightarrow{ID}, \overrightarrow{IC}) = (\overrightarrow{ID}, \overrightarrow{IB}) + (\overrightarrow{IB}, \overrightarrow{IC}) = -\dfrac{\pi}{2}$ ; or $(\overrightarrow{AD}, \overrightarrow{AC}) = \dfrac{\pi}{2}\ [2\pi]$. Donc $(\overrightarrow{ID}, \overrightarrow{IC}) = (\overrightarrow{AD}, \overrightarrow{AC})\ [\pi]$.

**c)** On a : $(\overrightarrow{ID}, \overrightarrow{IB}) = (\overrightarrow{GD}, \overrightarrow{GB})\ [\pi] \Rightarrow I$ appartient au cercle circonscrit à $BDG$ ;

$(\overrightarrow{ID}, \overrightarrow{IC}) = (\overrightarrow{AD}, \overrightarrow{AC})\ [\pi] \Rightarrow I$ appartient au cercle circonscrit à $ACD$.

Donc $I$ appartient à l'intersection des cercles circonscrits respectivement à $BDG$ et à $ACD$ (autre que $D$).

Nous avons $(\overrightarrow{ID}, \overrightarrow{IC}) = -\dfrac{\pi}{2}$ et $(\overrightarrow{AD}, \overrightarrow{AC}) = \dfrac{\pi}{2}$ : $I$ est sur le cercle de diamètre $[CD]$, symétrique de $A$ par rapport au centre de ce cercle ; donc $ACID$ est un rectangle.

**4.** $f = s \circ s'$ a pour rapport le produit des rapports de $s$ et de $s'$ ($\sqrt{2} \times \sqrt{2} = 2$) et pour angle la somme des angles ($\dfrac{\pi}{4} - \dfrac{\pi}{4} = 0$) : $f$ est une homothétie de rapport $2$.

En plus on a $f(D) = s(B) = D$ (car $GD = \sqrt{2}\,GB$ et $(\overrightarrow{GB}, \overrightarrow{GD}) = \dfrac{\pi}{4}$), donc le centre de $f$ est $D$.
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 172-173 ; l'exercice 1 de ce sujet, de géométrie dans l'espace, n'est pas encore dans la base). "
           "Erreurs du corrigé corrigées : en 1.b) il écrit « ABCD est un carré » (D est le point diamétralement opposé à A sur Σ) : le carré est ABGC ; "
           "en 2.b) il conclut « (RS) passe par C » après avoir montré que (RS) passe par s(C) = A : le point fixe est A. "
           "Compléments : les égalités qui caractérisent r en 1.b), l'expression de s en 2.a), la justification du rectangle en 3.c) et de s(B) = D en 4). "
           "Contrôlé sur A = 0, B = 1, C = i : G = 1 + i, D = 2, r(z) = i(z − G) + G, s(z) = (1 + i)(z − G) + G, s′(z) = (1 − i)z − 1 + 2i, I = 2 + i."),
   checks=[
    "(lambda G: close(I*(0 - G) + G, 2) and close(I*(I - G) + G, 1) and close(Abs(G - 1), 1) and close(Abs(G - I), 1))(1 + I)",
    "(lambda G, M: (lambda Mp: (lambda R: close(R - G, (1 + I)*(M - G)))(M + Mp - G))(I*(M - G) + G))(1 + I, I + exp(I*Rational(7, 5)))",
    "(lambda G, M: (lambda Mp: (lambda N: close(Abs(N - I), 1) and close(N + M, 2*I))(2*I - M))(I*(M - G) + G))(1 + I, I + exp(I*Rational(7, 5)))",
    "(lambda G: close((1 + I)*(I - G) + G, 0) and close((1 + I)*(1 - G) + G, 2))(1 + I)",
    "close((1 - I)*2 - 1 + 2*I, 1) and close((1 - I)*1 - 1 + 2*I, I) and close((1 - I)*(2 + I) - 1 + 2*I, 2 + I) and close(Abs(1 - I), sqrt(2)) and close(arg(1 - I), -pi/4)",
    "close((2 + I) - 2, I - 0) and close(re((2 - 0)*conjugate(I - 0)), 0)",
    "(lambda G: close((1 + I)*((1 - I)*Rational(3, 7) - 1 + 2*I - G) + G - 2, 2*(Rational(3, 7) - 2)))(1 + I)",
])

_add("bac-c-2002-sn-math-ex3", FN, r"""
**Partie A**

**1.** Étude de la continuité et de la dérivabilité à droite de $0$.

- $\lim\limits_{x \to 0^+} f(x) = \lim\limits_{x \to 0^+} \dfrac{1}{\ln x} = 0 = f(0) \iff f$ est continue à droite de $0$.
- $\lim\limits_{x \to 0^+} \dfrac{f(x) - f(0)}{x} = \lim\limits_{x \to 0^+} \dfrac{\frac{1}{\ln x} - 0}{x} = \lim\limits_{x \to 0^+} \dfrac{1}{x\ln x} = -\infty \Rightarrow f$ n'est pas dérivable à droite de $0$ ($C_0$ admet une demi-tangente verticale à l'origine).

Limites aux bornes de $D_f$ :

- $\lim\limits_{x \to 1^-} f(x) = -\infty$ car $\lim\limits_{x \to 1^-} \ln x = 0^-$ ;
- $\lim\limits_{x \to 1^+} f(x) = +\infty$ car $\lim\limits_{x \to 1^+} \ln x = 0^+$ ;
- $\lim\limits_{x \to +\infty} f(x) = 0$ car $\lim\limits_{x \to +\infty} \ln x = +\infty$.

Dérivée et sens de variation de $f$ : $f'(x) = \dfrac{-\frac{1}{x}}{(\ln x)^2} = -\dfrac{1}{x(\ln x)^2} < 0$.

**2.** Tableau de variations :

| $x$ | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | ‖ | $-$ | |
| $f(x)$ | $0$ | $\searrow$ | $-\infty$ ‖ $+\infty$ | $\searrow$ | $0$ |

**3.** Il s'agit de calculer $f''(x)$ et d'étudier son signe :

$$f''(x) = -\left(\dfrac{1}{x(\ln x)^2}\right)' = \dfrac{(2 + \ln x)\ln x}{x^2(\ln x)^4} = \dfrac{2 + \ln x}{x^2(\ln x)^3}.$$

Tableau de signe :

| $x$ | $0$ | | $\dfrac{1}{e^2}$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $2 + \ln x$ | | $-$ | $0$ | $+$ | | $+$ | |
| $\ln x$ | | $-$ | | $-$ | ‖ | $+$ | |
| $f''(x)$ | | $+$ | $0$ | $-$ | ‖ | $+$ | |

$f''$ s'annule en changeant de signe en $\dfrac{1}{e^2}$ : le point d'abscisse $\dfrac{1}{e^2}$, de coordonnées $\left(\dfrac{1}{e^2} ; -\dfrac{1}{2}\right)$, est un point d'inflexion de $C_0$.

**4.** Construction de $C_0$ : asymptotes $x = 1$ et $y = 0$, demi-tangente verticale en $O$, point d'inflexion $\left(e^{-2} ; -\dfrac{1}{2}\right)$ (figure du corrigé non reproduite).

**Partie B**

**1.** Soit $M_n(x' ; y') \in C_n$, d'où $y' = \dfrac{e^n}{-n + \ln x'} = \dfrac{e^n}{\ln\frac{x'}{e^n}}$, d'où $\dfrac{1}{e^n}y' = \dfrac{1}{\ln\left(\frac{x'}{e^n}\right)}$. On pose : $\begin{cases} x = \dfrac{1}{e^n}x' \\ y = \dfrac{1}{e^n}y' \end{cases} \iff \begin{cases} x' = e^nx \\ y' = e^ny \end{cases}$ ; alors $y = \dfrac{1}{\ln x} = f(x)$.

Donc $M_n(x' ; y') \in C_n$ est l'image du point $M(x ; y) \in C_0$ par l'homothétie $h_n$ de centre $O$ et de rapport $e^n$.

**2.** Tableau de variations de $f_n$ : étant donné la propriété de l'homothétie (de rapport positif), nous en déduisons le tableau de variations de $f_n$ comme suit :

| $x$ | $0$ | | $e^n$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f_n'(x)$ | | $-$ | ‖ | $-$ | |
| $f_n(x)$ | $0$ | $\searrow$ | $-\infty$ ‖ $+\infty$ | $\searrow$ | $0$ |

**3.** On a : $f_{n+1}(ex) = \dfrac{e^{n+1}}{-n - 1 + \ln(ex)} = e \times \dfrac{e^n}{-n + \ln x} = e \times f_n(x)$ ; donc le point $(ex ; ey)$ est sur $C_{n+1}$ dès que $(x ; y)$ est sur $C_n$ : $C_{n+1} = h_{(O ; e)}(C_n) = h_1(C_n)$.

**4. a)** On pose : $f_{n+1}(x) = f_n(x) \iff \dfrac{e^{n+1}}{-n - 1 + \ln x} = \dfrac{e^n}{-n + \ln x} \iff e(-n + \ln x) = -n - 1 + \ln x$

$\iff (e - 1)\ln x = n(e - 1) - 1 \iff \ln x = n - \dfrac{1}{e - 1} \iff x = e^{n - \frac{1}{e-1}}$,

d'où $y_n = \dfrac{e^n}{-n + n - \frac{1}{e-1}} = -e^n(e - 1) \Rightarrow M_n\left(e^{n - \frac{1}{e-1}} ; -e^n(e - 1)\right) \in C_n \cap C_{n+1}$.

**b)** Comme $M_n\left(e^{n - \frac{1}{e-1}} ; -e^n(e - 1)\right)$, on a : $x_n = e^{n - \frac{1}{e-1}} \iff e^n = x_ne^{\frac{1}{e-1}}$ ; donc $y_n = (1 - e)e^{\frac{1}{e-1}}x_n$.

On en déduit que $M_n$ appartient à la droite fixe d'équation : $y = (1 - e)e^{\frac{1}{e-1}}x$ ; elle passe par $O$.

**c)** Allure de $C_n$ et $C_{n+1}$ (figure du corrigé non reproduite). Le tableau suivant donne la position relative de $C_{n+1}$ et $C_n$ :

| $x$ | $0$ | | $x_n$ | | $e^n$ | | $e^{n+1}$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|---|---|
| Position | | $C_n$ au-dessus de $C_{n+1}$ | | $C_{n+1}$ au-dessus de $C_n$ | | $C_n$ au-dessus de $C_{n+1}$ | | $C_{n+1}$ au-dessus de $C_n$ | |

**5.** On a : $g(x) = \dfrac{e}{-1 + \ln x} = f_1(x)$, et $g(ex) = \dfrac{e}{\ln x} = e \times f(x)$, d'où $\Gamma = h_{(O ; e)}(C_0)$ (c'est-à-dire que $\Gamma$ est l'image de $C_0$ par l'homothétie de centre $O$ et de rapport $e$). On en déduit donc facilement la construction de $\Gamma$ à partir de celle de $C_0$ (figure du corrigé non reproduite).

**Partie C**

**1.** Soit $u(x) = e^{x-1} - x$ ; on a $u'(x) = e^{x-1} - 1 \geq 0$ pour $x \geq 1$, d'où le tableau de variations de $u$ :

| $x$ | $1$ | | $+\infty$ |
|---|---|---|---|
| $u'(x)$ | | $+$ | |
| $u(x)$ | $0$ | $\nearrow$ | $+\infty$ |

On en déduit donc que : pour $x \geq 1$, $e^{x-1} \geq x$.

D'autre part, la fonction $f$ définie au départ est continue sur $[x ; e^{x-1}] \subset ]1 ; +\infty[$ pour $x > 1$, d'où l'existence de $F(x)$ pour $x \geq 1$ ($F(1) = 0$ par définition).

**2. a)** Pour $x > 1$, on a : $x \leq t \leq e^{x-1} \iff \ln x \leq \ln t \leq x - 1 \iff \dfrac{1}{x - 1} \leq \dfrac{1}{\ln t} \leq \dfrac{1}{\ln x}$

$$\Rightarrow \int_x^{e^{x-1}} \dfrac{1}{x - 1}\,dt \leq \int_x^{e^{x-1}} \dfrac{1}{\ln t}\,dt \leq \int_x^{e^{x-1}} \dfrac{1}{\ln x}\,dt \iff \dfrac{1}{x - 1}\big[t\big]_x^{e^{x-1}} \leq F(x) \leq \dfrac{1}{\ln x}\big[t\big]_x^{e^{x-1}}$$

$$\iff \dfrac{e^{x-1} - x}{x - 1} \leq F(x) \leq \dfrac{e^{x-1} - x}{\ln x}\quad (*).$$

**b)** On pose $p(x) = e^{x-1} - x$, d'où $p$ est dérivable sur $\mathbb{R}$ et on a : $p'(x) = e^{x-1} - 1$.

- $\lim\limits_{x \to 1} \dfrac{e^{x-1} - x}{x - 1} = \lim\limits_{x \to 1} \dfrac{p(x) - p(1)}{x - 1} = p'(1) = 0$.
- De même $\lim\limits_{x \to 1} \dfrac{e^{x-1} - x}{\ln x} = \lim\limits_{x \to 1} \dfrac{p(x) - p(1)}{x - 1} \times \dfrac{x - 1}{\ln x} = p'(1) \times 1 = 0$.

Donc $\lim\limits_{x \to 1^+} F(x) = 0 = F(1)$ ; d'où la continuité de $F$ (à droite) en $x = 1$.

**3. a)** Calcul de $G'(x)$ et $G''(x)$ sur $[2 ; +\infty[$. Soit $\Phi$ une primitive de $f$ sur $]1 ; +\infty[$ ; on a : $G(x) = \big[\Phi(t)\big]_x^{e^{x-1}} = \Phi(e^{x-1}) - \Phi(x)$, d'où $G'(x) = e^{x-1}f(e^{x-1}) - f(x)$ ; donc

$$G'(x) = \dfrac{e^{x-1}}{x - 1} - \dfrac{1}{\ln x}\ \text{et}\ G''(x) = \dfrac{e^{x-1}(x - 1) - e^{x-1}}{(x - 1)^2} - \dfrac{-\frac{1}{x}}{(\ln x)^2} \iff G''(x) = \dfrac{e^{x-1}(x - 2)}{(x - 1)^2} + \dfrac{\frac{1}{x}}{(\ln x)^2} > 0\ \text{car}\ x \geq 2.$$

Variations de $G'$ :

| $x$ | $2$ | | $+\infty$ |
|---|---|---|---|
| $G''(x)$ | | $+$ | |
| $G'(x)$ | $e - \dfrac{1}{\ln 2}$ | $\nearrow$ | $+\infty$ |

Or $G'(2) = e - \dfrac{1}{\ln 2} \approx 1{,}28 > 0$, donc $\forall x \geq 2$ : $G'(x) > 0$.

**b)** D'après $(*)$, $\dfrac{e^{x-1} - x}{x - 1} \leq G(x)$, et d'autre part

$$\lim_{x \to +\infty} \dfrac{e^{x-1} - x}{x - 1} = \lim_{x \to +\infty} \dfrac{e^x}{x} \times \dfrac{\frac{1}{e} - \frac{x}{e^x}}{1 - \frac{1}{x}} = +\infty,\ \text{donc}\ \lim_{x \to +\infty} G(x) = +\infty.$$

De même $\dfrac{e^{x-1} - x}{x(x - 1)} \leq \dfrac{G(x)}{x}$ et $\lim\limits_{x \to +\infty} \dfrac{e^{x-1} - x}{x(x - 1)} = \lim\limits_{x \to +\infty} \dfrac{e^x}{x^2} \times \dfrac{\frac{1}{e} - \frac{x}{e^x}}{1 - \frac{1}{x}} = +\infty$, d'où $\lim\limits_{x \to +\infty} \dfrac{G(x)}{x} = +\infty$.

Il en résulte que la courbe de $G$ admet une branche parabolique de direction $(Oy)$.

**c)** Tableau de variations :

| $x$ | $2$ | | $+\infty$ |
|---|---|---|---|
| $G'(x)$ | | $+$ | |
| $G(x)$ | $G(2)$ | $\nearrow$ | $+\infty$ |

avec, d'après $(*)$ pour $x = 2$ : $e - 2 \leq G(2) \leq \dfrac{e - 2}{\ln 2}$, soit $0{,}71 \leq G(2) \leq 1{,}04$.

Représentation graphique de $G$ : courbe croissante issue du point $\big(2 ; G(2)\big)$, branche parabolique de direction $(Oy)$ (figure du corrigé non reproduite).
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 173-176). Erreurs du corrigé corrigées : en B.3) il écrit f_{n+1}(x) = e^{n+1}/(−n + ln x) = e·f_n(x), "
           "ce qui est faux ; la bonne relation est f_{n+1}(ex) = e·f_n(x), qui donne bien C_{n+1} = h(O ; e)(C_n) ; de même en B.5) « g(x) = e·f₀(x) » devient g(ex) = e·f(x) ; "
           "en C.3.a) il donne G′(2) = (e − 1)/ln 2, alors que G′(2) = e − 1/ln 2 ≈ 1,28 (toujours > 0) ; en C.3.c) il écrit G(2) ≤ e − 2, alors que (*) donne e − 2 ≤ G(2) ≤ (e − 2)/ln 2 (G(2) ≈ 0,85). "
           "Compléments : les coordonnées du point d'inflexion (e⁻² ; −1/2), la demi-tangente verticale en O, le tracé décrit. Contrôlé par le calcul."),
   checks=[
    "lim(1/log(x), 0, 0, '+') and lim(1/(x*log(x)), 0, -oo, '+') and same(diff(1/log(x), x), -1/(x*log(x)**2))",
    "same(diff(1/log(x), x, 2), (2 + log(x))/(x**2*log(x)**3)) and close(1/log(exp(-2)), -Rational(1, 2))",
    "(lambda m: same(exp(m)*(1/log(x)), exp(m)/(-m + log(exp(m)*x))) and same(exp(m + 1)/(-m - 1 + log(E*x)), E*exp(m)/(-m + log(x))))(3)",
    "(lambda m: (lambda xn: close(exp(m + 1)/(-m - 1 + log(xn)), exp(m)/(-m + log(xn))) and close(exp(m)/(-m + log(xn)), -exp(m)*(E - 1)) and close(-exp(m)*(E - 1), (1 - E)*exp(1/(E - 1))*xn))(exp(m - 1/(E - 1))))(2)",
    "(lambda m: all(sign(exp(m + 1)/(-m - 1 + log(x0)) - exp(m)/(-m + log(x0))) == s0 for x0, s0 in [(exp(m - 1), -1), (exp(m - Rational(1, 4)), 1), (exp(m + Rational(1, 2)), -1), (exp(m + 2), 1)]))(2)",
    "lim((exp(x - 1) - x)/(x - 1), 1, 0) and lim((exp(x - 1) - x)/log(x), 1, 0, '+')",
    "(lambda x0: (exp(x0 - 1) - x0)/(x0 - 1) <= Integral(1/log(x), (x, x0, exp(x0 - 1))).evalf(30) <= (exp(x0 - 1) - x0)/log(x0))(Rational(5, 2))",
    "close(E - 1/log(2), 1.2756, 1e-3) and same(diff(exp(x - 1)/(x - 1) - 1/log(x), x), exp(x - 1)*(x - 2)/(x - 1)**2 + 1/(x*log(x)**2))",
    "E - 2 <= Integral(1/log(x), (x, 2, E)).evalf(30) <= (E - 2)/log(2)",
])

_add("bac-c-2002-sc-math-ex1", CON, r"""
**1.** Résolution de l'équation : $z^2 - (8\cos\theta)z + 16 - 7\sin^2\theta = 0$.

$\Delta = (8\cos\theta)^2 - 4(16 - 7\sin^2\theta) = 64\cos^2\theta - 64 + 28\sin^2\theta = -36\sin^2\theta = (6i\sin\theta)^2$,

d'où $\begin{cases} z_1 = 4\cos\theta + 3i\sin\theta \\ z_2 = 4\cos\theta - 3i\sin\theta \end{cases}$

**2. a)** $M_1$ et $M_2$ sont les points d'affixes respectives $z_1$ et $z_2$. On a : $M(x ; y) \in \Gamma$ signifie que :

$$\begin{cases} x = 4\cos\theta \\ y = 3\sin\theta \end{cases} \text{ou} \begin{cases} x = 4\cos\theta \\ y = -3\sin\theta \end{cases}$$

Dans les deux cas on en déduit que : $\dfrac{x^2}{16} + \dfrac{y^2}{9} = 1$, et c'est bien l'équation cartésienne de $\Gamma$ (tout point de cette ellipse est atteint lorsque $\theta$ décrit $[0 ; 2\pi]$).

**b)** $\Gamma$ est une ellipse d'éléments caractéristiques :

- centre $O$, origine du repère $(O ; \vec{u}, \vec{v})$ ;
- sommets : $S_1(4 ; 0)$ ; $S_2(-4 ; 0)$ ; $S_3(0 ; 3)$ ; $S_4(0 ; -3)$ ;
- excentricité $e = \dfrac{\sqrt{7}}{4}$ (car $e = \dfrac{c}{a}$ et $c = \sqrt{a^2 - b^2} = \sqrt{7}$) ;
- foyers : $F_1(\sqrt{7} ; 0)$ ; $F_2(-\sqrt{7} ; 0)$.

**3. a)** $A(0 ; 1)$ et $M$ un point de $\Gamma$ ; $G$ est le barycentre du système $\{(A ; -3) ; (M ; 1)\}$.

On a : $-3\overrightarrow{GA} + \overrightarrow{GM} = \vec{0} \iff \overrightarrow{AG} = -\dfrac{1}{2}\overrightarrow{AM} \iff G = h_{\left(A ; -\frac{1}{2}\right)}(M)$.

Exprimons cette homothétie analytiquement : soit $G(x' ; y')$ et $M(x ; y)$ ;

$$G = h_{\left(A ; -\frac{1}{2}\right)}(M) \iff \begin{cases} x' = -\dfrac{1}{2}x \\ y' = -\dfrac{1}{2}y + \dfrac{3}{2} \end{cases} \iff \begin{cases} x = -2x' \\ y = -2y' + 3 = -2\left(y' - \dfrac{3}{2}\right) \end{cases}$$

D'où $h_{\left(A ; -\frac{1}{2}\right)}(\Gamma) = \Gamma'$ d'équation $\dfrac{4x'^2}{16} + \dfrac{4\left(y' - \frac{3}{2}\right)^2}{9} = 1 \iff \dfrac{x'^2}{4} + \dfrac{\left(y' - \frac{3}{2}\right)^2}{\frac{9}{4}} = 1$.

Donc $\Gamma'$ est l'ellipse d'éléments caractéristiques :

- centre $O'\left(0 ; \dfrac{3}{2}\right)$, dans le repère $(O ; \vec{u}, \vec{v})$ ;
- sommets : $S_1'\left(2 ; \dfrac{3}{2}\right)$ ; $S_2'\left(-2 ; \dfrac{3}{2}\right)$ ; $S_3'(0 ; 0)$ ; $S_4'(0 ; 3)$ ;
- excentricité $e = \dfrac{\sqrt{7}}{4}$ (car $e = \dfrac{c}{a}$ et $c = \sqrt{a^2 - b^2} = \dfrac{\sqrt{7}}{2}$) ;
- foyers : $F_1'\left(\dfrac{\sqrt{7}}{2} ; \dfrac{3}{2}\right)$ ; $F_2'\left(-\dfrac{\sqrt{7}}{2} ; \dfrac{3}{2}\right)$.

**b)** Comme l'équation de $\Gamma'$ est $\dfrac{x'^2}{4} + \dfrac{\left(y' - \frac{3}{2}\right)^2}{\frac{9}{4}} = 1$, il en résulte que cette formule est équivalente à : $9x'^2 + 16y'^2 - 48y' = 0$, et c'est l'équation cartésienne de $\Gamma'$ (figure du corrigé non reproduite).

**c)** Pour $\theta = \dfrac{\pi}{3}$ : $z_1 = 2 + \dfrac{3\sqrt{3}}{2}i$, $z_2 = 2 - \dfrac{3\sqrt{3}}{2}i$ ; $G_1 = h(M_1)$ et $G_2 = h(M_2)$ ont pour coordonnées $G_1\left(-1 ; \dfrac{3}{2} - \dfrac{3\sqrt{3}}{4}\right)$ et $G_2\left(-1 ; \dfrac{3}{2} + \dfrac{3\sqrt{3}}{4}\right)$ (voir la figure).
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 177). Erreurs du corrigé corrigées : en 3.a) il donne pour Γ′ les sommets S₁(2 ; 0), S₂(−2 ; 0) et les foyers (±√7/2 ; 0), "
           "oubliant le décalage du centre O′(0 ; 3/2) : ce sont (±2 ; 3/2) et (±√7/2 ; 3/2) ; dans l'équation de Γ′ il écrit 4(y′ − 3/2)/9 sans le carré. "
           "Complément : les coordonnées de M₁, M₂, G₁, G₂ pour θ = π/3 en 3.c) (le corrigé ne les donne que sur sa figure). Contrôlé par le calcul."),
   checks=[
    "(lambda s: close((4*cos(s) + 3*I*sin(s))**2 - 8*cos(s)*(4*cos(s) + 3*I*sin(s)) + 16 - 7*sin(s)**2, 0) and close((4*cos(s) - 3*I*sin(s))**2 - 8*cos(s)*(4*cos(s) - 3*I*sin(s)) + 16 - 7*sin(s)**2, 0))(Rational(7, 5))",
    "same((4*cos(x))**2/16 + (3*sin(x))**2/9, 1) and close(sqrt(16 - 9)/4, sqrt(7)/4)",
    "(lambda s: (lambda X, Y: close(X**2/4 + (Y - Rational(3, 2))**2/Rational(9, 4), 1) and close(9*X**2 + 16*Y**2 - 48*Y, 0))(-2*cos(s), -3*sin(s)/2 + Rational(3, 2)))(Rational(7, 5))",
    "close(sqrt(4 - Rational(9, 4)), sqrt(7)/2) and close(sqrt(7)/2/2, sqrt(7)/4)",
    "(lambda m: close(I + (m - I)*(-Rational(1, 2)), -1 + I*(Rational(3, 2) - 3*sqrt(3)/4)))(2 + 3*sqrt(3)*I/2)",
])

_add("bac-c-2002-sc-math-ex2", SIM, r"""
**1. a)** Figure illustrant les données et répondant à certaines questions : le triangle $ABC$, les points $I$, $O$, $B'$, $A' = f(A)$, $C' = f(B)$, le centre $\Omega$ de $s$, les cercles circonscrits à $AIC$ et à $AOB'$, et les images du losange $\Omega OIC$ (figure du corrigé non reproduite).

**b)** Nous avons : $CI = CO = OI = \dfrac{1}{2}AB$, ce qui signifie que le triangle $IOC$ est équilatéral.

Puis on a $f(C) = t \circ r(C) = t(B') = O$ (car $r(C) = B'$, $AB'C$ étant équilatéral direct, et $\overrightarrow{B'O} = \overrightarrow{OB}$), d'où $f(C) = O$.

**c)** $f$ est une rotation d'angle $\dfrac{\pi}{3}$, car elle est la composée de la rotation $r$ d'angle $\dfrac{\pi}{3}$ suivie de la translation $t$. De plus $f(C) = O$, $f(A) = A'$ et $f(B) = C'$ ; comme $IC = IO$ et $(\overrightarrow{IC}, \overrightarrow{IO}) = \dfrac{\pi}{3}$ (le triangle $ICO$ est équilatéral direct), le centre de $f$ est le point $I$.

$f(A) = A'$ et $f$ est une rotation de centre $I$ et d'angle $\dfrac{\pi}{3}$, donc le triangle $IAA'$ est équilatéral.

**2.** $s$ est la similitude directe telle que $s(O) = A$ et $s(C) = I$.

On a : $ICO$ est équilatéral (direct) ; de plus $s$ transforme un triangle équilatéral en un triangle équilatéral de même sens, d'où $s(I) = A'$, car $s(OCI) = AIA'$ ($AIA'$ est équilatéral direct).

L'angle de $s$ est : $\theta = (\overrightarrow{OC}, \overrightarrow{AI}) = -\dfrac{\pi}{6}\ (2\pi)$ ; son rapport $k$ est égal à $\dfrac{AI}{OC} = \dfrac{\frac{\sqrt{3}}{2}AC}{\frac{1}{2}AC} = \sqrt{3}$.

**3. a)** Soit $\Omega$ le centre de $s$. On a $s(C) = I$, d'où $(\overrightarrow{\Omega C}, \overrightarrow{\Omega I}) = -\dfrac{\pi}{6}\ [2\pi]$ ; or $(\overrightarrow{AC}, \overrightarrow{AI}) = -\dfrac{\pi}{6}\ [2\pi]$, c'est-à-dire que $(\overrightarrow{\Omega C}, \overrightarrow{\Omega I}) = (\overrightarrow{AC}, \overrightarrow{AI})\ [2\pi]$. Donc les points $\Omega$, $I$, $C$ et $A$ sont cocycliques.

Puis nous avons $s(O) = A$, d'où $(\overrightarrow{\Omega O}, \overrightarrow{\Omega A}) = -\dfrac{\pi}{6}\ [2\pi]$ ; or $(\overrightarrow{B'O}, \overrightarrow{B'A}) = -\dfrac{\pi}{6}\ [2\pi]$, c'est-à-dire que $(\overrightarrow{\Omega O}, \overrightarrow{\Omega A}) = (\overrightarrow{B'O}, \overrightarrow{B'A})\ [2\pi]$. Donc les points $\Omega$, $A$, $O$ et $B'$ sont cocycliques.

**b)** $\Omega$ est le deuxième point d'intersection (autre que $A$) des deux cercles circonscrits respectivement aux triangles $AIC$ et $AOB'$.

**4. a)** On a : $A\Omega B'$ est un triangle rectangle en $\Omega$ ($[AB']$ est un diamètre du cercle circonscrit à $AOB'$, l'angle en $O$ étant droit) ; le triangle $ACB'$ est équilatéral, d'où $\Omega$ est le milieu de $[CB']$ ; on en déduit que :

$$O\Omega = \dfrac{1}{2}AB' = IC = OI = C\Omega ;$$

d'où $\Omega OIC$ est un losange.

**b)** Programme de construction : il suffit de savoir que la grande diagonale du losange $\Omega OIC$ est le côté du losange suivant (son image par $s$, de côté multiplié par $\sqrt{3}$ et tourné de $-\dfrac{\pi}{6}$ autour de $\Omega$), ce qui nous permet de construire un losange constitué de deux triangles équilatéraux, et ainsi de suite : $s(\Omega OIC) = \Omega AA'I$, puis $s^2(\Omega OIC)$ et $s^3(\Omega OIC)$ se construisent de la même façon (voir la figure).

**c)** $s^6$ est la similitude de centre $\Omega$, d'angle $6 \times \left(-\dfrac{\pi}{6}\right) = -\pi$ et de rapport $(\sqrt{3})^6 = 27$ ; donc elle devient l'homothétie $h_{(\Omega ; -27)}$.
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 178-179). Coquille du corrigé corrigée : en 1.b) « t∘r(C) » est écrit « t or(C) ». "
           "Compléments : en 1.b) la raison de r(C) = B′ et de t(B′) = O, en 1.c) pourquoi le centre est I, en 2) le sens direct de AIA′, en 4.a) pourquoi l'angle en Ω est droit, "
           "en 4.b) l'image s(ΩOIC) = ΩAA′I. Contrôlé sur A = 0, B = 1, C = e^{iπ/3} : f(z) = e^{iπ/3}z + 1 − O, s(z) = √3 e^{−iπ/6}(z − Ω) + Ω, Ω = i√3/2."),
   checks=[
    "(lambda C: (lambda O, Ii, Bp: close(exp(I*pi/3)*C + 1 - O, O) and close(Ii + exp(I*pi/3)*(C - Ii), O) and close((exp(I*pi/3)*0 + 1 - O - Ii)/(0 - Ii), exp(I*pi/3)))(C/2, (1 + C)/2, C - 1))(exp(I*pi/3))",
    "(lambda C: (lambda O, Ii, Ap: (lambda k: close(k, sqrt(3)*exp(-I*pi/6)) and close(k*(Ii - O) + 0, Ap))((Ii - 0)/(C - O)))(C/2, (1 + C)/2, 1 - C/2))(exp(I*pi/3))",
    "(lambda C: (lambda O, Ii, Om: close(Om, I*sqrt(3)/2) and close(sqrt(3)*exp(-I*pi/6)*(O - Om) + Om, 0) and close(sqrt(3)*exp(-I*pi/6)*(C - Om) + Om, Ii))(C/2, (1 + C)/2, (C + C - 1)/2))(exp(I*pi/3))",
    "(lambda C: (lambda O, Ii, Om: close(Abs(Om - O), Rational(1, 2)) and close(Abs(O - Ii), Rational(1, 2)) and close(Abs(Ii - C), Rational(1, 2)) and close(Abs(C - Om), Rational(1, 2)))(C/2, (1 + C)/2, I*sqrt(3)/2))(exp(I*pi/3))",
    "close((sqrt(3)*exp(-I*pi/6))**6, -27)",
])

_add("bac-c-2002-sc-math-ex3", FN, r"""
**I. Étude d'une fonction auxiliaire**

**1.** $f(x) = \dfrac{x}{1 + x + x^2}$.

- $D_f = \mathbb{R}$ ;
- limites aux bornes de $D_f$ : $\lim\limits_{x \to \pm\infty} f(x) = 0 \Rightarrow y = 0$ est une asymptote horizontale ;
- dérivée de $f$ : $f'(x) = \dfrac{-x^2 + 1}{(1 + x + x^2)^2} = \dfrac{(1 - x)(1 + x)}{(1 + x + x^2)^2}$.

Tableau de variations :

| $x$ | $-\infty$ | | $-1$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | $0$ | $-$ | |
| $f(x)$ | $0$ | $\searrow$ | $-1$ | $\nearrow$ | $\dfrac{1}{3}$ | $\searrow$ | $0$ |

- Représentation graphique de $C$ (figure du corrigé non reproduite).

**2.** Discussion graphique du nombre de solutions de l'équation : $mx^2 + (m - 1)x + m = 0$.

Cette équation est équivalente à $m(1 + x + x^2) = x$, c'est-à-dire $f(x) = m$ (car $1 + x + x^2 > 0$), autrement dit à l'intersection de la courbe $C$ avec la droite d'équation $y = m$. D'après le graphique on a :

- si $m \in ]-\infty ; -1[$, alors l'équation $f(x) = m$ n'admet pas de solution ;
- si $m = -1$, alors l'équation $f(x) = m$ admet $x = -1$ comme solution (double) ;
- si $m \in ]-1 ; 0[$, alors l'équation $f(x) = m$ admet deux solutions négatives ;
- si $m = 0$, alors l'équation $f(x) = m$ admet $x = 0$ comme solution ;
- si $m \in \left]0 ; \dfrac{1}{3}\right[$, alors l'équation $f(x) = m$ admet deux solutions positives ;
- si $m = \dfrac{1}{3}$, alors l'équation $f(x) = m$ admet $x = 1$ comme solution (double) ;
- si $m \in \left]\dfrac{1}{3} ; +\infty\right[$, alors l'équation $f(x) = m$ n'admet pas de solution sur $\mathbb{R}$.

**II. Étude des tangentes à une courbe**

**1. a)** $g$ est la fonction définie par $g(0) = 0$ et $g(x) = (x + 1)e^{-\frac{1}{x}}$, $x > 0$.

$g$ est le produit (et la composée) de fonctions dérivables sur $]0 ; +\infty[$, donc elle est dérivable sur cet intervalle et par conséquent $\Gamma$ admet une tangente en tout point d'abscisse $x > 0$.

En particulier, étudions sa tangente en $O$ (abscisse $x = 0$). On a :

$$\lim_{x \to 0^+} \dfrac{g(x) - g(0)}{x - 0} = \lim_{x \to 0^+} \left(1 + \dfrac{1}{x}\right)e^{-\frac{1}{x}} = \lim_{x \to 0^+} \left(e^{-\frac{1}{x}} + \dfrac{1}{x}e^{-\frac{1}{x}}\right) = 0.$$

Donc $g_d'(0) = 0$, d'où $\Gamma$ admet l'axe des abscisses comme demi-tangente en $O$.

- Limite : $\lim\limits_{x \to +\infty} g(x) = \lim\limits_{x \to +\infty} (x + 1)e^{-\frac{1}{x}} = +\infty$.
- Dérivée et sens de variation de $g$ : $g'(x) = \left((x + 1)e^{-\frac{1}{x}}\right)'$ ; après calcul et simplification :

$$g'(x) = \dfrac{x^2 + x + 1}{x^2}e^{-\frac{1}{x}} = \dfrac{1}{x} \times \dfrac{1}{f(x)}e^{-\frac{1}{x}}.$$

$\forall x > 0$, $g'(x) > 0$, car $f(x) > 0$ et $e^{-\frac{1}{x}} > 0$.

**b)** Tableau de variations :

| $x$ | $0$ | | $+\infty$ |
|---|---|---|---|
| $g'(x)$ | $0$ | $+$ | |
| $g(x)$ | $0$ | $\nearrow$ | $+\infty$ |

**2. a)** On détermine d'abord les équations des deux tangentes $T_a$ et $T_{\frac{1}{a}}$ ($a > 0$ et $a \neq 1$).

$T_a$ : $y = g'(a)(x - a) + g(a) \Rightarrow T_a$ coupe $(Ox)$ au point d'abscisse $x_0 = -\dfrac{g(a)}{g'(a)} + a$, d'où

$$x_0 = -\dfrac{(a + 1)e^{-\frac{1}{a}}}{\frac{a^2 + a + 1}{a^2}e^{-\frac{1}{a}}} + a = \dfrac{a}{a^2 + a + 1} = f(a).$$

$T_{\frac{1}{a}}$ : $y = g'\left(\dfrac{1}{a}\right)\left(x - \dfrac{1}{a}\right) + g\left(\dfrac{1}{a}\right) \Rightarrow T_{\frac{1}{a}}$ coupe $(Ox)$ au point d'abscisse $x_1 = -\dfrac{g\left(\frac{1}{a}\right)}{g'\left(\frac{1}{a}\right)} + \dfrac{1}{a}$, d'où

$$x_1 = -\dfrac{\left(\frac{1}{a} + 1\right)e^{-a}}{\frac{\frac{1}{a^2} + \frac{1}{a} + 1}{\frac{1}{a^2}}e^{-a}} + \dfrac{1}{a} = -\dfrac{\frac{a + 1}{a}}{a^2 + a + 1} + \dfrac{1}{a} = \dfrac{a}{a^2 + a + 1} = f(a).$$

Donc $T_a$ et $T_{\frac{1}{a}}$ coupent $(Ox)$ au point d'abscisse $f(a) = \dfrac{a}{a^2 + a + 1}$.

**b)** D'après le tableau de variations de $f$, on a : $0 < f(a) \leq \dfrac{1}{3}$ ($\forall a > 0$). Or toute tangente $T_a$ ($a > 0$) coupe $(Ox)$ au point d'abscisse $f(a)$ (le calcul de $x_0$ vaut aussi pour $a = 1$), et la tangente $T_0$ est l'axe des abscisses lui-même. Donc toutes les tangentes à $\Gamma$ coupent le segment $[OB]$.

**c)** On a vu que les deux tangentes $T_a$ et $T_{\frac{1}{a}}$ coupent $[OB]$ en un même point d'abscisse $f(a) = \dfrac{a}{a^2 + a + 1}$ ; d'autre part l'équation $f(x) = m$ avec $m \in \left]0 ; \dfrac{1}{3}\right[$ admet deux solutions positives distinctes (I.2), $a$ et $\dfrac{1}{a}$ (leur produit vaut $1$) ; alors par chaque point $A(m ; 0)$ du segment $[OB]$ privé de $O$ (et de $B$) passent deux tangentes distinctes à $\Gamma$ ; par $B$ ($m = \dfrac{1}{3}$) passe la seule tangente $T_1$.

**d)** On a : $g'(x) = \dfrac{1}{x} \times \dfrac{1}{f(x)}e^{-\frac{1}{x}} \Rightarrow g''(x) = \dfrac{-x + 1}{x^4}e^{-\frac{1}{x}}$.

Donc $g''(x)$ s'annule en changeant de signe au point d'abscisse $1$, ce qui démontre que c'est un point d'inflexion.

Soit $T_1$ la tangente en ce point d'abscisse $1$ : $T_1$ : $y = g'(1)(x - 1) + g(1)$ ; or $g'(1) = \dfrac{3}{e}$ et $g(1) = \dfrac{2}{e}$, c'est-à-dire que : $T_1$ : $y = \dfrac{3}{e}x - \dfrac{1}{e}$.

$T_1$ coupe $(Ox)$ au point d'abscisse $\dfrac{1}{3}$ (le point $B$).

**3. a)** $h$ est la fonction définie par $h(t) = 1 - (1 + t)e^{-t}$. On a $h'(t) = te^{-t}$ ; $t \geq 0 \Rightarrow 0 \leq e^{-t} \leq 1 \Rightarrow 0 \leq te^{-t} \leq t \iff 0 \leq h'(t) \leq t$.

En intégrant cette double inégalité membre à membre sur $[0 ; t]$ (avec $h(0) = 0$), on trouve : $0 \leq h(t) \leq \dfrac{t^2}{2}$.

**b)** $x > 0$ ; $x - g(x) = x - (x + 1)e^{-\frac{1}{x}}$. Nous savons que, pour $t > 0$, $h(t) = 1 - (1 + t)e^{-t}$ ; en posant $t = \dfrac{1}{x}$ on trouve $h\left(\dfrac{1}{x}\right) = 1 - \left(1 + \dfrac{1}{x}\right)e^{-\frac{1}{x}}$, d'où

$$xh\left(\dfrac{1}{x}\right) = x - (x + 1)e^{-\frac{1}{x}} = x - g(x).$$

Or $0 \leq h(t) \leq \dfrac{t^2}{2}$, c'est-à-dire $0 \leq h\left(\dfrac{1}{x}\right) \leq \dfrac{1}{2x^2}$ ; en multipliant par $x$ on trouve : $0 \leq xh\left(\dfrac{1}{x}\right) \leq \dfrac{1}{2x}$, d'où $0 \leq x - g(x) \leq \dfrac{1}{2x}$.

Ce résultat veut dire que la droite d'équation $y = x$ est une asymptote oblique pour la courbe de $g$ (en $+\infty$), et qu'elle est située au-dessus de cette courbe.

**4.** Représentation graphique de $\Gamma$ et de ses tangentes $T_0$ (l'axe des abscisses), $T_1$, $T_2$, $T_{\frac{1}{2}}$ (ces deux dernières se coupent sur $(Ox)$ au point d'abscisse $f(2) = \dfrac{2}{7}$), et de l'asymptote $y = x$ (figure du corrigé non reproduite).

**III. Étude d'une suite**

**1.** $\forall x \in [0 ; 1]$ : $x^{n+1} \leq x^n$, d'où $\dfrac{x^{n+1}}{1 + x + x^2} \leq \dfrac{x^n}{1 + x + x^2} \Rightarrow U_{n+1} \leq U_n \Rightarrow (U_n)$ est décroissante.

$\forall x \in [0 ; 1]$ : $0 \leq \dfrac{1}{1 + x + x^2} \leq 1$, d'où $0 \leq \dfrac{x^n}{1 + x + x^2} \leq x^n$ ; en intégrant membre à membre : $0 \leq \displaystyle\int_0^1 \dfrac{x^n}{1 + x + x^2}\,dx \leq \int_0^1 x^n\,dx$ ;

$\forall n \in \mathbb{N}^*$ : $0 \leq U_n \leq \dfrac{1}{n + 1} \Rightarrow \lim\limits_{n \to +\infty} U_n = 0$.

**2. a)** On pose : $\begin{cases} u(x) = \dfrac{1}{1 + x + x^2} \\ v'(x) = x^n \end{cases} \Rightarrow \begin{cases} u'(x) = -\dfrac{1 + 2x}{(1 + x + x^2)^2} = -\varphi(x) \\ v(x) = \dfrac{x^{n+1}}{n + 1} \end{cases}$

$U_n = \left[\dfrac{x^{n+1}}{(n + 1)(1 + x + x^2)}\right]_0^1 + \dfrac{1}{n + 1}\displaystyle\int_0^1 x^{n+1}\varphi(x)\,dx$. Donc $U_n = \dfrac{1}{3(n + 1)} + \dfrac{1}{n + 1}\displaystyle\int_0^1 x^{n+1}\varphi(x)\,dx$.

**b)** On a : $\varphi(x) = \dfrac{1 + 2x}{(1 + x + x^2)^2}$ ; elle a pour dérivée $\varphi'(x) = \dfrac{-6x(1 + x)}{(1 + x + x^2)^3}$.

D'où $\varphi$ est décroissante sur $[0 ; 1]$ ; or $\varphi(0) = 1 \geq \varphi(x) \geq \varphi(1) = \dfrac{1}{3}$. Donc $\dfrac{1}{3} \leq \varphi(x) \leq 1$, $\forall x \in [0 ; 1]$.

**3.** On a $\forall x \in [0 ; 1]$ : $\dfrac{1}{3} \leq \varphi(x) \leq 1$ ; en multipliant par $x^{n+1}$ et en intégrant on trouve :

$$\dfrac{1}{3(n + 2)}\left[x^{n+2}\right]_0^1 \leq \int_0^1 x^{n+1}\varphi(x)\,dx \leq \dfrac{1}{n + 2}\left[x^{n+2}\right]_0^1.$$

En multipliant par $\dfrac{1}{n + 1}$ et en ajoutant $\dfrac{1}{3(n + 1)}$ on trouve :

$$\dfrac{1}{3(n + 1)} + \dfrac{1}{3(n + 1)(n + 2)} \leq \dfrac{1}{3(n + 1)} + \dfrac{1}{n + 1}\int_0^1 x^{n+1}\varphi(x)\,dx \leq \dfrac{1}{3(n + 1)} + \dfrac{1}{(n + 1)(n + 2)},$$

d'où $\dfrac{1}{3(n + 1)} + \dfrac{1}{3(n + 1)(n + 2)} \leq U_n \leq \dfrac{1}{3(n + 1)} + \dfrac{1}{(n + 1)(n + 2)}$, donc

$$\dfrac{n + 3}{3(n + 1)(n + 2)} \leq U_n \leq \dfrac{n + 5}{3(n + 1)(n + 2)} \iff \dfrac{n(n + 3)}{3(n + 1)(n + 2)} \leq nU_n \leq \dfrac{n(n + 5)}{3(n + 1)(n + 2)}.$$

On en déduit que : $\lim\limits_{n \to +\infty} nU_n = \dfrac{1}{3}$, selon les règles de calcul de limite et le théorème des gendarmes.
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 180-182). Coquilles du corrigé corrigées : en II.1.a) il écrit g′(x) = (x² + x + 1)/x · e^(−1/x) (exposant 2 oublié au dénominateur) ; "
           "en II.2.b) « les tangentes coupent Γ » pour (Ox) ; le tableau de g est titré f. Compléments : en I.2) le passage à f(x) = m (1 + x + x² > 0), en II.2.b) le cas a = 1 et T₀, "
           "en II.2.c) les solutions a et 1/a et le cas du point B, en II.4) le point d'intersection de T₂ et T_{1/2}. Contrôlé par le calcul."),
   checks=[
    "same(diff(x/(1 + x + x**2), x), (1 - x)*(1 + x)/(1 + x + x**2)**2) and close(-1/(1 - 1 + 1), -1) and close(Rational(1, 3), 1/(1 + 1 + 1))",
    "(lambda m: (lambda r: all(close(r0/(1 + r0 + r0**2), m) for r0 in r) and len(r) == 2 and all(r0 > 0 for r0 in r) and close(r[0]*r[1], 1))(solve(m*x**2 + (m - 1)*x + m, x)))(Rational(1, 4))",
    "same(diff((x + 1)*exp(-1/x), x), (x**2 + x + 1)/x**2*exp(-1/x)) and lim((1 + 1/x)*exp(-1/x), 0, 0, '+')",
    "all(close(a0 - ((a0 + 1)*exp(-1/a0))/((a0**2 + a0 + 1)/a0**2*exp(-1/a0)), a0/(a0**2 + a0 + 1)) and close(1/a0 - ((1/a0 + 1)*exp(-a0))/((1/a0**2 + 1/a0 + 1)*a0**2*exp(-a0)), a0/(a0**2 + a0 + 1)) for a0 in [2, Rational(1, 3), 5])",
    "same(diff((x + 1)*exp(-1/x), x, 2), (1 - x)/x**4*exp(-1/x)) and close(3/E - 1/E + 0, 2/E) and close(Rational(1, 3)*3/E - 1/E, 0)",
    "same(diff(1 - (1 + x)*exp(-x), x), x*exp(-x)) and all(0 <= 1 - (1 + t0)*exp(-t0) <= t0**2/2 for t0 in [0, Rational(1, 2), 3])",
    "same(x*(1 - (1 + 1/x)*exp(-1/x)), x - (x + 1)*exp(-1/x)) and all(0 <= x0 - (x0 + 1)*exp(-1/x0) <= 1/(2*x0) for x0 in [Rational(1, 3), 2, 10])",
    "same(diff((1 + 2*x)/(1 + x + x**2)**2, x), -6*x*(1 + x)/(1 + x + x**2)**3)",
    "all((m + 3)/(3*(m + 1)*(m + 2)) <= Integral(x**m/(1 + x + x**2), (x, 0, 1)).evalf(30) <= (m + 5)/(3*(m + 1)*(m + 2)) for m in [1, 4, 10])",
    "all(close(Integral(x**m/(1 + x + x**2), (x, 0, 1)).evalf(30), Rational(1, 3*(m + 1)) + Integral(x**(m + 1)*(1 + 2*x)/(1 + x + x**2)**2, (x, 0, 1)).evalf(30)/(m + 1)) for m in [1, 3])",
])

_add("bac-c-2001-sn-math-ex1", SIM, r"""
**1.** Étant donné l'expression complexe donnant $f_\theta$ : $z' = (1 - i\cos\theta)z - \cos\theta$ avec $\theta \in \left]0 ; \dfrac{\pi}{2}\right[$, qui est de la forme $z' = az + b$ avec $a = 1 - i\cos\theta$ et $b = -\cos\theta$ ; $a \neq 1$ car $\cos\theta \neq 0$.

Alors $f_\theta$ est une similitude directe d'éléments caractéristiques :

- rapport : $k = |1 - i\cos\theta| = \sqrt{1 + \cos^2\theta}$ ;
- centre : $\Omega$, le point invariant par $f_\theta$, d'affixe $\dfrac{b}{1 - a} = \dfrac{-\cos\theta}{i\cos\theta} = i$.

**2. a)** Les points $\Omega$, $M$ et $M'$ ont pour affixes respectives $i$, $z$ et $z'$ ; on a $z - z' = i\cos\theta\, z + \cos\theta = i\cos\theta\,(z - i)$, donc :

$\dfrac{z_\Omega - z_M}{z_{M'} - z_M} = \dfrac{i - z}{-i\cos\theta\,(z - i)} = \dfrac{1}{i\cos\theta} = -\dfrac{1}{\cos\theta}\, i$.

On en déduit que $(\overrightarrow{MM'} ; \overrightarrow{M\Omega}) = -\dfrac{\pi}{2}\ [2\pi]$ ; d'où le triangle $\Omega MM'$ est rectangle en $M$ et de sens indirect.

**b)** $f_\theta$ étant une similitude de centre $\Omega$ transformant $M$ en $M'$, alors $\dfrac{\Omega M'}{\Omega M} = |a| = \sqrt{1 + \cos^2\theta} < \sqrt{2}$ car $\theta \in \left]0 ; \dfrac{\pi}{2}\right[$ ; d'où $\dfrac{\Omega M}{\Omega M'} > \dfrac{1}{\sqrt{2}}$.

D'autre part, le triangle $\Omega MM'$ est rectangle en $M$, donc $\cos\alpha = \dfrac{\Omega M}{\Omega M'} = \dfrac{1}{\sqrt{1 + \cos^2\theta}} > \dfrac{1}{\sqrt{2}}$. On en déduit que $\alpha \in \left]-\dfrac{\pi}{4} ; \dfrac{\pi}{4}\right[$, et puisque $\Omega MM'$ est indirect, $\alpha = (\overrightarrow{\Omega M} ; \overrightarrow{\Omega M'})$ est négatif : $\alpha \in \left]-\dfrac{\pi}{4} ; 0\right[$.

**3. a)** $A$ est un point fixé du plan, différent de $\Omega$ ; $\Gamma_1 = \{M \,/\, f_\theta(A) = M\}$ quand $\theta$ varie dans $\left]0 ; \dfrac{\pi}{2}\right[$.

$M \in \Gamma_1 \iff f_\theta(A) = M \iff \begin{cases} (\overrightarrow{\Omega A} ; \overrightarrow{\Omega M}) = \alpha\ [2\pi] \\ \Omega M = \sqrt{1 + \cos^2\theta}\ \Omega A \end{cases}$

Or $\alpha \in \left]-\dfrac{\pi}{4} ; 0\right[$ et, d'après 2.a), $(\overrightarrow{A\Omega} ; \overrightarrow{AM}) = \dfrac{\pi}{2}\ [2\pi]$ ; de plus $AM = \cos\theta\ \Omega A$ ($z_M - z_A = -i\cos\theta\,(z_A - i)$) varie dans $]0 ; \Omega A[$.

On en déduit que $M$ décrit le segment $[AA_1]$ privé de ses extrémités, où $A_1$ est le point tel que $AA_1 = A\Omega$ et $(\overrightarrow{A\Omega} ; \overrightarrow{AA_1}) = \dfrac{\pi}{2}$ ; le triangle $\Omega AA_1$ est alors rectangle isocèle en $A$.

D'où $\Gamma_1 = [AA_1] \setminus \{A ; A_1\}$.

**b)** $\Gamma_2 = \{M \,/\, f_\theta(M) = A\}$ : $M \in \Gamma_2 \iff \begin{cases} (\overrightarrow{\Omega M} ; \overrightarrow{\Omega A}) = \alpha\ [2\pi] \\ \Omega A = \sqrt{1 + \cos^2\theta}\ \Omega M \end{cases}$ avec $\alpha \in \left]-\dfrac{\pi}{4} ; 0\right[$, et $(\overrightarrow{M\Omega} ; \overrightarrow{MA}) = -\dfrac{\pi}{2}\ [2\pi]$ (2.a).

On en déduit que $M$ est sur le cercle de diamètre $[\Omega A]$ ; l'angle $(\overrightarrow{\Omega A} ; \overrightarrow{\Omega M}) = -\alpha$ décrivant $\left]0 ; \dfrac{\pi}{4}\right[$, $M$ décrit l'arc $\overset{\frown}{AA_2}$ de ce cercle privé de ses extrémités, où $A_2$ est le point du cercle tel que $(\overrightarrow{\Omega A} ; \overrightarrow{\Omega A_2}) = \dfrac{\pi}{4}$.

**4.** Dans le cas où $A(1 ; 1)$ on aura $A_1(1 ; 0)$ et $A_2\left(\dfrac{1}{2} ; \dfrac{3}{2}\right)$.

La figure illustre les données et les constructions demandées : $\Gamma_1$ est le segment vertical $]AA_1[$ et $\Gamma_2$ est le quart de cercle de centre $\left(\dfrac{1}{2} ; 1\right)$ et de rayon $\dfrac{1}{2}$ allant de $A$ à $A_2$ (figure du corrigé non reproduite).
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 183). "
           "Corrections : en 2.a) le corrigé écrit le quotient avec $Z_M - Z_{M'}$ au dénominateur et conclut « rectangle en M » à partir d'un angle mal orienté : le calcul est refait avec $z_{M'} - z_M$ ; "
           "en 3.a) il dit le triangle $\\Omega AA_1$ « isocèle en $A_1$ » : il est rectangle isocèle en $A$ ($AA_1 = A\\Omega$). "
           "Compléments : $a \\neq 1$ en 1), la longueur $AM = \\cos\\theta\\,\\Omega A$ qui justifie que tout le segment est décrit en 3.a), la position de l'arc en 3.b). "
           "Contrôlé pour $A = 1 + i$ : $f_\\theta(A) = 1 + i(1 - \\cos\\theta)$ décrit $]A_1A[$ avec $A_1 = 1$, et l'antécédent de $A$ décrit l'arc de $A$ à $A_2 = \\frac12 + \\frac32 i$."),
   checks=[
    "(lambda c: close((-c)/(1 - (1 - I*c)), I) and close(Abs(1 - I*c), sqrt(1 + c**2)))(cos(Rational(2, 3)))",
    "(lambda c, z: close((I - z)/(((1 - I*c)*z - c) - z), -I/c))(cos(Rational(2, 3)), Rational(3, 2) - 2*I)",
    "(lambda c: close(cos(arg(1 - I*c)), 1/sqrt(1 + c**2)) and arg(1 - I*c) < 0 and arg(1 - I*c) > -pi/4)(cos(Rational(1, 5)))",
    "(lambda c: close((1 - I*c)*(1 + I) - c, 1 + I*(1 - c)))(cos(Rational(4, 5)))",
    "(lambda t: (lambda c: (lambda M: close(Abs(M - (Rational(1, 2) + I)), Rational(1, 2)) and close((1 - I*c)*M - c, 1 + I))((1 + I + c)/(1 - I*c)))(cos(t)))(Rational(3, 4))",
    "(lambda M: close(Abs(M - (Rational(1, 2) + I)), Rational(1, 2)))(Rational(1, 2) + Rational(3, 2)*I) and close((1 + I + 0)/(1 - 0), 1 + I)",
])

_add("bac-c-2001-sn-math-ex2", CON, r"""
**1. a)** Figure illustrant les données : le losange $ABCD$, son centre $O$, les milieux $I$, $J$, $K$, $L$, le point $P$ et les ellipses $(E)$ et $(E')$ (figure du corrigé non reproduite).

**b)** D'après 1) : $AB = AD = DB$ (le triangle $ABD$ est équilatéral car $AB = AD$ et $(\overrightarrow{AB} ; \overrightarrow{AD}) = \dfrac{\pi}{3}$), de même $BCD$ est équilatéral.

$\begin{cases} (\overrightarrow{DB} ; \overrightarrow{DA}) = -\dfrac{\pi}{3}\ [2\pi] \\ DB = DA \end{cases} \Rightarrow r_1(B) = A$ ; et comme $\begin{cases} (\overrightarrow{DC} ; \overrightarrow{DB}) = -\dfrac{\pi}{3}\ [2\pi] \\ DC = DB \end{cases}$ alors $r_1(C) = B$ ;

$r_2(B) = B$ (centre) et $r_2(C) = A$ ($BC = BA$ et $(\overrightarrow{BC} ; \overrightarrow{BA}) = \dfrac{2\pi}{3}$) ; $s_1(B) = B$ et $s_1(C) = A$ ($(BD)$ est la médiatrice de $[AC]$).

**2. a)** $g(B) = r_1 \circ s_2(B) = r_1(B) = A$ ; $g(C) = r_1 \circ s_2(C) = r_1(C) = B$.

**b)** $g$ est la composée d'un déplacement et d'un antidéplacement, donc c'est un antidéplacement ; et parce que les segments $[BA]$ et $[CB]$ n'ont pas la même médiatrice, $g$ n'est pas une réflexion : $g$ est une symétrie glissée.

Écrivons $g$ sous sa forme réduite :

$g = r_1 \circ s_2 = S_{(DB)} \circ S_{(DJ)} \circ S_{(BC)} = S_{(DB)} \circ S_{(KJ)} \circ S_{(IJ)} = t_{\overrightarrow{CO}} \circ S_{(IJ)}$

(car $S_{(DJ)} \circ S_{(BC)}$ et $S_{(KJ)} \circ S_{(IJ)}$ sont la symétrie centrale de centre $J$, et $S_{(DB)} \circ S_{(KJ)} = t_{\overrightarrow{CO}}$ puisque $(KJ) \parallel (DB)$).

Le vecteur $\overrightarrow{CO}$ est un vecteur directeur de l'axe $(IJ)$ ; on en déduit que $g$ est la symétrie glissée de vecteur $\overrightarrow{CO}$ et d'axe $(IJ)$.

**3. a)** $(E)$ est l'ellipse de foyers $C$ et $B$ passant par le point $O$ ; son grand axe mesure $2a$. $(E)$ étant l'ensemble des points $M$ du plan qui vérifient la relation $MC + MB = 2a$, on en déduit que $OB + OC = 2a$.

Or d'après la figure $KC = OB$ et $KB = OC$, d'où $KC + KB = 2a$, donc $K \in (E)$.

D'autre part, nous savons que le triangle $DPB$ est isocèle rectangle en $P$ (car $P$ est sur la médiatrice $(AC)$ de $[BD]$), donc l'angle $\widehat{PBD}$ mesure $\dfrac{\pi}{4}$ radian. On en déduit que le triangle $OPB$ est également isocèle rectangle en $O$, donc $OP = OB$, d'où : $CP = CO + OP = CO + OB = 2a$.

**b)** Les deux sommets de l'axe focal sont les points d'intersection de $(E)$ avec le grand axe $(BC)$ ; ce sont aussi les points d'intersection de $(BC)$ avec le cercle $\mathscr{C}_1(J ; r)$ où $r = \dfrac{1}{2}CP = a$ ($J$ est le centre de l'ellipse).

Les deux autres sommets sont les points d'intersection de $(E)$ avec son petit axe (la médiatrice de $[BC]$) : ce sont les points de cette médiatrice situés à la distance $a$ de $B$, c'est-à-dire ses points d'intersection avec le cercle de centre $B$ et de rayon $a$ ; ils sont symétriques par rapport à $J$.

**4. a)** Nous savons que chacune des isométries $r_1$, $r_2$, $s_1$, $g$ transforme une ellipse en une ellipse isométrique ; il suffit donc de déterminer les images des deux foyers par chacune de ces isométries. D'après 1.b) et 2.a) : $r_1(B) = A$ et $r_1(C) = B$ ; $r_2(B) = B$ et $r_2(C) = A$ ; $s_1(B) = B$ et $s_1(C) = A$ ; $g(B) = A$ et $g(C) = B$.

On constate que les quatre isométries transforment la paire de foyers $\{B ; C\}$ en $\{A ; B\}$ ; il s'ensuit que les quatre courbes $E_1$, $E_2$, $E_3$ et $E_4$ se confondent avec l'ellipse $(E')$ de foyers $A$ et $B$ et de grand axe $2a$, qui passe par $O$ (car $OA + OB = OC + OB = 2a$).

**b)** Calculons l'image de $K$ par chacune des transformations $r_1$, $r_2$, $s_1$ et $g$ :

$r_1(K) = K_1 = O$ ; $r_2(K) = K_2 = L'$ ; $s_1(K) = K_3 = L$ ; $g(K) = K_4 = O'$, avec $L' = S_{(AB)}(L)$ et $O' = S_{(AB)}(O)$ ($g(K) = r_1 \circ s_2(K)$ et $s_2(K)$ est le symétrique de $K$ par rapport à $(BC)$).

Nous constatons enfin que les quatre points appartiennent à $(E')$ : comme $K \in (E)$, l'image de $K$ par chacune des isométries appartient à l'image de $(E)$, qui est $(E')$.
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 184). "
           "Erreurs du corrigé corrigées : en 1.b) il écrit d'abord « $r_1(B) = D$ » (il le corrige lui-même en 4.a) : $r_1(B) = A$) ; "
           "en 4.b) il calcule $g(K) = r_1 \\circ S_1(K) = r_1(L) = O$ alors que $g = r_1 \\circ s_2$ : $g(K)$ est le symétrique $O'$ de $O$ par rapport à $(AB)$. "
           "Compléments : la justification « pas même médiatrice » de la nature de $g$, l'égalité $S_{(DB)} \\circ S_{(KJ)} = t_{\\overrightarrow{CO}}$, la construction des sommets du petit axe en 3.b) (phrase incomplète dans le corrigé) et le passage de $(E')$ par $O$. "
           "Contrôlé sur $A = 0$, $B = 1$, $D = e^{i\\pi/3}$."),
   checks=[
    "(lambda w: (lambda D, C: close(D + exp(-I*pi/3)*(1 - D), 0) and close(D + exp(-I*pi/3)*(C - D), 1) and close(1 + exp(2*I*pi/3)*(C - 1), 0))(w, 1 + w))(exp(I*pi/3))",
    "(lambda w: (lambda D, C: (lambda s2: close(D + exp(-I*pi/3)*(s2(1) - D), 0) and close(D + exp(-I*pi/3)*(s2(C) - D), 1))(lambda z: 1 + ((C - 1)/Abs(C - 1))**2*conjugate(z - 1)))(w, 1 + w))(exp(I*pi/3))",
    "(lambda w: (lambda D, C, O: (lambda Ip, J, z: (lambda s2: close(D + exp(-I*pi/3)*(s2(z) - D), Ip + ((J - Ip)/Abs(J - Ip))**2*conjugate(z - Ip) + O - C))(lambda u: 1 + ((C - 1)/Abs(C - 1))**2*conjugate(u - 1)))(Rational(1, 2), (2 + w)/2, Rational(3, 10) + Rational(7, 10)*I))(w, 1 + w, (1 + w)/2))(exp(I*pi/3))",
    "(lambda w: (lambda C, D, O: (lambda K, P: close(Abs(K - 1) + Abs(K - C), Abs(O - 1) + Abs(O - C)) and close(Abs(C - P), Abs(O - 1) + Abs(O - C)) and close(re((1 - P)*conjugate(D - P)), 0))((C + D)/2, O - Rational(1, 2)*(C/Abs(C))))(1 + w, w, (1 + w)/2))(exp(I*pi/3))",
    "(lambda w: (lambda C, D, O: (lambda K: (lambda K4: close(K4, conjugate(O)) and close(Abs(K4) + Abs(K4 - 1), Abs(O) + Abs(O - 1)))(D + exp(-I*pi/3)*(1 + ((C - 1)/Abs(C - 1))**2*conjugate(K - 1) - D)))((C + D)/2))(1 + w, w, (1 + w)/2))(exp(I*pi/3))",
    "(lambda w: (lambda C, D, O: (lambda K: close(D + exp(-I*pi/3)*(K - D), O) and close(1 + exp(2*I*pi/3)*(K - 1), conjugate(D/2)) and close(Abs(conjugate(D/2)) + Abs(conjugate(D/2) - 1), Abs(O) + Abs(O - 1)))((C + D)/2))(1 + w, w, (1 + w)/2))(exp(I*pi/3))",
])

_add("bac-c-2001-sn-math-ex3", FN, r"""
**Partie A**

**1.** $\forall x \in \mathbb{R}$, $g_m(x) = x^2 + 2x - 2m$ où $m$ est un paramètre réel non nul. $g_m(x) = 0$ ; on a : $\Delta' = 1 + 2m$.

- $\Delta' < 0 \iff m < -\dfrac{1}{2}$ : l'équation n'admet pas de solution ;
- $\Delta' = 0 \iff m = -\dfrac{1}{2}$ : l'équation admet une solution double ($x = -1$) ;
- $\Delta' > 0 \iff m > -\dfrac{1}{2}$ ($m \neq 0$) : l'équation admet deux solutions différentes $x'$ et $x''$ avec $x' < x''$.

**2.** D'après 1) : $x' = -1 - \sqrt{1 + 2m}$ ; $x'' = -1 + \sqrt{1 + 2m}$, donc :

- pour $-\dfrac{1}{2} < m < 0$ : $0 < 2m + 1 < 1 \Rightarrow -1 + \sqrt{1 + 2m} < 0$ et $-1 - \sqrt{1 + 2m} > -2$ ; d'où $-2 < x' < x'' < 0$ ;
- pour $m > 0$ : $2m + 1 > 1 \Rightarrow -1 - \sqrt{1 + 2m} < -2$ et $-1 + \sqrt{1 + 2m} > 0$ ; d'où $x' < -2 < 0 < x''$.

Dans la suite du problème on considère $m > 0$.

**Partie B : étude d'une famille de fonctions** $f_m(x) = x + m\ln\left|\dfrac{x + 2}{x}\right|$.

**1. a)** $D_f = \mathbb{R} \setminus \{-2 ; 0\}$.

Calcul des limites aux bornes :

- $\lim\limits_{x \to -\infty} f_m(x) = -\infty$ ; $\lim\limits_{x \to -2^-} f_m(x) = -\infty$ ;
- $\lim\limits_{x \to -2^+} f_m(x) = -\infty$ ; $\lim\limits_{x \to 0^-} f_m(x) = +\infty$ ;
- $\lim\limits_{x \to 0^+} f_m(x) = +\infty$ ; $\lim\limits_{x \to +\infty} f_m(x) = +\infty$.

**b)** $f_m'(x) = 1 + m\,\dfrac{\frac{x - x - 2}{x^2}}{\frac{x + 2}{x}} = 1 + m\,\dfrac{-2}{x^2} \times \dfrac{x}{x + 2} = 1 + m\,\dfrac{-2}{x(x + 2)} = \dfrac{x^2 + 2x - 2m}{x(x + 2)}$.

On remarque : $f_m'(x) = \dfrac{g_m(x)}{x(x + 2)}$, où $g_m$ est celle définie dans la partie A. Comme $m > 0$, on a $g_m(x) \leq 0$ si $x \in [x' ; x'']$ et $g_m(x) \geq 0$ ailleurs. D'où le tableau de variations de $f_m$ :

| $x$ | $-\infty$ | | $x'$ | | $-2$ | | $0$ | | $x''$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $g_m(x)$ | | $+$ | $0$ | $-$ | | $-$ | | $-$ | $0$ | $+$ | |
| $x(x + 2)$ | | $+$ | | $+$ | $0$ | $-$ | $0$ | $+$ | | $+$ | |
| $f_m'(x)$ | | $+$ | $0$ | $-$ | ‖ | $+$ | ‖ | $-$ | $0$ | $+$ | |
| $f_m(x)$ | $-\infty$ | $\nearrow$ | $y'$ | $\searrow$ | $-\infty$ ‖ $-\infty$ | $\nearrow$ | $+\infty$ ‖ $+\infty$ | $\searrow$ | $y''$ | $\nearrow$ | $+\infty$ |

avec $y' = f_m(x')$ et $y'' = f_m(x'')$.

**2. a)** $\forall m > 0$, $I(x_0 ; y_0) \in C_m \iff \forall m > 0$, $x_0 + m\ln\left|\dfrac{x_0 + 2}{x_0}\right| = y_0 \iff \forall m > 0$, $x_0 - y_0 + m\ln\left|\dfrac{x_0 + 2}{x_0}\right| = 0 \iff$

$\begin{cases} \ln\left|\dfrac{x_0 + 2}{x_0}\right| = 0 \\ x_0 - y_0 = 0 \end{cases} \iff \begin{cases} \left|\dfrac{x_0 + 2}{x_0}\right| = 1 \\ x_0 = y_0 \end{cases} \iff \begin{cases} x_0 + 2 = x_0 \text{ ou } x_0 + 2 = -x_0 \\ x_0 = y_0 \end{cases} \iff \begin{cases} x_0 = -1 \\ y_0 = -1 \end{cases}$

D'où $I(-1 ; -1)$.

Ce point vérifie bien $f_m(2a - x) = 2b - f_m(x)$ où $(a ; b) = (-1 ; -1)$ : pour $x \in D_f$, $-2 - x \in D_f$ et

$f_m(-2 - x) = -2 - x + m\ln\left|\dfrac{-2 - x + 2}{-2 - x}\right| = -2 - x + m\ln\left|\dfrac{x}{x + 2}\right| = -2 - x - m\ln\left|\dfrac{x + 2}{x}\right| = -2 - f_m(x)$.

Donc le point $I(-1 ; -1)$ est bien un centre de symétrie de toutes les courbes $C_m$.

**b)** D'après les limites, la courbe $C_m$ possède deux asymptotes verticales d'équations respectives $x = 0$ et $x = -2$.

Calculons les coefficients de l'équation de son asymptote oblique $\Delta$ :

- $a = \lim\limits_{x \to -\infty} \dfrac{f_m(x)}{x} = \lim\limits_{x \to -\infty} \left(1 + \dfrac{m\ln\left|\frac{x + 2}{x}\right|}{x}\right) = 1$ ;
- $b = \lim\limits_{x \to -\infty} \big(f_m(x) - x\big) = \lim\limits_{x \to -\infty} m\ln\left|\dfrac{x + 2}{x}\right| = 0$ (de même en $+\infty$).

On a donc l'équation de $\Delta$ : $y = x$.

Déterminons la position relative de $C_m$ par rapport à $\Delta$ ; pour cela étudions le signe de $f_m(x) - x = m\ln\left|\dfrac{x + 2}{x}\right|$ ; $m > 0$ et $m\ln\left|\dfrac{x + 2}{x}\right| \geq 0 \iff \left|\dfrac{x + 2}{x}\right| \geq 1$. On a trois cas :

- $x \in\ ]-\infty ; -2[\ \Rightarrow x < x + 2 < 0$ ; donc $0 < \dfrac{x + 2}{x} < 1$, d'où $\ln\left|\dfrac{x + 2}{x}\right| < 0$ : $f_m(x) - x < 0$, donc $\Delta$ est au-dessus de $C_m$ ;
- $x \in\ ]0 ; +\infty[\ \Rightarrow \dfrac{x + 2}{x} > 1$ ; donc $\ln\left|\dfrac{x + 2}{x}\right| > 0$ : $f_m(x) - x > 0$, donc $\Delta$ est au-dessous de $C_m$ ;
- $x \in\ ]-2 ; 0[$ : on distingue deux cas :
  1. $-2 < x < -1 \Rightarrow 0 < x + 2 < 1 < -x \Rightarrow -1 < \dfrac{x + 2}{x} < 0$, d'où $\ln\left|\dfrac{x + 2}{x}\right| < 0$ ; donc $f_m(x) - x < 0$, d'où $\Delta$ est au-dessus de $C_m$ ;
  2. $-1 < x < 0 \Rightarrow 0 < -x < 1 < x + 2 < 2 \Rightarrow \dfrac{x + 2}{x} < -1$, d'où $\left|\dfrac{x + 2}{x}\right| > 1$ ; on en déduit que $\ln\left|\dfrac{x + 2}{x}\right| > 0$, d'où $f_m(x) - x > 0$ ; donc $\Delta$ est au-dessous de $C_m$.

On résume la position relative dans le tableau suivant :

| $x$ | $-\infty$ | | $-2$ | | $-1$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|---|---|
| $f_m(x) - x$ | | $-$ | ‖ | $-$ | $0$ | $+$ | ‖ | $+$ | |
| Position relative | | $\Delta$ au-dessus de $C_m$ | ‖ | $\Delta$ au-dessus de $C_m$ | $I$ | $C_m$ au-dessus de $\Delta$ | ‖ | $C_m$ au-dessus de $\Delta$ | |

**c)** Représentation graphique de $C_1$ (et de $C_2$, partie C) : figure du corrigé non reproduite. Pour $m = 1$ : $x' = -1 - \sqrt{3}$, $x'' = -1 + \sqrt{3}$, $y' = f_1(x') \approx -4{,}05$ et $y'' = f_1(x'') = -2 - y' \approx 2{,}05$.

**Partie C**

$\varphi_m : M(z) \mapsto M'(z')$ tel que $z' = \dfrac{1}{2}\big[(1 + m) + (1 - m)i\big]z + \dfrac{1}{2}\big[(1 - m) + (1 - m)i\big]\bar{z}$, où $m \in \mathbb{R}_+^* \setminus \{1\}$.

**1. a)** $\varphi_m(M) = M' \iff x' + iy' = \dfrac{1}{2}\big[(1 + m) + (1 - m)i\big](x + iy) + \dfrac{1}{2}\big[(1 - m) + (1 - m)i\big](x - iy) \iff \begin{cases} x' = \dfrac{1}{2}(2x) = x \\ y' = (1 - m)x + my \end{cases}$

**b)** L'ensemble des points invariants par $\varphi_m$ est l'ensemble des points vérifiant $\varphi_m(M) = M$ :

$\varphi_m(M) = M \iff \begin{cases} x = x \\ y = (1 - m)x + my \end{cases} \iff (1 - m)(x - y) = 0 \iff y = x$ (car $m \neq 1$) $\iff M \in \Delta$.

**c)** $\overrightarrow{MM'}\begin{pmatrix} x - x \\ (1 - m)x + my - y \end{pmatrix} = \overrightarrow{MM'}\begin{pmatrix} 0 \\ (1 - m)(x - y) \end{pmatrix}$ ; puisque $M \notin \Delta$ et $m \neq 1$, alors $\overrightarrow{MM'}$ est non nul et colinéaire à $\vec{\jmath}$, d'où $(MM')$ est parallèle à la droite fixe $(\Delta') = (y'Oy)$, de vecteur directeur $\vec{\jmath}$.

**d)** $M_0$, projeté de $M$ sur $\Delta$ parallèlement à $(y'Oy)$, a pour coordonnées $(x ; x)$ :

$\overrightarrow{M_0M'} = \overrightarrow{M_0M} + \overrightarrow{MM'} = (y - x)\vec{\jmath} + (1 - m)(x - y)\vec{\jmath} = (1 + m - 1)(y - x)\vec{\jmath} = m\overrightarrow{M_0M}$.

**2. a)** $f_1(x) = x + \ln\left|\dfrac{x + 2}{x}\right|$ et $\varphi_m(M) = M' \iff \begin{cases} x' = x \\ y' = (1 - m)x + my \end{cases}$ ;

si $M(x ; y) \in C_1$, alors $y = f_1(x)$, d'où $y' = (1 - m)x + mx + m\ln\left|\dfrac{x + 2}{x}\right| = x' + m\ln\left|\dfrac{x' + 2}{x'}\right| = f_m(x')$ : $M'(x' ; y') \in C_m$. Réciproquement, tout point $M'(x' ; f_m(x'))$ de $C_m$ est l'image du point $M(x' ; f_1(x'))$ de $C_1$. Donc $\varphi_m(C_1) = C_m$.

On en déduit que pour construire $C_m$ il suffit de prendre un point $M(x ; y)$ de $C_1$ et son projeté $M_0(x ; x)$ sur $\Delta$ parallèlement à $(y'Oy)$ ; $M'$ sera alors le point de la droite $(M_0M)$ qui vérifie : $\overrightarrow{M_0M'} = m\overrightarrow{M_0M}$.

**b)** Construction de $C_2$ : voir la représentation faite dans la partie B (figure du corrigé non reproduite) ; chaque point de $C_2$ s'obtient en doublant l'écart vertical entre $C_1$ et $\Delta$.

**Partie D : étude de la convergence d'une suite numérique**

**1.** Pour $0 < \lambda < 1$ et $\lambda \leq x \leq 1$ : $x > 0 \Rightarrow \dfrac{x + 2}{x} > 1 \Rightarrow \ln\left|\dfrac{x + 2}{x}\right| > 0$ ; il s'ensuit que pour $m > 0$, $x + (m + 1)\ln\left|\dfrac{x + 2}{x}\right| > x + m\ln\left|\dfrac{x + 2}{x}\right|$, donc $f_{m+1}(x) > f_m(x)$. On en déduit que :

$A(\lambda) = \displaystyle\int_\lambda^1 \big(f_{m+1}(x) - f_m(x)\big)\,dx = \int_\lambda^1 \ln\left|\dfrac{x + 2}{x}\right| dx = \int_\lambda^1 \ln\dfrac{x + 2}{x}\,dx$ (en unités d'aire, $1$ u.a. $= 1$ cm²).

Posons $\begin{cases} u'(x) = 1 \\ v(x) = \ln\dfrac{x + 2}{x} \end{cases} \Rightarrow \begin{cases} u(x) = x \\ v'(x) = \dfrac{-2}{x(x + 2)} \end{cases}$ ;

$A(\lambda) = \left[x\ln\dfrac{x + 2}{x}\right]_\lambda^1 + \displaystyle\int_\lambda^1 \dfrac{2}{x + 2}\,dx = \ln 3 - \lambda\ln\dfrac{\lambda + 2}{\lambda} + 2\ln 3 - 2\ln(\lambda + 2) = 3\ln 3 - (\lambda + 2)\ln(\lambda + 2) + \lambda\ln\lambda$.

Donc $\lim\limits_{\lambda \to 0^+} A(\lambda) = \lim\limits_{\lambda \to 0^+} \big(3\ln 3 - (\lambda + 2)\ln(\lambda + 2) + \lambda\ln\lambda\big) = 3\ln 3 - 2\ln 2 = \ln\dfrac{27}{4}$ (car $\lim\limits_{\lambda \to 0^+} \lambda\ln\lambda = 0$).

**2. a)** Pour $x > 0$, $h(x) = \ln\left(1 + \dfrac{2}{x}\right)$ ; $h'(x) = \dfrac{x - x - 2}{x^2} \times \dfrac{x}{x + 2} = \dfrac{-2}{x(x + 2)} < 0$ ; on en déduit que $h$ est décroissante sur $]0 ; 1]$.

Pour $1 \leq p \leq n - 1$ nous avons : $x \in \left[\dfrac{p}{n} ; \dfrac{p + 1}{n}\right] \Rightarrow h\left(\dfrac{p + 1}{n}\right) \leq h(x) \leq h\left(\dfrac{p}{n}\right) \Rightarrow$

$\displaystyle\int_{\frac{p}{n}}^{\frac{p+1}{n}} h\left(\dfrac{p + 1}{n}\right) dx \leq \int_{\frac{p}{n}}^{\frac{p+1}{n}} h(x)\,dx \leq \int_{\frac{p}{n}}^{\frac{p+1}{n}} h\left(\dfrac{p}{n}\right) dx \Rightarrow \dfrac{1}{n}h\left(\dfrac{p + 1}{n}\right) \leq \int_{\frac{p}{n}}^{\frac{p+1}{n}} h(x)\,dx \leq \dfrac{1}{n}h\left(\dfrac{p}{n}\right)$.

**b)** En sommant pour $p$ allant de $1$ à $n - 1$ (relation de Chasles) : $\dfrac{1}{n}\displaystyle\sum_{p=1}^{n-1} h\left(\dfrac{p + 1}{n}\right) \leq \int_{\frac{1}{n}}^{1} h(x)\,dx \leq \dfrac{1}{n}\sum_{p=1}^{n-1} h\left(\dfrac{p}{n}\right)$.

Or $h(x) = \ln\dfrac{x + 2}{x}$, donc $\displaystyle\int_{\frac{1}{n}}^{1} h(x)\,dx = A\left(\dfrac{1}{n}\right)$ ; de plus $\dfrac{1}{n}\displaystyle\sum_{p=1}^{n-1} h\left(\dfrac{p + 1}{n}\right) = S_n - \dfrac{1}{n}h\left(\dfrac{1}{n}\right)$ et $\dfrac{1}{n}\displaystyle\sum_{p=1}^{n-1} h\left(\dfrac{p}{n}\right) = S_n - \dfrac{1}{n}h(1) \leq S_n$.

Donc $S_n - \dfrac{1}{n}h\left(\dfrac{1}{n}\right) \leq A\left(\dfrac{1}{n}\right) \leq S_n$ ; il s'ensuit que $A\left(\dfrac{1}{n}\right) \leq S_n$ et $S_n \leq A\left(\dfrac{1}{n}\right) + \dfrac{1}{n}h\left(\dfrac{1}{n}\right)$ ;

soit $A\left(\dfrac{1}{n}\right) \leq S_n \leq A\left(\dfrac{1}{n}\right) + \dfrac{1}{n}h\left(\dfrac{1}{n}\right)$ $\quad (1)$.

**c)** Posons $\lambda = \dfrac{1}{n}$ : $n \to +\infty \iff \lambda \to 0^+$, d'où $\lim\limits_{n \to +\infty} A\left(\dfrac{1}{n}\right) = \ln\dfrac{27}{4}$.

$\lim\limits_{n \to +\infty} \dfrac{1}{n}h\left(\dfrac{1}{n}\right) = \lim\limits_{n \to +\infty} \dfrac{1}{n}\ln(1 + 2n) = \lim\limits_{n \to +\infty} \dfrac{\ln(1 + 2n)}{1 + 2n} \times \dfrac{1 + 2n}{n} = 0 \times 2 = 0$.

En passant à la limite, l'inégalité $(1)$ se conserve, d'où : $\ln\dfrac{27}{4} \leq \lim\limits_{n \to +\infty} S_n \leq \ln\dfrac{27}{4} + 0$ ; d'où $\lim\limits_{n \to +\infty} S_n = \ln\dfrac{27}{4}$ (théorème des gendarmes).
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 184-188). "
           "Coquilles du corrigé corrigées : « $x \\in\\ ]-\\infty ; 2[$ » pour $]-\\infty ; -2[$ en B.2.b) ; « $\\ln\\frac{22}{4}$ » pour $\\ln\\frac{27}{4}$ en D.2.c) ; "
           "en D.2.b) il somme l'encadrement de $p = 1$ à $n$ alors qu'il ne vaut que pour $p \\leq n - 1$ : la somme est faite de $1$ à $n - 1$ ; "
           "en A.2) le cas $m < 0$ suppose $m > -\\frac12$ (deux racines). "
           "Compléments : la réciproque de $\\varphi_m(C_1) = C_m$ et les valeurs $y'$, $y''$ pour $m = 1$ (les figures ne sont pas reproduites)."),
   checks=[
    "solve(x**2 + 2*x - 2*Rational(3, 2), x) == [-3, 1]",
    "same(diff(x + Rational(5, 2)*log((x + 2)/x), x), (x**2 + 2*x - 5)/(x*(x + 2)))",
    "close((-2 - Rational(7, 3)) + 3*log(Abs((-2 - Rational(7, 3) + 2)/(-2 - Rational(7, 3)))), -2 - (Rational(7, 3) + 3*log(Abs((Rational(7, 3) + 2)/Rational(7, 3)))))",
    "lim((x + 2*log(Abs((x + 2)/x))) - x, -oo, 0) and lim((x + 2*log(Abs((x + 2)/x)))/x, oo, 1)",
    "log(Abs((Rational(-3, 2) + 2)/Rational(-3, 2))) < 0 and log(Abs((Rational(-1, 2) + 2)/Rational(-1, 2))) > 0 and log(Abs((-3 + 2)/(-3))) < 0",
    "close(re(Rational(1, 2)*((1 + 3) + (1 - 3)*I)*(2 + 5*I) + Rational(1, 2)*((1 - 3) + (1 - 3)*I)*(2 - 5*I)), 2) and close(im(Rational(1, 2)*((1 + 3) + (1 - 3)*I)*(2 + 5*I) + Rational(1, 2)*((1 - 3) + (1 - 3)*I)*(2 - 5*I)), (1 - 3)*2 + 3*5)",
    "same((1 - 3)*x + 3*(x + log((x + 2)/x)), x + 3*log((x + 2)/x))",
    "close(-1 - sqrt(3) + log(Abs((1 - sqrt(3))/(-1 - sqrt(3)))), -4.0490, 1e-3) and close(-1 + sqrt(3) + log(Abs((1 + sqrt(3))/(-1 + sqrt(3)))), 2.0490, 1e-3)",
    "integ(log((x + 2)/x), Rational(1, 4), 1, 3*log(3) - (Rational(1, 4) + 2)*log(Rational(1, 4) + 2) + Rational(1, 4)*log(Rational(1, 4)))",
    "close(limit(3*log(3) - (x + 2)*log(x + 2) + x*log(x), x, 0, '+'), log(Rational(27, 4)))",
    "same(diff(log(1 + 2/x), x), -2/(x*(x + 2)))",
    "(lambda n: (lambda S, A: S - log(1 + 2*n)/n <= A and A <= S - log(3)/n)(sum(log(1 + 2*Rational(n, p))/n for p in range(1, n + 1)), 3*log(3) - (Rational(1, n) + 2)*log(Rational(1, n) + 2) + log(Rational(1, n))/n))(7)",
    "lim(log(1 + 2*x)/x, oo, 0)",
])

_add("bac-c-2001-sc-math-ex1", CPLX, r"""
**1. a)** Le calcul donne : $P(i) = 0$ ; $P(2i) = 0$.

**b)** Soit $P(z) = (z^2 - 3iz - 2)(z^2 + az + b)$ où $a$ et $b$ sont des nombres complexes à déterminer.

$P(z) = (z^2 - 3iz - 2)(z^2 + az + b) = z^4 + (a - 3i)z^3 - (3ia - b + 2)z^2 + (-3ib - 2a)z - 2b \iff$

$\begin{cases} a - 3i = -2 - 6i \\ -3ia + b - 2 = -12 + 9i \\ -3ib - 2a = 13 + 9i \\ -2b = 2 - 6i \end{cases} \iff \begin{cases} a = -2 - 3i \\ b = -1 + 3i \end{cases} \Rightarrow P(z) = (z^2 - 3iz - 2)\big(z^2 - (2 + 3i)z - 1 + 3i\big)$.

**c)** Résolvons l'équation : $P(z) = 0 \iff (z^2 - 3iz - 2)\big(z^2 - (2 + 3i)z - 1 + 3i\big) = 0$.

D'après 1.a), $i$ et $2i$ sont les racines du premier facteur (leur somme vaut $3i$ et leur produit $-2$).

Pour le second : $\Delta = (2 + 3i)^2 - 4(-1 + 3i) = 4 - 9 + 12i + 4 - 12i = -1 = i^2$. D'où $z' = \dfrac{2 + 3i - i}{2} = 1 + i$ et $z'' = \dfrac{2 + 3i + i}{2} = 1 + 2i$.

Comme $|i| = 1 < |1 + i| = \sqrt{2} < |2i| = 2 < |1 + 2i| = \sqrt{5}$, les solutions de l'équation donnée sont : $z_1 = i$ ; $z_2 = 1 + i$ ; $z_3 = 2i$ ; $z_4 = 1 + 2i$.

**2. a)** $\displaystyle\sum_{k=1}^{4} p_k = \sum_{k=1}^{4} t|z_k|^2 = 1 \iff t(1 + 2 + 4 + 5) = 1 \iff t = \dfrac{1}{12}$ ; $p_1 = \dfrac{1}{12}|i|^2 = \dfrac{1}{12}$.

**b)** $p_2 = \dfrac{1}{12} \times 2 = \dfrac{1}{6}$ ; $p_3 = \dfrac{1}{12} \times 4 = \dfrac{1}{3}$ ; $p_4 = \dfrac{1}{12} \times 5 = \dfrac{5}{12}$.

**c)** La somme des parties imaginaires des quatre nombres vaut $1 + 1 + 2 + 2 = 6$ ; si la face cachée porte $z_k$, alors $X = 6 - \operatorname{Im}(z_k)$ : $X = 5$ si la face cachée porte $z_1$ ou $z_2$, et $X = 4$ si elle porte $z_3$ ou $z_4$. Donc $X(\Omega) = \{4 ; 5\}$ :

| $x_i$ | $4$ | $5$ |
|---|---|---|
| $P(X = x_i)$ | $\dfrac{9}{12}$ | $\dfrac{3}{12}$ |

($P(X = 4) = p_3 + p_4 = \dfrac{9}{12} = \dfrac{3}{4}$ et $P(X = 5) = p_1 + p_2 = \dfrac{3}{12} = \dfrac{1}{4}$.)
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 189). "
           "Compléments : l'ordre des modules en 1.c) et la justification des deux valeurs de $X$ en 2.c) (le corrigé donne seulement le tableau)."),
   checks=[
    "(lambda P: P(I) == 0 and P(2*I) == 0 and P(1 + I) == 0 and P(1 + 2*I) == 0)(lambda z: expand(z**4 - (2 + 6*I)*z**3 + (-12 + 9*I)*z**2 + (13 + 9*I)*z + 2 - 6*I))",
    "expand((x**2 - 3*I*x - 2)*(x**2 + (-2 - 3*I)*x - 1 + 3*I) - (x**4 - (2 + 6*I)*x**3 + (-12 + 9*I)*x**2 + (13 + 9*I)*x + 2 - 6*I)) == 0",
    "expand((2 + 3*I)**2 - 4*(-1 + 3*I)) == -1",
    "(lambda t: t == Rational(1, 12) and t*2 == Rational(1, 6) and t*4 == Rational(1, 3) and t*5 == Rational(5, 12))(Rational(1, 1 + 2 + 4 + 5))",
    "Rational(4, 12) + Rational(5, 12) == Rational(3, 4) and Rational(1, 12) + Rational(2, 12) == Rational(1, 4) and 6 - 1 == 5 and 6 - 2 == 4",
])

_add("bac-c-2001-sc-math-ex2", "Équations différentielles", r"""
**1.** $(E)$ : $y'' - 4y' + 5y = 0$. L'équation caractéristique associée à $(E)$ est : $r^2 - 4r + 5 = 0$ ; elle admet deux solutions complexes conjuguées $2 + i$ et $2 - i$.

Donc les solutions de $(E)$ sont les fonctions : $x \mapsto e^{2x}(A\cos x + B\sin x)$, $A$ et $B \in \mathbb{R}$.

**2. a)** On a : $g(x) = (ax + b)e^x$ ; $g'(x) = (a + b + ax)e^x$ ; $g''(x) = (2a + b + ax)e^x$.

Comme $g$ est solution de $(E')$, on a : $g''(x) - 4g'(x) + 5g(x) = (-x + 1)e^x \iff$

$(2a + b + ax)e^x - 4(a + b + ax)e^x + 5(ax + b)e^x = (-x + 1)e^x \iff (-2a + 2b + 2ax)e^x = (-x + 1)e^x \iff$

$\begin{cases} 2a = -1 \\ -2a + 2b = 1 \end{cases} \iff a = -\dfrac{1}{2}$ et $b = 0$.

Donc $g(x) = -\dfrac{1}{2}xe^x$.

**b)** $[g(x) + h(x)]'' - 4[g(x) + h(x)]' + 5[g(x) + h(x)] = \big[g''(x) - 4g'(x) + 5g(x)\big] + \big[h''(x) - 4h'(x) + 5h(x)\big] = (-x + 1)e^x + 0 = (-x + 1)e^x$.

D'où $f = g + h$ est une solution de l'équation $(E')$.

**3.** On a : $f(x) = g(x) + h(x)$ avec $h(x) = e^{2x}(A\cos x + B\sin x)$, et $f'(x) = g'(x) + h'(x)$ :

$f'(x) = -\dfrac{1}{2}e^x - \dfrac{1}{2}xe^x + e^{2x}\big[(2A + B)\cos x + (2B - A)\sin x\big]$.

La courbe passe par $A(0 ; 1)$ et la tangente en ce point est parallèle à la droite d'équation $y = -x$ (coefficient directeur $-1$) ; d'après les données et 2.a) on a :

$f(0) = g(0) + h(0) = 0 + A = 1 \Rightarrow A = 1$ ;

$f'(0) = g'(0) + h'(0) = -\dfrac{1}{2} + 2A + B = -1 \Rightarrow B = -\dfrac{1}{2} - 2A = -\dfrac{5}{2}$.

Donc la fonction cherchée est : $f : x \mapsto -\dfrac{1}{2}xe^x + e^{2x}\left(\cos x - \dfrac{5}{2}\sin x\right)$.
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 189). "
           "Erreurs du corrigé corrigées en 3) : il écrit $f(0) = A = 0$ alors que la courbe passe par $A(0 ; 1)$, donc $A = 1$ ; "
           "et son expression de $f'$ porte un facteur $2$ en trop devant $e^{2x}[\\dots]$, d'où $f'(0) = -\\frac12 + 2(2A + B)$ et $B = -\\frac14$ : "
           "avec $h'(0) = 2A + B$ on obtient $B = -\\frac52$ et $f(x) = -\\frac12 xe^x + e^{2x}(\\cos x - \\frac52\\sin x)$ (le corrigé donnait $-\\frac12 xe^x - \\frac14 e^{2x}\\sin x$, qui ne passe pas par $A$)."),
   checks=[
    "expand((2 + I)**2 - 4*(2 + I) + 5) == 0 and expand((2 - I)**2 - 4*(2 - I) + 5) == 0",
    "same(diff(exp(2*x)*(3*cos(x) - 7*sin(x)), x, 2) - 4*diff(exp(2*x)*(3*cos(x) - 7*sin(x)), x) + 5*exp(2*x)*(3*cos(x) - 7*sin(x)), 0)",
    "(lambda g: same(diff(g, x, 2) - 4*diff(g, x) + 5*g, (-x + 1)*exp(x)))(-x*exp(x)/2)",
    "same(diff(exp(2*x)*(3*cos(x) - 7*sin(x)), x), exp(2*x)*((2*3 - 7)*cos(x) + (2*(-7) - 3)*sin(x)))",
    "(lambda f: same(diff(f, x, 2) - 4*diff(f, x) + 5*f, (-x + 1)*exp(x)) and f.subs(x, 0) == 1 and diff(f, x).subs(x, 0) == -1)(-x*exp(x)/2 + exp(2*x)*(cos(x) - Rational(5, 2)*sin(x)))",
])

_add("bac-c-2001-sc-math-ex3", IN, r"""
**1.** $f_1(x) = xe^{1-x}$ ; $D_{f_1} = \mathbb{R}$.

- Limites aux bornes : $\lim\limits_{x \to -\infty} f_1(x) = -\infty$ ; $\lim\limits_{x \to +\infty} f_1(x) = \lim\limits_{x \to +\infty} e \cdot \dfrac{x}{e^x} = 0$.
- Dérivée : $f_1'(x) = e^{1-x}(1 - x)$.
- Tableau de variations :

| $x$ | $-\infty$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f_1'(x)$ | | $+$ | $0$ | $-$ | |
| $f_1(x)$ | $-\infty$ | $\nearrow$ | $1$ | $\searrow$ | $0$ |

**2. a)** Pour tout $n$ non nul, $U_n = \displaystyle\int_0^1 f_n(x)\,dx$. On pose $\begin{cases} u(x) = x^n \Rightarrow u'(x) = nx^{n-1} \\ v'(x) = e^{1-x} \Rightarrow v(x) = -e^{1-x} \end{cases} \Rightarrow$

$U_n = -\big[x^ne^{1-x}\big]_0^1 + n\displaystyle\int_0^1 x^{n-1}e^{1-x}\,dx$, soit pour $n \geq 2$ : $U_n = -1 + nU_{n-1}$.

Pour $n = 1$ on a : $U_1 = \displaystyle\int_0^1 xe^{1-x}\,dx = \big[-xe^{1-x}\big]_0^1 + \int_0^1 e^{1-x}\,dx = \big[-(1 + x)e^{1-x}\big]_0^1 = -2 + e$.

**b)** On a pour tout $n$ de $\mathbb{N}^*$ et tout $x$ de $[0 ; 1]$ : $0 \leq 1 - x \leq 1$, donc $1 \leq e^{1-x} \leq e$, d'où $x^n \leq x^ne^{1-x} \leq ex^n$ ; d'où :

$\displaystyle\int_0^1 x^n\,dx \leq \int_0^1 x^ne^{1-x}\,dx \leq \int_0^1 ex^n\,dx \Rightarrow \dfrac{1}{n + 1} \leq U_n \leq \dfrac{e}{n + 1}$.

**c)** D'après la relation trouvée en 2.a) (écrite au rang $n + 1$) : $U_{n+1} = (n + 1)U_n - 1$.

**3. a)** $\forall n \in \mathbb{N}^*$, $V_{n+1} = (n + 1)!\,e - U_{n+1} = (n + 1)!\,e - (n + 1)U_n + 1$ ; d'où

$V_{n+1} = (n + 1)\big[n!\,e - U_n\big] + 1 = (n + 1)V_n + 1$.

**b)** On constate que :

- $V_1 = e - U_1 = e - (-2 + e) = 2$, qui est de $\mathbb{N}$ ;
- on suppose que $V_n \in \mathbb{N}$ ;
- on démontre que $V_{n+1} \in \mathbb{N}$ : or $V_{n+1} = (n + 1)V_n + 1$ ; d'après l'hypothèse de récurrence $V_n \in \mathbb{N}$, et par conséquent $V_{n+1}$ est la somme de deux entiers naturels,

ce qui prouve que $V_n \in \mathbb{N}$ pour tout $n \in \mathbb{N}^*$.

**c)** Nous savons que pour $n \geq 2$ : $0 < \dfrac{1}{n + 1} \leq U_n \leq \dfrac{e}{n + 1} \leq \dfrac{e}{3} < 1$ ; donc $U_n \notin \mathbb{N}$. Or $V_n \in \mathbb{N}$ ; on en déduit que : $n!\,e = U_n + V_n \notin \mathbb{N}$.

**4. a)** $n \geq q \Rightarrow n!$ est un multiple de $q$ : soit $n! = dq$ avec $d \in \mathbb{N}^*$ ; d'où $\dfrac{n!\,p}{q} = \dfrac{dqp}{q} = dp \in \mathbb{N}$.

**b)** Supposons que $e$ est un rationnel : $e = \dfrac{p}{q}$ avec $p \in \mathbb{N}^*$ et $q \in \mathbb{N}^*$.

Soit $n \geq q$ et $n \geq 2$ ; alors d'après 4.a) $\dfrac{n!\,p}{q} \in \mathbb{N}$, c'est-à-dire $n!\,e \in \mathbb{N}$.

Ce qui est en contradiction avec le résultat de 3.c). Donc $e$ n'est pas rationnel.
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 189-190). "
           "Corrections : en 3.c) le corrigé écrit « $\\frac13 \\leq U_n \\leq \\frac e3$ » pour $n \\geq 2$ : seule la majoration $U_n \\leq \\frac e3 < 1$ est vraie (avec $U_n > 0$) ; "
           "en 4.b) il faut prendre $n \\geq q$ et $n \\geq 2$ pour appliquer 3.c) ; coquilles d'exposant ($e^{x-1}$ pour $e^{1-x}$) et notation $f_0$ pour $f_1$ corrigées. "
           "Complément : la limite en $+\\infty$ justifiée."),
   checks=[
    "same(diff(x*exp(1 - x), x), (1 - x)*exp(1 - x)) and lim(x*exp(1 - x), oo, 0) and lim(x*exp(1 - x), -oo, -oo)",
    "integ(x*exp(1 - x), 0, 1, E - 2)",
    "(lambda U: all(U(n + 1) == expand((n + 1)*U(n) - 1) for n in range(1, 6)) and all(Rational(1, n + 1) <= U(n) <= E/(n + 1) for n in range(1, 8)))(lambda n: expand(integrate(x**n*exp(1 - x), (x, 0, 1))))",
    "(lambda U: all(simplify(factorial(n)*E - U(n)).is_Integer for n in range(1, 8)) and simplify(E - U(1)) == 2)(lambda n: expand(integrate(x**n*exp(1 - x), (x, 0, 1))))",
    "N(E/3) < 1 and factorial(7)*Rational(5, 3) == 8400",
])

_add("bac-c-2001-sc-math-ex4", SIM, r"""
**Partie A**

**1. a)** Figure illustrant les données et répondant à certaines questions : le triangle $ABB'$, les carrés $ABCD$ et $AB'C'D'$ de centres $O$ et $O'$, les points $P$, $Q$, $I$, $H$, $K$ et le cercle passant par $O$, $P$, $O'$, $Q$ (figure du corrigé non reproduite).

**b)** On considère la rotation $r\left(A ; \dfrac{\pi}{2}\right)$ : $r(D) = B$ et $r(B') = D'$. Donc $r(\overrightarrow{DB'}) = \overrightarrow{BD'}$, d'où $DB' = BD'$ et $(\overrightarrow{DB'} ; \overrightarrow{BD'}) = \dfrac{\pi}{2}\ [2\pi]$ ; d'où $B'D = BD'$ et $(B'D) \perp (BD')$.

En appliquant plusieurs fois le théorème de la droite des milieux dans les triangles $DBB'$, $DB'D'$, $BB'D'$ et $DBD'$ : $\overrightarrow{OP} = \overrightarrow{QO'} = \dfrac{1}{2}\overrightarrow{DB'}$ et $\overrightarrow{PO'} = \overrightarrow{OQ} = \dfrac{1}{2}\overrightarrow{BD'}$ ; et en tenant compte de la relation $DB' = BD'$ et $(\overrightarrow{DB'} ; \overrightarrow{BD'}) = \dfrac{\pi}{2}$, on en déduit que $OPO'Q$ est un carré.

**2. a)** Les deux triangles $BAD$ et $BID$ sont rectangles (en $A$ et en $I$), d'hypoténuse commune $[BD]$ ; on en déduit que le cercle de diamètre $[BD]$ passe par $A$ et $I$, donc $OA = OI$. De même $O'A = O'I$ (triangles $B'AD'$ et $B'ID'$).

On en déduit donc que $O$ et $O'$ appartiennent à la médiatrice de $[AI]$, d'où $A$ et $I$ sont symétriques par rapport à $(OO')$.

**b)** Soit $S_{(OO')}$ la symétrie axiale d'axe $(OO')$ ; d'après 1.b) et 2.a) : $S_{(OO')}(A) = I$ et $S_{(OO')}(Q) = P$ ($(OO')$ est une diagonale du carré $OPO'Q$). $S_{(OO')}$ étant une isométrie, on en déduit que : $AQ = IP$ et $AP = IQ$.

D'autre part, on sait que les triangles $BIB'$ et $DID'$ sont rectangles en $I$ ; on en déduit (médiane relative à l'hypoténuse) que : $IP = \dfrac{BB'}{2}$ et $IQ = \dfrac{DD'}{2}$ ; d'où $AQ = IP = \dfrac{BB'}{2}$ et $AP = IQ = \dfrac{DD'}{2}$.

**3. a)** $\overrightarrow{AQ} \cdot \overrightarrow{BB'} = \dfrac{1}{2}(\overrightarrow{AD} + \overrightarrow{AD'}) \cdot (\overrightarrow{BA} - \overrightarrow{B'A}) = \dfrac{1}{2}\big(\underbrace{\overrightarrow{AD} \cdot \overrightarrow{BA}}_{0} - \overrightarrow{AD} \cdot \overrightarrow{B'A} + \overrightarrow{AD'} \cdot \overrightarrow{BA} - \underbrace{\overrightarrow{AD'} \cdot \overrightarrow{B'A}}_{0}\big) = \dfrac{1}{2}\big(\overrightarrow{AD'} \cdot \overrightarrow{BA} - \overrightarrow{AD} \cdot \overrightarrow{B'A}\big)$.

Et comme la rotation $r\left(A ; \dfrac{\pi}{2}\right)$ transforme $A$ en $A$, $D$ en $B$ et $B'$ en $D'$ et qu'elle conserve le produit scalaire : $\overrightarrow{AD'} \cdot \overrightarrow{AB} = \overrightarrow{AD} \cdot \overrightarrow{AB'}$ ; donc $\dfrac{1}{2}\big(\overrightarrow{AD'} \cdot \overrightarrow{BA} - \overrightarrow{AD} \cdot \overrightarrow{B'A}\big) = 0$ ; d'où $\overrightarrow{AQ} \cdot \overrightarrow{BB'} = 0$.

De la même façon on démontre que $\overrightarrow{AP} \cdot \overrightarrow{DD'} = 0$. On en déduit que les droites $(AQ)$ et $(AP)$ sont respectivement des hauteurs dans les triangles $ABB'$ et $ADD'$.

**b)** $O$, $O'$, $P$ et $Q$ sont évidemment des points du cercle circonscrit au carré $OPO'Q$, qui est le cercle de diamètre $[PQ]$.

Les triangles $PHQ$ et $PKQ$ sont rectangles respectivement en $H$ ($H \in (BB')$, $P \in (BB')$, $Q \in (AQ)$ et $(AQ) \perp (BB')$) et en $K$ ; ils ont pour cercle circonscrit le cercle de diamètre $[PQ]$, c'est-à-dire le cercle circonscrit au carré $OPO'Q$. On en déduit que $O$, $O'$, $P$, $Q$, $H$ et $K$ sont cocycliques.

**Partie B**

**1. a)** Figure illustrant les données et répondant à certaines questions (figure du corrigé non reproduite). D'après A.2.a), $A$ et $I$ appartiennent aux deux cercles $\Gamma$ (de centre $O$) et $\Gamma'$ (de centre $O'$), qui sont distincts : $\Gamma \cap \Gamma' = \{A ; I\}$.

**b)** $s$ est une similitude directe de centre $I$ transformant $O$ (centre du cercle $\Gamma$) en $O'$ (centre du cercle $\Gamma'$). Comme $I$ est un point invariant commun aux deux cercles $\Gamma$ et $\Gamma'$, alors $s(\Gamma) = \Gamma'$ (le cercle de centre $s(O) = O'$ passant par $s(I) = I$).

D'autre part, $s$ conserve les angles orientés, donc : $(\overrightarrow{IO} ; \overrightarrow{IA}) = (\overrightarrow{IO'} ; \overrightarrow{IA_1})\ [2\pi]$. Il suffit alors de tracer la demi-droite d'origine $I$ faisant avec $[IO')$ un angle orienté égal à $(\overrightarrow{IO} ; \overrightarrow{IA})$ ; l'intersection de cette demi-droite avec $\Gamma'$ (autre que $I$) est le point $A_1$ cherché.

**2. a)** Soit $M \in \Gamma \setminus \{A ; I\}$. On a : $\begin{cases} s(I) = I \\ s(O) = O' \\ s(M) = M_1 \end{cases} \Rightarrow (\overrightarrow{OI} ; \overrightarrow{OM}) = (\overrightarrow{O'I} ; \overrightarrow{O'M_1})\ [2\pi]$.

D'autre part, d'après le théorème de l'angle inscrit (dans $\Gamma$ puis dans $\Gamma'$) :

$(\overrightarrow{AM} ; \overrightarrow{AM_1}) = (\overrightarrow{AM} ; \overrightarrow{AI}) + (\overrightarrow{AI} ; \overrightarrow{AM_1}) = \dfrac{1}{2}(\overrightarrow{OM} ; \overrightarrow{OI}) + \dfrac{1}{2}(\overrightarrow{O'I} ; \overrightarrow{O'M_1}) = 0\ [\pi]$.

Donc $A$, $M$ et $M_1$ sont alignés.

**b)** On en déduit que $M_1$ est le point d'intersection de la droite $(AM)$ avec $\Gamma'$, autre que $A$.

**3. a)** On utilise ce procédé pour construire les points $B_1$, $C_1$, $D_1$, images respectives de $B$, $C$, $D$ : $B_1$ est le second point d'intersection de $(AB)$ avec $\Gamma'$, etc. Deuxième méthode de construction de $A_1$ : $A_1B_1C_1D_1$ étant un carré de centre $O'$ (question b), $A_1$ est le symétrique de $C_1$ par rapport à $O'$ ; c'est aussi le second point d'intersection avec $\Gamma'$ de la tangente en $A$ au cercle $\Gamma$ (position limite de la droite $(AM)$ quand $M$ tend vers $A$).

**b)** Comme la similitude $s$ conserve les angles, les rapports de longueurs et les milieux, les points $A_1$, $B_1$, $C_1$, $D_1$ constituent les sommets d'un carré (image du carré $ABCD$ par $s$) inscrit dans le cercle $\Gamma' = s(\Gamma)$. Son centre est évidemment $s(O) = O'$.

**4.** La rotation $r\left(O' ; \dfrac{\pi}{2}\right)$ transforme $A_1$ en $D_1$, $B_1$ en $A_1$, $C_1$ en $B_1$, $D_1$ en $C_1$ ; en plus $r$ : $A \mapsto B'$, $B' \mapsto C'$, $C' \mapsto D'$, $D' \mapsto A$.

D'autre part, $r$ conserve l'intersection, donc : $r(E) = r\big([AB'] \cap [A_1B_1]\big) = [B'C'] \cap [D_1A_1] = F$ ; de même $r(F) = G$, $r(G) = J$ et $r(J) = E$.

Donc $O'E = O'F = O'G = O'J$ et $(\overrightarrow{O'E} ; \overrightarrow{O'F}) = (\overrightarrow{O'F} ; \overrightarrow{O'G}) = (\overrightarrow{O'G} ; \overrightarrow{O'J}) = (\overrightarrow{O'J} ; \overrightarrow{O'E}) = \dfrac{\pi}{2}$ : $EFGJ$ est un carré de centre $O'$.

**Partie C**

$\alpha$ est l'angle de la similitude directe $s$ ; $\beta = (\overrightarrow{B_1A_1} ; \overrightarrow{AB'})\ [2\pi]$.

**1. a)** D'après les propriétés de la configuration ($A$ et $I$ symétriques par rapport à $(OO')$, et la symétrie inverse les angles orientés) on a :

$\alpha = (\overrightarrow{IO} ; \overrightarrow{IO'}) = -(\overrightarrow{AO} ; \overrightarrow{AO'}) = -\big[(\overrightarrow{AO} ; \overrightarrow{AB}) + (\overrightarrow{AB} ; \overrightarrow{AB'}) + (\overrightarrow{AB'} ; \overrightarrow{AO'})\big]\ [2\pi]$

$\Rightarrow \alpha = -\left(\dfrac{\pi}{4} + \theta + \dfrac{\pi}{4}\right) \Rightarrow \alpha = -\theta - \dfrac{\pi}{2}\ [2\pi]$ $\quad (1)$.

D'autre part : $\alpha = (\overrightarrow{AB} ; \overrightarrow{A_1B_1}) = (\overrightarrow{AB} ; \overrightarrow{AB'}) + (\overrightarrow{AB'} ; \overrightarrow{A_1B_1})\ [2\pi]$

$\Rightarrow \alpha = \theta - (\overrightarrow{A_1B_1} ; \overrightarrow{AB'}) = \theta - (\overrightarrow{B_1A_1} ; \overrightarrow{AB'}) + \pi\ [2\pi]$, soit $\alpha = \theta - \beta + \pi\ [2\pi]$ $\quad (2)$.

**b)** Soustrayons $(1)$ de $(2)$ : $0 = 2\theta - \beta + \dfrac{3\pi}{2}\ [2\pi]$ ; il vient $\beta = 2\theta - \dfrac{\pi}{2}\ [2\pi]$ $\quad (3)$.

**2. a)** Les triangles $O'JE$, $EJA$ et $EJB_1$ sont rectangles (en $O'$, en $A$ et en $B_1$) et de même hypoténuse $[JE]$ ; donc les points $O'$, $J$, $A$, $E$, $B_1$ sont cocycliques, d'où (angles inscrits) :

$(\overrightarrow{O'B_1} ; \overrightarrow{O'A}) = (\overrightarrow{EB_1} ; \overrightarrow{EA}) = (\overrightarrow{A_1B_1} ; \overrightarrow{B'A}) = (\overrightarrow{B_1A_1} ; \overrightarrow{AB'}) = \beta\ [2\pi]$.

**b)** Les deux carrés $AB'C'D'$ et $A_1B_1C_1D_1$ sont inscrits dans le même cercle $\Gamma'$ de centre $O'$ ; l'octogone formé par leurs sommets est régulier si et seulement si chaque sommet de l'un est au milieu d'un arc joignant deux sommets consécutifs de l'autre, c'est-à-dire $(\overrightarrow{O'B_1} ; \overrightarrow{O'A}) = \dfrac{\pi}{4}\ \left[\dfrac{\pi}{2}\right]$. Comme $\theta \in \left]0 ; \dfrac{\pi}{2}\right[$, $\beta = 2\theta - \dfrac{\pi}{2} \in \left]-\dfrac{\pi}{2} ; \dfrac{\pi}{2}\right[$ ; l'octogone est donc régulier dans le cas où $\beta = -\dfrac{\pi}{4}$ ou $\beta = \dfrac{\pi}{4}$.

**c)** $\beta = -\dfrac{\pi}{4} \Rightarrow 2\theta - \dfrac{\pi}{2} = -\dfrac{\pi}{4}\ [2\pi] \Rightarrow 2\theta = \dfrac{\pi}{4}\ [2\pi] \iff \theta = \dfrac{\pi}{8}\ [\pi]$, soit $\theta = \dfrac{\pi}{8}$ ou $\theta = \dfrac{9\pi}{8}$ ; or $\theta$ est un angle aigu, donc $\theta = \dfrac{\pi}{8}$.

$\beta = \dfrac{\pi}{4} \Rightarrow 2\theta = \dfrac{3\pi}{4}\ [2\pi] \iff \theta = \dfrac{3\pi}{8}\ [\pi]$ ; $\theta$ étant aigu, $\theta = \dfrac{3\pi}{8}$.

Les valeurs de $\theta$ qui font de l'octogone précédent un octogone régulier sont donc $\theta = \dfrac{\pi}{8}$ et $\theta = \dfrac{3\pi}{8}$.

**3.** Notons $\mathscr{A}$ l'aire demandée. Le carré $AB'C'D'$ est formé du carré $EFGJ$ et de quatre triangles rectangles isométriques à $AEJ$ (images par $r$), avec $AJ = EB'$ ($r(J) = E$ et $r(A) = B'$) :

$\mathscr{A}(AB'C'D') = (AB')^2 = a^2 = 4\,\mathscr{A}(AEJ) + \mathscr{A}(EFGJ) = 4 \times \dfrac{1}{2} \times AE \times EB' + \mathscr{A}(EFGJ) \iff \mathscr{A}(EFGJ) = a^2 - 2 \times AE \times EB'$.

L'angle $\widehat{AEJ}$ mesure $\theta$ : en effet, les points $A$, $E$, $J$, $B_1$ étant cocycliques (2.a), $(\overrightarrow{EA} ; \overrightarrow{EJ}) = (\overrightarrow{B_1A} ; \overrightarrow{B_1J})\ [\pi]$ ; or $B_1 \in (AB)$ (B.2.a) avec $M = B$) et $(B_1J) = (B_1C_1) = s\big((BC)\big)$, d'où $(\overrightarrow{B_1A} ; \overrightarrow{B_1J}) = (\overrightarrow{AB} ; \overrightarrow{BC}) + \alpha = -\dfrac{\pi}{2} - \theta - \dfrac{\pi}{2} = -\theta\ [\pi]$.

Le triangle $AEJ$ étant rectangle en $A$ : $AE = EJ\cos\theta$ et $EB' = AJ = EJ\sin\theta$, d'où

$\mathscr{A}(EFGJ) = a^2 - 2\,EJ\cos\theta \times EJ\sin\theta = a^2 - (EJ)^2 \times 2\sin\theta\cos\theta = a^2 - (EJ)^2\sin 2\theta = a^2 - (EJ)^2 \times \dfrac{\sqrt{2}}{2}$

(car $\sin 2\theta = \sin\dfrac{\pi}{4} = \sin\dfrac{3\pi}{4} = \dfrac{\sqrt{2}}{2}$). Or $\mathscr{A}(EFGJ) = (EJ)^2$, d'où $\left(1 + \dfrac{\sqrt{2}}{2}\right)(EJ)^2 = a^2 \iff (EJ)^2 = \dfrac{2a^2}{2 + \sqrt{2}}$.

Soit $\mathscr{A}(EFGJ) = \dfrac{2a^2}{2 + \sqrt{2}} = (2 - \sqrt{2})\,a^2$.
""", note=("Transcrit du corrigé officiel IPN (recueil 2012-2013, p. 190-192). "
           "Erreurs du corrigé corrigées : en B.3.b) le carré $A_1B_1C_1D_1$ est inscrit dans $\\Gamma'$ (et non $\\Gamma$) ; en B.4) $EFGJ$ est un carré de centre $O'$ (et non $O$) ; "
           "en C.2.c) le corrigé écrit « $\\theta = \\frac{\\pi}{3}$ est la solution retenue » après avoir trouvé $\\frac{\\pi}{8}$, et il oublie le cas $\\beta = \\frac{\\pi}{4}$, qui donne aussi un octogone régulier pour $\\theta = \\frac{3\\pi}{8}$ (vérifié numériquement ; l'aire du carré $EFGJ$ est la même). "
           "Compléments : la justification des égalités de vecteurs en A.1.b), l'intersection $\\Gamma \\cap \\Gamma'$ en B.1.a), la deuxième construction de $A_1$ en B.3.a) (phrase incomplète dans le corrigé), la justification de $\\widehat{AEJ} = \\theta$ en C.3 (admise dans le corrigé). "
           "Contrôlé avec $A = 0$, $B = 5$, $B' = 7e^{i\\theta}$, $D = -5i$, $D' = iB'$ pour $\\theta = 50°$, $\\frac{\\pi}{8}$ et $\\frac{3\\pi}{8}$."),
   checks=[
    "(lambda Bp: (lambda D, Dp: (lambda O, Op, P, Q: close(P - O, Op - Q) and close(Abs(P - O), Abs(Q - O)) and close(re((P - O)*conjugate(Q - O)), 0) and close(Abs(Q), Abs(Bp - 5)/2) and close(re(Q*conjugate(Bp - 5)), 0) and close(re(P*conjugate(Dp - D)), 0))((5 + D)/2, (Bp + Dp)/2, (5 + Bp)/2, (D + Dp)/2))(-5*I, I*Bp))(7*exp(I*N(5*pi/18, 30)))",
    "(lambda Bp: (lambda D, Dp: (lambda t: (lambda Ip: (lambda O, Op: close(Abs(Ip - O), Abs(O)) and close(Abs(Ip - Op), Abs(Op)) and close(re((5 - Ip)*conjugate(D - Ip)), 0))((5 + D)/2, (Bp + Dp)/2))(Bp + t*(D - Bp)))(im(conjugate(5 - Bp)*(Dp - 5))/im(conjugate(D - Bp)*(Dp - 5))))(-5*I, I*Bp))(7*exp(I*N(5*pi/18, 30)))",
    "(lambda th: (lambda Bp: (lambda D, Dp: (lambda t: (lambda Ip: (lambda O, Op: (lambda k: close(arg(k), -th - pi/2) and close(Abs(Ip + k*(0 - Ip) - Op), Abs(Op)) and close(re((Ip + k*(0 - Ip))*conjugate(O)), 0) and close(im(conjugate(Ip + k*(5 - Ip))*5), 0))((Op - Ip)/(O - Ip)))((5 + D)/2, (Bp + Dp)/2))(Bp + t*(D - Bp)))(im(conjugate(5 - Bp)*(Dp - 5))/im(conjugate(D - Bp)*(Dp - 5))))(-5*I, I*Bp))(7*exp(I*th)))(N(5*pi/18, 30))",
    "(lambda th: (lambda Bp: (lambda D, Dp: (lambda t: (lambda Ip: (lambda O, Op: (lambda k: (lambda A1, B1: close(arg(Bp/(A1 - B1)), 2*th - pi/2) and close(arg((0 - Op)/(B1 - Op)), 2*th - pi/2))(Ip + k*(0 - Ip), Ip + k*(5 - Ip)))((Op - Ip)/(O - Ip)))((5 + D)/2, (Bp + Dp)/2))(Bp + t*(D - Bp)))(im(conjugate(5 - Bp)*(Dp - 5))/im(conjugate(D - Bp)*(Dp - 5))))(-5*I, I*Bp))(7*exp(I*th)))(N(5*pi/18, 30))",
    "(lambda th: (lambda Bp: (lambda D, Dp: (lambda t: (lambda Ip: (lambda O, Op: (lambda k: (lambda A1, B1: (lambda u: close(2*Abs(u*Bp - Op)**2, 49*(2 - sqrt(2))))(im(conjugate(A1)*(B1 - A1))/im(conjugate(Bp)*(B1 - A1))))(Ip + k*(0 - Ip), Ip + k*(5 - Ip)))((Op - Ip)/(O - Ip)))((5 + D)/2, (Bp + Dp)/2))(Bp + t*(D - Bp)))(im(conjugate(5 - Bp)*(Dp - 5))/im(conjugate(D - Bp)*(Dp - 5))))(-5*I, I*Bp))(7*exp(I*th)))(N(pi/8, 30))",
    "(lambda th: (lambda Bp: (lambda D, Dp: (lambda t: (lambda Ip: (lambda O, Op: (lambda k: (lambda A1, B1: (lambda u: close(2*Abs(u*Bp - Op)**2, 49*(2 - sqrt(2))))(im(conjugate(A1)*(B1 - A1))/im(conjugate(Bp)*(B1 - A1))))(Ip + k*(0 - Ip), Ip + k*(5 - Ip)))((Op - Ip)/(O - Ip)))((5 + D)/2, (Bp + Dp)/2))(Bp + t*(D - Bp)))(im(conjugate(5 - Bp)*(Dp - 5))/im(conjugate(D - Bp)*(Dp - 5))))(-5*I, I*Bp))(7*exp(I*th)))(N(3*pi/8, 30))",
    "close(2/(2 + sqrt(2)), 2 - sqrt(2)) and close(sin(pi/4), sin(3*pi/4))",
])
