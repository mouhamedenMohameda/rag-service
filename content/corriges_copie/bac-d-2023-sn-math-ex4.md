**1) a)** On développe avec $(a + b)^2 = a^2 + 2ab + b^2$ et $i^2 = -1$.
$$2^2 = 4, \qquad 2 \times 2 \times 4i = 16i, \qquad (4i)^2 = -16$$

Conclusion : $(2 + 4i)^2 = 4 + 16i - 16 = -12 + 16i$.

**b)** On remplace $z$ par $i$ avec $i^2 = -1$ et $i^3 = -i$. Puis on développe la forme factorisée et on identifie les coefficients ; pour trouver $b$, on divise par $-i$, c'est-à-dire qu'on multiplie par $i$.
$$-(4 + i) \times i^2 = 4 + i, \qquad b = (-4 - 7i) \times i = -4i - 7i^2 = 7 - 4i$$

Conclusion : $P(i) = -i - (4 + i)(-1) + 7i - 4 - 7i = -i + 4 + i - 4 = 0$.

$(z - i)(z^2 + az + b) = z^3 + (a - i)z^2 + (b - ia)z - ib$. Par identification : $a = -4$ et $-ib = -4 - 7i$, donc $b = 7 - 4i$. On vérifie $b - ia = 7 - 4i + 4i = 7$.

**c)** $P(z) = 0 \iff z = i$ ou $z^2 + az + b = 0$. On résout le trinôme par le discriminant et on reconnaît le carré du 1) a).
$$\Delta = (-4)^2 - 4(7 - 4i), \qquad \dfrac{4 + 2 + 4i}{2} = \dfrac{6 + 4i}{2}, \qquad \dfrac{4 - 2 - 4i}{2} = \dfrac{2 - 4i}{2}$$

Conclusion : $z^2 - 4z + 7 - 4i = 0$ : $\Delta = 16 - 28 + 16i = -12 + 16i = (2 + 4i)^2$. Donc $z = \dfrac{4 \pm (2 + 4i)}{2}$, soit $3 + 2i$ ou $1 - 2i$. Solutions : $i$, $1 - 2i$ et $3 + 2i$.

**2) a)** Chaque point d'affixe $x + iy$ a pour coordonnées $(x;y)$.

Conclusion : on place $A(1;-2)$, $B(0;1)$ et $C(3;2)$ : l'abscisse est la partie réelle de l'affixe, l'ordonnée sa partie imaginaire.

**b)** $ABCD$ parallélogramme se traduit par $\overrightarrow{AB} = \overrightarrow{DC}$, soit $z_B - z_A = z_C - z_D$.
$$z_D = z_C - (z_B - z_A)$$

Conclusion : $\overrightarrow{AB} = \overrightarrow{DC} \iff z_D = z_A + z_C - z_B = 1 - 2i + 3 + 2i - i = 4 - i$.

**c)** On reconnaît $\dfrac{z_C - z_B}{z_A - z_B}$ et on multiplie par le conjugué du dénominateur ($|1 - 3i|^2 = 10$). Le module donne $\dfrac{BC}{BA}$ et l'argument l'angle $(\overrightarrow{BA}, \overrightarrow{BC})$.
$$z_C - i = 3 + i, \qquad z_A - i = 1 - 3i, \qquad (3 + i)(1 + 3i) = 3 + 9i + i + 3i^2 = 10i$$

Conclusion : $\dfrac{z_C - z_B}{z_A - z_B} = \dfrac{3 + i}{1 - 3i} = \dfrac{(3 + i)(1 + 3i)}{10} = \dfrac{10i}{10} = i = \cos\dfrac{\pi}{2} + i\sin\dfrac{\pi}{2}$.

Donc $BC = BA$ et $(\overrightarrow{BA}, \overrightarrow{BC}) \equiv \dfrac{\pi}{2}$ : $ABC$ est **rectangle isocèle en $B$** (et $ABCD$ est un carré).

**3) a)** L'affixe du milieu est la moyenne des affixes. Pour la forme exponentielle, on calcule le module, puis on cherche $\theta$ avec $\cos\theta = \dfrac{a}{r}$ et $\sin\theta = \dfrac{b}{r}$.
$$\left|\dfrac{1 - i}{2}\right| = \dfrac{\sqrt{2}}{2}, \qquad \cos\theta = \dfrac{\sqrt{2}}{2}, \quad \sin\theta = -\dfrac{\sqrt{2}}{2}$$

Conclusion : $z_I = \dfrac{z_A + z_B}{2} = \dfrac{1 - i}{2} = \dfrac{\sqrt{2}}{2}e^{-i\frac{\pi}{4}}$.

**b)** On écrit $\dfrac{\sqrt{2}}{2} = 2^{-\frac{1}{2}}$ ; l'inéquation $2023 \times 2^{-\frac{n}{2}} \leq 1$ équivaut à $2^{\frac{n}{2}} \geq 2023$. La suite $2^{\frac{n}{2}}$ est croissante : on cherche le premier rang qui convient.
$$2^{\frac{21}{2}} = 2^{10}\sqrt{2} = 1024\sqrt{2}, \qquad 2^{\frac{22}{2}} = 2^{11}$$

Conclusion : $|z_I|^n = \left(\dfrac{\sqrt{2}}{2}\right)^n = 2^{-n/2}$. On veut $2^{n/2} \geq 2023$ : $2^{10.5} \approx 1448 < 2023$ et $2^{11} = 2048 \geq 2023$. Le plus petit entier est $n = 22$.

**4) a)** On reconnaît les affixes : $z - 1 + 2i = z - z_A$ et $z - 3 - 2i = z - z_C$. Les modules sont des distances, et les points équidistants de deux points forment une médiatrice.
$$|z - z_A| = MA, \qquad |z - z_C| = MC$$

Conclusion : $|z - z_A| = |z - z_C| \iff MA = MC$ : $\Gamma_1$ est la **médiatrice de $[AC]$**.

**b)** L'argument du quotient $\dfrac{z - z_C}{z - z_A}$ est l'angle $(\overrightarrow{MA}, \overrightarrow{MC})$ ($M \neq A$, $M \neq C$). Un angle droit en $M$ place $M$ sur le cercle de diamètre $[AC]$.
$$(MA) \perp (MC)$$

Conclusion : $\arg\dfrac{z - z_C}{z - z_A} \equiv (\overrightarrow{MA}, \overrightarrow{MC}) \equiv \dfrac{\pi}{2} \ [\pi]$ : $\Gamma_2$ est le **cercle de diamètre $[AC]$ privé de $A$ et $C$**.

**c)** On vérifie chaque condition avec $z_D = 4 - i$ : on calcule les deux distances, puis le quotient en multipliant par le conjugué du dénominateur ($|3 + i|^2 = 10$).
$$z_D - z_A = 3 + i, \qquad z_D - z_C = 1 - 3i, \qquad (1 - 3i)(3 - i) = 3 - i - 9i + 3i^2 = -10i$$

Conclusion : $DA = |3 + i| = \sqrt{10}$ et $DC = |1 - 3i| = \sqrt{10}$, donc $D \in \Gamma_1$. Et $\dfrac{z_D - z_C}{z_D - z_A} = \dfrac{1 - 3i}{3 + i} = -i$, d'argument $-\dfrac{\pi}{2} \equiv \dfrac{\pi}{2} \ [\pi]$, donc $D \in \Gamma_2$.
