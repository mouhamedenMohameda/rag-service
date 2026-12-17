**1. a)** On remplace $z$ par $2$ dans $P(z)$, en calculant séparément chaque terme, puis on regroupe parties réelles et parties imaginaires. Pour la factorisation, on développe $(z - 2)(z^2 + az + b)$ et on identifie les coefficients avec ceux de $P$ ; le coefficient restant sert de vérification.
$$2^3 = 8, \qquad (1 + 5i) \times 4 = 4 + 20i, \qquad (10 - 6i) \times 2 = 20 - 12i$$

Conclusion : $P(2) = 8 - (1 + 5i)\times 4 - (10 - 6i)\times 2 + 16 + 8i = 8 - 4 - 20i - 20 + 12i + 16 + 8i = 0$.

$(z - 2)(z^2 + az + b) = z^3 + (a - 2)z^2 + (b - 2a)z - 2b$. Par identification : $a - 2 = -(1 + 5i)$, d'où $a = 1 - 5i$ ; $-2b = 16 + 8i$, d'où $b = -8 - 4i$ ; et $b - 2a = -8 - 4i - 2 + 10i = -10 + 6i = -(10 - 6i)$ ✓.
$$P(z) = (z - 2)\left(z^2 + (1 - 5i)z - 8 - 4i\right).$$

**b)** On développe avec l'identité remarquable $(u + v)^2 = u^2 + 2uv + v^2$, en se rappelant que $i^2 = -1$.
$$3^2 = 9, \qquad 2 \times 3 \times i = 6i, \qquad i^2 = -1$$

Conclusion : $(3 + i)^2 = 9 - 1 + 6i = 8 + 6i$.

**c)** $P(z) = 0$ équivaut à $z = 2$ ou $z^2 + (1 - 5i)z - 8 - 4i = 0$. On résout cette équation du second degré avec $\Delta = a^2 - 4b$ ; le 1. b) donne une racine carrée $\delta = 3 + i$ de $\Delta$, et les solutions sont $\dfrac{-a \pm \delta}{2}$.
$$(1 - 5i)^2 = 1 - 10i + 25i^2 = -24 - 10i, \qquad -4b = 32 + 16i$$
$$-(1 - 5i) + (3 + i) = 2 + 6i, \qquad -(1 - 5i) - (3 + i) = -4 + 4i$$

Conclusion : pour $z^2 + (1 - 5i)z - 8 - 4i = 0$ : $\Delta = (1 - 5i)^2 + 4(8 + 4i) = 1 - 25 - 10i + 32 + 16i = 8 + 6i = (3 + i)^2$. Les solutions sont $\dfrac{-(1 - 5i) \pm (3 + i)}{2}$ : $\dfrac{2 + 6i}{2} = 1 + 3i$ et $\dfrac{-4 + 4i}{2} = -2 + 2i$.
$$S = \{2\,;\ 1 + 3i\,;\ -2 + 2i\}.$$

**2. a)** Le point d'affixe $x + iy$ a pour coordonnées $(x;y)$ : l'abscisse est la partie réelle, l'ordonnée la partie imaginaire.
$$z_A = 2 + 0i, \qquad z_B = 1 + 3i, \qquad z_C = -2 + 2i$$

Conclusion : figure : $A(2\,;0)$, $B(1\,;3)$, $C(-2\,;2)$.

**b)** L'affixe du milieu d'un segment est la demi-somme des affixes de ses extrémités.
$$z_A + z_C = 2 + (-2 + 2i) = 2i$$

Conclusion : $z_I = \dfrac{z_A + z_C}{2} = \dfrac{2 - 2 + 2i}{2} = i$.

**c)** Le module $|z_I - z_M|$ est la distance $IM$, et $|x + iy| = \sqrt{x^2 + y^2}$. Un point équidistant des trois sommets est le centre du cercle circonscrit.
$$|i - 2| = \sqrt{(-2)^2 + 1^2} = \sqrt{5}, \qquad |-1 - 2i| = \sqrt{1 + 4} = \sqrt{5}, \qquad |2 - i| = \sqrt{4 + 1} = \sqrt{5}$$

Conclusion : $|z_I - z_A| = |i - 2| = \sqrt{5}$ ; $|z_I - z_B| = |-1 - 2i| = \sqrt{5}$ ; $|z_I - z_C| = |2 - i| = \sqrt{5}$. Les trois distances sont égales : $I$ est équidistant de $A$, $B$, $C$, donc **$I$ est le centre du cercle circonscrit au triangle $ABC$** (de rayon $\sqrt{5}$). Comme $I$ est le milieu de $[AC]$, $[AC]$ est un diamètre : $ABC$ est rectangle en $B$.

**3.** $f(z) = \dfrac{z - 2}{z + 2 - 2i} = \dfrac{z - z_A}{z - z_C}$.

**a)** Pour $M \neq A$ et $M \neq C$, un argument de $\dfrac{z - z_A}{z - z_C}$ est l'angle $\left(\overrightarrow{MC}, \overrightarrow{MA}\right)$. Un angle droit en $M$ entre $A$ et $C$ caractérise le cercle de diamètre $[AC]$ (privé de $A$ et $C$).
$$\arg\left(\dfrac{z_A - z}{z_C - z}\right) = \left(\overrightarrow{MC}, \overrightarrow{MA}\right)\ [2\pi]$$

Conclusion : $\arg f(z) = \dfrac{\pi}{2}\ [\pi] \iff f(z)$ imaginaire pur non nul $\iff \left(\overrightarrow{MC}, \overrightarrow{MA}\right) = \dfrac{\pi}{2}\ [\pi]$. **$\Gamma_1$ est le cercle de diamètre $[AC]$** (centre $i$, rayon $\sqrt{5}$), privé de $A$ et de $C$.

**b)** Le module d'un quotient est le quotient des modules : $|f(z)| = \dfrac{MA}{MC}$. L'ensemble des points équidistants de $A$ et $C$ est la médiatrice de $[AC]$ ; un vecteur normal est $\overrightarrow{AC}$ et elle passe par le milieu $I$.
$$\overrightarrow{AC} = (-2 - 2\,;\ 2 - 0) = (-4\,;\ 2), \qquad \overrightarrow{IM} \cdot \overrightarrow{AC} = 0$$

Conclusion : $|f(z)| = 1 \iff MA = MC$ : **$\Gamma_2$ est la médiatrice de $[AC]$**. Elle passe par $I(0\,;1)$ et est perpendiculaire à $\overrightarrow{AC} = (-4, 2)$ : son équation est $-4x + 2(y - 1) = 0$, soit $y = 2x + 1$ (elle passe par $B$).

**c)** Un nombre complexe est égal à son conjugué si et seulement s'il est réel. Un quotient $\dfrac{z - z_A}{z - z_C}$ réel signifie que $\overrightarrow{CM}$ et $\overrightarrow{AM}$ sont colinéaires ; on écrit la droite $(AC)$ par une équation cartésienne.
$$\text{pente de } (AC) = \dfrac{2 - 0}{-2 - 2} = -\dfrac{1}{2}, \qquad y = -\dfrac{1}{2}(x - 2) \iff x + 2y = 2$$

Conclusion : $f(z) = \overline{f(z)} \iff f(z) \in \mathbb{R} \iff \dfrac{z - z_A}{z - z_C}$ réel $\iff M$, $A$, $C$ alignés. **$\Gamma_3$ est la droite $(AC)$ privée de $C$**, d'équation $x + 2y = 2$.
