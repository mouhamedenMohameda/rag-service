**1° a)** En $-\infty$, chaque terme tend vers $-\infty$ : pas de forme indéterminée. En $+\infty$, on écrit $xe^{-x} = \dfrac{x}{e^x}$ et on utilise la croissance comparée $\lim\limits_{x \to +\infty} \dfrac{x}{e^x} = 0$.
$$2x - 1 \to -\infty \text{ en } -\infty, \qquad 2x - 1 \to +\infty \text{ en } +\infty$$

Conclusion : en $-\infty$ : $2xe^{-x} \to -\infty$ ($x \to -\infty$, $e^{-x} \to +\infty$), donc $\lim\limits_{x \to -\infty} f(x) = -\infty$. En $+\infty$ : $2xe^{-x} = \dfrac{2x}{e^x} \to 0$, donc $\lim\limits_{x \to +\infty} f(x) = +\infty$.

**b)** Pour la branche infinie en $-\infty$, on divise $f(x)$ par $x$ terme à terme ; le terme $2e^{-x}$ tend vers $+\infty$.

Conclusion : $\dfrac{f(x)}{x} = 2 - \dfrac{1}{x} + 2e^{-x} \to +\infty$ en $-\infty$ : **branche parabolique de direction $(Oy)$** en $-\infty$.

**c)** Une droite est asymptote oblique quand l'écart $f(x) - (2x - 1)$ tend vers $0$ ; la position relative se lit sur le signe de cet écart ($e^{-x} > 0$).

Conclusion : $f(x) - (2x - 1) = 2xe^{-x} \to 0$ en $+\infty$ : $D : y = 2x - 1$ est **asymptote oblique** en $+\infty$.

$2xe^{-x}$ a le signe de $x$ : $(C)$ est au-dessous de $D$ pour $x < 0$, au-dessus pour $x > 0$, et elles se coupent en $(0;-1)$.

**2° a)** On dérive $2xe^{-x}$ comme un produit ($u = 2x$, $v = e^{-x}$, $v' = -e^{-x}$), puis on dérive à nouveau $(2 - 2x)e^{-x}$ de la même façon.
$$(2x)' e^{-x} + 2x(e^{-x})' = 2e^{-x} - 2xe^{-x}, \qquad \big((2 - 2x)e^{-x}\big)' = -2e^{-x} - (2 - 2x)e^{-x}$$

Conclusion : $f'(x) = 2 + 2e^{-x} - 2xe^{-x} = 2 + (2 - 2x)e^{-x}$ et
$$f''(x) = -2e^{-x} - (2 - 2x)e^{-x} = (2x - 4)e^{-x}.$$

**b)** Un point d'inflexion apparaît là où $f''$ s'annule en changeant de signe. Comme $e^{-x} > 0$, $f''$ a le signe de $2x - 4$.
$$f(2) = 4 - 1 + 4e^{-2} = 3 + 4e^{-2}$$

Conclusion : $f''$ s'annule en $2$ en changeant de signe : $A(2;f(2)) = \left(2;3 + 4e^{-2}\right) \approx (2;3{,}54)$ est un point d'inflexion.

**c)** Le signe de $f''$ donne les variations de $f'$ ; son minimum donne ensuite le signe de $f'$.
$$f'(2) = 2 + (2 - 4)e^{-2} = 2 - 2e^{-2}, \qquad e^{-2} < 1$$

Conclusion : $f''(x)$ a le signe de $2x - 4$ : $f'$ décroît sur $]-\infty;2]$ et croît sur $[2;+\infty[$. Son minimum est $f'(2) = 2 - 2e^{-2} > 0$, donc $f'(x) > 0$ pour tout $x$.

**d)** $f' > 0$ sur $\mathbb{R}$ ; les limites viennent de 1° a).

| $x$ | $-\infty$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | | $+$ | |
| $f(x)$ | $-\infty$ | ↗ | $+\infty$ |

Conclusion : $f$ est strictement croissante sur $\mathbb{R}$, de $-\infty$ à $+\infty$.

**3° a)** On applique le théorème de la bijection, puis on encadre la solution par un changement de signe.

Conclusion : $f$ est continue et strictement croissante de $\mathbb{R}$ sur $\mathbb{R}$ : elle s'annule une seule fois, en $\alpha$.

$f(0{,}2) = -0{,}6 + 0{,}4e^{-0{,}2} \approx -0{,}27 < 0$ et $f(0{,}3) = -0{,}4 + 0{,}6e^{-0{,}3} \approx 0{,}04 > 0$, donc $0{,}2 < \alpha < 0{,}3$.

**b)** Deux droites sont parallèles quand elles ont le même coefficient directeur : on résout $f'(x) = 2$ (pente de $D$), puis on écrit $y = f'(1)(x - 1) + f(1)$.
$$f(1) = 2 - 1 + 2e^{-1} = 1 + \dfrac{2}{e}$$

Comme $e^{-x} > 0$, $(2 - 2x)e^{-x} = 0 \iff 2 - 2x = 0$.

Conclusion : tangente parallèle à $D$ $\iff f'(x) = 2 \iff (2 - 2x)e^{-x} = 0 \iff x = 1$.

$B\left(1;1 + \dfrac{2}{e}\right)$ et $T : y = 2(x - 1) + 1 + \dfrac{2}{e}$, soit $T : y = 2x - 1 + \dfrac{2}{e}$.

**c)** On place les droites, puis les points remarquables, et on trace $(C)$ croissante, au-dessous de $D$ pour $x < 0$ et au-dessus pour $x > 0$, en changeant de concavité en $A$.

Conclusion : on trace $D$, $T$ (parallèle à $D$, au-dessus), $B \approx (1;1{,}74)$, le point d'inflexion $A$, le point $(0;-1)$ et le point $(\alpha;0)$.

**d)** On isole $2xe^{-x}$, qui est l'écart entre $(C)$ et $D$ : les solutions sont les abscisses des points communs à $(C)$ et à une droite parallèle à $D$. On compte les solutions avec les variations de cet écart.

Conclusion : $-m - 1 + 2xe^{-x} = 0 \iff 2xe^{-x} = m + 1 \iff f(x) - (2x - 1) = m + 1 \iff f(x) = 2x + m$.

On cherche les points communs à $(C)$ et à $D_m : y = 2x + m$, parallèle à $D$.

$k(x) = 2xe^{-x}$ a pour dérivée $(2 - 2x)e^{-x}$ : elle croît de $-\infty$ jusqu'à $k(1) = \dfrac{2}{e}$, puis décroît vers $0$ (sans l'atteindre). L'équation $k(x) = m + 1$ a :
- **aucune solution** si $m > \dfrac{2}{e} - 1$ ;
- **une solution** ($x = 1$) si $m = \dfrac{2}{e} - 1$ ($D_m = T$) ;
- **deux solutions** si $-1 < m < \dfrac{2}{e} - 1$ ;
- **une solution** si $m \le -1$.
