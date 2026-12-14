**1. a)** On développe le produit, en utilisant $e^x \times e^{-x} = e^0 = 1$, puis on écrit $e^{-x} = \dfrac{1}{e^x}$.
$$(e^x - x - 2)e^{-x} = e^x e^{-x} - (x + 2)e^{-x}$$

Conclusion : $f(x) = (e^x - x - 2)e^{-x} = 1 - (x + 2)e^{-x} = 1 - \dfrac{x + 2}{e^x}$.

**b)** En $-\infty$, il n'y a pas de forme indéterminée dans $(x + 2)e^{-x}$ : $x + 2 \to -\infty$ et $e^{-x} \to +\infty$. Pour $\dfrac{f(x)}{x}$, on divise chaque terme par $x$ ; une limite infinie de ce rapport donne une branche parabolique de direction $(Oy)$.
$$\lim\limits_{x \to -\infty} (x + 2)e^{-x} = (-\infty) \times (+\infty) = -\infty, \qquad \dfrac{x + 2}{x} = 1 + \dfrac{2}{x}$$

Conclusion : quand $x \to -\infty$, $(x + 2)e^{-x} \to -\infty$, donc $f(x) \to +\infty$. $\dfrac{f(x)}{x} = \dfrac{1}{x} - \dfrac{x + 2}{x}e^{-x} \to -\infty$ car $\dfrac{x + 2}{x} \to 1$ et $e^{-x} \to +\infty$. Interprétation : **branche parabolique de direction $(Oy)$** en $-\infty$.

**c)** En $+\infty$, on utilise l'écriture du 1. a) et la croissance comparée $\lim\limits_{x \to +\infty} \dfrac{x}{e^x} = 0$. Une limite finie $\ell$ en $+\infty$ donne une asymptote horizontale $y = \ell$.
$$\dfrac{x + 2}{e^x} = \dfrac{x}{e^x} + \dfrac{2}{e^x} \xrightarrow[x \to +\infty]{} 0 + 0$$

Conclusion : $\lim\limits_{x \to +\infty} (x + 2)e^{-x} = 0$ (croissances comparées), donc $\lim\limits_{x \to +\infty} f(x) = 1$ : **$D : y = 1$ est asymptote horizontale à $\Gamma$** en $+\infty$.

**2.** On dérive $f(x) = 1 - (x + 2)e^{-x}$ : le produit $(x + 2)e^{-x}$ se dérive avec $(uv)' = u'v + uv'$ et $(e^{-x})' = -e^{-x}$. Comme $e^{-x} > 0$, le signe de $f'$ est celui de $x + 1$ ; on calcule le minimum en $-1$.
$$\left((x + 2)e^{-x}\right)' = e^{-x} - (x + 2)e^{-x} = -(x + 1)e^{-x}, \qquad f(-1) = 1 - (1)e^{1} = 1 - e$$

Conclusion : $f'(x) = -e^{-x} + (x + 2)e^{-x} = (x + 1)e^{-x}$, du signe de $x + 1$. $f(-1) = 1 - e \approx -1{,}72$.

| $x$ | $-\infty$ | | $-1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $+\infty$ | $\searrow$ | $1 - e$ | $\nearrow$ | $1$ |

**3. a)** On applique le théorème de la bijection : $h$ est continue et strictement croissante sur l'intervalle $I$, donc c'est une bijection de $I$ sur l'intervalle délimité par $h(-1)$ et la limite en $+\infty$, qui n'est pas atteinte.
$$h(-1) = 1 - e, \qquad \lim\limits_{x \to +\infty} h(x) = 1$$

Conclusion : $h$ est continue et strictement croissante sur $I = [-1;+\infty[$ : bijection de $I$ sur $J = [1 - e\,;\,1[$.

**b)** La réciproque d'une bijection strictement croissante est strictement croissante ; elle échange abscisses et ordonnées : $h(-1) = 1 - e$ donne $h^{-1}(1 - e) = -1$, et la limite $1$ de $h$ en $+\infty$ devient une limite $+\infty$ de $h^{-1}$ en $1^-$.

Conclusion : $h^{-1}$ est définie sur $J = [1 - e\,;1[$, strictement croissante, de $h^{-1}(1 - e) = -1$ vers $+\infty$ (quand $x \to 1^-$).

| $x$ | $1 - e$ | | $1$ |
|---|---|---|---|
| $h^{-1}(x)$ | $-1$ | $\nearrow$ | $+\infty$ |

**4. a)** On applique le théorème de la bijection sur chacun des deux intervalles où $f$ est strictement monotone : $0$ est compris entre les valeurs extrêmes car $1 - e < 0$. Pour l'encadrement de $\alpha$, on vérifie que $f$ change de signe entre $1{,}1$ et $1{,}2$.
$$1 - e \approx -1{,}72 < 0, \qquad e^{-1{,}1} \approx 0{,}333, \qquad e^{-1{,}2} \approx 0{,}301$$

Conclusion : $f(x) = 0 \iff e^x = x + 2$.

- Sur $]-\infty;-1]$, $f$ est continue, strictement décroissante de $+\infty$ à $1 - e < 0$ : une solution $\beta < -1$.
- Sur $[-1;+\infty[$, $f$ est continue, strictement croissante de $1 - e < 0$ à $1 > 0$ : une solution $\alpha > -1$.

Donc deux solutions, $\alpha > \beta$. $f(1{,}1) = 1 - 3{,}1e^{-1{,}1} \approx -0{,}032 < 0$ et $f(1{,}2) = 1 - 3{,}2e^{-1{,}2} \approx 0{,}036 > 0$ : **$1{,}1 < \alpha < 1{,}2$**.

**b)** On trace l'asymptote $D$, puis $\Gamma$ à partir du tableau de variation : le minimum, les deux points d'intersection avec $(Ox)$ et l'intersection avec $(Oy)$. Les courbes de $h$ et de $h^{-1}$ sont symétriques par rapport à la droite $y = x$.
$$f(0) = 1 - \dfrac{2}{e^0} = -1$$

Conclusion : construction : $D : y = 1$, $\Gamma$ (minimum en $(-1\,;1 - e)$, asymptote $D$ en $+\infty$) et $\Gamma'$ symétrique de la partie de $\Gamma$ sur $[-1;+\infty[$ par rapport à $y = x$.

**5. a)** On intègre par parties, $\displaystyle\int_a^b u v' = [uv]_a^b - \int_a^b u'v$, en dérivant le facteur $x$ pour le faire disparaître.
$$u = x, \quad u' = 1, \qquad v' = e^{-x}, \quad v = -e^{-x}, \qquad \int_0^1 e^{-x}\,dx = \left[-e^{-x}\right]_0^1 = 1 - e^{-1}$$

Conclusion : par parties ($u = x$, $v' = e^{-x}$) : $\displaystyle\int_0^1 xe^{-x}\,dx = \left[-xe^{-x}\right]_0^1 + \int_0^1 e^{-x}\,dx = -e^{-1} + 1 - e^{-1} = 1 - \dfrac{2}{e}$.

**b)** L'aire entre $D$ et $\Gamma$ est l'intégrale de « courbe du dessus moins courbe du dessous » : on étudie le signe de $1 - f(x)$. On découpe ensuite l'intégrale en $\displaystyle\int_0^1 xe^{-x}\,dx + 2\int_0^1 e^{-x}\,dx$, en réutilisant le 5. a).
$$1 - f(x) = (x + 2)e^{-x}, \qquad 2\int_0^1 e^{-x}\,dx = 2\left(1 - \dfrac{1}{e}\right), \qquad 1 + 2 - \dfrac{2}{e} - \dfrac{2}{e} = 3 - \dfrac{4}{e}$$

Conclusion : sur $[0;1]$, $1 - f(x) = (x + 2)e^{-x} > 0$ : $\Gamma$ est sous $D$.
$$\mathcal{A} = \int_0^1 (x + 2)e^{-x}\,dx = \left(1 - \dfrac{2}{e}\right) + 2\left(1 - \dfrac{1}{e}\right) = 3 - \dfrac{4}{e} \approx 1{,}53 \text{ unité d'aire}.$$
