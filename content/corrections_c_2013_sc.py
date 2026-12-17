"""Corrections — maths série C, session complémentaire 2013 (exercices 1, 2, 3 et 5).

Rédigées d'après le corrigé du recueil d'annales C, puis contrôlées par calcul formel.
"""
from enonces_c_2013_sc import ENONCES as _E

CORRECTIONS: dict[str, dict] = {}
CHECKS: dict[str, list[str]] = {}


def _add(eid, correction, note="", checks=None):
    CORRECTIONS[eid] = {"enonce": _E[eid]["enonce"], "correction": correction.strip() + "\n", "note": note}
    CHECKS[eid] = list(checks or [])


_add("bac-c-2013-sc-math-ex1", r"""
**1. a)** $f_0'(x) = 3x^2 + 4 > 0$ : $f_0$ est strictement croissante sur $\mathbb{R}$, avec $\lim\limits_{x \to -\infty} f_0(x) = -\infty$ et $\lim\limits_{x \to +\infty} f_0(x) = +\infty$.

**b)** $f_0$ est continue et strictement croissante de $-\infty$ à $+\infty$ : elle s'annule une seule fois, en $U_0$. Comme $f_0(-1) = -1 - 4 + 1 = -4 < 0$ et $f_0(0) = 1 > 0$, on a $U_0 \in ]-1 ; 0[$.

**c)** $C_0$ est la courbe d'une fonction croissante qui passe par $(0 ; 1)$ et coupe l'axe des abscisses en $U_0 \in ]-1 ; 0[$ ($U_0 \approx -0{,}246$).

**2. a)** $f_n(x) = f_0(x) + 2nx$. Un point fixe doit vérifier cette égalité pour tout $n$ : $f_n(x) = f_0(x)$ pour tout $n$ impose $x = 0$. Or $f_n(0) = 1$ pour tout $n$ : toutes les courbes passent par **$A(0 ; 1)$**.

**b)** $f_{n+1}(x) - f_n(x) = 2x$. Donc $C_{n+1}$ est au-dessus de $C_n$ pour $x > 0$, en dessous pour $x < 0$, et elles se coupent en $A$ (seul point commun).

**3. a)** $f_n'(x) = 3x^2 + 2(n + 2) > 0$ : $f_n$ est strictement croissante, continue, de $-\infty$ à $+\infty$ : $f_n(x) = 0$ a une unique solution $U_n$. De plus $f_n(-1) = -1 - 2(n + 2) + 1 = -2(n + 2) < 0$ et $f_n(0) = 1 > 0$ : $U_n \in ]-1 ; 0[$.

**b)** $f_{n+1}(U_n) = f_n(U_n) + 2U_n = 2U_n < 0 = f_{n+1}(U_{n+1})$. Comme $f_{n+1}$ est strictement croissante, $U_n < U_{n+1}$ : **$(U_n)$ est croissante**. Elle est majorée par $0$, donc elle converge.
""", checks=[
    "all(close(diff(x**3 + 4*x + 1, x).subs(x, v), 3*v**2 + 4) for v in [0, 1, 2])",
    "close((-1)**3 + 4*(-1) + 1, -4) and close(0 + 0 + 1, 1)",
    "all(close(-1 - 2*(k + 2) + 1, -2*(k + 2)) for k in range(0, 6))",
    "all(close((x**3 + 2*(k + 3)*x + 1) - (x**3 + 2*(k + 2)*x + 1), 2*x) for x in [-1, 2] for k in range(0, 3))",
    "close(nsolve(x**3 + 4*x + 1, x, -0.2), -0.2461, 1e-3)",
])

_add("bac-c-2013-sc-math-ex2", r"""
**1. a)** $P(2) = 8 - (4 + 6i)\cdot 4 + 2(-5 + 18i) + 18 - 12i = 8 - 16 - 24i - 10 + 36i + 18 - 12i = 0$.

$(3i)^2 = -9$ et $(3i)^3 = -27i$, donc $P(3i) = -27i + 9(4 + 6i) + 3i(-5 + 18i) + 18 - 12i = -27i + 36 + 54i - 15i - 54 + 18 - 12i = 0$.

**b)** $2$ et $3i$ sont racines de $P$. En écrivant $P(z) = (z - 2)(z - 3i)(z - z_0)$ : la somme des racines vaut $4 + 6i$ (coefficient de $z^2$), donc $z_0 = 4 + 6i - 2 - 3i = 2 + 3i$. Vérification avec le produit des racines : $2 \times 3i \times (2 + 3i) = 6i(2 + 3i) = -18 + 12i$, égal à $-(18 - 12i)$ ✓. Les modules valent $2$, $3$ et $\sqrt{13}$ (donc $2 < 3 < \sqrt{13}$) :
$$z_1 = 2, \qquad z_2 = 3i, \qquad z_3 = 2 + 3i.$$

**2.** $A(2)$, $B(3i)$, $C(2 + 3i)$.

**a)** La somme des coefficients vaut $1 - 3 + 4 = 2 \neq 0$ et $z_G = \dfrac{z_A - 3z_B + 4z_C}{2} = \dfrac{2 - 9i + 8 + 12i}{2} = \dfrac{10 + 3i}{2} = 5 + \dfrac{3}{2}i$.

**b)** *Pour $\varphi_1$* : la somme des coefficients vaut $2$, donc $\varphi_1(M) = 2MG^2 + \varphi_1(G)$. Avec $G\left(5 ; \dfrac{3}{2}\right)$, $A(2 ; 0)$, $B(0 ; 3)$, $C(2 ; 3)$ : $GA^2 = 9 + \dfrac{9}{4} = \dfrac{45}{4}$, $GB^2 = 25 + \dfrac{9}{4} = \dfrac{109}{4}$, $GC^2 = 9 + \dfrac{9}{4} = \dfrac{45}{4}$. Donc $\varphi_1(G) = \dfrac{45}{4} - \dfrac{327}{4} + \dfrac{180}{4} = -\dfrac{102}{4} = -\dfrac{51}{2}$ et
$$\varphi_1(M) = 2MG^2 - \dfrac{51}{2}.$$
*Pour $\varphi_2$* : la somme des coefficients est nulle ($4 - 2 - 2 = 0$), donc $\varphi_2(M)$ ne dépend du point $M$ qu'au premier degré. Avec $M(x ; y)$ : $\varphi_2(M) = 4\left[(x - 2)^2 + y^2\right] - 2\left[x^2 + (y - 3)^2\right] - 2\left[(x - 2)^2 + (y - 3)^2\right] = -8x + 24y - 28$.

**c)** $\varphi_1(M) = -3 \iff 2MG^2 = \dfrac{45}{2} \iff MG^2 = \dfrac{45}{4}$ : **$\Gamma_1$ est le cercle de centre $G\left(5 ; \dfrac{3}{2}\right)$ et de rayon $\dfrac{3\sqrt{5}}{2}$**.

$\varphi_2(M) = 44 \iff -8x + 24y = 72 \iff x - 3y + 9 = 0$ : **$\Gamma_2$ est la droite d'équation $x - 3y + 9 = 0$**. Elle passe par $B(0 ; 3)$ car $0 - 9 + 9 = 0$.
""", checks=[
    "close(2**3 - (4 + 6*I)*4 + 2*(-5 + 18*I) + 18 - 12*I, 0)",
    "close((3*I)**3 - (4 + 6*I)*(3*I)**2 + (-5 + 18*I)*(3*I) + 18 - 12*I, 0)",
    "all(close(w**3 - (4 + 6*I)*w**2 + (-5 + 18*I)*w + 18 - 12*I, 0) for w in [2, 3*I, 2 + 3*I])",
    "close((2 - 3*3*I + 4*(2 + 3*I))/2, 5 + Rational(3, 2)*I)",
    "all(close(((a - 2)**2 + b**2) - 3*(a**2 + (b - 3)**2) + 4*((a - 2)**2 + (b - 3)**2), 2*((a - 5)**2 + (b - Rational(3, 2))**2) - Rational(51, 2)) for a in [0, 1, 4] for b in [0, 2])",
    "all(close(4*((a - 2)**2 + b**2) - 2*(a**2 + (b - 3)**2) - 2*((a - 2)**2 + (b - 3)**2), -8*a + 24*b - 28) for a in [0, 1, 4] for b in [0, 2])",
    "close(Rational(45, 4) - 3*Rational(109, 4) + 4*Rational(45, 4), -Rational(51, 2))",
    "close(2*Rational(45, 4) - Rational(51, 2), -3)",
    "close(Rational(9, 4)*5, Rational(45, 4))",
])

_add("bac-c-2013-sc-math-ex3", r"""
Le dénominateur $x^2 - \ln x$ est strictement positif pour tout $x > 0$ (on a $\ln x < x < x^2$ pour $x \geq 1$, et $-\ln x > 0$ pour $x < 1$), donc $f$ est bien définie sur $]0 ; +\infty[$.

**1. a)** $f(x) = \dfrac{2}{\frac{x^2}{\ln x} - 1}$ ; quand $x \to 0^+$, $\dfrac{x^2}{\ln x} \to 0$ donc $f(x) \to -2 = f(0)$ : $f$ est continue à droite de $0$.

**b)** $\dfrac{f(x) - f(0)}{x} = \dfrac{1}{x}\cdot\dfrac{2\ln x + 2x^2 - 2\ln x}{x^2 - \ln x} = \dfrac{2x}{x^2 - \ln x} \to 0$ quand $x \to 0^+$ (car $-\ln x \to +\infty$). $f$ est dérivable à droite en $0$ avec $f'(0) = 0$ : la courbe a une **demi-tangente horizontale** au point $(0 ; -2)$.

**c)** $f(x) = \dfrac{2\ln x}{x^2}\cdot\dfrac{1}{1 - \frac{\ln x}{x^2}} \to 0$ en $+\infty$ (croissances comparées) : l'axe des abscisses est asymptote horizontale à $C$ en $+\infty$.

**2. a)** Pour $x > 0$ : $f'(x) = \dfrac{\frac{2}{x}(x^2 - \ln x) - 2\ln x\left(2x - \frac{1}{x}\right)}{(x^2 - \ln x)^2} = \dfrac{2x - 4x\ln x}{(x^2 - \ln x)^2} = \dfrac{2x(1 - 2\ln x)}{(x^2 - \ln x)^2}$. $f'(x) > 0 \iff \ln x < \dfrac{1}{2} \iff x < \sqrt{e}$. Maximum : $f(\sqrt{e}) = \dfrac{1}{e - \frac{1}{2}} = \dfrac{2}{2e - 1} \approx 0{,}45$.

| $x$ | $0$ | | $\sqrt{e}$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | $0$ | $+$ | $0$ | $-$ | |
| $f(x)$ | $-2$ | $\nearrow$ | $\dfrac{2}{2e - 1}$ | $\searrow$ | $0$ |

**b)** $f(1) = 0$ et $f'(1) = \dfrac{2 \times 1 \times 1}{1} = 2$. La tangente au point d'abscisse $1$ est $y = 2(x - 1)$, soit $y = 2x - 2$.

**c)** La courbe part de $(0 ; -2)$ avec une tangente horizontale, croise l'axe des abscisses en $(1 ; 0)$ avec la pente $2$, atteint son maximum $\dfrac{2}{2e-1}$ en $\sqrt{e}$ puis décroît vers $0$.

**3. a)** $g(t) = tf(t)$ est continue sur $[1 ; +\infty[$, donc $F$ (primitive de $g$ s'annulant en $1$) est dérivable et $F'(x) = g(x) = xf(x) = \dfrac{2x\ln x}{x^2 - \ln x}$. Pour $x \geq 1$, $\ln x \geq 0$ et $x^2 - \ln x > 0$, donc $F'(x) \geq 0$ : **$F$ est croissante**.

**b)** $g(t) - \dfrac{2\ln t}{t} = 2\ln t\left(\dfrac{t}{t^2 - \ln t} - \dfrac{1}{t}\right) = 2\ln t \cdot \dfrac{t^2 - (t^2 - \ln t)}{t(t^2 - \ln t)} = \dfrac{2(\ln t)^2}{t(t^2 - \ln t)} \geq 0$. Donc $g(t) \geq \dfrac{2\ln t}{t}$ pour $t \geq 1$. En intégrant : $F(x) \geq \displaystyle\int_1^x \dfrac{2\ln t}{t}\,dt = (\ln x)^2$, qui tend vers $+\infty$ : $\lim\limits_{x \to +\infty} F(x) = +\infty$.

**c)** $F(1) = 0$, $F$ est croissante, de limite $+\infty$ :

| $x$ | $1$ | | $+\infty$ |
|---|---|---|---|
| $F'(x)$ | $0$ | $+$ | |
| $F(x)$ | $0$ | $\nearrow$ | $+\infty$ |
""", checks=[
    "all(close(diff(2*log(x)/(x**2 - log(x)), x).subs(x, v), 2*v*(1 - 2*log(v))/(v**2 - log(v))**2) for v in [0.3, 1, 2, 5])",
    "close(2*log(sqrt(E))/(E - log(sqrt(E))), 2/(2*E - 1))",
    "close(diff(2*log(x)/(x**2 - log(x)), x).subs(x, 1), 2)",
    "all(close(v*2*log(v)/(v**2 - log(v)) - 2*log(v)/v, 2*log(v)**2/(v*(v**2 - log(v)))) for v in [1.5, 2, 4])",
    "lim(2*x/(x**2 - log(x)), 0, 0, '+')",
    "lim(2*log(x)/(x**2 - log(x)), 0, -2, '+')",
    "integ(2*log(x)/x, 1, 3, log(3)**2)",
])

_add("bac-c-2013-sc-math-ex5", r"""
**1. a)** $-1 + \dfrac{2e^x}{e^x + 1} = \dfrac{-e^x - 1 + 2e^x}{e^x + 1} = \dfrac{e^x - 1}{e^x + 1}$ ✓ et $1 - \dfrac{2}{e^x + 1} = \dfrac{e^x + 1 - 2}{e^x + 1} = \dfrac{e^x - 1}{e^x + 1}$ ✓.

**b)** En $-\infty$, $e^x \to 0$ et $f(x) \to \dfrac{-1}{1} = -1$ : la droite $y = -1$ est asymptote en $-\infty$. En $+\infty$, $f(x) = 1 - \dfrac{2}{e^x + 1} \to 1$ : la droite $y = 1$ est asymptote en $+\infty$.

**2. a)** $f'(x) = \dfrac{2e^x}{(e^x + 1)^2} > 0$ : $f$ est strictement croissante de $-1$ à $1$, avec $f(0) = 0$.

| $x$ | $-\infty$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $\frac{1}{2}$ | $+$ | |
| $f(x)$ | $-1$ | $\nearrow$ | $0$ | $\nearrow$ | $1$ |

**b)** La courbe passe par $O$ avec la pente $f'(0) = \dfrac{1}{2}$ et est symétrique par rapport à $O$ ($f$ est impaire) ; elle est comprise entre les asymptotes $y = -1$ et $y = 1$.

**c)** Sur $[0 ; \ln a]$ ($a > 1$), $f \geq 0$. L'aire est $\displaystyle\int_0^{\ln a} f(x)\,dx$ ; avec $f(x) = 1 - \dfrac{2}{e^x + 1} = -1 + \dfrac{2e^x}{e^x + 1}$, une primitive est $-x + 2\ln(e^x + 1)$. Donc $\displaystyle\int_0^{\ln a} f = \Big[-x + 2\ln(e^x + 1)\Big]_0^{\ln a} = -\ln a + 2\ln(a + 1) - 2\ln 2 = 2\ln\left(\dfrac{a + 1}{2\sqrt{a}}\right)$ unités d'aire.

**3. a)** C'est le calcul précédent : $I_1 = 2\ln\left(\dfrac{a + 1}{2\sqrt{a}}\right)$.

**b)** $f^2(x) = \dfrac{(e^x - 1)^2}{(e^x + 1)^2}$ et $1 - 2f'(x) = \dfrac{(e^x + 1)^2 - 4e^x}{(e^x + 1)^2} = \dfrac{(e^x - 1)^2}{(e^x + 1)^2}$ ✓. Donc $I_2 = \displaystyle\int_0^{\ln a}\left(1 - 2f'(t)\right)dt = \ln a - 2\left[f(\ln a) - f(0)\right] = \ln a - 2\,\dfrac{a - 1}{a + 1}$.

**c)** Sur $[0 ; \ln a]$, $0 \leq f(t) \leq f(\ln a) = \dfrac{a - 1}{a + 1}$ ($f$ est croissante), donc $0 \leq f^n(t) \leq \left(\dfrac{a - 1}{a + 1}\right)^n$ et, en intégrant sur un intervalle de longueur $\ln a$ : $0 \leq I_n \leq \left(\dfrac{a - 1}{a + 1}\right)^n\ln a$. Comme $0 < \dfrac{a - 1}{a + 1} < 1$, le majorant tend vers $0$ : $\lim\limits_{n \to +\infty} I_n = 0$.

**d)** $I_n - I_{n+2} = \displaystyle\int_0^{\ln a} f^n(t)\left(1 - f^2(t)\right)dt = \int_0^{\ln a} 2f^n(t)f'(t)\,dt$ (car $1 - f^2 = 2f'$) $= \Big[\dfrac{2f^{n+1}(t)}{n + 1}\Big]_0^{\ln a} = \dfrac{2}{n + 1}\left(\dfrac{a - 1}{a + 1}\right)^{n+1}$ (car $f(0) = 0$).

**4. a)** Posons $q = \dfrac{a - 1}{a + 1}$. D'après 3.d) avec $n = k - 1$ : $\dfrac{q^k}{k} = \dfrac{I_{k-1} - I_{k+1}}{2}$ (avec $I_0 = \ln a$). Donc par télescopage :
$$S_n(a) = \dfrac{1}{2}\sum_{k=1}^{n}\left(I_{k-1} - I_{k+1}\right) = \dfrac{1}{2}\left(I_0 + I_1 - I_n - I_{n+1}\right).$$
Comme $I_n \to 0$ : $\lim\limits_{n \to +\infty} S_n(a) = \dfrac{1}{2}(\ln a + I_1) = \dfrac{1}{2}\ln a + \ln\dfrac{a + 1}{2\sqrt{a}} = \ln\dfrac{a + 1}{2}$.

**b)** $\dfrac{9}{11} = \dfrac{a - 1}{a + 1}$ pour $a = 10$. Donc $\lim\limits_{n \to +\infty} T_n = \ln\dfrac{10 + 1}{2} = \ln\dfrac{11}{2}$ ($\approx 1{,}705$).
""", checks=[
    "all(close((exp(v) - 1)/(exp(v) + 1), 1 - 2/(exp(v) + 1)) and close((exp(v) - 1)/(exp(v) + 1), -1 + 2*exp(v)/(exp(v) + 1)) for v in [-2, 0, 1, 3])",
    "all(close(((exp(v) - 1)/(exp(v) + 1))**2, 1 - 2*diff((exp(x) - 1)/(exp(x) + 1), x).subs(x, v)) for v in [-1, 0, 2])",
    "all(close(integrate((exp(x) - 1)/(exp(x) + 1), (x, 0, log(a))), 2*log((a + 1)/(2*sqrt(a)))) for a in [2, 3, 10])",
    "all(close(integrate(((exp(x) - 1)/(exp(x) + 1))**2, (x, 0, log(a))), log(a) - 2*(a - 1)/(a + 1)) for a in [2, 3, 10])",
    "all(close(integrate(((exp(x) - 1)/(exp(x) + 1))**k, (x, 0, log(3))) - integrate(((exp(x) - 1)/(exp(x) + 1))**(k + 2), (x, 0, log(3))), Rational(2, k + 1)*Rational(1, 2)**(k + 1)) for k in range(1, 4))",
    "close(sum(Rational(1, k)*Rational(9, 11)**k for k in range(1, 400)), log(Rational(11, 2)), 1e-9)",
    "close(sum(Rational(1, k)*(Rational(2, 4))**k for k in range(1, 200)), log(2), 1e-9)",
])

# Corrigés rédigés « copie de bac » (content/corriges_copie/, voir _copie.py).
from _copie import appliquer as _copie  # noqa: E402

_copie(CORRECTIONS)
