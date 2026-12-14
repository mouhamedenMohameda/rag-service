**I. 1.** On dérive $u$ sur $]0;+\infty[$ avec $(\ln x)' = \dfrac{1}{x}$, puis on met la dérivée au même dénominateur : comme $x > 0$, son signe est celui de $2x - 1$. Pour la limite en $+\infty$, on factorise par $x$ et on utilise $\lim\limits_{x \to +\infty} \dfrac{\ln x}{x} = 0$.
$$u'(x) = 2 - \dfrac{1}{x} = \dfrac{2x - 1}{x}, \qquad 2x - 1 = 0 \iff x = \dfrac{1}{2}, \qquad -\ln\dfrac{1}{2} = \ln 2$$

Conclusion : $u'(x) = 2 - \dfrac{1}{x} = \dfrac{2x - 1}{x}$ : négative sur $\left]0;\dfrac{1}{2}\right[$, positive sur $\left]\dfrac{1}{2};+\infty\right[$. $u\left(\dfrac{1}{2}\right) = 1 - 1 - \ln\dfrac{1}{2} = \ln 2$.

$\lim\limits_{x \to 0^+} u(x) = +\infty$ (car $-\ln x \to +\infty$) et $\lim\limits_{x \to +\infty} u(x) = +\infty$ (car $u(x) = x\left(2 - \frac{1}{x} - \frac{\ln x}{x}\right)$).

| $x$ | $0$ | | $\frac{1}{2}$ | | $+\infty$ |
|---|---|---|---|---|---|
| $u'(x)$ | ‖ | $-$ | $0$ | $+$ | |
| $u(x)$ | ‖ $+\infty$ | ↘ | $\ln 2$ | ↗ | $+\infty$ |

**2.** D'après le tableau, $u$ admet un minimum en $\dfrac{1}{2}$ : toute valeur de $u$ est supérieure ou égale à ce minimum, qui est strictement positif.
$$\ln 2 \approx 0{,}69 > 0$$

Conclusion : le minimum de $u$ est $\ln 2 > 0$, donc $u(x) > 0$ sur $]0;+\infty[$.

**II. 1. a)** On utilise la limite de référence $\lim\limits_{x \to 0^+} x\ln x = 0$ ; les autres termes ont une limite immédiate. La continuité à droite en $0$ revient à comparer cette limite à $g(0)$.
$$\lim\limits_{x \to 0^+} x^2 = 0, \qquad \lim\limits_{x \to 0^+} (x^2 - 2 - x\ln x) = 0 - 2 - 0$$

Conclusion : $\lim\limits_{x \to 0^+} x\ln x = 0$, donc $\lim\limits_{x \to 0^+} g(x) = -2 = g(0)$ : $g$ est continue à droite en $0$.

**b)** On forme le taux d'accroissement entre $0$ et $x > 0$ : les $-2$ se simplifient, puis on divise par $x$. Une limite infinie de ce taux signifie que $g$ n'est pas dérivable en $0$ et que la courbe a une demi-tangente verticale.
$$g(x) - g(0) = x^2 - 2 - x\ln x + 2 = x^2 - x\ln x, \qquad \lim\limits_{x \to 0^+} (-\ln x) = +\infty$$

Conclusion : $\dfrac{g(x) - g(0)}{x} = \dfrac{x^2 - x\ln x}{x} = x - \ln x \to +\infty$ quand $x \to 0^+$ : $g$ n'est pas dérivable à droite en $0$, et $(C)$ a au point $(0;-2)$ une **demi-tangente verticale**.

**c)** En $+\infty$, $x^2 - x\ln x$ est une forme indéterminée : on factorise par $x$. Le facteur $x - \ln x$ tend vers $+\infty$ car $x - \ln x = x\left(1 - \dfrac{\ln x}{x}\right)$ et $\dfrac{\ln x}{x} \to 0$.
$$x - \ln x = x\left(1 - \dfrac{\ln x}{x}\right) \xrightarrow[x \to +\infty]{} +\infty$$

Conclusion : $g(x) = x\left(x - \dfrac{2}{x} - \ln x\right)$ et $x - \ln x \to +\infty$, donc $\lim\limits_{x \to +\infty} g(x) = +\infty$ et $\dfrac{g(x)}{x} = x - \ln x - \dfrac{2}{x} \to +\infty$ : **branche parabolique de direction $(Oy)$** en $+\infty$.

**2. a)** On dérive $x\ln x$ comme un produit, $(uv)' = u'v + uv'$, et on reconnaît la fonction de la partie I. Son signe a été établi en I. 2.
$$(x\ln x)' = 1 \times \ln x + x \times \dfrac{1}{x} = \ln x + 1, \qquad g'(x) = 2x - (\ln x + 1)$$

Conclusion : $g'(x) = 2x - \ln x - 1 = u(x) > 0$ : $g$ est strictement croissante sur $[0;+\infty[$.

| $x$ | $0$ | | $+\infty$ |
|---|---|---|---|
| $g'(x)$ | | $+$ | |
| $g(x)$ | $-2$ | ↗ | $+\infty$ |

**b)** La tangente au point d'abscisse $1$ a pour équation $y = g'(1)(x - 1) + g(1)$. On calcule les deux valeurs avec $\ln 1 = 0$.
$$g(1) = 1 - 2 - 0 = -1, \qquad g'(1) = 2 - 0 - 1 = 1, \qquad y = 1 \times (x - 1) - 1$$

Conclusion : $g(1) = -1$ et $g'(1) = u(1) = 1$ : $(T) : y = x - 2$.

**c)** On applique le théorème de la bijection : $g$ est continue et strictement croissante sur $[0;+\infty[$ et $0$ est compris entre $g(0) = -2$ et $+\infty$. Pour l'encadrement, on vérifie que $g(1{,}7)$ et $g(1{,}8)$ sont de signes contraires.
$$g(1{,}7) = 2{,}89 - 2 - 1{,}7\ln 1{,}7, \qquad g(1{,}8) = 3{,}24 - 2 - 1{,}8\ln 1{,}8$$

Conclusion : $g$ est continue et strictement croissante de $-2$ à $+\infty$ : elle s'annule une seule fois, en $\alpha$. $g(1{,}7) \approx -0{,}01 < 0$ et $g(1{,}8) \approx 0{,}18 > 0$, donc $1{,}7 < \alpha < 1{,}8$.

**d)** Un point d'inflexion correspond à une dérivée seconde qui s'annule en changeant de signe. Ici $g' = u$, donc $g'' = u'$, déjà étudiée en I. 1. On calcule ensuite l'ordonnée, avec $\ln\dfrac{1}{2} = -\ln 2$.
$$g''(x) = u'(x), \qquad -\dfrac{1}{2}\ln\dfrac{1}{2} = \dfrac{\ln 2}{2}, \qquad \dfrac{1}{4} - 2 = -\dfrac{7}{4}$$

Conclusion : $g''(x) = u'(x) = \dfrac{2x - 1}{x}$ s'annule en $\dfrac{1}{2}$ en changeant de signe : $B\left(\dfrac{1}{2};g\left(\dfrac{1}{2}\right)\right)$ est un point d'inflexion, avec
$$g\left(\dfrac{1}{2}\right) = \dfrac{1}{4} - 2 - \dfrac{1}{2}\ln\dfrac{1}{2} = -\dfrac{7}{4} + \dfrac{\ln 2}{2} \approx -1{,}40.$$

**3.** On rassemble les éléments trouvés : le point de départ $(0;-2)$ et sa demi-tangente, le point d'inflexion $B$, la tangente $(T)$ en $(1;-1)$, l'intersection $A$ avec $(Ox)$ et la branche infinie.

Conclusion : $(C)$ part de $(0;-2)$ avec une demi-tangente verticale, passe par le point d'inflexion $B$, par $(1;-1)$ où la tangente est $(T)$, coupe l'axe en $A(\alpha;0)$, puis a une branche parabolique verticale.
