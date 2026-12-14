**1) a)** On dérive terme à terme : la dérivée d'une constante est nulle, celle de $-x$ vaut $-1$ et celle de $e^x$ vaut $e^x$.

Conclusion : $g'(x) = -1 + e^x$.

**b)** Le signe de $g'(x) = e^x - 1$ se lit en comparant $e^x$ à $1 = e^0$ ; la fonction exponentielle est strictement croissante. On déduit le signe de $g$ de son minimum.
$$e^x - 1 > 0 \iff e^x > e^0 \iff x > 0, \qquad g(0) = 1 - 0 + e^0 = 2$$

Conclusion : $g'(x) > 0 \iff x > 0$ : $g$ décroît sur $]-\infty;0]$ et croît sur $[0;+\infty[$. Son minimum est $g(0) = 2 > 0$, donc $g(x) > 0$ pour tout réel $x$.

**2. a)** En $-\infty$, il n'y a pas de forme indéterminée : on regarde chaque terme. Pour la branche infinie, on divise par $x$.
$$x - 1 \to -\infty, \qquad xe^{-x} \to -\infty, \qquad \dfrac{1}{x} \to 0, \qquad e^{-x} \to +\infty$$

Conclusion : en $-\infty$ : $xe^{-x} \to -\infty$ ($x \to -\infty$ et $e^{-x} \to +\infty$), donc $\lim\limits_{x \to -\infty} f(x) = -\infty$.

$\dfrac{f(x)}{x} = 1 - \dfrac{1}{x} + e^{-x} \to +\infty$ en $-\infty$ : **branche parabolique de direction $(Oy)$** en $-\infty$.

**b)** En $+\infty$, on utilise la croissance comparée $\lim\limits_{x \to +\infty} \dfrac{x}{e^x} = 0$. Une droite est asymptote quand l'écart $f(x) - (x - 1)$ tend vers $0$ ; la position relative se lit sur le signe de cet écart ($e^{-x} > 0$).

Conclusion : en $+\infty$ : $xe^{-x} = \dfrac{x}{e^x} \to 0$, donc $\lim\limits_{x \to +\infty} f(x) = +\infty$ et $f(x) - (x - 1) = xe^{-x} \to 0$. La droite $(\Delta) : y = x - 1$ est **asymptote oblique** en $+\infty$.

$f(x) - (x - 1) = xe^{-x}$ a le signe de $x$ : $(C)$ est au-dessous de $(\Delta)$ pour $x < 0$, au-dessus pour $x > 0$, et elles se coupent en $(0;-1)$.

**3. a)** On dérive $xe^{-x}$ comme un produit $uv$ avec $u = x$ et $v = e^{-x}$ ($v' = -e^{-x}$), puis on met tout sur le dénominateur $e^x$.
$$(xe^{-x})' = 1 \times e^{-x} + x \times (-e^{-x}) = e^{-x} - xe^{-x}$$

Conclusion : $f'(x) = 1 + e^{-x} - xe^{-x} = \dfrac{e^x + 1 - x}{e^x} = \dfrac{g(x)}{e^x}$.

**b)** $e^x > 0$ et $g(x) > 0$ d'après 1) b) : le signe de $f'$ est donc positif. Les limites viennent de la question 2.

| $x$ | $-\infty$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | | $+$ | |
| $f(x)$ | $-\infty$ | ↗ | $+\infty$ |

Conclusion : $f'(x) > 0$ : $f$ est strictement croissante sur $\mathbb{R}$, de $-\infty$ à $+\infty$.

**4. a)** Deux droites sont parallèles quand elles ont le même coefficient directeur : on cherche $x$ tel que $f'(x) = 1$ (pente de $(\Delta)$), puis on écrit $y = f'(1)(x - 1) + f(1)$.
$$f'(x) - 1 = e^{-x} - xe^{-x} = (1 - x)e^{-x}, \qquad f(1) = 1 - 1 + e^{-1} = e^{-1}$$

Comme $e^{-x} > 0$, le produit est nul seulement si $1 - x = 0$.

Conclusion : tangente parallèle à $(\Delta)$ $\iff f'(x) = 1 \iff (1 - x)e^{-x} = 0 \iff x = 1$.

$A\left(1;e^{-1}\right)$ et $T : y = (x - 1) + e^{-1}$, soit $T : y = x - 1 + \dfrac{1}{e}$.

**b)** On place d'abord les droites, puis les points remarquables, et on trace $(C)$ croissante, au-dessous de $(\Delta)$ pour $x < 0$ et au-dessus pour $x > 0$, tangente à $T$ en $A$ ($e^{-1} \approx 0{,}37$).

Conclusion : on trace $(\Delta)$, $T$ (parallèle à $(\Delta)$, au-dessus), le point $A$ et le point $(0;-1)$.

**5) a)** On dérive $H$ comme un produit, avec $u = -(x + 1)$ ($u' = -1$) et $v = e^{-x}$ ($v' = -e^{-x}$). Puis, comme $f(x) = x - 1 + xe^{-x}$, une primitive de $f$ est la somme d'une primitive de $x - 1$ et de $H$.
$$H'(x) = -1 \times e^{-x} + \big(-(x + 1)\big)\big(-e^{-x}\big)$$

Conclusion : $H'(x) = -e^{-x} + (x + 1)e^{-x} = xe^{-x} = f(x) - x + 1$.

Donc $F(x) = \dfrac{x^2}{2} - x + H(x) = \dfrac{x^2}{2} - x - (x + 1)e^{-x}$ est une primitive de $f$.

**b)** L'aire entre deux courbes est l'intégrale de « celle du dessus moins celle du dessous ». D'après 2) b), $(C)$ est au-dessus de $(\Delta)$ pour $x > 0$, et la différence vaut $xe^{-x} = H'(x)$.
$$H(3) = -4e^{-3}, \qquad H(1) = -2e^{-1}$$

Conclusion : sur $[1;3]$, $(C)$ est au-dessus de $(\Delta)$, donc l'aire vaut
$$\int_1^3 xe^{-x}\,dx = H(3) - H(1) = -4e^{-3} + 2e^{-1} \text{ u.a.} \approx 0{,}54 \text{ u.a.}$$
