**1) a)** On calcule d'abord les puissances de $1 - i$ :
$$(1-i)^2 = 1 - 2i + i^2 = -2i, \qquad (1-i)^3 = (1-i)(-2i) = -2i + 2i^2 = -2 - 2i.$$

On remplace dans $P$, terme par terme :
- $(1-i)^3 = -2 - 2i$ ;
- $-(1+3i)(1-i)^2 = -(1+3i)(-2i) = 2i + 6i^2 = 2i - 6$ ;
- $2i(1-i) = 2i - 2i^2 = 2 + 2i$ ;
- $6 - 2i$.

Conclusion :
$P(1-i) = -2 - 2i - (1+3i)(-2i) + 2i(1-i) + 6 - 2i = -2 - 2i + 2i - 6 + 2i + 2 + 6 - 2i = 0$.

**b)** Comme $P(1 - i) = 0$, $P(z)$ se factorise par $(z - (1 - i)) = (z - 1 + i)$. On développe :
$$(z - 1 + i)(z^2 + az + b) = z^3 + (a - 1 + i)z^2 + \big(b + a(-1 + i)\big)z + b(-1 + i).$$

On identifie avec $P(z)$ :
- coefficient de $z^2$ : $a - 1 + i = -1 - 3i$, donc $a = -4i$ ;
- terme constant : $b(-1 + i) = 6 - 2i$, donc $b = \dfrac{(6 - 2i)(-1 - i)}{2} = \dfrac{-6 - 4i - 2}{2} = -4 - 2i$ ;
- vérification sur le coefficient de $z$ : $b + a(-1 + i) = -4 - 2i + 4i + 4 = 2i$, ce qui convient.

Conclusion : par identification : $a = -4i$ et $b = -4 - 2i$, donc $P(z) = (z - 1 + i)(z^2 - 4iz - 4 - 2i)$.

**c)** $P(z) = 0 \iff z = 1 - i$ ou $z^2 - 4iz - 4 - 2i = 0$. On calcule le discriminant de l'équation du second degré et on cherche une racine carrée :
$$\Delta = (4i)^2 + 4(4 + 2i) = -16 + 16 + 8i = 8i, \qquad (2 + 2i)^2 = 4 + 8i - 4 = 8i.$$

Donc $\Delta = (2 + 2i)^2$, et les solutions sont
$$z = \dfrac{4i \pm (2 + 2i)}{2}, \quad \text{soit } 1 + 3i \text{ et } -1 + i.$$

Conclusion : $S = \{\,1 - i \ ;\ -1 + i \ ;\ 1 + 3i\,\}$.

**2) a)** On place $A(-1;1)$, $B(1;-1)$ et $C(1;3)$. On compare les vecteurs issus de $A$ par leurs affixes : $\overrightarrow{AB}$ a pour affixe $2 - 2i$ et $\overrightarrow{AC}$ a pour affixe $2 + 2i = i(2 - 2i)$.

Le quotient $\dfrac{z_C - z_A}{z_B - z_A} = i$ a pour module $1$ et pour argument $\dfrac{\pi}{2}$ :
$$AB = AC = |2 - 2i| = 2\sqrt{2}, \qquad (\overrightarrow{AB}, \overrightarrow{AC}) = \dfrac{\pi}{2}.$$

Conclusion : $ABC$ est **rectangle isocèle en $A$** ($BC = 4$).

**b)** La somme des coefficients vaut $2 + 1 + 1 = 4 \neq 0$, donc le barycentre existe et son affixe est la moyenne pondérée des affixes :

Conclusion : $z_G = \dfrac{2(-1+i) + (1-i) + (1+3i)}{4} = \dfrac{4i}{4} = i$.

**c)** La somme des coefficients vaut $4$ et $G$ est le barycentre correspondant. On introduit $G$ dans chaque carré ; les doubles produits s'annulent car $2\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} = \vec{0}$ :
$$2MA^2 + MB^2 + MC^2 = 4MG^2 + 2GA^2 + GB^2 + GC^2.$$

On calcule les distances : $GA^2 = |-1 + i - i|^2 = 1$, $GB^2 = |1 - 2i|^2 = 5$, $GC^2 = |1 + 2i|^2 = 5$. Donc $2GA^2 + GB^2 + GC^2 = 2 + 5 + 5 = 12$, et
$$4MG^2 + 12 = 16 \iff MG^2 = 1 \iff MG = 1.$$

Conclusion : $\Gamma$ est le **cercle de centre $G(0;1)$ et de rayon $1$**.

**d)** La somme des coefficients $-2 + 1 + 1$ est nulle : il n'y a pas de barycentre, et l'expression est une fonction affine de $M$. On calcule avec $M(x;y)$ :
- $-2MA^2 = -2\big[(x+1)^2 + (y-1)^2\big] = -2x^2 - 4x - 2y^2 + 4y - 4$ ;
- $MB^2 + MC^2 = (x-1)^2 + (y+1)^2 + (x-1)^2 + (y-3)^2 = 2x^2 - 4x + 2y^2 - 4y + 12$.

Les termes du second degré s'éliminent :
$-2\big[(x+1)^2 + (y-1)^2\big] + (x-1)^2 + (y+1)^2 + (x-1)^2 + (y-3)^2 = -8x + 8$.

$-8x + 8 = 16 \iff x = -1$.

Conclusion : $\Delta$ est la **droite d'équation $x = -1$** (elle passe par $A$, parallèle à $(BC)$).

**3) a)** Une similitude directe de centre $C$ s'écrit $z' - z_C = a(z - z_C)$. La condition $s(A) = B$ donne $a$ :
$$a = \dfrac{z_B - z_C}{z_A - z_C} = \dfrac{-4i}{-2 - 2i} = \dfrac{2i}{1 + i} = \dfrac{2i(1 - i)}{2} = 1 + i.$$

On développe : $(1 + i)(-1 - 3i) = -1 - 3i - i + 3 = 2 - 4i$, puis on ajoute $1 + 3i$.

Conclusion : $z' = (1+i)(z - 1 - 3i) + 1 + 3i$, soit $\boxed{z' = (1+i)z + 3 - i}$.

**b)** Le rapport est le module de $a$ et l'angle un argument de $a$ : $|1 + i| = \sqrt{2}$ et $1 + i = \sqrt{2}\left(\dfrac{\sqrt 2}{2} + i\dfrac{\sqrt 2}{2}\right)$.

Conclusion : $1 + i = \sqrt{2}\,e^{i\pi/4}$ : rapport $\sqrt{2}$, angle $\dfrac{\pi}{4}$.

**4) a)** $B$ et $C$ ont la même abscisse $1$ : la directrice $(BC)$ est la droite $x = 1$.

L'axe focal d'une parabole est la perpendiculaire à la directrice passant par le foyer : ici la perpendiculaire à $(BC)$ passant par $A(-1;1)$, c'est-à-dire la droite $y = 1$. Le sommet est le point de l'axe à égale distance du foyer et de la directrice : c'est le milieu de $[AH]$, où $H(1;1)$ est le projeté de $A$ sur la directrice.

Conclusion : la directrice $(BC)$ est la droite $x = 1$. L'axe focal est la perpendiculaire à $(BC)$ passant par $A$ : la **droite $y = 1$**. Le sommet est le milieu de $A$ et de son projeté $(1;1)$ sur la directrice : $S(0;1)$.

**c)** (traitée avant b), car le tracé s'appuie sur les équations.) Par définition, $M(x;y) \in P$ si et seulement si $MA = d(M,(BC))$, avec $d(M,(BC)) = |x - 1|$. On élève au carré :
$$(x+1)^2 + (y-1)^2 = (x-1)^2 \iff (y-1)^2 = (x-1)^2 - (x+1)^2 = -4x.$$

Donc
$$P : (y - 1)^2 = -4x.$$

Pour $P'$, on utilise qu'une similitude transforme une parabole en parabole, le foyer en foyer et la directrice en directrice. $P' = s(P)$ est la parabole de foyer $s(A) = B$ et de directrice $s\big((BC)\big)$. Comme $s(C) = C$ et $s(B) = (1+i)(1-i) + 3 - i = 5 - i$, la directrice est la droite passant par $(1;3)$ et $(5;-1)$ : $x + y - 4 = 0$.

La distance d'un point $M(x;y)$ à cette droite est $\dfrac{|x + y - 4|}{\sqrt{2}}$. On écrit $MB^2 = d^2$ :
$$M \in P' \iff (x-1)^2 + (y+1)^2 = \dfrac{(x + y - 4)^2}{2}.$$

On multiplie par $2$ et on développe : $2x^2 + 2y^2 - 4x + 4y + 4 = x^2 + y^2 + 2xy - 8x - 8y + 16$.

Conclusion : $P : (y - 1)^2 = -4x$ et
$$P' : x^2 + y^2 - 2xy + 4x + 12y - 12 = 0.$$

**b)** On cherche les éléments de $P'$ par l'image des éléments de $P$. Le sommet de $P'$ est $s(S) = (1+i)i + 3 - i = 2$, soit $(2;0)$, et son axe est $s\big((y = 1)\big)$, la droite $(BS')$ d'équation $y = x - 2$, puisqu'elle passe par $s(A) = B(1;-1)$ et par $S'(2;0)$.

Conclusion : on trace $P$ (sommet $(0;1)$, ouverte vers les $x$ négatifs) puis $P'$ (sommet $(2;0)$, foyer $B$), symétrique par rapport à la droite $y = x - 2$ et ouverte du côté de $B$.
