**1) a)** On remplace $z$ par $-i$ en utilisant $(-i)^2 = -1$ et $(-i)^3 = i$, puis on regroupe parties réelles et parties imaginaires.
$$-(1 + 4i)(-i)^2 = -(1 + 4i)(-1) = 1 + 4i, \qquad -3 \times (-i) = 3i$$

Conclusion : $P(-i) = i - (1 + 4i)(-1) + 3i - 1 - 8i = i + 1 + 4i + 3i - 1 - 8i = 0$.

**b)** On développe le produit, on ordonne selon les puissances de $z$ et on identifie avec les coefficients de $P$. Pour trouver $b$, on divise par $i$, c'est-à-dire qu'on multiplie par $-i$.
$$a + i = -1 - 4i, \qquad b = \dfrac{-1 - 8i}{i} = (-1 - 8i)(-i) = i + 8i^2 = -8 + i$$

Conclusion : $(z + i)(z^2 + az + b) = z^3 + (a + i)z^2 + (b + ia)z + ib$. Par identification : $a = -1 - 5i$ et $ib = -1 - 8i$, donc $b = -8 + i$. On vérifie $b + ia = -8 + i - i + 5 = -3$.

**c)** $P(z) = 0 \iff z = -i$ ou $z^2 + az + b = 0$. On résout le trinôme par le discriminant, en cherchant une racine carrée de $\Delta$.
$$(1 + 5i)^2 = 1 + 10i - 25 = -24 + 10i, \qquad (3 + i)^2 = 9 + 6i - 1 = 8 + 6i$$

Conclusion : $z^2 - (1 + 5i)z - 8 + i = 0$ : $\Delta = (1 + 5i)^2 + 4(8 - i) = -24 + 10i + 32 - 4i = 8 + 6i = (3 + i)^2$. Donc $z = \dfrac{1 + 5i \pm (3 + i)}{2}$, soit $2 + 3i$ ou $-1 + 2i$. Solutions : $-i$, $-1 + 2i$ et $2 + 3i$.

**2) a)** On place $A(0;-1)$, $B(-1;2)$ et $C(2;3)$. Pour la nature du triangle, on calcule le quotient $\dfrac{z_C - z_B}{z_A - z_B}$ : son module donne $\dfrac{BC}{BA}$ et son argument l'angle $(\overrightarrow{BA}, \overrightarrow{BC})$.
$$z_C - z_B = 3 + i, \qquad z_A - z_B = 1 - 3i, \qquad i(1 - 3i) = i - 3i^2 = 3 + i$$

Conclusion : $\dfrac{z_C - z_B}{z_A - z_B} = \dfrac{3 + i}{1 - 3i} = \dfrac{i(1 - 3i)}{1 - 3i} = i$ : $BC = BA$ et $(\overrightarrow{BA}, \overrightarrow{BC}) \equiv \dfrac{\pi}{2}$. $ABC$ est **rectangle isocèle en $B$**.

**b)** On place $D(3;0)$. Un quadrilatère dont les diagonales $[AC]$ et $[BD]$ ont le même milieu est un parallélogramme ; on compare donc $z_A + z_C$ et $z_B + z_D$, puis on utilise la question a).
$$z_A + z_C = -i + 2 + 3i, \qquad z_B + z_D = -1 + 2i + 3$$

Conclusion : $z_A + z_C = 2 + 2i = z_B + z_D$ : les diagonales ont le même milieu, $ABCD$ est un parallélogramme. Avec un angle droit en $B$ et $BA = BC$, $ABCD$ est un **carré**.

**3)** $f(z) = \dfrac{z - z_A}{z - z_C}$.

**a)** Le module d'un quotient est le quotient des modules, avec $|z - z_A| = MA$ et $|z - z_C| = MC$. Les points équidistants de $A$ et $C$ forment la médiatrice de $[AC]$.
$$|f(z)| = \dfrac{MA}{MC}$$

Conclusion : $|f(z)| = 1 \iff MA = MC$ : $\Gamma_1$ est la **médiatrice de $[AC]$**.

**b)** L'argument de $\dfrac{z - z_A}{z - z_C}$ est l'angle $(\overrightarrow{MC}, \overrightarrow{MA})$. Un angle droit en $M$ (au signe près) signifie que $M$ voit $[AC]$ sous un angle droit : $M$ est sur le cercle de diamètre $[AC]$.
$$\arg f(z) \equiv \dfrac{\pi}{2}\ [\pi] \iff (MA) \perp (MC)$$

Conclusion : $\arg f(z) \equiv (\overrightarrow{MC}, \overrightarrow{MA}) \equiv \dfrac{\pi}{2} \ [\pi]$ ($M \neq A$, $M \neq C$) : $\Gamma_2$ est le **cercle de diamètre $[AC]$ privé de $A$ et $C$**.

**c)** On utilise les propriétés du carré $ABCD$ obtenues au 2) : côtés égaux et angles droits, avec $[AC]$ comme diagonale.

Conclusion : $ABCD$ est un carré : $BA = BC$ et $DA = DC$, donc $B, D \in \Gamma_1$ ; les angles en $B$ et $D$ sont droits, donc $B, D \in \Gamma_2$.

**4)** $z_B - i = -1 + i = \sqrt{2}\,e^{i\frac{3\pi}{4}}$, donc $z_n = (\sqrt{2})^n e^{i\frac{3n\pi}{4}}$.

**a)** Un point est sur l'axe des abscisses quand son affixe est réelle, c'est-à-dire quand sa partie imaginaire est nulle. On utilise $\sin\theta = 0 \iff \theta = k\pi$ ($k \in \mathbb{Z}$), et $3$ et $4$ sont premiers entre eux.
$$\dfrac{3n\pi}{4} = k\pi \iff 3n = 4k$$

Conclusion : $M_n$ est sur l'axe des abscisses $\iff \sin\dfrac{3n\pi}{4} = 0 \iff \dfrac{3n}{4} \in \mathbb{Z} \iff n$ est un multiple de 4.

**b)** Le module d'une puissance est la puissance du module, et $|e^{i\theta}| = 1$. On compare ensuite deux termes consécutifs.
$$|-1 + i| = \sqrt{1 + 1} = \sqrt{2}, \qquad d_n = \left|(\sqrt{2})^n e^{i\frac{3n\pi}{4}}\right|$$

Conclusion : $d_n = (\sqrt{2})^n$ donc $d_{n+1} = \sqrt{2}\,d_n$ : suite géométrique de raison $\sqrt{2}$, de premier terme $d_0 = 1$, et $OM_n = d_n = (\sqrt{2})^n$.

**c)** $L_n$ est la somme de $n$ termes consécutifs d'une suite géométrique de raison $\sqrt{2} \neq 1$, de premier terme $OM_1 = \sqrt{2}$ : on applique premier terme $\times \dfrac{q^{\text{nombre de termes}} - 1}{q - 1}$.

Conclusion : $L_n = \sqrt{2} + (\sqrt{2})^2 + \cdots + (\sqrt{2})^n = \sqrt{2} \times \dfrac{(\sqrt{2})^n - 1}{\sqrt{2} - 1}$.
