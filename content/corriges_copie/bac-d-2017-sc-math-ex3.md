**1° a)** En $-\infty$, on regarde chaque facteur : il n'y a pas de forme indéterminée. Pour la branche infinie, on divise par $x$ en écrivant $\dfrac{x + 2}{x} = 1 + \dfrac{2}{x}$.
$$e^{-x} \to +\infty \text{ quand } x \to -\infty, \qquad 1 + \dfrac{2}{x} \to 1$$

Conclusion : en $-\infty$ : $x + 2 \to -\infty$ et $1 + e^{-x} \to +\infty$, donc $\lim\limits_{x \to -\infty} f(x) = -\infty$.

$\dfrac{f(x)}{x} = \left(1 + \dfrac{2}{x}\right)(1 + e^{-x}) \to +\infty$ : **branche parabolique de direction $(Oy)$** en $-\infty$.

**b)** On développe le produit et on écrit $e^{-x} = \dfrac{1}{e^x}$. En $+\infty$, on utilise la croissance comparée $\lim\limits_{x \to +\infty} \dfrac{x}{e^x} = 0$.

Conclusion : $f(x) = (x + 2) + (x + 2)e^{-x} = x + 2 + \dfrac{x}{e^x} + \dfrac{2}{e^x}$.

En $+\infty$ : $\dfrac{x}{e^x} \to 0$ et $\dfrac{2}{e^x} \to 0$, donc $\lim\limits_{x \to +\infty} f(x) = +\infty$ et $\lim\limits_{x \to +\infty}\big(f(x) - (x + 2)\big) = 0$.

**c)** Une droite $y = ax + b$ est asymptote oblique quand l'écart $f(x) - (ax + b)$ tend vers $0$ ; c'est ce qu'on vient d'obtenir avec $a = 1$ et $b = 2$.

Conclusion : la droite $D : y = x + 2$ est **asymptote oblique** à $\Gamma$ en $+\infty$.

**d)** On étudie le signe de l'écart. Comme $e^{-x} > 0$, il a le signe de $x + 2$.

Conclusion : $f(x) - (x + 2) = (x + 2)e^{-x}$ a le signe de $x + 2$ : $\Gamma$ est au-dessous de $D$ sur $]-\infty;-2[$, au-dessus sur $]-2;+\infty[$, et elles se coupent en $(-2;0)$.

**2° a)** On dérive le produit $uv$ avec $u = x + 2$ ($u' = 1$) et $v = 1 + e^{-x}$ ($v' = -e^{-x}$), puis on regroupe les termes en $e^{-x}$.
$$e^{-x} - (x + 2)e^{-x} = (1 - x - 2)e^{-x} = -(x + 1)e^{-x}$$

Conclusion : $f'(x) = 1 + e^{-x} - (x + 2)e^{-x} = 1 - (x + 1)e^{-x}$.

**b)** Pour étudier $f'$, on la dérive à son tour (produit $(x + 1)e^{-x}$). Le minimum de $f'$ donne ensuite son signe.
$$f'(0) = 1 - 1 \times e^0 = 0$$

Conclusion : $f''(x) = -e^{-x} + (x + 1)e^{-x} = xe^{-x}$, du signe de $x$ : $f'$ décroît sur $]-\infty;0]$ et croît sur $[0;+\infty[$. Son minimum est $f'(0) = 0$.

Donc $f'(x) \ge 0$ pour tout $x$, avec égalité seulement en $x = 0$.

**c)** $f'$ est positive et ne s'annule qu'en un point isolé : $f$ est strictement croissante. On calcule $f(0)$ et on reprend les limites de 1°.
$$f(0) = 2 \times (1 + 1) = 4$$

Conclusion : $f$ est strictement croissante sur $\mathbb{R}$ :

| $x$ | $-\infty$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $+$ | |
| $f(x)$ | $-\infty$ | ↗ | $4$ | ↗ | $+\infty$ |

**3° a)** Deux droites sont parallèles quand elles ont le même coefficient directeur : on résout $f'(x) = 1$ (pente de $D$), puis on écrit $y = f'(-1)(x + 1) + f(-1)$.

Comme $e^{-x} > 0$, $(x + 1)e^{-x} = 0 \iff x + 1 = 0$.

Conclusion : tangente parallèle à $D$ $\iff f'(x) = 1 \iff (x + 1)e^{-x} = 0 \iff x = -1$.

$f(-1) = 1 \times (1 + e) = 1 + e$, donc $A(-1;1 + e)$ et $T : y = (x + 1) + 1 + e$, soit $T : y = x + 2 + e$.

**b)** Avec l'axe des ordonnées, on calcule $f(0)$. Avec l'axe des abscisses, on résout $f(x) = 0$ : un produit est nul quand un facteur l'est, et $1 + e^{-x} > 0$.

Conclusion : $f(0) = 4$ : point $(0;4)$. $f(x) = 0 \iff x = -2$ : point $(-2;0)$.

**c)** On trace d'abord les droites, puis les points trouvés, et on dessine $\Gamma$ croissante, au-dessous de $D$ avant $-2$ et au-dessus après, tangente à $T$ en $A$.

Conclusion : on trace $D$, $T$ (parallèle à $D$, au-dessus), $A(-1;1 + e) \approx (-1;3{,}72)$, les points $(-2;0)$ et $(0;4)$. En $(0;4)$, $f''$ s'annule en changeant de signe : c'est un point d'inflexion, où la tangente est horizontale ($f'(0) = 0$).

**4° a)** Une primitive de $e^{-x}$ est $-e^{-x}$ : on intègre directement et on évalue aux bornes ($e^{-(-2)} = e^2$).

Conclusion : $I = \displaystyle\int_{-2}^{0} 2e^{-x}\,dx = \big[-2e^{-x}\big]_{-2}^{0} = -2 + 2e^2 = 2e^2 - 2$.

**b)** On intègre par parties : $\displaystyle\int_a^b uv' = [uv]_a^b - \int_a^b u'v$, avec $u' = 1$, donc $-u'v = e^{-x}$.
$$\big[-xe^{-x}\big]_{-2}^{0} = 0 - \big(-(-2)e^{2}\big) = -2e^2$$

Conclusion : par parties, avec $u = x$ et $v' = e^{-x}$ ($v = -e^{-x}$) :
$$J = \big[-xe^{-x}\big]_{-2}^{0} + \int_{-2}^{0} e^{-x}\,dx = (0 - 2e^2) + \big[-e^{-x}\big]_{-2}^{0} = -2e^2 + (-1 + e^2) = -e^2 - 1.$$

**c)** L'aire entre deux courbes est l'intégrale de « celle du dessus moins celle du dessous ». D'après 1° d), $\Gamma$ est au-dessus de $D$ sur $]-2;+\infty[$, et l'écart vaut $(x + 2)e^{-x} = xe^{-x} + 2e^{-x}$.
$$J + I = (-e^2 - 1) + (2e^2 - 2) = e^2 - 3$$

Conclusion : sur $[-2;0]$, $\Gamma$ est au-dessus de $D$, donc l'aire vaut
$$\int_{-2}^{0}\big(f(x) - (x + 2)\big)\,dx = \int_{-2}^{0}(xe^{-x} + 2e^{-x})\,dx = J + I = e^2 - 3 \text{ u.a.} \approx 4{,}39 \text{ u.a.}$$

**5°** On multiplie l'équation par $e^{-x} > 0$ pour faire apparaître l'écart $f(x) - (x + 2)$, puis on interprète comme l'intersection de $\Gamma$ avec une droite parallèle à $D$. On compte les solutions avec les variations de cet écart.

Conclusion : $x + 2 = (m - 2)e^x \iff (x + 2)e^{-x} = m - 2 \iff f(x) - (x + 2) = m - 2 \iff f(x) = x + m$.

On cherche les points communs à $\Gamma$ et à la droite $D_m : y = x + m$, parallèle à $D$.

$h(x) = (x + 2)e^{-x}$ a pour dérivée $-(x + 1)e^{-x}$ : elle croît de $-\infty$ jusqu'à $h(-1) = e$, puis décroît vers $0$ (sans l'atteindre). L'équation $h(x) = m - 2$ a :
- **aucune solution** si $m > 2 + e$ ($D_m$ au-dessus de $T$) ;
- **une solution** ($x = -1$) si $m = 2 + e$ ($D_m = T$) ;
- **deux solutions** si $2 < m < 2 + e$ ;
- **une solution** si $m \le 2$.
