"""Corrections — maths série C, session normale 2010 (exercices 1 à 3).

Rédigées d'après le corrigé du recueil d'annales C, puis contrôlées par calcul formel.
"""
from enonces_c_2010_sn import ENONCES as _E

CORRECTIONS: dict[str, dict] = {}
CHECKS: dict[str, list[str]] = {}


def _add(eid, correction, note="", checks=None):
    CORRECTIONS[eid] = {"enonce": _E[eid]["enonce"], "correction": correction.strip() + "\n", "note": note}
    CHECKS[eid] = list(checks or [])


_add("bac-c-2010-sn-math-ex1", r"""
**1. a)** $f'(x) = e^x - 1$, qui s'annule en $0$. $f$ est décroissante sur $]-\infty ; 0]$ et croissante sur $[0 ; +\infty[$, avec $f(0) = 0$ (minimum). $\lim\limits_{x \to -\infty} f(x) = +\infty$ (car $e^x \to 0$ et $-x - 1 \to +\infty$) et $\lim\limits_{x \to +\infty} f(x) = +\infty$.

| $x$ | $-\infty$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $+\infty$ | $\searrow$ | $0$ | $\nearrow$ | $+\infty$ |

**b)** Le minimum de $f$ est $0$, donc $f(x) \geq 0$ : $e^x \geq x + 1$ pour tout réel $x$.

**2. a)** Pour $x > -1$, $1 + x > 0$. Posons $X = \ln(1 + x)$ ; l'inégalité de 1.b) appliquée à $X$ donne $e^X \geq X + 1$, c'est-à-dire $1 + x \geq \ln(1 + x) + 1$, soit $\ln(1 + x) \leq x$.

**b)** Pour $x < 1$, $-x > -1$ : on applique 2.a) à $-x$ : $\ln(1 - x) \leq -x$.

**3. a)** Pour $k \geq 1$, 2.a) avec $x = \dfrac{1}{k}$ donne $\ln\left(1 + \dfrac{1}{k}\right) \leq \dfrac{1}{k}$, soit $\ln(k + 1) - \ln k \leq \dfrac{1}{k}$. En sommant de $k = 1$ à $n$ (télescopage) : $\ln(n + 1) - \ln 1 \leq S_n$, donc $S_n \geq \ln(n + 1)$.

**b)** $\ln(n + 1) \to +\infty$, donc $\lim\limits_{n \to +\infty} S_n = +\infty$.

**4. a)** $U_n - U_{n-1} = S_n - S_{n-1} - \ln n + \ln(n - 1) = \dfrac{1}{n} + \ln\dfrac{n - 1}{n} = \dfrac{1}{n} + \ln\left(1 - \dfrac{1}{n}\right)$. D'après 2.b) avec $x = \dfrac{1}{n} < 1$ : $\ln\left(1 - \dfrac{1}{n}\right) \leq -\dfrac{1}{n}$, donc $U_n - U_{n-1} \leq 0$ : **$(U_n)$ est décroissante**.

**b)** $U_n = S_n - \ln n = \displaystyle\sum_{k=1}^{n-1}\left[\dfrac{1}{k} - \ln\left(1 + \dfrac{1}{k}\right)\right] + \dfrac{1}{n}$ (car $\ln n = \displaystyle\sum_{k=1}^{n-1}\ln\dfrac{k + 1}{k}$). Chaque terme entre crochets est $\geq 0$ d'après 2.a), et le premier ($k = 1$) vaut $1 - \ln 2 > 0$. Donc $U_n \geq 1 - \ln 2 > 0$ : $(U_n)$ est décroissante et minorée, donc **convergente** vers $\gamma \geq 1 - \ln 2 > 0$. Enfin $U_2 = \dfrac{3}{2} - \ln 2 \approx 0{,}81 < 1$ et $(U_n)$ décroît, donc $\gamma \leq U_2 < 1$. Ainsi $0 < \gamma < 1$ ($\gamma \approx 0{,}577$).
""", checks=[
    "all(close(diff(exp(x) - x - 1, x).subs(x, v), exp(v) - 1) for v in [-1, 0, 2])",
    "close(exp(0) - 0 - 1, 0)",
    "close(1 - log(2), 0.3068528194, 1e-9)",
    "close(Rational(3, 2) - log(2), 0.8068528194, 1e-9)",
    "all(close(sum(Rational(1, j) for j in range(1, n + 1)) - log(n) - (sum(Rational(1, j) for j in range(1, n)) - log(n - 1)), Rational(1, n) + log(1 - Rational(1, n))) for n in [2, 3, 10])",
    "close(sum(Rational(1, j) for j in range(1, 5001)) - log(5000), 0.5772, 1e-3)",
])

_add("bac-c-2010-sn-math-ex2", r"""
**1. a)** $P(i) = i^3 - (6\cos\theta + i)i^2 + \left(4 + 5\cos^2\theta + 6i\cos\theta\right)i - \left(4 + 5\cos^2\theta\right)i = -i + 6\cos\theta + i + \left(4 + 5\cos^2\theta\right)i - 6\cos\theta - \left(4 + 5\cos^2\theta\right)i = 0$. Donc $z_0 = i$ est solution.

En développant $(z - i)(z^2 + az + b) = z^3 + (a - i)z^2 + (b - ia)z - ib$ et en identifiant : $a - i = -(6\cos\theta + i)$ donc $a = -6\cos\theta$ ; $-ib = -(4 + 5\cos^2\theta)i$ donc $b = 4 + 5\cos^2\theta$ ; et $b - ia = 4 + 5\cos^2\theta + 6i\cos\theta$ ✓. 
$$P(z) = (z - i)\left(z^2 - 6\cos\theta\,z + 4 + 5\cos^2\theta\right).$$

**b)** Pour $z^2 - 6\cos\theta\,z + 4 + 5\cos^2\theta = 0$ : $\Delta = 36\cos^2\theta - 16 - 20\cos^2\theta = -16\sin^2\theta = (4i\sin\theta)^2$. Donc $z = 3\cos\theta \pm 2i\sin\theta$ : $z_1 = 3\cos\theta + 2i\sin\theta$ et $z_2 = 3\cos\theta - 2i\sin\theta$ (avec $\operatorname{Im} z_1 \geq 0$ quand $\sin\theta \geq 0$).

**2. a)** $z_G = \dfrac{z_0 + z_1 + z_2}{3} = \dfrac{i + 6\cos\theta}{3} = 2\cos\theta + \dfrac{1}{3}i$.

**b)** $G$ a pour coordonnées $\left(2\cos\theta ; \dfrac{1}{3}\right)$ : son ordonnée est constante et son abscisse décrit $[-2 ; 2]$. **$\Gamma$ est le segment** d'extrémités $\left(-2 ; \dfrac{1}{3}\right)$ et $\left(2 ; \dfrac{1}{3}\right)$, porté par la droite $y = \dfrac{1}{3}$.

**3. a)** $M_1$ et $M_2$ ont pour coordonnées $(3\cos\theta ; \pm 2\sin\theta)$ : $\dfrac{x^2}{9} + \dfrac{y^2}{4} = \cos^2\theta + \sin^2\theta = 1$. Réciproquement tout point de cette courbe est atteint. **$\Gamma'$ est l'ellipse d'équation $\dfrac{x^2}{9} + \dfrac{y^2}{4} = 1$.**

**b)** Centre $O$ ; demi-grand axe $a = 3$ (sur $(Ox)$), demi-petit axe $b = 2$ ; sommets $(\pm 3 ; 0)$ et $(0 ; \pm 2)$. $c = \sqrt{9 - 4} = \sqrt{5}$ (foyers $(\pm\sqrt{5} ; 0)$) et l'excentricité est $e = \dfrac{\sqrt{5}}{3}$.
""", checks=[
    "all(close(I**3 - (6*cos(t) + I)*I**2 + (4 + 5*cos(t)**2 + 6*I*cos(t))*I - (4 + 5*cos(t)**2)*I, 0) for t in [0.4, 1.9, 4])",
    "all(close(w**3 - (6*cos(t) + I)*w**2 + (4 + 5*cos(t)**2 + 6*I*cos(t))*w - (4 + 5*cos(t)**2)*I, 0) for t in [0.4, 1.9, 4] for w in [I, 3*cos(t) + 2*I*sin(t), 3*cos(t) - 2*I*sin(t)])",
    "all(close((I + 3*cos(t) + 2*I*sin(t) + 3*cos(t) - 2*I*sin(t))/3, 2*cos(t) + I/3) for t in [0.4, 1.9])",
    "all(close((3*cos(t))**2/9 + (2*sin(t))**2/4, 1) for t in [0.4, 1.9])",
])

_add("bac-c-2010-sn-math-ex3", r"""
**1. a)** $u'(x) = 1 + \dfrac{1}{x} > 0$ : $u$ est strictement croissante sur $]0 ; +\infty[$, avec $\lim\limits_{x \to 0^+} u(x) = -\infty$ et $\lim\limits_{x \to +\infty} u(x) = +\infty$.

| $x$ | $0$ | | $+\infty$ |
|---|---|---|---|
| $u'(x)$ | | $+$ | |
| $u(x)$ | $-\infty$ | $\nearrow$ | $+\infty$ |

**b)** $u$ est continue et strictement croissante sur $]0 ; +\infty[$ : elle réalise une bijection de $]0 ; +\infty[$ sur $\mathbb{R}$.

**c)** $0 \in \mathbb{R}$ admet donc un unique antécédent $\alpha$. $u(1) = -1 < 0$ et $u(2) = \ln 2 > 0$, donc $1 \leq \alpha \leq 2$ ($\alpha \approx 1{,}557$).

**d)** $u(x) < 0$ sur $]0 ; \alpha[$, $u(\alpha) = 0$, $u(x) > 0$ sur $]\alpha ; +\infty[$.

**2. a)** $x^2\ln x \to 0$ quand $x \to 0^+$, donc $f(x) \to 0 = f(0)$ : $f$ est continue à droite en $0$.

**b)** $\dfrac{f(x) - f(0)}{x} = -\dfrac{3}{4}x + 1 - \dfrac{1}{2}x\ln x \to 1$ quand $x \to 0^+$. $f$ est dérivable à droite en $0$ et $f_d'(0) = 1$ : la courbe admet à l'origine une **demi-tangente de pente $1$** (la droite $y = x$).

**c)** $f'(x) = -\dfrac{3}{2}x + 1 - x\ln x - \dfrac{1}{2}x = 1 - 2x - x\ln x$. Or $x\,u\!\left(\dfrac{1}{x}\right) = x\left(\dfrac{1}{x} - 2 + \ln\dfrac{1}{x}\right) = 1 - 2x - x\ln x$ ✓. Comme $x > 0$, $f'(x)$ a le signe de $u\!\left(\dfrac{1}{x}\right)$ : $f'(x) > 0 \iff \dfrac{1}{x} > \alpha \iff x < \dfrac{1}{\alpha}$.

**d)** $f$ est croissante sur $\left]0 ; \dfrac{1}{\alpha}\right]$ et décroissante sur $\left[\dfrac{1}{\alpha} ; +\infty\right[$. $\lim\limits_{x \to +\infty} f(x) = -\infty$ (le terme $-\dfrac{1}{2}x^2\ln x$ domine). On a $f(1) = \dfrac{1}{4} > 0$ et $f(2) = -3 + 2 - 2\ln 2 = -1 - 2\ln 2 < 0$. Sur $\left[\dfrac{1}{\alpha} ; +\infty\right[$ ($\dfrac{1}{\alpha} < 1$), $f$ est continue, strictement décroissante, de maximum $f\left(\dfrac{1}{\alpha}\right) > f(1) > 0$ vers $-\infty$ : elle s'annule une seule fois en $\beta$, et comme $f(1) > 0 > f(2)$, $1 \leq \beta \leq 2$ ($\beta \approx 1{,}193$). Sur $]0 ; \dfrac{1}{\alpha}]$, $f > 0$ (car $f(0) = 0$ et $f$ est croissante), donc il n'y a pas d'autre solution.

| $x$ | $0$ | | $\dfrac{1}{\alpha}$ | | $\beta$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | | $-$ | |
| $f(x)$ | $0$ | $\nearrow$ | max | $\searrow$ | $0$ | $\searrow$ | $-\infty$ |

**e)** La courbe part de $O$ avec la demi-tangente $y = x$, monte jusqu'à son maximum (en $x = \dfrac{1}{\alpha} \approx 0{,}64$, avec $f \approx 0{,}33$), puis décroît, coupe l'axe en $\beta \approx 1{,}19$ et tend vers $-\infty$.

**3. a)** Une primitive de $f$ est $F(x) = \dfrac{x^2}{2} - \dfrac{7}{36}x^3 - \dfrac{x^3\ln x}{6}$. En effet, par parties, $\displaystyle\int x^2\ln x\,dx = \dfrac{x^3\ln x}{3} - \dfrac{x^3}{9}$, donc $\displaystyle\int\left(-\dfrac{1}{2}x^2\ln x\right)dx = -\dfrac{x^3\ln x}{6} + \dfrac{x^3}{18}$, et $\displaystyle\int\left(-\dfrac{3}{4}x^2 + x\right)dx = -\dfrac{x^3}{4} + \dfrac{x^2}{2}$ ; la somme donne $F$ (car $-\dfrac{1}{4} + \dfrac{1}{18} = -\dfrac{7}{36}$). Ainsi
$$I_n = F(\beta) - F\left(\dfrac{1}{n}\right) = F(\beta) - \dfrac{1}{2n^2} + \dfrac{7}{36n^3} - \dfrac{\ln n}{6n^3}.$$
Avec $f(\beta) = 0$, on a $\ln\beta = \dfrac{2}{\beta} - \dfrac{3}{2}$ et donc $F(\beta) = \dfrac{\beta^2}{6} + \dfrac{\beta^3}{18}$.

**b)** Quand $n \to +\infty$, $\dfrac{1}{2n^2} \to 0$, $\dfrac{7}{36n^3} \to 0$ et $\dfrac{\ln n}{6n^3} \to 0$ : $\lim\limits_{n \to +\infty} I_n = F(\beta) = \dfrac{\beta^2}{6} + \dfrac{\beta^3}{18} \approx 0{,}33$. C'est l'**aire** (en cm²) du domaine limité par $(C)$, l'axe des abscisses et la droite $x = \beta$ (la fonction $f$ est positive sur $[0 ; \beta]$).
""", checks=[
    "close(1 - 2 + log(1), -1) and close(2 - 2 + log(2), log(2))",
    "all(close(diff(-Rational(3, 4)*x**2 + x - x**2*log(x)/2, x).subs(x, v), v*(1/v - 2 + log(1/v))) for v in [0.3, 1, 2])",
    "close(nsolve(x - 2 + log(x), x, 1.5), 1.5571, 1e-3)",
    "close(-Rational(3, 4) + 1, Rational(1, 4)) and close(-3 + 2 - 2*log(2), -1 - 2*log(2))",
    "all(close(diff(x**2/2 - Rational(7, 36)*x**3 - x**3*log(x)/6, x).subs(x, v), -Rational(3, 4)*v**2 + v - v**2*log(v)/2) for v in [0.5, 1, 2])",
    "close(nsolve(-Rational(3, 4)*x**2 + x - x**2*log(x)/2, x, 1.5), 1.19299, 1e-4)",
    "close(integrate(-Rational(3, 4)*x**2 + x - x**2*log(x)/2, (x, 0, nsolve(-Rational(3, 4)*x**2 + x - x**2*log(x)/2, x, 1.5))), nsolve(-Rational(3, 4)*x**2 + x - x**2*log(x)/2, x, 1.5)**2/6 + nsolve(-Rational(3, 4)*x**2 + x - x**2*log(x)/2, x, 1.5)**3/18, 1e-6)",
])

# Corrigés rédigés « copie de bac » (content/corriges_copie/, voir _copie.py).
from _copie import appliquer as _copie  # noqa: E402

_copie(CORRECTIONS)
