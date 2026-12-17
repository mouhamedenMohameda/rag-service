"""Corrections — maths série C, session normale 2013 (exercices 1 à 3).

Rédigées d'après le corrigé du recueil d'annales C, puis contrôlées par calcul formel.
"""
from enonces_c_2013_sn import ENONCES as _E

CORRECTIONS: dict[str, dict] = {}
CHECKS: dict[str, list[str]] = {}


def _add(eid, correction, note="", checks=None):
    CORRECTIONS[eid] = {"enonce": _E[eid]["enonce"], "correction": correction.strip() + "\n", "note": note}
    CHECKS[eid] = list(checks or [])


_add("bac-c-2013-sn-math-ex1", r"""
**1. a)** Algorithme d'Euclide : $25 = 2 \times 9 + 7$, $9 = 1 \times 7 + 2$, $7 = 3 \times 2 + 1$. En remontant : $1 = 7 - 3 \times 2 = 7 - 3(9 - 7) = 4 \times 7 - 3 \times 9 = 4(25 - 2 \times 9) - 3 \times 9 = 4 \times 25 - 11 \times 9$. Donc $u = 4$ et $v = -11$ : $25 \times 4 + 9 \times (-11) = 1$.

En multipliant par $5$ : $25 \times 20 + 9 \times (-55) = 5$, soit $25 \times 20 - 9 \times 55 = 5$ : **$(x_0 ; y_0) = (20 ; 55)$** est solution de $(E)$.

**b)** $25(x - 20) = 9(y - 55)$. Comme $25$ et $9$ sont premiers entre eux, d'après le théorème de Gauss $9$ divise $x - 20$ : $x = 20 + 9k$, puis $y = 55 + 25k$, avec $k \in \mathbb{Z}$. Réciproquement ces couples conviennent.
$$\mathcal{S} = \{(20 + 9k\ ;\ 55 + 25k),\ k \in \mathbb{Z}\}.$$

**2. a)** $d$ divise $x$ et $y$ donc divise $25x - 9y = 5$ : $d \in \{1 ; 5\}$.

**b)** $y = 55 + 25k$ est toujours multiple de $5$. Donc $5 \mid x$ si et seulement si $d = 5$. Or $x = 20 + 9k$ est multiple de $5$ si et seulement si $5 \mid 9k$, c'est-à-dire $5 \mid k$. Ainsi $x$ et $y$ sont premiers entre eux si et seulement si **$k$ n'est pas un multiple de $5$** : les solutions sont $(20 + 9k ; 55 + 25k)$ avec $k \in \mathbb{Z}$, $k \not\equiv 0 \pmod{5}$.

**c)** Supposons $25x^2 - 9y^2 = 5$. Alors $9y^2 = 25x^2 - 5$ est multiple de $5$, donc $5 \mid y^2$ puis $5 \mid y$ (car $5$ est premier) : $y = 5y'$. L'équation devient $25x^2 - 225y'^2 = 5$, soit $5x^2 - 45y'^2 = 1$, ce qui est impossible car le membre de gauche est un multiple de $5$. **Il n'existe pas de tel couple.**
""", checks=[
    "close(25*4 + 9*(-11), 1) and close(25*20 - 9*55, 5)",
    "all(close(25*(20 + 9*k) - 9*(55 + 25*k), 5) for k in range(-4, 5))",
    "all(close(gcd(20 + 9*k, 55 + 25*k), 5 if k % 5 == 0 else 1) for k in range(-10, 11))",
    "close(sum(1 for a in range(-30, 31) for b in range(-30, 31) if 25*a**2 - 9*b**2 == 5), 0)",
])

_add("bac-c-2013-sn-math-ex2", r"""
**1. a)** $P(4) = 64 - 16(9 - i) + 4(28 - 5i) - 32 + 4i = 64 - 144 + 16i + 112 - 20i - 32 + 4i = 0$.

Donc $P(z) = (z - 4)(z^2 + az + b) = z^3 + (a - 4)z^2 + (b - 4a)z - 4b$. Par identification : $a - 4 = -9 + i$ donc $a = -5 + i$ ; $b - 4a = 28 - 5i$ donc $b = 8 - i$ ; et $-4b = -32 + 4i$ ✓. 
$$P(z) = (z - 4)\left(z^2 - (5 - i)z + 8 - i\right) = (z - 4)\,Q(z).$$

**b)** $Q(z) = 0$ : $\Delta = (5 - i)^2 - 4(8 - i) = 24 - 10i - 32 + 4i = -8 - 6i = (1 - 3i)^2$. Donc $z = \dfrac{5 - i \pm (1 - 3i)}{2}$, soit $z = 3 - 2i$ ou $z = 2 + i$.
$$\mathcal{S} = \{4\ ;\ 2 + i\ ;\ 3 - 2i\}.$$

**2.** $A(4)$, $B(2 + i)$ (partie imaginaire positive) et $C(3 - 2i)$ (partie imaginaire négative).

**a)** La similitude directe de centre $C$ a pour expression $z' - z_C = k(z - z_C)$. Comme $s(A) = B$ : $k = \dfrac{z_B - z_C}{z_A - z_C} = \dfrac{-1 + 3i}{1 + 2i} = \dfrac{(-1 + 3i)(1 - 2i)}{5} = \dfrac{5 + 5i}{5} = 1 + i$. Donc $z' - (3 - 2i) = (1 + i)\left(z - (3 - 2i)\right)$, soit $z' = (1 + i)z - 2 - 3i$.

**b)** Le rapport est $|1 + i| = \sqrt{2}$ et un angle est $\arg(1 + i) = \dfrac{\pi}{4}$.

**3. a)** Avec $z = x + iy$ : $z^2 = x^2 - y^2 + 2ixy$ et $(5 - i)z = (5x + y) + i(5y - x)$. Donc
$$Q(z) = \left(x^2 - y^2 - 5x - y + 8\right) + i\left(2xy - 5y + x - 1\right).$$
$Q(z)$ est imaginaire pur (ou nul) si et seulement si sa partie réelle est nulle : **$\Gamma : x^2 - y^2 - 5x - y + 8 = 0$**. On met sous forme canonique : $\left(x - \dfrac{5}{2}\right)^2 - \dfrac{25}{4} - \left(y + \dfrac{1}{2}\right)^2 + \dfrac{1}{4} + 8 = 0$, soit
$$\left(y + \dfrac{1}{2}\right)^2 - \left(x - \dfrac{5}{2}\right)^2 = 2, \qquad \text{c'est-à-dire}\qquad \dfrac{\left(y + \frac{1}{2}\right)^2}{2} - \dfrac{\left(x - \frac{5}{2}\right)^2}{2} = 1.$$
C'est une **hyperbole** (équilatère) de centre $\Omega\left(\dfrac{5}{2} ; -\dfrac{1}{2}\right)$.

**b)** L'axe focal est la droite verticale $x = \dfrac{5}{2}$, avec $a^2 = b^2 = 2$. Les sommets sont $S_1\left(\dfrac{5}{2} ; -\dfrac{1}{2} + \sqrt{2}\right)$ et $S_2\left(\dfrac{5}{2} ; -\dfrac{1}{2} - \sqrt{2}\right)$. Les asymptotes sont les droites $y + \dfrac{1}{2} = \pm\left(x - \dfrac{5}{2}\right)$, soit $y = x - 3$ et $y = -x + 2$. On construit $\Gamma$ avec ces deux asymptotes (perpendiculaires) et les deux sommets.
""", note="« Imaginaire pur (ou nul) » : la partie réelle nulle suffit, 0 compris (convention de l'énoncé).", checks=[
    "close((4**3) - (9 - I)*16 + (28 - 5*I)*4 - 32 + 4*I, 0)",
    "all(close(w**3 - (9 - I)*w**2 + (28 - 5*I)*w - 32 + 4*I, 0) for w in [4, 2 + I, 3 - 2*I])",
    "close(((2 + I) - (3 - 2*I))/(4 - (3 - 2*I)), 1 + I)",
    "close((1 + I)*4 - 2 - 3*I, 2 + I) and close((1 + I)*(3 - 2*I) - 2 - 3*I, 3 - 2*I)",
    "all(close(re(expand((a + I*b)**2 - (5 - I)*(a + I*b) + 8 - I)), a**2 - b**2 - 5*a - b + 8) for a in [0, 1, 2] for b in [0, 3])",
    "close(re((2.5 + I*(-0.5 + sqrt(2)))**2 - (5 - I)*(2.5 + I*(-0.5 + sqrt(2))) + 8 - I), 0)",
])

_add("bac-c-2013-sn-math-ex3", r"""
**1. a)** $\lim\limits_{x \to -\infty} (3 - x)e^x = 0$ (croissances comparées : $xe^x \to 0$ et $e^x \to 0$) : l'axe des abscisses est asymptote horizontale en $-\infty$. $\lim\limits_{x \to +\infty} (3 - x)e^x = -\infty$ car $3 - x \to -\infty$ et $e^x \to +\infty$. $\dfrac{f(x)}{x} = \left(\dfrac{3}{x} - 1\right)e^x \to -\infty$ : $(C)$ admet en $+\infty$ une **branche parabolique de direction l'axe $(Oy)$**.

**b)** $f'(x) = -e^x + (3 - x)e^x = (2 - x)e^x$, du signe de $2 - x$. $f(2) = e^2$.

| $x$ | $-\infty$ | | $2$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | |
| $f(x)$ | $0$ | $\nearrow$ | $e^2$ | $\searrow$ | $-\infty$ |

**c)** La courbe coupe l'axe des abscisses en $x = 3$ (car $f(x) = 0 \iff x = 3$), passe par $(0 ; 3)$, a un maximum en $(2 ; e^2)$, et l'axe $(Ox)$ est asymptote en $-\infty$.

**d)** $f'(x) - f(x) = (2 - x)e^x - (3 - x)e^x = -e^x$ : $f$ est solution de $y' - y = -e^x$. Une primitive de $f$ est $F(x) = (4 - x)e^x$ (car $F'(x) = -e^x + (4 - x)e^x = (3 - x)e^x$). Sur $[0 ; 3]$, $f \geq 0$ : l'aire vaut $\displaystyle\int_0^3 (3 - x)e^x\,dx = \Big[(4 - x)e^x\Big]_0^3 = e^3 - 4$ **unités d'aire**.

**2. a)** $\dfrac{U_{n+1}}{U_n} = \dfrac{3^{n+1}}{(n+1)!} \times \dfrac{n!}{3^n} = \dfrac{3}{n + 1}$. Pour $n \geq 3$, $n + 1 \geq 4$, donc $0 \leq \dfrac{U_{n+1}}{U_n} \leq \dfrac{3}{4}$.

**b)** Par récurrence immédiate (ou en multipliant les inégalités) : pour $n \geq 3$, $U_n \leq U_3\left(\dfrac{3}{4}\right)^{n-3}$ avec $U_3 = \dfrac{27}{6} = \dfrac{9}{2}$. Comme $0 < \dfrac{3}{4} < 1$, $\left(\dfrac{3}{4}\right)^{n-3} \to 0$ : par le théorème des gendarmes, $\lim\limits_{n \to +\infty} U_n = 0$.

**3. a)** $I_1 = \displaystyle\int_0^3 (3 - x)e^x\,dx = e^3 - 4$ d'après 1.d).

**b)** Sur $[0 ; 3]$, $0 \leq 3 - x \leq 3$, donc $0 \leq (3 - x)^n \leq 3^n$ et $0 \leq (3 - x)^n e^x \leq 3^n e^x$. En intégrant : $0 \leq n!\,I_n \leq 3^n(e^3 - 1)$, donc $0 \leq I_n \leq (e^3 - 1)\dfrac{3^n}{n!} = (e^3 - 1)U_n$. Comme $U_n \to 0$, $\lim\limits_{n \to +\infty} I_n = 0$.

**c)** Par parties avec $u = (3 - x)^{n+1}$ et $v' = e^x$ : $\displaystyle\int_0^3 (3 - x)^{n+1}e^x\,dx = \Big[(3 - x)^{n+1}e^x\Big]_0^3 + (n + 1)\int_0^3 (3 - x)^n e^x\,dx = -3^{n+1} + (n + 1)\,n!\,I_n$. En divisant par $(n + 1)!$ : $I_{n+1} = -\dfrac{3^{n+1}}{(n+1)!} + I_n = I_n - U_{n+1}$.

**d)** *Initialisation* ($n = 1$) : $1 + 3 + I_1 = 4 + e^3 - 4 = e^3$ ✓. *Hérédité* : si $e^3 = S_n + I_n$, alors comme $I_n = I_{n+1} + U_{n+1}$ (question c), $e^3 = S_n + U_{n+1} + I_{n+1} = S_{n+1} + I_{n+1}$. La propriété est donc vraie pour tout $n \geq 1$. Ainsi $S_n = e^3 - I_n \to e^3$ puisque $I_n \to 0$ : $\lim\limits_{n \to +\infty} S_n = e^3$.
""", checks=[
    "all(close(diff((3 - x)*exp(x), x).subs(x, v) - (3 - v)*exp(v), -exp(v)) for v in [0, 1, 2, 3])",
    "all(close(diff((3 - x)*exp(x), x).subs(x, v), (2 - v)*exp(v)) for v in [0, 1, 2, 3])",
    "integ((3 - x)*exp(x), 0, 3, exp(3) - 4)",
    "close(Rational(3**3, 6), Rational(9, 2))",
    "all(close(integrate((3 - x)**(k + 1)*exp(x), (x, 0, 3)), -3**(k + 1) + (k + 1)*integrate((3 - x)**k*exp(x), (x, 0, 3))) for k in range(1, 5))",
    "all(close(sum(Rational(3**j, factorial(j)) for j in range(0, k + 1)) + integrate((3 - x)**k*exp(x), (x, 0, 3))/factorial(k), exp(3)) for k in range(1, 7))",
])

_add("bac-c-2013-sn-math-ex4", r"""
**1. a)** $x^3\ln x \to 0$ quand $x \to 0^+$ (croissances comparées), donc $g(x) \to 1 = g(0)$ : $g$ est continue à droite de $0$. En $+\infty$, $g(x) = 1 + x^3(1 - 3\ln x) \to -\infty$ car $x^3 \to +\infty$ et $1 - 3\ln x \to -\infty$.

**b)** Pour $x > 0$ : $g'(x) = 3x^2 - 9x^2\ln x - 3x^3 \cdot \dfrac{1}{x} = -9x^2\ln x$. Donc $g' > 0$ sur $]0 ; 1[$ et $g' < 0$ sur $]1 ; +\infty[$, avec $g(1) = 2$.

| $x$ | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $g'(x)$ | | $+$ | $0$ | $-$ | |
| $g(x)$ | $1$ | $\nearrow$ | $2$ | $\searrow$ | $-\infty$ |

**c)** Sur $[0 ; 1]$, $g(x) \geq 1 > 0$ : pas de solution. Sur $[1 ; +\infty[$, $g$ est continue et strictement décroissante de $2$ à $-\infty$ : elle s'annule une seule fois, en $\alpha$. $g(2) = 9 - 24\ln 2 \approx -7{,}6 < 0$ et $g(1) = 2 > 0$, donc $1 < \alpha < 2$. Signe : $g(x) > 0$ sur $[0 ; \alpha[$, $g(\alpha) = 0$, $g(x) < 0$ sur $]\alpha ; +\infty[$.

**2. a)** Quand $x \to 0^+$, $\ln x \to -\infty$ et $1 + x^3 \to 1$ : $\lim\limits_{x \to 0^+} f(x) = -\infty$. En $+\infty$, $f(x) = \dfrac{\ln x}{x^3}\cdot\dfrac{1}{1 + \frac{1}{x^3}} \to 0$ (croissances comparées).

**b)** $f'(x) = \dfrac{\frac{1}{x}(1 + x^3) - 3x^2\ln x}{(1 + x^3)^2} = \dfrac{1 + x^3 - 3x^3\ln x}{x(1 + x^3)^2} = \dfrac{g(x)}{x(1 + x^3)^2}$. $f'$ a le signe de $g$ :

| $x$ | $0$ | | $\alpha$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | |
| $f(x)$ | $-\infty$ | $\nearrow$ | $f(\alpha)$ | $\searrow$ | $0$ |

**3. a)** $f$ est continue sur $[1 ; +\infty[$ : $F$, primitive de $f$ s'annulant en $1$, y est dérivable et $F'(x) = f(x) = \dfrac{\ln x}{1 + x^3} \geq 0$ pour $x \geq 1$. **$F$ est croissante** sur $[1 ; +\infty[$.

**b)** Pour $t \geq 1$ : $\ln t \geq 0$ et $t^3 \leq 1 + t^3 \leq (1 + t)^3$ (car $(1 + t)^3 = 1 + 3t + 3t^2 + t^3$). Donc $\dfrac{\ln t}{(1 + t)^3} \leq \dfrac{\ln t}{1 + t^3} \leq \dfrac{\ln t}{t^3}$.

**c)** Par parties avec $u = \ln t$ et $v' = t^{-3}$ ($v = -\dfrac{1}{2t^2}$) : $\displaystyle\int_1^x \dfrac{\ln t}{t^3}\,dt = \Big[-\dfrac{\ln t}{2t^2}\Big]_1^x + \dfrac{1}{2}\int_1^x t^{-3}\,dt = -\dfrac{\ln x}{2x^2} + \dfrac{1}{2}\left(-\dfrac{1}{2x^2} + \dfrac{1}{2}\right) = \dfrac{1}{4} - \dfrac{1}{4x^2} - \dfrac{\ln x}{2x^2}$.

**d)** On trouve $\dfrac{1}{t(1 + t)^2} = \dfrac{1}{t} - \dfrac{1}{1 + t} - \dfrac{1}{(1 + t)^2}$, soit $a = 1$, $b = -1$, $c = -1$. (Vérification : réduire au même dénominateur donne $(1 + t)^2 - t(1 + t) - t = 1$.)

**4. a)** *Majoration* : en intégrant $f(t) \leq \dfrac{\ln t}{t^3}$ sur $[1 ; x]$, $F(x) \leq \dfrac{1}{4} - \dfrac{1}{4x^2} - \dfrac{\ln x}{2x^2}$ d'après 3.c.

*Minoration* : $F(x) \geq \displaystyle\int_1^x \dfrac{\ln t}{(1 + t)^3}\,dt$. Par parties avec $u = \ln t$ et $v' = (1 + t)^{-3}$ ($v = -\dfrac{1}{2(1 + t)^2}$) : $\displaystyle\int_1^x \dfrac{\ln t}{(1 + t)^3}\,dt = -\dfrac{\ln x}{2(1 + x)^2} + \dfrac{1}{2}\int_1^x \dfrac{dt}{t(1 + t)^2}$. D'après 3.d), $\displaystyle\int_1^x \dfrac{dt}{t(1 + t)^2} = \Big[\ln t - \ln(1 + t) + \dfrac{1}{1 + t}\Big]_1^x = \ln\dfrac{x}{x + 1} + \dfrac{1}{x + 1} + \ln 2 - \dfrac{1}{2}$. Donc cette intégrale vaut
$$-\dfrac{\ln x}{2(1 + x)^2} - \dfrac{1}{2}\ln\dfrac{x + 1}{x} + \dfrac{1}{2(x + 1)} + \dfrac{\ln 2}{2} - \dfrac{1}{4},$$
et $\dfrac{\ln 2}{2} - \dfrac{1}{4} = -\dfrac{1 - 2\ln 2}{4}$, ce qui donne l'encadrement demandé.

**b)** Quand $x \to +\infty$, dans la minoration $\dfrac{\ln x}{(1 + x)^2} \to 0$, $\ln\dfrac{x + 1}{x} \to 0$, $\dfrac{1}{2(x + 1)} \to 0$ : le minorant tend vers $-\dfrac{1}{4} + \dfrac{1}{2}\ln 2$. Dans la majoration, $\dfrac{1}{4x^2} \to 0$ et $\dfrac{\ln x}{2x^2} \to 0$ : le majorant tend vers $\dfrac{1}{4}$. Par passage à la limite, $-\dfrac{1}{4} + \dfrac{1}{2}\ln 2 \leq \ell \leq \dfrac{1}{4}$ (soit environ $0{,}097 \leq \ell \leq 0{,}25$).

**c)** $F(1) = 0$, $F$ est croissante sur $[1 ; +\infty[$ avec $F'(1) = f(1) = 0$ (tangente horizontale en $x = 1$), puis la courbe monte et se rapproche de la droite horizontale $y = \ell$ (asymptote) sans la dépasser.
""", checks=[
    "all(close(diff(1 + x**3 - 3*x**3*log(x), x).subs(x, v), -9*v**2*log(v)) for v in [0.5, 1, 2])",
    "close(1 + 8 - 24*log(2), 9 - 24*log(2)) and close(floor(1 + 8 - 24*log(2)), -8)",
    "all(close(diff(log(x)/(1 + x**3), x).subs(x, v), (1 + v**3 - 3*v**3*log(v))/(v*(1 + v**3)**2)) for v in [0.5, 2, 3])",
    "all(close(integrate(log(t)/t**3, (t, 1, v)), Rational(1, 4) - 1/(4*v**2) - log(v)/(2*v**2)) for v in [2, 3, 5])",
    "all(close(1/(v*(1 + v)**2), 1/v - 1/(1 + v) - 1/(1 + v)**2) for v in [Rational(1, 2), 1, 3])",
    "all(close(integrate(log(t)/(1 + t)**3, (t, 1, v)), -log(v)/(2*(1 + v)**2) - log((v + 1)/v)/2 + 1/(2*(v + 1)) - (1 - 2*log(2))/4) for v in [2, 3, 7])",
    "all(close(floor(1000*(Integral(log(t)/(1 + t**3), (t, 1, v)).evalf(20) - (-log(v)/(2*(1 + v)**2) - log((v + 1)/v)/2 + 1/(2*(v + 1)) - (1 - 2*log(2))/4))) - Abs(floor(1000*(Integral(log(t)/(1 + t**3), (t, 1, v)).evalf(20) - (-log(v)/(2*(1 + v)**2) - log((v + 1)/v)/2 + 1/(2*(v + 1)) - (1 - 2*log(2))/4)))), 0) for v in [2, 5, 20])",
    "close(floor(1000*(Rational(1, 4) - 1/(4*5**2) - log(5)/(2*5**2) - Integral(log(t)/(1 + t**3), (t, 1, 5)).evalf(20))) - Abs(floor(1000*(Rational(1, 4) - 1/(4*5**2) - log(5)/(2*5**2) - Integral(log(t)/(1 + t**3), (t, 1, 5)).evalf(20)))), 0)",
])

# Corrigés rédigés « copie de bac » (content/corriges_copie/, voir _copie.py).
from _copie import appliquer as _copie  # noqa: E402

_copie(CORRECTIONS)
