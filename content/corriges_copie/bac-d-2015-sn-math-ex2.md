**1) a)** On remplace $z$ par $2$ dans le polynôme.

$2^3 = 8$, $10 \times 2^2 = 40$ et $33 \times 2 = 66$.

Conclusion : $P(2) = 8 - 40 + 66 - 34 = 0$.

**b)** On développe le produit, on ordonne selon les puissances de $z$, puis on identifie les coefficients avec ceux de $P(z)$.

Conclusion : $(z - 2)(z^2 + az + b) = z^3 + (a - 2)z^2 + (b - 2a)z - 2b$. Par identification : $a - 2 = -10$ et $-2b = -34$, donc $a = -8$ et $b = 17$ (et on vérifie $b - 2a = 33$). Ainsi $P(z) = (z - 2)(z^2 - 8z + 17)$.

**c)** Un produit est nul si et seulement si l'un de ses facteurs est nul. Le facteur du second degré se résout avec le discriminant réduit ($b' = -4$).

$z - 2 = 0 \iff z = 2$.

Conclusion : pour $z^2 - 8z + 17 = 0$ : $\Delta' = 16 - 17 = -1 = i^2$, d'où $z = 4 \pm i$. Les solutions sont $2$, $4 + i$ et $4 - i$. Avec l'ordre imposé : $z_2 = 4 - i$, $z_0 = 2$, $z_1 = 4 + i$.

**2) a)** On remplace $z_1$ et $z_2$ par leurs valeurs trouvées en 1) c).

Conclusion : $z_A = 4 + i + 3i = 4 + 4i$ et $z_B = 4 - i + i = 4$.

**b)** On calcule le module $\sqrt{a^2 + b^2}$, on factorise par ce module et on reconnaît un angle connu. Un réel strictement positif a pour argument $0$.

$|z_A| = \sqrt{16 + 16} = 4\sqrt{2}$ et $\dfrac{z_A}{4\sqrt{2}} = \dfrac{\sqrt{2}}{2} + i\dfrac{\sqrt{2}}{2}$.

Conclusion : $|z_A| = 4\sqrt{2}$, donc $z_A = 4\sqrt{2}\left(\cos\dfrac{\pi}{4} + i\sin\dfrac{\pi}{4}\right)$ ; $z_B = 4(\cos 0 + i\sin 0)$.

**c)** Le point d'affixe $a + ib$ a pour coordonnées $(a;b)$.

Conclusion : $A(4 ; 4)$, $B(4 ; 0)$, $C(6 ; 2)$.

**3) a)** On remplace $z$ par $6 + 2i$ et on simplifie. Pour interpréter, on reconnaît $f(z) = \dfrac{z - z_B}{z - z_A}$ : son module est $\dfrac{MB}{MA}$ et son argument mesure l'angle $(\overrightarrow{MA}, \overrightarrow{MB})$.

$z_C - 4 = 2 + 2i$ et $z_C - 4 - 4i = 2 - 2i$.

$$f(z_C) = \dfrac{2 + 2i}{2 - 2i} = \dfrac{(1 + i)^2}{(1 - i)(1 + i)} = \dfrac{2i}{2} = i.$$

Conclusion : comme $f(z) = \dfrac{z - z_B}{z - z_A}$, on a $\dfrac{CB}{CA} = |i| = 1$ et $(\overrightarrow{CA}, \overrightarrow{CB}) \equiv \dfrac{\pi}{2} \ [2\pi]$ : le triangle $ABC$ est **rectangle isocèle en $C$**.

**b)** Le module de $f(z)$ est le quotient des distances $\dfrac{MB}{MA}$. Le milieu de $[AB]$ est $(4;2)$ et $[AB]$ est vertical.

Conclusion : $|f(z)| = 1 \iff MB = MA$ : $\Gamma_1$ est la **médiatrice de $[AB]$**, c'est-à-dire la droite d'équation $y = 2$.

**c)** Un nombre non nul est imaginaire pur si son argument vaut $\dfrac{\pi}{2}$ modulo $\pi$ ; on n'oublie pas le cas $f(z) = 0$, c'est-à-dire $M = B$.

$AB = |z_B - z_A| = |-4i| = 4$.

Conclusion : $f(z)$ imaginaire pur $\iff M = B$ ou $(\overrightarrow{MA}, \overrightarrow{MB}) \equiv \dfrac{\pi}{2} \ [\pi]$ : $\Gamma_2$ est le **cercle de diamètre $[AB]$ privé de $A$**, de centre $(4 ; 2)$ et de rayon $2$.

**4)** On utilise la formule de Moivre : $\big(r(\cos\theta + i\sin\theta)\big)^n = r^n(\cos n\theta + i\sin n\theta)$.

$z_n = (4\sqrt{2})^n\left(\cos\dfrac{n\pi}{4} + i\sin\dfrac{n\pi}{4}\right)$.

**a)** Un point est sur l'axe des abscisses si son affixe est réelle, c'est-à-dire si sa partie imaginaire est nulle ; ici le module $(4\sqrt{2})^n$ n'est jamais nul.

Conclusion : $M_n$ est sur l'axe des abscisses $\iff \sin\dfrac{n\pi}{4} = 0 \iff \dfrac{n\pi}{4} = k\pi \iff n = 4k$, $k \in \mathbb{N}$ : les multiples de 4.

**b)** $OM_n$ est le module de $z_n$. La suite $(4\sqrt{2})^n$ est croissante (raison $4\sqrt{2} > 1$) : on cherche le premier rang qui dépasse $2015$.

$(4\sqrt{2})^4 = 4^4 \times (\sqrt{2})^4 = 256 \times 4 = 1024$.

Conclusion : $OM_n = |z_n| = (4\sqrt{2})^n$, suite croissante. $(4\sqrt{2})^4 = 1024 < 2015$ et $(4\sqrt{2})^5 = 4096\sqrt{2} \approx 5793 > 2015$. Donc $OM_n > 2015 \iff n \geq 5$.
