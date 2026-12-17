**1° a)** En $-\infty$, il n'y a pas de forme indéterminée : on regarde la limite de chaque facteur, avec $-x \to +\infty$. Pour $\dfrac{f(x)}{x}$, on divise chaque terme par $x$ ; une limite infinie donne une branche parabolique de direction $(Oy)$.
$$\lim\limits_{x \to -\infty} e^{-x} = +\infty, \qquad \dfrac{x + 2}{x} = 1 + \dfrac{2}{x} \xrightarrow[x \to -\infty]{} 1$$

Conclusion : en $-\infty$ : $x + 2 \to -\infty$ et $e^{-x} \to +\infty$, donc $(x + 2)e^{-x} \to -\infty$ et $\lim\limits_{x \to -\infty} f(x) = -\infty$.

$\dfrac{f(x)}{x} = \dfrac{1}{x} + \left(1 + \dfrac{2}{x}\right)e^{-x} \to +\infty$ : **branche parabolique de direction $(Oy)$** en $-\infty$.

**b)** On écrit $e^{-x} = \dfrac{1}{e^x}$ et on développe. En $+\infty$, on utilise la limite de référence $\lim\limits_{x \to +\infty} \dfrac{e^x}{x} = +\infty$, donc $\dfrac{x}{e^x} \to 0$. Une limite finie en $+\infty$ donne une asymptote horizontale.
$$(x + 2)e^{-x} = \dfrac{x + 2}{e^x} = \dfrac{x}{e^x} + \dfrac{2}{e^x}$$

Conclusion : $f(x) = 1 + (x + 2)e^{-x} = 1 + \dfrac{x}{e^x} + \dfrac{2}{e^x}$. En $+\infty$, $\dfrac{x}{e^x} \to 0$ et $\dfrac{2}{e^x} \to 0$, donc $\lim\limits_{x \to +\infty} f(x) = 1$ : la droite $y = 1$ est **asymptote horizontale** en $+\infty$.

**2°** On dérive le produit $(x + 2)e^{-x}$ avec $(uv)' = u'v + uv'$ et $(e^{-x})' = -e^{-x}$, puis on factorise par $e^{-x} > 0$.
$$u' = 1, \qquad v' = -e^{-x}, \qquad 1 - (x + 2) = -x - 1, \qquad f(-1) = 1 + 1 \times e^{1}$$

Conclusion : $f'(x) = e^{-x} - (x + 2)e^{-x} = -(x + 1)e^{-x}$, du signe de $-(x + 1)$. $f(-1) = 1 + e$.

| $x$ | $-\infty$ | | $-1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | |
| $f(x)$ | $-\infty$ | ↗ | $1 + e$ | ↘ | $1$ |

**3°** On découpe $\mathbb{R}$ selon le tableau. Sur $]-\infty;-1]$, on applique le théorème des valeurs intermédiaires à une fonction continue et strictement croissante, puis on encadre $\alpha$.
$$e^{2{,}2} \approx 9{,}03, \qquad f(-2) = 1 + 0 \times e^{2}$$

Conclusion : sur $[-1;+\infty[$, $f(x) > 1 > 0$ : pas de solution. Sur $]-\infty;-1]$, $f$ croît strictement de $-\infty$ à $1 + e$ : une seule solution $\alpha$.

$f(-2{,}2) = 1 - 0{,}2e^{2{,}2} \approx -0{,}81 < 0$ et $f(-2) = 1 > 0$, donc $-2{,}2 < \alpha < -2$ ($\alpha \approx -2{,}12$).

**4° a)** Un point d'inflexion correspond à une dérivée seconde qui s'annule en changeant de signe. On dérive $f'(x) = -(x + 1)e^{-x}$ comme un produit ; $f''(x)$ a le signe de $x$. Puis on écrit la tangente $y = f'(0)(x - 0) + f(0)$.
$$\big(-(x + 1)\big)' = -1, \qquad f(0) = 1 + 2 \times 1, \qquad f'(0) = -1 \times 1$$

Conclusion : $f''(x) = -e^{-x} + (x + 1)e^{-x} = xe^{-x}$ s'annule en $0$ en changeant de signe. $f(0) = 3$ : $I(0;3)$ est un point d'inflexion.

$f'(0) = -1$, donc $T : y = -x + 3$.

**b)** On rassemble l'asymptote, le tableau de variation, le point d'inflexion avec sa tangente et le point d'intersection avec l'axe des abscisses.

Conclusion : on trace l'asymptote $y = 1$, le maximum $(-1;1 + e) \approx (-1;3{,}72)$, le point d'inflexion $I(0;3)$ avec $T$, et le point $(\alpha;0)$.

**5° a)** La courbe coupe l'axe des abscisses en $\alpha$ et l'axe des ordonnées en $(0;3)$ ; entre les deux, $f$ est positive (elle croît de $0$ à $1 + e$ puis reste au-dessus de $1$). L'aire d'un domaine sous une courbe positive est l'intégrale de $f$.
$$f(\alpha) = 0, \qquad f(x) \geq 0 \text{ pour } x \in [\alpha;0]$$

Conclusion : la partie fermée par $(C)$ et les axes est comprise entre $x = \alpha$ et $x = 0$, où $f(x) \ge 0$. L'unité est 1 cm, donc $S = \displaystyle\int_\alpha^0 f(x)\,dx$ cm².

**b)** On dérive $h$ comme un produit, puis on compare avec $f$. Une primitive de $1$ est $x$, et une primitive de $h'$ est $h$.
$$\big(-(x + 3)\big)' = -1, \qquad -1 + (x + 3) = x + 2$$

Conclusion : $h'(x) = -e^{-x} + (x + 3)e^{-x} = (x + 2)e^{-x}$, donc $1 + h'(x) = f(x)$. Une primitive de $f$ est $F(x) = x + h(x) = x - (x + 3)e^{-x}$.

**c)** On traduit $f(\alpha) = 0$ pour exprimer $e^{-\alpha}$, puis on calcule $S = F(0) - F(\alpha)$ en remplaçant $e^{-\alpha}$ et en réduisant au même dénominateur.
$$F(0) = 0 - 3 \times 1 = -3, \qquad F(\alpha) = \alpha - (\alpha + 3)e^{-\alpha}$$

Conclusion : $f(\alpha) = 0$ donne $(\alpha + 2)e^{-\alpha} = -1$, soit $e^{-\alpha} = \dfrac{-1}{\alpha + 2}$ (car $\alpha + 2 \neq 0$). Donc
$$S = F(0) - F(\alpha) = -3 - \alpha + (\alpha + 3)e^{-\alpha} = -3 - \alpha - \dfrac{\alpha + 3}{\alpha + 2} = \dfrac{-(\alpha + 3)(\alpha + 2) - (\alpha + 3)}{\alpha + 2} = \dfrac{-(\alpha + 3)^2}{\alpha + 2}.$$

(Numériquement, $S \approx 6{,}45$ cm².)
