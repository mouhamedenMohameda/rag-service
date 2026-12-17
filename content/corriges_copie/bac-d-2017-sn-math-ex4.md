**1° a)** En $0^+$, la forme « $+\infty + \infty$ » de $\dfrac{1}{x} - \ln x$ n'est pas indéterminée, mais on peut aussi réduire au même dénominateur et utiliser $\lim\limits_{x \to 0^+} x\ln x = 0$. En $+\infty$, $\dfrac{1}{x} \to 0$ et $-\ln x \to -\infty$.
$$\dfrac{1 - x\ln x}{x} \to \dfrac{1}{0^+} = +\infty$$

Conclusion : $g(x) = \dfrac{1 - x\ln x}{x} + 1$ et $x\ln x \to 0$ en $0^+$, donc $\lim\limits_{x \to 0^+} g(x) = +\infty$. En $+\infty$ : $\lim\limits_{x \to +\infty} g(x) = -\infty$.

**b)** On dérive terme à terme : $\left(\dfrac{1}{x}\right)' = -\dfrac{1}{x^2}$ et $(\ln x)' = \dfrac{1}{x}$. Les deux termes de $g'$ sont négatifs sur $]0;+\infty[$.

| $x$ | $0$ | | $+\infty$ |
|---|---|---|---|
| $g'(x)$ | ‖ | $-$ | |
| $g(x)$ | ‖ $+\infty$ | ↘ | $-\infty$ |

Conclusion : $g'(x) = -\dfrac{1}{x^2} - \dfrac{1}{x} < 0$ : $g$ est strictement décroissante sur $]0;+\infty[$, de $+\infty$ à $-\infty$.

**c)** On applique le théorème de la bijection : continuité, stricte monotonie et limites aux bornes de l'intervalle.

Conclusion : $g$ est continue et strictement décroissante : elle réalise une bijection de $]0;+\infty[$ sur $J = \mathbb{R}$.

**d)** $0$ a un unique antécédent dans $J$. On encadre par un changement de signe, puis on déduit le signe de $g$ de sa décroissance.
$$g(3{,}5) = \dfrac{1}{3{,}5} + 1 - \ln 3{,}5, \qquad g(3{,}6) = \dfrac{1}{3{,}6} + 1 - \ln 3{,}6$$

Conclusion : $0 \in J$ : une unique solution $\alpha$. $g(3{,}5) \approx 0{,}033 > 0$ et $g(3{,}6) \approx -0{,}003 < 0$, donc $3{,}5 < \alpha < 3{,}6$ ($\alpha \approx 3{,}591$).

$g(x) > 0$ sur $]0;\alpha[$, $g(\alpha) = 0$, et $g(x) < 0$ sur $]\alpha;+\infty[$.

**2° a)** On calcule la limite de chaque facteur du produit : il n'y a pas de forme indéterminée. Pour la branche infinie en $+\infty$, on divise par $x$ : $\dfrac{2 - 2x}{x} = \dfrac{2}{x} - 2 \to -2$.

Conclusion : en $0^+$ : $2 - 2x \to 2$ et $\ln x - 2 \to -\infty$, donc $\lim\limits_{x \to 0^+} f(x) = -\infty$ : la droite $x = 0$ est **asymptote verticale**.

En $+\infty$ : $2 - 2x \to -\infty$ et $\ln x - 2 \to +\infty$, donc $\lim\limits_{x \to +\infty} f(x) = -\infty$.

$\dfrac{f(x)}{x} = \left(\dfrac{2}{x} - 2\right)(\ln x - 2) \to -\infty$ : **branche parabolique de direction $(Oy)$** en $+\infty$.

**b)** On dérive le produit $uv$ avec $u = 2 - 2x$ ($u' = -2$) et $v = \ln x - 2$ ($v' = \dfrac{1}{x}$), puis on factorise par $2$.
$$(2 - 2x) \times \dfrac{1}{x} = \dfrac{2}{x} - 2$$

Conclusion : $f'(x) = -2(\ln x - 2) + (2 - 2x) \times \dfrac{1}{x} = -2\ln x + 4 + \dfrac{2}{x} - 2 = 2\left(\dfrac{1}{x} + 1 - \ln x\right) = 2g(x)$.

**c)** Comme $f'(x) = 2g(x)$, le signe de $f'$ est celui de $g$ (question 1° d)). Les limites viennent de 2° a).

Conclusion : $f'(x)$ a le signe de $g(x)$ :

| $x$ | $0$ | | $\alpha$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | ‖ | $+$ | $0$ | $-$ | |
| $f(x)$ | ‖ $-\infty$ | ↗ | $f(\alpha)$ | ↘ | $-\infty$ |

**3° a)** On ne connaît pas $\alpha$ exactement : on exprime $\ln\alpha$ grâce à $g(\alpha) = 0$, puis on remplace dans $f(\alpha)$ en écrivant $2 - 2\alpha = 2(1 - \alpha)$.
$$\dfrac{1}{\alpha} + 1 - \ln\alpha = 0 \iff \ln\alpha = \dfrac{1}{\alpha} + 1$$

Conclusion : $g(\alpha) = 0$ donne $\ln\alpha = \dfrac{1}{\alpha} + 1$, donc $\ln\alpha - 2 = \dfrac{1}{\alpha} - 1 = \dfrac{1 - \alpha}{\alpha}$ et
$$f(\alpha) = 2(1 - \alpha) \times \dfrac{1 - \alpha}{\alpha} = \dfrac{2(1 - \alpha)^2}{\alpha}.$$

(Avec $\alpha \approx 3{,}59$ : $f(\alpha) \approx 3{,}74$.)

**b)** La tangente au point d'abscisse $1$ a pour équation $y = f'(1)(x - 1) + f(1)$, avec $\ln 1 = 0$.
$$f(1) = 0 \times (0 - 2) = 0, \qquad g(1) = 1 + 1 - 0 = 2$$

Conclusion : $f(1) = 0$ et $f'(1) = 2g(1) = 4$ : $T : y = 4(x - 1) = 4x - 4$.

**c)** Un produit est nul quand l'un des facteurs est nul : on résout $2 - 2x = 0$ et $\ln x - 2 = 0$.

Conclusion : $f(x) = 0 \iff x = 1$ ou $\ln x = 2 \iff x = 1$ ou $x = e^2$. Donc $x_B = e^2 \approx 7{,}389$, et $7{,}38 < x_B < 7{,}39$.

**4° a)** **Attention, le sujet contient une erreur :** il demande de prendre $\alpha = 1{,}8$ et $f(\alpha) = 2{,}7$. Ces valeurs contredisent la question 1° d) ($3{,}5 < \alpha < 3{,}6$). Pour le tracé, on utilise les vraies valeurs : $\alpha \approx 3{,}59$ et $f(\alpha) \approx 3{,}74$.

On place d'abord l'asymptote, les points sur l'axe et le maximum, puis on trace $\Gamma$ en suivant le tableau de variation.

Conclusion : on trace l'asymptote $x = 0$, le maximum $(\alpha;f(\alpha)) \approx (3{,}59;3{,}74)$, les points $A(1;0)$ et $B(e^2;0)$, et la tangente $T$ en $A$.

**b)** On fait apparaître $f(x)$ dans l'équation en développant $f(x) - 4(x - 1)$ : les solutions sont alors les abscisses des points communs à $\Gamma$ et à une droite parallèle à $T$. On compte ces solutions avec les variations de $k(x) = (2 - 2x)\ln x$.

Conclusion : $f(x) - 4(x - 1) = (2 - 2x)\ln x - 2(2 - 2x) - 4x + 4 = (2 - 2x)\ln x$, donc
$$(2 - 2x)\ln x = m \iff f(x) = 4x - 4 + m.$$

On cherche les points communs à $\Gamma$ et à la droite $D_m : y = 4x - 4 + m$, parallèle à $T$.

Posons $k(x) = (2 - 2x)\ln x$. Alors $k'(x) = -2\ln x + \dfrac{2}{x} - 2$ et $k''(x) = -\dfrac{2}{x} - \dfrac{2}{x^2} < 0$. Donc $k'$ est décroissante et s'annule en $1$ : $k$ croît sur $]0;1]$, décroît sur $[1;+\infty[$, avec $k(1) = 0$ et $k \to -\infty$ aux deux bornes. Ainsi :
- si $m > 0$ : **aucune solution** ;
- si $m = 0$ : **une solution**, $x = 1$ ($D_0 = T$) ;
- si $m < 0$ : **deux solutions**.

**5° a)** On intègre par parties : $\displaystyle\int_a^b uv' = [uv]_a^b - \int_a^b u'v$. On choisit de dériver $\ln x$ ; alors $u'v = \dfrac{2x - x^2}{x} = 2 - x$.
$$\big[(2x - x^2)\ln x\big]_1^2 = 0 \times \ln 2 - 1 \times 0 = 0$$

Conclusion : par parties, avec $u = \ln x$ et $v' = 2 - 2x$ ($u' = \dfrac{1}{x}$, $v = 2x - x^2$) :
$$\int_1^2 (2 - 2x)\ln x\,dx = \big[(2x - x^2)\ln x\big]_1^2 - \int_1^2 (2 - x)\,dx = 0 - \left[2x - \dfrac{x^2}{2}\right]_1^2 = -\left(2 - \dfrac{3}{2}\right) = -\dfrac{1}{2}.$$

**b)** On étudie le signe de $f$ sur $[1;2]$ (produit de deux facteurs négatifs), puis on développe $f(x) = (2 - 2x)\ln x - 2(2 - 2x)$ pour utiliser a).
$$\big[2x - x^2\big]_1^2 = (4 - 4) - (2 - 1) = -1$$

Conclusion : sur $[1;2]$, $2 - 2x \le 0$ et $\ln x - 2 < 0$, donc $f(x) \ge 0$. L'aire vaut
$$\int_1^2 f(x)\,dx = \int_1^2 (2 - 2x)\ln x\,dx - 2\int_1^2 (2 - 2x)\,dx = -\dfrac{1}{2} - 2\big[2x - x^2\big]_1^2 = -\dfrac{1}{2} + 2 = \dfrac{3}{2} \text{ u.a.}$$
