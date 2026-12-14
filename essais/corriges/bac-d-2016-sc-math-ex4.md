**1. a)** En $0^+$, $-\ln x \to +\infty$. En $+\infty$, la forme « $+\infty - \infty$ » est indéterminée : on factorise par $x$ et on utilise $\lim\limits_{x \to +\infty} \dfrac{\ln x}{x} = 0$.

En $0^+$ : $x - 2 \to -2$ et $-\ln x \to +\infty$. En $+\infty$ : $1 - \dfrac{2}{x} - \dfrac{\ln x}{x} \to 1$ et $x \to +\infty$.

Conclusion : $\lim\limits_{x \to 0^+} f(x) = +\infty$ (car $-\ln x \to +\infty$) : la droite $x = 0$ est asymptote verticale. $f(x) = x\left(1 - \dfrac{2}{x} - \dfrac{\ln x}{x}\right)$, donc $\lim\limits_{x \to +\infty} f(x) = +\infty$.

**b)** Pour la branche infinie, on calcule $\dfrac{f(x)}{x}$ (coefficient directeur), puis $f(x) - x$ ; si cette dernière limite est infinie, il n'y a pas d'asymptote oblique.

$\dfrac{f(x)}{x} = 1 - \dfrac{2}{x} - \dfrac{\ln x}{x} \to 1$.

Conclusion : $\dfrac{f(x)}{x} \to 1$ et $f(x) - x = -2 - \ln x \to -\infty$ : $(C)$ a en $+\infty$ une **branche parabolique de direction la droite $y = x$**.

**2.** On dérive terme à terme, on réduit au même dénominateur $x > 0$ : le signe de $f'$ est celui de $x - 1$.

$f(1) = 1 - 2 - 0 = -1$.

Conclusion : $f'(x) = 1 - \dfrac{1}{x} = \dfrac{x - 1}{x}$. $f(1) = -1$.

| $x$ | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | ‖ | $-$ | $0$ | $+$ | |
| $f(x)$ | ‖ $+\infty$ | ↘ | $-1$ | ↗ | $+\infty$ |

**3.** La tangente au point d'abscisse $e$ a pour équation $y = f'(e)(x - e) + f(e)$, avec $\ln e = 1$.

$\left(1 - \dfrac{1}{e}\right)(-e) + e - 3 = -e + 1 + e - 3 = -2$.

Conclusion : $f(e) = e - 3$ et $f'(e) = 1 - \dfrac{1}{e}$ :
$$T : y = \left(1 - \dfrac{1}{e}\right)(x - e) + e - 3 = \left(1 - \dfrac{1}{e}\right)x - 2.$$

**4. a)** On applique le théorème de la bijection sur chacun des deux intervalles de monotonie ($0$ est atteint une fois sur chacun car le minimum vaut $-1 < 0$), puis on encadre par changement de signe. Pour la dernière égalité, on transforme $f(x) = 0$ avec l'exponentielle.

Sur $]0;1]$, $f$ décroît strictement de $+\infty$ à $-1$ : une seule solution $\alpha$. Sur $[1;+\infty[$, $f$ croît strictement de $-1$ à $+\infty$ : une seule solution $\beta$.

$f(0{,}1) \approx 0{,}40 > 0$ et $f(0{,}2) \approx -0{,}19 < 0$, donc $0{,}1 < \alpha < 0{,}2$. $f(3{,}1) \approx -0{,}03 < 0$ et $f(3{,}2) \approx 0{,}04 > 0$, donc $3{,}1 < \beta < 3{,}2$.

$f(x) = 0 \iff x - 2 = \ln x \iff e^{x-2} = x \iff e^x = e^2x$.

Conclusion : exactement deux solutions, et
$$\dfrac{e^\alpha}{e^\beta} = \dfrac{e^2\alpha}{e^2\beta} = \dfrac{\alpha}{\beta}.$$

**b)** $f$ décroît puis croît, et s'annule en $\alpha$ et en $\beta$ : elle est positive à l'extérieur de $[\alpha;\beta]$ et négative entre les deux.

Conclusion : $f(x) > 0$ sur $]0;\alpha[ \cup ]\beta;+\infty[$, $f(x) < 0$ sur $]\alpha;\beta[$, et $f(\alpha) = f(\beta) = 0$.

**5. a)** On applique le théorème de la bijection : continuité, stricte monotonie sur $I$, et image donnée par $g(1)$ et la limite en $+\infty$.

Conclusion : sur $I = [1;+\infty[$, $g$ est continue et strictement croissante : bijection de $I$ sur $J = [-1;+\infty[$.

**b)** On utilise $\left(g^{-1}\right)'(y_0) = \dfrac{1}{g'(x_0)}$ où $g(x_0) = y_0$ et $g'(x_0) \neq 0$. D'après la question 3, $e - 3 = g(e)$.

$\dfrac{1}{1 - \frac{1}{e}} = \dfrac{e}{e - 1}$ (on multiplie en haut et en bas par $e$).

Conclusion : $g(e) = e - 3$ et $g'(e) = 1 - \dfrac{1}{e} \neq 0$, donc
$$\left(g^{-1}\right)'(e - 3) = \dfrac{1}{g'(e)} = \dfrac{1}{1 - \frac{1}{e}} = \dfrac{e}{e - 1}.$$

**6.** La courbe de $g^{-1}$ est la symétrique, par rapport à la droite $y = x$, de la partie de $(C)$ qui correspond à $g$. La tangente horizontale de $(C)$ en $(1;-1)$ devient une tangente verticale.

Conclusion : $(C)$ : asymptote $x = 0$, minimum $(1;-1)$, points $(\alpha;0)$ et $(\beta;0)$, tangente $T$ en $A(e;e - 3)$. $(C')$ est la symétrique de la partie de $(C)$ d'abscisses $x \ge 1$ par rapport à $y = x$ : elle part de $(-1;1)$ avec une tangente verticale.

**7. a)** On intègre par parties : $\displaystyle\int_a^b uv' = [uv]_a^b - \int_a^b u'v$, avec $u = \ln x$ ($u' = \dfrac{1}{x}$) et $v' = 1$ ($v = x$), donc $u'v = 1$.

$\big[x\ln x\big]_1^e = e - 0 = e$.

Conclusion : par parties, avec $u = \ln x$ et $v' = 1$ : $\displaystyle\int_1^e \ln x\,dx = \big[x\ln x\big]_1^e - \int_1^e dx = e - (e - 1) = 1$.

**b)** Sur $[1;e]$, on est entre $\alpha$ et $\beta$, donc $f \le 0$ : l'aire est l'opposé de l'intégrale. On intègre $x - 2$ directement et on utilise a) pour $\ln x$.

$\left[\dfrac{x^2}{2} - 2x\right]_1^e = \dfrac{e^2}{2} - 2e - \left(\dfrac{1}{2} - 2\right) = \dfrac{e^2}{2} - 2e + \dfrac{3}{2}$.

Conclusion : sur $[1;e]$, $f(x) < 0$ (car $1 \le x \le e < \beta$). L'aire vaut
$$-\int_1^e f(x)\,dx = -\left(\left[\dfrac{x^2}{2} - 2x\right]_1^e - 1\right) = -\left(\dfrac{e^2}{2} - 2e + \dfrac{3}{2} - 1\right) = 2e - \dfrac{e^2}{2} - \dfrac{1}{2} \text{ u.a.} \approx 1{,}24 \text{ u.a.}$$
