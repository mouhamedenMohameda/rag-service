**1° a)** En $-\infty$, il n'y a pas de forme indéterminée : un polynôme se comporte comme son terme de plus haut degré, et $e^{-x} \to +\infty$. Pour $\dfrac{f(x)}{x}$, on divise le polynôme par $x$ ; une limite infinie donne une branche parabolique de direction $(Oy)$.
$$x^2 - x - 1 \underset{x \to -\infty}{\sim} x^2 \to +\infty, \qquad x - 1 - \dfrac{1}{x} \xrightarrow[x \to -\infty]{} -\infty$$

Conclusion : en $-\infty$ : $x^2 - x - 1 \to +\infty$ et $e^{-x} \to +\infty$, donc $\lim\limits_{x \to -\infty} f(x) = +\infty$.

$\dfrac{f(x)}{x} = \left(x - 1 - \dfrac{1}{x}\right)e^{-x} + \dfrac{1}{x} \to -\infty$ : **branche parabolique de direction $(Oy)$** en $-\infty$.

**b)** En $+\infty$, on développe et on utilise les croissances comparées : $x^ne^{-x} = \dfrac{x^n}{e^x} \to 0$. Une limite finie donne une asymptote horizontale.
$$(x^2 - x - 1)e^{-x} = x^2e^{-x} - xe^{-x} - e^{-x}$$

Conclusion : en $+\infty$ : $x^2e^{-x} \to 0$, $xe^{-x} \to 0$ et $e^{-x} \to 0$, donc $\lim\limits_{x \to +\infty} f(x) = 1$ : $(\Delta) : y = 1$ est **asymptote horizontale** en $+\infty$.

**c)** On calcule le discriminant du trinôme pour trouver ses racines ; il est du signe de $a = 1$ à l'extérieur des racines. Comme $e^{-x} > 0$, $f(x) - 1$ a le signe de ce trinôme.
$$\Delta = (-1)^2 - 4 \times 1 \times (-1) = 5, \qquad x = \dfrac{1 \pm \sqrt{5}}{2}$$

Conclusion : $x^2 - x - 1$ a pour racines $x_1 = \dfrac{1 - \sqrt{5}}{2} \approx -0{,}62$ et $x_2 = \dfrac{1 + \sqrt{5}}{2} \approx 1{,}62$ : il est positif à l'extérieur de $[x_1;x_2]$ et négatif à l'intérieur.

$f(x) - 1 = (x^2 - x - 1)e^{-x}$ a le même signe : $\Gamma$ est au-dessus de $(\Delta)$ sur $]-\infty;x_1[ \cup ]x_2;+\infty[$, au-dessous sur $]x_1;x_2[$, et elles se coupent aux points d'abscisses $x_1$ et $x_2$.

**2° a)** On dérive le produit $(x^2 - x - 1)e^{-x}$ avec $(uv)' = u'v + uv'$ et $(e^{-x})' = -e^{-x}$, puis on factorise. Le signe de $f'$ est celui de $x(3 - x)$, positif entre les racines $0$ et $3$.
$$u' = 2x - 1, \qquad (2x - 1) - (x^2 - x - 1) = -x^2 + 3x, \qquad f(3) = (9 - 3 - 1)e^{-3} + 1$$

Conclusion : $f'(x) = (2x - 1)e^{-x} - (x^2 - x - 1)e^{-x} = (-x^2 + 3x)e^{-x} = x(3 - x)e^{-x}$.

$f(0) = 0$ et $f(3) = 1 + 5e^{-3} \approx 1{,}25$.

| $x$ | $-\infty$ | | $0$ | | $3$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | $0$ | $-$ | |
| $f(x)$ | $+\infty$ | ↘ | $0$ | ↗ | $1 + 5e^{-3}$ | ↘ | $1$ |

**b)** On rassemble l'asymptote, la position relative, le tableau de variation et la branche parabolique en $-\infty$.

Conclusion : on trace $(\Delta)$, le minimum $O(0;0)$, le maximum $(3;1 + 5e^{-3})$ et les points d'abscisses $x_1$ et $x_2$ sur $(\Delta)$.

**3° a)** On calcule $f''$ en dérivant $f'(x) = (-x^2 + 3x)e^{-x}$ comme un produit, puis on remplace dans le membre de gauche et on regroupe les coefficients de $e^{-x}$.
$$(-x^2 + 3x)' = -2x + 3, \qquad x^2 - 5x + 3 - 2x^2 + 6x + x^2 - x - 1 = 2$$

Conclusion : $f''(x) = (2x - 3)e^{-x} - (-x^2 + 3x)e^{-x} = (x^2 - 5x + 3)e^{-x}$. Donc
$$f'' + 2f' + f = \big(x^2 - 5x + 3 + 2(-x^2 + 3x) + x^2 - x - 1\big)e^{-x} + 1 = 2e^{-x} + 1.$$

**b)** On isole $f$ dans l'équation : une primitive de $f''$ est $f'$, une primitive de $f'$ est $f$, et une primitive de $2e^{-x}$ est $-2e^{-x}$. Pour l'aire, $\Gamma$ est sous $(\Delta)$ sur $[0;1]$, donc on intègre $1 - f$.
$$f'(1) = 1 \times 2 \times e^{-1} = \dfrac{2}{e}, \qquad f(1) = (1 - 1 - 1)e^{-1} + 1 = 1 - \dfrac{1}{e}$$

Conclusion : d'après a), $f = 2e^{-x} + 1 - f'' - 2f'$, donc une primitive de $f$ est
$$F(x) = -2e^{-x} + x - f'(x) - 2f(x).$$

Sur $[0;1] \subset [x_1;x_2]$, $\Gamma$ est au-dessous de $(\Delta)$, donc $A = \displaystyle\int_0^1 \big(1 - f(x)\big)\,dx = 1 - \big(F(1) - F(0)\big)$.

$F(0) = -2 - 0 - 0 = -2$ et $F(1) = -\dfrac{2}{e} + 1 - \dfrac{2}{e} - 2\left(1 - \dfrac{1}{e}\right) = -1 - \dfrac{2}{e}$, donc $\displaystyle\int_0^1 f(x)\,dx = 1 - \dfrac{2}{e}$ et
$$A = \dfrac{2}{e} \text{ u.a.} \approx 0{,}74 \text{ u.a.}$$
