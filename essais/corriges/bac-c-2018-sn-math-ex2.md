**1) a)** On remplace $z$ par $3i$, avec $(3i)^2 = -9$ et $(3i)^3 = -27i$ :
$$P(3i) = -27i + 9(1+4i) - 3i(9 - i) - 6 + 18i = -27i + 9 + 36i - 27i - 3 - 6 + 18i = 0.$$

$3i$ est racine, donc $P(z)$ se factorise par $(z - 3i)$. On développe $(z - 3i)(z^2 + az + b) = z^3 + (a - 3i)z^2 + (b - 3ia)z - 3ib$ et on identifie :
$$a - 3i = -1 - 4i, \qquad -3ib = -6 + 18i.$$
D'où $a = -1 - i$ et $b = \dfrac{-6 + 18i}{-3i} = -6 - 2i$. Contrôle sur le coefficient de $z$ : $b - 3ia = -6 - 2i + 3i - 3 = -9 + i$.

Conclusion : $P(3i) = 0$ et par identification : $a = -1 - i$, $b = -6 - 2i$, donc $P(z) = (z - 3i)\big(z^2 - (1+i)z - 6 - 2i\big)$.

**b)** Un produit est nul si et seulement si l'un des facteurs est nul : $z = 3i$, ou $z$ est racine du trinôme. On calcule son discriminant et on cherche une racine carrée :
$$\Delta = (1+i)^2 + 4(6+2i) = 2i + 24 + 8i = 24 + 10i = (5 + i)^2,$$
car $(5 + i)^2 = 25 + 10i - 1$. D'où $z = \dfrac{1 + i \pm (5 + i)}{2}$ : $\dfrac{6 + 2i}{2} = 3 + i$ et $\dfrac{-4}{2} = -2$.

Conclusion : $S = \{\,3i \ ;\ 3 + i \ ;\ -2\,\}$.

**c)** On range les solutions par modules croissants : $|{-2}| = 2 \le |3i| = 3 \le |3 + i| = \sqrt{10}$ : $z_C = -2$, $z_B = 3i$, $z_A = 3 + i$.

On calcule les trois côtés comme modules de différences d'affixes : $BA = |3 - 2i| = \sqrt{13}$, $BC = |{-2 - 3i}| = \sqrt{13}$, $AC = |{-5 - i}| = \sqrt{26}$ et $BA^2 + BC^2 = 13 + 13 = 26 = AC^2$.

Conclusion : deux côtés égaux et la réciproque de Pythagore donnent : $ABC$ est **rectangle isocèle en $B$**.

**d)** La somme des coefficients vaut $-5 + 6 + 12 = 13 \ne 0$ ; l'affixe du barycentre est la moyenne pondérée des affixes :
$$z_{A'} = \dfrac{-5(3 + i) + 6(3i) + 12(-2)}{-5 + 6 + 12} = \dfrac{-15 - 5i + 18i - 24}{13} = \dfrac{-39 + 13i}{13} = -3 + i.$$

Conclusion : $z_{A'} = -3 + i$ ; $A'(-3;1)$ est le symétrique de $A$ par rapport à l'axe $(Oy)$.

**2) a)** Les sommets $A(3;1)$ et $A'(-3;1)$ ont même ordonnée : ce sont deux sommets d'un même axe. $A(3;1)$ et $A'(-3;1)$ sont deux sommets symétriques : le centre est leur milieu $I(0;1)$, d'affixe $i$.

$a = IA = 3$ (axe focal horizontal $y = 1$) et $b = IB = 2$ ($B(0;3)$ est sur l'autre axe). Comme $a > b$, l'axe focal est bien $(AA')$ ; $c = \sqrt{a^2 - b^2} = \sqrt{9 - 4} = \sqrt{5}$ et $e = \dfrac{c}{a}$.

Conclusion : centre $I(0;1)$ et excentricité $e = \dfrac{c}{a} = \dfrac{\sqrt{5}}{3}$.

**b)** L'ellipse de centre $I(x_0;y_0)$, d'axes parallèles aux axes du repère, a pour équation $\dfrac{(x - x_0)^2}{a^2} + \dfrac{(y - y_0)^2}{b^2} = 1$. Avec $x_0 = 0$, $y_0 = 1$, $a = 3$, $b = 2$ :

Conclusion : $\Gamma : \dfrac{x^2}{9} + \dfrac{(y - 1)^2}{4} = 1$.

**c)** Les points de l'axe $(Ox)$ vérifient $y = 0$ ; on remplace dans l'équation : $y = 0$ : $\dfrac{x^2}{9} + \dfrac{1}{4} = 1$, donc $\dfrac{x^2}{9} = \dfrac{3}{4}$, $x^2 = \dfrac{27}{4}$, soit $x = \pm\dfrac{3\sqrt{3}}{2}$.

Conclusion : points $\left(\pm\dfrac{3\sqrt{3}}{2};0\right)$.

**d)** Les foyers sont sur l'axe focal $y = 1$, à la distance $c = \sqrt{5}$ du centre ; les directrices sont perpendiculaires à l'axe focal, à la distance $\dfrac{a^2}{c}$ du centre.

Conclusion : foyers $F(\sqrt{5};1)$ et $F'(-\sqrt{5};1)$. Directrices $x = \pm\dfrac{a^2}{c} = \pm\dfrac{9\sqrt{5}}{5}$. Quatrième sommet $(0;-1)$. On construit $\Gamma$ à partir de ses quatre sommets $A$, $A'$, $B$, $(0;-1)$ et des deux points de c).
