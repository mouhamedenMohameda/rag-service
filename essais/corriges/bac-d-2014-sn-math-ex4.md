**Partie A**

**1. a)** On étudie chaque terme : $\ln x \to -\infty$ en $0^+$ et $\ln x \to +\infty$ en $+\infty$.

En $0^+$ : $x - 3 \to -3$ et $3\ln x \to -\infty$. En $+\infty$ : $x - 3 \to +\infty$ et $3\ln x \to +\infty$.

Conclusion : $\lim\limits_{x \to 0^+} g(x) = -\infty$ et $\lim\limits_{x \to +\infty} g(x) = +\infty$.

**b)** On dérive terme à terme et on étudie le signe sur $]0;+\infty[$.

$$g'(x) = 1 + \dfrac{3}{x}.$$

Sur $]0;+\infty[$, $\dfrac{3}{x} > 0$, donc $g'(x) > 1 > 0$.

Conclusion : $g'(x) = 1 + \dfrac{3}{x} > 0$ : $g$ est strictement croissante sur $]0;+\infty[$, de $-\infty$ à $+\infty$.

| $x$ | $0$ | | $+\infty$ |
|---|---|---|---|
| $g'(x)$ | ‖ | $+$ | |
| $g(x)$ | ‖ $-\infty$ | ↗ | $+\infty$ |

**2. a)** On applique le théorème de la bijection, puis on encadre par changement de signe.

$g(1{,}59) = -1{,}41 + 3\ln 1{,}59 \approx -1{,}41 + 1{,}391 = -0{,}02$ et $g(1{,}60) = -1{,}40 + 3\ln 1{,}60 \approx -1{,}40 + 1{,}410 = 0{,}01$.

Conclusion : $g$ est continue et strictement croissante de $]0;+\infty[$ sur $\mathbb{R}$, qui contient $0$ : une unique solution $\alpha$. $g(1{,}59) \approx -0{,}02 < 0$ et $g(1{,}60) \approx 0{,}01 > 0$, donc $1{,}59 < \alpha < 1{,}60$.

**b)** $g$ est strictement croissante et s'annule en $\alpha$ : elle est négative avant et positive après.

Conclusion : $g(x) < 0$ sur $]0;\alpha[$, $g(\alpha) = 0$, et $g(x) > 0$ sur $]\alpha;+\infty[$.

**Partie B**

**1. a)** On choisit l'écriture la plus adaptée : (1) pour les limites de $f$ (produit de deux facteurs), (2) pour $f(x) - \ln x$, avec la limite de référence $\lim\limits_{x \to +\infty} \dfrac{\ln x}{x} = 0$.

En $0^+$ : $\dfrac{x - 3}{x} \to -\infty$ et $\ln x \to -\infty$, donc d'après (1), $f(x) \to +\infty$.

En $+\infty$ : $\dfrac{x - 3}{x} \to 1$ et $\ln x \to +\infty$, donc $f(x) \to +\infty$.

Conclusion : $\lim\limits_{x \to 0^+} f(x) = +\infty$, $\lim\limits_{x \to +\infty} f(x) = +\infty$ et, d'après (2), $f(x) - \ln x = -3\dfrac{\ln x}{x} \to 0$.

**b)** Une limite infinie en un point fini donne une asymptote verticale. Quand $f(x) - h(x) \to 0$, les courbes de $f$ et $h$ se rapprochent indéfiniment : elles sont asymptotes ; le signe de la différence donne la position.

Conclusion : la droite $x = 0$ est **asymptote verticale**. En $+\infty$, $(C)$ et la courbe de $\ln$ sont **asymptotes** l'une à l'autre ; pour $x > 1$, $(C)$ est au-dessous ($-3\frac{\ln x}{x} < 0$).

**2. a)** On dérive l'écriture (2) ; pour $\dfrac{\ln x}{x}$, on utilise la formule du quotient $\left(\dfrac{u}{v}\right)' = \dfrac{u'v - uv'}{v^2}$. On réduit ensuite au dénominateur $x^2$.

$\left(\dfrac{\ln x}{x}\right)' = \dfrac{\frac{1}{x} \cdot x - \ln x}{x^2} = \dfrac{1 - \ln x}{x^2}$ et $\dfrac{1}{x} = \dfrac{x}{x^2}$.

D'après (2) : $f'(x) = \dfrac{1}{x} - 3\,\dfrac{\frac{1}{x} \cdot x - \ln x}{x^2} = \dfrac{x - 3 + 3\ln x}{x^2} = \dfrac{g(x)}{x^2}$.

Conclusion : comme $x^2 > 0$, $f'(x)$ et $g(x)$ ont le même signe.

**b)** On remplace $\ln\alpha$ grâce à $g(\alpha) = 0$, dans l'écriture (1).

$g(\alpha) = 0 \iff 3\ln\alpha = 3 - \alpha$, donc $\ln\alpha = \dfrac{3 - \alpha}{3}$ et
$$f(\alpha) = \dfrac{\alpha - 3}{\alpha} \times \dfrac{3 - \alpha}{3} = \dfrac{-(\alpha - 3)^2}{3\alpha}.$$

Conclusion : avec $\alpha \approx 1{,}597$ : $f(\alpha) \approx -0{,}41$, soit $f(\alpha) \approx -0{,}4$ à $10^{-1}$ près.

**c)** Le signe de $f'$ est celui de $g$, connu en partie A 2) b).

Conclusion :

| $x$ | $0$ | | $\alpha$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | ‖ | $-$ | $0$ | $+$ | |
| $f(x)$ | ‖ $+\infty$ | ↘ | $f(\alpha)$ | ↗ | $+\infty$ |

**3. a)** La tangente au point d'abscisse $1$ a pour équation $y = f'(1)(x - 1) + f(1)$, avec $f'(1) = \dfrac{g(1)}{1}$.

$f(1) = \dfrac{-2 \times 0}{1} = 0$ et $g(1) = 1 - 3 + 0 = -2$.

Conclusion : $f(1) = 0$ et $f'(1) = g(1) = -2$ : $T : y = -2(x - 1)$, soit $y = -2x + 2$.

**b)** On résout $f(x) = 0$ : un produit est nul si et seulement si l'un de ses facteurs est nul (le dénominateur $x$ ne s'annule pas).

Conclusion : $f(x) = 0 \iff x - 3 = 0$ ou $\ln x = 0 \iff x = 3$ ou $x = 1$. Les points d'intersection sont $(1;0)$ et $(3;0)$. On trace l'asymptote $x = 0$, le minimum $(\alpha;f(\alpha))$, les points $(1;0)$ et $(3;0)$, la tangente $T$ et la courbe de $\ln$ dont $(C)$ se rapproche en $+\infty$.

**c)** On transforme l'équation pour faire apparaître $f(x)$ : les solutions deviennent les abscisses des points communs à $(C)$ et à une droite. Pour compter ces points, on étudie la différence entre $f$ et la droite.

Pour $x > 0$ : $x\ln x - 3\ln x = (x - 3)\ln x = x\,f(x)$, donc l'équation s'écrit
$$x\big(2x - m + f(x)\big) = 0 \iff f(x) = -2x + m.$$

Les solutions sont les abscisses des points communs à $(C)$ et à la droite $D_m : y = -2x + m$, parallèle à $T$.

Posons $k(x) = f(x) + 2x$ : $k'(x) = \dfrac{2x^2 + x - 3 + 3\ln x}{x^2}$. Le numérateur est strictement croissant et s'annule en $1$. Donc $k$ décroît sur $]0;1]$, croît sur $[1;+\infty[$, avec $k(1) = 2$ et $k \to +\infty$ aux deux bornes. Ainsi :
- si $m < 2$ : **aucune solution** ;
- si $m = 2$ : **une solution**, $x = 1$ ($D_2 = T$) ;
- si $m > 2$ : **deux solutions**.

Conclusion : aucune solution pour $m < 2$, une pour $m = 2$, deux pour $m > 2$.

**4. a)** On reconnaît la forme $u'u$ avec $u = \ln x$ et $u' = \dfrac{1}{x}$ ; une primitive est $\dfrac{u^2}{2}$.

$\ln e = 1$ et $\ln 1 = 0$.

Conclusion : $J = \displaystyle\int_1^e \dfrac{\ln x}{x}\,dx = \left[\dfrac{(\ln x)^2}{2}\right]_1^e = \dfrac{1}{2}$.

**b)** On intègre par parties : $\displaystyle\int_a^b uv' = [uv]_a^b - \int_a^b u'v$, avec $u = \ln x$ ($u' = \dfrac{1}{x}$) et $v' = 1$ ($v = x$), donc $u'v = 1$.

$\big[x\ln x\big]_1^e = e \times 1 - 1 \times 0 = e$.

Conclusion : par parties, avec $u = \ln x$ et $v' = 1$ : $I = \big[x\ln x\big]_1^e - \displaystyle\int_1^e dx = e - (e - 1) = 1$.

**c)** Quand $f \le 0$ sur un intervalle, l'aire entre la courbe et l'axe des abscisses est l'opposé de l'intégrale. Pour calculer, on utilise l'écriture (2), qui fait apparaître $I$ et $J$.

Sur $[1;e]$ : $x - 3 < 0$ (car $e < 3$) et $\ln x \ge 0$, donc $f(x) \le 0$. L'aire est donc $S = -\displaystyle\int_1^e f(x)\,dx$.

D'après (2) : $\displaystyle\int_1^e f(x)\,dx = \int_1^e \ln x\,dx - 3\int_1^e \dfrac{\ln x}{x}\,dx = I - 3J = 1 - \dfrac{3}{2} = -\dfrac{1}{2}$.

Conclusion : $\displaystyle\int_1^e f(x)\,dx = -\dfrac{1}{2}$, d'où $S = \dfrac{1}{2}$ u.a.
