**1° a)** En $+\infty$, les deux facteurs tendent vers $+\infty$ : pas de forme indéterminée. Pour la branche, on divise le premier facteur par $x$ : $\dfrac{2x - 2}{x} = 2 - \dfrac{2}{x} \to 2$.

Conclusion : $\lim\limits_{x \to +\infty} f(x) = +\infty$ (produit de deux facteurs tendant vers $+\infty$) et $\dfrac{f(x)}{x} = \left(2 - \dfrac{2}{x}\right)(1 + e^x) \to +\infty$ : **branche parabolique de direction $(Oy)$** en $+\infty$.

**b)** En $-\infty$, $1 + e^x \to 1$ et $2x - 2 \to -\infty$. Pour l'écart, on développe et on utilise la limite de référence $\lim\limits_{x \to -\infty} xe^x = 0$.
$$f(x) = (2x - 2) + (2x - 2)e^x$$

Conclusion : $\lim\limits_{x \to -\infty} f(x) = -\infty$ et $f(x) - (2x - 2) = (2x - 2)e^x = 2xe^x - 2e^x \to 0$.

**c)** Une droite est asymptote oblique quand l'écart tend vers $0$. La position relative se lit sur le signe de l'écart ; comme $e^x > 0$, il a le signe de $2x - 2$.

Conclusion : la droite $D : y = 2x - 2$ est **asymptote oblique** à $\Gamma$ en $-\infty$.

$f(x) - (2x - 2) = (2x - 2)e^x$ a le signe de $x - 1$ : $\Gamma$ est au-dessous de $D$ sur $]-\infty;1[$, au-dessus sur $]1;+\infty[$, et elles se coupent en $(1;0)$.

**2° a)** On dérive le produit $uv$ avec $u = 2x - 2$ ($u' = 2$) et $v = 1 + e^x$ ($v' = e^x$) ; puis on dérive $2xe^x$ comme un produit.
$$2 + 2e^x + 2xe^x - 2e^x = 2 + 2xe^x$$

Conclusion : $f'(x) = 2(1 + e^x) + (2x - 2)e^x = 2 + 2xe^x$ et $f''(x) = 2e^x + 2xe^x = (2x + 2)e^x$.

**b)** Le signe de $f''$ donne les variations de $f'$ ; le minimum de $f'$ donne son signe.
$$f'(-1) = 2 + 2 \times (-1) \times e^{-1} = 2 - \dfrac{2}{e}, \qquad e > 1$$

Conclusion : $f''(x)$ a le signe de $x + 1$ : $f'$ décroît sur $]-\infty;-1]$ et croît sur $[-1;+\infty[$. Son minimum est $f'(-1) = 2 - \dfrac{2}{e} > 0$, donc $f'(x) > 0$ pour tout $x$.

**c)** $f' > 0$ sur $\mathbb{R}$ ; les limites viennent de 1°.

| $x$ | $-\infty$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | | $+$ | |
| $f(x)$ | $-\infty$ | ↗ | $+\infty$ |

Conclusion : $f$ est strictement croissante sur $\mathbb{R}$, de $-\infty$ à $+\infty$.

**3° a)** On résout $f(x) = 0$ : un produit est nul quand l'un de ses facteurs est nul.

Conclusion : $f(x) = 0 \iff x = 1$ (car $1 + e^x > 0$) : le point d'intersection est $(1;0)$.

**b)** La tangente au point d'abscisse $0$ a pour équation $y = f'(0)(x - 0) + f(0)$.
$$f(0) = (-2)(1 + 1), \qquad f'(0) = 2 + 0$$

Conclusion : $f(0) = -4$ et $f'(0) = 2$ : $T : y = 2x - 4$.

**c)** On place les droites et les points remarquables. $f''$ s'annule en $-1$ en changeant de signe : c'est un point d'inflexion.
$$f(-1) = (-4)\left(1 + \dfrac{1}{e}\right) = -4 - \dfrac{4}{e}$$

Conclusion : on trace $D$, $T$ (parallèle à $D$, au-dessous), le point $(0;-4)$, le point $(1;0)$ et le point d'inflexion $(-1;f(-1)) = \left(-1;-4 - \dfrac{4}{e}\right)$.

**d)** Le membre de gauche est l'écart $f(x) - (2x - 2)$ : les solutions sont les abscisses des points communs à $\Gamma$ et à une droite parallèle à $D$. On compte les solutions avec les variations de cet écart.

Conclusion : $(2x - 2)e^x = 2 + m \iff f(x) - (2x - 2) = 2 + m \iff f(x) = 2x + m$.

On cherche les points communs à $\Gamma$ et à $D_m : y = 2x + m$, parallèle à $D$ (et à $T$, qui est $D_{-4}$).

$h(x) = (2x - 2)e^x$ a pour dérivée $2xe^x$ : elle décroît de $0$ (en $-\infty$) jusqu'à $h(0) = -2$, puis croît jusqu'à $+\infty$. L'équation $h(x) = 2 + m$ a :
- **aucune solution** si $m < -4$ ;
- **une solution** ($x = 0$) si $m = -4$ ($D_m = T$) ;
- **deux solutions** si $-4 < m < -2$ ;
- **une solution** si $m \ge -2$.

**4° a)** On intègre par parties : $\displaystyle\int_a^b uv' = [uv]_a^b - \int_a^b u'v$, avec $u' = 2$ et $v = e^x$.
$$\big[(2x - 2)e^x\big]_0^1 = 0 \times e - (-2) \times 1 = 2, \qquad \int_0^1 2e^x\,dx = 2(e - 1)$$

Conclusion : par parties, avec $u = 2x - 2$ et $v' = e^x$ :
$$I = \big[(2x - 2)e^x\big]_0^1 - \int_0^1 2e^x\,dx = (0 + 2) - 2(e - 1) = 4 - 2e.$$

**b)** Sur $[0;1]$, $f$ est négative : l'aire est l'opposé de l'intégrale. On développe $f(x) = (2x - 2) + (2x - 2)e^x$ pour utiliser $I$.
$$\int_0^1 (2x - 2)\,dx = \big[x^2 - 2x\big]_0^1 = -1$$

Conclusion : sur $[0;1]$, $f(x) \le 0$ (car $2x - 2 \le 0$). Or $\displaystyle\int_0^1 f(x)\,dx = \int_0^1 (2x - 2)\,dx + I = -1 + 4 - 2e = 3 - 2e$. Donc
$$A = 2e - 3 \text{ u.a.} \approx 2{,}44 \text{ u.a.}$$
