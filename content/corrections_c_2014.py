"""Corrections — maths série C, session normale 2014 (exercices 1 à 3).

Rédigées d'après le corrigé du recueil d'annales C, puis contrôlées par calcul formel.
"""
from enonces_c_2014 import ENONCES as _E

CORRECTIONS: dict[str, dict] = {}
CHECKS: dict[str, list[str]] = {}


def _add(eid, correction, note="", checks=None):
    CORRECTIONS[eid] = {"enonce": _E[eid]["enonce"], "correction": correction.strip() + "\n", "note": note}
    CHECKS[eid] = list(checks or [])


_add("bac-c-2014-sn-math-ex1", r"""
**1.** $P(2i) = (2i)^3 + (1 - 2i)(2i)^2 + (1 - 2i)(2i) - 2i = -8i - 4(1 - 2i) + 2i(1 - 2i) - 2i = -8i - 4 + 8i + 2i + 4 - 2i = 0$.

Donc $P(z) = (z - 2i)(z^2 + az + b)$ ; en identifiant, $a = 1$ et $b = 1$ : $P(z) = (z - 2i)(z^2 + z + 1)$. Pour $z^2 + z + 1 = 0$ : $\Delta = -3 = (i\sqrt{3})^2$, d'où $z = \dfrac{-1 \pm i\sqrt{3}}{2}$. Rangés par parties imaginaires décroissantes :
$$z_0 = 2i, \qquad z_1 = -\dfrac{1}{2} + i\dfrac{\sqrt{3}}{2}, \qquad z_2 = -\dfrac{1}{2} - i\dfrac{\sqrt{3}}{2}.$$

**2. a)** $B$ et $C$ ont la même abscisse $-\dfrac{1}{2}$ : $(BC)$ est la droite verticale d'équation $x = -\dfrac{1}{2}$, soit $2x + 1 = 0$.

**b)** Si $M \in (BC)$, $z = -\dfrac{1}{2} + iy$ avec $y \neq \pm\dfrac{\sqrt{3}}{2}$. Alors $z^2 + z + 1 = \left(z + \dfrac{1}{2}\right)^2 + \dfrac{3}{4} = (iy)^2 + \dfrac{3}{4} = \dfrac{3}{4} - y^2$, qui est un réel **non nul**. Donc $z' = \dfrac{1}{\frac{3}{4} - y^2}$ est réel : $M'$ est sur l'axe des abscisses.

**3. a)** Si $|z| = 1$, alors $z\bar{z} = 1$ et $\dfrac{1}{z} = \bar{z}$. Donc $z^2 + z + 1 = z\left(z + 1 + \dfrac{1}{z}\right) = z(1 + z + \bar{z})$ et $f(z) = \dfrac{1}{z(1 + z + \bar{z})} = \dfrac{\bar{z}}{1 + z + \bar{z}}$ (car $\dfrac{1}{z} = \bar{z}$).

**b)** Pour $z = e^{i\theta}$ : $z + \bar{z} = 2\cos\theta$ et $\bar{z} = \cos\theta - i\sin\theta$, donc $f(z) = \dfrac{\cos\theta - i\sin\theta}{1 + 2\cos\theta}$. Le dénominateur est non nul si et seulement si $\cos\theta \neq -\dfrac{1}{2}$, c'est-à-dire $\theta \neq \pm\dfrac{2\pi}{3}$ : ce sont les points $B$ et $C$ exclus.

**4. a)** Avec $z' = x + iy = \dfrac{\cos\theta - i\sin\theta}{1 + 2\cos\theta}$ : $x = \dfrac{\cos\theta}{1 + 2\cos\theta}$ et $y = \dfrac{-\sin\theta}{1 + 2\cos\theta}$. Alors
$$x^2 + y^2 = \dfrac{1}{(1 + 2\cos\theta)^2}, \qquad 2x - 1 = \dfrac{2\cos\theta - 1 - 2\cos\theta}{1 + 2\cos\theta} = \dfrac{-1}{1 + 2\cos\theta},$$
donc $(2x - 1)^2 = \dfrac{1}{(1 + 2\cos\theta)^2} = x^2 + y^2$ : $M'$ est sur $\Gamma : x^2 + y^2 = (2x - 1)^2$.

**b)** $x^2 + y^2 = 4x^2 - 4x + 1 \iff 3x^2 - 4x + 1 - y^2 = 0 \iff 3\left(x - \dfrac{2}{3}\right)^2 - y^2 = \dfrac{1}{3}$, soit
$$\dfrac{\left(x - \frac{2}{3}\right)^2}{\frac{1}{9}} - \dfrac{y^2}{\frac{1}{3}} = 1.$$
C'est l'équation réduite d'une **hyperbole** de centre $\Omega\left(\dfrac{2}{3} ; 0\right)$, avec $a = \dfrac{1}{3}$ et $b^2 = \dfrac{1}{3}$. Les sommets sont $S\left(\dfrac{1}{3} ; 0\right)$ et $S'(1 ; 0)$. Comme $c^2 = a^2 + b^2 = \dfrac{1}{9} + \dfrac{1}{3} = \dfrac{4}{9}$, $c = \dfrac{2}{3}$, l'excentricité est $e = \dfrac{c}{a} = 2$. Les foyers sont $(0 ; 0)$ et $\left(\dfrac{4}{3} ; 0\right)$ ; les asymptotes sont $y = \pm\sqrt{3}\left(x - \dfrac{2}{3}\right)$.

*Construction* : placer le centre, les sommets $\left(\dfrac{1}{3} ; 0\right)$ et $(1 ; 0)$, tracer les asymptotes de pente $\pm\sqrt{3}$ passant par le centre, puis les deux branches.
""", note="Convention du recueil rectifiée : B et C (et non A et C) sont les points exclus en 4.a.", checks=[
    "close((2*I)**3 + (1 - 2*I)*(2*I)**2 + (1 - 2*I)*(2*I) - 2*I, 0)",
    "all(close(z**3 + (1 - 2*I)*z**2 + (1 - 2*I)*z - 2*I, 0) for z in [2*I, -Rational(1, 2) + I*sqrt(3)/2, -Rational(1, 2) - I*sqrt(3)/2])",
    "all(close(1/((-Rational(1, 2) + I*y)**2 + (-Rational(1, 2) + I*y) + 1), 1/(Rational(3, 4) - y**2)) for y in [0, 1, 2, Rational(1, 3)])",
    "all(close(((cos(a)/(1 + 2*cos(a)))**2 + (sin(a)/(1 + 2*cos(a)))**2) - (2*cos(a)/(1 + 2*cos(a)) - 1)**2, 0) for a in [0.3, 1, 2.5, -1.2])",
    "close(3*(1/3 - Rational(2, 3))**2 - 0 - Rational(1, 3), 0) and close(3*(1 - Rational(2, 3))**2 - Rational(1, 3), 0)",
    "close(sqrt(Rational(1, 9) + Rational(1, 3))/Rational(1, 3), 2)",
])

_add("bac-c-2014-sn-math-ex2", r"""
**1. a)** $f'(x) = (x + 1)e^x$, du signe de $x + 1$. Limites : $\lim\limits_{x \to -\infty} xe^x = 0$ (croissances comparées) et $\lim\limits_{x \to +\infty} xe^x = +\infty$. De plus $f(-1) = -\dfrac{1}{e}$.

| $x$ | $-\infty$ | | $-1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $0$ | $\searrow$ | $-\dfrac{1}{e}$ | $\nearrow$ | $+\infty$ |

**b)** La courbe $(C)$ passe par $O$ (car $f(0) = 0$), admet l'axe des abscisses comme asymptote en $-\infty$, et un minimum en $\left(-1 ; -\dfrac{1}{e}\right)$.

**c)** $f'(x) = (x + 1)e^x$ et $f''(x) = (x + 2)e^x$. Donc $f'' - 2f' + f = e^x\left[(x + 2) - 2(x + 1) + x\right] = 0$ : $f$ est solution de $y'' - 2y' + y = 0$.

**d)** Sur $[0 ; 1]$, $f \geq 0$. Par parties avec $u = x$, $v' = e^x$ : $\displaystyle\int_0^1 xe^x\,dx = \Big[xe^x\Big]_0^1 - \int_0^1 e^x\,dx = e - (e - 1) = 1$. L'aire vaut **1 unité d'aire**.

**2. a)** $I_1 = (-1)^1\displaystyle\int_0^1 xe^x\,dx = -1$ d'après 1.d).

**b)** Pour $x \in [0 ; 1]$, $1 \leq e^x \leq e$ donc $x^n \leq x^n e^x \leq e\,x^n$. En intégrant sur $[0 ; 1]$ : $\dfrac{1}{n+1} \leq \displaystyle\int_0^1 x^n e^x\,dx \leq \dfrac{e}{n+1}$, et $|I_n| = \displaystyle\int_0^1 x^n e^x\,dx$ (intégrale d'une fonction positive). Les deux bornes tendent vers $0$, donc, par le théorème des gendarmes, $\lim\limits_{n \to +\infty} |I_n| = 0$ et $\lim\limits_{n \to +\infty} I_n = 0$.

**c)** Avec $u = x^{n+1}$ et $v' = e^x$ : $\displaystyle\int_0^1 x^{n+1}e^x\,dx = \Big[x^{n+1}e^x\Big]_0^1 - (n + 1)\int_0^1 x^n e^x\,dx = e - (n + 1)\int_0^1 x^n e^x\,dx$. Or $\displaystyle\int_0^1 x^n e^x\,dx = (-1)^n I_n$ et $I_{n+1} = (-1)^{n+1}\int_0^1 x^{n+1}e^x\,dx$, donc
$$I_{n+1} = (-1)^{n+1}\left[e - (n + 1)(-1)^n I_n\right] = (-1)^{n+1}e + (n + 1)I_n.$$

**d)** On remarque que $x^3 + 4x^2 - 3x - 6 = (x + 1)(x^2 + 3x - 6)$, d'où $J = \displaystyle\int_0^1 (x^2 + 3x - 6)e^x\,dx = (-1)^2 I_2 + 3\,(-1) I_1 - 6\displaystyle\int_0^1 e^x\,dx$ avec les relations $\displaystyle\int_0^1 x^2 e^x\,dx = I_2$ et $\displaystyle\int_0^1 xe^x\,dx = -I_1 = 1$. Par 2.c) avec $n = 1$ : $I_2 = e + 2I_1 = e - 2$. Donc
$$J = (e - 2) + 3 \times 1 - 6(e - 1) = \boxed{-5e + 7}, \quad a = -5,\ b = 7.$$
""", checks=[
    "all(close((diff(x*exp(x), x, 2) - 2*diff(x*exp(x), x) + x*exp(x)).subs(x, v), 0) for v in [0, 1, 2])",
    "integ(x*exp(x), 0, 1, 1)",
    "all(close(integrate(x**(k + 1)*exp(x), (x, 0, 1)), E - (k + 1)*integrate(x**k*exp(x), (x, 0, 1))) for k in range(1, 5))",
    "integ((x**3 + 4*x**2 - 3*x - 6)*exp(x)/(x + 1), 0, 1, -5*E + 7)",
    "all(close((x + 1)*(x**2 + 3*x - 6) - (x**3 + 4*x**2 - 3*x - 6), 0) for x in [0, 1, 2, 3])",
])

_add("bac-c-2014-sn-math-ex3", r"""
**1. a)** $f(x) = x\ln(x + 1) - x\ln x$. Quand $x \to 0^+$, $x\ln(x + 1) \to 0$ et $x\ln x \to 0$ (croissances comparées), donc $\lim\limits_{x \to 0^+} f(x) = 0 = f(0)$ : $f$ est continue à droite de $0$.

**b)** Pour $x > 0$, $\dfrac{f(x) - f(0)}{x} = \ln\left(1 + \dfrac{1}{x}\right) \to +\infty$ quand $x \to 0^+$. $f$ n'est pas dérivable à droite de $0$ ; la courbe admet à l'origine une **demi-tangente verticale**.

**c)** Avec $t = \dfrac{1}{x}$ ($t \to 0^+$) : $f(x) = \dfrac{\ln(1 + t)}{t} \to 1$ (limite usuelle). Donc $\lim\limits_{x \to +\infty} f(x) = 1$ : la droite $y = 1$ est asymptote horizontale en $+\infty$.

**2. a)** Pour $x > 0$, $f'(x) = \ln\left(1 + \dfrac{1}{x}\right) + x \times \dfrac{-\frac{1}{x^2}}{1 + \frac{1}{x}} = \ln\left(1 + \dfrac{1}{x}\right) - \dfrac{1}{x + 1}$. Puis
$$f''(x) = \dfrac{-1}{x(x + 1)} + \dfrac{1}{(x + 1)^2} = \dfrac{-(x + 1) + x}{x(x + 1)^2} = \dfrac{-1}{x(x + 1)^2} < 0.$$
$f'$ est donc strictement décroissante sur $]0 ; +\infty[$ et $\lim\limits_{x \to +\infty} f'(x) = 0 - 0 = 0$ : par conséquent $f'(x) > 0$ pour tout $x > 0$.

**b)** $f$ est strictement croissante sur $[0 ; +\infty[$, de $f(0) = 0$ à la limite $1$ :

| $x$ | $0$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | $+\infty$ | $+$ | $0$ |
| $f(x)$ | $0$ | $\nearrow$ | $1$ |

**c)** La courbe part de l'origine avec une demi-tangente verticale, est croissante, concave ($f'' < 0$), et admet la droite $y = 1$ pour asymptote en $+\infty$ ; elle reste sous cette asymptote.

**3. a)** Pour tout $n \geq 1$, $f_n$ est continue sur $[0 ; 1]$ (c'est $x^{n-1}f(x)$, produit de fonctions continues, $f$ continue en $0$ par 1.a), donc l'intégrale $A_n$ existe : $(A_n)$ est bien définie.

**b)** Sur $[0 ; 1]$, $x^{n-1} \geq 0$ et $0 \leq f(x) \leq 1$ (car $f$ est croissante de $0$ vers $1$), donc $0 \leq x^{n-1}f(x) \leq x^{n-1}$.

**c)** $f_n(x) = x^{n-1}f(x)$. En intégrant l'encadrement de 3.b) sur $[0 ; 1]$ : $0 \leq A_n \leq \displaystyle\int_0^1 x^{n-1}\,dx = \dfrac{1}{n}$. Par le théorème des gendarmes, $\lim\limits_{n \to +\infty} A_n = 0$.

**4. a)** Par parties avec $u = \ln x$ et $v' = x^n$ ($v = \dfrac{x^{n+1}}{n+1}$) :
$$I_n(\alpha) = \Big[\dfrac{x^{n+1}}{n+1}\ln x\Big]_\alpha^1 - \int_\alpha^1 \dfrac{x^n}{n+1}\,dx = -\dfrac{\alpha^{n+1}\ln\alpha}{n+1} - \dfrac{1 - \alpha^{n+1}}{(n+1)^2}.$$

**b)** Quand $\alpha \to 0^+$, $\alpha^{n+1}\ln\alpha \to 0$ et $\alpha^{n+1} \to 0$, donc $I_n(\alpha) \to -\dfrac{1}{(n+1)^2}$.

**c)** Par parties avec $u = \ln(x + 1)$ et $v' = x^{n+1}$ :
$$J_{n+1} = \Big[\dfrac{x^{n+2}}{n+2}\ln(x + 1)\Big]_0^1 - \dfrac{1}{n+2}\int_0^1 \dfrac{x^{n+2}}{x + 1}\,dx = \dfrac{\ln 2}{n+2} - \dfrac{K_{n+2}}{n+2}, \quad K_m = \int_0^1 \dfrac{x^m}{x + 1}\,dx.$$
Comme $\dfrac{x^m + x^{m-1}}{x + 1} = x^{m-1}$, on a $K_m + K_{m-1} = \dfrac{1}{m}$. De même, pour $J_n$ : $J_n = \dfrac{\ln 2}{n+1} - \dfrac{K_{n+1}}{n+1}$, donc $K_{n+1} = \ln 2 - (n + 1)J_n$. Alors $K_{n+2} = \dfrac{1}{n+2} - K_{n+1} = \dfrac{1}{n+2} - \ln 2 + (n + 1)J_n$, et
$$J_{n+1} = \dfrac{\ln 2}{n+2} - \dfrac{1}{(n+2)^2} + \dfrac{\ln 2}{n+2} - \dfrac{n+1}{n+2}J_n = \dfrac{2\ln 2}{n+2} - \dfrac{1}{(n+2)^2} - \dfrac{n+1}{n+2}J_n.$$
""", checks=[
    "all(close(diff(x*log(1 + 1/x), x, 2).subs(x, v) + 1/(v*(v + 1)**2), 0) for v in [1, 2, 5])",
    "lim(x*log(1 + 1/x), oo, 1)",
    "all(close(integrate(x**(k + 1)*log(x + 1), (x, 0, 1)), 2*log(2)/(k + 2) - Rational(1, (k + 2)**2) - Rational(k + 1, k + 2)*integrate(x**k*log(x + 1), (x, 0, 1))) for k in range(1, 6))",
    "all(close(integrate(x**k*log(x), (x, a, 1)), -a**(k + 1)*log(a)/(k + 1) - (1 - a**(k + 1))/(k + 1)**2) for k in range(1, 4) for a in [Rational(1, 3), Rational(1, 2)])",
    "lim(x**4*log(x), 0, 0, '+')",
])

# Corrigés rédigés « copie de bac » (content/corriges_copie/, voir _copie.py).
from _copie import appliquer as _copie  # noqa: E402

_copie(CORRECTIONS)
