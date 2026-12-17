**1) a)** On résout avec le discriminant réduit $\Delta' = b'^2 - ac$ (ici $b' = -3$). S'il est négatif, on l'écrit comme le carré d'un imaginaire pur ; les solutions sont $\dfrac{-b' \pm \delta}{a}$.

$$z = 3 \pm 4i.$$

Conclusion : $\Delta' = (-3)^2 - 25 = -16 = (4i)^2$, donc $z_1 = 3 + 4i$ et $z_2 = 3 - 4i$.

**b)** Même méthode, avec $b' = -4$.

$$z = 4 \pm 3i.$$

Conclusion : $\Delta' = (-4)^2 - 25 = -9 = (3i)^2$, donc $z_3 = 4 + 3i$ et $z_4 = 4 - 3i$.

**c)** On calcule d'abord la forme algébrique de chaque nombre, puis son module, et on factorise par le module pour reconnaître un angle connu.

$|7 + 7i| = \sqrt{49 + 49} = 7\sqrt{2}$ et $|25i| = 25$.

Conclusion : $z_1 + z_3 = 7 + 7i = 7\sqrt{2}\left(\dfrac{\sqrt{2}}{2} + i\dfrac{\sqrt{2}}{2}\right) = 7\sqrt{2}\left(\cos\dfrac{\pi}{4} + i\sin\dfrac{\pi}{4}\right)$. $z_1 z_3 = (3 + 4i)(4 + 3i) = 12 + 9i + 16i - 12 = 25i = 25\left(\cos\dfrac{\pi}{2} + i\sin\dfrac{\pi}{2}\right)$.

**2) a)** Le point d'affixe $a + ib$ a pour coordonnées $(a;b)$.

Conclusion : $A(3 ; 4)$, $B(4 ; 3)$, $C(4 ; 4)$.

**b)** On remplace $z$ par $4 + 4i$. Pour interpréter, on reconnaît $f(z) = \dfrac{z - z_B}{z - z_A}$ : son module est $\dfrac{MB}{MA}$ et son argument mesure l'angle $(\overrightarrow{MA}, \overrightarrow{MB})$.

Conclusion : $f(4 + 4i) = \dfrac{4 + 4i - 4 - 3i}{4 + 4i - 3 - 4i} = \dfrac{i}{1} = i$.

Pour $z \neq z_A$ : $f(z) = \dfrac{z - z_B}{z - z_A}$, donc $|f(z)| = \dfrac{MB}{MA}$ et $\arg f(z) \equiv (\overrightarrow{MA}, \overrightarrow{MB}) \ [2\pi]$.

$i$ a pour module $1$ et pour argument $\dfrac{\pi}{2}$. Ainsi $f(z_C) = i$ donne $\dfrac{CB}{CA} = 1$ et $(\overrightarrow{CA}, \overrightarrow{CB}) \equiv \dfrac{\pi}{2} \ [2\pi]$ : le triangle $ABC$ est **rectangle isocèle en $C$**.

**c)** On traduit chaque condition en distances ou en angles grâce à l'interprétation de b). Un nombre non nul est imaginaire pur si son argument vaut $\dfrac{\pi}{2}$ modulo $\pi$ ; on n'oublie pas le cas $f(z) = 0$.

Le milieu de $[AB]$ est $\left(\dfrac{3 + 4}{2};\dfrac{4 + 3}{2}\right) = \left(\dfrac{7}{2};\dfrac{7}{2}\right)$ et $AB = |1 - i| = \sqrt{2}$.

Conclusion : $M \in \Gamma_1 \iff MB = MA$ : $\Gamma_1$ est la **médiatrice de $[AB]$**. Elle passe par le milieu $\left(\frac{7}{2} ; \frac{7}{2}\right)$ et est perpendiculaire à $\overrightarrow{AB}(1 ; -1)$ : c'est la droite d'équation $y = x$.

$f(z)$ imaginaire pur $\iff f(z) = 0$ (soit $M = B$) ou $(\overrightarrow{MA}, \overrightarrow{MB}) \equiv \dfrac{\pi}{2} \ [\pi]$. Donc $\Gamma_2$ est le **cercle de diamètre $[AB]$ privé de $A$**, de centre $\left(\frac{7}{2} ; \frac{7}{2}\right)$ et de rayon $\dfrac{AB}{2} = \dfrac{\sqrt{2}}{2}$.
