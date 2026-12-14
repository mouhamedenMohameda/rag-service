**1° a)** On développe $f(x) = 2x^2\ln x - x^2 + 1$ et on utilise la limite de référence $\lim\limits_{x \to 0^+} x^n\ln x = 0$ (ici avec $n = 2$).
$$2 \times 0 - 0 + 1 = 1$$

Conclusion : $\lim\limits_{x \to 0^+} x^2\ln x = 0$ et $\lim\limits_{x \to 0^+} x^2 = 0$, donc $\lim\limits_{x \to 0^+} f(x) = 1$.

Interprétation : $(C)$ « part » du point $(0;1)$, qui ne lui appartient pas ($f$ n'est pas définie en $0$, mais se prolonge par continuité en posant $f(0) = 1$).

**b)** En $+\infty$, il n'y a pas de forme indéterminée : $x^2 \to +\infty$ et $2\ln x - 1 \to +\infty$. Pour $\dfrac{f(x)}{x}$, on divise par $x$ ; une limite infinie donne une branche parabolique de direction $(Oy)$.
$$\dfrac{x^2(2\ln x - 1)}{x} = x(2\ln x - 1), \qquad \dfrac{1}{x} \xrightarrow[x \to +\infty]{} 0$$

Conclusion : $\lim\limits_{x \to +\infty} f(x) = +\infty$ et $\dfrac{f(x)}{x} = x(2\ln x - 1) + \dfrac{1}{x} \to +\infty$ : **branche parabolique de direction $(Oy)$** en $+\infty$.

**2° a)** On dérive le produit $x^2(2\ln x - 1)$ avec $(uv)' = u'v + uv'$ ; la constante $1$ a une dérivée nulle.
$$u = x^2,\ u' = 2x, \qquad v = 2\ln x - 1,\ v' = \dfrac{2}{x}$$

Conclusion : $f'(x) = 2x(2\ln x - 1) + x^2 \times \dfrac{2}{x} = 4x\ln x - 2x + 2x = 4x\ln x$.

**b)** Sur $]0;+\infty[$, $4x > 0$ : le signe de $f'$ est celui de $\ln x$, négatif sur $]0;1[$ et positif sur $]1;+\infty[$. On calcule la valeur du minimum.
$$f(1) = 1^2 \times (2 \times 0 - 1) + 1$$

Conclusion : $f'(x)$ a le signe de $\ln x$. $f(1) = -1 + 1 = 0$.

| $x$ | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | ‖ | $-$ | $0$ | $+$ | |
| $f(x)$ | ‖ $1$ | ↘ | $0$ | ↗ | $+\infty$ |

**3° a)** Une fonction continue et strictement monotone sur un intervalle réalise une bijection de cet intervalle sur son image ; on lit l'image dans le tableau.
$$g(1) = 0, \qquad \lim\limits_{x \to +\infty} g(x) = +\infty$$

Conclusion : sur $I = [1;+\infty[$, $g$ est continue et strictement croissante : bijection de $I$ sur $J = [0;+\infty[$.

**b)** La réciproque d'une bijection strictement croissante est strictement croissante ; on échange abscisses et ordonnées dans le tableau de $g$.
$$g(1) = 0 \iff g^{-1}(0) = 1$$

Conclusion : $g^{-1}$ est définie sur $[0;+\infty[$, strictement croissante, de $g^{-1}(0) = 1$ à $+\infty$.

| $x$ | $0$ | | $+\infty$ |
|---|---|---|---|
| $g^{-1}(x)$ | $1$ | ↗ | $+\infty$ |

**4°** On s'appuie sur le tableau, le point limite $(0;1)$, la tangente horizontale en $(1;0)$ et quelques valeurs. $(C')$ s'obtient par symétrie par rapport à $y = x$ : la tangente horizontale en $(1;0)$ devient verticale en $(0;1)$.
$$f(\sqrt{e}) = e \times (1 - 1) + 1, \qquad f(e) = e^2(2 - 1) + 1$$

Conclusion : $(C)$ part de $(0;1)$ (point exclu), descend jusqu'à $(1;0)$ où elle est tangente à l'axe des abscisses ($f'(1) = 0$), puis remonte : $f(\sqrt{e}) = 1$ et $f(e) = e^2 + 1 \approx 8{,}39$.

$(C')$ est la symétrique de la partie de $(C)$ sur $[1;+\infty[$ par rapport à $y = x$ : elle part de $(0;1)$ avec une tangente verticale.

**5° a)** On applique $\displaystyle\int_a^b uv' = [uv]_a^b - \int_a^b u'v$, en dérivant $\ln x$ (qui se simplifie) et en primitivant $x^2$.
$$u'v = \dfrac{1}{x} \times \dfrac{x^3}{3} = \dfrac{x^2}{3}, \qquad \int_1^e \dfrac{x^2}{3}\,dx = \left[\dfrac{x^3}{9}\right]_1^e = \dfrac{e^3 - 1}{9}$$

Conclusion : par parties, avec $u = \ln x$ et $v' = x^2$ ($u' = \dfrac{1}{x}$, $v = \dfrac{x^3}{3}$) :
$$K = \left[\dfrac{x^3}{3}\ln x\right]_1^e - \int_1^e \dfrac{x^2}{3}\,dx = \dfrac{e^3}{3} - \dfrac{e^3 - 1}{9} = \dfrac{2e^3 + 1}{9}.$$

**b)** Comme $f \geq 0$, l'aire est $\displaystyle\int_1^e f(x)\,dx$ ; on développe $f$ et on utilise la linéarité, le premier morceau valant $2K$.
$$\int_1^e x^2\,dx = \dfrac{e^3 - 1}{3}, \qquad \int_1^e 1\,dx = e - 1, \qquad 2K = \dfrac{4e^3 + 2}{9}$$

Conclusion : $f(x) \ge 0$ (son minimum est $0$), donc
$$A = \int_1^e (2x^2\ln x - x^2 + 1)\,dx = 2K - \dfrac{e^3 - 1}{3} + (e - 1) = \dfrac{e^3 + 9e - 4}{9} \text{ u.a.} \approx 4{,}51 \text{ u.a.}$$
