**1. a)** On peut chercher $\delta = x + iy$ tel que $\delta^2 = -8 + 6i$, ou tester un candidat : il faut $x^2 - y^2 = -8$ et $2xy = 6$, soit $xy = 3$, ce que vérifient $x = 1$, $y = 3$. Un nombre complexe non nul a exactement deux racines carrées, opposées l'une de l'autre.
$$(1 + 3i)^2 = 1^2 + 2 \times 1 \times 3i + (3i)^2 = 1 + 6i - 9$$

Conclusion : $(1 + 3i)^2 = 1 - 9 + 6i = -8 + 6i$. Les racines carrées de $-8 + 6i$ sont $1 + 3i$ et $-1 - 3i$.

**b)** On calcule le discriminant $\Delta = b^2 - 4ac$ avec $a = 1$, $b = -(3 + i)$ et $c = 4$ ; le 1. a) en donne une racine carrée $\delta = 1 + 3i$, et les solutions sont $\dfrac{-b \pm \delta}{2a}$.
$$(3 + i)^2 = 9 + 6i + i^2 = 8 + 6i, \qquad 4ac = 16$$

Conclusion : $\Delta = (3 + i)^2 - 16 = 9 + 6i - 1 - 16 = -8 + 6i = (1 + 3i)^2$. Les solutions sont $\dfrac{3 + i - (1 + 3i)}{2} = 1 - i$ et $\dfrac{3 + i + 1 + 3i}{2} = 2 + 2i$.

**c)** On développe $(z - z_0)\left(z^2 - (3 + i)z + 4\right)$ et on identifie avec $P$ : le terme constant donne $z_0$, et un autre coefficient sert de vérification.
$$(z - z_0)\left(z^2 - (3 + i)z + 4\right) = z^3 + \left(-(3 + i) - z_0\right)z^2 + \dots - 4z_0$$
$$z_0 = \dfrac{4 - 12i}{-4} = -1 + 3i$$

Conclusion : on cherche $z_0$ tel que $P(z) = (z - z_0)\left(z^2 - (3 + i)z + 4\right)$. En comparant les termes constants : $-4z_0 = 4 - 12i$, donc $z_0 = -1 + 3i$. Vérification sur le terme en $z^2$ : $-(3 + i) - z_0 = -3 - i + 1 - 3i = -2 - 4i = -(2 + 4i)$ ✓.

Donc **$z_0 = -1 + 3i$**, et les solutions de $P(z) = 0$ sont $-1 + 3i$, $1 - i$ et $2 + 2i$.

**2.** Le point d'affixe $x + iy$ a pour coordonnées $(x;y)$ : l'abscisse est la partie réelle, l'ordonnée la partie imaginaire.
$$z_A = 1 - i, \qquad z_B = 2 + 2i, \qquad z_C = -1 + 3i$$

Conclusion : figure : $A(1\,;-1)$, $B(2\,;2)$, $C(-1\,;3)$.

**3. a)** On remplace $z$ par $z_B$, puis on multiplie numérateur et dénominateur par le conjugué du dénominateur. Ensuite, on reconnaît $f(z) = \dfrac{z - z_C}{z - z_A}$ : le module de $f(z_B)$ est $\dfrac{BC}{BA}$ et un argument est l'angle $\left(\overrightarrow{BA}, \overrightarrow{BC}\right)$.
$$(1 + 3i)(1 - 3i) = 1 + 9 = 10, \qquad (3 - i)(1 - 3i) = 3 - 9i - i + 3i^2 = -10i$$
$$BA = |z_A - z_B| = |-1 - 3i| = \sqrt{10}, \qquad AC = |z_C - z_A| = |-2 + 4i| = \sqrt{20} = 2\sqrt{5}$$

Conclusion : $f(z_B) = \dfrac{2 + 2i + 1 - 3i}{2 + 2i - 1 + i} = \dfrac{3 - i}{1 + 3i} = \dfrac{(3 - i)(1 - 3i)}{10} = \dfrac{-10i}{10} = -i$.

Comme $z + 1 - 3i = z - z_C$ et $z - 1 + i = z - z_A$, on a $f(z) = \dfrac{z - z_C}{z - z_A}$, donc $\left|f(z_B)\right| = \dfrac{BC}{BA} = 1$ et $\arg f(z_B) = \left(\overrightarrow{BA}, \overrightarrow{BC}\right) = -\dfrac{\pi}{2}$. **Le triangle $ABC$ est isocèle et rectangle en $B$** ($BA = BC = \sqrt{10}$, $AC = 2\sqrt{5}$).

**b)** Pour $M \neq A$ et $M \neq C$, un argument de $f(z) = \dfrac{z_C - z}{z_A - z}$ est l'angle $\left(\overrightarrow{MA}, \overrightarrow{MC}\right)$ ; un imaginaire pur non nul a pour argument $\dfrac{\pi}{2}$ à $\pi$ près. Un angle droit en $M$ sur $[AC]$ caractérise le cercle de diamètre $[AC]$.
$$\dfrac{z_A + z_C}{2} = \dfrac{1 - i - 1 + 3i}{2} = i, \qquad \dfrac{AC}{2} = \sqrt{5}$$

Conclusion : $f(z)$ imaginaire pur $\iff \left(\overrightarrow{MA}, \overrightarrow{MC}\right) = \dfrac{\pi}{2}\ [\pi] \iff (MA) \perp (MC)$. L'ensemble est **le cercle de diamètre $[AC]$** (centre $\dfrac{z_A + z_C}{2} = i$, rayon $\sqrt{5}$), privé de $A$ et de $C$.

*Convention* : un nombre imaginaire pur est un nombre de partie réelle nulle **et non nul** ; le point où $f(z) = 0$ est donc exclu des ensembles ci-dessous.

**4.** $z_A = 1 - i = \sqrt{2}\,e^{-i\frac{\pi}{4}}$, donc $z_n = (\sqrt{2})^n e^{-i\frac{n\pi}{4}}$.

**a)** Le point $M_n$ est sur l'axe des abscisses quand $z_n$ est réel, c'est-à-dire quand sa partie imaginaire est nulle. Sous forme exponentielle, $z_n = (\sqrt{2})^n\left(\cos\dfrac{n\pi}{4} - i\sin\dfrac{n\pi}{4}\right)$, avec $(\sqrt{2})^n \neq 0$.
$$\operatorname{Im}(z_n) = -(\sqrt{2})^n\sin\dfrac{n\pi}{4}, \qquad \sin\theta = 0 \iff \theta = k\pi,\ k \in \mathbb{Z}$$

Conclusion : $M_n \in (Ox) \iff \sin\dfrac{n\pi}{4} = 0 \iff \dfrac{n\pi}{4} = k\pi \iff$ **$n$ est un multiple de $4$**.

**b)** On fait la division euclidienne de $2025$ par $4$ pour faire apparaître la puissance $4$, qui est réelle d'après le 4. a). Un point $M$ est sur la droite $(OA)$ quand $\overrightarrow{OM}$ est colinéaire à $\overrightarrow{OA}$, c'est-à-dire quand $z_M = k\,z_A$ avec $k$ réel.
$$(z_A)^2 = (1 - i)^2 = 1 - 2i - 1 = -2i, \qquad (-4)^{506} = 4^{506} \text{ (exposant pair)}$$

Conclusion : $2025 = 4 \times 506 + 1$ et $(z_A)^4 = (-2i)^2 = -4$, donc $z_{2025} = \left((z_A)^4\right)^{506}z_A = (-4)^{506}z_A = 4^{506}z_A$. Le vecteur $\overrightarrow{OM_{2025}}$ est $4^{506}$ fois $\overrightarrow{OA}$ : **$M_{2025}$ appartient à la droite $(OA)$**.
