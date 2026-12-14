**1. a)** En $-\infty$, on utilise la limite de référence $\lim\limits_{x \to -\infty} xe^x = 0$ ; en $+\infty$, pas de forme indéterminée.

$\lim\limits_{x \to -\infty} xe^x = 0$, donc $\lim\limits_{x \to -\infty} g(x) = 0 - 1 = -1$ ; en $+\infty$, $x \to +\infty$ et $e^x \to +\infty$.

Conclusion : $\lim\limits_{x \to -\infty} g(x) = -1$ ; $\lim\limits_{x \to +\infty} g(x) = +\infty$.

**b)** On dérive le produit $xe^x$ avec $(uv)' = u'v + uv'$ ; comme $e^x > 0$, le signe de $g'$ est celui de l'autre facteur.

$g'(x) = e^x + xe^x = (x + 1)e^x$, du signe de $x + 1$. $g(-1) = -\dfrac{1}{e} - 1 \approx -1{,}37$.

Conclusion :

| $x$ | $-\infty$ | | $-1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $g'(x)$ | | $-$ | $0$ | $+$ | |
| $g(x)$ | $-1$ | ↘ | $-1 - \frac{1}{e}$ | ↗ | $+\infty$ |

**2. a)** On étudie séparément les deux intervalles où $g$ est monotone. Sur celui où $g$ reste négative, il n'y a pas de solution ; sur l'autre, on applique le théorème de la bijection, puis on encadre par changement de signe.

Sur $]-\infty;-1]$, $g(x) \le -1 < 0$ (elle décroît de $-1$, valeur non atteinte, à $-1 - \frac{1}{e}$) : pas de solution.

Sur $[-1;+\infty[$, $g$ est continue et strictement croissante de $-1 - \frac{1}{e}$ à $+\infty$ : une unique solution $\alpha$.

$g(0{,}5) = 0{,}5e^{0{,}5} - 1 \approx -0{,}18 < 0$ et $g(0{,}6) = 0{,}6e^{0{,}6} - 1 \approx 0{,}09 > 0$.

Conclusion : $g(x) = 0$ a une unique solution $\alpha$, et $0{,}5 < \alpha < 0{,}6$.

**b)** On utilise le tableau de variation et $g(\alpha) = 0$ : une fonction croissante conserve l'ordre.

Si $x \le -1$, $g(x) < 0$. Si $-1 \le x \le \alpha$, $g(x) \le g(\alpha) = 0$ ($g$ croissante). Si $x \ge \alpha$, $g(x) \ge g(\alpha) = 0$.

Conclusion : $g(x) \le 0$ pour $x \le \alpha$ et $g(x) \ge 0$ pour $x \ge \alpha$.

**3. a)** On établit d'abord le signe du numérateur avec l'inégalité classique $e^x \ge 1 + x$. Ensuite : une limite infinie en $-1$ donne une asymptote verticale, une limite finie en $-\infty$ une asymptote horizontale, et $\dfrac{f(x)}{x} \to +\infty$ une branche parabolique de direction $(Oy)$.

Pour tout réel $x$, $e^x \ge 1 + x > x$, donc $e^x - x > 0$.
- En $-1$ : le numérateur tend vers $e^{-1} + 1 > 0$, et $x + 1 \to 0^-$ (à gauche) ou $0^+$ (à droite). Donc $\lim\limits_{x \to -1^-} f(x) = -\infty$ et $\lim\limits_{x \to -1^+} f(x) = +\infty$ : la droite $x = -1$ est **asymptote verticale**.
- $f(x) = \dfrac{\frac{e^x}{x} - 1}{1 + \frac{1}{x}} \to \dfrac{0 - 1}{1} = -1$ en $-\infty$ : la droite $y = -1$ est **asymptote horizontale** en $-\infty$.
- $f(x) = \dfrac{e^x}{x} \times \dfrac{1 - xe^{-x}}{1 + \frac{1}{x}} \to +\infty$ en $+\infty$, et $\dfrac{f(x)}{x} = \dfrac{e^x - x}{x(x + 1)} \to +\infty$ : **branche parabolique de direction $(Oy)$**.

Conclusion : les cinq limites sont justifiées, avec les asymptotes $x = -1$ et $y = -1$ et une branche parabolique verticale en $+\infty$.

**b)** On dérive le quotient avec $\left(\dfrac{u}{v}\right)' = \dfrac{u'v - uv'}{v^2}$, où $u = e^x - x$, $u' = e^x - 1$, $v = x + 1$, $v' = 1$, puis on développe le numérateur.

Conclusion : $f'(x) = \dfrac{(e^x - 1)(x + 1) - (e^x - x)}{(x + 1)^2} = \dfrac{xe^x + e^x - x - 1 - e^x + x}{(x + 1)^2} = \dfrac{xe^x - 1}{(x + 1)^2} = \dfrac{g(x)}{(x + 1)^2}$.

**c)** Le dénominateur $(x + 1)^2$ est strictement positif, donc le signe de $f'$ est celui de $g$, connu par la question 2. b).

Conclusion : $f'(x)$ a le signe de $g(x)$ :

| $x$ | $-\infty$ | | $-1$ | | $\alpha$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | ‖ | $-$ | $0$ | $+$ | |
| $f(x)$ | $-1$ | ↘ | $-\infty$ ‖ $+\infty$ | ↘ | $f(\alpha)$ | ↗ | $+\infty$ |

**d)** On remplace $e^\alpha$ par son expression tirée de $g(\alpha) = 0$, puis on simplifie la fraction.

$g(\alpha) = 0$ donne $\alpha e^\alpha = 1$, soit $e^\alpha = \dfrac{1}{\alpha}$, d'où
$$f(\alpha) = \dfrac{\frac{1}{\alpha} - \alpha}{\alpha + 1} = \dfrac{1 - \alpha^2}{\alpha(\alpha + 1)} = \dfrac{1 - \alpha^2}{\alpha^2 + \alpha}.$$

Conclusion : avec $\alpha \approx 0{,}567$ : $f(\alpha) \approx 0{,}76$, soit $f(\alpha) \approx 0{,}8$ à $10^{-1}$ près.

**4.** On rassemble les éléments : asymptotes, minimum local, un point particulier ($f(0) = \dfrac{1 - 0}{1} = 1$) et la branche infinie.

Conclusion : on trace les asymptotes $x = -1$ et $y = -1$, le minimum local $(\alpha;f(\alpha)) \approx (0{,}57;0{,}76)$, le point $(0;1)$ et la branche parabolique verticale en $+\infty$.
