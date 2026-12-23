"""Corrections — maths série C, session complémentaire 2010 (exercices 1 à 4).

Rédigées d'après le corrigé du recueil d'annales C, puis contrôlées par calcul formel.
"""
from enonces_c_2010_sc import ENONCES as _E

CORRECTIONS: dict[str, dict] = {}
CHECKS: dict[str, list[str]] = {}


def _add(eid, correction, note="", checks=None):
    CORRECTIONS[eid] = {"enonce": _E[eid]["enonce"], "correction": correction.strip() + "\n", "note": note}
    CHECKS[eid] = list(checks or [])


_add("bac-c-2010-sc-math-ex1", r"""
**1. a)** La fonction $x \mapsto x^ne^x$ est continue sur $\mathbb{R}$, donc intégrable sur tout intervalle $[0 ; t]$ (ou $[t ; 0]$) : $G_n(t)$ existe. $G_0(t) = \Big[e^x\Big]_0^t = e^t - 1$. Par parties ($u = x$, $v' = e^x$) : $G_1(t) = \Big[xe^x\Big]_0^t - \displaystyle\int_0^t e^x\,dx = te^t - e^t + 1$.

**b)** Pour $t \geq 0$ et $x \in [0 ; t]$ : $1 \leq e^x \leq e^t$, donc $x \leq xe^x \leq xe^t$ (car $x \geq 0$). En intégrant : $\dfrac{t^2}{2} \leq G_1(t) \leq \dfrac{t^2}{2}e^t$.

**c)** Pour $t \leq 0$, $G_1(t) = -\displaystyle\int_t^0 xe^x\,dx = \displaystyle\int_t^0 (-x)e^x\,dx$, avec $-x \geq 0$ sur $[t ; 0]$ et $e^t \leq e^x \leq 1$ : $(-x)e^t \leq (-x)e^x \leq -x$. En intégrant : $e^t\dfrac{t^2}{2} \leq G_1(t) \leq \dfrac{t^2}{2}$.

**d)** Pour $t \neq 0$ : $\dfrac{te^t - e^t + 1}{t(e^t - 1)} = \dfrac{G_1(t)}{t^2}\times\dfrac{t}{e^t - 1}$. D'après b) et c), $\dfrac{G_1(t)}{t^2}$ est compris entre $\dfrac{1}{2}$ et $\dfrac{1}{2}e^t$ (ou entre $\dfrac{1}{2}e^t$ et $\dfrac{1}{2}$), qui tendent vers $\dfrac{1}{2}$ quand $t \to 0$ : $\dfrac{G_1(t)}{t^2} \to \dfrac{1}{2}$. Comme $\dfrac{e^t - 1}{t} \to 1$, la limite cherchée vaut **$\dfrac{1}{2}$**.

**2. a)** Par parties ($u = x^n$, $v' = e^x$) : $G_n(t) = \Big[x^ne^x\Big]_0^t - n\displaystyle\int_0^t x^{n-1}e^x\,dx = t^ne^t - nG_{n-1}(t)$. En $t = 1$ : $I_n = e - nI_{n-1}$, avec $I_0 = G_0(1) = e - 1$.

**b)** Sur $[0 ; 1]$, $x^ne^x \geq 0$ donc $I_n \geq 0$, et $x^{n+1} \leq x^n$ donc $I_{n+1} \leq I_n$ : $(I_n)$ est positive et décroissante, donc **convergente**.

**c)** Sur $[0 ; 1]$, $1 \leq e^x \leq e$, donc $x^n \leq x^ne^x \leq ex^n$ et $\dfrac{1}{n + 1} \leq I_n \leq \dfrac{e}{n + 1}$. Par le théorème des gendarmes, $\lim\limits_{n \to +\infty} I_n = 0$.
""", checks=[
    "integ(x*exp(x), 0, 3, 3*exp(3) - exp(3) + 1)",
    "integ(x*exp(x), 0, -2, -2*exp(-2) - exp(-2) + 1)",
    "all(close(integrate(x**k*exp(x), (x, 0, 1)), E - k*integrate(x**(k - 1)*exp(x), (x, 0, 1))) for k in range(1, 6))",
    "lim((x*exp(x) - exp(x) + 1)/(x*(exp(x) - 1)), 0, Rational(1, 2))",
])

_add("bac-c-2010-sc-math-ex2", r"""
**1. a)** $(1 + i)^2 = 2i$ et $(1 + i)^3 = 2i(1 + i) = -2 + 2i$. $P(1 + i) = -2 + 2i - (4 + 6i)(2i) + (-6 + 16i)(1 + i) + 12 - 4i = -2 + 2i - 8i + 12 - 6 - 6i + 16i - 16 + 12 - 4i = 0$.

**b)** $(z - 1 - i)(z^2 + az + b) = z^3 + (a - 1 - i)z^2 + (b - (1 + i)a)z - (1 + i)b$. En identifiant : $a - 1 - i = -4 - 6i$ donc $a = -3 - 5i$ ; $-(1 + i)b = 12 - 4i$ donc $b = \dfrac{-12 + 4i}{1 + i} = \dfrac{(-12 + 4i)(1 - i)}{2} = \dfrac{-8 + 16i}{2} = -4 + 8i$ ; et $b - (1 + i)a = -4 + 8i + (1 + i)(3 + 5i) = -4 + 8i - 2 + 8i = -6 + 16i$ ✓.

**c)** Pour $z^2 - (3 + 5i)z - 4 + 8i = 0$ : $\Delta = (3 + 5i)^2 - 4(-4 + 8i) = -16 + 30i + 16 - 32i = -2i = (1 - i)^2$. Donc $z = \dfrac{3 + 5i \pm (1 - i)}{2}$, soit $z = 2 + 2i$ ou $z = 1 + 3i$.
$$\mathcal{S} = \{1 + i\ ;\ 2 + 2i\ ;\ 1 + 3i\}.$$

**2. a)** Modules : $|1 + i| = \sqrt{2}$, $|2 + 2i| = 2\sqrt{2}$, $|1 + 3i| = \sqrt{10}$, avec $\sqrt{2} < 2\sqrt{2} < \sqrt{10}$ : **$A(1 + i)$, $B(2 + 2i)$, $C(1 + 3i)$**. $\overrightarrow{AB} = 1 + i$, $\overrightarrow{BC} = -1 + i$, $\overrightarrow{AC} = 2i$ : $AB = BC = \sqrt{2}$ et $AC^2 = 4 = AB^2 + BC^2$. Le triangle $ABC$ est **rectangle isocèle en $B$**.

**b)** Une similitude directe de centre $A$ envoyant $C$ sur $B$ ($C \neq A$) est unique : son rapport complexe est $\dfrac{z_B - z_A}{z_C - z_A}$.

**c)** $k = \dfrac{z_B - z_A}{z_C - z_A} = \dfrac{1 + i}{2i} = \dfrac{(1 + i)(-i)}{2} = \dfrac{1 - i}{2}$. L'expression est $z' - z_A = k(z - z_A)$, soit $z' = \dfrac{1 - i}{2}z + (1 + i)\left(1 - \dfrac{1 - i}{2}\right) = \dfrac{1 - i}{2}z + \dfrac{(1 + i)^2}{2} = \dfrac{1 - i}{2}z + i$. Le **rapport** est $|k| = \dfrac{\sqrt{2}}{2}$ et un **angle** est $\arg k = -\dfrac{\pi}{4}$.

**3. a)** $f$ a la même expression que $s$ : **$f = s$ est la similitude directe de centre $A(1 + i)$, de rapport $\dfrac{\sqrt{2}}{2}$ et d'angle $-\dfrac{\pi}{4}$**.

**b)** $M_0 = C$, $M_1 = f(C) = B$. De proche en proche $z_{n+1} - z_A = k(z_n - z_A)$, donc $z_n - z_A = k^n(z_C - z_A) = 2ik^n$. Le triangle $AM_nM_{n+1}$ est l'image du triangle $AM_0M_1 = ACB$ par $f^n$ : il est donc **rectangle isocèle en $M_{n+1}$**.

**c)** $M_nM_{n+1} = |z_{n+1} - z_n| = |k - 1|\,|z_n - z_A| = \dfrac{\sqrt{2}}{2}\times 2\left(\dfrac{\sqrt{2}}{2}\right)^n = 2\left(\dfrac{\sqrt{2}}{2}\right)^{n+1}$ (car $|k - 1| = \left|\dfrac{-1 - i}{2}\right| = \dfrac{\sqrt{2}}{2}$). Donc, avec $q = \dfrac{\sqrt{2}}{2}$ : $S_n = 2\displaystyle\sum_{k=0}^{n} q^{k+1} = 2q\,\dfrac{1 - q^{n+1}}{1 - q} = \left(2 + 2\sqrt{2}\right)\left(1 - \left(\dfrac{\sqrt{2}}{2}\right)^{n+1}\right)$ (car $\dfrac{2q}{1 - q} = \dfrac{2\sqrt{2}}{2 - \sqrt{2}} = 2 + 2\sqrt{2}$).

**d)** Comme $0 < q < 1$, $q^{n+1} \to 0$ et $\lim\limits_{n \to +\infty} S_n = 2 + 2\sqrt{2}$. La ligne polygonale $M_0M_1M_2\ldots$ s'enroule en spirale vers $A$ et sa **longueur totale est finie**, égale à $2 + 2\sqrt{2}$.
""", checks=[
    "close((1 + I)**3 - (4 + 6*I)*(1 + I)**2 + (-6 + 16*I)*(1 + I) + 12 - 4*I, 0)",
    "all(close(w**3 - (4 + 6*I)*w**2 + (-6 + 16*I)*w + 12 - 4*I, 0) for w in [1 + I, 2 + 2*I, 1 + 3*I])",
    "close(((3 + 5*I)**2 - 4*(-4 + 8*I)) - (1 - I)**2, 0)",
    "close((1 + I)/(2*I) - (1 - I)/2, 0)",
    "close((1 - I)/2*(1 + I) + I, 1 + I)",
    "close(sum(abs((1 - I)/2*(2*I*((1 - I)/2)**j) - 2*I*((1 - I)/2)**j) for j in range(0, 60)), 2 + 2*sqrt(2), 1e-6)",
    "all(close(2*(sqrt(2)/2)*(1 - (sqrt(2)/2)**(m + 1))/(1 - sqrt(2)/2), (2 + 2*sqrt(2))*(1 - (sqrt(2)/2)**(m + 1))) for m in [0, 3])",
])

_add("bac-c-2010-sc-math-ex4", r"""
**I. 1.** Le discriminant de $2x^2 + 3x + 2$ est $9 - 16 = -7 < 0$ : le numérateur est strictement positif, et $x + 1 > 0$ pour $x > -1$, donc $g(x) > 0$.

**2.** $2x^2 + 3x + 2 = (x + 1)(2x + 1) + 1$, donc $g(x) = 2x + 1 + \dfrac{1}{x + 1}$ : **$a = 2$, $b = 1$, $c = 1$**.

**3.** Les primitives de $g$ sont $x^2 + x + \ln(x + 1) + k$ ; $G(0) = k = 1$ donc $G(x) = x^2 + x + 1 + \ln(x + 1)$. On remarque que **$G = f$**, donc $f' = g$.

**II. 1. a)** Quand $x \to -1^+$, $\ln(x + 1) \to -\infty$ et $x^2 + x + 1 \to 1$ : $\lim\limits_{x \to -1^+} f(x) = -\infty$ (asymptote verticale $x = -1$). En $+\infty$ : $f(x) \to +\infty$ et $\dfrac{f(x)}{x} = x + 1 + \dfrac{1}{x} + \dfrac{\ln(x + 1)}{x} \to +\infty$ : branche parabolique de direction $(Oy)$.

**b)** $f'(x) = g(x) > 0$ sur $]-1 ; +\infty[$ : $f$ est strictement croissante.

| $x$ | $-1$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | | $+$ | |
| $f(x)$ | $-\infty$ | $\nearrow$ | $+\infty$ |

**2. a)** $f$ est continue et strictement croissante sur $I$ : elle réalise une bijection de $I$ sur $J = \mathbb{R}$.

**b)** $0 \in J$ a un unique antécédent $\alpha$. $f(-0{,}53) \approx -0{,}0041 < 0$ et $f(-0{,}52) \approx 0{,}0164 > 0$, donc $-0{,}53 < \alpha < -0{,}52$ ($\alpha \approx -0{,}528$).

**3. a)** $f(x) - (x + 1) = x^2 + \ln(x + 1) > 0$ pour $x > 0$ : $(C)$ est **au-dessus de la droite $y = x + 1$** sur $]0 ; +\infty[$.

**b)** $(C')$ est la symétrique de $(C)$ par rapport à la droite $y = x$. Si un point $(x_0 ; y_0)$ est commun à $(C)$ et $(C')$ : $y_0 = f(x_0)$ et $x_0 = f(y_0)$. Si $x_0 < y_0$, la croissance de $f$ donne $f(x_0) < f(y_0)$, soit $y_0 < x_0$ : contradiction ; de même si $x_0 > y_0$. Donc $x_0 = y_0$ et les intersections sont sur $y = x$ : on résout $f(x) = x$, soit $h(x) = x^2 + 1 + \ln(x + 1) = 0$. $h'(x) = 2x + \dfrac{1}{x + 1} = \dfrac{2x^2 + 2x + 1}{x + 1} > 0$ (discriminant $4 - 8 < 0$) : $h$ est strictement croissante, de $-\infty$ à $+\infty$, donc il y a une unique solution $\beta$. $h(-0{,}81) \approx -0{,}0046 < 0$ et $h(-0{,}80) \approx 0{,}0306 > 0$ : $-0{,}81 < \beta < -0{,}80$ ($\beta \approx -0{,}809$).

**c)** $f(\beta) = \beta$ donc $f^{-1}(\beta) = \beta$ et $(f^{-1})'(\beta) = \dfrac{1}{f'\left(f^{-1}(\beta)\right)} = \dfrac{1}{f'(\beta)} = \dfrac{1}{g(\beta)} = \dfrac{\beta + 1}{2\beta^2 + 3\beta + 2}$.

**4. a)** $f'(x) = 2 \iff \dfrac{2x^2 + 3x + 2}{x + 1} = 2 \iff 2x^2 + x = 0 \iff x = 0$ ou $x = -\dfrac{1}{2}$. Les points sont **$(0 ; 1)$ et $\left(-\dfrac{1}{2} ; \dfrac{3}{4} - \ln 2\right)$** (avec $f\left(-\dfrac{1}{2}\right) = \dfrac{1}{4} - \dfrac{1}{2} + 1 - \ln 2 = \dfrac{3}{4} - \ln 2 \approx 0{,}057$).

**b)** $x^2 - x + 1 + \ln(x + 1) = k \iff f(x) - 2x = k$. Posons $h(x) = f(x) - 2x$ : $h'(x) = g(x) - 2 = \dfrac{x(2x + 1)}{x + 1}$, nul en $-\dfrac{1}{2}$ et en $0$. $h$ est croissante sur $\left]-1 ; -\dfrac{1}{2}\right]$, décroissante sur $\left[-\dfrac{1}{2} ; 0\right]$, croissante sur $[0 ; +\infty[$, avec $h(-1^+) = -\infty$, $h\left(-\dfrac{1}{2}\right) = \dfrac{7}{4} - \ln 2 \approx 1{,}057$ (maximum local), $h(0) = 1$ (minimum local) et $h(+\infty) = +\infty$. Donc :

- $k < 1$ : **1 solution** ;
- $k = 1$ : **2 solutions** ;
- $1 < k < \dfrac{7}{4} - \ln 2$ : **3 solutions** ;
- $k = \dfrac{7}{4} - \ln 2$ : **2 solutions** ;
- $k > \dfrac{7}{4} - \ln 2$ : **1 solution**.

**c)** On trace $(C)$ avec l'asymptote $x = -1$, les points $(0 ; 1)$, $(\alpha ; 0)$, $(\beta ; \beta)$, puis $(C')$ par symétrie par rapport à $y = x$.

**5. a)** Le domaine a pour sommets $(\beta ; \beta)$, $(\alpha ; 0)$, $O$ et $(0 ; \alpha)$ ; il est symétrique par rapport à $y = x$, donc son aire est le double de celle de la partie située au-dessus de $y = x$. Cette partie est formée de deux morceaux : pour $x \in [\beta ; \alpha]$, entre la droite $y = x$ et $(C)$ : $f(x) - x = x^2 + 1 + \ln(x + 1) \geq 0$ ; pour $x \in [\alpha ; 0]$, entre $y = x$ et l'axe $(Ox)$ : $\displaystyle\int_\alpha^0 (-x)\,dx = \dfrac{\alpha^2}{2}$. Donc $\mathcal{A} = 2\left[\displaystyle\int_\beta^\alpha\left(x^2 + 1 + \ln(x + 1)\right)dx + \dfrac{\alpha^2}{2}\right] = \alpha^2 + \displaystyle\int_\beta^\alpha\left(2x^2 + 2 + 2\ln(x + 1)\right)dx$.

**b)** $\displaystyle\int\ln(x + 1)\,dx = (x + 1)\ln(x + 1) - x$, donc une primitive de $2x^2 + 2 + 2\ln(x + 1)$ est $\dfrac{2}{3}x^3 + 2(x + 1)\ln(x + 1)$. Comme $\ln(\alpha + 1) = -(\alpha^2 + \alpha + 1)$ (car $f(\alpha) = 0$) et $\ln(\beta + 1) = -(\beta^2 + 1)$ (car $f(\beta) = \beta$), on obtient $2(\alpha + 1)\ln(\alpha + 1) = -2(\alpha^3 + 2\alpha^2 + 2\alpha + 1)$ et $2(\beta + 1)\ln(\beta + 1) = -2(\beta^3 + \beta^2 + \beta + 1)$. D'où
$$\mathcal{A} = -\dfrac{4}{3}\alpha^3 - 3\alpha^2 - 4\alpha + \dfrac{4}{3}\beta^3 + 2\beta^2 + 2\beta \quad (\text{cm}^2), \qquad \mathcal{A} \approx 0{,}457\ \text{cm}^2.$$
""", checks=[
    "all(close((2*v**2 + 3*v + 2)/(v + 1) - (2*v + 1 + 1/(v + 1)), 0) for v in [0, 1, 2, 5])",
    "all(close(diff(x**2 + x + 1 + log(x + 1), x).subs(x, v), (2*v**2 + 3*v + 2)/(v + 1)) for v in [0, 1, 3])",
    "close((-0.53)**2 - 0.53 + 1 + log(0.47), -0.0041, 1e-3) and close((-0.52)**2 - 0.52 + 1 + log(0.48), 0.0164, 1e-3)",
    "close((-0.81)**2 + 1 + log(0.19), -0.0046, 1e-3) and close((-0.80)**2 + 1 + log(0.2), 0.0306, 1e-3)",
    "all(close(diff(x**2 - x + 1 + log(x + 1), x).subs(x, v), v*(2*v + 1)/(v + 1)) for v in [0, 1, 3])",
    "close(Rational(1, 4) + Rational(1, 2) + 1 + log(Rational(1, 2)), Rational(7, 4) - log(2))",
    "close(Rational(1, 4) - Rational(1, 2) + 1 - log(2), Rational(3, 4) - log(2))",
    "close(integrate(2*x**2 + 2 + 2*log(x + 1), (x, -0.808723069506834, -0.528003736265586)) + 0.528003736265586**2, 0.45729697447186561, 1e-6)",
    "close(-Rational(4, 3)*(-0.528003736265586)**3 - 3*(-0.528003736265586)**2 - 4*(-0.528003736265586) + Rational(4, 3)*(-0.808723069506834)**3 + 2*(-0.808723069506834)**2 + 2*(-0.808723069506834), 0.45729697447186561, 1e-6)",
])

_add("bac-c-2010-sc-math-ex3", r"""
**1.** Figure : le triangle équilatéral direct $ABC$, les milieux $I$, $J$, $K$, le centre $\Omega$ de $r_1$ (question 2) et, pour un point $M$, ses images $M_1$ et $M_2$ (question 5).

**2. a)** Comme $CJ = \dfrac{1}{2}BC = \dfrac{1}{2}BA = BI$ et $(\overrightarrow{IB}, \overrightarrow{CJ}) = (\overrightarrow{AB}, \overrightarrow{CB}) = (\overrightarrow{BA}, \overrightarrow{BC}) = -\dfrac{\pi}{3}\ [2\pi]$, avec $\overrightarrow{IB} \neq \overrightarrow{CJ}$, il existe une unique rotation $r_1$ telle que $r_1(I) = C$ et $r_1(B) = J$.

**b)** $r_1$ a pour angle $(\overrightarrow{IB}, \overrightarrow{CJ}) = -\dfrac{\pi}{3}$ et pour centre $\Omega$, point de concours des médiatrices de $[IC]$ et de $[BJ]$. ($\Omega$ est le symétrique de $I$ par rapport à $(BC)$.)

**3. a)** $r_2 = t \circ r_1$ est la composée d'une rotation d'angle $-\dfrac{\pi}{3}$ et d'une translation : c'est une rotation d'angle $-\dfrac{\pi}{3}$.

- $r_2(I) = t\big(r_1(I)\big) = t(C) = K$ ;
- $r_2(B) = t\big(r_1(B)\big) = t(J) = I$ (car $\overrightarrow{JI} = \dfrac{1}{2}\overrightarrow{CA} = \overrightarrow{CK}$).

Or la rotation $r\left(J ; -\dfrac{\pi}{3}\right)$ transforme $I$ en $K$ et $B$ en $I$ (les triangles $JIK$ et $JBI$ sont équilatéraux de sens indirect) ; alors $r_2 = r\left(J ; -\dfrac{\pi}{3}\right)$.

**b)** $S_\Delta \circ r_2 = S_{(AJ)} \iff r_2 = S_\Delta \circ S_{(AJ)}$. Donc $J \in \Delta$ ($J = \Delta \cap (AJ)$) et $(\overrightarrow{AJ}, \Delta) = -\dfrac{\pi}{6}$ (la moitié de l'angle de $r_2$) ; alors $\Delta = (JK)$, d'où

$$r_2 = S_{(JK)} \circ S_{(AJ)}.$$

**4. a)** $s_1 : A \mapsto A$, $B \mapsto K \Rightarrow \theta_{s_1} = (\overrightarrow{AB}, \overrightarrow{AK}) = \dfrac{\pi}{3}$ et $k_{s_1} = \dfrac{AK}{AB} = \dfrac{1}{2}$.

De même, $s_2 : C \mapsto C$, $K \mapsto B \Rightarrow \theta_{s_2} = (\overrightarrow{CK}, \overrightarrow{CB}) = \dfrac{\pi}{3}$ et $k_{s_2} = \dfrac{CB}{CK} = 2$.

**b)** $f = s_2 \circ s_1$ est une similitude directe de rapport $\dfrac{1}{2} \times 2 = 1$ et d'angle $\dfrac{\pi}{3} + \dfrac{\pi}{3} = \dfrac{2\pi}{3}$ : $f$ est une rotation d'angle $\dfrac{2\pi}{3}$. Comme $f(B) = s_2(K) = B$, alors

$$f = r\left(B ; \dfrac{2\pi}{3}\right).$$

**5. a)** On peut écrire (relation de Chasles) :

$$(\overrightarrow{M\Omega}, \overrightarrow{MJ}) = (\overrightarrow{M\Omega}, \overrightarrow{MM_1}) + (\overrightarrow{MM_1}, \overrightarrow{MM_2}) + (\overrightarrow{MM_2}, \overrightarrow{MJ})\ [2\pi].$$

Or $r_1(M) = M_1$ : le triangle $\Omega MM_1$ est équilatéral, d'où $(\overrightarrow{M\Omega}, \overrightarrow{MM_1}) = \dfrac{\pi}{3}$ ; et $r_2(M) = M_2$ : le triangle $JMM_2$ est équilatéral, d'où $(\overrightarrow{MM_2}, \overrightarrow{MJ}) = -\dfrac{\pi}{3}$. Alors

$$(\overrightarrow{M\Omega}, \overrightarrow{MJ}) = (\overrightarrow{MM_1}, \overrightarrow{MM_2})\ [2\pi].$$

**b)** $M$, $M_1$ et $M_2$ sont alignés $\iff (\overrightarrow{MM_1}, \overrightarrow{MM_2}) = 0\ [\pi] \iff (\overrightarrow{M\Omega}, \overrightarrow{MJ}) = 0\ [\pi] \iff M \in (\Omega J) \setminus \{\Omega ; J\}$.

Pour $M = \Omega$ (alors $M_1 = M$) ou $M = J$ (alors $M_2 = M$), deux des trois points sont confondus : ils sont encore alignés. Le lieu est la droite $(\Omega J)$.

**c)** On a $r_2 = t \circ r_1 \iff t = r_2 \circ r_1^{-1}$, d'où $t(M_1) = r_2 \circ r_1^{-1}(M_1) = r_2(M) = M_2$, c'est-à-dire $\overrightarrow{M_1M_2} = \overrightarrow{CK}$.

Donc la distance $M_1M_2 = CK = \dfrac{a}{2}$ est constante, et la droite $(M_1M_2)$ a une direction fixe, celle de $(CK)$, c'est-à-dire de $(AC)$.
""", note="D'après le corrigé officiel IPN (recueil 2012-2013, p. 95-96). Ajouts au corrigé : la justification de r₂(B) = I, l'expression de MM₂ et le cas des points Ω et J en 5.b).",
   checks=[
    "close(((Rational(1, 2)) - 1)/(0 - (Rational(1, 4) + sqrt(3)*I/4)), exp(-I*pi/3))",
    "close((1 - exp(-I*pi/3)*(Rational(1, 4) + sqrt(3)*I/4))/(1 - exp(-I*pi/3)), Rational(1, 4) - sqrt(3)*I/4)",
    "close(Rational(1, 2) + exp(-I*pi/3)*((Rational(1, 4) + sqrt(3)*I/4) - Rational(1, 2)), Rational(3, 4) + sqrt(3)*I/4)",
    "close(Rational(1, 2) + exp(-I*pi/3)*(0 - Rational(1, 2)), Rational(1, 4) + sqrt(3)*I/4)",
    "close(((Rational(3, 4) + sqrt(3)*I/4) - (Rational(1, 2) + sqrt(3)*I/2))/(0 - (Rational(1, 2) + sqrt(3)*I/2)), exp(I*pi/3)/2)",
    "close((0 - 1)/((Rational(3, 4) + sqrt(3)*I/4) - 1), 2*exp(I*pi/3))",
])

# Corrigés rédigés « copie de bac » (content/corriges_copie/, voir _copie.py).
from _copie import appliquer as _copie  # noqa: E402

_copie(CORRECTIONS)
