**I. 1° a)** En $0^+$, on utilise $\lim\limits_{x \to 0^+} \ln x = -\infty$ ; en $+\infty$, les deux termes variables $x^2$ et $3\ln x$ tendent vers $+\infty$, il n'y a pas de forme indéterminée.
$$\lim\limits_{x \to 0^+} (x^2 - 4) = -4, \qquad \lim\limits_{x \to +\infty} x^2 = \lim\limits_{x \to +\infty} \ln x = +\infty$$

Conclusion : $\lim\limits_{x \to 0^+} 3\ln x = -\infty$, donc $\lim\limits_{x \to 0^+} g(x) = -\infty$ ; et $\lim\limits_{x \to +\infty} g(x) = +\infty$.

**b)** On dérive terme à terme avec $(\ln x)' = \dfrac{1}{x}$. Sur $]0;+\infty[$, $2x > 0$ et $\dfrac{3}{x} > 0$, donc la dérivée est strictement positive.
$$(x^2)' = 2x, \qquad (3\ln x)' = \dfrac{3}{x}$$

Conclusion : $g'(x) = 2x + \dfrac{3}{x} > 0$ : $g$ est strictement croissante sur $]0;+\infty[$, de $-\infty$ à $+\infty$.

| $x$ | $0$ | | $+\infty$ |
|---|---|---|---|
| $g'(x)$ | ‖ | $+$ | |
| $g(x)$ | ‖ $-\infty$ | ↗ | $+\infty$ |

**2° a)** On applique le théorème des valeurs intermédiaires à une fonction continue et strictement croissante dont l'image est $\mathbb{R}$, puis on encadre $\alpha$ par deux calculs.
$$\ln 1{,}6 \approx 0{,}470, \qquad \ln 1{,}7 \approx 0{,}531$$

Conclusion : $g$ est continue et strictement croissante de $-\infty$ à $+\infty$ : une unique solution $\alpha$. $g(1{,}6) \approx -0{,}03 < 0$ et $g(1{,}7) \approx 0{,}48 > 0$, donc $1{,}6 < \alpha < 1{,}7$.

**b)** $g$ est strictement croissante et s'annule en $\alpha$ : elle est négative avant $\alpha$ et positive après.

Conclusion : $g(x) < 0$ sur $]0;\alpha[$, $g(\alpha) = 0$, et $g(x) > 0$ sur $]\alpha;+\infty[$.

**II. 1° a)** En $0^+$, on regarde séparément le numérateur $1 - 3\ln x$ et le facteur $\dfrac{1}{x}$. Une limite infinie en $0$ donne une asymptote verticale.
$$-3\ln x \xrightarrow[x \to 0^+]{} +\infty, \qquad x - 2 \xrightarrow[x \to 0^+]{} -2$$

Conclusion : en $0^+$ : $1 - 3\ln x \to +\infty$ et $\dfrac{1}{x} \to +\infty$, donc $\lim\limits_{x \to 0^+} f(x) = +\infty$ : la droite $x = 0$ est **asymptote verticale**.

**b)** On sépare la fraction et on utilise la limite de référence $\lim\limits_{x \to +\infty} \dfrac{\ln x}{x} = 0$. Une différence $f(x) - (x - 2)$ qui tend vers $0$ donne une asymptote oblique.
$$f(x) - x + 2 = \dfrac{1 - 3\ln x}{x}$$

Conclusion : $\dfrac{1 - 3\ln x}{x} = \dfrac{1}{x} - 3\dfrac{\ln x}{x} \to 0$ en $+\infty$, donc $\lim\limits_{x \to +\infty} f(x) = +\infty$ et $\lim\limits_{x \to +\infty}\big(f(x) - x + 2\big) = 0$ : $(D) : y = x - 2$ est **asymptote oblique** en $+\infty$.

**c)** La position relative se lit sur le signe de $f(x) - (x - 2)$ ; comme $x > 0$, c'est le signe de $1 - 3\ln x$, qu'on résout avec la croissance de l'exponentielle.
$$1 - 3\ln x > 0 \iff \ln x < \dfrac{1}{3} \iff x < e^{\frac{1}{3}}$$

Conclusion : $f(x) - (x - 2) = \dfrac{1 - 3\ln x}{x}$ a le signe de $1 - 3\ln x$, qui s'annule pour $x = e^{1/3}$. $(C)$ est au-dessus de $(D)$ sur $\left]0;e^{1/3}\right[$, au-dessous sur $\left]e^{1/3};+\infty\right[$, et elles se coupent en $\left(e^{1/3};e^{1/3} - 2\right)$.

**2° a)** On dérive $x - 2$, puis $\dfrac{1 - 3\ln x}{x}$ comme un quotient $\dfrac{u}{v}$ avec $u = 1 - 3\ln x$ et $v = x$, et on réduit au même dénominateur $x^2$.
$$u' = -\dfrac{3}{x}, \qquad u'v - uv' = -3 - 1 + 3\ln x, \qquad 1 = \dfrac{x^2}{x^2}$$

Conclusion : $f'(x) = 1 + \dfrac{-\frac{3}{x} \cdot x - (1 - 3\ln x)}{x^2} = 1 + \dfrac{-4 + 3\ln x}{x^2} = \dfrac{x^2 - 4 + 3\ln x}{x^2} = \dfrac{g(x)}{x^2}$.

**b)** On utilise $g(\alpha) = 0$ pour remplacer $3\ln\alpha$, puis on réduit au même dénominateur $\alpha$. Le signe de $f'$ est celui de $g$ (partie I. 2° b)).
$$1 - 3\ln\alpha = 1 - (4 - \alpha^2) = \alpha^2 - 3, \qquad (\alpha - 2) \times \alpha = \alpha^2 - 2\alpha$$

Conclusion : $g(\alpha) = 0$ donne $3\ln\alpha = 4 - \alpha^2$, donc
$$f(\alpha) = \alpha - 2 + \dfrac{1 - 4 + \alpha^2}{\alpha} = \dfrac{\alpha^2 - 2\alpha + \alpha^2 - 3}{\alpha} = \dfrac{2\alpha^2 - 2\alpha - 3}{\alpha} \approx -0{,}66.$$

| $x$ | $0$ | | $\alpha$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | ‖ | $-$ | $0$ | $+$ | |
| $f(x)$ | ‖ $+\infty$ | ↘ | $f(\alpha)$ | ↗ | $+\infty$ |

**3° a)** Une fonction continue et strictement monotone sur un intervalle réalise une bijection de cet intervalle sur son image ; on lit l'image dans le tableau.
$$\lim\limits_{x \to 0^+} h(x) = +\infty, \qquad h(\alpha) = f(\alpha)$$

Conclusion : sur $I = ]0;\alpha]$, $h$ est continue et strictement décroissante : bijection de $I$ sur $J = [f(\alpha);+\infty[$.

**b)** La réciproque d'une bijection strictement décroissante est strictement décroissante ; on échange abscisses et ordonnées dans le tableau de $h$.
$$h(\alpha) = f(\alpha) \iff h^{-1}(f(\alpha)) = \alpha$$

Conclusion : $h^{-1}$ est définie sur $J$, strictement décroissante, de $h^{-1}(f(\alpha)) = \alpha$ vers $0$ en $+\infty$.

| $x$ | $f(\alpha)$ | | $+\infty$ |
|---|---|---|---|
| $h^{-1}(x)$ | $\alpha$ | ↘ | $0$ |

**4°** On rassemble asymptotes, position relative et tableau. $(C')$ s'obtient par symétrie par rapport à $y = x$ : la tangente horizontale en $(\alpha;f(\alpha))$ devient verticale, et l'asymptote $x = 0$ devient $y = 0$.
$$e^{\frac{1}{3}} \approx 1{,}40$$

Conclusion : $(C)$ : asymptote $x = 0$, asymptote $(D)$, point commun $\left(e^{1/3};e^{1/3} - 2\right) \approx (1{,}40;-0{,}60)$, minimum $(\alpha;f(\alpha)) \approx (1{,}61;-0{,}66)$. $(C')$ est la symétrique de la partie de $(C)$ sur $]0;\alpha]$ par rapport à $y = x$ : elle part de $(f(\alpha);\alpha)$ avec une tangente verticale et a l'asymptote $y = 0$ en $+\infty$.
