**1. a)** On résout une équation du second degré à coefficients réels avec le discriminant réduit $\Delta' = b'^2 - ac$ (ici $b' = 1$). S'il est négatif, on l'écrit comme le carré d'un imaginaire pur ; les solutions sont $\dfrac{-b' \pm \delta}{a}$.

$$\Delta' = 1^2 - 1 \times 10 = -9 = (3i)^2.$$

Les solutions sont $-1 + 3i$ et $-1 - 3i$ ; celle de partie imaginaire négative est $z_2$.

Conclusion : $\Delta' = 1 - 10 = -9 = (3i)^2$, donc $z = -1 \pm 3i$ : $z_1 = -1 + 3i$ et $z_2 = -1 - 3i$.

**b)** Même méthode, avec $b' = -2$.

$$\Delta' = (-2)^2 - 1 \times 20 = -16 = (4i)^2.$$

Conclusion : $\Delta' = 4 - 20 = -16 = (4i)^2$, donc $z = 2 \pm 4i$ : $z_3 = 2 + 4i$ et $z_4 = 2 - 4i$.

**2) a)** Le point d'affixe $a + ib$ a pour coordonnées $(a;b)$. On calcule d'abord $z_E = z_3 - 2i = 2 + 2i$.

Conclusion : on place $A(-1;3)$, $B(-1;-3)$, $K(2;4)$, $L(2;-4)$ et $E(2;2)$.

**b)** On calcule la forme algébrique, puis le module $|z| = \sqrt{a^2 + b^2}$ ; on factorise par le module et on reconnaît un angle connu.

$z_E = 2 + 4i - 2i = 2 + 2i$ et $|z_E| = \sqrt{4 + 4} = 2\sqrt{2}$, donc $z_E = 2\sqrt{2}\left(\dfrac{\sqrt{2}}{2} + i\dfrac{\sqrt{2}}{2}\right)$.

Conclusion : $z_E = 2 + 4i - 2i = 2 + 2i = 2\sqrt{2}\left(\cos\dfrac{\pi}{4} + i\sin\dfrac{\pi}{4}\right)$.

**c)** Un quadrilatère $ABLE$ est un parallélogramme si $\overrightarrow{AB} = \overrightarrow{EL}$, c'est-à-dire $z_B - z_A = z_L - z_E$. Pour le triangle, on compare les longueurs $AK = |z_K - z_A|$ et $AE = |z_E - z_A|$, puis on teste l'angle en $A$.

$z_B - z_A = -6i$ et $z_L - z_E = 2 - 4i - 2 - 2i = -6i$.

Conclusion : $z_B - z_A = -6i$ et $z_L - z_E = -6i$ : $\overrightarrow{AB} = \overrightarrow{EL}$, donc $ABLE$ est un **parallélogramme**.

(Ce n'est ni un rectangle ni un losange : $\overrightarrow{AB} \cdot \overrightarrow{AE} = 0 \times 3 + (-6)(-1) = 6 \neq 0$, et $AB = 6 \neq AE = \sqrt{10}$.)

$z_K - z_A = 3 + i$ et $z_E - z_A = 3 - i$, donc $AK = AE = \sqrt{9 + 1} = \sqrt{10}$.

Conclusion : $z_K - z_A = 3 + i$ et $z_E - z_A = 3 - i$, donc $AK = AE = \sqrt{10}$ : le triangle $AKE$ est **isocèle en $A$**.

Il n'est pas rectangle : $KE = 2$, et $\dfrac{z_E - z_A}{z_K - z_A} = \dfrac{3 - i}{3 + i} = \dfrac{4 - 3i}{5}$ n'est pas imaginaire pur.

**3)** On reconnaît dans $f(z)$ un quotient de la forme $\dfrac{z - z_K}{z - z_A}$ : son module est le quotient des distances $\dfrac{MK}{MA}$. Pour $f(z) - 1$, on réduit au même dénominateur.

$z_K = 2 + 4i$ et $z_A = -1 + 3i$, donc $z - 2 - 4i = z - z_K$ et $z + 1 - 3i = z - z_A$.

$f(z) = \dfrac{z - z_K}{z - z_A}$, défini pour $M \neq A$.
- $|f(z)| = 1 \iff MK = MA$ : $\Gamma_1$ est la **médiatrice de $[AK]$**.
- $f(z) - 1 = \dfrac{z_A - z_K}{z - z_A} = \dfrac{-3 - i}{z - z_A}$, donc $|f(z) - 1| = \dfrac{\sqrt{10}}{MA}$. Ainsi $|f(z) - 1| = \sqrt{10} \iff MA = 1$ : $\Gamma_2$ est le **cercle de centre $A$ et de rayon $1$**.

Conclusion : $\Gamma_1$ est la médiatrice de $[AK]$ et $\Gamma_2$ le cercle de centre $A$ et de rayon $1$.
