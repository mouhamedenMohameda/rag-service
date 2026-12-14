**1) a)** On remplace $z$ par $1$ dans $P(z)$ et on regroupe parties réelles et parties imaginaires. Pour la factorisation, on développe $(z - 1)(z^2 + az + b)$ et on identifie les coefficients avec ceux de $P$.
$$(z - 1)(z^2 + az + b) = z^3 + (a - 1)z^2 + (b - a)z - b$$
$$a - 1 = -5 - 4i, \qquad -b = 3 - 12i$$

Conclusion : $P(1) = 1 - 5 - 4i + 1 + 16i + 3 - 12i = 0$. Par identification de $z^3 + (a - 1)z^2 + (b - a)z - b$ avec $P$ : $a = -4 - 4i$ et $b = -3 + 12i$ (on vérifie $b - a = 1 + 16i$).

**b)** On développe avec l'identité remarquable $(u - v)^2 = u^2 - 2uv + v^2$, en se rappelant que $i^2 = -1$.
$$(2i)^2 = 4i^2 = -4, \qquad 2 \times 4 \times 2i = 16i$$

Conclusion : $(4 - 2i)^2 = 16 - 16i - 4 = 12 - 16i$.

**c)** $P(z) = 0$ équivaut à $z = 1$ ou $z^2 + az + b = 0$. On résout l'équation du second degré par le discriminant $\Delta = a^2 - 4b$ ; le 1) b) en fournit une racine carrée $\delta$, et les solutions sont $\dfrac{-a \pm \delta}{2}$.
$$(4 + 4i)^2 = 16 + 32i - 16 = 32i, \qquad -4b = 12 - 48i$$
$$\dfrac{4 + 4i + 4 - 2i}{2} = \dfrac{8 + 2i}{2} = 4 + i, \qquad \dfrac{4 + 4i - 4 + 2i}{2} = \dfrac{6i}{2} = 3i$$

Conclusion : $z^2 - (4 + 4i)z - 3 + 12i = 0$ : $\Delta = (4 + 4i)^2 + 12 - 48i = 12 - 16i = (4 - 2i)^2$. Donc $z = \dfrac{4 + 4i \pm (4 - 2i)}{2}$, soit $4 + i$ ou $3i$. Solutions : $1$, $3i$ et $4 + i$.

**2) a)** Le point d'affixe $x + iy$ a pour coordonnées $(x;y)$ dans le repère $(O;\vec{u},\vec{v})$.
$$z_A = 0 + 3i, \qquad z_B = 1 + 0i, \qquad z_C = 4 + 1i$$

Conclusion : on place $A(0;3)$, $B(1;0)$ et $C(4;1)$ : l'abscisse est la partie réelle de l'affixe, l'ordonnée sa partie imaginaire.

**b)** L'affixe du milieu est la demi-somme des affixes. Pour la forme trigonométrique, on calcule le module $|z_I| = \sqrt{x^2 + y^2}$, puis un argument $\theta$ tel que $\cos\theta = \dfrac{x}{|z_I|}$ et $\sin\theta = \dfrac{y}{|z_I|}$.
$$|2 + 2i| = \sqrt{4 + 4} = 2\sqrt{2}, \qquad \cos\theta = \sin\theta = \dfrac{2}{2\sqrt{2}} = \dfrac{\sqrt{2}}{2}, \qquad \theta = \dfrac{\pi}{4}$$

Conclusion : $z_I = \dfrac{z_A + z_C}{2} = \dfrac{4 + 4i}{2} = 2 + 2i = 2\sqrt{2}\left(\cos\dfrac{\pi}{4} + i\sin\dfrac{\pi}{4}\right)$.

**c)** On écrit $|z_I| = 2\sqrt{2}$ comme une puissance de $2$ ; la suite $(2\sqrt{2})^n$ est strictement croissante car $2\sqrt{2} > 1$. Il suffit donc de trouver le premier rang où elle dépasse $2024$.
$$2\sqrt{2} = 2^1 \times 2^{1/2} = 2^{3/2}, \qquad 2^{10} = 1024, \qquad 2^{11} = 2048$$

Conclusion : $|z_I|^n = (2\sqrt{2})^n = 2^{3n/2}$. $(2\sqrt{2})^7 = 2^{10.5} \approx 1448 < 2024$ et $(2\sqrt{2})^8 = 2^{12} = 4096 \geq 2024$ : $n = 8$.

**3) a)** On calcule $f(1)$ en multipliant numérateur et dénominateur par le conjugué du dénominateur. Puis on interprète : $\dfrac{z_B - z_A}{z_B - z_C} = \dfrac{z_A - z_B}{z_C - z_B}$, dont le module est $\dfrac{BA}{BC}$ et un argument $(\overrightarrow{BC}, \overrightarrow{BA})$.
$$(-3 - i)(-3 + i) = 9 + 1 = 10, \qquad (1 - 3i)(-3 + i) = -3 + i + 9i + 3 = 10i$$
$$|i| = 1, \qquad \arg(i) \equiv \dfrac{\pi}{2}\ [2\pi]$$

Conclusion : $f(1) = \dfrac{1 - 3i}{-3 - i} = \dfrac{(1 - 3i)(-3 + i)}{10} = \dfrac{10i}{10} = i$.

Comme $f(z) = \dfrac{z - z_A}{z - z_C}$ : $BA = BC$ et $(\overrightarrow{BC}, \overrightarrow{BA}) \equiv \dfrac{\pi}{2}$. $ABC$ est **rectangle isocèle en $B$**.

**b)** Le module d'un quotient est le quotient des modules, et $|z - z_A| = MA$, $|z - z_C| = MC$. L'ensemble des points équidistants de $A$ et $C$ est la médiatrice de $[AC]$.
$$|f(z)| = \dfrac{|z - z_A|}{|z - z_C|} = \dfrac{MA}{MC} = 1$$

Conclusion : $|f(z)| = 1 \iff MA = MC$ : $\Gamma$ est la **médiatrice de $[AC]$** (elle passe par $B$ et $I$).
