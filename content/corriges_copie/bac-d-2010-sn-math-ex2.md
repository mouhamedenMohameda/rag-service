**1°) a)** On remplace $z$ par $3$ dans $p(z)$.
$$p(3) = 3^3 - 3^2 - 4 \times 3 - 6 = 27 - 9 - 12 - 6 = 0.$$

Conclusion : $p(3) = 27 - 9 - 12 - 6 = 0$, donc $3$ est une racine de $p$.

**b)** On développe le produit et on identifie les coefficients avec ceux de $p(z) = z^3 - z^2 - 4z - 6$.

$(z - 3)(z^2 + az + b) = z^3 + (a - 3)z^2 + (b - 3a)z - 3b$. Par identification : $a - 3 = -1$, $b - 3a = -4$ et $-3b = -6$, d'où $a = 2$ et $b = 2$ (on vérifie $2 - 6 = -4$).

Conclusion :
$$p(z) = (z - 3)(z^2 + 2z + 2).$$

**c)** Un produit est nul si l'un des facteurs est nul : $z = 3$ ou $z^2 + 2z + 2 = 0$, que l'on résout avec le discriminant.

$z^2 + 2z + 2 = 0$ : $\Delta = 4 - 8 = -4 = (2i)^2$, d'où $z = \dfrac{-2 \pm 2i}{2} = -1 \pm i$.

Conclusion :
$$S = \{3 ;\ -1 + i ;\ -1 - i\}.$$

**2°) a)** Un point d'affixe $x + iy$ a pour coordonnées $(x;y)$.

Conclusion : on place $A(3;2)$, $B(-1;1)$, $C(-1;-1)$ et $D(3;0)$ : l'abscisse est la partie réelle de l'affixe, l'ordonnée sa partie imaginaire.

**b)** L'affixe du milieu d'un segment $[PQ]$ est $\dfrac{z_P + z_Q}{2}$.

Milieu de $[AC]$ : $\dfrac{z_A + z_C}{2} = \dfrac{3 + 2i - 1 - i}{2} = 1 + \dfrac{1}{2}i$.

Milieu de $[BD]$ : $\dfrac{z_B + z_D}{2} = \dfrac{-1 + i + 3}{2} = 1 + \dfrac{1}{2}i$.

Conclusion : les deux milieux ont la même affixe.

**c)** Propriété : un quadrilatère dont les diagonales ont le même milieu est un parallélogramme. Pour aller plus loin, on compare deux côtés consécutifs et on teste l'angle droit avec le produit scalaire.

Les diagonales $[AC]$ et $[BD]$ ont le même milieu : $ABCD$ est un **parallélogramme**.

(Ce n'est ni un rectangle ni un losange : $AB = |z_B - z_A| = |-4 - i| = \sqrt{17}$ et $AD = |z_D - z_A| = |-2i| = 2$ sont différents, et $\overrightarrow{AB} \cdot \overrightarrow{AD} = (-4)(0) + (-1)(-2) = 2 \neq 0$.)

Conclusion : $ABCD$ est un parallélogramme quelconque.

**d)** Le module $|z - z_P|$ est la distance $MP$. On interprète l'égalité comme une égalité de distances : l'ensemble des points équidistants de deux points est la médiatrice.

$|z - 3| = |z + 1 - i| \iff |z - z_D| = |z - (-1 + i)| = |z - z_B| \iff MD = MB$.

L'ensemble cherché est la **médiatrice du segment $[BD]$**.

Avec $z = x + iy$ : $(x - 3)^2 + y^2 = (x + 1)^2 + (y - 1)^2 \iff -6x + 9 = 2x - 2y + 2 \iff y = 4x - \dfrac{7}{2}$.

Conclusion : c'est la droite passant par le milieu $\left(1;\dfrac{1}{2}\right)$ de $[BD]$, perpendiculaire à $(BD)$ ; pour la construire, on trace la droite $y = 4x - \dfrac{7}{2}$ (elle passe aussi par $(0;-3{,}5)$).
