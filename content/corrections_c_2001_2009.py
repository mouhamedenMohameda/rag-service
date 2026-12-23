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
