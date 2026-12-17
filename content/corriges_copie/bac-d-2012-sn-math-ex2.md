**1. a)** Équation du second degré à coefficients réels : on calcule le discriminant réduit ($b' = -2$) ; s'il est négatif, les solutions sont complexes conjuguées.

$\Delta' = (-2)^2 - 5 = -1 = i^2$, donc $z = 2 \pm i$.

Conclusion : $z_1 = 2 + i$ et $z_2 = 2 - i$ (car $\operatorname{Im}(z_1) = 1 > 0$).

**b)** On calcule le module, puis on le met en facteur pour reconnaître le cosinus et le sinus d'un angle connu.

$|2 + 2i| = \sqrt{4 + 4} = 2\sqrt{2}$.

Conclusion : $z_3 = i + z_1 = 2 + 2i = 2\sqrt{2}\left(\dfrac{\sqrt{2}}{2} + i\dfrac{\sqrt{2}}{2}\right) = 2\sqrt{2}\left(\cos\dfrac{\pi}{4} + i\sin\dfrac{\pi}{4}\right)$.

**2) a)** On calcule $z_B$, puis le quotient $\dfrac{z_A}{z_B}$ : son module est $\dfrac{OA}{OB}$ et son argument l'angle $(\overrightarrow{OB}, \overrightarrow{OA})$.

$z_A = 2 + i$ et $z_B = -1 - i + 2 - i = 1 - 2i$. On place $A(2;1)$ et $B(1;-2)$.
$$\dfrac{z_A}{z_B} = \dfrac{2 + i}{1 - 2i} = \dfrac{(2 + i)(1 + 2i)}{5} = \dfrac{5i}{5} = i.$$

Donc $OA = OB$ et $(\overrightarrow{OB}, \overrightarrow{OA}) \equiv \dfrac{\pi}{2} \ [2\pi]$.

Conclusion : le triangle $OAB$ est **rectangle isocèle en $O$**.

**b)** Dans le parallélogramme $OACB$, les côtés opposés sont représentés par des vecteurs égaux : $\overrightarrow{OA} = \overrightarrow{BC}$.

$OACB$ est un parallélogramme $\iff \overrightarrow{OA} = \overrightarrow{BC} \iff z_C - z_B = z_A \iff z_C = z_A + z_B = 3 - i$.

Conclusion : $C(3;-1)$. Avec 2) a) (deux côtés consécutifs égaux et perpendiculaires), $OACB$ est même un **carré**.

**3) a)** On remplace $z$ par $3 - i$ et on multiplie par le conjugué du dénominateur. Puis on remarque que $f(z) = \dfrac{z - z_A}{z - z_B}$, ce qui permet de lire $\omega$ en termes de distances et d'angle au point $C$.
$$\omega = f(3 - i) = \dfrac{1 - 2i}{2 + i} = \dfrac{(1 - 2i)(2 - i)}{5} = \dfrac{-5i}{5} = -i.$$

Comme $f(z) = \dfrac{z - z_A}{z - z_B}$ : $\dfrac{z_C - z_A}{z_C - z_B} = -i$. Donc $CA = CB$ et $(\overrightarrow{CB}, \overrightarrow{CA}) \equiv -\dfrac{\pi}{2} \ [2\pi]$.

Conclusion : $\omega = -i$ ; le triangle $ACB$ est rectangle isocèle en $C$ (ce qui confirme que $OACB$ est un carré).

**b)** Le module d'un quotient est le quotient des modules : $|f(z)| = \dfrac{MA}{MB}$. Les points équidistants de $A$ et $B$ forment la médiatrice.

Conclusion : $|f(z)| = 1 \iff MA = MB$ : $\Gamma_1$ est la **médiatrice de $[AB]$**. Elle passe par $O$ et par $C$ (car $OA = OB$ et $CA = CB$).

**c)** Un nombre est imaginaire pur s'il est nul ou d'argument $\pm\dfrac{\pi}{2}$ ; l'argument de $f(z)$ est l'angle $(\overrightarrow{MB}, \overrightarrow{MA})$.

Conclusion : $f(z)$ est imaginaire pur $\iff M = A$ ou $(\overrightarrow{MB}, \overrightarrow{MA}) \equiv \dfrac{\pi}{2} \ [\pi]$ : $\Gamma_2$ est le **cercle de diamètre $[AB]$ privé de $B$**. Il passe par $O$ et par $C$ (angles droits en $O$ et en $C$).

**d)** On simplifie $f(z) - 1$ en réduisant au même dénominateur, puis on prend le module.

$f(z) - 1 = \dfrac{(z - z_A) - (z - z_B)}{z - z_B} = \dfrac{z_B - z_A}{z - z_B} = \dfrac{-1 - 3i}{z - z_B}$, donc $|f(z) - 1| = \dfrac{\sqrt{10}}{MB}$.

Conclusion : $|f(z) - 1| = \sqrt{10} \iff MB = 1$ : $\Gamma_3$ est le **cercle de centre $B$ et de rayon $1$**.
