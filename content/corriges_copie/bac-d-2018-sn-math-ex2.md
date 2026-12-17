**1) a)** On cherche $\delta = x + iy$ tel que $\delta^2 = -8 + 6i$. On écrit trois équations : parties réelles égales, modules égaux ($|\delta|^2 = |-8 + 6i|$) et parties imaginaires égales.
$$|-8 + 6i| = \sqrt{64 + 36} = 10, \qquad 2x^2 = -8 + 10 = 2, \qquad 2y^2 = 10 + 8 = 18$$

Conclusion : on cherche $\delta = x + iy$ avec $\delta^2 = -8 + 6i$ : $x^2 - y^2 = -8$, $x^2 + y^2 = |-8 + 6i| = 10$ et $2xy = 6 > 0$. Donc $x^2 = 1$, $y^2 = 9$, $x$ et $y$ de même signe : les racines carrées sont $1 + 3i$ et $-1 - 3i$.

**b)** On remplace $z$ par $i$ en utilisant $i^2 = -1$ et $i^3 = -i$, puis on regroupe parties réelles et imaginaires.
$$(3 + 2i)i^2 = -3 - 2i, \qquad (3 + 3i)i = 3i + 3i^2 = -3 + 3i$$

Conclusion : $P(i) = -i - (3 + 2i)(-1) + (3 + 3i)i - 4i = -i + 3 + 2i + 3i - 3 - 4i = 0$.

**c)** Comme $P(i) = 0$, on peut factoriser par $z - i$. On développe la forme proposée et on identifie les coefficients avec ceux de $P$.
$$a = -3 - 2i + i = -3 - i, \qquad -ia = 3i + i^2$$

Conclusion : $(z - i)(z^2 + az + b) = z^3 + (a - i)z^2 + (b - ia)z - ib$. Par identification : $a - i = -3 - 2i$ donc $a = -3 - i$, et $-ib = -4i$ donc $b = 4$. On vérifie $b - ia = 4 + 3i + i^2 = 3 + 3i$.

**d)** $P(z) = 0 \iff z = i$ ou $z^2 - (3 + i)z + 4 = 0$. On calcule le discriminant et on reconnaît le nombre de a), dont on connaît une racine carrée.
$$(3 + i)^2 = 9 + 6i - 1 = 8 + 6i, \qquad \dfrac{3 + i + 1 + 3i}{2} = 2 + 2i, \qquad \dfrac{3 + i - 1 - 3i}{2} = 1 - i$$

Conclusion : $z^2 - (3 + i)z + 4 = 0$ : $\Delta = (3 + i)^2 - 16 = -8 + 6i = (1 + 3i)^2$. Donc $z = \dfrac{3 + i \pm (1 + 3i)}{2}$, soit $2 + 2i$ ou $1 - i$. Solutions : $i$, $1 - i$ et $2 + 2i$.

**2) a)** Chaque affixe $x + iy$ donne le point de coordonnées $(x;y)$.

Conclusion : on place $A(0;1)$, $B(1;-1)$ et $C(2;2)$ : l'abscisse est la partie réelle de l'affixe, l'ordonnée sa partie imaginaire.

**b)** On calcule le quotient $\dfrac{z_C - z_A}{z_B - z_A}$ : son module donne $\dfrac{AC}{AB}$, son argument donne l'angle en $A$.
$$z_C - z_A = 2 + i, \qquad z_B - z_A = 1 - 2i, \qquad i(1 - 2i) = i - 2i^2 = 2 + i$$

Conclusion : $\dfrac{z_C - z_A}{z_B - z_A} = \dfrac{2 + i}{1 - 2i} = \dfrac{i(1 - 2i)}{1 - 2i} = i$ : $AC = AB$ et $(\overrightarrow{AB}, \overrightarrow{AC}) \equiv \dfrac{\pi}{2}$. $ABC$ est **rectangle isocèle en $A$**.

**c)** On traduit le parallélogramme $ABDC$ par une égalité de vecteurs (attention à l'ordre des sommets), puis par une égalité d'affixes.
$$z_D - z_C = z_B - z_A \iff z_D = (1 - i) + (2 + 2i) - i$$

Conclusion : $\overrightarrow{AB} = \overrightarrow{CD} \iff z_D = z_B + z_C - z_A = 3$. ($ABDC$ est même un carré.)

**d)** On reconnaît $z - 2 - 2i = z - z_C$ et $z - 1 + i = z - z_B$ : le module du quotient est $\dfrac{MC}{MB}$. Il vaut $1$ quand $M$ est à égale distance de $B$ et de $C$.

Conclusion : $\left|\dfrac{z - z_C}{z - z_B}\right| = 1 \iff MC = MB$ : $\Gamma$ est la **médiatrice de $[BC]$** (elle passe par $A$ et $D$).

**3) a)** On calcule le module de $z_C$, on le met en facteur et on reconnaît $\cos\dfrac{\pi}{4} = \sin\dfrac{\pi}{4} = \dfrac{\sqrt{2}}{2}$. Pour $z_n$, on utilise $\left(re^{i\theta}\right)^n = r^n e^{in\theta}$.
$$|z_C| = \sqrt{4 + 4} = 2\sqrt{2}, \qquad \dfrac{2}{2\sqrt{2}} = \dfrac{\sqrt{2}}{2}$$

Conclusion : $|z_C| = 2\sqrt{2}$ et $z_C = 2\sqrt{2}\left(\dfrac{\sqrt{2}}{2} + i\dfrac{\sqrt{2}}{2}\right) = 2\sqrt{2}\,e^{i\frac{\pi}{4}}$. Donc $z_n = (2\sqrt{2})^n\left(\cos\dfrac{n\pi}{4} + i\sin\dfrac{n\pi}{4}\right)$.

**b)** Le module de $z_n$ se lit sur sa forme trigonométrique. Une suite est géométrique quand on passe d'un terme au suivant en multipliant par une constante.
$$v_{n+1} = (2\sqrt{2})^{n+1} = 2\sqrt{2} \times (2\sqrt{2})^n$$

Conclusion : $v_n = (2\sqrt{2})^n$, donc $v_{n+1} = 2\sqrt{2}\,v_n$ : $(v_n)$ est géométrique de raison $2\sqrt{2}$ et de premier terme $v_0 = 1$.

**c)** Une suite géométrique de raison $q > 1$ et de premier terme positif tend vers $+\infty$. Pour la somme des $n + 1$ premiers termes, on utilise $v_0 \times \dfrac{q^{n+1} - 1}{q - 1}$.
$$2\sqrt{2} \approx 2{,}83 > 1$$

Conclusion : $2\sqrt{2} > 1$, donc $\lim\limits_{n \to +\infty} v_n = +\infty$. Et $S_n = \dfrac{(2\sqrt{2})^{n+1} - 1}{2\sqrt{2} - 1}$.
