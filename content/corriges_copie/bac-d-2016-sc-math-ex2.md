**1) a)** On remplace $z$ par $1$ :

$$P(1) = 1^3 - 7 \times 1^2 + 18 \times 1 - 12 = 1 - 7 + 18 - 12 = 0.$$

Conclusion : $P(1) = 0$, donc $1$ est une racine de $P$.

**b)** On développe le produit :

$$(z - 1)(z^2 + az + b) = z^3 + az^2 + bz - z^2 - az - b = z^3 + (a - 1)z^2 + (b - a)z - b.$$

Deux polynômes sont égaux si et seulement si leurs coefficients de même degré sont égaux. Par identification avec $P(z) = z^3 - 7z^2 + 18z - 12$ :

$$\begin{cases} a - 1 = -7 \\ b - a = 18 \\ -b = -12 \end{cases} \iff \begin{cases} a = -6 \\ b = 12 \end{cases}$$

et l'on vérifie que la deuxième équation est satisfaite : $12 - (-6) = 18$.

Conclusion : $a = -6$, $b = 12$, et $P(z) = (z - 1)(z^2 - 6z + 12)$.

**c)** Un produit est nul si et seulement si l'un de ses facteurs est nul :

$$P(z) = 0 \iff z - 1 = 0 \quad \text{ou} \quad z^2 - 6z + 12 = 0.$$

Pour l'équation du second degré, on calcule le discriminant réduit ($b' = -3$) :

$$\Delta' = b'^2 - ac = 9 - 12 = -3 = \left(i\sqrt{3}\right)^2.$$

$\Delta' < 0$, donc l'équation a deux solutions complexes conjuguées :

$$z = \dfrac{-b' \pm i\sqrt{3}}{a} = 3 \pm i\sqrt{3}.$$

Conclusion : l'ensemble des solutions de $P(z) = 0$ est $\{1 ;\ 3 - i\sqrt{3} ;\ 3 + i\sqrt{3}\}$.

**2) a)** *Pour $z_A = 1$* : c'est un réel strictement positif, donc $|z_A| = 1$ et $\arg z_A \equiv 0 \ [2\pi]$.

*Pour $z_B = 3 - i\sqrt{3}$* : $|z_B| = \sqrt{3^2 + \left(\sqrt{3}\right)^2} = \sqrt{12} = 2\sqrt{3}$. Un argument $\theta$ vérifie

$$\cos\theta = \dfrac{3}{2\sqrt{3}} = \dfrac{\sqrt{3}}{2} \qquad \text{et} \qquad \sin\theta = \dfrac{-\sqrt{3}}{2\sqrt{3}} = -\dfrac{1}{2},$$

donc $\arg z_B \equiv -\dfrac{\pi}{6} \ [2\pi]$.

*Pour $z_C = 3 + i\sqrt{3}$* : $z_C = \overline{z_B}$. Deux complexes conjugués ont le même module et des arguments opposés, donc $|z_C| = 2\sqrt{3}$ et $\arg z_C \equiv \dfrac{\pi}{6} \ [2\pi]$.

**b)** Dans le repère, on place $A(1 ; 0)$, $B\left(3 ; -\sqrt{3}\right)$ et $C\left(3 ; \sqrt{3}\right)$, avec $\sqrt{3} \approx 1{,}73$. Les points $B$ et $C$ sont symétriques par rapport à l'axe des abscisses.

**3) a)** On calcule les deux différences :

$$z_C - z_A = 2 + i\sqrt{3}, \qquad z_B - z_A = 2 - i\sqrt{3}.$$

Le module d'un quotient est le quotient des modules :

$$\left|\dfrac{z_C - z_A}{z_B - z_A}\right| = \dfrac{\left|2 + i\sqrt{3}\right|}{\left|2 - i\sqrt{3}\right|} = \dfrac{\sqrt{4 + 3}}{\sqrt{4 + 3}} = 1.$$

Conclusion : $\left|\dfrac{z_C - z_A}{z_B - z_A}\right| = 1$.

**b)** On a $|z_C - z_A| = AC$ et $|z_B - z_A| = AB$. La question précédente donne $\dfrac{AC}{AB} = 1$, donc $AC = AB$.

De plus $BC = |z_C - z_B| = \left|2i\sqrt{3}\right| = 2\sqrt{3}$, alors que $AB = \sqrt{7}$ : le triangle n'est pas équilatéral.

Conclusion : le triangle $ABC$ est isocèle en $A$.

**4) a)** $ABCD$ est un parallélogramme si et seulement si $\overrightarrow{AB} = \overrightarrow{DC}$, c'est-à-dire $z_B - z_A = z_C - z_D$. D'où

$$z_D = z_A + z_C - z_B = 1 + \left(3 + i\sqrt{3}\right) - \left(3 - i\sqrt{3}\right) = 1 + 2i\sqrt{3}.$$

Conclusion : $z_D = 1 + 2i\sqrt{3}$ ; on place $D\left(1 ; 2\sqrt{3}\right)$.

**b)** Pour $z \neq 1$, on reconnaît $1 + 2i\sqrt{3} = z_D$ et $1 = z_A$. Pour un point $M$ d'affixe $z$, $|z - z_D| = MD$ et $|z - z_A| = MA$, donc

$$\left|\dfrac{z - z_D}{z - z_A}\right| = 1 \iff \dfrac{MD}{MA} = 1 \iff MD = MA.$$

L'ensemble des points équidistants de $A$ et de $D$ est la médiatrice du segment $[AD]$. Comme $A(1 ; 0)$ et $D\left(1 ; 2\sqrt{3}\right)$ sont sur la droite verticale $x = 1$, cette médiatrice est la droite horizontale qui passe par le milieu de $[AD]$, d'ordonnée $\sqrt{3}$.

Conclusion : $\Gamma$ est la médiatrice de $[AD]$, c'est-à-dire la droite d'équation $y = \sqrt{3}$.

**c)** L'affixe du milieu d'un segment est la moyenne des affixes des extrémités :

$$z_I = \dfrac{z_A + z_D}{2} = \dfrac{1 + 1 + 2i\sqrt{3}}{2} = 1 + i\sqrt{3}.$$

Pour la nature du triangle $IBC$, on calcule

$$\dfrac{z_B - z_C}{z_I - z_C} = \dfrac{\left(3 - i\sqrt{3}\right) - \left(3 + i\sqrt{3}\right)}{\left(1 + i\sqrt{3}\right) - \left(3 + i\sqrt{3}\right)} = \dfrac{-2i\sqrt{3}}{-2} = i\sqrt{3}.$$

Ce nombre est imaginaire pur, d'argument $\dfrac{\pi}{2}$, donc $\left(\overrightarrow{CI}, \overrightarrow{CB}\right) \equiv \dfrac{\pi}{2} \ [2\pi]$ : les droites $(CI)$ et $(CB)$ sont perpendiculaires. Son module $\sqrt{3}$ montre que $CB = \sqrt{3}\,CI$, donc le triangle n'est pas isocèle.

Conclusion : $z_I = 1 + i\sqrt{3}$ et le triangle $IBC$ est rectangle en $C$.
