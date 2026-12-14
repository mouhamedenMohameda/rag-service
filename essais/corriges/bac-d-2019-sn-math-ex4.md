**1° a)** On calcule la limite de chaque terme : en $0^+$, $\dfrac{1}{x}$ et $-\ln x$ tendent tous deux vers $+\infty$ ; en $+\infty$, $\dfrac{1}{x} \to 0$ et $-\ln x \to -\infty$. Il n'y a pas de forme indéterminée.

Conclusion : $\lim\limits_{x \to 0^+} g(x) = +\infty$ (car $\dfrac{1}{x} \to +\infty$ et $-\ln x \to +\infty$) et $\lim\limits_{x \to +\infty} g(x) = -\infty$.

**b)** On dérive terme à terme ; les deux termes de $g'$ sont négatifs sur $]0;+\infty[$.

| $x$ | $0$ | | $+\infty$ |
|---|---|---|---|
| $g'(x)$ | ‖ | $-$ | |
| $g(x)$ | ‖ $+\infty$ | ↘ | $-\infty$ |

Conclusion : $g'(x) = -\dfrac{1}{x^2} - \dfrac{1}{x} < 0$ : $g$ est strictement décroissante sur $]0;+\infty[$, de $+\infty$ à $-\infty$.

**c)** On applique le théorème de la bijection ($0$ est entre les deux limites), puis on encadre par un changement de signe.
$$g(1{,}7) = \dfrac{1}{1{,}7} - \ln 1{,}7, \qquad g(1{,}8) = \dfrac{1}{1{,}8} - \ln 1{,}8$$

Conclusion : $g$ est continue et strictement décroissante de $+\infty$ à $-\infty$ : une unique solution $\alpha$. $g(1{,}7) \approx 0{,}06 > 0$ et $g(1{,}8) \approx -0{,}03 < 0$, donc $1{,}7 < \alpha < 1{,}8$.

**d)** $g$ est strictement décroissante et s'annule en $\alpha$ : elle est positive avant $\alpha$ et négative après.

Conclusion : $g(x) > 0$ sur $]0;\alpha[$, $g(\alpha) = 0$, et $g(x) < 0$ sur $]\alpha;+\infty[$.

**2° a)** On calcule la limite de chaque facteur du produit : il n'y a pas de forme indéterminée. Pour la branche infinie, on divise le premier facteur par $x$ : $\dfrac{x - 1}{x} = 1 - \dfrac{1}{x} \to 1$.

Conclusion : en $0^+$ : $x - 1 \to -1$ et $1 - \ln x \to +\infty$, donc $\lim\limits_{x \to 0^+} f(x) = -\infty$ : la droite $x = 0$ est **asymptote verticale**.

En $+\infty$ : $x - 1 \to +\infty$ et $1 - \ln x \to -\infty$, donc $\lim\limits_{x \to +\infty} f(x) = -\infty$.

$\dfrac{f(x)}{x} = \left(1 - \dfrac{1}{x}\right)(1 - \ln x) \to -\infty$ : **branche parabolique de direction $(Oy)$** en $+\infty$.

**b)** On dérive le produit $uv$ avec $u = x - 1$ ($u' = 1$) et $v = 1 - \ln x$ ($v' = -\dfrac{1}{x}$), puis on simplifie.
$$(x - 1) \times \left(-\dfrac{1}{x}\right) = -1 + \dfrac{1}{x}$$

Conclusion : $f'(x) = (1 - \ln x) + (x - 1) \times \left(-\dfrac{1}{x}\right) = 1 - \ln x - 1 + \dfrac{1}{x} = \dfrac{1}{x} - \ln x = g(x)$.

**c)** Comme $f'(x) = g(x)$, le signe de $f'$ est donné par 1° d) ; les limites viennent de 2° a).

Conclusion :

| $x$ | $0$ | | $\alpha$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | ‖ | $+$ | $0$ | $-$ | |
| $f(x)$ | ‖ $-\infty$ | ↗ | $f(\alpha)$ | ↘ | $-\infty$ |

**3° a)** On ne connaît pas $\alpha$ exactement : on exprime $\ln\alpha$ grâce à $g(\alpha) = 0$, puis on remplace dans $f(\alpha)$.
$$1 - \dfrac{1}{\alpha} = \dfrac{\alpha - 1}{\alpha}$$

Conclusion : $g(\alpha) = 0$ donne $\ln\alpha = \dfrac{1}{\alpha}$, donc $f(\alpha) = (\alpha - 1)\left(1 - \dfrac{1}{\alpha}\right) = \dfrac{(\alpha - 1)^2}{\alpha}$ ($\approx 0{,}33$).

**b)** On résout $f(x) = 0$ : un produit est nul quand l'un de ses facteurs est nul.
$$1 - \ln x = 0 \iff \ln x = 1 \iff x = e$$

Conclusion : $f(x) = 0 \iff x = 1$ ou $\ln x = 1 \iff x = 1$ ou $x = e$ : points $(1;0)$ et $(e;0)$.

**4° a)** On applique le théorème de la bijection sur $I$ : continuité, stricte monotonie (d'après le tableau de variation), et image donnée par $f(\alpha)$ et la limite en $+\infty$.

Conclusion : sur $I = [\alpha;+\infty[$, $h$ est continue et strictement décroissante, de $f(\alpha)$ à $-\infty$ : bijection de $I$ sur $J = ]-\infty;f(\alpha)]$.

**b)** On utilise $\left(h^{-1}\right)'(y_0) = \dfrac{1}{h'(x_0)}$ où $h(x_0) = y_0$, $x_0 \in I$ et $h'(x_0) \neq 0$. D'après 3° b), l'antécédent de $0$ dans $I$ est $e$ (car $1 < \alpha$).
$$\dfrac{1}{\frac{1}{e} - 1} = \dfrac{e}{1 - e}$$

Conclusion : $e > \alpha$ et $h(e) = 0$, avec $h'(e) = g(e) = \dfrac{1}{e} - 1 \neq 0$, donc
$$\left(h^{-1}\right)'(0) = \dfrac{1}{h'(e)} = \dfrac{1}{\frac{1}{e} - 1} = \dfrac{e}{1 - e} \approx -1{,}58.$$

**c)** On trace $\Gamma$ en suivant le tableau de variation. La courbe de la réciproque est la symétrique, par rapport à $y = x$, de la partie de $\Gamma$ sur $[\alpha;+\infty[$ : la tangente horizontale au maximum devient verticale.

Conclusion : $\Gamma$ : asymptote $x = 0$, maximum $(\alpha;f(\alpha)) \approx (1{,}76;0{,}33)$, points $(1;0)$ et $(e;0)$. $\Gamma'$ est la symétrique de la partie de $\Gamma$ sur $[\alpha;+\infty[$ par rapport à $y = x$ : elle part de $(f(\alpha);\alpha)$ avec une tangente verticale et passe par $(0;e)$.

**5° a)** On intègre par parties : $\displaystyle\int_a^b uv' = [uv]_a^b - \int_a^b u'v$. On dérive $\ln x$ ; alors $u'v = \dfrac{1}{x}\left(\dfrac{x^2}{2} - x\right) = \dfrac{x}{2} - 1$.
$$\left[\left(\dfrac{x^2}{2} - x\right)\ln x\right]_1^e = \dfrac{e^2}{2} - e, \qquad \left[\dfrac{x^2}{4} - x\right]_1^e = \dfrac{e^2}{4} - e + \dfrac{3}{4}$$

Conclusion : par parties, avec $u = \ln x$ et $v' = x - 1$ ($u' = \dfrac{1}{x}$, $v = \dfrac{x^2}{2} - x$) :
$$\int_1^e (x - 1)\ln x\,dx = \left[\left(\dfrac{x^2}{2} - x\right)\ln x\right]_1^e - \int_1^e \left(\dfrac{x}{2} - 1\right)dx = \dfrac{e^2}{2} - e - \left[\dfrac{x^2}{4} - x\right]_1^e = \dfrac{e^2 - 3}{4}.$$

**b)** On vérifie le signe de $f$ sur $[1;e]$, puis on développe $f(x) = (x - 1) - (x - 1)\ln x$ pour utiliser a).
$$\int_1^e (x - 1)\,dx = \left[\dfrac{x^2}{2} - x\right]_1^e = \dfrac{e^2}{2} - e + \dfrac{1}{2}$$

Conclusion : sur $[1;e]$, $x - 1 \ge 0$ et $1 - \ln x \ge 0$, donc $f(x) \ge 0$. L'aire vaut
$$\int_1^e (x - 1)\,dx - \int_1^e (x - 1)\ln x\,dx = \left(\dfrac{e^2}{2} - e + \dfrac{1}{2}\right) - \dfrac{e^2 - 3}{4} = \dfrac{e^2 - 4e + 5}{4} \text{ u.a.} \approx 0{,}38 \text{ u.a.}$$
