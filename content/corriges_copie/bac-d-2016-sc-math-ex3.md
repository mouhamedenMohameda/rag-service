**1. a)** On utilise les limites de référence $\lim\limits_{x \to -\infty} xe^x = 0$ et $\lim\limits_{x \to -\infty} e^x = 0$. Une droite $y = ax + b$ est asymptote si $f(x) - (ax + b) \to 0$.

$f(x) - (x - 1) = xe^x - e^x = (x - 1)e^x$.

Conclusion : $\lim\limits_{x \to -\infty} xe^x = 0$ et $\lim\limits_{x \to -\infty} e^x = 0$, donc $\lim\limits_{x \to -\infty} f(x) = -\infty$ et $\lim\limits_{x \to -\infty}\big(f(x) - (x - 1)\big) = \lim\limits_{x \to -\infty}(x - 1)e^x = 0$. La droite $y = x - 1$ est **asymptote oblique** à $(C)$ en $-\infty$.

**b)** En $+\infty$, la forme développée donne « $+\infty - \infty$ » ; la forme factorisée lève l'indétermination.

On vérifie : $(x - 1)(e^x + 1) = xe^x + x - e^x - 1 = f(x)$.

Conclusion : $f(x) = (x - 1)(e^x + 1)$, produit de deux facteurs qui tendent vers $+\infty$ : $\lim\limits_{x \to +\infty} f(x) = +\infty$.

**c)** On divise le premier facteur par $x$ ; si $\dfrac{f(x)}{x} \to \pm\infty$, la branche est parabolique de direction $(Oy)$.

$1 - \dfrac{1}{x} \to 1$ et $e^x + 1 \to +\infty$.

Conclusion : $\dfrac{f(x)}{x} = \left(1 - \dfrac{1}{x}\right)(e^x + 1) \to +\infty$ : **branche parabolique de direction $(Oy)$** en $+\infty$.

**2. a)** On dérive avec la formule du produit pour $xe^x$ : $(xe^x)' = e^x + xe^x$.

Conclusion : $f'(x) = e^x + xe^x - e^x + 1 = xe^x + 1$ et $f''(x) = e^x + xe^x = (x + 1)e^x$.

**b)** On remplace $x$ par $-1$ et on utilise $e > 1$, donc $\dfrac{1}{e} < 1$.

Conclusion : $f'(-1) = -e^{-1} + 1 = 1 - \dfrac{1}{e} > 0$.

**c)** Le signe de $f''$ donne les variations de $f'$. Comme $e^x > 0$, $f''(x)$ a le signe de $x + 1$. Le minimum de $f'$ permet de conclure sur son signe.

Conclusion : $f''(x)$ a le signe de $x + 1$ : $f'$ décroît sur $]-\infty;-1]$ et croît sur $[-1;+\infty[$. Son minimum est $f'(-1) = 1 - \dfrac{1}{e} > 0$, donc $f'(x) > 0$ pour tout $x$.

| $x$ | $-\infty$ | | $-1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f''(x)$ | | $-$ | $0$ | $+$ | |
| $f'(x)$ | | ↘ | $1 - \frac{1}{e}$ | ↗ | |

**3.** Le signe de $f'$ trouvé en 2. c) donne les variations ; les limites viennent de la question 1.

Conclusion : $f$ est strictement croissante sur $\mathbb{R}$ :

| $x$ | $-\infty$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | | $+$ | |
| $f(x)$ | $-\infty$ | ↗ | $+\infty$ |

**4.** Avec l'axe des ordonnées, on calcule $f(0)$ ; avec l'axe des abscisses, on résout $f(x) = 0$ grâce à la forme factorisée.

$f(0) = 0 - 1 + 0 - 1 = -2$.

Conclusion : $f(0) = -2$ : point $(0;-2)$. $f(x) = 0 \iff x = 1$ (car $e^x + 1 > 0$) : point $(1;0)$. On trace l'asymptote $y = x - 1$ en $-\infty$, ces deux points et la branche parabolique verticale.

**5. a)** On remplace $f'(x)$ par son expression et on compare avec $f(x)$. Ensuite, une primitive de $f'$ est $f$, une primitive de $e^x$ est $e^x$, et une primitive de $x - 2$ est $\dfrac{x^2}{2} - 2x$.

$f'(x) - e^x + x - 2 = xe^x + 1 - e^x + x - 2 = xe^x - e^x + x - 1 = f(x)$.

$F(x) = xe^x - e^x + x - 1 - e^x + \dfrac{x^2}{2} - 2x$.

Conclusion : une primitive de $f$ est $F(x) = f(x) - e^x + \dfrac{x^2}{2} - 2x$, soit
$$F(x) = (x - 2)e^x + \dfrac{x^2}{2} - x - 1.$$

**b)** Le domaine limité par la courbe et les deux axes s'étend de $x = 0$ à $x = 1$ (point où $(C)$ coupe l'axe des abscisses). Comme $f$ est croissante et $f(1) = 0$, $f \le 0$ sur $[0;1]$ : l'aire est l'opposé de l'intégrale.

$F(1) = -e + \dfrac{1}{2} - 1 - 1 = -e - \dfrac{3}{2}$ et $F(0) = -2 - 1 = -3$.

Conclusion : le domaine est compris entre $x = 0$ et $x = 1$, où $f(x) \le 0$ :
$$S = -\int_0^1 f(x)\,dx = -\big(F(1) - F(0)\big) = -\left(-e - \dfrac{3}{2} + 3\right) = e - \dfrac{3}{2} \approx 1{,}22 \text{ cm}^2.$$
