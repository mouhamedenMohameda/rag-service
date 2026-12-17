**Partie A**

**1. a)** On étudie chaque terme : $\ln x \to -\infty$ en $0^+$, donc $-\ln x \to +\infty$ ; en $+\infty$, $-x$ et $-\ln x$ tendent tous deux vers $-\infty$.

En $0^+$ : $2 - x \to 2$ et $-\ln x \to +\infty$. En $+\infty$ : $2 - x \to -\infty$ et $-\ln x \to -\infty$.

Conclusion : $\lim\limits_{x \to 0^+} g(x) = +\infty$ (car $-\ln x \to +\infty$) et $\lim\limits_{x \to +\infty} g(x) = -\infty$.

**b)** On dérive terme à terme et on étudie le signe sur $]0;+\infty[$.

$$g'(x) = -1 - \dfrac{1}{x}.$$

Sur $]0;+\infty[$, $\dfrac{1}{x} > 0$, donc $g'(x) < -1 < 0$.

Conclusion : $g'(x) = -1 - \dfrac{1}{x} < 0$ : $g$ est strictement décroissante sur $]0;+\infty[$, de $+\infty$ à $-\infty$.

| $x$ | $0$ | | $+\infty$ |
|---|---|---|---|
| $g'(x)$ | ‖ | $-$ | |
| $g(x)$ | ‖ $+\infty$ | ↘ | $-\infty$ |

**2. a)** On applique le théorème de la bijection : continuité, stricte monotonie, et limites aux bornes pour l'intervalle image.

Conclusion : $g$ est continue et strictement décroissante : elle réalise une bijection de $]0;+\infty[$ sur $J = \mathbb{R}$.

**b)** Comme $0 \in J$, il a un unique antécédent ; on encadre par changement de signe.

$g(1{,}55) = 0{,}45 - \ln 1{,}55 \approx 0{,}45 - 0{,}438 = 0{,}012$ et $g(1{,}56) = 0{,}44 - \ln 1{,}56 \approx 0{,}44 - 0{,}445 = -0{,}005$.

Conclusion : $0 \in J$ : une unique solution $\alpha$. $g(1{,}55) \approx 0{,}012 > 0$ et $g(1{,}56) \approx -0{,}005 < 0$, donc $1{,}55 \le \alpha \le 1{,}56$.

**c)** $g$ est strictement décroissante et s'annule en $\alpha$ : elle est positive avant et négative après.

Conclusion : $g(x) > 0$ sur $]0;\alpha[$, $g(\alpha) = 0$, et $g(x) < 0$ sur $]\alpha;+\infty[$.

**Partie B**

**1. a)** On étudie séparément les deux facteurs du produit. Pour $\dfrac{f(x)}{x}$, on fait entrer le $\dfrac{1}{x}$ dans le second facteur pour utiliser $\lim\limits_{x \to +\infty} \dfrac{\ln x}{x} = 0$.

En $0^+$ : $1 - \dfrac{1}{x} \to -\infty$ et $1 - \ln x \to +\infty$, donc $f(x) \to -\infty$.

En $+\infty$ : $1 - \dfrac{1}{x} \to 1$ et $1 - \ln x \to -\infty$, donc $f(x) \to -\infty$.

$$\dfrac{f(x)}{x} = \left(1 - \dfrac{1}{x}\right)\left(\dfrac{1}{x} - \dfrac{\ln x}{x}\right) \to 1 \times 0 = 0.$$

Conclusion : $\lim\limits_{x \to 0^+} f(x) = -\infty$, $\lim\limits_{x \to +\infty} f(x) = -\infty$ et $\lim\limits_{x \to +\infty} \dfrac{f(x)}{x} = 0$.

**b)** Une limite infinie en un point fini donne une asymptote verticale ; $f(x) \to \pm\infty$ avec $\dfrac{f(x)}{x} \to 0$ donne une branche parabolique de direction $(Ox)$.

Conclusion : la droite $x = 0$ est **asymptote verticale** ; en $+\infty$, $(C)$ a une **branche parabolique de direction $(Ox)$**.

**2. a)** On dérive le produit avec $(uv)' = u'v + uv'$, où $u = 1 - \dfrac{1}{x}$, $u' = \dfrac{1}{x^2}$, $v = 1 - \ln x$, $v' = -\dfrac{1}{x}$, puis on réduit au dénominateur $x^2$.

$\left(1 - \dfrac{1}{x}\right)\left(-\dfrac{1}{x}\right) = -\dfrac{x - 1}{x^2}$, donc :
$$f'(x) = \dfrac{1}{x^2}(1 - \ln x) + \left(1 - \dfrac{1}{x}\right)\left(-\dfrac{1}{x}\right) = \dfrac{1 - \ln x - (x - 1)}{x^2} = \dfrac{2 - x - \ln x}{x^2} = \dfrac{g(x)}{x^2}.$$

Conclusion : $f'(x) = \dfrac{g(x)}{x^2}$, donc $f'(x)$ a le signe de $g(x)$.

**b)** On remplace $\ln\alpha$ grâce à $g(\alpha) = 0$, et on écrit $1 - \dfrac{1}{\alpha} = \dfrac{\alpha - 1}{\alpha}$.

$g(\alpha) = 0$ donne $\ln\alpha = 2 - \alpha$, donc $1 - \ln\alpha = \alpha - 1$ et
$$f(\alpha) = \dfrac{\alpha - 1}{\alpha}\,(1 - 2 + \alpha) = \dfrac{(\alpha - 1)^2}{\alpha}.$$

Conclusion : avec $\alpha \approx 1{,}557$ : $f(\alpha) \approx 0{,}2$ à $10^{-1}$ près.

**c)** Le signe de $f'$ est celui de $g$, connu en partie A 2) c).

Conclusion :

| $x$ | $0$ | | $\alpha$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | ‖ | $+$ | $0$ | $-$ | |
| $f(x)$ | ‖ $-\infty$ | ↗ | $f(\alpha)$ | ↘ | $-\infty$ |

**3)** Un produit est nul si et seulement si l'un de ses facteurs est nul.

$1 - \dfrac{1}{x} = 0 \iff x = 1$ et $1 - \ln x = 0 \iff \ln x = 1 \iff x = e$.

Conclusion : $f(x) = 0 \iff 1 - \dfrac{1}{x} = 0$ ou $1 - \ln x = 0 \iff x = 1$ ou $x = e$. Les points d'intersection sont $(1;0)$ et $(e;0)$. On trace l'asymptote $x = 0$, le maximum $(\alpha;f(\alpha))$ et ces deux points.

**4. a)** On intègre par parties : $\displaystyle\int_a^b uv' = [uv]_a^b - \int_a^b u'v$, en dérivant le logarithme ($u = \ln t$, $u' = \dfrac{1}{t}$) et en intégrant $v' = 1$ ($v = t$).

$u'v = \dfrac{1}{t} \times t = 1$, donc :
$$I = \int_1^x \ln t\,dt = \big[t\ln t\big]_1^x - \int_1^x dt = x\ln x - x + 1.$$

Conclusion : $I = x\ln x - x + 1$.

**b)** On prend une primitive de chaque terme de l'écriture proposée ; pour $\dfrac{\ln x}{x}$, on reconnaît la forme $u'u$ avec $u = \ln x$, dont une primitive est $\dfrac{u^2}{2}$.

Une primitive de $\ln x$ est $x\ln x - x$ (d'après a), une primitive de $\dfrac{1}{x}$ est $\ln x$, et une primitive de $\dfrac{\ln x}{x}$ est $\dfrac{(\ln x)^2}{2}$.

Conclusion :
$$F(x) = x - (x\ln x - x) - \ln x + \dfrac{(\ln x)^2}{2} = 2x - x\ln x - \ln x + \dfrac{(\ln x)^2}{2}.$$

**c)** L'aire est $\displaystyle\int_1^e f(x)\,dx$ si $f \ge 0$ sur $[1;e]$ ; on vérifie le signe des deux facteurs, puis on utilise $F$ avec $\ln e = 1$ et $\ln 1 = 0$.

$F(e) = 2e - e - 1 + \dfrac{1}{2}$ et $F(1) = 2$.

Conclusion : sur $[1;e]$, $1 - \dfrac{1}{x} \ge 0$ et $1 - \ln x \ge 0$, donc $f(x) \ge 0$ et
$$S = F(e) - F(1) = \left(2e - e - 1 + \dfrac{1}{2}\right) - 2 = e - \dfrac{5}{2} \text{ u.a.} \approx 0{,}22 \text{ u.a.}$$
