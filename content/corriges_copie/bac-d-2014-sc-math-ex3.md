**1. a)** En $-\infty$, la forme « $+\infty \times 0$ » est indéterminée : on développe pour faire apparaître les limites de référence $\lim\limits_{x \to -\infty} x^ne^x = 0$.

$$f(x) = x^2e^x + 2xe^x + e^x.$$

$\lim\limits_{x \to -\infty} x^2e^x = 0$, $\lim\limits_{x \to -\infty} xe^x = 0$ et $\lim\limits_{x \to -\infty} e^x = 0$.

Conclusion : $f(x) = x^2e^x + 2xe^x + e^x$, et chacun des termes tend vers $0$ en $-\infty$. Donc $\lim\limits_{x \to -\infty} f(x) = 0$ : l'axe des abscisses ($y = 0$) est **asymptote** à $(C)$ en $-\infty$.

**b)** En $+\infty$, les deux facteurs tendent vers $+\infty$. Pour la branche infinie, on étudie $\dfrac{f(x)}{x}$ en remarquant que $x^2 + 2x + 1 = (x + 1)^2$.

$(x + 1)^2 \to +\infty$ et $e^x \to +\infty$, donc $f(x) \to +\infty$.

$\dfrac{(x + 1)^2}{x} = x + 2 + \dfrac{1}{x} \to +\infty$ et $e^x \to +\infty$.

Conclusion : $\lim\limits_{x \to +\infty} f(x) = +\infty$ et $\dfrac{f(x)}{x} = \dfrac{(x + 1)^2}{x}e^x \to +\infty$ : **branche parabolique de direction $(Oy)$** en $+\infty$.

**2. a)** On dérive le produit avec $(uv)' = u'v + uv'$, on factorise par $e^x$, puis on factorise le trinôme. Une tangente est horizontale là où $f'$ s'annule.

$$f'(x) = (2x + 2)e^x + (x^2 + 2x + 1)e^x = (x^2 + 4x + 3)e^x = (x + 1)(x + 3)e^x.$$

$f(-3) = (9 - 6 + 1)e^{-3} = 4e^{-3}$ et $f(-1) = 0$.

Conclusion : $f'$ s'annule en $-3$ et en $-1$ : $(C)$ a deux tangentes horizontales :
- au point $\left(-3;4e^{-3}\right)$, d'équation $y = 4e^{-3}$ ;
- au point $(-1;0)$, d'équation $y = 0$.

**b)** Comme $e^x > 0$, $f'(x)$ a le signe du trinôme $(x + 1)(x + 3)$ : positif à l'extérieur des racines $-3$ et $-1$, négatif entre elles.

Conclusion :

| $x$ | $-\infty$ | | $-3$ | | $-1$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | $0$ | $+$ | |
| $f(x)$ | $0$ | ↗ | $4e^{-3}$ | ↘ | $0$ | ↗ | $+\infty$ |

($4e^{-3} \approx 0{,}2$.)

**3)** Avec l'axe des abscisses, on résout $f(x) = 0$ (et $e^x \neq 0$) ; avec l'axe des ordonnées, on calcule $f(0)$.

$f(x) = 0 \iff (x + 1)^2 = 0 \iff x = -1$ : le seul point commun avec l'axe des abscisses est $(-1;0)$, où $(C)$ est tangente à l'axe. Avec l'axe des ordonnées : $f(0) = 1$, point $(0;1)$.

Conclusion : $(C)$ coupe les axes en $(-1;0)$ et $(0;1)$. On trace $(C)$ avec l'asymptote $y = 0$ en $-\infty$, le maximum local $\left(-3;4e^{-3}\right)$ et la branche parabolique verticale en $+\infty$.

**4) a)** On applique le théorème de la bijection : $g$ est continue et strictement monotone sur $[0;+\infty[$, et l'image est donnée par $g(0)$ et la limite en $+\infty$.

Sur $[0;+\infty[$, $f'(x) > 0$ et $g(0) = 1$, $\lim\limits_{x \to +\infty} g(x) = +\infty$.

Conclusion : sur $[0;+\infty[$, $g$ est continue et strictement croissante : elle réalise une bijection de $[0;+\infty[$ sur $J = [1;+\infty[$.

**b)** La tangente au point d'abscisse $0$ a pour équation $y = f'(0)x + f(0)$. Pour la réciproque, $\left(g^{-1}\right)'(y_0) = \dfrac{1}{g'(x_0)}$ où $g(x_0) = y_0$ et $g'(x_0) \neq 0$.

$f'(0) = (0 + 1)(0 + 3)e^0 = 3$.

Conclusion : $f(0) = 1$ et $f'(0) = 3$ : $T : y = 3x + 1$. $g(0) = 1$ et $g'(0) = 3 \neq 0$, donc $\left(g^{-1}\right)'(1) = \dfrac{1}{g'(0)} = \dfrac{1}{3}$.

**5. a)** $F$ est une primitive de $f$ si $F' = f$. On dérive $F$, on factorise par $e^x$, puis on identifie les coefficients des deux polynômes.

$$F'(x) = (2ax + b)e^x + (ax^2 + bx + c)e^x = \big(ax^2 + (2a + b)x + b + c\big)e^x.$$

$F' = f \iff a = 1$, $2a + b = 2$ et $b + c = 1$, soit $a = 1$, $b = 0$ et $c = 1$.

Conclusion :
$$F(x) = (x^2 + 1)e^x.$$

**b)** L'aire entre la courbe et l'axe des abscisses est $\displaystyle\int_{-1}^{0} f(x)\,dx$ si $f \ge 0$ sur $[-1;0]$ ; on la calcule avec la primitive $F$.

$f(x) = (x + 1)^2e^x \ge 0$. $F(0) = 1$ et $F(-1) = 2e^{-1}$.

Conclusion : $f \ge 0$, donc l'aire vaut
$$\int_{-1}^{0} f(x)\,dx = F(0) - F(-1) = 1 - 2e^{-1} \approx 0{,}26 \text{ cm}^2.$$
