**1° a)** On repère le facteur commun $x + 1$ dans les deux termes et on le met en facteur : $(x + 1)^2 = (x + 1) \times (x + 1)$.

Conclusion : $(x + 1)^2\ln(x + 1) - (x + 1) = (x + 1)\big[(x + 1)\ln(x + 1) - 1\big]$ (mise en facteur de $x + 1$).

**b)** On utilise la forme factorisée de a) et la limite donnée : le crochet a une limite finie, et le facteur $x + 1$ tend vers $0$. Pour le quotient, on simplifie d'abord par $x + 1$.
$$\dfrac{f(x)}{x + 1} = (x + 1)\ln(x + 1) - 1$$

Conclusion : quand $x \to -1^+$ : $(x + 1)\ln(x + 1) \to 0$, donc $(x + 1)\ln(x + 1) - 1 \to -1$ et $x + 1 \to 0$. D'où
$$\lim\limits_{x \to -1^+} f(x) = 0 \qquad \text{et} \qquad \lim\limits_{x \to -1^+} \dfrac{f(x)}{x + 1} = \lim\limits_{x \to -1^+}\big[(x + 1)\ln(x + 1) - 1\big] = -1.$$

**c)** Continuité à droite : la limite à droite doit être égale à $f(-1)$. Dérivabilité à droite : le taux d'accroissement $\dfrac{f(x) - f(-1)}{x - (-1)}$ doit avoir une limite finie, qui est le nombre dérivé à droite.

Conclusion : $\lim\limits_{x \to -1^+} f(x) = 0 = f(-1)$ : $f$ est continue à droite en $-1$.

$\dfrac{f(x) - f(-1)}{x - (-1)} = \dfrac{f(x)}{x + 1} \to -1$ : $f$ est dérivable à droite en $-1$, avec $f'_d(-1) = -1$. La courbe a au point $(-1;0)$ une demi-tangente de coefficient directeur $-1$.

**d)** En $+\infty$, $x + 1 \to +\infty$ et $\ln(x + 1) \to +\infty$ : le crochet tend vers $+\infty$. Pour la branche, on divise par $x$, avec $\dfrac{x + 1}{x} \to 1$.

Conclusion : $\lim\limits_{x \to +\infty} f(x) = +\infty$ et $\dfrac{f(x)}{x} = \dfrac{x + 1}{x}\big[(x + 1)\ln(x + 1) - 1\big] \to +\infty$ : **branche parabolique de direction $(Oy)$** en $+\infty$.

**2° a)** On dérive $(x + 1)^2\ln(x + 1)$ comme un produit $uv$, avec $u = (x + 1)^2$ ($u' = 2(x + 1)$) et $v = \ln(x + 1)$ ($v' = \dfrac{1}{x + 1}$) ; la dérivée de $-(x + 1)$ vaut $-1$.
$$(x + 1)^2 \times \dfrac{1}{x + 1} = x + 1, \qquad (x + 1) - 1 = x$$

Conclusion : $f'(x) = 2(x + 1)\ln(x + 1) + (x + 1)^2 \times \dfrac{1}{x + 1} - 1 = 2(x + 1)\ln(x + 1) + x$.

**b)** $f'(x)$ est la somme de deux termes qui ont tous deux le signe de $x$ : on étudie les deux cas $-1 < x < 0$ et $x > 0$, en comparant $x + 1$ à $1$ pour le signe du logarithme.
$$\ln(x + 1) < 0 \iff 0 < x + 1 < 1, \qquad f'(0) = 2 \times 1 \times \ln 1 + 0$$

Conclusion : pour $-1 < x < 0$ : $0 < x + 1 < 1$, donc $\ln(x + 1) < 0$ et $2(x + 1)\ln(x + 1) < 0$. De plus $x < 0$, donc $f'(x) < 0$.

Pour $x > 0$ : $\ln(x + 1) > 0$ et $x > 0$, donc $f'(x) > 0$. Et $f'(0) = 0$.

**c)** On calcule la valeur au minimum, puis on reprend les limites de 1°.
$$f(0) = 1^2 \times \ln 1 - 1$$

Conclusion : $f(0) = -1$.

| $x$ | $-1$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $0$ | ↘ | $-1$ | ↗ | $+\infty$ |

**3° a)** On applique le théorème de la bijection : continuité, stricte monotonie sur $[0;+\infty[$, et image donnée par $g(0)$ et la limite en $+\infty$.

Conclusion : sur $[0;+\infty[$, $g$ est continue et strictement croissante : bijection de $[0;+\infty[$ sur $J = [-1;+\infty[$.

**b)** $0$ appartient à $J$, donc il a un unique antécédent ; on l'encadre par un changement de signe en utilisant la forme factorisée.
$$g(0{,}7) = 1{,}7\,(1{,}7\ln 1{,}7 - 1), \qquad g(0{,}8) = 1{,}8\,(1{,}8\ln 1{,}8 - 1)$$

Conclusion : $0 \in J$ : une unique solution $\alpha$. $g(0{,}7) \approx -0{,}17 < 0$ et $g(0{,}8) \approx 0{,}10 > 0$, donc $0{,}7 \le \alpha \le 0{,}8$ ($\alpha \approx 0{,}763$).

**c)** On ne connaît pas $\alpha$ exactement : la forme factorisée de $g(\alpha) = 0$ donne la valeur de $(\alpha + 1)\ln(\alpha + 1)$, qu'on remplace dans $g'(\alpha)$. Puis $\left(g^{-1}\right)'(0) = \dfrac{1}{g'(\alpha)}$ car $g(\alpha) = 0$ et $g'(\alpha) \neq 0$.
$$(\alpha + 1)\big[(\alpha + 1)\ln(\alpha + 1) - 1\big] = 0, \qquad \dfrac{1}{2{,}763} \approx 0{,}36$$

Conclusion : $g(\alpha) = 0$ et $\alpha + 1 \neq 0$, donc $(\alpha + 1)\ln(\alpha + 1) = 1$. Alors $g'(\alpha) = 2 \times 1 + \alpha = \alpha + 2$, et
$$\left(g^{-1}\right)'(0) = \dfrac{1}{g'(\alpha)} = \dfrac{1}{\alpha + 2} \approx 0{,}36.$$

**4°** On trace $(C)$ en suivant le tableau de variation et la demi-tangente de 1° c). La courbe de la réciproque est la symétrique par rapport à $y = x$ : la tangente horizontale au minimum devient verticale.

Conclusion : $(C)$ part de $(-1;0)$ avec une demi-tangente de pente $-1$, descend jusqu'au minimum $(0;-1)$, puis remonte en passant par $(\alpha;0)$.

$(C')$ est la symétrique de la partie de $(C)$ sur $[0;+\infty[$ par rapport à $y = x$. Elle part de $(-1;0)$ avec une tangente verticale (car $g'(0) = 0$) et passe par $(0;\alpha)$.
