**1° a)** En $0^+$, on calcule séparément les limites du numérateur et du dénominateur, en utilisant la limite de référence $\lim\limits_{x \to 0^+} x\ln x = 0$. Une limite infinie en $0$ donne une asymptote verticale.
$$\dfrac{2}{0^+} = +\infty$$

Conclusion : en $0^+$ : $x\ln x \to 0$, donc le numérateur $2 + x + x\ln x \to 2$ et le dénominateur $x \to 0^+$ : $\lim\limits_{x \to 0^+} f(x) = +\infty$. La droite $x = 0$ est **asymptote verticale**.

**b)** On sépare la fraction en trois fractions de même dénominateur $x$, puis on simplifie chacune.

Conclusion : $f(x) = \dfrac{2}{x} + \dfrac{x}{x} + \dfrac{x\ln x}{x} = \dfrac{2}{x} + 1 + \ln x$.

**c)** On utilise la forme de b) : en $+\infty$, $\dfrac{2}{x} \to 0$ et $\ln x \to +\infty$. Pour la branche infinie, on divise par $x$ et on utilise $\lim\limits_{x \to +\infty} \dfrac{\ln x}{x} = 0$.

Conclusion : $\lim\limits_{x \to +\infty} f(x) = +\infty$ et $\dfrac{f(x)}{x} = \dfrac{2}{x^2} + \dfrac{1}{x} + \dfrac{\ln x}{x} \to 0$ : **branche parabolique de direction $(Ox)$** en $+\infty$.

**2° a)** On dérive la forme de 1° b) terme à terme, on réduit au dénominateur $x^2 > 0$ : le signe de $f'$ est celui de $x - 2$.
$$\left(\dfrac{2}{x}\right)' = -\dfrac{2}{x^2}, \qquad f(2) = \dfrac{2}{2} + 1 + \ln 2$$

Conclusion : $f'(x) = -\dfrac{2}{x^2} + \dfrac{1}{x} = \dfrac{x - 2}{x^2}$. $f(2) = 2 + \ln 2 \approx 2{,}69$.

| $x$ | $0$ | | $2$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | ‖ | $-$ | $0$ | $+$ | |
| $f(x)$ | ‖ $+\infty$ | ↘ | $2 + \ln 2$ | ↗ | $+\infty$ |

**b)** La tangente au point d'abscisse $1$ a pour équation $y = f'(1)(x - 1) + f(1)$, avec $\ln 1 = 0$.
$$f(1) = 2 + 1 + 0, \qquad f'(1) = \dfrac{1 - 2}{1}$$

Conclusion : $f(1) = 3$ et $f'(1) = -1$ : $T : y = -(x - 1) + 3$, soit $T : y = -x + 4$.

**3° a)** On applique le théorème de la bijection : $g$ est continue, strictement monotone sur $I$, et son image est donnée par $g(2)$ et la limite en $0^+$.

Conclusion : sur $I = ]0;2]$, $g$ est continue et strictement décroissante : bijection de $I$ sur $J = [2 + \ln 2;+\infty[$.

**b)** La réciproque a le même sens de variation que $g$ ; on échange les ensembles de départ et d'arrivée, et les valeurs aux bornes.

Conclusion : $g^{-1}$ est définie sur $J$, strictement décroissante, de $g^{-1}(2 + \ln 2) = 2$ vers $0$ en $+\infty$.

| $x$ | $2 + \ln 2$ | | $+\infty$ |
|---|---|---|---|
| $g^{-1}(x)$ | $2$ | ↘ | $0$ |

**c)** On utilise $\left(g^{-1}\right)'(y_0) = \dfrac{1}{g'(x_0)}$ où $g(x_0) = y_0$ et $g'(x_0) \neq 0$. D'après 2° b), $3 = g(1)$, et $1 \in I$.

Conclusion : $g(1) = 3$ et $g'(1) = -1 \neq 0$, donc $\left(g^{-1}\right)'(3) = \dfrac{1}{g'(1)} = -1$.

**d)** On trace $(C)$ avec son asymptote, son minimum et la tangente $T$. La courbe de $g^{-1}$ est la symétrique, par rapport à $y = x$, de la partie de $(C)$ sur $]0;2]$ : la tangente horizontale au minimum devient verticale, et l'asymptote $x = 0$ devient $y = 0$.

Conclusion : $(C)$ : asymptote $x = 0$, minimum $(2;2 + \ln 2)$, tangente $T$ en $(1;3)$. $(C')$ est la symétrique de la partie de $(C)$ sur $]0;2]$ par rapport à $y = x$ : elle part de $(2 + \ln 2;2)$ avec une tangente verticale et a l'asymptote $y = 0$.

**4° a)** On dérive $h$ terme à terme, on réduit au dénominateur $x^2$, puis on étudie le signe du trinôme au numérateur avec son discriminant. En $+\infty$, $\ln x - x = x\left(\dfrac{\ln x}{x} - 1\right) \to -\infty$.
$$-\dfrac{2}{x^2} + \dfrac{1}{x} - 1 = \dfrac{-2 + x - x^2}{x^2}$$

Conclusion : $h(x) = \dfrac{2}{x} + 1 + \ln x - x$, donc
$$h'(x) = -\dfrac{2}{x^2} + \dfrac{1}{x} - 1 = -\dfrac{x^2 - x + 2}{x^2} < 0,$$
car $x^2 - x + 2$ a un discriminant négatif ($1 - 8 < 0$). $\lim\limits_{x \to 0^+} h(x) = +\infty$ et $\lim\limits_{x \to +\infty} h(x) = -\infty$ (car $\ln x - x \to -\infty$).

| $x$ | $0$ | | $+\infty$ |
|---|---|---|---|
| $h'(x)$ | ‖ | $-$ | |
| $h(x)$ | ‖ $+\infty$ | ↘ | $-\infty$ |

**b)** On applique le théorème de la bijection à $h$, puis on encadre par un changement de signe. Pour l'inégalité, on utilise la décroissance de $h$ à partir de $\alpha$.
$$h(2) = 1 + 1 + \ln 2 - 2 = \ln 2, \qquad h(3) = \dfrac{2}{3} + 1 + \ln 3 - 3$$

Conclusion : $h$ est continue et strictement décroissante de $+\infty$ à $-\infty$ : une unique solution $\alpha$. $h(2) = \ln 2 > 0$ et $h(3) = \dfrac{2}{3} - 2 + \ln 3 \approx -0{,}23 < 0$, donc $2 < \alpha < 3$ ($\alpha \approx 2{,}74$).

$h(\alpha) = 0$ signifie $f(\alpha) - \alpha = 0$, soit $f(\alpha) = \alpha$. Comme $h$ est décroissante, pour $x \ge \alpha$ : $h(x) \le h(\alpha) = 0$, soit $f(x) - x \le 0$.

**5° a)** On raisonne par récurrence : initialisation au rang $0$, puis hérédité. Pour l'hérédité, on applique $f$, croissante sur $[2;+\infty[$, à l'inégalité $u_n \ge \alpha$ (les deux nombres sont dans cet intervalle).
$$u_0 = 3 > 2{,}74 \approx \alpha$$

Conclusion : $u_0 = 3 \ge \alpha$. Si $u_n \ge \alpha$, alors, comme $f$ est croissante sur $[2;+\infty[$ et $\alpha > 2$ : $u_{n+1} = f(u_n) \ge f(\alpha) = \alpha$. Par récurrence, $u_n \ge \alpha$ pour tout $n$.

**b)** On étudie le signe de $u_{n+1} - u_n$ en l'écrivant $f(u_n) - u_n$, puis on applique 4° b) avec $x = u_n \ge \alpha$. Une suite décroissante et minorée converge.

Conclusion : $u_{n+1} - u_n = f(u_n) - u_n \le 0$ (d'après 4° b, car $u_n \ge \alpha$) : $(u_n)$ est **décroissante**. Elle est décroissante et minorée par $\alpha$, donc **convergente**.

**6° a)** On intègre par parties : $\displaystyle\int_a^b uv' = [uv]_a^b - \int_a^b u'v$, avec $u' = \dfrac{1}{x}$ et $v = x$, donc $u'v = 1$.
$$\big[x\ln x\big]_1^e = e\ln e - 1 \times \ln 1 = e$$

Conclusion : par parties, avec $u = \ln x$ et $v' = 1$ : $K = \big[x\ln x\big]_1^e - \displaystyle\int_1^e dx = e - (e - 1) = 1$.

**b)** Le minimum de $f$ est positif, donc $f > 0$ : l'aire est l'intégrale de $f$. On intègre la forme de 1° b) terme à terme et on utilise $K$.
$$\int_1^e \dfrac{2}{x}\,dx = 2\big[\ln x\big]_1^e = 2, \qquad \int_1^e 1\,dx = e - 1$$

Conclusion : $f(x) \ge 2 + \ln 2 > 0$, donc l'aire vaut
$$\int_1^e \left(\dfrac{2}{x} + 1 + \ln x\right)dx = 2\big[\ln x\big]_1^e + (e - 1) + K = 2 + e - 1 + 1 = e + 2 \text{ u.a.} \approx 4{,}72 \text{ u.a.}$$
