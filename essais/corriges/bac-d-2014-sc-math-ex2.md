**1) a)** Pour écrire un quotient sous forme algébrique, on multiplie le numérateur et le dénominateur par le conjugué du dénominateur : $(a + ib)(a - ib) = a^2 + b^2$ est réel. Pour le carré, on développe avec $i^2 = -1$.

$(3 + 4i)(3 - 4i) = 9 + 16 = 25$ et $(-1 + 7i)(3 - 4i) = -3 + 4i + 21i - 28i^2 = 25 + 25i$.

$(1 + i)^2 = 1 + 2i + i^2 = 2i$.

$(1 + 3i)(1 - 3i) = 10$ et $(4 - 8i)(1 - 3i) = 4 - 12i - 8i + 24i^2 = -20 - 20i$.

Conclusion :
$$z_1 = \dfrac{(-1 + 7i)(3 - 4i)}{25} = \dfrac{25 + 25i}{25} = 1 + i, \qquad z_2 = (1 + i)^2 = 2i, \qquad z_3 = \dfrac{(4 - 8i)(1 - 3i)}{10} = \dfrac{-20 - 20i}{10} = -2 - 2i.$$

**b)** On calcule le module $\sqrt{a^2 + b^2}$, on factorise par ce module, et on reconnaît le cosinus et le sinus d'un angle connu.

$|z_1| = \sqrt{2}$ et $\dfrac{z_1}{\sqrt{2}} = \dfrac{\sqrt{2}}{2} + i\dfrac{\sqrt{2}}{2}$ ; $|z_2| = 2$ et $\dfrac{z_2}{2} = i$ ; $|z_3| = \sqrt{8} = 2\sqrt{2}$ et $\dfrac{z_3}{2\sqrt{2}} = -\dfrac{\sqrt{2}}{2} - i\dfrac{\sqrt{2}}{2}$.

Conclusion :
- $z_1 = \sqrt{2}\left(\cos\dfrac{\pi}{4} + i\sin\dfrac{\pi}{4}\right)$ ;
- $z_2 = 2\left(\cos\dfrac{\pi}{2} + i\sin\dfrac{\pi}{2}\right)$ ;
- $z_3 = 2\sqrt{2}\left(\cos\left(-\dfrac{3\pi}{4}\right) + i\sin\left(-\dfrac{3\pi}{4}\right)\right)$.

**2. a)** Le point d'affixe $a + ib$ a pour coordonnées $(a;b)$.

Conclusion : on place $A(1;1)$, $B(0;2)$ et $C(-2;-2)$. Leurs affixes sont $z_1$, $z_2$ et $z_3$.

**b)** Le triangle est rectangle en $A$ si le quotient $\dfrac{z_C - z_A}{z_B - z_A}$ est imaginaire pur, car son argument mesure l'angle $(\overrightarrow{AB}, \overrightarrow{AC})$.

$z_C - z_A = -3 - 3i$ et $z_B - z_A = -1 + i$ ; on multiplie par le conjugué $-1 - i$, avec $(-1 + i)(-1 - i) = 2$ :
$$\dfrac{z_C - z_A}{z_B - z_A} = \dfrac{-3 - 3i}{-1 + i} = \dfrac{(-3 - 3i)(-1 - i)}{2} = \dfrac{6i}{2} = 3i.$$

Conclusion : c'est un imaginaire pur, donc $(\overrightarrow{AB}, \overrightarrow{AC}) \equiv \dfrac{\pi}{2} \ [2\pi]$ : le triangle $ABC$ est **rectangle en $A$**.

**c)** On reconnaît $z + 2 + 2i = z - z_C$ et $z - 2i = z - z_B$ ; le module d'un quotient est le quotient des modules, c'est-à-dire des distances $MC$ et $MB$.

$\left|\dfrac{z + 2 + 2i}{z - 2i}\right| = 1 \iff |z - z_C| = |z - z_B| \iff MC = MB$ (avec $M \neq B$, automatique sur cet ensemble).

Conclusion : $\Delta$ est la **médiatrice de $[BC]$**.

**d)** $ABCD$ est un parallélogramme si $\overrightarrow{AB} = \overrightarrow{DC}$, c'est-à-dire $z_B - z_A = z_C - z_D$.

$ABCD$ est un parallélogramme $\iff \overrightarrow{AB} = \overrightarrow{DC} \iff z_D = z_A + z_C - z_B = 1 + i - 2 - 2i - 2i = -1 - 3i$.

Conclusion : $z_D = -1 - 3i$. Comme l'angle en $A$ est droit, $ABCD$ est même un **rectangle**.

**3)** On résout avec le discriminant réduit $\Delta' = b'^2 - ac$ (ici $b' = 1$), écrit comme le carré d'un imaginaire pur.

$$\Delta' = 1^2 - 10 = -9 = (3i)^2, \qquad z = -1 \pm 3i.$$

Conclusion : $\Delta' = 1 - 10 = -9 = (3i)^2$, donc $S = \{-1 - 3i ;\ -1 + 3i\}$.
