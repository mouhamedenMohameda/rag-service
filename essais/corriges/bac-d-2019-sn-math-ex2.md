**1) a)** On cherche $\delta = x + iy$ tel que $\delta^2 = -3 + 4i$, avec trois équations : parties réelles, modules ($|-3 + 4i| = \sqrt{9 + 16} = 5$) et parties imaginaires.
$$2x^2 = -3 + 5 = 2, \qquad 2y^2 = 5 + 3 = 8$$

Conclusion : $\delta = x + iy$ avec $\delta^2 = -3 + 4i$ : $x^2 - y^2 = -3$, $x^2 + y^2 = 5$, $2xy = 4 > 0$. Donc $x^2 = 1$, $y^2 = 4$, même signe : les racines carrées sont $1 + 2i$ et $-1 - 2i$.

**b)** On calcule le discriminant $\Delta = b^2 - 4ac$ avec $a = 1$, $b = 3 - 6i$, $c = -6 - 10i$ ; on reconnaît le nombre de a), puis on applique $z = \dfrac{-b \pm \delta}{2}$.
$$(3 - 6i)^2 = 9 - 36i + 36i^2, \qquad \dfrac{-3 + 6i + 1 + 2i}{2} = \dfrac{-2 + 8i}{2}, \qquad \dfrac{-3 + 6i - 1 - 2i}{2} = \dfrac{-4 + 4i}{2}$$

Conclusion : $\Delta = (3 - 6i)^2 + 4(6 + 10i) = 9 - 36i - 36 + 24 + 40i = -3 + 4i = (1 + 2i)^2$. Donc $z = \dfrac{-3 + 6i \pm (1 + 2i)}{2}$ : $z = -1 + 4i$ ou $z = -2 + 2i$.

**2) a)** Chaque affixe $x + iy$ donne le point de coordonnées $(x;y)$.

Conclusion : on place $A(-2;2)$, $B(0;1)$ et $C(-1;4)$ : l'abscisse est la partie réelle de l'affixe, l'ordonnée sa partie imaginaire.

**b)** On calcule le quotient $\dfrac{z_C - z_A}{z_B - z_A}$ : son module donne $\dfrac{AC}{AB}$, son argument l'angle en $A$.
$$z_C - z_A = 1 + 2i, \qquad z_B - z_A = 2 - i, \qquad i(2 - i) = 2i - i^2 = 1 + 2i$$

Conclusion : $\dfrac{z_C - z_A}{z_B - z_A} = \dfrac{1 + 2i}{2 - i} = \dfrac{i(2 - i)}{2 - i} = i$ : $AC = AB$ et $(\overrightarrow{AB}, \overrightarrow{AC}) \equiv \dfrac{\pi}{2}$. $ABC$ est **rectangle isocèle en $A$**.

**c)** On traduit le parallélogramme $ABDC$ par une égalité de vecteurs (attention à l'ordre des sommets), puis par une égalité d'affixes.
$$z_D - z_C = z_B - z_A \iff z_D = i + (-1 + 4i) - (-2 + 2i)$$

Conclusion : $\overrightarrow{AB} = \overrightarrow{CD} \iff z_D = z_B + z_C - z_A = 1 + 3i$.

**3)** On reconnaît $z + 1 - 4i = z - z_C$ et $z - i = z - z_B$ : le module de $f(z)$ est $\dfrac{MC}{MB}$ et un argument est l'angle $(\overrightarrow{MB}, \overrightarrow{MC})$.

Conclusion : $f(z) = \dfrac{z - z_C}{z - z_B}$.

**a)** Un module égal à $1$ signifie que $M$ est à égale distance de $B$ et de $C$.

Conclusion : $|f(z)| = 1 \iff MC = MB$ : $\Gamma_1$ est la **médiatrice de $[BC]$**.

**b)** Un complexe non nul est imaginaire pur quand son argument vaut $\dfrac{\pi}{2}$ modulo $\pi$ ; on ajoute le cas $f(z) = 0$, c'est-à-dire $M = C$. Un angle droit en $M$ sur $[BC]$ place $M$ sur le cercle de diamètre $[BC]$ ; $B$ est exclu car $f$ n'y est pas définie.

Conclusion : $f(z)$ imaginaire pur $\iff M = C$ ou $(\overrightarrow{MB}, \overrightarrow{MC}) \equiv \dfrac{\pi}{2} \ [\pi]$ : $\Gamma_2$ est le **cercle de diamètre $[BC]$ privé de $B$**.

**c)** On réduit $f(z) - 1$ au même dénominateur : le $z$ disparaît du numérateur, ce qui ramène la condition à une distance $MB$.
$$z_B - z_C = i - (-1 + 4i) = 1 - 3i, \qquad |1 - 3i| = \sqrt{10}, \qquad \dfrac{\sqrt{10}}{\sqrt{2}} = \sqrt{5}$$

$AB = |z_B - z_A| = |2 - i| = \sqrt{5}$.

Conclusion : $f(z) - 1 = \dfrac{z_B - z_C}{z - z_B} = \dfrac{1 - 3i}{z - z_B}$, donc $|f(z) - 1| = \dfrac{\sqrt{10}}{MB}$. Ainsi $|f(z) - 1| = \sqrt{2} \iff MB = \sqrt{5}$ : $\Gamma_3$ est le **cercle de centre $B$ et de rayon $\sqrt{5}$** (il passe par $A$).

**4) a)** On met $z_A$ sous forme trigonométrique (module, puis on reconnaît le cosinus et le sinus d'un angle connu), puis on applique la formule de Moivre : $\left(r(\cos\theta + i\sin\theta)\right)^n = r^n(\cos n\theta + i\sin n\theta)$.
$$|z_A| = \sqrt{4 + 4} = 2\sqrt{2}, \qquad \cos\dfrac{3\pi}{4} = -\dfrac{\sqrt{2}}{2}, \qquad \sin\dfrac{3\pi}{4} = \dfrac{\sqrt{2}}{2}$$

Conclusion : $|z_A| = 2\sqrt{2}$ et $z_A = 2\sqrt{2}\left(-\dfrac{\sqrt{2}}{2} + i\dfrac{\sqrt{2}}{2}\right)$, donc $\arg z_A \equiv \dfrac{3\pi}{4}$ et

$z_n = (2\sqrt{2})^n\left(\cos\dfrac{3n\pi}{4} + i\sin\dfrac{3n\pi}{4}\right)$.

**b)** La distance $OM$ est le module de l'affixe de $M$ ; on le lit sur la forme trigonométrique de a) avec $n = 2019$.

Conclusion : $OM_{2019} = |z_{2019}| = (2\sqrt{2})^{2019}$.
