**1. a)** On étudie chaque terme : $e^x \to 0$ en $-\infty$ et $e^x \to +\infty$ en $+\infty$ ; $2x - 1$ a la limite de $2x$.

En $-\infty$ : $2x - 1 \to -\infty$ et $2e^x \to 0$. En $+\infty$ : $2x - 1 \to +\infty$ et $2e^x \to +\infty$.

Conclusion : $\lim\limits_{x \to -\infty} e^x = 0$, donc $\lim\limits_{x \to -\infty} f(x) = -\infty$ ; et $\lim\limits_{x \to +\infty} f(x) = +\infty$.

**b)** Une droite $y = ax + b$ est asymptote si $f(x) - (ax + b) \to 0$ ; le signe de cette différence donne la position. En $+\infty$, on utilise la limite de référence $\lim\limits_{x \to +\infty} \dfrac{e^x}{x} = +\infty$.

$f(x) - (2x - 1) = 2e^x$, qui tend vers $0$ en $-\infty$ et reste strictement positif.

Conclusion : $f(x) - (2x - 1) = 2e^x \to 0$ en $-\infty$ : la droite $(D) : y = 2x - 1$ est **asymptote oblique** à $(C)$ en $-\infty$, et $(C)$ est au-dessus. $\dfrac{f(x)}{x} = 2 - \dfrac{1}{x} + 2\dfrac{e^x}{x} \to +\infty$ en $+\infty$ : **branche parabolique de direction $(Oy)$**.

**2. a)** On dérive terme à terme et on étudie le signe de $f'$.

$$f'(x) = 2 + 2e^x.$$

Comme $e^x > 0$, $f'(x) > 2 > 0$.

Conclusion : $f'(x) = 2 + 2e^x > 0$ : $f$ est strictement croissante sur $\mathbb{R}$, de $-\infty$ à $+\infty$.

| $x$ | $-\infty$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | | $+$ | |
| $f(x)$ | $-\infty$ | ↗ | $+\infty$ |

**b)** On applique le théorème de la bijection : continuité, stricte monotonie, et limites aux bornes pour l'intervalle image.

Conclusion : $f$ est continue et strictement croissante : elle réalise une bijection de $\mathbb{R}$ sur $J = \mathbb{R}$.

**c)** Comme $0 \in J$, il a un unique antécédent ; on encadre par changement de signe.

$e^{-0{,}3} \approx 0{,}741$ et $e^{-0{,}2} \approx 0{,}819$.

Conclusion : $0 \in J$ : une unique solution $\alpha$. $f(-0{,}3) = -1{,}6 + 2e^{-0{,}3} \approx -0{,}12 < 0$ et $f(-0{,}2) = -1{,}4 + 2e^{-0{,}2} \approx 0{,}24 > 0$, donc $-0{,}3 < \alpha < -0{,}2$.

**3)** La courbe de $f^{-1}$ est la symétrique de $(C)$ par rapport à la droite $y = x$ : chaque point $(a;b)$ devient $(b;a)$, et l'asymptote $y = 2x - 1$ devient $x = 2y - 1$, soit $y = \dfrac{x + 1}{2}$.

$f(0) = -1 + 2 = 1$, donc $(C)$ passe par $(0;1)$.

Conclusion : $(C)$ passe par $(0;1)$ et $(\alpha;0)$, a l'asymptote $y = 2x - 1$ en $-\infty$ et une branche parabolique verticale en $+\infty$. $(C')$ est sa symétrique par rapport à $y = x$ : elle passe par $(1;0)$ et $(0;\alpha)$, a l'asymptote $y = \dfrac{x + 1}{2}$ en $-\infty$ et une branche parabolique de direction $(Ox)$ en $+\infty$.

**4. a)** La tangente au point d'abscisse $\alpha$ a pour équation $y = f'(\alpha)(x - \alpha) + f(\alpha)$, avec $f(\alpha) = 0$. On exprime $e^\alpha$ à l'aide de $\alpha$ grâce à $f(\alpha) = 0$.

$f(\alpha) = 0 \iff 2\alpha - 1 + 2e^\alpha = 0 \iff 2e^\alpha = 1 - 2\alpha$.

Conclusion : $f(\alpha) = 0$ donne $2e^\alpha = 1 - 2\alpha$, donc $f'(\alpha) = 2 + 2e^\alpha = 3 - 2\alpha$ :
$$(T) : y = (3 - 2\alpha)(x - \alpha).$$

**b)** On utilise $\left(f^{-1}\right)'(y_0) = \dfrac{1}{f'(x_0)}$ où $f(x_0) = y_0$ et $f'(x_0) \neq 0$ ; ici $f(\alpha) = 0$ et $f'(\alpha) = 3 - 2\alpha > 0$.

Conclusion : $\left(f^{-1}\right)'(0) = \dfrac{1}{f'(\alpha)} = \dfrac{1}{3 - 2\alpha} = \dfrac{1}{-2\alpha + 3}$.

**5) a)** On sépare $f(n)$ en une partie affine en $n$ (suite arithmétique) et une partie en $e^n$ (suite géométrique, car $e^{n+1} = e \times e^n$).

$a_{n+1} - a_n = 2(n + 1) - 1 - (2n - 1) = 2$ et $\dfrac{g_{n+1}}{g_n} = \dfrac{2e^{n+1}}{2e^n} = e$.

Conclusion : $U_n = (2n - 1) + 2e^n = a_n + g_n$ :
- $a_n = 2n - 1$ est arithmétique de premier terme $a_0 = -1$ et de raison $2$ ;
- $g_n = 2e^n$ est géométrique de premier terme $g_0 = 2$ et de raison $e$.

**b)** On somme séparément : pour l'arithmétique, (nombre de termes) $\times \dfrac{\text{premier} + \text{dernier}}{2}$ ; pour la géométrique, $g_0\dfrac{q^{n+1} - 1}{q - 1}$.

$(n + 1)\dfrac{-1 + 2n - 1}{2} = (n + 1)(n - 1) = n^2 - 1$.

$$S_n = \sum_{k=0}^{n}(2k - 1) + 2\sum_{k=0}^{n} e^k = (n + 1)\dfrac{-1 + 2n - 1}{2} + 2\,\dfrac{e^{n+1} - 1}{e - 1} = n^2 - 1 + \dfrac{2\left(e^{n+1} - 1\right)}{e - 1}.$$

Comme $e > 1$, $e^{n+1} \to +\infty$ et $n^2 \to +\infty$.

Conclusion : $\lim\limits_{n \to +\infty} S_n = +\infty$.
