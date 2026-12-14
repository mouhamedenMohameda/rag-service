On note $L = \ln(x + 1)$.

**1.** On étudie chaque terme séparément ; en $+\infty$ on factorise par $L$ pour lever la forme $\infty-\infty$.

En $-1^+$ : $x+1\to0^+$, donc $L \to -\infty$ ; $(x + 1)L \to 0$ (limite de référence $t\ln t\to0$ en $0^+$) et $L^2 \to +\infty$, donc $f(x) \to 1+0-\infty=-\infty$.

Conclusion : $\lim_{x\to-1^+}f(x)=-\infty$ ; la droite $x = -1$ est **asymptote verticale**.

En $+\infty$ : $f(x) = 1 + L(x + 1 - L)$ ; $L \to +\infty$ et $x + 1 - L = (x+1)\left(1-\dfrac{L}{x+1}\right) \to +\infty$ (car $\dfrac{L}{x + 1} \to 0$, croissances comparées), donc $f(x) \to +\infty$.

Pour la direction de la branche infinie, on divise par $x$ :
$$\dfrac{f(x)}{x} = \dfrac{1}{x} + \dfrac{x + 1}{x}L - \dfrac{L^2}{x}.$$
$\dfrac{L^2}{x} \to 0$ (croissances comparées) et $\dfrac{x + 1}{x}L \to 1\times(+\infty)=+\infty$, donc $\dfrac{f(x)}{x} \to +\infty$.

Conclusion : $\lim_{+\infty}f=+\infty$ et $\lim_{+\infty}\dfrac{f(x)}{x}=+\infty$ : **branche parabolique de direction $(Oy)$**.

**2. a)** $v(x)$ est un produit de deux facteurs ; on étudie le signe de chacun sur chaque intervalle.

Sur $]-1;0[$ : $x < 0$ et $0<x + 1 < 1$, donc $\ln(x + 1) < 0$ : le produit de deux négatifs donne $v(x) > 0$. Sur $]0;+\infty[$ : $x > 0$ et $x+1>1$ donc $\ln(x + 1) > 0$ : $v(x) > 0$. (Et $v(0) = 0$.)

Conclusion : $v$ est positive sur $]-1;0[$ et sur $]0;+\infty[$.

**b)** On étudie le signe de $u'$, puis on utilise le minimum de $u$ :
$$u'(x) = 1 - \dfrac{1}{x + 1} = \dfrac{x}{x + 1},$$
du signe de $x$ car $x+1>0$ : $u$ décroît sur $]-1;0]$ et croît sur $[0;+\infty[$, de minimum $u(0) = 1 - \ln 1 = 1 > 0$.

Conclusion : $u(x)\geq u(0)=1$, donc $u(x) > 0$ sur $]-1;+\infty[$.

**c)** On dérive $f$ terme à terme : $\big((x+1)L\big)'=L+(x+1)\cdot\dfrac{1}{x+1}$ (produit) et $(L^2)'=2L\cdot\dfrac{1}{x+1}$ ; puis on réduit au même dénominateur :
$$f'(x) = L + (x + 1)\dfrac{1}{x + 1} - \dfrac{2L}{x + 1} = \dfrac{(x + 1)L + (x + 1) - 2L}{x + 1} = \dfrac{x + 1 + (x - 1)L}{x + 1}.$$

Or $u(x) + v(x) = x + 1 - L + xL = x + 1 + (x - 1)L$.

Conclusion : $f'(x) = \dfrac{u(x) + v(x)}{x + 1}$.

**d)** Le signe de $f'$ découle de b) et a) : $u > 0$, $v \ge 0$ et $x + 1 > 0$, donc $f'(x) > 0$. Valeur utile : $f(0) = 1 + 0 - 0 = 1$.

| $x$ | $-1$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | | $+$ | |
| $f(x)$ | ‖ $-\infty$ | ↗ | $1$ | ↗ | $+\infty$ |

Conclusion : $f$ est strictement croissante sur $]-1;+\infty[$.

**3.** On applique le théorème de la bijection (continuité et stricte monotonie), l'image étant l'intervalle des limites aux bornes.

Conclusion : $f$ est continue et strictement croissante sur $I$, de $-\infty$ à $+\infty$ : bijection de $I$ sur $J = \mathbb{R}$.

**4. a)** On calcule $g'=f'-1$ avec l'expression trouvée en 2. c) :
$$g'(x) = f'(x) - 1 = \dfrac{x + 1 + (x - 1)L - (x + 1)}{x + 1} = \dfrac{(x - 1)\ln(x + 1)}{x + 1}.$$

Le dénominateur est positif ; on étudie le signe du produit $(x-1)L$ :
- Sur $]-1;0[$ : $x - 1 < 0$ et $L < 0$ : $g' > 0$.
- Sur $]0;1[$ : $x - 1 < 0$ et $L > 0$ : $g' < 0$.
- Sur $]1;+\infty[$ : $g' > 0$.

Valeurs : $g(0) = 1$ et $g(1) = 1 + 2\ln 2 - (\ln 2)^2 - 1 = \ln 2\,(2 - \ln 2) > 0$ (car $0<\ln2<2$). Sur $[0;+\infty[$, le minimum de $g$ est $g(1)$, donc $g \ge g(1) > 0$ : pas de solution. Sur $]-1;0]$, $g$ est continue et strictement croissante, de $-\infty$ (car $f\to-\infty$ en $-1^+$) à $1$ : comme $0\in]-\infty;1]$, il y a une unique solution.

Conclusion : $g$ croît sur $]-1;0]$, décroît sur $[0;1]$, croît sur $[1;+\infty[$ ; l'équation $g(x)=0$ a une unique solution $\alpha$ sur $I$, et $\alpha\in]-1;0[$.

**b)** On encadre $\alpha$ par le changement de signe de $g$ (théorème des valeurs intermédiaires sur $[-0{,}7;-0{,}6]$, où $g$ est strictement croissante). Avec $\ln0{,}3\approx-1{,}204$ et $\ln0{,}4\approx-0{,}916$ :
$$g(-0{,}7) = 1 + 0{,}3\ln 0{,}3 - (\ln 0{,}3)^2 + 0{,}7 \approx -0{,}11 < 0,\qquad g(-0{,}6) = 1 + 0{,}4\ln 0{,}4 - (\ln 0{,}4)^2 + 0{,}6 \approx 0{,}39 > 0,$$
donc $-0{,}7 < \alpha < -0{,}6$.

La position de $(C)$ par rapport à $\Delta$ est donnée par le signe de $g(x)=f(x)-x$, qui découle des variations de a).

Conclusion : $g(x) < 0$ sur $]-1;\alpha[$ : $(C)$ est **au-dessous** de $\Delta$ ; $g(x) > 0$ sur $]\alpha;+\infty[$ : $(C)$ est **au-dessus** de $\Delta$ ; ils se coupent en $(\alpha;\alpha)$.

**5.** On trace d'abord $\Delta$ et $(C)$ avec ses éléments remarquables, puis $(C')$ par symétrie d'axe $\Delta$ (la courbe d'une réciproque est la symétrique de celle de la fonction).

Conclusion : $(C)$ : asymptote $x = -1$, passe par $(0;1)$ et $(\alpha;\alpha)$, branche parabolique verticale. $(C')$ est la symétrique de $(C)$ par rapport à $\Delta$ : asymptote horizontale $y = -1$ en $-\infty$, passe par $(1;0)$ et $(\alpha;\alpha)$, branche parabolique de direction $(Ox)$.
