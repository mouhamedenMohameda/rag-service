**1) a)** On développe avec $(a + b)^2 = a^2 + 2ab + b^2$, en remplaçant $i^2$ par $-1$.
$$2^2 = 4, \qquad 2 \times 2 \times 3i = 12i, \qquad (3i)^2 = 9i^2 = -9$$

Conclusion : $(2 + 3i)^2 = 4 + 12i - 9 = -5 + 12i$.

**b)** On calcule le discriminant $\Delta = b^2 - 4ac$ avec $b = -(4 - i)$ et $c = 5 - 5i$ ; on reconnaît le carré de a), puis on applique $z = \dfrac{-b \pm \delta}{2}$.
$$(4 - i)^2 = 16 - 8i + i^2 = 15 - 8i, \qquad \dfrac{4 - i + 2 + 3i}{2} = \dfrac{6 + 2i}{2}, \qquad \dfrac{4 - i - 2 - 3i}{2} = \dfrac{2 - 4i}{2}$$

Conclusion : $\Delta = (4 - i)^2 - 4(5 - 5i) = 16 - 8i - 1 - 20 + 20i = -5 + 12i = (2 + 3i)^2$. Donc $z = \dfrac{4 - i \pm (2 + 3i)}{2}$ : $z = 3 + i$ ou $z = 1 - 2i$.

**2) a)** On remplace $z$ par $3i$ en utilisant $(3i)^2 = -9$ et $(3i)^3 = -27i$. Puis on développe la forme proposée et on identifie les coefficients ; pour diviser par $-3i$, on multiplie par le conjugué.
$$(8 + 7i)(3i) = 24i + 21i^2 = -21 + 24i, \qquad b = \dfrac{-15 - 15i}{-3i} = \dfrac{5 + 5i}{i} = (5 + 5i)(-i) = 5 - 5i$$

Conclusion : $P(3i) = -27i - (4 + 2i)(-9) + (8 + 7i)(3i) - 15 - 15i = -27i + 36 + 18i + 24i - 21 - 15 - 15i = 0$.

$(z - 3i)(z^2 + az + b) = z^3 + (a - 3i)z^2 + (b - 3ia)z - 3ib$. Par identification : $a = -4 + i$ et $-3ib = -15 - 15i$, donc $b = 5 - 5i$. On vérifie $b - 3ia = 5 - 5i + 12i + 3 = 8 + 7i$.

**b)** $P(z) = 0 \iff z = 3i$ ou $z^2 + az + b = 0$. On remarque que ce second facteur est exactement le trinôme de 1) b), déjà résolu.

Conclusion : $z^2 + az + b = z^2 - (4 - i)z + 5 - 5i$ : c'est l'équation du 1) b). Solutions de $P(z) = 0$ : $3i$, $3 + i$ et $1 - 2i$.

**3) a)** On place $A(0;3)$, $B(3;1)$ et $C(1;-2)$. Pour la nature du triangle, on calcule le quotient $\dfrac{z_C - z_B}{z_A - z_B}$, en multipliant par le conjugué du dénominateur ($|-3 + 2i|^2 = 13$).
$$z_C - z_B = -2 - 3i, \qquad z_A - z_B = -3 + 2i, \qquad (-2 - 3i)(-3 - 2i) = 6 + 4i + 9i + 6i^2 = 13i$$

Conclusion : $\dfrac{z_C - z_B}{z_A - z_B} = \dfrac{-2 - 3i}{-3 + 2i} = \dfrac{(-2 - 3i)(-3 - 2i)}{13} = \dfrac{13i}{13} = i$ : $BC = BA$ et $(\overrightarrow{BA}, \overrightarrow{BC}) \equiv \dfrac{\pi}{2}$. $ABC$ est **rectangle isocèle en $B$**.

**b)** On traduit le parallélogramme $ABCD$ par une égalité de vecteurs, puis par une égalité d'affixes : $z_B - z_A = z_C - z_D$. On place ensuite $D(-2;0)$.

Conclusion : $\overrightarrow{AB} = \overrightarrow{DC} \iff z_D = z_A + z_C - z_B = 3i + 1 - 2i - 3 - i = -2$.

**c)** Le centre d'un parallélogramme est le milieu de ses diagonales : on calcule le milieu de $[AC]$ (et, pour vérifier, celui de $[BD]$).
$$\dfrac{z_A + z_C}{2}, \qquad \dfrac{z_B + z_D}{2}$$

Conclusion : le milieu de $[AC]$ a pour affixe $\dfrac{3i + 1 - 2i}{2} = \dfrac{1}{2} + \dfrac{1}{2}i = z_I$ (et c'est aussi le milieu de $[BD]$ : $\frac{3 + i - 2}{2}$). $I$ est donc le centre du parallélogramme $ABCD$ (qui est même un carré).

**4) a)** On calcule le module, on le met en facteur et on reconnaît $\cos\dfrac{\pi}{4} = \sin\dfrac{\pi}{4} = \dfrac{\sqrt{2}}{2}$.
$$|1 + i| = \sqrt{1 + 1}, \qquad \dfrac{1}{\sqrt{2}} = \dfrac{\sqrt{2}}{2}$$

Conclusion : $|\alpha| = \sqrt{2}$ et $\alpha = \sqrt{2}\left(\dfrac{\sqrt{2}}{2} + i\dfrac{\sqrt{2}}{2}\right) = \sqrt{2}\,e^{i\frac{\pi}{4}}$.

**b)** Le module d'une puissance est la puissance du module. Une suite est géométrique quand on passe d'un terme au suivant en multipliant par une constante.

Conclusion : $V_n = |\alpha|^n = (\sqrt{2})^n$, donc $V_{n+1} = \sqrt{2}\,V_n$ : suite géométrique de raison $\sqrt{2}$ et de premier terme $V_0 = 1$.

**c)** La raison $\sqrt{2} > 1$ et $V_0 > 0$ : la suite est croissante, on cherche le premier rang qui dépasse $2020$. Pour $z_p$, on utilise $\left(\sqrt{2}\,e^{i\frac{\pi}{4}}\right)^p = (\sqrt{2})^p e^{i\frac{p\pi}{4}}$ et on retire des tours complets ($2\pi$).
$$(\sqrt{2})^{2k} = 2^k, \qquad \dfrac{11\pi}{2} = 6\pi - \dfrac{\pi}{2}$$

Conclusion : $(V_n)$ est croissante, $V_{21} = 2^{10}\sqrt{2} \approx 1448 < 2020$ et $V_{22} = 2^{11} = 2048 \geq 2020$ : $p = 22$.

$z_{22} = 2^{11}e^{i\frac{22\pi}{4}} = 2^{11}e^{i\frac{11\pi}{2}} = 2^{11}e^{-i\frac{\pi}{2}} = -2048i$ : $z_{22}$ est imaginaire pur.
