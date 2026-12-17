**1° a)** En $-\infty$, on développe pour faire apparaître la limite de référence $\lim\limits_{x \to -\infty} xe^x = 0$ ainsi que $\lim\limits_{x \to -\infty} e^x = 0$. En $+\infty$, il n'y a pas de forme indéterminée : produit de deux termes qui tendent vers $+\infty$.
$$\lim\limits_{x \to +\infty} (2x - 2) = +\infty, \qquad \lim\limits_{x \to +\infty} e^x = +\infty$$

Conclusion : en $-\infty$ : $(2x - 2)e^x = 2xe^x - 2e^x \to 0$, donc $\lim\limits_{x \to -\infty} h(x) = -2$. En $+\infty$ : $\lim\limits_{x \to +\infty} h(x) = +\infty$.

**b)** On dérive le produit $(2x - 2)e^x$ avec $(uv)' = u'v + uv'$, puis on factorise par $e^x$ ; comme $e^x > 0$, le signe de $h'$ est celui de $x$.
$$u = 2x - 2,\ u' = 2, \qquad v = e^x,\ v' = e^x, \qquad h(0) = -2 \times 1 - 2$$

Conclusion : $h'(x) = 2e^x + (2x - 2)e^x = 2xe^x$, du signe de $x$. $h(0) = -4$.

| $x$ | $-\infty$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $h'(x)$ | | $-$ | $0$ | $+$ | |
| $h(x)$ | $-2$ | ↘ | $-4$ | ↗ | $+\infty$ |

**c)** Sur $]-\infty;0]$, on lit dans le tableau que $h$ reste négative. Sur $[0;+\infty[$, on applique le théorème des valeurs intermédiaires à une fonction continue et strictement croissante, puis on encadre $\alpha$.
$$e^{1{,}2} \approx 3{,}32, \qquad e^{1{,}3} \approx 3{,}67$$

Conclusion : sur $]-\infty;0]$, $h(x) < -2 < 0$ : pas de solution. Sur $[0;+\infty[$, $h$ croît strictement de $-4$ à $+\infty$ : une seule solution $\alpha$.

$h(1{,}2) = 0{,}4e^{1{,}2} - 2 \approx -0{,}67 < 0$ et $h(1{,}3) = 0{,}6e^{1{,}3} - 2 \approx 0{,}20 > 0$, donc $1{,}2 < \alpha < 1{,}3$ ($\alpha \approx 1{,}28$).

**d)** On combine le tableau de variation et la question c) : $h$ est négative sur $]-\infty;0]$, puis croissante sur $[0;+\infty[$ et nulle en $\alpha$.

Conclusion : $h(x) < 0$ sur $]-\infty;\alpha[$, $h(\alpha) = 0$, et $h(x) > 0$ sur $]\alpha;+\infty[$.

**2° a)** En $+\infty$, $f$ est le produit de deux facteurs qui tendent vers $+\infty$. Pour $\dfrac{f(x)}{x}$, on divise le premier facteur par $x$. Une limite infinie de $\dfrac{f(x)}{x}$ donne une branche parabolique de direction $(Oy)$.
$$\dfrac{2x - 4}{x} = 2 - \dfrac{4}{x} \xrightarrow[x \to +\infty]{} 2, \qquad e^x - 1 \xrightarrow[x \to +\infty]{} +\infty$$

Conclusion : $\lim\limits_{x \to +\infty} f(x) = +\infty$ et $\dfrac{f(x)}{x} = \left(2 - \dfrac{4}{x}\right)(e^x - 1) \to +\infty$ : **branche parabolique de direction $(Oy)$** en $+\infty$.

**b)** On calcule la limite de chaque facteur, puis on développe $f(x) = (2x - 4)e^x - (2x - 4)$ pour étudier $f(x) - (-2x + 4)$. Le signe de cette différence donne la position relative ($e^x > 0$).
$$(2x - 4)e^x = 2xe^x - 4e^x \xrightarrow[x \to -\infty]{} 0 - 0$$

Conclusion : en $-\infty$ : $2x - 4 \to -\infty$ et $e^x - 1 \to -1$, donc $\lim\limits_{x \to -\infty} f(x) = +\infty$.

$f(x) - (-2x + 4) = (2x - 4)e^x \to 0$ : $(\Delta) : y = -2x + 4$ est **asymptote oblique** en $-\infty$.

Cette différence a le signe de $x - 2$ : $\Gamma$ est au-dessous de $(\Delta)$ sur $]-\infty;2[$, au-dessus sur $]2;+\infty[$, et elles se coupent en $(2;0)$.

**3° a)** On dérive le produit $(2x - 4)(e^x - 1)$ avec $(uv)' = u'v + uv'$, puis on regroupe les termes en $e^x$.
$$u' = 2, \qquad v' = e^x, \qquad 2e^x + (2x - 4)e^x = (2x - 2)e^x$$

Conclusion : $f'(x) = 2(e^x - 1) + (2x - 4)e^x = (2x - 2)e^x - 2 = h(x)$.

**b)** Comme $f' = h$, le signe de $f'$ est donné par la question 1° d) ; les limites viennent des questions 2° a) et 2° b).

Conclusion :

| $x$ | $-\infty$ | | $\alpha$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $+\infty$ | ↘ | $f(\alpha)$ | ↗ | $+\infty$ |

**c)** On utilise $h(\alpha) = 0$ pour exprimer $e^\alpha$ sans exponentielle, puis on remplace dans $f(\alpha)$ et on réduit au même dénominateur.
$$(2\alpha - 2)e^\alpha = 2 \iff (\alpha - 1)e^\alpha = 1, \qquad \dfrac{1}{\alpha - 1} - 1 = \dfrac{1 - (\alpha - 1)}{\alpha - 1}, \qquad (2\alpha - 4)(2 - \alpha) = -2(\alpha - 2)^2$$

Conclusion : $h(\alpha) = 0$ donne $e^\alpha = \dfrac{1}{\alpha - 1}$ (car $\alpha \neq 1$), donc
$$f(\alpha) = (2\alpha - 4)\left(\dfrac{1}{\alpha - 1} - 1\right) = (2\alpha - 4) \times \dfrac{2 - \alpha}{\alpha - 1} = -\dfrac{2(\alpha - 2)^2}{\alpha - 1}.$$

(Numériquement, $f(\alpha) \approx -3{,}74$.)

**4° a)** L'intersection avec l'axe des ordonnées s'obtient en calculant $f(0)$ ; celle avec l'axe des abscisses en résolvant $f(x) = 0$ (un produit est nul si l'un des facteurs est nul).
$$2x - 4 = 0 \iff x = 2, \qquad e^x - 1 = 0 \iff e^x = e^0 \iff x = 0$$

Conclusion : $f(0) = -4 \times 0 = 0$ : $\Gamma$ passe par $O$. $f(x) = 0 \iff x = 2$ ou $e^x = 1 \iff x = 2$ ou $x = 0$ : points $O(0;0)$ et $(2;0)$.

**b)** On rassemble l'asymptote, la position relative, le tableau de variation et les points d'intersection avec les axes.

Conclusion : on trace $(\Delta)$, le minimum $(\alpha;f(\alpha))$ — avec la valeur conseillée $\alpha \approx 1{,}3$, on a $f(1{,}3) \approx -3{,}74$ —, les points $O$ et $(2;0)$, et la branche parabolique verticale en $+\infty$.
