**1. a)** En $+\infty$, les deux facteurs tendent vers $+\infty$. Pour la branche infinie, on divise le premier facteur par $x$ ; si $\dfrac{f(x)}{x} \to \pm\infty$, la branche est parabolique de direction $(Oy)$.

$\lim\limits_{x \to +\infty}(x - 2) = +\infty$ et $\lim\limits_{x \to +\infty}(1 + e^x) = +\infty$, donc $\lim\limits_{x \to +\infty} f(x) = +\infty$.

$1 - \dfrac{2}{x} \to 1$ et $1 + e^x \to +\infty$.

Conclusion : $\lim\limits_{x \to +\infty} f(x) = +\infty$ et $\dfrac{f(x)}{x} = \left(1 - \dfrac{2}{x}\right)(1 + e^x) \to +\infty$ : **branche parabolique de direction $(Oy)$** en $+\infty$.

**b)** On développe la différence et on utilise la limite de référence $\lim\limits_{x \to -\infty} xe^x = 0$. Une limite nulle signifie que la droite est asymptote.

$f(x) = (x - 2) + (x - 2)e^x$.

Conclusion : $f(x) - (x - 2) = (x - 2)e^x = xe^x - 2e^x \to 0$ en $-\infty$ : la droite $(D) : y = x - 2$ est **asymptote oblique** à $(C)$ en $-\infty$.

**2. a)** On dérive avec la formule du produit $(uv)' = u'v + uv'$, deux fois de suite, en factorisant par $e^x$.

$f'(x) = 1 \times (1 + e^x) + (x - 2)e^x = 1 + e^x + xe^x - 2e^x$.

Conclusion : $f'(x) = (1 + e^x) + (x - 2)e^x = 1 + (x - 1)e^x$ et $f''(x) = e^x + (x - 1)e^x = xe^x$.

**b)** Un point d'inflexion correspond à une valeur où $f''$ s'annule en changeant de signe. Comme $e^x > 0$, $f''(x)$ a le signe de $x$.

$f(0) = (0 - 2)(1 + 1) = -4$.

Conclusion : $f''$ s'annule en $0$ en changeant de signe : $(C)$ a un point d'inflexion $A(0;f(0)) = (0;-4)$.

**c)** Le signe de $f''$ donne les variations de $f'$. Le minimum de $f'$ permet ensuite de conclure sur son signe. En $-\infty$, $(x - 1)e^x = xe^x - e^x \to 0$.

$f'(0) = 1 + (0 - 1) \times 1 = 0$.

Conclusion : $f''(x)$ a le signe de $x$ : $f'$ décroît sur $]-\infty;0]$ et croît sur $[0;+\infty[$. $f'(0) = 0$, $\lim\limits_{-\infty} f' = 1$ et $\lim\limits_{+\infty} f' = +\infty$.

| $x$ | $-\infty$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f''(x)$ | | $-$ | $0$ | $+$ | |
| $f'(x)$ | $1$ | ↘ | $0$ | ↗ | $+\infty$ |

Donc $f'(x) \ge 0$ pour tout $x$, et $f'(x) = 0$ seulement pour $x = 0$.

**3. a)** Une fonction dont la dérivée est positive et ne s'annule qu'en des points isolés est strictement croissante.

Conclusion : $f$ est strictement croissante sur $\mathbb{R}$ (sa dérivée ne s'annule qu'en un point).

| $x$ | $-\infty$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $+$ | |
| $f(x)$ | $-\infty$ | ↗ | $-4$ | ↗ | $+\infty$ |

**b)** On applique le théorème de la bijection : continuité, stricte monotonie, et limites aux bornes. En $-\infty$, $x - 2 \to -\infty$ et $1 + e^x \to 1$.

Conclusion : $f$ est continue et strictement croissante : elle réalise une bijection de $\mathbb{R}$ sur $J = \mathbb{R}$.

**4. a)** Avec l'axe des ordonnées, on calcule $f(0)$ ; avec l'axe des abscisses, on résout $f(x) = 0$ : un produit est nul si l'un de ses facteurs l'est.

Conclusion : $f(0) = -4$ : point $(0;-4)$. $f(x) = 0 \iff x = 2$ (car $1 + e^x > 0$) : point $(2;0)$.

**b)** Deux droites sont parallèles si elles ont le même coefficient directeur : on résout $f'(x) = 1$, le coefficient de $(D)$.

$f(1) = (1 - 2)(1 + e) = -1 - e$.

Conclusion : la tangente est parallèle à $(D)$ $\iff f'(x) = 1 \iff (x - 1)e^x = 0 \iff x = 1$. $B(1;f(1)) = (1;-1 - e)$ et $T : y = (x - 1) - 1 - e$, soit $T : y = x - 2 - e$.

**c)** La courbe de $f^{-1}$ est la symétrique de $(C)$ par rapport à la droite $y = x$.

Conclusion : on trace $(D)$, $T$ (parallèle à $(D)$, en dessous), le point d'inflexion $(0;-4)$, le point $(2;0)$, puis $(C')$, symétrique de $(C)$ par rapport à $y = x$.

**d)** On multiplie par $e^x > 0$ pour faire apparaître $(x - 2)e^x = f(x) - (x - 2)$ : les solutions sont alors les abscisses des points communs à $(C)$ et à une droite de pente $1$.

$x - 2 = (2 + m)e^{-x} \iff (x - 2)e^x = 2 + m \iff f(x) - (x - 2) = 2 + m \iff f(x) = x + m$.

On cherche les points communs à $(C)$ et à la droite $D_m : y = x + m$, parallèle à $(D)$.

La fonction $h(x) = (x - 2)e^x$ a pour dérivée $(x - 1)e^x$ : elle décroît de $0$ (en $-\infty$) jusqu'à $h(1) = -e$, puis croît jusqu'à $+\infty$. L'équation $h(x) = 2 + m$ a :
- **aucune solution** si $m < -2 - e$ ($D_m$ sous $T$) ;
- **une solution** ($x = 1$) si $m = -2 - e$ ($D_m = T$) ;
- **deux solutions** si $-2 - e < m < -2$ ($D_m$ entre $T$ et $(D)$) ;
- **une solution** si $m \ge -2$.

Conclusion : le nombre de solutions dépend de la position de $D_m$ par rapport à $T$ et $(D)$, comme ci-dessus.

**5. a)** On intègre terme à terme avec les primitives usuelles : $\dfrac{x^2}{2}$ pour $x$, $2x$ pour $2$, $2e^x$ pour $2e^x$.

$\left[\dfrac{x^2}{2} - 2x - 2e^x\right]$ vaut $2 - 4 - 2e^2$ en $2$ et $-2$ en $0$.

Conclusion : $I = \left[\dfrac{x^2}{2} - 2x - 2e^x\right]_0^2 = (2 - 4 - 2e^2) - (-2) = -2e^2$.

**b)** On intègre par parties : $\displaystyle\int_a^b uv' = [uv]_a^b - \int_a^b u'v$, avec $u = x$ ($u' = 1$) et $v' = e^x$ ($v = e^x$).

$\big[xe^x\big]_0^2 = 2e^2$ et $\displaystyle\int_0^2 e^x\,dx = e^2 - 1$.

Conclusion : par parties, avec $u = x$ et $v' = e^x$ : $J = \big[xe^x\big]_0^2 - \displaystyle\int_0^2 e^x\,dx = 2e^2 - (e^2 - 1) = e^2 + 1$.

**c)** On développe $f(x)$ pour faire apparaître les intégrandes de $I$ et $J$. Quand $f \le 0$, l'aire est l'opposé de l'intégrale.

$(x - 2)(1 + e^x) = x - 2 + xe^x - 2e^x$.

$f(x) = (x - 2 - 2e^x) + xe^x$, donc $\displaystyle\int_0^2 f(x)\,dx = I + J = 1 - e^2$.

Conclusion : sur $[0;2]$, $f(x) \le 0$ (car $x - 2 \le 0$), donc l'aire vaut $-(I + J) = e^2 - 1 \approx 6{,}39$ u.a.
