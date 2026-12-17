**1) a)** On remplace $z$ par $3$ dans $P(z)$ et on regroupe parties réelles et parties imaginaires :
$$P(3) = 27 - 9(11+6i) + 3(28+38i) - 12 - 60i = 27 - 99 - 54i + 84 + 114i - 12 - 60i = 0.$$
Donc $3$ est une racine de $P$, et $P(z)$ se factorise par $(z - 3)$.

On développe $(z - 3)(z^2 + az + b) = z^3 + (a - 3)z^2 + (b - 3a)z - 3b$ et on identifie les coefficients avec ceux de $P$ :
- coefficient de $z^2$ : $a - 3 = -(11 + 6i)$, donc $a = -8 - 6i$ ;
- terme constant : $-3b = -12 - 60i$, donc $b = 4 + 20i$ ;
- vérification sur le coefficient de $z$ : $b - 3a = 4 + 20i + 24 + 18i = 28 + 38i$, ce qui convient.

Conclusion : $P(3) = 0$ ; par identification : $a = -8 - 6i$ et $b = 4 + 20i$, donc $P(z) = (z - 3)\big(z^2 - (8+6i)z + 4 + 20i\big)$.

**b)** Un produit est nul si et seulement si l'un de ses facteurs est nul : $P(z) = 0 \iff z = 3$ ou $z^2 - (8 + 6i)z + 4 + 20i = 0$.

On calcule le discriminant de l'équation du second degré :
$$\Delta = (8+6i)^2 - 4(4+20i) = 28 + 96i - 16 - 80i = 12 + 16i.$$

On cherche une racine carrée de $\Delta$ : $(4 + 2i)^2 = 16 + 16i - 4 = 12 + 16i$, donc $\Delta = (4 + 2i)^2$. Les deux solutions sont :
$$z' = \dfrac{8 + 6i + 4 + 2i}{2} = 6 + 4i, \qquad z'' = \dfrac{8 + 6i - 4 - 2i}{2} = 2 + 2i.$$

Conclusion : $S = \{\,3 \ ;\ 2 + 2i \ ;\ 6 + 4i\,\}$.

**c)** Les parties imaginaires des solutions sont $0$, $2$ et $4$. L'ordre imposé $\operatorname{Im}(z_A) < \operatorname{Im}(z_B) < \operatorname{Im}(z_C)$ donne : $z_A = 3$, $z_B = 2 + 2i$, $z_C = 6 + 4i$.

La somme des coefficients vaut $2 - 2 + 2 = 2 \neq 0$, donc le barycentre $G$ existe et
$$z_G = \dfrac{2z_A - 2z_B + 2z_C}{2} = z_A - z_B + z_C = 3 - 2 - 2i + 6 + 4i = 7 + 2i.$$

L'égalité $z_G - z_C = z_A - z_B$ signifie $\overrightarrow{CG} = \overrightarrow{BA}$ : on place les points $A(3;0)$, $B(2;2)$, $C(6;4)$ et $G(7;2)$.

Conclusion : $z_G = 7 + 2i$ ($ABCG$ est un parallélogramme).

**2) a)** On réduit $\overrightarrow{MM'}$ selon la somme des coefficients, qui vaut $2 - 2 + (3 - k) = 3 - k$.

Si $k = 3$, le terme en $\overrightarrow{MC}$ disparaît et, par la relation de Chasles :
$$\overrightarrow{MM'} = 2(\overrightarrow{MA} - \overrightarrow{MB}) = 2\overrightarrow{BA}.$$
Ce vecteur ne dépend pas de $M$ : $f_3$ est la translation de vecteur $2\overrightarrow{BA}$, d'affixe $2(z_A - z_B) = 2(1 - 2i) = 2 - 4i$.

Si $k \neq 3$, la somme des coefficients n'est pas nulle et $\overrightarrow{MM'}$ dépend de $M$ (voir b) : $f_k$ n'est pas une translation.

Conclusion : $f_k$ est une translation seulement pour $k = 3$ ; c'est la **translation de vecteur $2\overrightarrow{BA}$**, d'affixe $2 - 4i$.

**b)** Pour $k \neq 3$, la somme $3 - k$ n'est pas nulle, donc le barycentre $\Omega_k = \operatorname{bar}\{(A;2),(B;-2),(C;3-k)\}$ existe. Par la propriété de réduction du barycentre, $\overrightarrow{MM'} = (3-k)\overrightarrow{M\Omega_k}$, soit en affixes $z' - z = (3 - k)(\omega_k - z)$. En faisant passer les termes :
$$z' - \omega_k = (k - 2)(z - \omega_k).$$

Points invariants : $M' = M \iff z - \omega_k = (k - 2)(z - \omega_k) \iff (k - 3)(z - \omega_k) = 0$. Comme $k \neq 3$, cela équivaut à $z = \omega_k$ : $\Omega_k$ est l'unique point invariant.

L'écriture $z' - \omega_k = (k - 2)(z - \omega_k)$, avec $k - 2$ réel, non nul et différent de $1$, est celle d'une homothétie. On calcule l'affixe du centre :
$$\omega_k = \frac{2z_A - 2z_B + (3-k)z_C}{3 - k} = z_C + \frac{2(z_A - z_B)}{3 - k} = z_C + \frac{2 - 4i}{3 - k}.$$

Conclusion : $f_k$ est l'**homothétie de centre $\Omega_k$ et de rapport $k - 2$**, avec $\omega_k = 6 + 4i + \dfrac{2 - 4i}{3 - k}$.

**c)** D'après b), $\overrightarrow{C\Omega_k} = \dfrac{1}{3-k}\,\overrightarrow{u}$ où $\overrightarrow{u}(2;-4)$. On pose $t = \dfrac{1}{3 - k}$.
- $t$ ne s'annule jamais ;
- $t = 1 \iff k = 2$, valeur exclue.

Quand $k$ décrit $\mathbb{R}\setminus\{2;3\}$, $t$ décrit donc $\mathbb{R}\setminus\{0;1\}$, et $\Omega_k$ décrit la droite passant par $C$ et dirigée par $\overrightarrow{u}$, privée des points obtenus pour $t = 0$ et $t = 1$.

Équation de cette droite : $x = 6 + 2t$ et $y = 4 - 4t$, d'où $2x + y = 12 + 4t + 4 - 4t = 16$. Pour $t = 0$ on obtient $C$, et pour $t = 1$ le point d'affixe $6 + 4i + 2 - 4i = 8$.

Pour $k = 1$ : $t = \dfrac{1}{2}$ et $\omega_1 = 6 + 4i + \dfrac{2 - 4i}{2} = 7 + 2i = z_G$.

Conclusion : le lieu de $\Omega_k$ est la **droite passant par $C$ de vecteur directeur $(1;-2)$**, d'équation $2x + y = 16$, **privée de $C$** et **du point d'affixe $8$** ; et $\Omega_1 = G$.

**d)** Pour $k = 1$, $f_1$ est l'homothétie de centre $\Omega_1 = G$ et de rapport $1 - 2 = -1$, c'est-à-dire la symétrie centrale de centre $G$ : $z_{M'} = 2z_G - z$.

L'affixe du centre de gravité $R$ du triangle $AMM'$ est la moyenne des trois affixes ; les termes en $z$ se simplifient :
$$z_R = \dfrac{z_A + z + z_{M'}}{3} = \dfrac{z_A + 2z_G}{3} = \dfrac{3 + 14 + 4i}{3} = \dfrac{17}{3} + \dfrac{4}{3}i.$$

Le point $R$ ne dépend pas de la position de $M$ sur le cercle $\Gamma$.

Conclusion : le lieu de $R$ est **le seul point $R\left(\frac{17}{3};\frac{4}{3}\right)$**.

**3) a)** La somme des coefficients de $\varphi$ vaut $2 - 2 + 2 = 2$, et $G$ est le barycentre de $\{(A;2),(B;-2),(C;2)\}$. On introduit $G$ dans chaque carré ($MA^2 = MG^2 + 2\overrightarrow{MG}\cdot\overrightarrow{GA} + GA^2$, etc.) ; les doubles produits s'annulent car $2\overrightarrow{GA} - 2\overrightarrow{GB} + 2\overrightarrow{GC} = \vec{0}$. Il reste :
$$\varphi(M) = 2MG^2 + 2GA^2 - 2GB^2 + 2GC^2.$$

On calcule les distances à partir des affixes :
$$GA^2 = |-4 - 2i|^2 = 20, \quad GB^2 = |-5|^2 = 25, \quad GC^2 = |-1 + 2i|^2 = 5.$$
Donc $2(20 - 25 + 5) = 0$ et $\varphi(M) = 2MG^2$. Ainsi $M \in \Gamma_m \iff MG^2 = \dfrac{m}{2}$.

Conclusion :
- $m < 0$ : $\Gamma_m = \varnothing$ ;
- $m = 0$ : $\Gamma_m = \{G\}$ ;
- $m > 0$ : $\Gamma_m$ est le cercle de centre $G$ et de rayon $\sqrt{m/2}$.

**b)** Pour $m = 10 > 0$, $MG^2 = 5$, donc $MG = \sqrt{5}$. Comme $GC^2 = 5$, ce cercle passe par $C$.

Conclusion : $\Gamma_{10}$ est le cercle de centre $G(7;2)$ et de rayon $\sqrt{5}$ ; il passe par $C$ : c'est le cercle $\Gamma$ de la question 2d.
