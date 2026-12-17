**1) a)** On remplace $z$ par $2$ et on calcule chaque terme : $2^3 = 8$, $10 \times 2^2 = 40$, $36 \times 2 = 72$.

Conclusion : $P(2) = 8 - 40 + 72 - 40 = 0$.

**b)** Comme $P(2) = 0$, $P(z)$ se factorise par $z - 2$. On développe la forme proposée et on identifie les coefficients avec ceux de $P$.
$$(z - 2)(z^2 + az + b) = z^3 + az^2 + bz - 2z^2 - 2az - 2b$$

On obtient $a - 2 = -10$, $b - 2a = 36$ et $-2b = -40$.

Conclusion : par identification de $z^3 + (a - 2)z^2 + (b - 2a)z - 2b$ avec $P$ : $a = -8$ et $b = 20$ (on vérifie $b - 2a = 36$).

**c)** $P(z) = 0 \iff z = 2$ ou $z^2 - 8z + 20 = 0$. On résout l'équation du second degré avec le discriminant réduit ($b' = -4$), qui est négatif.
$$z = -b' \pm 2i = 4 \pm 2i$$

Conclusion : $z^2 - 8z + 20 = 0$ : $\Delta' = 16 - 20 = -4 = (2i)^2$, d'où $z = 4 \pm 2i$. Solutions : $2$, $4 - 2i$ et $4 + 2i$.

**2) a)** Chaque affixe $x + iy$ donne le point de coordonnées $(x;y)$.

Conclusion : on place $A(4;-2)$, $B(2;0)$ et $C(4;2)$ : l'abscisse est la partie réelle de l'affixe, l'ordonnée sa partie imaginaire.

**b)** On calcule le quotient $\dfrac{z_C - z_B}{z_A - z_B}$ : son module donne $\dfrac{BC}{BA}$, son argument donne l'angle en $B$. On simplifie par $2$ puis on multiplie par le conjugué.
$$(1 + i)^2 = 1 + 2i + i^2 = 2i, \qquad (1 - i)(1 + i) = 2$$

Conclusion : $\dfrac{z_C - z_B}{z_A - z_B} = \dfrac{2 + 2i}{2 - 2i} = \dfrac{(1 + i)^2}{2} = i$ : $BC = BA$ et $(\overrightarrow{BA}, \overrightarrow{BC}) \equiv \dfrac{\pi}{2} \ [2\pi]$. $ABC$ est **rectangle isocèle en $B$**.

**c)** On traduit le parallélogramme $ABCD$ par une égalité de vecteurs, puis par une égalité d'affixes.
$$z_B - z_A = z_C - z_D \iff z_D = (4 - 2i) + (4 + 2i) - 2$$

Conclusion : $\overrightarrow{AB} = \overrightarrow{DC} \iff z_D = z_A + z_C - z_B = 6$. ($ABCD$ est même un carré.)

**3) a)** On remplace $z$ par $6$ ; on retrouve le même quotient qu'en 2) b). On interprète $f(z) = \dfrac{z - z_A}{z - z_C}$ : module $\dfrac{MA}{MC}$, argument $(\overrightarrow{MC}, \overrightarrow{MA})$.
$$6 - 4 + 2i = 2 + 2i, \qquad 6 - 4 - 2i = 2 - 2i$$

Conclusion : $f(6) = \dfrac{2 + 2i}{2 - 2i} = i$.

Comme $f(z) = \dfrac{z - z_A}{z - z_C}$ : $DA = DC$ et $(\overrightarrow{DC}, \overrightarrow{DA}) \equiv \dfrac{\pi}{2} \ [2\pi]$ : le triangle $ADC$ est rectangle isocèle en $D$.

**b)** $|f(z)| = \dfrac{MA}{MC}$ : un module égal à $1$ signifie que $M$ est à égale distance de $A$ et de $C$.

$A$ et $C$ ont la même abscisse $4$ et des ordonnées opposées.

Conclusion : $|f(z)| = 1 \iff MA = MC$ : $\Gamma_1$ est la **médiatrice de $[AC]$**, c'est-à-dire l'axe des abscisses ($A$ et $C$ sont symétriques par rapport à cet axe).

**c)** On réduit $f(z) - 1$ au même dénominateur : le $z$ disparaît du numérateur, ce qui ramène la condition à une distance $MC$.
$$z_C - z_A = (4 + 2i) - (4 - 2i) = 4i, \qquad \dfrac{4}{MC} = \sqrt{2} \iff MC = \dfrac{4}{\sqrt{2}} = 2\sqrt{2}$$

Conclusion : $f(z) - 1 = \dfrac{z_C - z_A}{z - z_C} = \dfrac{4i}{z - z_C}$, donc $|f(z) - 1| = \dfrac{4}{MC}$. Ainsi $|f(z) - 1| = \sqrt{2} \iff MC = 2\sqrt{2}$ : $\Gamma_2$ est le **cercle de centre $C$ et de rayon $2\sqrt{2}$** (il passe par $B$ et $D$).

**4) a)** On remplace $z$ par $2i$ dans $f$, on simplifie, puis on calcule le module et un argument pour la forme exponentielle.
$$2i - 4 + 2i = -4 + 4i, \qquad 2i - 4 - 2i = -4, \qquad 1 - i = \sqrt{2}\left(\dfrac{\sqrt{2}}{2} - i\dfrac{\sqrt{2}}{2}\right)$$

Conclusion : $z_0 = f(2i) = \dfrac{-4 + 4i}{-4} = 1 - i$. $|z_0| = \sqrt{2}$ et $\arg z_0 \equiv -\dfrac{\pi}{4}$, donc $z_0 = \sqrt{2}\,e^{-i\frac{\pi}{4}}$.

**b)** Le module d'une puissance est la puissance du module : $|z_n| = |z_0|^n$. Comme $\sqrt{2} > 1$, cette suite est croissante ; on cherche le premier rang où elle dépasse $2017$, en séparant $n$ pair et impair.
$$(\sqrt{2})^{2k} = 2^k, \qquad 2^{10} = 1024, \qquad 2^{11} = 2048$$

Conclusion : $|z_n| = (\sqrt{2})^n$, suite croissante. $(\sqrt{2})^{21} = 2^{10}\sqrt{2} \approx 1448 < 2017$ et $(\sqrt{2})^{22} = 2^{11} = 2048 \geq 2017$. La plus petite valeur est $n = 22$.
