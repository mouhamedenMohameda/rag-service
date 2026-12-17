"""Corrections — maths série C, session complémentaire 2014 (exercices 1, 2, 3 et 5).

Rédigées d'après le corrigé du recueil d'annales C, puis contrôlées par calcul formel.
"""
from enonces_c_2014_sc import ENONCES as _E

CORRECTIONS: dict[str, dict] = {}
CHECKS: dict[str, list[str]] = {}


def _add(eid, correction, note="", checks=None):
    CORRECTIONS[eid] = {"enonce": _E[eid]["enonce"], "correction": correction.strip() + "\n", "note": note}
    CHECKS[eid] = list(checks or [])


_add("bac-c-2014-sc-math-ex1", r"""
**1. a)** $11 \times (-4) + 9 \times 7 = -44 + 63 = 19$ : $(-4 ; 7)$ est solution de $(E)$.

**b)** Soit $(x, y)$ une solution. En soustrayant : $11(x + 4) + 9(y - 7) = 0$, donc $11(x + 4) = 9(7 - y)$. Comme $11$ et $9$ sont premiers entre eux, d'après le théorème de Gauss, $9$ divise $x + 4$ : $x + 4 = 9k$ avec $k \in \mathbb{Z}$. Alors $11 \times 9k = 9(7 - y)$ donne $y = 7 - 11k$. Réciproquement ces couples conviennent. 
$$\mathcal{S} = \{(-4 + 9k\ ;\ 7 - 11k),\ k \in \mathbb{Z}\}.$$

**2. a)** Pour qu'on ait une loi de probabilité, il faut $p_1, p_2, p_3 \in [0 ; 1]$ et $p_1 + p_2 + p_3 = 1$. Or $p_1 + p_2 + p_3 = \dfrac{11x + 9y - 10}{9}$, qui vaut $\dfrac{19 - 10}{9} = 1$ si $(x, y)$ est solution de $(E)$. On cherche donc les solutions de $(E)$ telles que chaque $p_i$ soit dans $[0 ; 1]$.

D'abord $0 \leq p_1 \leq 1 \iff 4 \leq x \leq 13$. Avec $x = -4 + 9k$ : $8 \leq 9k \leq 17$, donc $k = 1$ (car $k$ entier). On obtient $x = 5$ et $y = -4$. Vérifions : $p_1 = \dfrac{1}{9}$, $p_2 = \dfrac{10 + 4 - 8}{9} = \dfrac{6}{9} = \dfrac{2}{3}$, $p_3 = \dfrac{40 - 40 + 2}{9} = \dfrac{2}{9}$ : tous dans $[0 ; 1]$, de somme $1$. Le couple est **$(x, y) = (5, -4)$**, et il est unique.

**b)** $E(X) = -4 \times \dfrac{1}{9} + 7 \times \dfrac{6}{9} + 8 \times \dfrac{2}{9} = \dfrac{-4 + 42 + 16}{9} = \dfrac{54}{9} = 6$.

**c)** $E(X^2) = 16 \times \dfrac{1}{9} + 49 \times \dfrac{6}{9} + 64 \times \dfrac{2}{9} = \dfrac{16 + 294 + 128}{9} = \dfrac{438}{9}$, donc $V(X) = \dfrac{438}{9} - 36 = \dfrac{114}{9} = \dfrac{38}{3}$.
""", note="La question 2.bis (série TMGM) n'est pas traitée.", checks=[
    "close(11*(-4) + 9*7, 19)",
    "all(close(11*(-4 + 9*k) + 9*(7 - 11*k), 19) for k in range(-3, 4))",
    "close(Rational(1, 9) + Rational(6, 9) + Rational(2, 9), 1)",
    "close(Rational(5 - 4, 9) - Rational(1, 9), 0) and close(Rational(2*5 + 4 - 8, 9), Rational(2, 3)) and close(Rational(40 - 40 + 2, 9), Rational(2, 9))",
    "close(-4*Rational(1, 9) + 7*Rational(6, 9) + 8*Rational(2, 9), 6)",
    "close(16*Rational(1, 9) + 49*Rational(6, 9) + 64*Rational(2, 9) - 36, Rational(38, 3))",
])

_add("bac-c-2014-sc-math-ex2", r"""
**1. a)** $(2i)^2 = -4$ et $(2i)^3 = -8i$, donc $P(2i) = -8i + (2 - 2i)(-4) + (-2 - 8i)(2i) - 8 + 4i = -8i - 8 + 8i - 4i + 16 - 8 + 4i = 0$.

**b)** On écrit $P(z) = (z - 2i)(z^2 + az + b)$. En identifiant : $a - 2i = 2 - 2i$ donc $a = 2$ ; $b - 2ia = -2 - 8i$ donc $b = -2 - 4i$ (et $-2ib = -2i(-2 - 4i) = -8 + 4i$ redonne bien le terme constant). Ainsi $P(z) = (z - 2i)(z^2 + 2z - 2 - 4i)$.

Pour $z^2 + 2z - 2 - 4i = 0$ : $\Delta = 4 + 4(2 + 4i) = 12 + 16i = (4 + 2i)^2$, donc $z = \dfrac{-2 \pm (4 + 2i)}{2}$, soit $z = 1 + i$ ou $z = -3 - i$. 
$$\mathcal{S} = \{2i\ ;\ 1 + i\ ;\ -3 - i\}.$$

**2. a)** $z' = az + b$ avec $a = \dfrac{i}{3} \neq 1$ : $f$ est une similitude directe. Son rapport est $|a| = \dfrac{1}{3}$ et un angle est $\arg a = \dfrac{\pi}{2}$. Le centre $A$ d'affixe $z_A$ vérifie $z_A = \dfrac{b}{1 - a} = \dfrac{\frac{2}{3} + 2i}{1 - \frac{i}{3}} = \dfrac{2 + 6i}{3 - i} = \dfrac{(2 + 6i)(3 + i)}{10} = 2i$. Donc **$A(2i)$**.

**b)** $B$ a pour affixe $-3 - i$, donc $z_C = \dfrac{i}{3}(-3 - i) + \dfrac{2}{3} + 2i = -i + \dfrac{1}{3} + \dfrac{2}{3} + 2i = 1 + i$. **$C(1 + i)$**, c'est-à-dire $C(1 ; 1)$. Comme $C = f(B)$ et que $A$ est le centre : $\dfrac{z_C - z_A}{z_B - z_A} = \dfrac{1 - i}{-3 - 3i} = \dfrac{i}{3}$ (c'est $a$). Le rapport est un imaginaire pur : $(AB) \perp (AC)$, avec $AC = \dfrac{1}{3}AB$. Le triangle $ABC$ est **rectangle en $A$**.

**c)** $z_G = \dfrac{-4z_A + z_B + 6z_C}{-4 + 1 + 6} = \dfrac{-8i - 3 - i + 6 + 6i}{3} = \dfrac{3 - 3i}{3} = 1 - i$ : **$G(1 ; -1)$**. Le triangle $ABC$ est rectangle en $A$ : il est inscrit dans le cercle de diamètre $[BC]$, de centre $\Omega$ milieu de $[BC]$, d'affixe $\dfrac{-3 - i + 1 + i}{2} = -1$, et de rayon $\dfrac{BC}{2} = \dfrac{|4 + 2i|}{2} = \sqrt{5}$. Or $\Omega G = |1 - i - (-1)| = |2 - i| = \sqrt{5}$ : $G$ est sur ce cercle, donc **$A$, $B$, $C$, $G$ sont cocycliques**.

**3. a)** La somme des coefficients vaut $-4 + 1 + 6 = 3 \neq 0$, donc pour tout $M$ : $-4MA^2 + MB^2 + 6MC^2 = 3MG^2 + \left(-4GA^2 + GB^2 + 6GC^2\right)$. Or $GA^2 = |1 - i - 2i|^2 = |1 - 3i|^2 = 10$, $GB^2 = |1 - i + 3 + i|^2 = 16$, $GC^2 = |-2i|^2 = 4$ : $-40 + 16 + 24 = 0$. Ainsi $M \in \Gamma_1 \iff 3MG^2 = 30 \iff MG^2 = 10$ : **$\Gamma_1$ est le cercle de centre $G$ et de rayon $\sqrt{10}$**.

**b)** Avec $M(x ; y)$, $B(-3 ; -1)$ et $C(1 ; 1)$ : $MB^2 - MC^2 = (x + 3)^2 + (y + 1)^2 - (x - 1)^2 - (y - 1)^2 = 8x + 4y + 8$. Donc $M \in \Gamma_2 \iff 8x + 4y + 8 = 16 \iff 2x + y - 2 = 0$ : **$\Gamma_2$ est la droite d'équation $2x + y = 2$**, perpendiculaire à $(BC)$ (vecteur directeur de $(BC)$ : $(4 ; 2)$) ; elle passe par $A(0 ; 2)$.
""", checks=[
    "close(P := (2*I)**3 + (2 - 2*I)*(2*I)**2 + (-2 - 8*I)*(2*I) - 8 + 4*I, 0)",
    "all(close(w**3 + (2 - 2*I)*w**2 + (-2 - 8*I)*w - 8 + 4*I, 0) for w in [2*I, 1 + I, -3 - I])",
    "close((I/3)*(2*I) + Rational(2, 3) + 2*I, 2*I)",
    "close((I/3)*(-3 - I) + Rational(2, 3) + 2*I, 1 + I)",
    "close(((1 - I)/(-3 - 3*I)) - I/3, 0)",
    "close((-4*2*I + (-3 - I) + 6*(1 + I))/3, 1 - I)",
    "close(abs(1 - I + 1) - sqrt(5), 0) and close(abs(4 + 2*I)/2, sqrt(5))",
    "close(-4*abs(1 - 3*I)**2 + abs(4)**2 + 6*abs(-2*I)**2, 0)",
    "all(close(((a + 3)**2 + (b + 1)**2) - ((a - 1)**2 + (b - 1)**2), 8*a + 4*b + 8) for a in [0, 1, 2] for b in [0, 3])",
])

_add("bac-c-2014-sc-math-ex3", r"""
**1. a)** $g'(x) = -2x - \dfrac{1}{x} < 0$ sur $]0 ; +\infty[$ : $g$ est strictement décroissante. Limites : $\lim\limits_{x \to 0^+} g(x) = +\infty$ (car $-\ln x \to +\infty$) et $\lim\limits_{x \to +\infty} g(x) = -\infty$.

**b)** $g$ est continue et strictement décroissante de $+\infty$ à $-\infty$ : d'après le théorème des valeurs intermédiaires, $g(x) = 0$ admet une unique solution $\alpha$. De plus $g\left(\dfrac{1}{e}\right) = 1 - \dfrac{1}{e^2} > 0$ et $g(1) = -1 < 0$, donc $\dfrac{1}{e} < \alpha < 1$ (valeur approchée : $\alpha \approx 0{,}653$). Signe : $g(x) > 0$ sur $]0 ; \alpha[$, $g(\alpha) = 0$, $g(x) < 0$ sur $]\alpha ; +\infty[$.

**2. a)** $f(x) = -x + 1 + \dfrac{1 + \ln x}{x}$. Quand $x \to 0^+$, $1 + \ln x \to -\infty$ et $\dfrac{1}{x} \to +\infty$ : le produit tend vers $-\infty$, donc $\lim\limits_{x \to 0^+} f(x) = -\infty$ : la droite $x = 0$ est asymptote verticale.

**b)** $f(x) - (1 - x) = \dfrac{1}{x} + \dfrac{\ln x}{x} \to 0$ quand $x \to +\infty$ (croissances comparées) : la droite $y = 1 - x$ est asymptote oblique à $(C)$ en $+\infty$.

**c)** $f'(x) = -1 + \dfrac{\frac{1}{x} \cdot x - (1 + \ln x)}{x^2} = -1 - \dfrac{\ln x}{x^2} = \dfrac{-x^2 - \ln x}{x^2} = \dfrac{g(x)}{x^2}$. Donc $f'$ a le signe de $g$ :

| $x$ | $0$ | | $\alpha$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | |
| $f(x)$ | $-\infty$ | $\nearrow$ | $f(\alpha)$ | $\searrow$ | $-\infty$ |

Comme $\ln\alpha = -\alpha^2$, $f(\alpha) = -\alpha + 1 + \dfrac{1 - \alpha^2}{\alpha} = 1 - 2\alpha + \dfrac{1}{\alpha} \approx 1{,}226$.

**d)** On trace l'asymptote verticale $x = 0$, l'asymptote oblique $y = 1 - x$, puis la courbe, croissante jusqu'au maximum $\left(\alpha ; f(\alpha)\right)$, décroissante ensuite.

**3. a)** Quand $x \to 0^+$ : $f_m(x) = -x + 1 + m^2\,\dfrac{1 + \ln\frac{x}{m}}{x} \to -\infty$ : la droite $x = 0$ est asymptote verticale de $(C_m)$. En $+\infty$, $f_m(x) - (1 - x) = \dfrac{m^2}{x}\left(1 + \ln x - \ln m\right) \to 0$ : la droite $y = 1 - x$ est asymptote oblique. Toutes les courbes $(C_m)$ ont donc les mêmes asymptotes, qui se coupent au point **$G(0 ; 1)$**.

**b)** Soit $h$ l'homothétie de centre $G$ et de rapport $m$ : $h(x ; y) = \left(mx ;\ 1 + m(y - 1)\right)$. Si $M(x ; f(x)) \in (C_1)$, son image est $M'(X ; Y)$ avec $X = mx$ et $Y - 1 = m(f(x) - 1) = m\left(-x + \dfrac{1 + \ln x}{x}\right) = -X + \dfrac{m^2}{X}(1 + \ln X - \ln m)$ (car $\dfrac{m}{x} = \dfrac{m^2}{X}$ et $\ln x = \ln X - \ln m$). Donc $Y = f_m(X)$ : $M' \in (C_m)$. **$(C_m)$ est l'image de $(C_1)$ par l'homothétie de centre $G$ et de rapport $m$.**

**c)** Une homothétie de rapport $m > 0$ conserve le sens de variation et envoie le maximum $\left(\alpha ; f(\alpha)\right)$ sur $\left(m\alpha ;\ 1 + m(f(\alpha) - 1)\right)$ :

| $x$ | $0$ | | $m\alpha$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f_m(x)$ | $-\infty$ | $\nearrow$ | $1 + m\left(\dfrac{1}{\alpha} - 2\alpha\right)$ | $\searrow$ | $-\infty$ |
""", checks=[
    "all(close(diff(-x**2 - log(x), x).subs(x, v), -2*v - 1/v) for v in [Rational(1, 2), 2])",
    "close(-(1/E)**2 - log(1/E), 1 - exp(-2)) and close(-1 - log(1), -1)",
    "all(close(diff(-x + 1 + (1 + log(x))/x, x).subs(x, v), (-v**2 - log(v))/v**2) for v in [Rational(1, 2), 2, 3])",
    "all(close((-m*v + 1 + (m**2/(m*v))*(1 + log(m*v) - log(m))) - (1 + m*((-v + 1 + (1 + log(v))/v) - 1)), 0) for m in [Rational(1, 3), 2, 5] for v in [Rational(1, 2), 1, 3])",
    "close((-0.6529186404 + 1 + (1 - 0.6529186404**2)/0.6529186404) - (1 - 2*0.6529186404 + 1/0.6529186404), 0)",
])

_add("bac-c-2014-sc-math-ex5", r"""
**1. a)** Pour $x \neq 0$ : $f(x) = \dfrac{1}{1 - xe^{-x}}$. Comme $xe^{-x} \to 0$ en $+\infty$ (croissances comparées), $\lim\limits_{x \to +\infty} f(x) = 1$ : la droite $y = 1$ est asymptote horizontale à $\Gamma$ en $+\infty$.

**b)** En $-\infty$, $e^x \to 0$ et $e^x - x \to +\infty$, donc $\lim\limits_{x \to -\infty} f(x) = 0$ : l'axe des abscisses est asymptote horizontale à $\Gamma$ en $-\infty$.

**c)** Le dénominateur $e^x - x$ est strictement positif pour tout réel $x$ (car $e^x \geq x + 1 > x$), donc $f$ est définie et dérivable sur $\mathbb{R}$ :
$$f'(x) = \dfrac{e^x(e^x - x) - e^x(e^x - 1)}{(e^x - x)^2} = \dfrac{e^x(1 - x)}{(e^x - x)^2}.$$
$f'$ a le signe de $1 - x$ ; $f(1) = \dfrac{e}{e - 1}$.

| $x$ | $-\infty$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | |
| $f(x)$ | $0$ | $\nearrow$ | $\dfrac{e}{e - 1}$ | $\searrow$ | $1$ |

On trace $\Gamma$ avec ses deux asymptotes horizontales $y = 0$ (en $-\infty$) et $y = 1$ (en $+\infty$), et son maximum $\left(1 ; \dfrac{e}{e-1}\right)$, avec $f(0) = 1$.

**2.** Sur $[0 ; 1]$, $f$ est croissante et $f(0) = 1$, donc $1 \leq f(x) \leq f(1) = \dfrac{e}{e - 1}$. La fonction $f$ étant positive, $\mathcal{A} = \displaystyle\int_0^1 f(x)\,dx$ et, en intégrant sur un intervalle de longueur $1$ : $1 \leq \mathcal{A} \leq \dfrac{e}{e - 1}$.

**3. a)** Par parties avec $u = x$ et $v' = e^{-x}$ ($v = -e^{-x}$) : $I_1 = \displaystyle\int_0^1 xe^{-x}\,dx = \Big[-xe^{-x}\Big]_0^1 + \int_0^1 e^{-x}\,dx = -e^{-1} + \Big[-e^{-x}\Big]_0^1 = -e^{-1} + 1 - e^{-1} = 1 - 2e^{-1}$.

**b)** Sur $[0 ; 1]$, $0 < e^{-nx} \leq 1$ donc $0 \leq x^n e^{-nx} \leq x^n$. En intégrant : $0 \leq I_n \leq \displaystyle\int_0^1 x^n\,dx = \dfrac{1}{n + 1}$. Par le théorème des gendarmes, $\lim\limits_{n \to +\infty} I_n = 0$.

**4. a)** Posons $u = xe^{-x}$. Alors $x^n e^{-nx} = u^n$ et $S_n = \displaystyle\int_0^1 \left(1 + u + \cdots + u^n\right)dx = \int_0^1 \dfrac{1 - u^{n+1}}{1 - u}\,dx$ (somme de termes d'une suite géométrique de raison $u \neq 1$, car $u \leq \dfrac{1}{e} < 1$ sur $[0 ; 1]$).

**b)** On a $f(x) = \dfrac{1}{1 - u}$ et $\mathcal{A} = \displaystyle\int_0^1 \dfrac{dx}{1 - u}$. Donc $\mathcal{A} - S_n = \displaystyle\int_0^1 \left[\dfrac{1}{1 - u} - \dfrac{1 - u^{n+1}}{1 - u}\right]dx = \int_0^1 \dfrac{u^{n+1}}{1 - u}\,dx$.

**c)** Sur $[0 ; 1]$, $0 \leq u \leq \dfrac{1}{e}$ (le maximum de $xe^{-x}$ sur $[0 ; 1]$ est atteint en $x = 1$), donc $1 - u \geq 1 - \dfrac{1}{e} > \dfrac{1}{2}$ et $0 \leq \dfrac{1}{1 - u} \leq 2$. D'où $0 \leq \mathcal{A} - S_n \leq 2\displaystyle\int_0^1 u^{n+1}\,dx = 2I_{n+1} \leq \dfrac{2}{n + 2}$ (par 3.b). Le majorant tend vers $0$ : $\lim\limits_{n \to +\infty} S_n = \mathcal{A}$.

**d)** On veut $\dfrac{2}{n + 2} \leq 10^{-2}$, c'est-à-dire $n + 2 \geq 200$, soit $n \geq 198$. On peut donc prendre $n_0 = 197$ : pour tout $n > 197$, $0 \leq \mathcal{A} - S_n \leq 10^{-2}$. (Avec $n_0 = 198$, c'est vrai a fortiori.)
""", checks=[
    "all(close(diff(exp(x)/(exp(x) - x), x).subs(x, v), exp(v)*(1 - v)/(exp(v) - v)**2) for v in [-2, 0, 1, 3])",
    "close(exp(1)/(exp(1) - 1), 1.5819767068693265)",
    "integ(x*exp(-x), 0, 1, 1 - 2*exp(-1))",
    "all(close(sum((v*exp(-v))**k for k in range(0, 6)), (1 - (v*exp(-v))**6)/(1 - v*exp(-v))) for v in [0.2, 0.5, 1])",
    "all(close(1/(1 - v*exp(-v)), exp(v)/(exp(v) - v)) for v in [0, 0.5, 1])",
    "close(floor(2*(1 - exp(-1))), 1)",
    "close(floor(Rational(2, 199 + 2)*100), 0) and close(floor(Rational(2, 197 + 2)*100), 1)",
])

# Corrigés rédigés « copie de bac » (content/corriges_copie/, voir _copie.py).
from _copie import appliquer as _copie  # noqa: E402

_copie(CORRECTIONS)
