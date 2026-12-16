"""Corrections — maths série C, session normale 2000 (exercice 1 et problème).

Rédigées ici (le corrigé de l'IPN ne couvre pas tout le problème), puis contrôlées
par calcul formel : voir CHECKS.
"""
from enonces_c_2000_sn import ENONCES as _E

CORRECTIONS: dict[str, dict] = {}
CHECKS: dict[str, list[str]] = {}


def _add(eid, correction, note="", checks=None):
    CORRECTIONS[eid] = {"enonce": _E[eid]["enonce"], "correction": correction.strip() + "\n", "note": note}
    CHECKS[eid] = list(checks or [])


_add("bac-c-2000-sn-math-ex1", r"""
**1°)** Pour $x$ réel : $f(x) = (x^4 + 4x^3 + 6x^2 + 6x + 3) - 2i(x + 1)$. $f(x) = 0$ impose que la partie imaginaire soit nulle, donc $x = -1$ ; et la partie réelle vaut alors $1 - 4 + 6 - 6 + 3 = 0$. La seule racine réelle est donc $z_0 = -1$.

Par division (ou identification) :

$$f(z) = (z + 1)\,Q(z) \quad\text{avec}\quad Q(z) = z^3 + 3z^2 + 3z + 3 - 2i.$$

(On vérifie : $(z + 1)(z^3 + 3z^2 + 3z + 3 - 2i) = z^4 + 4z^3 + 6z^2 + (6 - 2i)z + 3 - 2i$.)

**2°)** $Q(i) = i^3 + 3i^2 + 3i + 3 - 2i = -i - 3 + 3i + 3 - 2i = 0$.

On remarque que $Q(z) = (z + 1)^3 + 2 - 2i$. Les solutions de $Q(z) = 0$ vérifient $(z + 1)^3 = -2 + 2i = 2\sqrt{2}\,e^{i\frac{3\pi}{4}}$, donc $z + 1 = \sqrt{2}\,e^{i\left(\frac{\pi}{4} + \frac{2k\pi}{3}\right)}$ avec $k \in \{0;1;2\}$ :

- $k = 0$ : $z + 1 = \sqrt{2}\,e^{i\frac{\pi}{4}} = 1 + i$, d'où $z_1 = i$ (on retrouve la racine du début) ;
- $k = 1$ : $z + 1 = \sqrt{2}\,e^{i\frac{11\pi}{12}}$, d'où $z_2 = -\dfrac{3 + \sqrt{3}}{2} + i\,\dfrac{\sqrt{3} - 1}{2}$ ;
- $k = 2$ : $z + 1 = \sqrt{2}\,e^{-i\frac{5\pi}{12}}$, d'où $z_3 = \dfrac{\sqrt{3} - 3}{2} - i\,\dfrac{\sqrt{3} + 1}{2}$.

(On a utilisé $\cos\frac{11\pi}{12} = -\frac{\sqrt{6} + \sqrt{2}}{4}$ et $\sin\frac{11\pi}{12} = \frac{\sqrt{6} - \sqrt{2}}{4}$.)

Les solutions de $f(z) = 0$ sont $-1$, $i$, $z_2$ et $z_3$.

**3°)** Pour $k = 1, 2, 3$ : $z_k - z_0 = z_k + 1 = \sqrt{2}\,e^{i\theta_k}$, avec $\theta_1 = \dfrac{\pi}{4}$, $\theta_2 = \dfrac{\pi}{4} + \dfrac{2\pi}{3}$ et $\theta_3 = \dfrac{\pi}{4} + \dfrac{4\pi}{3}$.

Donc $M_0M_1 = M_0M_2 = M_0M_3 = \sqrt{2}$ : les trois points sont sur le cercle de centre $M_0$ et de rayon $\sqrt{2}$. De plus $z_2 - z_0 = e^{i\frac{2\pi}{3}}(z_1 - z_0)$ et $z_3 - z_0 = e^{i\frac{2\pi}{3}}(z_2 - z_0)$ : on passe de $M_1$ à $M_2$, puis de $M_2$ à $M_3$, par la rotation de centre $M_0$ et d'angle $\dfrac{2\pi}{3}$. Les côtés $M_1M_2$, $M_2M_3$ et $M_3M_1$ sont donc égaux : le triangle $M_1M_2M_3$ est équilatéral, de centre $M_0$.

Comme dans un triangle équilatéral le centre du cercle circonscrit est aussi le centre de gravité, $M_0$ est le centre de gravité. Vérification : $z_1 + z_2 + z_3 = -3$ (somme des racines de $Q$), donc $\dfrac{z_1 + z_2 + z_3}{3} = -1 = z_0$.

Figure : $M_0(-1;0)$, $M_1(0;1)$, $M_2(-2{,}37;0{,}37)$, $M_3(-0{,}63;-1{,}37)$, sur le cercle de centre $M_0$ et de rayon $\sqrt{2}$.
""", checks=[
    "expand((z + 1)*(z**3 + 3*z**2 + 3*z + 3 - 2*I)) == expand(z**4 + 4*z**3 + 6*z**2 + (6 - 2*I)*z + 3 - 2*I)",
    "expand((z + 1)**3 + 2 - 2*I) == expand(z**3 + 3*z**2 + 3*z + 3 - 2*I)",
    "close(((z + 1)**3 + 2 - 2*I).subs(z, -(3 + sqrt(3))/2 + I*(sqrt(3) - 1)/2), 0) and close(((z + 1)**3 + 2 - 2*I).subs(z, (sqrt(3) - 3)/2 - I*(sqrt(3) + 1)/2), 0)",
    "close(I + (-(3 + sqrt(3))/2 + I*(sqrt(3) - 1)/2) + ((sqrt(3) - 3)/2 - I*(sqrt(3) + 1)/2), -3)",
    "close(Abs(I - (-(3 + sqrt(3))/2 + I*(sqrt(3) - 1)/2)), sqrt(6)) and close(Abs(I - ((sqrt(3) - 3)/2 - I*(sqrt(3) + 1)/2)), sqrt(6))",
])

_add("bac-c-2000-sn-math-ex3", r"""
**Partie A**

**1) a)** $f_0(x) = \dfrac{1}{1 + e^{-x}}$, définie sur $\mathbb{R}$. $f_0'(x) = \dfrac{e^{-x}}{(1 + e^{-x})^2} > 0$ : $f_0$ est strictement croissante. $\lim\limits_{x \to -\infty} f_0(x) = 0$ (car $e^{-x} \to +\infty$) et $\lim\limits_{x \to +\infty} f_0(x) = 1$.

| $x$ | $-\infty$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f_0'(x)$ | | $+$ | $\frac{1}{4}$ | $+$ | |
| $f_0(x)$ | $0$ | ↗ | $\frac{1}{2}$ | ↗ | $1$ |

**b)** $f_0(-x) + f_0(x) = \dfrac{1}{1 + e^{x}} + \dfrac{e^x}{e^x + 1} = 1$ : le point $\Omega\left(0;\dfrac{1}{2}\right)$ est centre de symétrie de $(C_0)$. Asymptotes $y = 0$ en $-\infty$ et $y = 1$ en $+\infty$ ; tangente en $\Omega$ : $y = \dfrac{1}{4}x + \dfrac{1}{2}$.

$f_1(x) = \dfrac{e^{-x}}{1 + e^{-x}} = \dfrac{1}{e^x + 1} = f_0(-x)$ : $(C_1)$ est la symétrique de $(C_0)$ par rapport à l'axe des ordonnées.

**2) a)** En multipliant numérateur et dénominateur par $e^x$ : $f_0(x) = \dfrac{e^x}{e^x + 1}$.

$f_0(x) + f_1(x) = \dfrac{1 + e^{-x}}{1 + e^{-x}} = 1$, donc $U_0 + U_1 = \displaystyle\int_0^1 1\,dx = 1$.

**b)** Pour $n \geq 2$ : $f_n(x) + f_{n-1}(x) = \dfrac{e^{-(n-1)x}(e^{-x} + 1)}{1 + e^{-x}} = e^{-(n-1)x}$, donc

$$U_n + U_{n-1} = \int_0^1 e^{-(n-1)x}\,dx = \left[\frac{-e^{-(n-1)x}}{n - 1}\right]_0^1 = \frac{1 - e^{1-n}}{n - 1}.$$

**c)** $U_0 = \displaystyle\int_0^1 \frac{e^x}{e^x + 1}\,dx = \big[\ln(e^x + 1)\big]_0^1 = \ln\frac{1 + e}{2}$, donc $U_1 = 1 - \ln\dfrac{1 + e}{2} \approx 0{,}38$.

Avec b) pour $n = 2$ : $U_2 = (1 - e^{-1}) - U_1 = \ln\dfrac{1 + e}{2} - \dfrac{1}{e} \approx 0{,}25$.

**d)** Pour $x \in [0;1]$ : $1 + e^{-x} \geq 1$, donc $0 < f_n(x) \leq e^{-nx}$. Pour $n \geq 1$ :

$$0 \leq U_n \leq \int_0^1 e^{-nx}\,dx = \frac{1 - e^{-n}}{n} \leq \frac{1}{n}.$$

Par encadrement, $(U_n)$ converge et $\lim U_n = 0$.

**Partie B**

**1) a)** $x \mapsto \sqrt{1 - x}$ est continue sur $[0;1]$ et dérivable sur $[0;1[$ ; les autres fonctions en jeu sont dérivables sur $\mathbb{R}$. Donc $g_n$ est continue sur $[0;1]$ et dérivable sur $[0;1[$.

En $1$ : $f_n$ est dérivable et $\dfrac{h_n(x) - h_n(1)}{x - 1} = \dfrac{x^n\sqrt{1 - x}}{x - 1} = -\dfrac{x^n}{\sqrt{1 - x}} \to -\infty$ quand $x \to 1^-$. Donc $g_n = f_n + h_n$ n'est pas dérivable à gauche en $1$ (demi-tangente verticale).

**b)** Pour $n \neq 0$ : $\dfrac{1}{1 + e^{-x}} + \dfrac{1}{1 + e^x} = \dfrac{e^x}{e^x + 1} + \dfrac{1}{1 + e^x} = 1$, donc les termes en $x^n\sqrt{1 - x}$ donnent $h_n(x)$. Et $\dfrac{e^{-(n-1)x}}{1 + e^x} = \dfrac{e^{-nx}e^x}{e^x(e^{-x} + 1)} = f_n(x)$. Ainsi $g_n = f_n + h_n$.

Pour $n = 0$ : $h_0(x) = \sqrt{1 - x}$ et $f_0(x) = \dfrac{1}{1 + e^{-x}}$, donc $g_0 = f_0 + h_0$.

**2) a)** Cas $n = 0$ : $h_0(x) = \sqrt{1 - x}$, $h_0'(x) = -\dfrac{1}{2\sqrt{1 - x}} < 0$ ; $h_0$ décroît de $h_0(0) = 1$ à $h_0(1) = 0$.

Cas $n \geq 1$ : sur $]0;1[$,

$$h_n'(x) = nx^{n-1}\sqrt{1 - x} - \frac{x^n}{2\sqrt{1 - x}} = \frac{x^{n-1}\big(2n - (2n + 1)x\big)}{2\sqrt{1 - x}},$$

du signe de $2n - (2n + 1)x$. Avec $a_n = \dfrac{2n}{2n + 1}$ :

| $x$ | $0$ | | $a_n$ | | $1$ |
|---|---|---|---|---|---|
| $h_n'(x)$ | | $+$ | $0$ | $-$ | ‖ |
| $h_n(x)$ | $0$ | ↗ | $\dfrac{a_n^{\,n}}{\sqrt{2n + 1}}$ | ↘ | $0$ |

(car $\sqrt{1 - a_n} = \dfrac{1}{\sqrt{2n + 1}}$).

**b)** $(A_0)$ : arc de parabole couchée, de $(0;1)$ à $(1;0)$, tangente verticale en $(1;0)$. $(A_1)$ : part de l'origine, maximum $\left(\frac{2}{3};\frac{2\sqrt{3}}{9}\right) \approx (0{,}67;0{,}38)$, revient en $(1;0)$ verticalement. $(A_2)$ : part de l'origine avec une tangente horizontale, maximum $\left(\frac{4}{5};\frac{16}{25\sqrt{5}}\right) \approx (0{,}8;0{,}29)$, revient en $(1;0)$ verticalement.

**3) a)** Pour $n \geq 1$, on intègre par parties avec $u = x^n$ et $v' = \sqrt{1 - x}$, $u' = nx^{n-1}$ et $v = -\dfrac{2}{3}(1 - x)^{3/2}$ :

$$J_n = \left[-\frac{2}{3}x^n(1 - x)^{3/2}\right]_0^1 + \frac{2n}{3}\int_0^1 x^{n-1}(1 - x)\sqrt{1 - x}\,dx = \frac{2n}{3}(J_{n-1} - J_n).$$

D'où $J_n\left(1 + \dfrac{2n}{3}\right) = \dfrac{2n}{3}J_{n-1}$, soit $J_n = \dfrac{2n}{2n + 3}J_{n-1}$.

**b)** $J_0 = \displaystyle\int_0^1 \sqrt{1 - x}\,dx = \left[-\frac{2}{3}(1 - x)^{3/2}\right]_0^1 = \frac{2}{3}$. En multipliant les relations de a) :

$$J_n = \frac{2}{3} \times \frac{2 \times 4 \times \cdots \times 2n}{5 \times 7 \times \cdots \times (2n + 3)} = \frac{2^{2n+2}\,n!\,(n + 1)!}{(2n + 3)!}.$$

(Par exemple $J_1 = \dfrac{4}{15}$ et $J_2 = \dfrac{16}{105}$.)

**c)** $g_n = f_n + h_n$, donc $I_n = U_n + J_n$. Pour $n \geq 2$, avec A.2 b) :

$$I_n + I_{n-1} = \frac{1 - e^{1-n}}{n - 1} + J_n + J_{n-1}.$$

Pour $n = 1$ : $I_1 + I_0 = U_1 + U_0 + J_1 + J_0 = 1 + \dfrac{4}{15} + \dfrac{2}{3} = \dfrac{29}{15}$.

**d)** Sur $[0;1]$, $0 \leq \sqrt{1 - x} \leq 1$, donc $0 \leq h_n(x) \leq x^n$ et $J_n \leq \displaystyle\int_0^1 x^n\,dx = \frac{1}{n + 1}$.

**e)** Pour $n > 1$ : $I_{n-1} \geq 0$ ($g_{n-1} \geq 0$), donc avec c) et d) :

$$I_n \leq I_n + I_{n-1} \leq \frac{1 - e^{1-n}}{n - 1} + \frac{1}{n + 1} + \frac{1}{n} \leq \frac{1 - e^{1-n}}{n - 1} + \frac{2}{n - 1} = \frac{3 - e^{1-n}}{n - 1}.$$
""", checks=[
    "same(exp(-x)/(1 + exp(-x)) + 1/(1 + exp(-x)), 1 + 0*x)",
    "integ(exp(-2*x)/(1 + exp(-x)) + exp(-x)/(1 + exp(-x)), 0, 1, 1 - exp(-1))",
    "integ(1/(1 + exp(-x)), 0, 1, log((1 + E)/2))",
    "integ(exp(-2*x)/(1 + exp(-x)), 0, 1, log((1 + E)/2) - exp(-1))",
    "same(x**3*sqrt(1 - x)/(1 + exp(-x)) + (x**3*sqrt(1 - x) + exp(-2*x))/(1 + exp(x)), exp(-3*x)/(1 + exp(-x)) + x**3*sqrt(1 - x), points=(0.1, 0.3, 0.5, 0.8))",
    "same(D(x**3*sqrt(1 - x)), x**2*(6 - 7*x)/(2*sqrt(1 - x)), points=(0.1, 0.3, 0.5, 0.8))",
    "all(integrate(x**k*sqrt(1 - x), (x, 0, 1)) == 2**(2*k + 2)*factorial(k)*factorial(k + 1)/factorial(2*k + 3) for k in range(6))",
    "all(integrate(x**k*sqrt(1 - x), (x, 0, 1)) == Rational(2*k, 2*k + 3)*integrate(x**(k - 1)*sqrt(1 - x), (x, 0, 1)) for k in range(1, 6))",
])
