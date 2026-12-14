**1)** Équation du second degré à coefficients réels : on calcule le discriminant réduit ($b' = -1$) ; s'il est négatif, les solutions sont complexes conjuguées.

$\Delta' = (-1)^2 - 5 = -4 = (2i)^2$, donc $z = 1 \pm 2i$.

Conclusion : $S = \{1 - 2i ;\ 1 + 2i\}$.

**2)** On remplace $z$ par $1 - 2i$, on simplifie le numérateur et le dénominateur, puis on sépare partie réelle et partie imaginaire.
$$p = f(1 - 2i) = \dfrac{1 - 2i - 2 - i}{1 - 2i + 3 + 2i} = \dfrac{-1 - 3i}{4}.$$

Conclusion : $p = -\dfrac{1}{4} - \dfrac{3}{4}i$.

**3) a)** Un point d'affixe $x + iy$ a pour coordonnées $(x;y)$.

Conclusion : on place $A(2;1)$, $B(-3;-2)$ et $C(1;2)$.

**b)** On calcule $q$ en multipliant par le conjugué du dénominateur. Ensuite, on remarque que $f(z) = \dfrac{z - z_A}{z - z_B}$ : le module de $q$ est $\dfrac{CA}{CB}$ et son argument l'angle $(\overrightarrow{CB}, \overrightarrow{CA})$.
$$q = f(z_C) = \dfrac{1 + 2i - 2 - i}{1 + 2i + 3 + 2i} = \dfrac{-1 + i}{4 + 4i} = \dfrac{(-1 + i)(4 - 4i)}{32} = \dfrac{8i}{32} = \dfrac{i}{4}.$$

Sous forme trigonométrique : $q = \dfrac{1}{4}\left(\cos\dfrac{\pi}{2} + i\sin\dfrac{\pi}{2}\right)$.

Comme $f(z) = \dfrac{z - z_A}{z - z_B}$ : $q = \dfrac{z_C - z_A}{z_C - z_B}$, donc $(\overrightarrow{CB}, \overrightarrow{CA}) \equiv \dfrac{\pi}{2} \ [2\pi]$.

Conclusion : le triangle $ABC$ est **rectangle en $C$** (avec $CA = \dfrac{1}{4}CB$).

**c)** On traduit chaque condition en distances ou en angles à l'aide de $f(z) = \dfrac{z - z_A}{z - z_B}$, où $|z - z_A| = MA$ et $|z - z_B| = MB$. Pour $\Gamma_3$, on simplifie d'abord $f(z) - 1$.

- $|f(z)| = 1 \iff MA = MB$ : $\Gamma_1$ est la **médiatrice de $[AB]$**.
- $f(z)$ imaginaire pur $\iff M = A$ ou $(\overrightarrow{MB}, \overrightarrow{MA}) \equiv \dfrac{\pi}{2} \ [\pi]$ : $\Gamma_2$ est le **cercle de diamètre $[AB]$ privé de $B$**. Il passe par $C$.
- $f(z) - 1 = \dfrac{z - z_A - (z - z_B)}{z - z_B} = \dfrac{z_B - z_A}{z - z_B} = \dfrac{-5 - 3i}{z - z_B}$, donc $|f(z) - 1| = \dfrac{\sqrt{34}}{MB}$. Ainsi $|f(z) - 1| = 2\sqrt{34} \iff MB = \dfrac{1}{2}$ : $\Gamma_3$ est le **cercle de centre $B$ et de rayon $\dfrac{1}{2}$**.

Conclusion : on trace la médiatrice de $[AB]$, le cercle de centre $\left(-\dfrac{1}{2};-\dfrac{1}{2}\right)$ (milieu de $[AB]$) et de rayon $\dfrac{\sqrt{34}}{2}$ privé de $B$, et le petit cercle de centre $B$ et de rayon $\dfrac{1}{2}$.
