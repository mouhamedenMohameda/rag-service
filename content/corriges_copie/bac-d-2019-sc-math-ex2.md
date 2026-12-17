**1) a)** On cherche $\delta = x + iy$ tel que $\delta^2 = -12 - 16i$. On écrit trois équations : parties réelles égales, modules égaux et parties imaginaires égales (le signe de $xy$ dit si $x$ et $y$ ont le même signe).
$$|-12 - 16i| = \sqrt{144 + 256} = 20, \qquad 2x^2 = -12 + 20 = 8, \qquad 2y^2 = 20 + 12 = 32$$

Conclusion : $\delta = x + iy$ avec $\delta^2 = -12 - 16i$ : $x^2 - y^2 = -12$, $x^2 + y^2 = |-12 - 16i| = 20$ et $2xy = -16 < 0$. Donc $x^2 = 4$, $y^2 = 16$, $x$ et $y$ de signes contraires : les racines carrées sont $2 - 4i$ et $-2 + 4i$.

**b)** On remplace $z$ par $-i$ en utilisant $(-i)^2 = -1$ et $(-i)^3 = i$, puis on regroupe.
$$-(4 - i)(-i)^2 = 4 - i, \qquad 7 \times (-i) = -7i$$

Conclusion : $P(-i) = i - (4 - i)(-1) - 7i - 4 + 7i = i + 4 - i - 7i - 4 + 7i = 0$.

**c)** Comme $P(-i) = 0$, on factorise par $z + i$. On développe la forme proposée et on identifie les coefficients ; pour diviser par $i$, on multiplie par $-i$.
$$\dfrac{-4 + 7i}{i} = (-4 + 7i)(-i) = 4i - 7i^2 = 7 + 4i$$

Conclusion : $(z + i)(z^2 + az + b) = z^3 + (a + i)z^2 + (b + ia)z + ib$. Par identification : $a + i = -4 + i$ donc $a = -4$ ; $ib = -4 + 7i$ donc $b = \dfrac{-4 + 7i}{i} = 7 + 4i$. On vérifie $b + ia = 7 + 4i - 4i = 7$.

**d)** $P(z) = 0 \iff z = -i$ ou $z^2 - 4z + 7 + 4i = 0$. On calcule le discriminant et on reconnaît le nombre de a), dont on connaît une racine carrée.
$$\dfrac{4 + 2 - 4i}{2} = 3 - 2i, \qquad \dfrac{4 - 2 + 4i}{2} = 1 + 2i$$

Conclusion : $z^2 - 4z + 7 + 4i = 0$ : $\Delta = 16 - 28 - 16i = -12 - 16i = (2 - 4i)^2$. Donc $z = \dfrac{4 \pm (2 - 4i)}{2}$, soit $3 - 2i$ ou $1 + 2i$. Solutions : $-i$, $1 + 2i$ et $3 - 2i$.

**2) a)** Chaque affixe $x + iy$ donne le point de coordonnées $(x;y)$.

Conclusion : on place $A(1;2)$, $B(0;-1)$ et $C(3;-2)$ : l'abscisse est la partie réelle de l'affixe, l'ordonnée sa partie imaginaire.

**b)** On traduit le parallélogramme $ABCD$ par une égalité de vecteurs, puis par une égalité d'affixes : $z_B - z_A = z_C - z_D$.

Conclusion : $ABCD$ parallélogramme $\iff \overrightarrow{AB} = \overrightarrow{DC} \iff z_D = z_A + z_C - z_B = 1 + 2i + 3 - 2i + i = 4 + i$.

**c)** On calcule le quotient en multipliant par le conjugué du dénominateur ($|3 - i|^2 = 10$). Son module donne $\dfrac{DC}{DA}$ et son argument l'angle en $D$.
$$z_D - z_C = 1 + 3i, \qquad z_D - z_A = 3 - i, \qquad (1 + 3i)(3 + i) = 3 + i + 9i + 3i^2 = 10i$$

Conclusion : $\dfrac{z_D - z_C}{z_D - z_A} = \dfrac{1 + 3i}{3 - i} = \dfrac{(1 + 3i)(3 + i)}{10} = \dfrac{10i}{10} = i$.

Donc $DC = DA$ et $(\overrightarrow{DA}, \overrightarrow{DC}) \equiv \dfrac{\pi}{2}$ : le triangle $ACD$ est **rectangle isocèle en $D$** (et $ABCD$ est un carré).

**3) a)** On reconnaît $z - 3 + 2i = z - z_C$ et $z - 1 - 2i = z - z_A$ : le module de $f(z)$ est $\dfrac{MC}{MA}$. Pour l'équation de la médiatrice, on utilise le milieu $(2;0)$ de $[AC]$ et le vecteur $\overrightarrow{AC}(2;-4)$, qui lui est normal.
$$2(x - 2) - 4(y - 0) = 0 \iff x - 2y - 2 = 0$$

Conclusion : $f(z) = \dfrac{z - z_C}{z - z_A}$, donc $|f(z)| = 1 \iff MC = MA$ : $\Gamma_1$ est la **médiatrice de $[AC]$** (droite d'équation $x - 2y - 2 = 0$).

**b)** On réduit $f(z) - 1$ au même dénominateur : le $z$ disparaît du numérateur, ce qui ramène la condition à une distance $MA$.
$$z_A - z_C = (1 + 2i) - (3 - 2i) = -2 + 4i, \qquad |-2 + 4i| = \sqrt{4 + 16}$$

Conclusion : $f(z) - 1 = \dfrac{z_A - z_C}{z - z_A} = \dfrac{-2 + 4i}{z - z_A}$ et $|-2 + 4i| = \sqrt{20}$, donc $|f(z) - 1| = \dfrac{\sqrt{20}}{MA}$.

$|f(z) - 1| = \sqrt{20} \iff MA = 1$ : $\Gamma_2$ est le **cercle de centre $A$ et de rayon $1$**.

**4) a)** On calcule $z_A + z_B$, on divise par $2\sqrt{2}$ en rendant le dénominateur rationnel, puis on utilise $|\alpha^n| = |\alpha|^n$.
$$\dfrac{1}{2\sqrt{2}} = \dfrac{\sqrt{2}}{4}, \qquad |1 + i| = \sqrt{2}$$

Conclusion : $\alpha = \dfrac{1 + 2i - i}{2\sqrt{2}} = \dfrac{1 + i}{2\sqrt{2}} = \dfrac{\sqrt{2}}{4} + i\dfrac{\sqrt{2}}{4}$. $|\alpha| = \dfrac{\sqrt{2}}{2\sqrt{2}} = \dfrac{1}{2}$, donc $u_n = |\alpha|^n = \dfrac{1}{2^n}$.

**b)** On passe d'un terme au suivant en multipliant par $\dfrac{1}{2}$ : la suite est géométrique. La somme compte $2020$ termes (de $u_0$ à $u_{2019}$) ; on utilise $u_0 \times \dfrac{1 - q^{2020}}{1 - q}$.
$$2 \times \dfrac{1}{2^{2020}} = \dfrac{1}{2^{2019}}$$

Conclusion : $u_{n+1} = \dfrac{1}{2}u_n$ : $(u_n)$ est géométrique de raison $\dfrac{1}{2}$ et de premier terme $u_0 = 1$. Donc

$u_0 + u_1 + \cdots + u_{2019} = \dfrac{1 - \left(\frac{1}{2}\right)^{2020}}{1 - \frac{1}{2}} = 2\left(1 - \dfrac{1}{2^{2020}}\right) = 2 - \dfrac{1}{2^{2019}}$.
