**1) a)** On développe avec $(a - b)^2 = a^2 - 2ab + b^2$ et $i^2 = -1$.
$$4^2 = 16, \qquad 2 \times 4 \times 2i = 16i, \qquad (2i)^2 = -4$$

Conclusion : $(4 - 2i)^2 = 16 - 16i - 4 = 12 - 16i$.

**b)** On remplace $z$ par $1$, puis on développe la forme factorisée, on ordonne selon les puissances de $z$ et on identifie avec les coefficients de $P$.
$$-(5 + 4i) \times 1^2 = -5 - 4i, \qquad a - 1 = -5 - 4i, \qquad -b = 3 - 12i$$

Conclusion : $P(1) = 1 - 5 - 4i + 1 + 16i + 3 - 12i = 0$.

$(z - 1)(z^2 + az + b) = z^3 + (a - 1)z^2 + (b - a)z - b$. Par identification : $a = -4 - 4i$ et $b = -3 + 12i$. On vérifie $b - a = 1 + 16i$.

**c)** $P(z) = 0 \iff z = 1$ ou $z^2 + az + b = 0$. On résout le trinôme par le discriminant, et on reconnaît le carré de la question a).
$$(4 + 4i)^2 = 16 + 32i - 16 = 32i, \qquad \dfrac{4 + 4i + 4 - 2i}{2} = \dfrac{8 + 2i}{2}, \qquad \dfrac{4 + 4i - 4 + 2i}{2} = \dfrac{6i}{2}$$

Conclusion : $z^2 - (4 + 4i)z - 3 + 12i = 0$ : $\Delta = (4 + 4i)^2 - 4(-3 + 12i) = 32i + 12 - 48i = 12 - 16i = (4 - 2i)^2$. Donc $z = \dfrac{4 + 4i \pm (4 - 2i)}{2}$, soit $4 + i$ ou $3i$. Solutions : $1$, $3i$ et $4 + i$.

**2) a)** Chaque point d'affixe $x + iy$ a pour coordonnées $(x;y)$.

Conclusion : on place $A(1;0)$, $B(0;3)$ et $C(4;1)$ : l'abscisse est la partie réelle de l'affixe, l'ordonnée sa partie imaginaire.

**b)** $ABDC$ parallélogramme se traduit par $\overrightarrow{AB} = \overrightarrow{CD}$, soit $z_B - z_A = z_D - z_C$.
$$z_D = 3i + 4 + i - 1$$

Conclusion : $\overrightarrow{AB} = \overrightarrow{CD} \iff z_D = z_B + z_C - z_A = 3 + 4i$.

**3) a)** On calcule $f(1)$ en multipliant par le conjugué du dénominateur ($|-3 - i|^2 = 10$). Comme $f(z_A) = \dfrac{z_A - z_B}{z_A - z_C}$, son module donne $\dfrac{AB}{AC}$ et son argument l'angle $(\overrightarrow{AC}, \overrightarrow{AB})$.
$$(1 - 3i)(-3 + i) = -3 + i + 9i - 3i^2 = 10i, \qquad |i| = 1, \qquad \arg i \equiv \dfrac{\pi}{2}$$

Conclusion : $f(1) = \dfrac{1 - 3i}{-3 - i} = \dfrac{(1 - 3i)(-3 + i)}{10} = \dfrac{10i}{10} = i$.

Comme $f(z) = \dfrac{z - z_B}{z - z_C}$ : $AB = AC$ et $(\overrightarrow{AC}, \overrightarrow{AB}) \equiv \dfrac{\pi}{2}$. $ABC$ est **rectangle isocèle en $A$**.

**b)** Le module d'un quotient est le quotient des modules, avec $|z - z_B| = MB$ et $|z - z_C| = MC$. Les points équidistants de $B$ et $C$ forment la médiatrice de $[BC]$.
$$|f(z)| = \dfrac{MB}{MC}$$

Conclusion : $|f(z)| = 1 \iff MB = MC$ : $\Gamma_1$ est la **médiatrice de $[BC]$**.

**c)** Un complexe est imaginaire pur s'il est nul ou si son argument vaut $\dfrac{\pi}{2}$ modulo $\pi$. $f(z) = 0$ donne $M = B$ ; sinon, l'argument de $f(z)$ est l'angle $(\overrightarrow{MC}, \overrightarrow{MB})$, et un angle droit en $M$ place $M$ sur le cercle de diamètre $[BC]$.
$$f(z) = 0 \iff z = z_B, \qquad (MB) \perp (MC)$$

Conclusion : $f(z)$ imaginaire pur $\iff M = B$ ou $(\overrightarrow{MC}, \overrightarrow{MB}) \equiv \dfrac{\pi}{2} \ [\pi]$ : $\Gamma_2$ est le **cercle de diamètre $[BC]$ privé de $C$**.

**d)** On utilise la valeur $f(1) = i$ trouvée au 3) a) et on vérifie chacune des deux conditions.

Conclusion : $f(1) = i$ : $|f(1)| = 1$, donc $A \in \Gamma_1$ ; $i$ est imaginaire pur, donc $A \in \Gamma_2$.
