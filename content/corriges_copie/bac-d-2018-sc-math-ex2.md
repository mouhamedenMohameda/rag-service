**1) a)** On développe avec l'identité $(a - b)^2 = a^2 - 2ab + b^2$, en remplaçant $i^2$ par $-1$.
$$4^2 = 16, \qquad 2 \times 4 \times 2i = 16i, \qquad (2i)^2 = 4i^2 = -4$$

Conclusion : $(4 - 2i)^2 = 16 - 16i + 4i^2 = 12 - 16i$.

**b)** On calcule le discriminant $\Delta = b^2 - 4ac$ avec $a = 1$, $b = 2 - 4i$, $c = -6$. On reconnaît le carré de a), ce qui donne une racine carrée de $\Delta$, puis on applique $z = \dfrac{-b \pm \delta}{2a}$.
$$-4ac = 24, \qquad \dfrac{-2 + 4i + 4 - 2i}{2} = \dfrac{2 + 2i}{2}, \qquad \dfrac{-2 + 4i - 4 + 2i}{2} = \dfrac{-6 + 6i}{2}$$

Conclusion : $\Delta = (2 - 4i)^2 + 24 = 4 - 16i - 16 + 24 = 12 - 16i = (4 - 2i)^2$. Donc $z = \dfrac{-2 + 4i \pm (4 - 2i)}{2}$ : $z = 1 + i$ ou $z = -3 + 3i$.

**2) a)** On calcule le module et un argument de $z_A$ et $z_B$. Pour $z_C$, on utilise les règles : le module d'un quotient de puissances se calcule avec les modules, et l'argument se calcule par $3\arg z_B - 5\arg z_A$.
$$|z_A| = \sqrt{1 + 1} = \sqrt{2}, \qquad |z_B| = \sqrt{9 + 9} = 3\sqrt{2}, \qquad (3\sqrt{2})^3 = 27 \times 2\sqrt{2}, \qquad (\sqrt{2})^5 = 4\sqrt{2}$$

Conclusion : $z_A = \sqrt{2}\left(\cos\dfrac{\pi}{4} + i\sin\dfrac{\pi}{4}\right)$ et $z_B = 3\sqrt{2}\left(\cos\dfrac{3\pi}{4} + i\sin\dfrac{3\pi}{4}\right)$.

$|z_C| = \dfrac{(3\sqrt{2})^3}{(\sqrt{2})^5} = \dfrac{54\sqrt{2}}{4\sqrt{2}} = \dfrac{27}{2}$ et $\arg z_C \equiv 3 \times \dfrac{3\pi}{4} - 5 \times \dfrac{\pi}{4} = \pi \ [2\pi]$.

Donc $z_C = \dfrac{27}{2}(\cos\pi + i\sin\pi)$, c'est-à-dire $z_C = -\dfrac{27}{2}$.

**b)** Chaque affixe $x + iy$ donne le point de coordonnées $(x;y)$.

Conclusion : on place $A(1;1)$ et $B(-3;3)$ : l'abscisse est la partie réelle de l'affixe, l'ordonnée sa partie imaginaire.

**c)** On multiplie numérateur et dénominateur par le conjugué $\overline{z_A} = 1 - i$ (avec $|z_A|^2 = 2$). Le module du quotient donne $\dfrac{OB}{OA}$, son argument l'angle $(\overrightarrow{OA}, \overrightarrow{OB})$.
$$(-3 + 3i)(1 - i) = -3 + 3i + 3i - 3i^2$$

Conclusion : $\dfrac{z_B}{z_A} = \dfrac{(-3 + 3i)(1 - i)}{2} = \dfrac{-3 + 3i + 3i + 3}{2} = 3i$.

Donc $\dfrac{OB}{OA} = 3$ et $(\overrightarrow{OA}, \overrightarrow{OB}) \equiv \dfrac{\pi}{2} \ [2\pi]$ : les droites $(OA)$ et $(OB)$ sont perpendiculaires et $OB = 3\,OA$.

**3) a)** On multiplie par $z - 1 - i \neq 0$ pour obtenir une équation du premier degré, puis on isole $z$ en multipliant par le conjugué de $1 - i$. Pour l'interprétation, on écrit $f(z) = \dfrac{z - z_B}{z - z_A}$.
$$i(z - 1 - i) = iz - i + 1, \qquad \dfrac{(-2 + 2i)(1 + i)}{2} = \dfrac{-2 - 2i + 2i - 2}{2}$$

Conclusion : $f(z) = i \iff z + 3 - 3i = i(z - 1 - i) \iff z(1 - i) = -2 + 2i \iff z = \dfrac{-2 + 2i}{1 - i} = -2$.

Comme $f(z) = \dfrac{z - z_B}{z - z_A}$, le point $E(-2)$ vérifie $EB = EA$ et $(\overrightarrow{EA}, \overrightarrow{EB}) \equiv \dfrac{\pi}{2}$ : $AEB$ est rectangle isocèle en $E$.

**b)** $|f(z)| = \dfrac{MB}{MA}$ : un module égal à $1$ signifie que $M$ est à égale distance de $A$ et de $B$.

Conclusion : $|f(z)| = 1 \iff MB = MA$ : $\Gamma_1$ est la **médiatrice de $[AB]$**.

**c)** Un complexe non nul est imaginaire pur quand son argument vaut $\dfrac{\pi}{2}$ modulo $\pi$ ; ici l'argument de $f(z)$ est $(\overrightarrow{MA}, \overrightarrow{MB})$. $f(z)$ est nul quand $M = B$. Un angle droit en $M$ sur $[AB]$ signifie que $M$ est sur le cercle de diamètre $[AB]$ ; $A$ est exclu car $f$ n'y est pas définie.

Conclusion : $f(z)$ imaginaire pur ou nul $\iff M = B$ ou $(\overrightarrow{MA}, \overrightarrow{MB}) \equiv \dfrac{\pi}{2} \ [\pi]$ : $\Gamma_2$ est le **cercle de diamètre $[AB]$ privé de $A$**.

**d)** On réduit $f(z) - 1$ au même dénominateur : le $z$ disparaît du numérateur, ce qui ramène la condition à une distance $MA$.
$$z_A - z_B = (1 + i) - (-3 + 3i) = 4 - 2i, \qquad |4 - 2i| = \sqrt{16 + 4} = \sqrt{20}$$

Conclusion : $f(z) - 1 = \dfrac{z_A - z_B}{z - z_A} = \dfrac{4 - 2i}{z - z_A}$ et $|4 - 2i| = 2\sqrt{5}$, donc $|f(z) - 1| = \dfrac{2\sqrt{5}}{MA}$.

$|f(z) - 1| = \sqrt{5} \iff MA = 2$ : $\Gamma_3$ est le **cercle de centre $A$ et de rayon $2$**.
