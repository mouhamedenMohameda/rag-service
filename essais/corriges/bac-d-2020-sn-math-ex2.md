**1) a)** On remplace $z$ par $2i$ en utilisant $(2i)^2 = -4$ et $(2i)^3 = -8i$, puis on regroupe parties réelles et parties imaginaires.
$$-(7 + 7i)(-4) = 28 + 28i, \qquad (-2 + 30i)(2i) = -4i + 60i^2 = -60 - 4i$$

Conclusion : $P(2i) = -8i + 4(7 + 7i) + (-2 + 30i)(2i) + 32 - 16i = -8i + 28 + 28i - 4i - 60 + 32 - 16i = 0$.

**b)** On développe le produit, on ordonne selon les puissances de $z$ et on identifie avec les coefficients de $P$. Pour trouver $b$, on divise par $-2i$ en multipliant par $\dfrac{i}{2}$.
$$a - 2i = -7 - 7i, \qquad b = \dfrac{32 - 16i}{-2i} = (32 - 16i) \times \dfrac{i}{2} = 16i + 8$$

Conclusion : $(z - 2i)(z^2 + az + b) = z^3 + (a - 2i)z^2 + (b - 2ia)z - 2ib$. Par identification : $a = -7 - 5i$ et $-2ib = 32 - 16i$, donc $b = 8 + 16i$. On vérifie $b - 2ia = 8 + 16i + 14i - 10 = -2 + 30i$.

**c)** Un produit est nul si l'un des facteurs est nul : $z = 2i$ ou $z^2 + az + b = 0$. On résout le second par le discriminant et on cherche une racine carrée de $\Delta$ de la forme $x + iy$.
$$(7 + 5i)^2 = 49 + 70i - 25 = 24 + 70i, \qquad (1 + 3i)^2 = 1 + 6i - 9 = -8 + 6i$$

Conclusion : $z^2 - (7 + 5i)z + 8 + 16i = 0$ : $\Delta = (7 + 5i)^2 - 4(8 + 16i) = 24 + 70i - 32 - 64i = -8 + 6i = (1 + 3i)^2$. Donc $z = \dfrac{7 + 5i \pm (1 + 3i)}{2}$, soit $4 + 4i$ ou $3 + i$. Solutions : $2i$, $3 + i$ et $4 + 4i$.

**2) a)** Chaque point $M$ d'affixe $x + iy$ a pour coordonnées $(x;y)$.

Conclusion : on place $A(3;1)$, $B(0;2)$ et $C(4;4)$ : l'abscisse est la partie réelle de l'affixe, l'ordonnée sa partie imaginaire.

**b)** On calcule le quotient $\dfrac{z_C - z_A}{z_B - z_A}$ : son module donne le rapport $\dfrac{AC}{AB}$ et son argument l'angle $(\overrightarrow{AB}, \overrightarrow{AC})$. On multiplie par le conjugué du dénominateur ($|-3 + i|^2 = 10$).
$$z_C - z_A = 1 + 3i, \qquad z_B - z_A = -3 + i, \qquad (1 + 3i)(-3 - i) = -3 - i - 9i - 3i^2 = -10i$$

Conclusion : $\dfrac{z_C - z_A}{z_B - z_A} = \dfrac{1 + 3i}{-3 + i} = \dfrac{(1 + 3i)(-3 - i)}{10} = \dfrac{-10i}{10} = -i$ : $AC = AB$ et $(\overrightarrow{AB}, \overrightarrow{AC}) \equiv -\dfrac{\pi}{2}$. $ABC$ est **rectangle isocèle en $A$**.

**c)** $ABDC$ parallélogramme se traduit par $\overrightarrow{AB} = \overrightarrow{CD}$, soit $z_B - z_A = z_D - z_C$. On place ensuite $D(1;5)$.
$$z_D = 2i + 4 + 4i - 3 - i$$

Conclusion : $\overrightarrow{AB} = \overrightarrow{CD} \iff z_D = z_B + z_C - z_A = 1 + 5i$.

**3) a)** On remplace $z$ par $z_D = 1 + 5i$ dans $f$ ; on retrouve exactement le quotient calculé au 2) b). Pour l'interpréter, on écrit $f(z)$ avec les affixes de $B$ et $C$ : le module donne $\dfrac{DB}{DC}$ et l'argument l'angle $(\overrightarrow{DC}, \overrightarrow{DB})$.
$$z_D - 2i = 1 + 3i, \qquad z_D - 4 - 4i = -3 + i, \qquad |-i| = 1, \qquad \arg(-i) \equiv -\dfrac{\pi}{2}$$

Conclusion : $f(1 + 5i) = \dfrac{1 + 3i}{-3 + i} = -i$ (même calcul qu'au 2) b)).

Comme $f(z) = \dfrac{z - z_B}{z - z_C}$ : $DB = DC$ et $(\overrightarrow{DC}, \overrightarrow{DB}) \equiv -\dfrac{\pi}{2}$. Le triangle $BDC$ est rectangle isocèle en $D$ : $ABDC$ est un **carré**.

**b)** Le module d'un quotient est le quotient des modules, et $|z - z_B| = MB$, $|z - z_C| = MC$. L'ensemble des points équidistants de deux points est une médiatrice.
$$|f(z)| = \dfrac{|z - z_B|}{|z - z_C|} = \dfrac{MB}{MC}$$

Conclusion : $|f(z)| = 1 \iff MB = MC$ : $\Gamma_1$ est la **médiatrice de $[BC]$** (elle passe par $A$ et $D$).

**c)** On réduit $f(z) - 1$ au même dénominateur pour faire disparaître $z$ du numérateur, puis on passe aux modules. Une distance fixe à un point donne un cercle.
$$f(z) - 1 = \dfrac{(z - z_B) - (z - z_C)}{z - z_C}, \qquad |4 + 2i| = \sqrt{16 + 4} = \sqrt{20}, \qquad \dfrac{2\sqrt{5}}{\sqrt{2}} = \sqrt{10}$$

Conclusion : $f(z) - 1 = \dfrac{z_C - z_B}{z - z_C} = \dfrac{4 + 2i}{z - z_C}$ et $|4 + 2i| = 2\sqrt{5}$, donc $|f(z) - 1| = \dfrac{2\sqrt{5}}{MC}$. Ainsi $|f(z) - 1| = \sqrt{2} \iff MC = \sqrt{10}$ : $\Gamma_2$ est le **cercle de centre $C$ et de rayon $\sqrt{10}$** (il passe par $A$ et $D$).

**4) a)** On calcule $f(6)$, on multiplie par le conjugué du dénominateur ($|2 - 4i|^2 = 20$), puis on met le module $\sqrt{2}$ en facteur pour reconnaître $\cos\dfrac{\pi}{4} = \sin\dfrac{\pi}{4} = \dfrac{\sqrt{2}}{2}$.
$$(6 - 2i)(2 + 4i) = 12 + 24i - 4i - 8i^2 = 20 + 20i, \qquad 1 + i = \sqrt{2}\left(\dfrac{\sqrt{2}}{2} + i\dfrac{\sqrt{2}}{2}\right)$$

Conclusion : $z_0 = f(6) = \dfrac{6 - 2i}{2 - 4i} = \dfrac{(6 - 2i)(2 + 4i)}{20} = \dfrac{20 + 20i}{20} = 1 + i = \sqrt{2}\,e^{i\frac{\pi}{4}}$.

**b)** $|z_n| = |z_0|^n$ ; comme $\sqrt{2} > 1$, cette suite est croissante : on cherche le premier rang où elle atteint $2020$.
$$(\sqrt{2})^{21} = 2^{10}\sqrt{2} = 1024\sqrt{2}, \qquad (\sqrt{2})^{22} = 2^{11}$$

Conclusion : $|z_n| = (\sqrt{2})^n$ est croissante ; $(\sqrt{2})^{21} \approx 1448 < 2020$ et $(\sqrt{2})^{22} = 2048 \geq 2020$ : $n = 22$.

**c)** On écrit $z_{2020}$ sous forme exponentielle ($z_0^n = (\sqrt{2})^n e^{i\frac{n\pi}{4}}$), puis on simplifie l'argument : un argument multiple de $\pi$ donne un réel.
$$\dfrac{2020}{4} = 505, \qquad e^{505i\pi} = e^{i\pi} \times (e^{2i\pi})^{252} = -1$$

Conclusion : $z_{2020} = (\sqrt{2})^{2020}e^{i\frac{2020\pi}{4}} = 2^{1010}e^{505i\pi} = -2^{1010}$ : c'est un réel, le point est sur l'axe des abscisses.
