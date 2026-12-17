"""Corrections — maths série C, session complémentaire 2012 (exercices 1, 2 et 3).

Rédigées d'après le corrigé du recueil d'annales C, puis contrôlées par calcul formel.
"""
from enonces_c_2012_sc import ENONCES as _E

CORRECTIONS: dict[str, dict] = {}
CHECKS: dict[str, list[str]] = {}


def _add(eid, correction, note="", checks=None):
    CORRECTIONS[eid] = {"enonce": _E[eid]["enonce"], "correction": correction.strip() + "\n", "note": note}
    CHECKS[eid] = list(checks or [])


_add("bac-c-2012-sc-math-ex1", r"""
**1. a)** $(-2i)^2 = -4$ et $(-2i)^3 = 8i$. $P(-2i) = 8i - (4 - 2i)(-4) + (4 - 6i)(-2i) - 4 + 8i = 8i + 16 - 8i - 8i - 12 - 4 + 8i = 0$.

En développant $(z + 2i)(z^2 + az + b) = z^3 + (a + 2i)z^2 + (b + 2ia)z + 2ib$ et en identifiant : $a + 2i = -4 + 2i$ donc $a = -4$ ; $b + 2ia = 4 - 6i$ donc $b = 4 - 6i + 8i = 4 + 2i$ ; et $2ib = 8i - 4$ ✓.
$$P(z) = (z + 2i)\left(z^2 - 4z + 4 + 2i\right).$$

**b)** Pour $z^2 - 4z + 4 + 2i = 0$ : $\Delta = 16 - 4(4 + 2i) = -8i = (2 - 2i)^2$. Donc $z = \dfrac{4 \pm (2 - 2i)}{2}$, soit $z = 3 - i$ ou $z = 1 + i$.
$$\mathcal{S} = \{-2i\ ;\ 1 + i\ ;\ 3 - i\}.$$

**2. a)** Les modules sont $|1 + i| = \sqrt{2}$, $|-2i| = 2$ et $|3 - i| = \sqrt{10}$, donc $\sqrt{2} < 2 < \sqrt{10}$ : **$A(1 + i)$, $B(-2i)$, $C(3 - i)$**.

**b)** La somme des coefficients vaut $3 - 4 + 1 + 2 = 2$. $z_G = \dfrac{3 \times 0 - 4(1 + i) + (-2i) + 2(3 - i)}{2} = \dfrac{2 - 8i}{2} = 1 - 4i$. 

Pour le second système (somme $5 - 5 + 2 = 2$) : $\dfrac{5 \times 0 - 5(-2i) + 2(1 - 4i)}{2} = \dfrac{10i + 2 - 8i}{2} = 1 + i = z_A$ ✓.

**c)** $\dfrac{z - 1 - i}{z + 2i} = \dfrac{z - z_A}{z - z_B}$. Il est imaginaire pur (et non nul) si et seulement si les vecteurs $\overrightarrow{MA}$ et $\overrightarrow{MB}$ sont orthogonaux avec $M \neq A$ et $M \neq B$ : **$\Gamma$ est le cercle de diamètre $[AB]$, privé de $A$ et $B$**. Centre : milieu de $[AB]$, d'affixe $\dfrac{1 - i}{2}$ ; rayon : $\dfrac{AB}{2} = \dfrac{|1 + 3i|}{2} = \dfrac{\sqrt{10}}{2}$.

**3. a)** La somme des coefficients vaut $2 \neq 0$ : $\varphi(M) = 2MG^2 + \varphi(G)$. Avec $G(1 ; -4)$ : $GO^2 = 17$, $GA^2 = |1 - 4i - 1 - i|^2 = 25$, $GB^2 = |1 - 4i + 2i|^2 = 5$, $GC^2 = |1 - 4i - 3 + i|^2 = 13$. $\varphi(G) = 3 \times 17 - 4 \times 25 + 5 + 2 \times 13 = 51 - 100 + 5 + 26 = -18$. Donc $\varphi(M) = 2MG^2 - 18$ et $\varphi(M) = k \iff MG^2 = \dfrac{k + 18}{2}$.

- si $k < -18$ : $\Gamma_k = \varnothing$ ;
- si $k = -18$ : $\Gamma_k = \{G\}$ ;
- si $k > -18$ : $\Gamma_k$ est le cercle de centre $G$ et de rayon $\sqrt{\dfrac{k + 18}{2}}$.

**b)** Pour $k = 16$ : $MG^2 = 17$. **$\Gamma_{16}$ est le cercle de centre $G(1 ; -4)$ et de rayon $\sqrt{17}$**. Il passe par $O$ (car $GO^2 = 17$).
""", checks=[
    "close((-2*I)**3 - (4 - 2*I)*(-2*I)**2 + (4 - 6*I)*(-2*I) - 4 + 8*I, 0)",
    "all(close(w**3 - (4 - 2*I)*w**2 + (4 - 6*I)*w - 4 + 8*I, 0) for w in [-2*I, 1 + I, 3 - I])",
    "close((-4*(1 + I) + (-2*I) + 2*(3 - I))/2, 1 - 4*I)",
    "close((5*0 - 5*(-2*I) + 2*(1 - 4*I))/2, 1 + I)",
    "all(close(3*(a**2 + b**2) - 4*((a - 1)**2 + (b - 1)**2) + (a**2 + (b + 2)**2) + 2*((a - 3)**2 + (b + 1)**2), 2*((a - 1)**2 + (b + 4)**2) - 18) for a in [0, 2, 5] for b in [0, 1, -3])",
    "close(abs(1 + 3*I)/2, sqrt(10)/2)",
    "all(close((w + 2*I)*(w**2 - 4*w + 4 + 2*I) - (w**3 - (4 - 2*I)*w**2 + (4 - 6*I)*w - 4 + 8*I), 0) for w in [0, 1, 2, 3*I])",
])

_add("bac-c-2012-sc-math-ex2", r"""
**1. a)** Pour $x > 0$, $x\ln x \to 0$ quand $x \to 0^+$ avec $x\ln x < 0$ pour $x \in ]0 ; 1[$ : $\lim\limits_{x \to 0^+} f(x) = -\infty$ (la droite $x = 0$ est asymptote verticale). Quand $x \to 1^-$, $\ln x \to 0^-$ donc $x\ln x \to 0^-$ et $\lim\limits_{x \to 1^-} f(x) = -\infty$ ; quand $x \to 1^+$, $x\ln x \to 0^+$ et $\lim\limits_{x \to 1^+} f(x) = +\infty$ : la droite $x = 1$ est asymptote verticale. $\lim\limits_{x \to +\infty} f(x) = 0$ : l'axe des abscisses est asymptote horizontale en $+\infty$.

**b)** $f'(x) = -\dfrac{\ln x + 1}{(x\ln x)^2}$ (car $(x\ln x)' = \ln x + 1$). Donc $f'(x) > 0 \iff \ln x < -1 \iff x < \dfrac{1}{e}$. $f\left(\dfrac{1}{e}\right) = \dfrac{1}{\frac{1}{e}\times(-1)} = -e$.

| $x$ | $0$ | | $\dfrac{1}{e}$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | | $-$ | |
| $f(x)$ | $-\infty$ | $\nearrow$ | $-e$ | $\searrow$ | $-\infty \mid +\infty$ | $\searrow$ | $0$ |

**c)** On trace les asymptotes $x = 0$, $x = 1$ et $y = 0$, la partie de $(C)$ sur $]0 ; 1[$ (en dessous de l'axe, avec un maximum $-e$ en $\dfrac{1}{e}$) et celle sur $]1 ; +\infty[$ (au-dessus de l'axe, décroissante).

**2. a)** Sur $[n ; n + 1]$ ($n \geq 2$), $f$ est positive et décroissante, donc $f(n + 1) \leq f(t) \leq f(n)$. En intégrant sur un intervalle de longueur $1$ : $\dfrac{1}{(n+1)\ln(n+1)} \leq \displaystyle\int_n^{n+1} f(t)\,dt \leq \dfrac{1}{n\ln n}$.

**b)** $U_{n+1} - U_n = \dfrac{1}{(n+1)\ln(n+1)} - \ln\left(\ln(n+1)\right) + \ln(\ln n)$. Or $\displaystyle\int_n^{n+1} f(t)\,dt = \Big[\ln(\ln t)\Big]_n^{n+1} = \ln(\ln(n+1)) - \ln(\ln n)$ (car $\left(\ln\ln t\right)' = \dfrac{1}{t\ln t}$). D'où $U_{n+1} - U_n = \dfrac{1}{(n+1)\ln(n+1)} - \displaystyle\int_n^{n+1} f(t)\,dt \leq 0$ d'après 2.a) : **$(U_n)$ est décroissante**.

**c)** D'après 2.a), $\displaystyle\int_n^{n+1} f(t)\,dt \leq f(n)$, donc $U_{n+1} - U_n \geq f(n + 1) - f(n)$. En sommant de $k = 2$ à $n - 1$ : $U_n - U_2 \geq f(n) - f(2)$. Comme $U_2 = f(2) - \ln(\ln 2)$ : $U_n \geq f(n) - \ln(\ln 2) \geq -\ln(\ln 2)$, car $f(n) > 0$.

**d)** $(U_n)$ est décroissante et minorée par $-\ln(\ln 2)$ : elle converge vers une limite $\ell \geq -\ln(\ln 2)$. Étant décroissante, $\ell \leq U_2 = \dfrac{1}{2\ln 2} - \ln(\ln 2)$. D'où l'encadrement $-\ln(\ln 2) \leq \ell \leq \dfrac{1}{2\ln 2} - \ln(\ln 2)$.
""", checks=[
    "all(close(diff(1/(x*log(x)), x).subs(x, v), -(log(v) + 1)/(v*log(v))**2) for v in [Rational(1, 3), 2, 5])",
    "close(1/((1/E)*log(1/E)), -E)",
    "all(close(integrate(1/(t*log(t)), (t, k, k + 1)), log(log(k + 1)) - log(log(k))) for k in [2, 3, 5])",
])

_add("bac-c-2012-sc-math-ex3", r"""
**1. a)** $\lim\limits_{x \to +\infty} f(x) = 0$ (croissances comparées) : l'axe des abscisses est asymptote en $+\infty$. En $-\infty$, $2x^3 - 3x^2 + 1 \to -\infty$ et $e^{-x} \to +\infty$ : $\lim\limits_{x \to -\infty} f(x) = -\infty$. Puis $\dfrac{f(x)}{x} = \left(2x^2 - 3x + \dfrac{1}{x}\right)e^{-x} \to +\infty$ : $(C)$ admet en $-\infty$ une **branche parabolique de direction l'axe $(Oy)$**.

**b)** $f'(x) = (6x^2 - 6x)e^{-x} - (2x^3 - 3x^2 + 1)e^{-x} = \left(-2x^3 + 9x^2 - 6x - 1\right)e^{-x}$. Or $-2x^3 + 9x^2 - 6x - 1 = -(x - 1)(2x^2 - 7x - 1)$ (on vérifie : $(x - 1)(2x^2 - 7x - 1) = 2x^3 - 9x^2 + 6x + 1$). $f'$ s'annule en $x = 1$ et aux deux racines de $2x^2 - 7x - 1 = 0$ : $x_1 = \dfrac{7 - \sqrt{57}}{4} \approx -0{,}14$ et $x_3 = \dfrac{7 + \sqrt{57}}{4} \approx 3{,}64$. Il y a donc **trois tangentes horizontales**, en $x_1$, $1$ et $x_3$.

**2. a)** Le signe de $f'$ est celui de $-(x - 1)(2x^2 - 7x - 1)$ : positif sur $]-\infty ; x_1[$, négatif sur $]x_1 ; 1[$, positif sur $]1 ; x_3[$, négatif sur $]x_3 ; +\infty[$. Valeurs : $f(1) = 0$, $f(x_1) \approx 1{,}08$, $f(x_3) \approx 1{,}51$.

| $x$ | $-\infty$ | | $x_1$ | | $1$ | | $x_3$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | $0$ | $+$ | $0$ | $-$ | |
| $f(x)$ | $-\infty$ | $\nearrow$ | $\approx 1{,}08$ | $\searrow$ | $0$ | $\nearrow$ | $\approx 1{,}51$ | $\searrow$ | $0$ |

**b)** On trace $(C)$ avec $f(0) = 1$, le minimum local $(1 ; 0)$ (tangent à l'axe des abscisses), le maximum local en $x_3$, et l'asymptote $y = 0$ en $+\infty$. Notons que $2x^3 - 3x^2 + 1 = (x - 1)^2(2x + 1)$, donc $f \geq 0$ pour $x \geq -\dfrac{1}{2}$.

**3. a)** Pour tout $n$, $x \mapsto x^ne^{-x}$ est continue sur $[0 ; 1]$ : $I_n$ existe.

**b)** Sur $[0 ; 1]$, $x^ne^{-x} \geq 0$ donc $I_n \geq 0$. De plus $x^{n+1} \leq x^n$ sur $[0 ; 1]$, donc $I_{n+1} \leq I_n$ : la suite est positive, décroissante, donc **convergente** (minorée par $0$).

**c)** Sur $[0 ; 1]$, $e^{-1} \leq e^{-x} \leq 1$, donc $\dfrac{1}{e(n + 1)} \leq I_n \leq \dfrac{1}{n + 1}$. Par le théorème des gendarmes, $\lim\limits_{n \to +\infty} I_n = 0$.

**4. a)** $I_0 = \displaystyle\int_0^1 e^{-x}\,dx = \Big[-e^{-x}\Big]_0^1 = 1 - \dfrac{1}{e}$.

**b)** Par parties avec $u = x^{n+1}$ et $v' = e^{-x}$ ($v = -e^{-x}$) : $I_{n+1} = \Big[-x^{n+1}e^{-x}\Big]_0^1 + (n + 1)\displaystyle\int_0^1 x^ne^{-x}\,dx = -\dfrac{1}{e} + (n + 1)I_n$.

**c)** $f \geq 0$ sur $[0 ; 1]$ (car $2x^3 - 3x^2 + 1 = (x - 1)^2(2x + 1) \geq 0$). L'aire est $\mathcal{A} = 2I_3 - 3I_2 + I_0$. Avec 4.b) : $I_1 = -\dfrac{1}{e} + I_0 = 1 - \dfrac{2}{e}$, $I_2 = -\dfrac{1}{e} + 2I_1 = 2 - \dfrac{5}{e}$, $I_3 = -\dfrac{1}{e} + 3I_2 = 6 - \dfrac{16}{e}$. Donc $\mathcal{A} = 12 - \dfrac{32}{e} - 6 + \dfrac{15}{e} + 1 - \dfrac{1}{e} = 7 - \dfrac{18}{e}$ **unités d'aire** ($\approx 0{,}378$).
""", checks=[
    "all(close(diff((2*x**3 - 3*x**2 + 1)*exp(-x), x).subs(x, v), (-2*v**3 + 9*v**2 - 6*v - 1)*exp(-v)) for v in [-1, 0, 1, 2, 4])",
    "all(close(-(x - 1)*(2*x**2 - 7*x - 1) - (-2*x**3 + 9*x**2 - 6*x - 1), 0) for x in [0, 1, 2, 3])",
    "all(close(-2*v**3 + 9*v**2 - 6*v - 1, 0) for v in [1, (7 - sqrt(57))/4, (7 + sqrt(57))/4])",
    "all(close((2*v**3 - 3*v**2 + 1) - (v - 1)**2*(2*v + 1), 0) for v in [-2, 0, 3])",
    "all(close(integrate(x**(k + 1)*exp(-x), (x, 0, 1)), -exp(-1) + (k + 1)*integrate(x**k*exp(-x), (x, 0, 1))) for k in range(0, 5))",
    "integ((2*x**3 - 3*x**2 + 1)*exp(-x), 0, 1, 7 - 18*exp(-1))",
])

# Corrigés rédigés « copie de bac » (content/corriges_copie/, voir _copie.py).
from _copie import appliquer as _copie  # noqa: E402

_copie(CORRECTIONS)
