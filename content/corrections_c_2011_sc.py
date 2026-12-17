"""Corrections — maths série C, session complémentaire 2011 (exercices 1 et 2).

Rédigées d'après le corrigé du recueil d'annales C, puis contrôlées par calcul formel.
"""
from enonces_c_2011_sc import ENONCES as _E

CORRECTIONS: dict[str, dict] = {}
CHECKS: dict[str, list[str]] = {}


def _add(eid, correction, note="", checks=None):
    CORRECTIONS[eid] = {"enonce": _E[eid]["enonce"], "correction": correction.strip() + "\n", "note": note}
    CHECKS[eid] = list(checks or [])


_add("bac-c-2011-sc-math-ex1", r"""
**1. a)** $P(2) = 8 - (6 - 2i)\cdot 4 + (10 - 8i)\cdot 2 - 4 + 8i = 8 - 24 + 8i + 20 - 16i - 4 + 8i = 0$.

**b)** $P(z) = (z - 2)(z^2 + az + b) = z^3 + (a - 2)z^2 + (b - 2a)z - 2b$. En identifiant : $a - 2 = -6 + 2i$ donc $a = -4 + 2i$ ; $b - 2a = 10 - 8i$ donc $b = 2 - 4i$ ; et $-2b = -4 + 8i$ ✓. Pour $z^2 - (4 - 2i)z + 2 - 4i = 0$ : $\Delta = (4 - 2i)^2 - 4(2 - 4i) = 12 - 16i - 8 + 16i = 4 = 2^2$. Donc $z = \dfrac{4 - 2i \pm 2}{2}$, soit $z = 3 - i$ ou $z = 1 - i$.
$$\mathcal{S} = \{2\ ;\ 1 - i\ ;\ 3 - i\}.$$

**2.** Les modules valent $|1 - i| = \sqrt{2}$, $|2| = 2$ et $|3 - i| = \sqrt{10}$, avec $\sqrt{2} < 2 < \sqrt{10}$ : **$A(1 - i)$, $B(2)$, $C(3 - i)$**.

*Triangle* : $\overrightarrow{AB}$ a pour affixe $1 + i$ et $\overrightarrow{BC}$ a pour affixe $1 - i$. Donc $AB = BC = \sqrt{2}$ et $AC = |2| = 2$, avec $AB^2 + BC^2 = 4 = AC^2$ : le triangle $ABC$ est **rectangle isocèle en $B$** (d'après la réciproque du théorème de Pythagore).

*Parallélogramme* : $z_A + z_B = 3 - i = z_C$. L'affixe de $\overrightarrow{OA}$ est $1 - i$ et celle de $\overrightarrow{BC}$ est $3 - i - 2 = 1 - i$ : $\overrightarrow{OA} = \overrightarrow{BC}$, donc **$OACB$ est un parallélogramme**.

**3. a)** $z' = az + b$ avec $a = \dfrac{1 + i}{2} \neq 1$ : $s$ est une similitude directe.

**b)** Rapport $|a| = \dfrac{\sqrt{2}}{2}$ ; angle $\arg a = \dfrac{\pi}{4}$. Le centre $\omega$ vérifie $\omega = \dfrac{1 + i}{2}\omega - i$, soit $\omega\,\dfrac{1 - i}{2} = -i$, donc $\omega = \dfrac{-2i}{1 - i} = \dfrac{-2i(1 + i)}{2} = 1 - i$ : **le centre est $A$**.

**c)** $s(C)$ a pour affixe $\dfrac{1 + i}{2}(3 - i) - i = \dfrac{3 - i + 3i + 1}{2} - i = 2 + i - i = 2 = z_B$ : $s(C) = B$.
""", checks=[
    "close(2**3 - (6 - 2*I)*4 + (10 - 8*I)*2 - 4 + 8*I, 0)",
    "all(close(w**3 - (6 - 2*I)*w**2 + (10 - 8*I)*w - 4 + 8*I, 0) for w in [2, 1 - I, 3 - I])",
    "close(abs(1 + I)**2 + abs(1 - I)**2, abs(2)**2)",
    "close((1 - I) - (3 - I - 2), 0) and close((1 - I) + 2, 3 - I)",
    "close((1 + I)/2*(1 - I) - I, 1 - I)",
    "close((1 + I)/2*(3 - I) - I, 2)",
])

_add("bac-c-2011-sc-math-ex2", r"""
**1. a)** $g'(x) = -3x^2 - 2x - 2$, dont le discriminant $\Delta = 4 - 24 = -20 < 0$ : $g'(x) < 0$ pour tout $x$. $g$ est strictement décroissante sur $\mathbb{R}$ ; $\lim\limits_{x \to -\infty} g(x) = +\infty$ et $\lim\limits_{x \to +\infty} g(x) = -\infty$.

| $x$ | $-\infty$ | | $+\infty$ |
|---|---|---|---|
| $g'(x)$ | | $-$ | |
| $g(x)$ | $+\infty$ | $\searrow$ | $-\infty$ |

**b)** $g$ est continue et strictement décroissante sur $\mathbb{R}$, avec pour image $]-\infty ; +\infty[$ : elle réalise une bijection de $\mathbb{R}$ sur $\mathbb{R}$.

**c)** $0$ a un unique antécédent $\alpha$. Comme $g(0{,}6) = 0{,}224 > 0$ et $g(0{,}7) = -0{,}233 < 0$, on a $0{,}6 \leq \alpha \leq 0{,}7$ ($\alpha \approx 0{,}651$). Signe : $g(x) > 0$ pour $x < \alpha$ et $g(x) < 0$ pour $x > \alpha$.

**2. a)** $f'(x) = \dfrac{2(e^{-x} - xe^{-x})(x^2 + 2) - 2xe^{-x}\cdot 2x}{(x^2 + 2)^2} = \dfrac{2e^{-x}\left[(1 - x)(x^2 + 2) - 2x^2\right]}{(x^2 + 2)^2}$. Or $(1 - x)(x^2 + 2) - 2x^2 = x^2 + 2 - x^3 - 2x - 2x^2 = -x^3 - x^2 - 2x + 2 = g(x)$. Donc $f'(x) = \dfrac{2g(x)e^{-x}}{(x^2 + 2)^2}$.

**b)** $f'$ a le signe de $g$ : $f$ est croissante sur $]-\infty ; \alpha]$ et décroissante sur $[\alpha ; +\infty[$. Limites : en $+\infty$, $f(x) \to 0$ (croissances comparées : $xe^{-x} \to 0$) ; en $-\infty$, $f(x) \sim \dfrac{2e^{-x}}{x} \to -\infty$. Maximum : $f(\alpha) \approx 0{,}28$.

| $x$ | $-\infty$ | | $\alpha$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | |
| $f(x)$ | $-\infty$ | $\nearrow$ | $\approx 0{,}28$ | $\searrow$ | $0$ |

**c)** La courbe passe par $O$ ($f(0) = 0$), est positive pour $x > 0$ et négative pour $x < 0$, a son maximum d'environ $0{,}28$ en $x \approx 0{,}65$ et tend vers $0$ en $+\infty$ (asymptote $y = 0$). Avec $\|\vec{\jmath}\| = 5$ cm, le maximum est à environ $1{,}4$ cm de hauteur.

**3. a)** Pour $t \geq 1$ on a $f(t) \geq 0$ donc $U_n \geq 0$. Par ailleurs $f(t) \leq e^{-t}$ car $\dfrac{2t}{t^2 + 2} \leq 1 \iff t^2 - 2t + 2 \geq 0 \iff (t - 1)^2 + 1 \geq 0$, vrai. En intégrant : $U_n \leq \displaystyle\int_n^{n+1} e^{-t}\,dt = e^{-n} - e^{-n-1} = \left(1 - \dfrac{1}{e}\right)e^{-n}$. Comme $e^{-n} \to 0$, $\lim\limits_{n \to +\infty} U_n = 0$.

**b)** On veut $\left(1 - \dfrac{1}{e}\right)e^{-n} \leq 10^{-5}$, soit $e^{-n} \leq \dfrac{10^{-5}}{1 - e^{-1}} \approx 1{,}58 \times 10^{-5}$, c'est-à-dire $n \geq \ln\left(\dfrac{1 - e^{-1}}{10^{-5}}\right) \approx 11{,}05$. On peut donc prendre **$n_0 = 12$** : pour $n \geq 12$, $0 \leq U_n \leq 10^{-5}$.
""", checks=[
    "all(close(diff(2*x*exp(-x)/(x**2 + 2), x).subs(x, v), 2*(-v**3 - v**2 - 2*v + 2)*exp(-v)/(v**2 + 2)**2) for v in [-2, 0, 1, 3])",
    "close(-0.6**3 - 0.6**2 - 2*0.6 + 2, 0.224) and close(-0.7**3 - 0.7**2 - 2*0.7 + 2, -0.233)",
    "close(nsolve(-x**3 - x**2 - 2*x + 2, x, 0.65), 0.6506, 1e-3)",
    "all(close((v - 1)**2 + 1 - (v**2 - 2*v + 2), 0) for v in [0, 1, 3])",
    "close(floor(log((1 - exp(-1))/10**-5)), 11)",
    "close(floor(((1 - exp(-1))*exp(-12))*10**5), 0) and close(floor(((1 - exp(-1))*exp(-11))*10**5), 1)",
])

# Corrigés rédigés « copie de bac » (content/corriges_copie/, voir _copie.py).
from _copie import appliquer as _copie  # noqa: E402

_copie(CORRECTIONS)
