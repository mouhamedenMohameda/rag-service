**1. a)** On écrit $g(x)$ sous forme factorisée pour $x > 0$, puis on utilise la limite de référence $\lim\limits_{x \to 0^+} x\ln x = 0$, qui donne aussi $x^2\ln x = x \times x\ln x \to 0$. La continuité à droite en $0$ revient à comparer cette limite à $g(0)$.
$$g(x) = 2x^2\ln x - x^2 = x^2(2\ln x - 1)$$

Conclusion : $g(x) = x^2(2\ln x - 1)$ ; $\lim\limits_{x \to 0^+} x^2\ln x = 0$ et $\lim\limits_{x \to 0^+} x^2 = 0$, donc $\lim\limits_{x \to 0^+} g(x) = 0 = g(0)$ : **$g$ est continue à droite de $0$**.

**b)** On forme le taux d'accroissement entre $0$ et $x > 0$, on simplifie par $x$, puis on réutilise $\lim\limits_{x \to 0^+} x\ln x = 0$. Une limite finie de ce taux donne la dérivabilité à droite et le coefficient directeur de la demi-tangente.
$$\dfrac{g(x) - g(0)}{x - 0} = \dfrac{2x^2\ln x - x^2}{x} = 2x\ln x - x$$

Conclusion : pour $x > 0$ : $\dfrac{g(x) - g(0)}{x} = 2x\ln x - x \to 0$. Interprétation : $g$ est dérivable à droite en $0$ avec $g'_d(0) = 0$ : $(C)$ admet à l'origine une **demi-tangente horizontale**.

**c)** En $+\infty$, $\ln x \to +\infty$, donc le facteur $2\ln x - 1$ tend vers $+\infty$ : il n'y a pas de forme indéterminée. Le rapport $\dfrac{g(x)}{x}$ se simplifie par $x$ ; une limite infinie de ce rapport donne une branche parabolique de direction $(Oy)$.
$$\dfrac{g(x)}{x} = \dfrac{x^2(2\ln x - 1)}{x} = x(2\ln x - 1)$$

Conclusion : $g(x) = x^2(2\ln x - 1) \to +\infty$ quand $x \to +\infty$ ; $\dfrac{g(x)}{x} = x(2\ln x - 1) \to +\infty$ : $(C)$ admet en $+\infty$ une **branche parabolique de direction $(Oy)$**.

**2. a)** Sur $]0;+\infty[$, on dérive $2x^2\ln x$ comme un produit, avec $(uv)' = u'v + uv'$, $u = 2x^2$ et $v = \ln x$, puis on dérive $-x^2$.
$$u' = 4x, \qquad v' = \dfrac{1}{x}, \qquad (2x^2\ln x)' = 4x\ln x + 2x$$

Conclusion : $g'(x) = 4x\ln x + 2x^2 \times \dfrac{1}{x} - 2x = 4x\ln x$.

**b)** Pour $x > 0$, le facteur $4x$ est strictement positif : le signe de $g'(x)$ est celui de $\ln x$, qui s'annule en $x = 1$. On calcule la valeur du minimum et on reporte $g(0) = 0$ et la limite du 1. c).
$$g(1) = 2 \times 1^2 \times \ln 1 - 1^2 = 0 - 1 = -1$$

Conclusion : pour $x > 0$, $g'(x)$ a le signe de $\ln x$ : négatif sur $]0;1[$, positif sur $]1;+\infty[$. $g(1) = -1$.

| $x$ | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $g'(x)$ | | $-$ | $0$ | $+$ | |
| $g(x)$ | $0$ | $\searrow$ | $-1$ | $\nearrow$ | $+\infty$ |

**3. a)** On applique le théorème de la bijection : une fonction continue et strictement monotone sur un intervalle réalise une bijection de cet intervalle sur l'intervalle image. D'après le tableau du 2. b), $h$ est strictement croissante sur $[1;+\infty[$ ; l'image est délimitée par $h(1)$ et la limite en $+\infty$.
$$h(1) = g(1) = -1, \qquad \lim\limits_{x \to +\infty} h(x) = +\infty$$

Conclusion : $h$ est continue et strictement croissante sur $I = [1;+\infty[$ : c'est une bijection de $I$ sur $J = [h(1)\,;\lim\limits_{+\infty} h[ = [-1\,;+\infty[$.

**b)** La réciproque d'une bijection strictement croissante est strictement croissante, sur l'intervalle $J$, et elle échange les rôles des bornes : $h(1) = -1$ donne $h^{-1}(-1) = 1$.

Conclusion : $h^{-1}$ est définie sur $J$, strictement croissante, de $h^{-1}(-1) = 1$ vers $+\infty$.

| $x$ | $-1$ | | $+\infty$ |
|---|---|---|---|
| $h^{-1}(x)$ | $1$ | $\nearrow$ | $+\infty$ |

**4. a)** Ici l'équation se résout exactement : sur $I$, $x^2 \neq 0$, donc un produit nul impose $2\ln x - 1 = 0$. On encadre ensuite la solution obtenue (on peut aussi l'obtenir par le théorème des valeurs intermédiaires, car $0 \in J$ et $h$ est une bijection).
$$x^2(2\ln x - 1) = 0 \iff 2\ln x - 1 = 0 \iff \ln x = \dfrac{1}{2} \iff x = e^{1/2} = \sqrt{e}$$

Conclusion : sur $I$, $g(x) = x^2(2\ln x - 1) = 0 \iff \ln x = \dfrac{1}{2} \iff x = \sqrt{e}$ ($x \neq 0$). **$\alpha = \sqrt{e} \approx 1{,}6487$**, et bien $1{,}6 < \alpha < 1{,}7$. (On peut aussi le voir par $g(1{,}6) \approx -0{,}15 < 0 < g(1{,}7) \approx 0{,}18$ et la stricte croissance de $g$ sur $I$.)

**b)** On place les points remarquables trouvés : l'origine avec sa demi-tangente horizontale, le minimum en $x = 1$, l'intersection avec $(Ox)$ en $\alpha$, et la branche parabolique en $+\infty$. Les courbes d'une bijection et de sa réciproque sont symétriques par rapport à la droite $y = x$.

Conclusion : construction : $(C)$ part de l'origine (demi-tangente horizontale), descend au minimum $(1\,;-1)$ puis remonte en coupant $(Ox)$ en $A(\sqrt{e}\,;0)$ ; $(C')$ est la symétrique de la partie de $(C)$ sur $[1;+\infty[$ par rapport à la droite $y = x$.

**5. a)** On intègre par parties, $\displaystyle\int_a^b u v' = [uv]_a^b - \int_a^b u'v$, en dérivant le logarithme pour le faire disparaître.
$$u = \ln x, \quad u' = \dfrac{1}{x}, \qquad v' = 2x^2, \quad v = \dfrac{2x^3}{3}$$
$$\left[\dfrac{2x^3}{3}\ln x\right]_1^2 = \dfrac{16}{3}\ln 2 - 0, \qquad \int_1^2 \dfrac{2x^2}{3}\,dx = \left[\dfrac{2x^3}{9}\right]_1^2 = \dfrac{16 - 2}{9} = \dfrac{14}{9}$$

Conclusion : par parties ($u = \ln x$, $v' = 2x^2$, $v = \dfrac{2x^3}{3}$) :
$$\int_1^2 2x^2\ln x\,dx = \left[\dfrac{2x^3}{3}\ln x\right]_1^2 - \int_1^2 \dfrac{2x^2}{3}\,dx = \dfrac{16}{3}\ln 2 - \dfrac{14}{9}.$$

**b)** L'aire entre deux courbes sur $[1;2]$ est l'intégrale de « courbe du dessus moins courbe du dessous » ; il faut donc d'abord établir la position de $(C)$ par rapport à $y = x$. On étudie $d(x) = g(x) - x$ : une fonction convexe sur un segment reste sous la corde qui joint ses extrémités, donc elle est négative si elle l'est aux deux bouts.
$$d'(x) = 4x\ln x - 1, \qquad d''(x) = 4\ln x + 4 > 0 \text{ sur } [1;2]$$
$$\int_1^2 (x + x^2)\,dx = \left[\dfrac{x^2}{2} + \dfrac{x^3}{3}\right]_1^2 = \left(2 + \dfrac{8}{3}\right) - \left(\dfrac{1}{2} + \dfrac{1}{3}\right) = \dfrac{23}{6}, \qquad \dfrac{23}{6} + \dfrac{14}{9} = \dfrac{69 + 28}{18} = \dfrac{97}{18}$$

Conclusion : sur $[1;2]$, $g(x) - x = 2x^2\ln x - x^2 - x$ est convexe (sa dérivée seconde $4\ln x + 4$ est positive), négative en $x = 1$ ($-2$) et en $x = 2$ ($8\ln 2 - 6 \approx -0{,}46$) : donc $g(x) < x$ sur $[1;2]$ et la courbe $(C)$ est sous la droite $y = x$. L'aire est
$$\mathcal{A} = \int_1^2 \left(x - g(x)\right)dx = \int_1^2 (x + x^2)\,dx - \int_1^2 2x^2\ln x\,dx = \dfrac{23}{6} - \left(\dfrac{16}{3}\ln 2 - \dfrac{14}{9}\right) = \dfrac{97}{18} - \dfrac{16}{3}\ln 2 \approx 1{,}69 \text{ unité d'aire}.$$
