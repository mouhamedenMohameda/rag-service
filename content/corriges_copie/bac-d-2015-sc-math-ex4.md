**Partie A**

**1. a)** On étudie chaque terme : $\ln x \to -\infty$ en $0^+$ et $\ln x \to +\infty$ en $+\infty$.

En $0^+$ : $2x^2 \to 0$ et $\ln x \to -\infty$. En $+\infty$ : $2x^2 \to +\infty$ et $\ln x \to +\infty$.

Conclusion : $\lim\limits_{x \to 0^+} g(x) = -\infty$ et $\lim\limits_{x \to +\infty} g(x) = +\infty$.

**b)** On dérive terme à terme et on étudie le signe sur $]0;+\infty[$.

$$g'(x) = 4x + \dfrac{1}{x}.$$

Sur $]0;+\infty[$, $4x > 0$ et $\dfrac{1}{x} > 0$.

Conclusion : $g'(x) = 4x + \dfrac{1}{x} > 0$ : $g$ est strictement croissante sur $]0;+\infty[$, de $-\infty$ à $+\infty$.

| $x$ | $0$ | | $+\infty$ |
|---|---|---|---|
| $g'(x)$ | ‖ | $+$ | |
| $g(x)$ | ‖ $-\infty$ | ↗ | $+\infty$ |

**2. a)** On applique le théorème de la bijection : continuité, stricte monotonie, et limites aux bornes pour l'intervalle image.

Conclusion : $g$ est continue et strictement croissante : elle réalise une bijection de $]0;+\infty[$ sur $J = \mathbb{R}$.

**b)** Comme $0 \in J$, il a un unique antécédent ; on encadre par changement de signe.

$g(0{,}54) = 2 \times 0{,}2916 + \ln 0{,}54 \approx 0{,}583 - 0{,}616 = -0{,}033$ et $g(0{,}55) = 2 \times 0{,}3025 + \ln 0{,}55 \approx 0{,}605 - 0{,}598 = 0{,}007$.

Conclusion : $0 \in J$ : une unique solution $\alpha$. $g(0{,}54) \approx -0{,}033 < 0$ et $g(0{,}55) \approx 0{,}007 > 0$, donc $0{,}54 < \alpha < 0{,}55$.

**c)** $g$ est strictement croissante et s'annule en $\alpha$ : elle est négative avant et positive après.

Conclusion : $g(x) < 0$ sur $]0;\alpha[$, $g(\alpha) = 0$, et $g(x) > 0$ sur $]\alpha;+\infty[$.

**Partie B**

**1. a)** On écrit le quotient comme un produit : en $0^+$, $\dfrac{1}{x} \to +\infty$ et $1 + \ln x \to -\infty$. Une limite infinie en un point fini donne une asymptote verticale.

Le produit tend vers $-\infty$, et on le soustrait à $2x \to 0$.

Conclusion : $\dfrac{1 + \ln x}{x} = \dfrac{1}{x}(1 + \ln x) \to -\infty$ en $0^+$, donc $\lim\limits_{x \to 0^+} f(x) = +\infty$ : la droite $x = 0$ est **asymptote verticale**.

**b)** On sépare le quotient pour faire apparaître la limite de référence $\lim\limits_{x \to +\infty} \dfrac{\ln x}{x} = 0$. Une droite $y = ax + b$ est asymptote si $f(x) - (ax + b) \to 0$.

$f(x) - 2x = -\dfrac{1 + \ln x}{x}$.

Conclusion : $\dfrac{1 + \ln x}{x} = \dfrac{1}{x} + \dfrac{\ln x}{x} \to 0$ en $+\infty$, donc $\lim\limits_{x \to +\infty} f(x) = +\infty$ et $\lim\limits_{x \to +\infty}\big(f(x) - 2x\big) = 0$. La droite $(\Delta) : y = 2x$ est **asymptote oblique** à $(C)$ en $+\infty$.

**c)** La position relative se lit sur le signe de $f(x) - 2x$. Le dénominateur $x$ est positif, et $1 + \ln x > 0 \iff \ln x > -1 \iff x > \dfrac{1}{e}$.

$f\left(\dfrac{1}{e}\right) = \dfrac{2}{e} - 0 = \dfrac{2}{e}$.

Conclusion : $f(x) - 2x = -\dfrac{1 + \ln x}{x}$ a le signe de $-(1 + \ln x)$ : $(C)$ est au-dessus de $(\Delta)$ sur $\left]0;\dfrac{1}{e}\right[$, au-dessous sur $\left]\dfrac{1}{e};+\infty\right[$, et elles se coupent en $\left(\dfrac{1}{e};\dfrac{2}{e}\right)$.

**2. a)** On dérive le quotient $\dfrac{u}{v}$ avec $u = 1 + \ln x$, $u' = \dfrac{1}{x}$, $v = x$, $v' = 1$, puis on réduit au dénominateur $x^2$.

$\left(\dfrac{1 + \ln x}{x}\right)' = \dfrac{1 - 1 - \ln x}{x^2} = -\dfrac{\ln x}{x^2}$.

Conclusion : $f'(x) = 2 - \dfrac{\frac{1}{x} \cdot x - (1 + \ln x)}{x^2} = 2 + \dfrac{\ln x}{x^2} = \dfrac{2x^2 + \ln x}{x^2} = \dfrac{g(x)}{x^2}$.

**b)** Comme $x^2 > 0$, le signe de $f'$ est celui de $g$, connu en partie A 2) c).

Conclusion : $f'(x)$ a le signe de $g(x)$ :

| $x$ | $0$ | | $\alpha$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | ‖ | $-$ | $0$ | $+$ | |
| $f(x)$ | ‖ $+\infty$ | ↘ | $f(\alpha)$ | ↗ | $+\infty$ |

**c)** On remplace $\ln\alpha$ grâce à $g(\alpha) = 0$, puis on réduit au même dénominateur.

$g(\alpha) = 0$ donne $\ln\alpha = -2\alpha^2$, donc $1 + \ln\alpha = 1 - 2\alpha^2$ et
$$f(\alpha) = 2\alpha - \dfrac{1 - 2\alpha^2}{\alpha} = \dfrac{2\alpha^2 - 1 + 2\alpha^2}{\alpha} = \dfrac{4\alpha^2 - 1}{\alpha}.$$

Conclusion : avec $\alpha \approx 0{,}548$ : $f(\alpha) \approx 0{,}37$.

**3. a)** La tangente au point d'abscisse $x_0$ a pour équation $y = f'(x_0)(x - x_0) + f(x_0)$. On utilise $\ln\dfrac{1}{e} = -1$ et $\dfrac{1}{(1/e)^2} = e^2$.

$-(2 - e^2) \times \dfrac{1}{e} + \dfrac{2}{e} = -\dfrac{2}{e} + e + \dfrac{2}{e} = e$.

Conclusion : $f\left(\dfrac{1}{e}\right) = \dfrac{2}{e}$ et $f'\left(\dfrac{1}{e}\right) = 2 + \dfrac{-1}{1/e^2} = 2 - e^2$, donc
$$(T) : y = (2 - e^2)\left(x - \dfrac{1}{e}\right) + \dfrac{2}{e} = (2 - e^2)x + e.$$

**b)** On rassemble les éléments trouvés pour le tracé.

Conclusion : on trace l'asymptote $x = 0$, l'asymptote $(\Delta) : y = 2x$, le point $\left(\dfrac{1}{e};\dfrac{2}{e}\right)$ avec la tangente $(T)$, et le minimum $(\alpha;f(\alpha))$. L'unité est 2 cm.

**4. a)** On prend une primitive de chaque terme. Pour $\dfrac{\ln x}{x}$, on reconnaît la forme $u'u$ avec $u = \ln x$, dont une primitive est $\dfrac{u^2}{2}$.

Une primitive de $2x$ est $x^2$.

Conclusion : une primitive de $\dfrac{1 + \ln x}{x} = \dfrac{1}{x} + \dfrac{1}{x}\ln x$ est $\ln x + \dfrac{(\ln x)^2}{2}$, donc
$$F(x) = x^2 - \ln x - \dfrac{(\ln x)^2}{2}.$$

**b)** L'aire est $\displaystyle\int_{1/e}^{1} f(x)\,dx$ si $f \ge 0$ sur l'intervalle ; on le vérifie grâce au minimum, puis on calcule avec $F$, en utilisant $\ln 1 = 0$ et $\ln\dfrac{1}{e} = -1$.

$F(1) = 1$ et $F\left(\dfrac{1}{e}\right) = \dfrac{1}{e^2} + 1 - \dfrac{1}{2}$.

Conclusion : le minimum de $f$ est $f(\alpha) = \dfrac{4\alpha^2 - 1}{\alpha} > 0$ (car $4\alpha^2 \approx 1{,}2 > 1$), donc $f > 0$ et l'aire vaut
$$\int_{1/e}^{1} f(x)\,dx = F(1) - F\left(\dfrac{1}{e}\right) = 1 - \left(\dfrac{1}{e^2} + 1 - \dfrac{1}{2}\right) = \dfrac{1}{2} - \dfrac{1}{e^2} \text{ u.a.} \approx 0{,}36 \text{ u.a.}$$

(Avec l'unité de 2 cm, 1 u.a. $= 4$ cm², soit environ $1{,}46$ cm².)
