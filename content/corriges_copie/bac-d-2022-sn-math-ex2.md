**1) a)** On développe avec $(a - b)^2 = a^2 - 2ab + b^2$ et $i^2 = -1$.
$$4^2 = 16, \qquad 2 \times 4 \times 2i = 16i, \qquad (2i)^2 = -4$$

Conclusion : $(4 - 2i)^2 = 16 - 16i - 4 = 12 - 16i$.

**b)** On remplace $z$ par $2i$ avec $(2i)^2 = -4$ et $(2i)^3 = -8i$. Puis on développe la forme factorisée et on identifie les coefficients ; pour trouver $b$, on divise par $-2i$, c'est-à-dire qu'on multiplie par $\dfrac{i}{2}$.
$$-(2 - 8i)(2i) = -(4i - 16i^2) = -16 - 4i, \qquad b = (8 + 4i) \times \dfrac{i}{2} = 4i + 2i^2 = -2 + 4i$$

Conclusion : $P(2i) = -8i + 4(2 + 2i) - (2 - 8i)(2i) + 8 + 4i = -8i + 8 + 8i - 4i - 16 + 8 + 4i = 0$.

$(z - 2i)(z^2 + az + b) = z^3 + (a - 2i)z^2 + (b - 2ia)z - 2ib$. Par identification : $a = -2$ et $-2ib = 8 + 4i$, donc $b = -2 + 4i$. On vérifie $b - 2ia = -2 + 4i + 4i = -2 + 8i$.

**c)** $P(z) = 0 \iff z = 2i$ ou $z^2 + az + b = 0$. On résout le trinôme par le discriminant et on reconnaît le carré du 1) a).
$$\Delta = (-2)^2 - 4(-2 + 4i), \qquad \dfrac{2 + 4 - 2i}{2} = \dfrac{6 - 2i}{2}, \qquad \dfrac{2 - 4 + 2i}{2} = \dfrac{-2 + 2i}{2}$$

Conclusion : $z^2 - 2z - 2 + 4i = 0$ : $\Delta = 4 + 8 - 16i = 12 - 16i = (4 - 2i)^2$. Donc $z = \dfrac{2 \pm (4 - 2i)}{2}$, soit $3 - i$ ou $-1 + i$. Solutions : $2i$, $3 - i$ et $-1 + i$.

**2) a)** Chaque point d'affixe $x + iy$ a pour coordonnées $(x;y)$.

Conclusion : on place $A(-1;1)$, $B(0;2)$ et $C(3;-1)$ : l'abscisse est la partie réelle de l'affixe, l'ordonnée sa partie imaginaire.

**b)** $ABCD$ parallélogramme se traduit par $\overrightarrow{AB} = \overrightarrow{DC}$, soit $z_B - z_A = z_C - z_D$.
$$z_D = z_C - (z_B - z_A)$$

Conclusion : $\overrightarrow{AB} = \overrightarrow{DC} \iff z_D = z_A + z_C - z_B = -1 + i + 3 - i - 2i = 2 - 2i$.

**c)** Pour chaque nombre, on calcule le module $r$, puis on cherche $\theta$ tel que $\cos\theta = \dfrac{a}{r}$ et $\sin\theta = \dfrac{b}{r}$.
$$|z_A| = \sqrt{1 + 1} = \sqrt{2}, \quad \cos\theta = -\dfrac{\sqrt{2}}{2},\ \sin\theta = \dfrac{\sqrt{2}}{2}, \qquad |z_B| = 2, \quad z_B = 2i$$

Conclusion : $z_A = \sqrt{2}\,e^{i\frac{3\pi}{4}}$ et $z_B = 2e^{i\frac{\pi}{2}}$.

**d)** On reconnaît $\dfrac{z_C - z_B}{z_A - z_B}$ et on multiplie par le conjugué du dénominateur ($|-1 - i|^2 = 2$). Le module donne $\dfrac{BC}{BA}$ et l'argument l'angle $(\overrightarrow{BA}, \overrightarrow{BC})$.
$$z_C - 2i = 3 - 3i, \qquad z_A - 2i = -1 - i, \qquad (3 - 3i)(-1 + i) = -3 + 3i + 3i - 3i^2 = 6i$$

Conclusion : $\dfrac{z_C - z_B}{z_A - z_B} = \dfrac{3 - 3i}{-1 - i} = \dfrac{(3 - 3i)(-1 + i)}{2} = \dfrac{6i}{2} = 3i = 3\left(\cos\dfrac{\pi}{2} + i\sin\dfrac{\pi}{2}\right)$.

Donc $(\overrightarrow{BA}, \overrightarrow{BC}) \equiv \dfrac{\pi}{2}$ et $BC = 3BA$ : $ABC$ est **rectangle en $B$**.

**3) a)** On reconnaît les affixes de $C$ et de $A$ : $z - 3 + i = z - z_C$ et $z + 1 - i = z - z_A$. Les modules sont des distances, et les points équidistants de deux points forment une médiatrice.
$$|z - z_C| = MC, \qquad |z - z_A| = MA$$

Conclusion : $|z - z_C| = |z - z_A| \iff MC = MA$ : $E$ est la **médiatrice de $[AC]$**.

**b)** La différence des arguments est l'argument du quotient, qui est l'angle $(\overrightarrow{MA}, \overrightarrow{MC})$ ($M \neq A$, $M \neq C$). Un angle droit en $M$ place $M$ sur le cercle de diamètre $[AC]$ ; le 2) d) montre que $B$ en fait partie.
$$\arg a - \arg b \equiv \arg\dfrac{a}{b}, \qquad (MA) \perp (MC)$$

Conclusion : $\arg(z - z_C) - \arg(z - z_A) \equiv \arg\dfrac{z - z_C}{z - z_A} \equiv (\overrightarrow{MA}, \overrightarrow{MC}) \equiv \dfrac{\pi}{2} \ [\pi]$ : $F$ est le **cercle de diamètre $[AC]$ privé de $A$ et $C$** (il passe par $B$).
