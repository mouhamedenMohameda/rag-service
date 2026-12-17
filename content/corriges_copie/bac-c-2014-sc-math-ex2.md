**1. a)** On remplace $z$ par $2i$ dans $P(z)$. On calcule d'abord les puissances : $(2i)^2 = 4i^2 = -4$ et $(2i)^3 = (2i)^2 \times 2i = -8i$.

Puis chaque terme :
- $(2 - 2i)(2i)^2 = (2 - 2i)(-4) = -8 + 8i$ ;
- $(-2 - 8i)(2i) = -4i - 16i^2 = 16 - 4i$.

Donc
$$P(2i) = -8i + (-8 + 8i) + (16 - 4i) - 8 + 4i = -8i - 8 + 8i - 4i + 16 - 8 + 4i = 0.$$

Conclusion : $P(2i) = 0$, donc $2i$ est une racine de $P$.

**b)** Puisque $2i$ est racine, on peut factoriser $P(z)$ par $(z - 2i)$ : on cherche $a$ et $b$ tels que $P(z) = (z - 2i)(z^2 + az + b)$.

On développe :
$$(z - 2i)(z^2 + az + b) = z^3 + (a - 2i)z^2 + (b - 2ia)z - 2ib.$$

Par identification des coefficients avec $P(z)$ :
- coefficient de $z^2$ : $a - 2i = 2 - 2i$, donc $a = 2$ ;
- coefficient de $z$ : $b - 2ia = -2 - 8i$, donc $b = -2 - 8i + 4i = -2 - 4i$ ;
- terme constant : on vérifie que $-2ib = -2i(-2 - 4i) = 4i + 8i^2 = -8 + 4i$ ✓.

Ainsi $P(z) = (z - 2i)(z^2 + 2z - 2 - 4i)$. Un produit est nul si et seulement si l'un des facteurs est nul : il reste à résoudre $z^2 + 2z - 2 - 4i = 0$.

Le discriminant vaut
$$\Delta = 2^2 - 4 \times 1 \times (-2 - 4i) = 4 + 8 + 16i = 12 + 16i.$$
On cherche une racine carrée : $(4 + 2i)^2 = 16 + 16i + 4i^2 = 12 + 16i$. On prend $\delta = 4 + 2i$.

Les solutions sont
$$z_1 = \dfrac{-2 + (4 + 2i)}{2} = 1 + i, \qquad z_2 = \dfrac{-2 - (4 + 2i)}{2} = -3 - i.$$

Conclusion :
$$\mathcal{S} = \{2i\ ;\ 1 + i\ ;\ -3 - i\}.$$

**2. a)** Une transformation d'écriture complexe $z' = az + b$, avec $a$ complexe non nul, est une similitude directe ; si $a \neq 1$, elle a un unique point fixe, son centre.

Ici $a = \dfrac{i}{3}$ et $b = \dfrac{2}{3} + 2i$. Comme $a \neq 0$, $f$ est une similitude directe. Son rapport est $|a| = \dfrac{1}{3}$ ; comme $\dfrac{i}{3} = \dfrac{1}{3}e^{i\pi/2}$, un angle est $\arg a = \dfrac{\pi}{2}$.

Le centre $A$ est le point fixe : $z_A = az_A + b$, d'où $z_A = \dfrac{b}{1 - a}$. On multiplie numérateur et dénominateur par $3$, puis par le conjugué $3 + i$ :
$$z_A = \dfrac{\frac{2}{3} + 2i}{1 - \frac{i}{3}} = \dfrac{2 + 6i}{3 - i} = \dfrac{(2 + 6i)(3 + i)}{10} = \dfrac{6 + 2i + 18i - 6}{10} = 2i.$$

Conclusion : $f$ est la similitude directe de centre **$A(2i)$**, de rapport $\dfrac{1}{3}$ et d'angle $\dfrac{\pi}{2}$.

**b)** Le point $B(-3, -1)$ a pour affixe $z_B = -3 - i$. On applique $f$ :
$$z_C = \dfrac{i}{3}(-3 - i) + \dfrac{2}{3} + 2i = -i - \dfrac{i^2}{3} + \dfrac{2}{3} + 2i = -i + \dfrac{1}{3} + \dfrac{2}{3} + 2i = 1 + i.$$
Donc **$C(1 + i)$**, c'est-à-dire $C(1 ; 1)$.

Sur la figure, on place $A(0 ; 2)$, $B(-3 ; -1)$ et $C(1 ; 1)$.

Nature du triangle : $C = f(B)$ et $A$ est le centre de $f$, donc $z_C - z_A = a(z_B - z_A)$. On le vérifie par le calcul :
$$\dfrac{z_C - z_A}{z_B - z_A} = \dfrac{1 + i - 2i}{-3 - i - 2i} = \dfrac{1 - i}{-3 - 3i} = \dfrac{(1 - i)(-3 + 3i)}{18} = \dfrac{6i}{18} = \dfrac{i}{3}.$$
Ce quotient est un imaginaire pur non nul : $\left(\overrightarrow{AB}, \overrightarrow{AC}\right) = \dfrac{\pi}{2}$, donc $(AB) \perp (AC)$, avec $AC = \dfrac{1}{3}AB$.

Conclusion : $z_C = 1 + i$ et le triangle $ABC$ est **rectangle en $A$**.

**c)** La somme des coefficients vaut $-4 + 1 + 6 = 3 \neq 0$, donc le barycentre $G$ existe et
$$z_G = \dfrac{-4z_A + z_B + 6z_C}{-4 + 1 + 6} = \dfrac{-8i + (-3 - i) + (6 + 6i)}{3} = \dfrac{3 - 3i}{3} = 1 - i.$$
Donc **$G(1 ; -1)$**.

Cocyclicité : le triangle $ABC$ est rectangle en $A$, donc il est inscrit dans le cercle de diamètre $[BC]$ (son hypoténuse). Le centre $\Omega$ de ce cercle est le milieu de $[BC]$ :
$$z_\Omega = \dfrac{z_B + z_C}{2} = \dfrac{-3 - i + 1 + i}{2} = -1,$$
et son rayon vaut $\dfrac{BC}{2} = \dfrac{|z_C - z_B|}{2} = \dfrac{|4 + 2i|}{2} = \dfrac{\sqrt{20}}{2} = \sqrt{5}$.

On calcule la distance de $\Omega$ à $G$ : $\Omega G = |1 - i - (-1)| = |2 - i| = \sqrt{5}$. Le point $G$ est donc aussi sur ce cercle.

Conclusion : $z_G = 1 - i$ et les points **$A$, $B$, $C$, $G$ sont cocycliques**, sur le cercle de centre $\Omega(-1)$ et de rayon $\sqrt{5}$.

**3. a)** On réduit l'expression à l'aide du barycentre $G$ des points $(A, -4)$, $(B, 1)$, $(C, 6)$, dont la somme des coefficients vaut $3 \neq 0$. En introduisant $G$ par la relation de Chasles ($\overrightarrow{MA} = \overrightarrow{MG} + \overrightarrow{GA}$, etc.), les doubles produits s'annulent car $-4\overrightarrow{GA} + \overrightarrow{GB} + 6\overrightarrow{GC} = \vec 0$. On obtient, pour tout point $M$ :
$$-4MA^2 + MB^2 + 6MC^2 = 3MG^2 + \left(-4GA^2 + GB^2 + 6GC^2\right).$$

On calcule les distances avec $z_G = 1 - i$ :
- $GA^2 = |2i - (1 - i)|^2 = |-1 + 3i|^2 = 10$ ;
- $GB^2 = |-3 - i - (1 - i)|^2 = |-4|^2 = 16$ ;
- $GC^2 = |1 + i - (1 - i)|^2 = |2i|^2 = 4$.

Donc $-4GA^2 + GB^2 + 6GC^2 = -40 + 16 + 24 = 0$, et
$$M \in \Gamma_1 \iff 3MG^2 = 30 \iff MG^2 = 10 \iff MG = \sqrt{10}.$$

Conclusion : **$\Gamma_1$ est le cercle de centre $G$ et de rayon $\sqrt{10}$** (il passe par $A$, puisque $GA^2 = 10$).

**b)** On travaille avec les coordonnées. Soit $M(x ; y)$ ; avec $B(-3 ; -1)$ et $C(1 ; 1)$ :
$$MB^2 - MC^2 = (x + 3)^2 + (y + 1)^2 - (x - 1)^2 - (y - 1)^2.$$
On développe : $(x + 3)^2 - (x - 1)^2 = 8x + 8$ et $(y + 1)^2 - (y - 1)^2 = 4y$. Donc
$$MB^2 - MC^2 = 8x + 4y + 8.$$

Ainsi
$$M \in \Gamma_2 \iff 8x + 4y + 8 = 16 \iff 8x + 4y - 8 = 0 \iff 2x + y - 2 = 0.$$

Un vecteur normal à cette droite est $(2 ; 1)$, colinéaire à $\overrightarrow{BC}(4 ; 2)$ : la droite est perpendiculaire à $(BC)$. Elle passe par $A(0 ; 2)$, car $2 \times 0 + 2 - 2 = 0$.

Conclusion : **$\Gamma_2$ est la droite d'équation $2x + y = 2$**, perpendiculaire à $(BC)$ et passant par $A$.
