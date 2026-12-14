**I. 1.** On développe $(1 - x)e^{-x} = e^{-x} - xe^{-x}$ et on utilise, en $+\infty$, $e^{-x} \to 0$ et la croissance comparée $xe^{-x} = \dfrac{x}{e^x} \to 0$. Une limite finie $\ell$ en $+\infty$ donne une asymptote horizontale $y = \ell$ ; on compare avec la valeur lue dans le tableau.
$$(1 - x)e^{-x} = \dfrac{1}{e^x} - \dfrac{x}{e^x} \xrightarrow[x \to +\infty]{} 0 - 0$$

Conclusion : $\lim\limits_{x \to +\infty} (1 - x)e^{-x} = 0$ (croissances comparées), donc $\lim\limits_{x \to +\infty} g(x) = a$ : **$(C)$ admet la droite $y = a$ pour asymptote horizontale** en $+\infty$. D'après le tableau, la limite en $+\infty$ est $1$ : l'asymptote est $y = 1$.

**2.** La tangente au point d'abscisse $2$ a pour équation $y = g'(2)(x - 2) + g(2)$ ; on lit $g'(2)$ et $g(2)$ dans le tableau de variation.
$$y = 0 \times (x - 2) + \left(1 - e^{-2}\right)$$

Conclusion : le tableau donne $g'(2) = 0$ et $g(2) = 1 - e^{-2}$ : la tangente au point d'abscisse $2$ est horizontale, **$y = 1 - e^{-2}$**.

**3.** On calcule $g(2)$ à partir de l'expression de $g$, puis on l'égale à la valeur du tableau : on obtient une équation d'inconnue $a$.
$$a - e^{-2} = 1 - e^{-2} \iff a = 1$$

Conclusion : $g(2) = (1 - 2)e^{-2} + a = a - e^{-2}$. Comme $g(2) = 1 - e^{-2}$ d'après le tableau, $a = 1$. (La limite en $+\infty$, égale à $a$ et à $1$ dans le tableau, donne le même résultat.)

**4.** Le tableau montre que $g$ admet un minimum global en $x = 2$ ; toute valeur de $g$ est supérieure ou égale à ce minimum. Il suffit donc de vérifier que le minimum est positif, avec $e^{-2} < 1$.
$$e^{-2} = \dfrac{1}{e^2} \approx 0{,}135 < 1$$

Conclusion : d'après le tableau, $g$ est décroissante sur $]-\infty;2]$ puis croissante sur $[2;+\infty[$ : son minimum est $g(2) = 1 - e^{-2} \approx 0{,}865 > 0$. Donc **$g(x) \ge 1 - e^{-2} > 0$ pour tout réel $x$**.

**II. 1. a)** On factorise par $x$ : en $-\infty$, le facteur $1 + e^{-x}$ tend vers $+\infty$ car $e^{-x} \to +\infty$, donc il n'y a pas de forme indéterminée. Une limite infinie de $\dfrac{f(x)}{x}$ donne une branche parabolique de direction $(Oy)$.
$$x + xe^{-x} = x\left(1 + e^{-x}\right), \qquad (-\infty) \times (+\infty) = -\infty$$

Conclusion : $f(x) = x\left(1 + e^{-x}\right)$. Quand $x \to -\infty$, $1 + e^{-x} \to +\infty$ : $\lim\limits_{x \to -\infty} f(x) = -\infty$ et $\dfrac{f(x)}{x} = 1 + e^{-x} \to +\infty$. Interprétation : **branche parabolique de direction $(Oy)$** en $-\infty$.

**b)** En $+\infty$, $x \to +\infty$ et $xe^{-x} \to 0$ (croissance comparée). La droite $y = x$ est asymptote quand $f(x) - x \to 0$, et le signe de $f(x) - x$ donne la position.
$$f(x) - x = xe^{-x} = \dfrac{x}{e^x}, \qquad x > 0 \Rightarrow xe^{-x} > 0$$

Conclusion : $\lim\limits_{x \to +\infty} f(x) = +\infty$ et $f(x) - x = xe^{-x} \to 0$ : **$y = x$ est asymptote oblique** à $\Gamma$ en $+\infty$. $\Gamma$ est **au-dessus** de cette asymptote pour $x > 0$ (car $xe^{-x} > 0$).

**2. a)** On dérive $xe^{-x}$ comme un produit, $(uv)' = u'v + uv'$ avec $(e^{-x})' = -e^{-x}$, puis on factorise par $e^{-x}$ pour reconnaître $g$ avec $a = 1$.
$$(xe^{-x})' = 1 \times e^{-x} + x \times (-e^{-x}) = (1 - x)e^{-x}$$

Conclusion : $f'(x) = 1 + e^{-x} - xe^{-x} = 1 + (1 - x)e^{-x} = g(x)$ (avec $a = 1$).

**b)** D'après I. 4., $g(x) > 0$ pour tout réel $x$, donc $f'$ est strictement positive. On reporte les limites du 1.
$$f'(x) = g(x) \ge 1 - e^{-2} > 0$$

Conclusion : $f' = g > 0$ : $f$ est strictement croissante sur $\mathbb{R}$.

| $x$ | $-\infty$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | | $+$ | |
| $f(x)$ | $-\infty$ | $\nearrow$ | $+\infty$ |

**3. a)** On intègre par parties, $\displaystyle\int_a^b u v' = [uv]_a^b - \int_a^b u'v$, en dérivant le facteur $x$ pour le faire disparaître.
$$u = x, \quad u' = 1, \qquad v' = e^{-x}, \quad v = -e^{-x}, \qquad \int_0^1 e^{-x}\,dx = \left[-e^{-x}\right]_0^1 = 1 - e^{-1}$$

Conclusion : par parties ($u = x$, $v' = e^{-x}$) : $I = \displaystyle\int_0^1 xe^{-x}\,dx = \left[-xe^{-x}\right]_0^1 + \int_0^1 e^{-x}\,dx = -e^{-1} + 1 - e^{-1} = 1 - \dfrac{2}{e}$.

**b)** L'aire entre la courbe et l'axe des abscisses est $\displaystyle\int_0^1 f(x)\,dx$ quand $f \ge 0$ sur $[0;1]$. On sépare l'intégrale par linéarité et on réutilise $I$.
$$\int_0^1 x\,dx = \left[\dfrac{x^2}{2}\right]_0^1 = \dfrac{1}{2}, \qquad \dfrac{1}{2} + 1 = \dfrac{3}{2}$$

Conclusion : sur $[0;1]$, $f(x) = x + xe^{-x} \ge 0$ : $\Gamma$ est au-dessus de $(Ox)$. L'aire est
$$\mathcal{A} = \int_0^1 f(x)\,dx = \int_0^1 x\,dx + I = \dfrac{1}{2} + 1 - \dfrac{2}{e} = \dfrac{3}{2} - \dfrac{2}{e} \approx 0{,}76 \text{ unité d'aire}.$$
