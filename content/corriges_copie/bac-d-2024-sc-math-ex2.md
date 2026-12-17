**1. a)** On remplace $z$ par $-i$ en utilisant $(-i)^2 = -1$ et $(-i)^3 = i$, puis on regroupe parties réelles et parties imaginaires.
$$-(8 + i)(-i)^2 = 8 + i, \qquad 21 \times (-i) = -21i, \qquad i + i - 21i + 19i = 0$$

Conclusion : $P(-i) = (-i)^3 - (8 + i)(-i)^2 + 21(-i) - 8 + 19i = i + (8 + i) - 21i - 8 + 19i = 0$. Donc $z_0 = -i$ est solution de $P(z) = 0$.

**b)** On développe la forme factorisée, on ordonne selon les puissances de $z$ et on identifie avec les coefficients de $P$ ; le terme constant sert de vérification.
$$i \times (-8 - 2i) = -8i - 2i^2 = 2 - 8i, \qquad i(19 + 8i) = 19i - 8$$

Conclusion : $(z + i)(z^2 + az + b) = z^3 + (a + i)z^2 + (b + ia)z + ib$. Par identification : $a + i = -(8 + i)$, d'où $a = -8 - 2i$ ; $b + ia = 21$, d'où $b = 21 - i(-8 - 2i) = 21 + 8i - 2 = 19 + 8i$ ; et $ib = 19i - 8$ (cohérent avec le terme constant).
$$P(z) = (z + i)\left(z^2 - (8 + 2i)z + 19 + 8i\right).$$

**c)** $P(z) = 0 \iff z = -i$ ou $z^2 + az + b = 0$. On résout le trinôme par le discriminant ; un discriminant réel négatif $-16$ a pour racine carrée $4i$.
$$(8 + 2i)^2 = 64 + 32i - 4 = 60 + 32i, \qquad \dfrac{8 + 2i + 4i}{2} = 4 + 3i, \qquad \dfrac{8 + 2i - 4i}{2} = 4 - i$$

Conclusion : $\Delta = (8 + 2i)^2 - 4(19 + 8i) = 64 + 32i - 4 - 76 - 32i = -16 = (4i)^2$. Les solutions de $z^2 - (8 + 2i)z + 19 + 8i = 0$ sont $\dfrac{8 + 2i \pm 4i}{2}$ : $4 + 3i$ et $4 - i$.
$$S = \{-i\,;\ 4 - i\,;\ 4 + 3i\}.$$

**2. a)** Chaque point d'affixe $x + iy$ a pour coordonnées $(x;y)$.

Conclusion : figure : $A(0\,;-1)$, $B(4\,;-1)$, $C(4\,;3)$, $D(0\,;3)$.

**b)** L'affixe du milieu d'un segment est la moyenne des affixes de ses extrémités.
$$z_A + z_C = 4 + 2i, \qquad z_B + z_D = 4 + 2i$$

Conclusion : milieu de $[AC]$ : $\dfrac{-i + 4 + 3i}{2} = 2 + i$. Milieu de $[BD]$ : $\dfrac{4 - i + 3i}{2} = 2 + i$.

**c)** On reconnaît $z - 4 + i = z - z_B$ : le quotient est $\dfrac{z_A - z_B}{z_C - z_B}$, dont le module donne $\dfrac{BA}{BC}$ et l'argument l'angle $(\overrightarrow{BC}, \overrightarrow{BA})$. On combine avec le résultat du 2. b).
$$\dfrac{-4}{4i} = \dfrac{-1}{i} = \dfrac{-1 \times (-i)}{i \times (-i)} = i$$

Conclusion : $z_A - 4 + i = -4$ et $z_C - 4 + i = 4i$, donc
$$\dfrac{z_A - 4 + i}{z_C - 4 + i} = \dfrac{-4}{4i} = i = \cos\dfrac{\pi}{2} + i\sin\dfrac{\pi}{2}.$$
Comme $z_B = 4 - i$, ce quotient est $\dfrac{z_A - z_B}{z_C - z_B}$ : $BA = BC$ et $\left(\overrightarrow{BC}, \overrightarrow{BA}\right) = \dfrac{\pi}{2}$. Les diagonales $[AC]$ et $[BD]$ ont le même milieu, donc $ABCD$ est un parallélogramme ; il a un angle droit et deux côtés consécutifs égaux : **$ABCD$ est un carré** (de côté $4$).

**3. a)** On reconnaît $z - 4 - 3i = z - z_C$ et $z + i = z - z_A$. Les modules sont des distances : les points équidistants de $A$ et $C$ forment la médiatrice de $[AC]$, qui passe par le milieu $(2;1)$ et est perpendiculaire à $(AC)$ de pente $1$.
$$\text{pente de } (AC) = \dfrac{3 - (-1)}{4 - 0} = 1, \qquad y - 1 = -(x - 2)$$

Conclusion : $|z - 4 - 3i| = |z + i| \iff MC = MA$ : **$\Gamma_1$ est la médiatrice de $[AC]$**, c'est-à-dire la droite d'équation $y = -x + 3$. C'est la droite $(BD)$ (diagonale du carré), qui passe par $2 + i$.

**b)** La différence des arguments est l'argument du quotient $\dfrac{z - z_C}{z - z_A}$, c'est-à-dire l'angle $(\overrightarrow{MA}, \overrightarrow{MC})$ ($M \neq A$, $M \neq C$). Un angle droit en $M$ place $M$ sur le cercle de diamètre $[AC]$.
$$AC = |z_C - z_A| = |4 + 4i| = 4\sqrt{2}, \qquad \dfrac{AC}{2} = 2\sqrt{2}$$

Conclusion : $\arg(z - 4 - 3i) - \arg(z + i) = \dfrac{\pi}{2}\ [\pi]$ signifie $\left(\overrightarrow{MA}, \overrightarrow{MC}\right) = \dfrac{\pi}{2}\ [\pi]$ : $(MA) \perp (MC)$. **$\Gamma_2$ est le cercle de diamètre $[AC]$**, de centre $2 + i$ et de rayon $2\sqrt{2}$, privé de $A$ et de $C$.

**c)** $\Gamma_1$ est une droite passant par le centre du cercle $\Gamma_2$ : elle le coupe en deux points diamétralement opposés. On vérifie que $B$ et $D$ conviennent ; ils sont distincts de $A$ et $C$.
$$|z_B - (2 + i)| = |2 - 2i| = 2\sqrt{2}, \qquad |z_D - (2 + i)| = |-2 + 2i| = 2\sqrt{2}$$

Conclusion : $B$ et $D$ sont sur la droite $(BD)$ et à la distance $2\sqrt{2}$ du centre $2 + i$ (demi-diagonale du carré) : $\Gamma_1 \cap \Gamma_2 = \{B, D\}$. Il n'y a pas d'autre point : une droite passant par le centre coupe le cercle en exactement deux points.
