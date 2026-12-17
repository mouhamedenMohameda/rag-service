**1)** On résout une équation du second degré à coefficients réels avec le discriminant réduit ($b = -4 = 2b'$, $b' = -2$) :
$$\Delta' = b'^2 - ac = 4 - 4(1 + \cos^2\alpha) = -4\cos^2\alpha = (2i\cos\alpha)^2.$$

Comme $\alpha \in \left]0;\dfrac{\pi}{2}\right[$, $\cos\alpha > 0$, donc $\Delta' < 0$ : deux solutions conjuguées $z = 2 \pm 2i\cos\alpha$.

Conclusion : $z_1 = 2 + 2i\cos\alpha$ et $z_2 = 2 - 2i\cos\alpha$ (avec $\cos\alpha > 0$ sur $\left]0;\frac{\pi}{2}\right[$, donc $\operatorname{Im}(z_1) > \operatorname{Im}(z_2)$).

**2)** Pour $\alpha = \dfrac{\pi}{3}$, $\cos\alpha = \dfrac{1}{2}$, donc $2\cos\alpha = 1$ : $z_A = 2 + i$, $z_B = 2 - i$.

**a)** On réduit $2MO^2 + MA^2 - MB^2$ à l'aide du barycentre, puisque la somme des coefficients $2 + 1 - 1 = 2$ n'est pas nulle.

Les coefficients $2$, $1$, $-1$ ont pour somme $2$. Le barycentre $G$ de $\{(O;2),(A;1),(B;-1)\}$ a pour affixe $\dfrac{(2 + i) - (2 - i)}{2} = i$. On a $GO^2 = 1$, $GA^2 = |2|^2 = 4$, $GB^2 = |2 - 2i|^2 = 8$, et d'après la relation de Leibniz :
$$2MO^2 + MA^2 - MB^2 = 2MG^2 + 2GO^2 + GA^2 - GB^2 = 2MG^2 + 2 + 4 - 8 = 2MG^2 - 2.$$

Donc $M \in \Gamma_k \iff 2MG^2 - 2 = k$, soit $\Gamma_k$ : $MG^2 = \dfrac{k + 2}{2}$.

Conclusion :
- $k < -2$ : $\Gamma_k = \varnothing$ ;
- $k = -2$ : $\Gamma_k = \{G\}$ ;
- $k > -2$ : $\Gamma_k$ est le cercle de centre $G(0;1)$ et de rayon $\sqrt{\dfrac{k + 2}{2}}$.

**b)** Somme des coefficients nulle ($2 - 1 - 1 = 0$) : pas de barycentre, on calcule en coordonnées. Avec $M(x;y)$, $A(2;1)$, $B(2;-1)$ :
$$2(x^2 + y^2) - \big[(x - 2)^2 + (y - 1)^2\big] - \big[(x - 2)^2 + (y + 1)^2\big] = 2x^2 + 2y^2 - 2(x^2 - 4x + 4) - (2y^2 + 2).$$

Ce qui donne $2MO^2 - MA^2 - MB^2 = 8x - 10$.

Conclusion : $8x - 10 = -10 \iff x = 0$ : $\Delta$ est l'**axe des ordonnées** (droite $x = 0$).

**3) a)** Un point appartient à $H$ si et seulement si ses coordonnées vérifient l'équation $x^2 + ay^2 + bx + c = 0$. On remplace pour chaque point.

$A(2;1) \in H$ : $4 + a + 2b + c = 0$ ; $C(5;2) \in H$ : $25 + 4a + 5b + c = 0$ ; $D(-1;-2) \in H$ : $1 + 4a - b + c = 0$.

Conclusion : en passant les constantes à droite, on obtient le système $\begin{cases} a + 2b + c = -4 \\ 4a + 5b + c = -25 \\ 4a - b + c = -1 \end{cases}$ (notées (1), (2), (3)).

**b)** On élimine $c$ par soustraction, puis on remonte.

(2) − (3) : $6b = -24$, $b = -4$. (1) : $a + c = -4 + 8 = 4$ ; (3) : $4a + c = -1 - 4 = -5$, d'où $3a = -9$, $a = -3$ et $c = 7$.

On réduit l'équation en complétant le carré : $x^2 - 4x = (x - 2)^2 - 4$, donc
$$H : x^2 - 3y^2 - 4x + 7 = 0 \iff (x - 2)^2 - 3y^2 = -3 \iff \dfrac{y^2}{1} - \dfrac{(x - 2)^2}{3} = 1.$$

Conclusion : $(a,b,c) = (-3,-4,7)$ et $H : \dfrac{y^2}{1} - \dfrac{(x - 2)^2}{3} = 1$.

**c)** Pour une hyperbole $\dfrac{Y^2}{a^2} - \dfrac{X^2}{b^2} = 1$ (avec $X = x - 2$, $Y = y$), l'axe focal est vertical, $c^2 = a^2 + b^2$, $e = \dfrac{c}{a}$, asymptotes $Y = \pm\dfrac{a}{b}X$.

Ici $a^2 = 1$, $b^2 = 3$, donc $c^2 = 4$.

Conclusion : centre $\Omega(2;0)$, axe focal vertical $x = 2$, $a = 1$, $b = \sqrt{3}$, $c = 2$.
Sommets : $(2;1) = A$ et $(2;-1) = B$. Foyers $(2;\pm 2)$. Excentricité $e = \dfrac{c}{a} = 2$.
Asymptotes : $y = \pm\dfrac{x - 2}{\sqrt{3}}$.
