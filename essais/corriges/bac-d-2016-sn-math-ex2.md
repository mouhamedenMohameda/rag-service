**1) a)** On remplace $z$ par $1$ dans le polynôme et on calcule chaque terme.
$$P(1) = 1^3 - 7 \times 1^2 + 19 \times 1 - 13$$

Conclusion : $P(1) = 1 - 7 + 19 - 13 = 0$.

**b)** Comme $P(1) = 0$, $P(z)$ se factorise par $z - 1$. On développe la forme proposée et on identifie les coefficients avec ceux de $P$.
$$(z - 1)(z^2 + az + b) = z^3 + az^2 + bz - z^2 - az - b = z^3 + (a - 1)z^2 + (b - a)z - b$$

On obtient le système $a - 1 = -7$, $b - a = 19$ et $-b = -13$.

Conclusion : par identification de $z^3 + (a - 1)z^2 + (b - a)z - b$ avec $P$ : $a = -6$ et $b = 13$ (on vérifie $b - a = 19$).

**c)** $P(z) = 0 \iff z = 1$ ou $z^2 - 6z + 13 = 0$. On résout l'équation du second degré avec le discriminant réduit ($b' = -3$), qui est négatif, puis on range les solutions selon leur partie imaginaire.
$$z = \dfrac{-b' \pm 2i}{1} = 3 \pm 2i$$

Les parties imaginaires valent $-2$, $0$ et $2$.

Conclusion : $z^2 - 6z + 13 = 0$ : $\Delta' = 9 - 13 = -4 = (2i)^2$, d'où $z = 3 \pm 2i$. Avec l'ordre imposé : $z_1 = 3 - 2i$, $z_0 = 1$, $z_2 = 3 + 2i$.

**2) a)** On remplace $z_1$ et $z_2$ par les valeurs trouvées en 1) c) dans les définitions de $z_B$ et $z_C$.

On place $A(1;0)$, $B(3;-3)$ et $C(4;2)$.

Conclusion : $z_B = 3 - 2i - i = 3 - 3i$ et $z_C = 3 + 2i + 1 = 4 + 2i$.

**b)** Pour la nature d'un triangle, on calcule le quotient $\dfrac{z_C - z_A}{z_B - z_A}$ : son module donne le rapport $\dfrac{AC}{AB}$, son argument donne l'angle $(\overrightarrow{AB}, \overrightarrow{AC})$.
$$z_C - z_A = 3 + 2i, \qquad z_B - z_A = 2 - 3i, \qquad i(2 - 3i) = 2i + 3 = 3 + 2i$$

Le quotient vaut $i$, de module $1$ et d'argument $\dfrac{\pi}{2}$.

Conclusion : $\dfrac{z_C - z_A}{z_B - z_A} = \dfrac{3 + 2i}{2 - 3i} = \dfrac{i(2 - 3i)}{2 - 3i} = i$. Donc $AC = AB$ et $(\overrightarrow{AB}, \overrightarrow{AC}) \equiv \dfrac{\pi}{2} \ [2\pi]$ : $ABC$ est **rectangle isocèle en $A$**.

**c)** On traduit le parallélogramme par une égalité de vecteurs (attention à l'ordre des sommets : $ABDC$), puis par une égalité d'affixes.
$$z_D - z_C = z_B - z_A \iff z_D = (3 - 3i) + (4 + 2i) - 1$$

Conclusion : $ABDC$ parallélogramme $\iff \overrightarrow{AB} = \overrightarrow{CD} \iff z_D = z_B + z_C - z_A = 6 - i$.

**3) a)** On remplace $z$ par $6 - i$, puis on multiplie par le conjugué du dénominateur ($|3 + 2i|^2 = 9 + 4 = 13$).
$$(2 - 3i)(3 - 2i) = 6 - 4i - 9i + 6i^2 = -13i$$

Conclusion : $f(z_D) = \dfrac{2 - 3i}{3 + 2i} = \dfrac{(2 - 3i)(3 - 2i)}{13} = \dfrac{-13i}{13} = -i$.

Comme $f(z) = \dfrac{z - z_C}{z - z_B}$ : $DC = DB$ et $(\overrightarrow{DB}, \overrightarrow{DC}) \equiv -\dfrac{\pi}{2} \ [2\pi]$. Le triangle $BDC$ est rectangle isocèle en $D$ ; avec 2) b), $ABDC$ est un **carré**.

**b)** On écrit $f(z) = \dfrac{z - z_C}{z - z_B}$, donc $|f(z)| = \dfrac{MC}{MB}$. Un module égal à $1$ signifie que les deux distances sont égales.

$|f(z)| = 1 \iff MC = MB$, avec $M \neq B$ (automatique car $MB = MC$ et $B \neq C$).

Conclusion : $|f(z)| = 1 \iff MC = MB$ : $\Gamma_1$ est la **médiatrice de $[BC]$**.

**c)** Un complexe non nul est imaginaire pur quand son argument vaut $\dfrac{\pi}{2}$ modulo $\pi$ ; ici l'argument de $f(z)$ est l'angle $(\overrightarrow{MB}, \overrightarrow{MC})$. On ajoute le cas $f(z) = 0$, c'est-à-dire $M = C$.

Un angle droit en $M$ sur $[BC]$ signifie que $M$ est sur le cercle de diamètre $[BC]$ ; $B$ est exclu car $f$ n'y est pas définie.

Conclusion : $f(z)$ imaginaire pur $\iff M = C$ ou $(\overrightarrow{MB}, \overrightarrow{MC}) \equiv \dfrac{\pi}{2} \ [\pi]$ : $\Gamma_2$ est le **cercle de diamètre $[BC]$ privé de $B$**.

**d)** On réduit $f(z) - 1$ au même dénominateur : le $z$ disparaît du numérateur, ce qui ramène la condition à une distance $MB$.
$$z_B - z_C = (3 - 3i) - (4 + 2i) = -1 - 5i, \qquad |-1 - 5i| = \sqrt{1 + 25} = \sqrt{26}$$

Conclusion : $f(z) - 1 = \dfrac{(z - z_C) - (z - z_B)}{z - z_B} = \dfrac{z_B - z_C}{z - z_B} = \dfrac{-1 - 5i}{z - z_B}$, donc $|f(z) - 1| = \dfrac{\sqrt{26}}{MB}$.

$\dfrac{\sqrt{26}}{MB} = \sqrt{2} \iff MB = \dfrac{\sqrt{26}}{\sqrt{2}} = \sqrt{13}$.

$|f(z) - 1| = \sqrt{2} \iff MB = \sqrt{13}$ : $\Gamma_3$ est le **cercle de centre $B$ et de rayon $\sqrt{13}$**.

**e)** On utilise le carré $ABDC$ obtenu en 3) a) : ses côtés ont la même longueur et ses angles sont droits.
$$AB = |2 - 3i| = \sqrt{4 + 9} = \sqrt{13}$$

Conclusion : $AB = AC = DB = DC = \sqrt{13}$ ($ABDC$ est un carré de côté $\sqrt{13}$) :
- $A$ et $D$ sont équidistants de $B$ et $C$, donc sur $\Gamma_1$ ;
- les angles en $A$ et en $D$ sont droits, donc $A, D \in \Gamma_2$ ;
- $AB = DB = \sqrt{13}$, donc $A, D \in \Gamma_3$.
