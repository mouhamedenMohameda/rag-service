**1.** En $0^+$, on utilise $\lim\limits_{x \to 0^+}\ln x = -\infty$. En $+\infty$, forme indéterminée « $+\infty - \infty$ » : on factorise par $x$ et on utilise $\lim\limits_{x \to +\infty}\dfrac{\ln x}{x} = 0$. Si $\dfrac{f(x)}{x} \to a$ et $f(x) - ax \to \pm\infty$, il y a une branche parabolique de direction $y = ax$.

$\lim\limits_{x \to 0^+} f(x) = +\infty$ (car $-2\ln x \to +\infty$ et $x - 2 \to -2$) : la droite $x = 0$ est **asymptote verticale**.

$f(x) = x\left(1 - \dfrac{2}{x} - 2\dfrac{\ln x}{x}\right)$, donc $\lim\limits_{x \to +\infty} f(x) = +\infty$ et $\lim\limits_{x \to +\infty} \dfrac{f(x)}{x} = 1$.

Conclusion : $f(x) - x = -2 - 2\ln x \to -\infty$ : $(C)$ a en $+\infty$ une **branche parabolique de direction la droite $y = x$**.

**2.** On dérive terme à terme, $(\ln x)' = \dfrac{1}{x}$, puis on étudie le signe de $f'$ (le dénominateur $x$ est positif).

$f'(x) = 1 - \dfrac{2}{x} = \dfrac{x - 2}{x}$, du signe de $x - 2$. $f(2) = 2 - 2 - 2\ln 2 = -2\ln 2 \approx -1{,}39$.

Conclusion :

| $x$ | $0$ | | $2$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | ‖ | $-$ | $0$ | $+$ | |
| $f(x)$ | ‖ $+\infty$ | ↘ | $-2\ln 2$ | ↗ | $+\infty$ |

**3.** La tangente au point d'abscisse $x_0$ a pour équation $y = f'(x_0)(x - x_0) + f(x_0)$.

$f(1) = 1 - 2 - 0 = -1$ et $f'(1) = 1 - 2 = -1$.

Conclusion : $T : y = -(x - 1) - 1$, soit $T : y = -x$.

**4.** On applique le théorème de la bijection sur chacun des deux intervalles où $f$ est monotone, puis on encadre par changement de signe. Pour la relation, on transforme l'équation $f(x) = 0$ avec l'exponentielle.

Sur $]0;2]$, $f$ est continue et strictement décroissante de $+\infty$ à $-2\ln 2 < 0$ : une unique solution $\alpha$. Sur $[2;+\infty[$, elle est strictement croissante de $-2\ln 2$ à $+\infty$ : une unique solution $\beta$.

$f(0{,}4) \approx 0{,}23 > 0$ et $f(0{,}5) \approx -0{,}11 < 0$, donc $0{,}4 < \alpha < 0{,}5$. $f(5{,}3) \approx -0{,}04 < 0$ et $f(5{,}4) \approx 0{,}03 > 0$, donc $5{,}3 < \beta < 5{,}4$.

$f(x) = 0 \iff x - 2 = 2\ln x \iff e^{x - 2} = x^2 \iff e^x = e^2x^2$.

Conclusion : donc $\alpha^2 e^\beta = \alpha^2 \times e^2\beta^2$ et $\beta^2 e^\alpha = \beta^2 \times e^2\alpha^2$ : ces deux nombres sont égaux, $\alpha^2 e^\beta = \beta^2 e^\alpha$.

**5. a)** Théorème de la bijection : continue et strictement monotone sur un intervalle, $g$ réalise une bijection sur l'intervalle délimité par ses limites aux bornes.

Sur $I = ]0;2[$, $g$ est continue et strictement décroissante, de $+\infty$ (en $0^+$) à $-2\ln 2$ (en $2$, non atteint car $2 \notin I$).

Conclusion : $g$ réalise une bijection de $I$ sur $J = ]-2\ln 2;+\infty[$.

**b)** Dérivée d'une réciproque : si $g(a) = b$ et $g'(a) \neq 0$, alors $\left(g^{-1}\right)'(b) = \dfrac{1}{g'(a)}$. Ici, la question 3 donne $a = 1$, $b = -1$.

$g(1) = -1$ et $g'(1) = -1 \neq 0$.

Conclusion : $\left(g^{-1}\right)'(-1) = \dfrac{1}{g'(1)} = -1$.

**6. a)** On trace $(C)$ avec ses asymptote, branche infinie, minimum et points d'intersection ; $(C')$ s'obtient par symétrie par rapport à la droite $y = x$.

Conclusion : $(C)$ a pour minimum le point $(2;-2\ln 2)$ et coupe l'axe des abscisses en $\alpha$ et $\beta$. $(C')$ est la symétrique de la partie de $(C)$ d'abscisses dans $]0;2[$ par rapport à la droite $y = x$.

**b)** On transforme l'équation pour la lire comme l'intersection de $(C)$ avec une droite $D_m$ de coefficient directeur $-1$, puis on compte les points communs à l'aide d'une fonction auxiliaire.

$2x - 2 - m - 2\ln x = 0 \iff x - 2 - 2\ln x = -x + m \iff f(x) = -x + m$.

Les solutions sont les abscisses des points communs à $(C)$ et à la droite $D_m : y = -x + m$, parallèle à $T$.

Posons $k(x) = f(x) + x = 2x - 2 - 2\ln x$. Alors $k'(x) = 2 - \dfrac{2}{x}$, donc $k$ décroît sur $]0;1]$ et croît sur $[1;+\infty[$, avec un minimum $k(1) = 0$ et des limites $+\infty$ aux deux bornes. Ainsi :
- si $m < 0$ : **aucune solution** ;
- si $m = 0$ : **une solution**, $x = 1$ ($D_0 = T$ est tangente à $(C)$ en $A$) ;
- si $m > 0$ : **deux solutions**.

Conclusion : $0$, $1$ ou $2$ solutions selon que $m < 0$, $m = 0$ ou $m > 0$.

**7. a)** Intégration par parties : $\displaystyle\int_a^b u v' = \big[uv\big]_a^b - \int_a^b u' v$, avec $u = \ln x$ (qui se simplifie en dérivant).

Par parties, avec $u = \ln x$ et $v' = 1$ ($u' = \dfrac{1}{x}$, $v = x$) :
$$\int_1^2 \ln x\,dx = \big[x\ln x\big]_1^2 - \int_1^2 dx = 2\ln 2 - 1.$$

Conclusion : $\displaystyle\int_1^2 \ln x\,dx = 2\ln 2 - 1$.

**b)** Quand la courbe est sous l'axe des abscisses, l'aire est l'opposé de l'intégrale. On sépare $f(x) = (x - 2) - 2\ln x$ par linéarité.

Sur $[1;2]$, $f$ décroît de $-1$ à $-2\ln 2$ : $f(x) < 0$. L'aire vaut
$$\mathcal{A} = -\int_1^2 f(x)\,dx = -\left(\left[\dfrac{x^2}{2} - 2x\right]_1^2 - 2(2\ln 2 - 1)\right) = -\left(-\dfrac{1}{2} - 4\ln 2 + 2\right) = 4\ln 2 - \dfrac{3}{2} \text{ u.a.}$$

Conclusion : $\mathcal{A} = 4\ln 2 - \dfrac{3}{2}$ u.a. (environ $1{,}27$ u.a.).
