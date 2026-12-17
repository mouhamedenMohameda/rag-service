**1. a)** On remplace $z$ par $1$ dans $p(z)$.

Conclusion : $p(1) = 1 - 5 + 12 - 8 = 0$, donc $1$ est une racine de $p$.

**b)** On développe le produit et on identifie les coefficients avec ceux de $p(z) = z^3 - 5z^2 + 12z - 8$.

$(z - 1)(z^2 + az + b) = z^3 + (a - 1)z^2 + (b - a)z - b$. Par identification : $a - 1 = -5$ et $-b = -8$, d'où $a = -4$ et $b = 8$ (on vérifie $b - a = 12$).

Conclusion :
$$p(z) = (z - 1)(z^2 - 4z + 8).$$

**c)** Un produit est nul si l'un des facteurs est nul ; on résout le trinôme avec le discriminant réduit ($b' = -2$).

$z^2 - 4z + 8 = 0$ : $\Delta' = 4 - 8 = -4 = (2i)^2$, d'où $z = 2 \pm 2i$.

Conclusion :
$$S = \{1 ;\ 2 + 2i ;\ 2 - 2i\}.$$

**2. a)** Module : $|x + iy| = \sqrt{x^2 + y^2}$. Argument : on met le module en facteur pour reconnaître $\cos\theta + i\sin\theta$. Deux conjugués ont même module et des arguments opposés.

- $|z_1| = 1$ et $\arg z_1 \equiv 0 \ [2\pi]$ ;
- $|z_2| = \sqrt{4 + 4} = 2\sqrt{2}$ et $z_2 = 2\sqrt{2}\left(\dfrac{\sqrt{2}}{2} + i\dfrac{\sqrt{2}}{2}\right)$, donc $\arg z_2 \equiv \dfrac{\pi}{4} \ [2\pi]$ ;
- $z_3 = \overline{z_2}$, donc $|z_3| = 2\sqrt{2}$ et $\arg z_3 \equiv -\dfrac{\pi}{4} \ [2\pi]$.

Conclusion : $z_1 = 1$, $z_2 = 2\sqrt{2}\,e^{i\frac{\pi}{4}}$ et $z_3 = 2\sqrt{2}\,e^{-i\frac{\pi}{4}}$.

**b)** Un point d'affixe $x + iy$ a pour coordonnées $(x;y)$.

Conclusion : on place $A(1;0)$, $B(2;2)$ et $C(2;-2)$ ($B$ et $C$ sont symétriques par rapport à l'axe des abscisses).

**3. a)** On simplifie par $2$ puis on multiplie par le conjugué du dénominateur. Ensuite : le module de $\dfrac{z_B - z_O}{z_C - z_O}$ est $\dfrac{OB}{OC}$, son argument est l'angle $(\overrightarrow{OC}, \overrightarrow{OB})$.
$$\dfrac{z_2}{z_3} = \dfrac{2 + 2i}{2 - 2i} = \dfrac{1 + i}{1 - i} = \dfrac{(1 + i)^2}{2} = \dfrac{2i}{2} = i.$$

Donc $\left|\dfrac{z_2}{z_3}\right| = 1$, soit $OB = OC$, et $(\overrightarrow{OC}, \overrightarrow{OB}) \equiv \arg i = \dfrac{\pi}{2} \ [2\pi]$.

Conclusion : $\dfrac{z_2}{z_3} = i$ ; le triangle $OBC$ est **rectangle isocèle en $O$**.

**b)** Le module d'un quotient est le quotient des modules, et $|z - z_P|$ est la distance $MP$. L'ensemble des points équidistants de deux points est leur médiatrice.

Pour $z \neq 2 + 2i$ : $\left|\dfrac{z - 1}{z - 2 - 2i}\right| = 1 \iff |z - z_1| = |z - z_2| \iff MA = MB$.

$\Gamma$ est la **médiatrice du segment $[AB]$**.

Avec $z = x + iy$ : $(x - 1)^2 + y^2 = (x - 2)^2 + (y - 2)^2 \iff -2x + 1 = -4x - 4y + 8 \iff 2x + 4y - 7 = 0$.

Conclusion : $\Gamma$ est la droite $2x + 4y - 7 = 0$, passant par le milieu $\left(\dfrac{3}{2};1\right)$ de $[AB]$, perpendiculaire à $(AB)$.
