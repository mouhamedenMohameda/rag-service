**1)** On remplace $z$ par $i$, avec $i^2 = -1$ et $i^3 = -i$ :
$$P(i) = -i + (5 + 4i) + i(7 + 10i) + 5 - 10i = -i + 5 + 4i + 7i - 10 + 5 - 10i = 0.$$

$i$ est racine, donc $P(z)$ se factorise par $(z - i)$. On cherche $P(z) = (z - i)(z^2 + az + b)$ ; en identifiant le coefficient de $z^2$ ($a - i = -5 - 4i$) et le terme constant ($-ib = 5 - 10i$), on trouve $a = -5 - 3i$ et $b = 10 + 5i$ :
$$P(z) = (z - i)\big(z^2 - (5 + 3i)z + 10 + 5i\big) ; \quad \Delta = (5+3i)^2 - 4(10+5i) = 16 + 30i - 40 - 20i = -24 + 10i = (1 + 5i)^2.$$

Racines $\dfrac{5 + 3i \pm (1 + 5i)}{2}$ : $\dfrac{6 + 8i}{2} = 3 + 4i$ et $\dfrac{4 - 2i}{2} = 2 - i$.

On range par parties réelles croissantes ($0 < 2 < 3$).

Conclusion : $P(i) = 0$ ; $z_0 = i$, $z_1 = 2 - i$, $z_2 = 3 + 4i$.

**2) a)** Le quotient $\dfrac{z_C - z_A}{z_B - z_A}$ donne à la fois le rapport des longueurs $\dfrac{AC}{AB}$ (son module) et l'angle $(\overrightarrow{AB}, \overrightarrow{AC})$ (son argument) :
$$\dfrac{z_C - z_A}{z_B - z_A} = \dfrac{3 + 3i}{2 - 2i} = \dfrac{(3 + 3i)(2 + 2i)}{8} = \dfrac{12i}{8} = \dfrac{3}{2}i.$$
C'est un imaginaire pur, donc $(\overrightarrow{AB}, \overrightarrow{AC}) = \dfrac{\pi}{2}$.

Conclusion : $ABC$ est **rectangle en $A$** (non isocèle : $AC = \frac{3}{2}AB$).

**b)** La somme des coefficients vaut $13 - 3 + 2 = 12 \ne 0$ ; l'affixe du barycentre est la moyenne pondérée des affixes :
$$z_G = \dfrac{13i - 3(2 - i) + 2(3 + 4i)}{12} = \dfrac{13i - 6 + 3i + 6 + 8i}{12} = \dfrac{24i}{12} = 2i.$$

Conclusion : $z_G = 2i$, soit $G(0;2)$.

**c)** On réduit la somme pondérée à l'aide du barycentre $G$ (somme des coefficients $12$) : en introduisant $G$ dans chaque distance, les termes croisés s'annulent :
$$13MA^2 - 3MB^2 + 2MC^2 = 12MG^2 + 13GA^2 - 3GB^2 + 2GC^2,$$
avec $GA^2 = |i - 2i|^2 = 1$, $GB^2 = |2 - 3i|^2 = 13$, $GC^2 = |3 + 2i|^2 = 13$ : $13 - 39 + 26 = 0$.

L'égalité devient $12MG^2 = 12 \iff MG = 1$.

Conclusion : $\Gamma$ est le **cercle de centre $G(0;2)$ et de rayon $1$** (il passe par $A$).

**3) a)** Les deux sommets d'une hyperbole sont symétriques par rapport à son centre.

Conclusion : le 2ème sommet est le symétrique de $A(0;1)$ par rapport à $G(0;2)$ : $A_2(0;3)$.

**b)** Le centre $G$ et le sommet $A$ sont sur la droite $x = 0$ : c'est l'axe focal. Axe focal $x = 0$, $a = GA = 1$ : $H : (y - 2)^2 - \dfrac{x^2}{b^2} = 1$. On détermine $b$ en écrivant que $C(3;4)$ est sur $H$ : $(4 - 2)^2 - \dfrac{9}{b^2} = 1$, soit $4 - \dfrac{9}{b^2} = 1$, donc $b^2 = 3$.

On multiplie par $-3$ :
$$(y-2)^2 - \dfrac{x^2}{3} = 1 \iff x^2 - 3(y - 2)^2 = -3.$$

Conclusion : $H$ a bien pour équation $x^2 - 3(y - 2)^2 = -3$.

**c)** On divise pour obtenir la forme réduite (centre $G$, axe focal vertical) : $\dfrac{(y - 2)^2}{1} - \dfrac{x^2}{3} = 1$, avec $a = 1$ et $b = \sqrt 3$. Pour une hyperbole, $c^2 = a^2 + b^2$ ; les foyers sont sur l'axe focal à la distance $c$ de $G$, et les asymptotes ont pour équations $y - 2 = \pm\dfrac{a}{b}x$.

$c = \sqrt{1 + 3} = 2$ : foyers $(0;2 - 2) = (0;0)$ et $(0;2 + 2) = (0;4)$.

Conclusion : équation réduite $\dfrac{(y - 2)^2}{1} - \dfrac{x^2}{3} = 1$ ; foyers $(0;0)$ et $(0;4)$. Excentricité $e = \dfrac{c}{a} = 2$. Asymptotes $y - 2 = \pm\dfrac{x}{\sqrt{3}}$. On construit $H$ à partir de ses sommets $A$ et $A_2$ et de ses asymptotes, qui se coupent en $G$.
