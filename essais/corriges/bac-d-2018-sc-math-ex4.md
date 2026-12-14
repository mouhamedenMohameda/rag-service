**Partie A**

**1° a)** On calcule la limite de chaque terme : en $0^+$, $\ln x \to -\infty$, donc $-2\ln x \to +\infty$ ; en $+\infty$, $-x \to -\infty$ et $-2\ln x \to -\infty$. Il n'y a pas de forme indéterminée.

Conclusion : $\lim\limits_{x \to 0^+} g(x) = +\infty$ (car $-2\ln x \to +\infty$) et $\lim\limits_{x \to +\infty} g(x) = -\infty$.

**b)** On dérive terme à terme ($\ln$ a pour dérivée $\dfrac{1}{x}$) ; les deux termes de $g'$ sont négatifs sur $]0;+\infty[$.

| $x$ | $0$ | | $+\infty$ |
|---|---|---|---|
| $g'(x)$ | ‖ | $-$ | |
| $g(x)$ | ‖ $+\infty$ | ↘ | $-\infty$ |

Conclusion : $g'(x) = -1 - \dfrac{2}{x} < 0$ : $g$ est strictement décroissante sur $]0;+\infty[$, de $+\infty$ à $-\infty$.

**2° a)** On applique le théorème de la bijection : continuité, stricte monotonie, et image donnée par les limites aux bornes.

Conclusion : $g$ est continue et strictement décroissante : bijection de $]0;+\infty[$ sur $J = \mathbb{R}$.

**b)** $0$ a un unique antécédent dans $J$ ; on l'encadre par un changement de signe.
$$g(1{,}8) = 1{,}2 - 2\ln 1{,}8, \qquad g(1{,}9) = 1{,}1 - 2\ln 1{,}9$$

Conclusion : $0 \in J$ : une unique solution $\lambda$. $g(1{,}8) \approx 0{,}02 > 0$ et $g(1{,}9) \approx -0{,}18 < 0$, donc $1{,}8 \le \lambda \le 1{,}9$.

**c)** $g$ est strictement décroissante et s'annule en $\lambda$ : elle est positive avant $\lambda$ et négative après.

Conclusion : $g(x) > 0$ sur $]0;\lambda[$, $g(\lambda) = 0$, et $g(x) < 0$ sur $]\lambda;+\infty[$.

**Partie B**

**1° a)** En $0^+$, on calcule séparément les limites du numérateur et de $\dfrac{1}{x^2}$ : le produit « $(-\infty) \times (+\infty)$ » n'est pas indéterminé. Une limite infinie en $0$ donne une asymptote verticale.

Conclusion : en $0^+$ : $x - 1 + \ln x \to -\infty$ et $\dfrac{1}{x^2} \to +\infty$, donc $\lim\limits_{x \to 0^+} f(x) = -\infty$ : la droite $x = 0$ est **asymptote verticale**.

**b)** En $+\infty$, on sépare la fraction en trois termes et on utilise la limite de référence $\lim\limits_{x \to +\infty} \dfrac{\ln x}{x} = 0$.
$$\dfrac{x}{x^2} = \dfrac{1}{x}, \qquad \dfrac{\ln x}{x^2} = \dfrac{1}{x} \times \dfrac{\ln x}{x}$$

Conclusion : $f(x) = \dfrac{1}{x} - \dfrac{1}{x^2} + \dfrac{1}{x} \times \dfrac{\ln x}{x} \to 0$ en $+\infty$ : l'axe des abscisses ($y = 0$) est **asymptote horizontale** en $+\infty$.

**2° a)** On dérive le quotient $\dfrac{u}{v}$ avec $u = x - 1 + \ln x$ ($u' = 1 + \dfrac{1}{x}$) et $v = x^2$ ($v' = 2x$), puis on simplifie par $x$.
$$\left(1 + \dfrac{1}{x}\right)x^2 = x^2 + x, \qquad x^2 + x - 2x^2 + 2x - 2x\ln x = -x^2 + 3x - 2x\ln x$$

Conclusion :
$$f'(x) = \dfrac{\left(1 + \frac{1}{x}\right)x^2 - 2x(x - 1 + \ln x)}{x^4} = \dfrac{-x^2 + 3x - 2x\ln x}{x^4} = \dfrac{-x + 3 - 2\ln x}{x^3} = \dfrac{g(x)}{x^3}.$$

**b)** On ne connaît pas $\lambda$ exactement : on exprime $\ln\lambda$ grâce à $g(\lambda) = 0$, puis on remplace dans $f(\lambda)$ et on réduit au même dénominateur.
$$-\lambda + 3 - 2\ln\lambda = 0 \iff \ln\lambda = \dfrac{3 - \lambda}{2}, \qquad \lambda - 1 + \dfrac{3 - \lambda}{2} = \dfrac{2\lambda - 2 + 3 - \lambda}{2} = \dfrac{\lambda + 1}{2}$$

Conclusion : $g(\lambda) = 0$ donne $\ln\lambda = \dfrac{3 - \lambda}{2}$, donc
$$f(\lambda) = \dfrac{\lambda - 1 + \frac{3 - \lambda}{2}}{\lambda^2} = \dfrac{\lambda + 1}{2\lambda^2}.$$

Avec $\lambda \approx 1{,}81$ : $f(\lambda) \approx 0{,}43$, soit $0{,}4$ à $10^{-1}$ près.

**c)** Comme $x^3 > 0$ sur $I$, le signe de $f'$ est celui de $g$ (Partie A 2° c)). Les limites viennent de 1°.

Conclusion : $f'(x)$ a le signe de $g(x)$ :

| $x$ | $0$ | | $\lambda$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | ‖ | $+$ | $0$ | $-$ | |
| $f(x)$ | ‖ $-\infty$ | ↗ | $f(\lambda)$ | ↘ | $0$ |

**3° a)** La tangente au point d'abscisse $1$ a pour équation $y = f'(1)(x - 1) + f(1)$, avec $\ln 1 = 0$.
$$f(1) = \dfrac{1 - 1 + 0}{1} = 0, \qquad g(1) = -1 + 3 - 0 = 2$$

Conclusion : $f(1) = 0$ et $f'(1) = g(1) = 2$ : $T : y = 2(x - 1) = 2x - 2$.

**b)** On place les asymptotes et les points remarquables, puis on trace $(C)$ en suivant le tableau de variation : elle monte depuis $-\infty$, coupe l'axe en $(1;0)$, atteint son maximum, puis redescend vers $0$.

Conclusion : on trace l'asymptote $x = 0$, l'asymptote $y = 0$, le maximum $(\lambda;f(\lambda)) \approx (1{,}81;0{,}43)$, le point $(1;0)$ et la tangente $T$.

**c)** On transforme l'équation pour faire apparaître le numérateur de $f$, puis on divise par $x^2 > 0$ : les solutions sont les abscisses des points communs à $(C)$ et à une droite parallèle à $T$. On les compte avec les variations de $k(x) = f(x) - 2x$.

Conclusion : pour $x > 0$ : $\ln x = 1 - x + 2x^3 + mx^2 \iff x - 1 + \ln x = 2x^3 + mx^2 \iff f(x) = 2x + m$ (en divisant par $x^2$).

On cherche les points communs à $(C)$ et à $D_m : y = 2x + m$, parallèle à $T$.

Posons $k(x) = f(x) - 2x$ : $k'(x) = \dfrac{g(x) - 2x^3}{x^3} = \dfrac{-2x^3 - x + 3 - 2\ln x}{x^3}$. Le numérateur est strictement décroissant et s'annule en $1$. Donc $k$ croît sur $]0;1]$, décroît sur $[1;+\infty[$, avec $k(1) = -2$ et $k \to -\infty$ aux deux bornes. Ainsi :
- si $m > -2$ : **aucune solution** ;
- si $m = -2$ : **une solution**, $x = 1$ ($D_{-2} = T$) ;
- si $m < -2$ : **deux solutions**.

**4° a)** On intègre par parties : $\displaystyle\int_a^b uv' = [uv]_a^b - \int_a^b u'v$, avec $u' = \dfrac{1}{x}$, donc $u'v = -\dfrac{1}{x^2}$.
$$\left[-\dfrac{\ln x}{x}\right]_1^e = -\dfrac{\ln e}{e} + \dfrac{\ln 1}{1} = -\dfrac{1}{e}$$

Conclusion : par parties, avec $u = \ln x$ et $v' = \dfrac{1}{x^2}$ ($v = -\dfrac{1}{x}$) :
$$J = \left[-\dfrac{\ln x}{x}\right]_1^e + \int_1^e \dfrac{dx}{x^2} = -\dfrac{1}{e} + \left[-\dfrac{1}{x}\right]_1^e = -\dfrac{1}{e} - \dfrac{1}{e} + 1 = 1 - \dfrac{2}{e}.$$

**b)** On vérifie d'abord le signe de $f$ sur $[1;e]$, puis on sépare $f(x) = \dfrac{1}{x} - \dfrac{1}{x^2} + \dfrac{\ln x}{x^2}$ pour utiliser $J$.
$$\left[\ln x + \dfrac{1}{x}\right]_1^e = \left(1 + \dfrac{1}{e}\right) - (0 + 1) = \dfrac{1}{e}$$

Conclusion : sur $[1;e]$, $x - 1 \ge 0$ et $\ln x \ge 0$, donc $f(x) \ge 0$. L'aire vaut
$$\int_1^e \left(\dfrac{1}{x} - \dfrac{1}{x^2}\right)dx + J = \left[\ln x + \dfrac{1}{x}\right]_1^e + 1 - \dfrac{2}{e} = \dfrac{1}{e} + 1 - \dfrac{2}{e} = 1 - \dfrac{1}{e} \text{ u.a.} \approx 0{,}63 \text{ u.a.}$$
