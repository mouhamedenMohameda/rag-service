**1. a)** On étudie chaque terme : en $-1^+$, $x + 1 \to 0^+$ et $\ln X \to -\infty$ quand $X \to 0^+$ ; en $+\infty$, tous les termes tendent vers $+\infty$ ou vers une constante.

$\lim\limits_{x \to -1^+} (x - 2) = -3$ et $\lim\limits_{x \to -1^+} \ln(x + 1) = -\infty$.

$\lim\limits_{x \to +\infty} (x - 2) = +\infty$ et $\lim\limits_{x \to +\infty} \ln(x + 1) = +\infty$.

Conclusion : $\lim\limits_{x \to -1^+} \ln(x + 1) = -\infty$, donc $\lim\limits_{x \to -1^+} f(x) = -\infty$ ; et $\lim\limits_{x \to +\infty} f(x) = +\infty$.

**b)** Pour l'étude de la branche infinie, on calcule $\dfrac{f(x)}{x}$ (coefficient directeur $a$), puis $f(x) - ax$. On utilise la limite de référence $\lim\limits_{X \to +\infty} \dfrac{\ln X}{X} = 0$ avec $X = x + 1$.

$$\dfrac{f(x)}{x} = 1 - \dfrac{2}{x} + \dfrac{\ln(x + 1)}{x + 1} \times \dfrac{x + 1}{x} \to 1 - 0 + 0 \times 1 = 1.$$

$$f(x) - x = -2 + \ln(x + 1) \to +\infty.$$

La limite de $f(x) - x$ n'est pas finie : il n'y a pas d'asymptote oblique.

Conclusion : $\dfrac{f(x)}{x} = 1 - \dfrac{2}{x} + \dfrac{\ln(x + 1)}{x + 1} \times \dfrac{x + 1}{x} \to 1$, et $f(x) - x = -2 + \ln(x + 1) \to +\infty$. $(C)$ a en $+\infty$ une **branche parabolique de direction la droite $y = x$**. (La droite $x = -1$ est asymptote verticale, d'après 1. a.)

**2.** On dérive terme à terme avec $(\ln u)' = \dfrac{u'}{u}$, puis on étudie le signe de $f'$ sur $I$.

$$f'(x) = 1 + \dfrac{1}{x + 1}.$$

Sur $I$, $x + 1 > 0$, donc $\dfrac{1}{x + 1} > 0$ et $f'(x) > 1 > 0$.

Conclusion : $f'(x) = 1 + \dfrac{1}{x + 1} > 0$ sur $I$ : $f$ est strictement croissante.

| $x$ | $-1$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | ‖ | $+$ | |
| $f(x)$ | ‖ $-\infty$ | ↗ | $+\infty$ |

**3. a)** On applique le théorème de la bijection : une fonction continue et strictement monotone sur un intervalle réalise une bijection de cet intervalle sur l'intervalle image, déterminé par les limites aux bornes.

$f$ est continue sur $I$ (somme de fonctions continues), strictement croissante, de limite $-\infty$ en $-1^+$ et $+\infty$ en $+\infty$.

Conclusion : $f$ est continue et strictement croissante sur $I$ : elle réalise une bijection de $I$ sur $J = \mathbb{R}$.

**b)** Comme $f$ est une bijection de $I$ sur $\mathbb{R}$, tout réel, en particulier $0$, a un unique antécédent. Pour l'encadrement, on vérifie un changement de signe.

$0 \in J$ : une unique solution $\alpha$.

$f(1{,}2) = -0{,}8 + \ln 2{,}2 \approx -0{,}01 < 0$ et $f(1{,}3) = -0{,}7 + \ln 2{,}3 \approx 0{,}13 > 0$.

Conclusion : $0 \in J$ : une unique solution $\alpha$. $f(1{,}2) = -0{,}8 + \ln 2{,}2 \approx -0{,}01 < 0$ et $f(1{,}3) = -0{,}7 + \ln 2{,}3 \approx 0{,}13 > 0$, donc $1{,}2 < \alpha < 1{,}3$.

**c)** On rassemble les éléments trouvés pour le tracé ; $f(0) = 0 - 2 + \ln 1 = -2$.

Conclusion : on trace l'asymptote $x = -1$, les points $(0;-2)$ et $(\alpha;0)$, et la branche parabolique de direction $y = x$.

**4) a)** On dérive le produit $u(x) = (x + 1)\ln(x + 1)$ avec $(vw)' = v'w + vw'$, puis on compare avec $f(x)$.

$$u'(x) = 1 \times \ln(x + 1) + (x + 1) \times \dfrac{1}{x + 1}.$$

Conclusion : $u'(x) = \ln(x + 1) + (x + 1) \times \dfrac{1}{x + 1} = \ln(x + 1) + 1$. Donc $u'(x) + x - 3 = \ln(x + 1) + x - 2 = f(x)$.

**b)** Puisque $f = u' + x - 3$, une primitive de $f$ est $u$ plus une primitive de $x - 3$. La condition $F(0) = 0$ fixe la constante.

$F(x) = u(x) + \dfrac{x^2}{2} - 3x + c$, et $F(0) = 1 \times \ln 1 + 0 - 0 + c = c$, donc $F(0) = 0$ donne $c = 0$.

Conclusion :
$$F(x) = (x + 1)\ln(x + 1) + \dfrac{x^2}{2} - 3x.$$

**c)** L'aire entre la courbe, l'axe des abscisses et deux droites verticales est $\displaystyle\int |f(x)|\,dx$ ; il faut donc d'abord le signe de $f$ sur $[0;\alpha]$. On simplifie ensuite grâce à $f(\alpha) = 0$.

Sur $[0;\alpha]$, $f(x) \le 0$ ($f$ croissante, $f(\alpha) = 0$). L'aire vaut $\mathcal{A} = -\displaystyle\int_0^\alpha f(x)\,dx = -\big(F(\alpha) - F(0)\big) = -F(\alpha)$.

Comme $f(\alpha) = 0$, $\ln(\alpha + 1) = 2 - \alpha$, donc
$$F(\alpha) = (\alpha + 1)(2 - \alpha) + \dfrac{\alpha^2}{2} - 3\alpha = 2 + \alpha - \alpha^2 + \dfrac{\alpha^2}{2} - 3\alpha = -\dfrac{\alpha^2}{2} - 2\alpha + 2.$$

Conclusion :
$$\mathcal{A} = \dfrac{\alpha^2}{2} + 2\alpha - 2 \text{ u.a.} \approx 1{,}15 \text{ u.a.}$$

**5) a)** La réciproque $f^{-1}$ échange les rôles de $x$ et $y$ : ses limites se lisent sur le tableau de $f$ en échangeant les lignes. Pour le quotient, on pose $y = f^{-1}(x)$, c'est-à-dire $x = f(y)$.

$f^{-1}$ est définie sur $\mathbb{R}$, strictement croissante, à valeurs dans $]-1;+\infty[$ :
- $\lim\limits_{x \to -\infty} f^{-1}(x) = -1$ ;
- $\lim\limits_{x \to +\infty} f^{-1}(x) = +\infty$ ;
- en posant $y = f^{-1}(x)$, on a $\dfrac{f^{-1}(x)}{x} = \dfrac{y}{f(y)}$ avec $y \to +\infty$, donc $\lim\limits_{x \to +\infty} \dfrac{f^{-1}(x)}{x} = 1$ (car $\dfrac{f(y)}{y} \to 1$).

Conclusion : $\lim\limits_{x \to -\infty} f^{-1}(x) = -1$, $\lim\limits_{x \to +\infty} f^{-1}(x) = +\infty$ et $\lim\limits_{x \to +\infty} \dfrac{f^{-1}(x)}{x} = 1$.

**b)** On utilise $\left(f^{-1}\right)'(y_0) = \dfrac{1}{f'(x_0)}$ où $f(x_0) = y_0$ et $f'(x_0) \neq 0$ ; il faut donc trouver l'antécédent de $-2$. La tangente a pour équation $y = \left(f^{-1}\right)'(-2)(x + 2) + f^{-1}(-2)$.

$f(0) = -2$, donc $f^{-1}(-2) = 0$, et $f'(0) = 1 + 1 = 2 \neq 0$.

Conclusion : $f(0) = -2$ et $f'(0) = 2$, donc $\left(f^{-1}\right)'(-2) = \dfrac{1}{f'(0)} = \dfrac{1}{2}$. La tangente à $(C')$ au point $(-2;0)$ a pour équation $y = \dfrac{1}{2}(x + 2)$.
