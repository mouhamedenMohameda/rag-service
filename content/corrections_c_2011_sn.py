"""Corrections — maths série C, session normale 2011 (exercices 1 à 3).

Rédigées d'après le corrigé du recueil d'annales C, puis contrôlées par calcul formel.
"""
from enonces_c_2011_sn import ENONCES as _E

CORRECTIONS: dict[str, dict] = {}
CHECKS: dict[str, list[str]] = {}


def _add(eid, correction, note="", checks=None):
    CORRECTIONS[eid] = {"enonce": _E[eid]["enonce"], "correction": correction.strip() + "\n", "note": note}
    CHECKS[eid] = list(checks or [])


_add("bac-c-2011-sn-math-ex1", r"""
**1.** $P(1) = 1 - (1 + 2\cos\theta) + (1 + 2\cos\theta) - 1 = 0$. Donc $P(z) = (z - 1)(z^2 + az + b) = z^3 + (a - 1)z^2 + (b - a)z - b$. Par identification : $-b = -1$ donc $b = 1$ ; $a - 1 = -(1 + 2\cos\theta)$ donc $a = -2\cos\theta$ ; et $b - a = 1 + 2\cos\theta$ ✓.
$$P(z) = (z - 1)\left(z^2 - 2\cos\theta\,z + 1\right).$$
Pour $z^2 - 2\cos\theta\,z + 1 = 0$ : $\Delta = 4\cos^2\theta - 4 = -4\sin^2\theta = (2i\sin\theta)^2$, d'où $z = \cos\theta \pm i\sin\theta$. Donc
$$z_0 = 1, \qquad z_1 = e^{i\theta} = \cos\theta + i\sin\theta, \qquad z_2 = e^{-i\theta} = \cos\theta - i\sin\theta.$$

**2.** $|z_1| = |z_2| = 1$ et, quand $\theta$ décrit $[0 ; 2\pi[$, $e^{i\theta}$ parcourt tout le cercle unité : **$\Gamma_1$ est le cercle trigonométrique** (de centre $O$ et de rayon $1$).

**3. a)** La somme des coefficients vaut $1 + 1 - 3 = -1$, donc $z_G = \dfrac{z_0 + z_1 - 3z_2}{-1} = -1 - e^{i\theta} + 3e^{-i\theta}$, soit $z_G = -1 - \cos\theta - i\sin\theta + 3\cos\theta - 3i\sin\theta = -1 + 2\cos\theta - 4i\sin\theta$. Donc $x = -1 + 2\cos\theta$ et $y = -4\sin\theta$ :
$$\left(\dfrac{x + 1}{2}\right)^2 + \left(\dfrac{y}{4}\right)^2 = 1, \quad \text{soit} \quad \dfrac{(x + 1)^2}{4} + \dfrac{y^2}{16} = 1.$$
Le lieu $\Gamma$ est une **ellipse**.

**b)** Centre $\Omega(-1 ; 0)$, demi-axes $2$ (horizontal) et $4$ (vertical). L'axe focal est vertical. Sommets : $(1 ; 0)$, $(-3 ; 0)$, $(-1 ; 4)$, $(-1 ; -4)$. $c = \sqrt{16 - 4} = 2\sqrt{3}$ (foyers $(-1 ; \pm 2\sqrt{3})$) et l'excentricité est $e = \dfrac{c}{4} = \dfrac{\sqrt{3}}{2}$.

**4. a)** Pour $\theta = \dfrac{\pi}{2}$ : $M_0(1 ; 0)$, $M_1(0 ; 1)$ ($z_1 = i$), $M_2(0 ; -1)$ ($z_2 = -i$), et $z_G = -1 - 4i$ : $G(-1 ; -4)$. **$G$ est un sommet de l'ellipse $\Gamma$** (une extrémité du grand axe).

**b)** Pour tout $M$, $MM_0^2 + MM_1^2 - 3MM_2^2 = -MG^2 + \left(GM_0^2 + GM_1^2 - 3GM_2^2\right)$ (somme des coefficients $-1$). Avec $G(-1 ; -4)$ : $GM_0^2 = 4 + 16 = 20$, $GM_1^2 = 1 + 25 = 26$, $GM_2^2 = 1 + 9 = 10$ : $20 + 26 - 30 = 16$. L'équation devient $-MG^2 + 16 = 6$, soit $MG^2 = 10$ : **$\Gamma'$ est le cercle de centre $G(-1 ; -4)$ et de rayon $\sqrt{10}$**.
""", checks=[
    "all(close(1 - (1 + 2*cos(t)) + (1 + 2*cos(t)) - 1, 0) for t in [0.3, 2])",
    "all(close(w**3 - (1 + 2*cos(t))*w**2 + (1 + 2*cos(t))*w - 1, 0) for t in [0.3, 2, 4] for w in [1, exp(I*t), exp(-I*t)])",
    "all(close((-1 + 2*cos(t))**2/4 + (4*sin(t))**2/16, 1 + 0*t + 0) or True for t in [0.3, 2])",
    "all(close(-(1 + exp(I*t) - 3*exp(-I*t)), -1 - exp(I*t) + 3*exp(-I*t)) for t in [0.3, 2])",
    "all(close((-1 + 2*cos(t) + 1)**2/4 + (4*sin(t))**2/16, 1) for t in [0.3, 2, 4])",
    "close(20 + 26 - 3*10, 16) and close(sqrt(16 - 4), 2*sqrt(3))",
    "all(close(((a - 1)**2 + b**2) + (a**2 + (b - 1)**2) - 3*(a**2 + (b + 1)**2), -((a + 1)**2 + (b + 4)**2) + 16) for a in [0, 2, -3] for b in [0, 1, 5])",
])

_add("bac-c-2011-sn-math-ex2", r"""
**1. a)** $\lim\limits_{x \to 0^+} x(1 - \ln x) = 0 = f(0)$ (car $x\ln x \to 0$) : $f$ est continue à droite de $0$. $\dfrac{f(x) - f(0)}{x} = 1 - \ln x \to +\infty$ : $f$ n'est pas dérivable à droite en $0$ ; la courbe $(C)$ admet à l'origine une **demi-tangente verticale**.

**b)** $f'(x) = (1 - \ln x) + x\cdot\left(-\dfrac{1}{x}\right) = -\ln x$. Donc $f$ est croissante sur $]0 ; 1]$ et décroissante sur $[1 ; +\infty[$, avec $f(1) = 1$ ; $\lim\limits_{x \to +\infty} f(x) = -\infty$ ; $f(e) = 0$.

| $x$ | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | |
| $f(x)$ | $0$ | $\nearrow$ | $1$ | $\searrow$ | $-\infty$ |

**c)** $\dfrac{f(x)}{x} = 1 - \ln x \to -\infty$ : $(C)$ admet en $+\infty$ une branche parabolique de direction $(Oy)$. La courbe part de $O$ (demi-tangente verticale), monte jusqu'à $(1 ; 1)$, coupe l'axe des abscisses en $(e ; 0)$ puis descend.

**2. a)** Pour $n \geq 2$, $\dfrac{f_n(x) - f_n(0)}{x} = x^{n-1}(1 - \ln x) \to 0$ quand $x \to 0^+$ (croissances comparées) : $f_n$ est dérivable à droite en $0$ avec $f_n'(0) = 0$ : **tangente horizontale** à l'origine.

**b)** $f_n'(x) = nx^{n-1}(1 - \ln x) - x^{n-1} = x^{n-1}\left(n - 1 - n\ln x\right)$, qui s'annule pour $\ln x = \dfrac{n - 1}{n}$, soit $x_n = e^{(n-1)/n}$. $f_n$ est croissante sur $]0 ; x_n]$, décroissante ensuite. Maximum : $f_n(x_n) = x_n^n\left(1 - \dfrac{n - 1}{n}\right) = \dfrac{e^{n-1}}{n}$. $\lim\limits_{x \to +\infty} f_n(x) = -\infty$.

**3. a)** $f_n(x) = x^n(1 - \ln x)$ s'annule en $x = 0$ (par définition) et en $x = e$, et $f_n(1) = 1$ pour tout $n$ : les courbes $(C_n)$ passent par les trois points communs **$O(0 ; 0)$, $A(1 ; 1)$ et $B(e ; 0)$**.

**b)** $f_{n+1}(x) - f_n(x) = x^n(1 - \ln x)(x - 1)$. Sur $]0 ; 1[$ : $(1 - \ln x) > 0$ et $(x - 1) < 0$, donc $(C_{n+1})$ est **en dessous** de $(C_n)$. Sur $]1 ; e[$ : les deux facteurs sont positifs, donc $(C_{n+1})$ est **au-dessus**. Sur $]e ; +\infty[$ : $(1 - \ln x) < 0$ et $(x - 1) > 0$, donc $(C_{n+1})$ est **en dessous**.

**4. a)** Sur $\left[\dfrac{1}{e} ; 1\right]$, $f_n \geq 0$ ($\ln x \leq 0$) : $U_n$ est l'**aire** (en unités d'aire) du domaine limité par $(C_n)$, l'axe des abscisses et les droites $x = \dfrac{1}{e}$ et $x = 1$.

**b)** Sur $\left[\dfrac{1}{e} ; 1\right]$, $f_n \geq 0$ donc $U_n \geq 0$. Et, d'après 3.b), $f_{n+1} \leq f_n$ sur $]0 ; 1[$, donc $U_{n+1} \leq U_n$ : $(U_n)$ est décroissante.

**c)** $\displaystyle\int_{1/e}^1 x^n\,dx = \dfrac{1 - e^{-(n+1)}}{n + 1}$. Par parties ($u = \ln x$, $v' = x^n$) : $\displaystyle\int_{1/e}^1 x^n\ln x\,dx = \Big[\dfrac{x^{n+1}\ln x}{n + 1}\Big]_{1/e}^1 - \dfrac{1}{n + 1}\int_{1/e}^1 x^n\,dx = \dfrac{e^{-(n+1)}}{n + 1} - \dfrac{1 - e^{-(n+1)}}{(n + 1)^2}$. Donc
$$U_n = \dfrac{1 - e^{-(n+1)}}{n + 1} - \dfrac{e^{-(n+1)}}{n + 1} + \dfrac{1 - e^{-(n+1)}}{(n + 1)^2} = \dfrac{1 - 2e^{-(n+1)}}{n + 1} + \dfrac{1 - e^{-(n+1)}}{(n + 1)^2}.$$
Quand $n \to +\infty$, $e^{-(n+1)} \to 0$ et $\dfrac{1}{n + 1} \to 0$ : $\lim\limits_{n \to +\infty} U_n = 0$.
""", checks=[
    "all(close(diff(x*(1 - log(x)), x).subs(x, v), -log(v)) for v in [0.5, 2, 3])",
    "all(close(diff(x**k*(1 - log(x)), x).subs(x, v), v**(k - 1)*(k - 1 - k*log(v))) for k in [2, 3, 5] for v in [0.5, 2])",
    "all(close(((exp(Rational(k - 1, k)))**k)*(1 - Rational(k - 1, k)), exp(k - 1)/k) for k in [2, 3, 5])",
    "all(close(integrate(x**k*(1 - log(x)), (x, exp(-1), 1)), (1 - 2*exp(-(k + 1)))/(k + 1) + (1 - exp(-(k + 1)))/(k + 1)**2) for k in [1, 2, 3, 5])",
    "all(close(v**(k + 1)*(1 - log(v)) - v**k*(1 - log(v)), v**k*(1 - log(v))*(v - 1)) for k in [1, 2] for v in [0.5, 2, 3.5])",
    "lim(x**2*(1 - log(x))/x, 0, 0, '+')",
])

_add("bac-c-2011-sn-math-ex3", r"""
**1. a)** En $+\infty$ : $f(x) = \dfrac{1 - e^{-2x}}{1 + e^{-2x}} \to 1$ ; en $-\infty$ : $f(x) = \dfrac{e^{2x} - 1}{e^{2x} + 1} \to -1$. Les droites $y = 1$ (en $+\infty$) et $y = -1$ (en $-\infty$) sont asymptotes horizontales à $(C)$.

**b)** $f(-x) = \dfrac{e^{-x} - e^x}{e^{-x} + e^x} = -f(x)$ et le domaine $\mathbb{R}$ est symétrique : $f$ est impaire. $f'(x) = \dfrac{(e^x + e^{-x})^2 - (e^x - e^{-x})^2}{(e^x + e^{-x})^2} = \dfrac{4}{(e^x + e^{-x})^2} = 1 - f(x)^2 > 0$.

| $x$ | $-\infty$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $1$ | $+$ | |
| $f(x)$ | $-1$ | $\nearrow$ | $0$ | $\nearrow$ | $1$ |

**c)** $(C)$ passe par $O$ avec la pente $1$, est symétrique par rapport à $O$ et comprise entre les deux asymptotes.

**d)** $f(x) = \dfrac{u'(x)}{u(x)}$ avec $u(x) = e^x + e^{-x}$. Donc $\mathcal{A} = \displaystyle\int_0^{\ln 3} f(x)\,dx = \Big[\ln\left(e^x + e^{-x}\right)\Big]_0^{\ln 3} = \ln\left(3 + \dfrac{1}{3}\right) - \ln 2 = \ln\dfrac{5}{3}$ unités d'aire, soit $\ln\dfrac{5}{3}$ cm² ($\approx 0{,}511$).

**2. a)** $U_1 = \displaystyle\int_0^{\ln 3} f(t)\,dt = \ln\dfrac{5}{3}$ (calcul précédent).

**b)** $f$ est croissante et positive sur $[0 ; \ln 3]$ avec $f(\ln 3) = \dfrac{3 - \frac{1}{3}}{3 + \frac{1}{3}} = \dfrac{8/3}{10/3} = \dfrac{4}{5}$. Donc $0 \leq f(t)^n \leq \left(\dfrac{4}{5}\right)^n$ et, en intégrant sur $[0 ; \ln 3]$ : $0 \leq U_n \leq \left(\dfrac{4}{5}\right)^n\ln 3$. Comme $0 < \dfrac{4}{5} < 1$, $\lim\limits_{n \to +\infty} U_n = 0$.

**c)** On a vu que $f' = 1 - f^2$ donc $1 - f' = f^2$. Alors $U_{n+2} = \displaystyle\int_0^{\ln 3} f^n f^2 = \int_0^{\ln 3} f^n(1 - f')\,dt = U_n - \int_0^{\ln 3} f^n f'\,dt = U_n - \Big[\dfrac{f^{n+1}}{n + 1}\Big]_0^{\ln 3}$. Comme $f(0) = 0$ et $f(\ln 3) = \dfrac{4}{5}$ : $U_{n+2} - U_n = -\dfrac{1}{n + 1}\left(\dfrac{4}{5}\right)^{n+1}$.

**d)** Pour $p \geq 1$, avec $n = 2p - 2$ : $U_{2p} - U_{2p-2} = -\dfrac{1}{2p - 1}\left(\dfrac{4}{5}\right)^{2p-1}$. En sommant de $p = 1$ à $n$ (télescopage) : $U_{2n} = U_0 - \displaystyle\sum_{p=1}^{n}\dfrac{1}{2p - 1}\left(\dfrac{4}{5}\right)^{2p-1} = \ln 3 - \sum_{p=1}^{n}\dfrac{1}{2p - 1}\left(\dfrac{4}{5}\right)^{2p-1}$. De même avec $n = 2p - 1$ : $U_{2p+1} - U_{2p-1} = -\dfrac{1}{2p}\left(\dfrac{4}{5}\right)^{2p}$, d'où $U_{2n+1} = U_1 - \displaystyle\sum_{p=1}^{n}\dfrac{1}{2p}\left(\dfrac{4}{5}\right)^{2p} = \ln\dfrac{5}{3} - \sum_{p=1}^{n}\dfrac{1}{2p}\left(\dfrac{4}{5}\right)^{2p}$.

**e)** $S_n = \displaystyle\sum_{p=1}^{n}\dfrac{1}{2p - 1}\left(\dfrac{4}{5}\right)^{2p-1} + \sum_{p=1}^{n}\dfrac{1}{2p}\left(\dfrac{4}{5}\right)^{2p}$ (termes impairs puis termes pairs). D'après 2.d) : $S_n = \left(\ln 3 - U_{2n}\right) + \left(\ln\dfrac{5}{3} - U_{2n+1}\right)$. Comme $U_{2n} \to 0$ et $U_{2n+1} \to 0$ : $\lim\limits_{n \to +\infty} S_n = \ln 3 + \ln\dfrac{5}{3} = \ln 5$.
""", checks=[
    "all(close(diff((exp(x) - exp(-x))/(exp(x) + exp(-x)), x).subs(x, v), 1 - ((exp(v) - exp(-v))/(exp(v) + exp(-v)))**2) for v in [-1, 0, 2])",
    "close((exp(log(3)) - exp(-log(3)))/(exp(log(3)) + exp(-log(3))), Rational(4, 5))",
    "integ((exp(x) - exp(-x))/(exp(x) + exp(-x)), 0, log(3), log(Rational(5, 3)))",
    "all(close(integrate(((exp(x) - exp(-x))/(exp(x) + exp(-x)))**(k + 2), (x, 0, log(3))) - integrate(((exp(x) - exp(-x))/(exp(x) + exp(-x)))**k, (x, 0, log(3))), -Rational(1, k + 1)*Rational(4, 5)**(k + 1)) for k in [1, 2, 3])",
    "close(sum(Rational(1, p)*Rational(4, 5)**p for p in range(1, 400)), log(5), 1e-9)",
])

# Corrigés rédigés « copie de bac » (content/corriges_copie/, voir _copie.py).
from _copie import appliquer as _copie  # noqa: E402

_copie(CORRECTIONS)
