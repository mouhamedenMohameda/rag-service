**A. 1°** Pour une équation $ay'' + by' + cy = 0$, on écrit l'équation caractéristique $ar^2 + br + c = 0$. Son discriminant est nul ($16 - 16 = 0$) : une racine double $r_0$ donne les solutions $(Ax + B)e^{r_0x}$.

Conclusion : l'équation caractéristique $r^2 - 4r + 4 = 0$ s'écrit $(r - 2)^2 = 0$ : racine double $r = 2$. La solution générale est
$$y(x) = (Ax + B)e^{2x}, \quad A, B \in \mathbb{R}.$$

**2°** On traduit les deux conditions initiales : $h(0)$ donne $B$, puis on dérive $(Ax + B)e^{2x}$ comme un produit pour obtenir $A$ grâce à $h'(0)$.
$$h'(x) = Ae^{2x} + (Ax + B) \times 2e^{2x}, \qquad A + 2 \times (-1) = -1$$

Conclusion : $h(0) = B = -1$. $h'(x) = \big(A + 2(Ax + B)\big)e^{2x}$, donc $h'(0) = A + 2B = -1$, d'où $A = 1$. Ainsi $h(x) = (x - 1)e^{2x}$.

**B. 1° a)** On calcule la limite de chaque facteur de $(x - 1)(2 + e^{2x})$ : il n'y a pas de forme indéterminée. Pour la branche en $+\infty$, on divise le premier facteur par $x$.
$$e^{2x} \to 0 \text{ en } -\infty, \qquad e^{2x} \to +\infty \text{ en } +\infty, \qquad \dfrac{x - 1}{x} = 1 - \dfrac{1}{x} \to 1$$

Conclusion : en $-\infty$ : $x - 1 \to -\infty$ et $2 + e^{2x} \to 2$, donc $\lim\limits_{x \to -\infty} f(x) = -\infty$. En $+\infty$ : $\lim\limits_{x \to +\infty} f(x) = +\infty$ et $\dfrac{f(x)}{x} = \left(1 - \dfrac{1}{x}\right)(2 + e^{2x}) \to +\infty$ : **branche parabolique de direction $(Oy)$**.

**b)** L'écart entre $(C)$ et $D$ est $h(x)$. En $-\infty$, on utilise $\lim\limits_{x \to -\infty} xe^{2x} = 0$. Le signe de l'écart donne la position ($e^{2x} > 0$).

Conclusion : $f(x) - (2x - 2) = (x - 1)e^{2x} \to 0$ en $-\infty$ : $D : y = 2x - 2$ est **asymptote oblique** en $-\infty$.

Cette différence a le signe de $x - 1$ : $(C)$ est au-dessous de $D$ sur $]-\infty;1[$, au-dessus sur $]1;+\infty[$, et elles se coupent en $(1;0)$.

**2° a)** On dérive le produit $uv$ avec $u = x - 1$ ($u' = 1$) et $v = 2 + e^{2x}$ ($v' = 2e^{2x}$), puis on dérive $(2x - 1)e^{2x}$ de la même façon.
$$2e^{2x} + 4xe^{2x} - 2e^{2x} = 4xe^{2x}$$

Conclusion : $f'(x) = (2 + e^{2x}) + (x - 1) \times 2e^{2x} = 2 + (2x - 1)e^{2x}$ et $f''(x) = 2e^{2x} + 2(2x - 1)e^{2x} = 4xe^{2x}$.

**b)** Un point d'inflexion apparaît là où $f''$ s'annule en changeant de signe ; comme $e^{2x} > 0$, $f''$ a le signe de $x$.
$$f(0) = (0 - 1)(2 + 1)$$

Conclusion : $f''$ s'annule en $0$ en changeant de signe, et $f(0) = -3$ : $A(0;-3)$ est un point d'inflexion.

**c)** Le signe de $f''$ donne les variations de $f'$ ; son minimum donne le signe de $f'$.
$$f'(0) = 2 + (0 - 1) \times 1$$

Conclusion : $f''(x)$ a le signe de $x$ : $f'$ décroît sur $]-\infty;0]$ et croît sur $[0;+\infty[$. Son minimum est $f'(0) = 1 > 0$, donc $f'(x) > 0$ sur $\mathbb{R}$.

**d)** $f' > 0$ sur $\mathbb{R}$ ; les limites viennent de 1° a).

| $x$ | $-\infty$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | | $+$ | |
| $f(x)$ | $-\infty$ | ↗ | $+\infty$ |

Conclusion : $f$ est strictement croissante sur $\mathbb{R}$, de $-\infty$ à $+\infty$.

**3° a)** Deux droites sont parallèles quand elles ont le même coefficient directeur : on résout $f'(x) = 2$, puis on écrit $y = f'\left(\dfrac{1}{2}\right)\left(x - \dfrac{1}{2}\right) + f\left(\dfrac{1}{2}\right)$.
$$e^{2 \times \frac{1}{2}} = e, \qquad \dfrac{1}{2} - 1 = -\dfrac{1}{2}$$

Comme $e^{2x} > 0$, $(2x - 1)e^{2x} = 0 \iff 2x - 1 = 0$.

Conclusion : tangente parallèle à $D$ $\iff f'(x) = 2 \iff (2x - 1)e^{2x} = 0 \iff x = \dfrac{1}{2}$.

$f\left(\dfrac{1}{2}\right) = -\dfrac{1}{2}(2 + e) = -1 - \dfrac{e}{2}$, donc $B\left(\dfrac{1}{2};-1 - \dfrac{e}{2}\right)$ et
$$T : y = 2\left(x - \dfrac{1}{2}\right) - 1 - \dfrac{e}{2} = 2x - 2 - \dfrac{e}{2}.$$

**b)** On place les droites et les points remarquables, puis on trace $(C)$ croissante, au-dessous de $D$ avant $1$ et au-dessus après, tangente à $T$ en $B$.

Conclusion : on trace $D$, $T$ (parallèle à $D$, au-dessous), $B \approx (0{,}5;-2{,}36)$, le point d'inflexion $A(0;-3)$ et le point $(1;0)$.

**c)** On multiplie par $e^{2x} > 0$ pour faire apparaître $h(x)$, l'écart entre $(C)$ et $D$ : les solutions sont les abscisses des points communs à $(C)$ et à une droite parallèle à $D$. On compte avec les variations de $h$.

Conclusion : $x - 1 = me^{-2x} \iff (x - 1)e^{2x} = m \iff f(x) - (2x - 2) = m \iff f(x) = 2x - 2 + m$.

On cherche les points communs à $(C)$ et à la droite $D_m : y = 2x - 2 + m$, parallèle à $D$.

$h(x) = (x - 1)e^{2x}$ a pour dérivée $(2x - 1)e^{2x}$ : elle décroît de $0$ (en $-\infty$) jusqu'à $h\left(\frac{1}{2}\right) = -\dfrac{e}{2}$, puis croît jusqu'à $+\infty$. L'équation $h(x) = m$ a :
- **aucune solution** si $m < -\dfrac{e}{2}$ ;
- **une solution** ($x = \frac{1}{2}$) si $m = -\dfrac{e}{2}$ ($D_m = T$) ;
- **deux solutions** si $-\dfrac{e}{2} < m < 0$ ;
- **une solution** si $m \ge 0$.
