**1° a)** En $-\infty$, on utilise la limite de référence $\lim\limits_{x \to -\infty} xe^x = 0$. En $+\infty$, $xe^x$ est le produit de deux facteurs qui tendent vers $+\infty$.
$$\lim\limits_{x \to +\infty} x = +\infty, \qquad \lim\limits_{x \to +\infty} e^x = +\infty$$

Conclusion : $\lim\limits_{x \to -\infty} xe^x = 0$, donc $\lim\limits_{x \to -\infty} h(x) = 1$ ; et $\lim\limits_{x \to +\infty} h(x) = +\infty$.

**b)** On dérive le produit $xe^x$ avec $(uv)' = u'v + uv'$, puis on factorise par $e^x > 0$ : le signe de $h'$ est celui de $x + 1$.
$$u = x,\ u' = 1, \qquad v = e^x,\ v' = e^x, \qquad h(-1) = -e^{-1} + 1$$

Conclusion : $h'(x) = e^x + xe^x = (x + 1)e^x$, du signe de $x + 1$. $h(-1) = 1 - \dfrac{1}{e} \approx 0{,}63$.

| $x$ | $-\infty$ | | $-1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $h'(x)$ | | $-$ | $0$ | $+$ | |
| $h(x)$ | $1$ | ↘ | $1 - \frac{1}{e}$ | ↗ | $+\infty$ |

**c)** D'après le tableau, $h$ admet un minimum en $-1$ ; il suffit de montrer que ce minimum est strictement positif.
$$e > 1 \Rightarrow \dfrac{1}{e} < 1$$

Conclusion : le minimum de $h$ est $1 - \dfrac{1}{e} > 0$, donc $h(x) > 0$ pour tout réel $x$.

**2. a)** En $+\infty$, $(x - 1)e^x$ et $x$ tendent vers $+\infty$. Pour $\dfrac{f(x)}{x}$, on divise chaque terme par $x$ ; une limite infinie donne une branche parabolique de direction $(Oy)$.
$$\dfrac{x - 1}{x} = 1 - \dfrac{1}{x} \xrightarrow[x \to +\infty]{} 1, \qquad \dfrac{x}{x} = 1$$

Conclusion : $\lim\limits_{x \to +\infty} f(x) = +\infty$ et $\dfrac{f(x)}{x} = \left(1 - \dfrac{1}{x}\right)e^x + 1 \to +\infty$ : **branche parabolique de direction $(Oy)$** en $+\infty$.

**b)** En $-\infty$, on développe $(x - 1)e^x$ pour utiliser $\lim\limits_{x \to -\infty} xe^x = 0$ et $\lim\limits_{x \to -\infty} e^x = 0$. Une droite $y = x$ est asymptote quand $f(x) - x \to 0$.
$$f(x) - x = (x - 1)e^x + x - x$$

Conclusion : en $-\infty$ : $(x - 1)e^x = xe^x - e^x \to 0$, donc $\lim\limits_{x \to -\infty} f(x) = -\infty$ et $f(x) - x = (x - 1)e^x \to 0$ : $(\Delta) : y = x$ est **asymptote oblique** en $-\infty$.

**c)** La position relative se lit sur le signe de $f(x) - x$ ; comme $e^x > 0$, c'est le signe de $x - 1$.
$$f(1) = 0 \times e + 1 = 1$$

Conclusion : $f(x) - x = (x - 1)e^x$ a le signe de $x - 1$ : $\Gamma$ est au-dessous de $(\Delta)$ sur $]-\infty;1[$, au-dessus sur $]1;+\infty[$, et elles se coupent en $(1;1)$.

**3. a)** On dérive le produit $(x - 1)e^x$ avec $(uv)' = u'v + uv'$, puis on ajoute la dérivée de $x$.
$$u' = 1, \qquad v' = e^x, \qquad e^x + (x - 1)e^x = xe^x$$

Conclusion : $f'(x) = e^x + (x - 1)e^x + 1 = xe^x + 1 = h(x)$.

**b)** Le signe de $f'$ est celui de $h$, donné au 1° c) ; les limites viennent des questions 2. a) et 2. b).

Conclusion : $h(x) > 0$ : $f$ est strictement croissante sur $\mathbb{R}$, de $-\infty$ à $+\infty$.

| $x$ | $-\infty$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | | $+$ | |
| $f(x)$ | $-\infty$ | ↗ | $+\infty$ |

**c)** On rassemble l'asymptote, la position relative, le tableau et quelques points. La dérivée seconde $f'' = h'$ indique le changement de concavité.
$$f(0) = -1 \times 1 + 0 = -1, \qquad f(-1) = -2e^{-1} - 1$$

Conclusion : on trace $(\Delta)$, les points $(0;-1)$ et $(1;1)$, et la branche parabolique verticale en $+\infty$. $f'' = h'$ s'annule en $-1$ en changeant de signe : $\left(-1;-1 - \dfrac{2}{e}\right) \approx (-1;-1{,}74)$ est un point d'inflexion.
