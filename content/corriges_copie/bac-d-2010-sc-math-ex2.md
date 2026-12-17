**1.** On résout l'équation du second degré à coefficients réels avec le discriminant réduit ($b = -4 = 2b'$, $b' = -2$) ; s'il est négatif, les solutions sont complexes conjuguées.
$$\Delta' = (-2)^2 - 13 = -9 = (3i)^2.$$

Donc $z = \dfrac{-b' \pm 3i}{1} = 2 \pm 3i$.

Conclusion : $z = 2 \pm 3i$ : $z_1 = 2 + 3i$ et $z_2 = 2 - 3i$ (car $\operatorname{Im}(z_1) = 3 > 0$).

**2. a)** On calcule la forme algébrique, puis le module $|z| = \sqrt{a^2 + b^2}$ et un argument $\theta$ tel que $\cos\theta = \dfrac{a}{|z|}$, $\sin\theta = \dfrac{b}{|z|}$.

$|3 + 3i| = \sqrt{18} = 3\sqrt{2}$ et $\cos\theta = \sin\theta = \dfrac{\sqrt2}{2}$, d'où $\theta = \dfrac{\pi}{4}$. De même $|2 - 2i| = \sqrt{8} = 2\sqrt{2}$, $\cos\theta = \dfrac{\sqrt2}{2}$, $\sin\theta = -\dfrac{\sqrt2}{2}$, d'où $\theta = -\dfrac{\pi}{4}$.

Conclusion : $z_A = 1 + z_1 = 3 + 3i = 3\sqrt{2}\left(\cos\dfrac{\pi}{4} + i\sin\dfrac{\pi}{4}\right)$.

$z_B = i + z_2 = 2 - 2i = 2\sqrt{2}\left(\cos\left(-\dfrac{\pi}{4}\right) + i\sin\left(-\dfrac{\pi}{4}\right)\right)$.

**b)** On place $A(3;3)$ et $B(2;-2)$. Pour la nature du triangle, on calcule $\dfrac{z_A - z_O}{z_B - z_O}$ : son argument est l'angle $(\overrightarrow{OB}, \overrightarrow{OA})$ et son module le rapport $\dfrac{OA}{OB}$.
$$\dfrac{z_A}{z_B} = \dfrac{3(1 + i)}{2(1 - i)} = \dfrac{3(1 + i)^2}{2 \times 2} = \dfrac{3}{2}i.$$

C'est un imaginaire pur, donc $(\overrightarrow{OB}, \overrightarrow{OA}) \equiv \dfrac{\pi}{2} \ [2\pi]$. (On le voit aussi avec les arguments : $\dfrac{\pi}{4} - \left(-\dfrac{\pi}{4}\right) = \dfrac{\pi}{2}$.)

Conclusion : le triangle $OAB$ est **rectangle en $O$** (il n'est pas isocèle : $OA = 3\sqrt{2}$ et $OB = 2\sqrt{2}$).

**c)** Dans un parallélogramme $OACB$, les côtés opposés sont représentés par des vecteurs égaux : $\overrightarrow{OA} = \overrightarrow{BC}$.

$OACB$ est un parallélogramme $\iff \overrightarrow{OA} = \overrightarrow{BC} \iff z_C - z_B = z_A \iff z_C = z_A + z_B = 5 + i$.

Conclusion : $C(5;1)$. Comme l'angle en $O$ est droit, $OACB$ est même un **rectangle**.

**d)** On reconnaît $\dfrac{z - z_B}{z - z_A}$ : son argument est l'angle $(\overrightarrow{MA}, \overrightarrow{MB})$. Un nombre est imaginaire (pur) s'il est nul ou d'argument $\pm\dfrac{\pi}{2}$.

$\dfrac{z - 2 + 2i}{z - 3 - 3i} = \dfrac{z - z_B}{z - z_A}$, défini pour $M \neq A$.

Ce nombre est imaginaire pur $\iff M = B$ ou $(\overrightarrow{MA}, \overrightarrow{MB}) \equiv \dfrac{\pi}{2} \ [\pi]$, c'est-à-dire $M$ voit $[AB]$ sous un angle droit.

Conclusion : $\Gamma$ est le **cercle de diamètre $[AB]$ privé du point $A$** : centre $\left(\dfrac{5}{2};\dfrac{1}{2}\right)$, rayon $\dfrac{AB}{2} = \dfrac{|-1 - 5i|}{2} = \dfrac{\sqrt{26}}{2}$. Il passe par $O$ et par $C$ (angles droits en $O$ et en $C$).
