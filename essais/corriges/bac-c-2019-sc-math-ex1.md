**1) a)** On développe le produit et on identifie les coefficients avec ceux de $P$ :
$$(z - 3 - 4i)(z^2 + mz + p) = z^3 + (m - 3 - 4i)z^2 + \big(p - (3 + 4i)m\big)z - (3 + 4i)p.$$
En identifiant : $m - 3 - 4i = -12 - 5i$ donne $m = -9 - i$, et $-(3 + 4i)p = -(54 + 97i)$ donne $p = \dfrac{54 + 97i}{3 + 4i} = \dfrac{(54 + 97i)(3 - 4i)}{25} = 22 + 3i$. (Contrôle : $p - (3 + 4i)m = 22 + 3i + 27 + 39i - 4 = 45 + 42i$.)

On résout ensuite le facteur du second degré par le discriminant : $z^2 - (9 + i)z + 22 + 3i = 0$ : $\Delta = (9+i)^2 - 4(22+3i) = 80 + 18i - 88 - 12i = -8 + 6i = (1 + 3i)^2$, d'où $z = \dfrac{9 + i \pm (1 + 3i)}{2}$ : $5 + 2i$ et $4 - i$.

Conclusion : $m = -9 - i$, $p = 22 + 3i$, et $S = \{\,3 + 4i \ ;\ 5 + 2i \ ;\ 4 - i\,\}$.

**b)** On range les solutions par parties réelles décroissantes : $5 \ge 4 \ge 3$.

Conclusion : $z_A = 5 + 2i$, $z_B = 4 - i$, $z_C = 3 + 4i$, soit $A(5;2)$, $B(4;-1)$, $C(3;4)$.

**2) a)** La somme des coefficients vaut $-3 + 2 + 3 = 2 \ne 0$ ; l'affixe du barycentre est la moyenne pondérée des affixes :
$$z_I = \dfrac{-3(5 + 2i) + 2(4 - i) + 3(3 + 4i)}{2} = \dfrac{-15 - 6i + 8 - 2i + 9 + 12i}{2} = \dfrac{2 + 4i}{2} = 1 + 2i.$$

Conclusion : $z_I = 1 + 2i$.

**b)** Une similitude directe de centre $I$, de rapport $k$ et d'angle $\theta$ s'écrit $z' - z_I = ke^{i\theta}(z - z_I)$. Ici $\dfrac{1}{\sqrt{2}}e^{i\pi/4} = \dfrac{1}{\sqrt 2} \times \dfrac{\sqrt 2}{2}(1 + i) = \dfrac{1 + i}{2}$, donc $z' - z_I = \dfrac{1+i}{2}(z - z_I)$.

On développe : $z' = \dfrac{1 + i}{2}z + (1 + 2i) - \dfrac{(1 + i)(1 + 2i)}{2} = \dfrac{1 + i}{2}z + \dfrac{2 + 4i + 1 - 3i}{2}$.

Conclusion :
$$S : z' = \frac{1+i}{2}\,z + \frac{3 + i}{2}.$$

**c)** On applique l'écriture complexe à $z_C = 3 + 4i$, avec $(1 + i)(3 + 4i) = 3 + 4i + 3i - 4 = -1 + 7i$ :
$$S(C) : \dfrac{(1+i)(3+4i)}{2} + \dfrac{3+i}{2} = \dfrac{-1 + 7i + 3 + i}{2} = 1 + 4i = z_D.$$

Conclusion : l'image de $C$ par $S$ est bien le point $D$ d'affixe $1 + 4i$.

**3) a)** On repère la position des sommets par rapport au centre. $\overrightarrow{ID}(0;2)$ et $\overrightarrow{IA}(4;0)$ sont orthogonaux : $D$ est un sommet du petit axe ($b = 2$, vertical) et $A$ un sommet du grand axe ($a = 4$, horizontal).

Une ellipse de centre $I(1;2)$, d'axes parallèles aux axes du repère, a pour équation $\dfrac{(x - 1)^2}{a^2} + \dfrac{(y - 2)^2}{b^2} = 1$.

Conclusion :
$$\Gamma : \frac{(x - 1)^2}{16} + \frac{(y - 2)^2}{4} = 1.$$

**b)** Pour une ellipse, $c^2 = a^2 - b^2$ et $e = \dfrac{c}{a}$ ; les foyers sont sur le grand axe ($y = 2$), à la distance $c$ du centre. $c = \sqrt{16 - 4} = 2\sqrt{3}$, $e = \dfrac{c}{a} = \dfrac{\sqrt{3}}{2}$.

Les autres sommets sont les symétriques de $A$ et $D$ par rapport à $I$ : $2z_I - z_A = -3 + 2i$ et $2z_I - z_D = 1$.

Conclusion : $e = \dfrac{\sqrt 3}{2}$ ; foyers $(1 + 2\sqrt{3};2)$ et $(1 - 2\sqrt{3};2)$. Autres sommets : $(-3;2)$ et $(1;0)$. On trace $\Gamma$ à partir de ses quatre sommets.

**4) a)** On applique $S$ successivement, en partant de $M_0 = C$ ($M_1 = S(C) = D$ d'après 2) c)). On calcule $(1 + i)(1 + 4i) = -3 + 5i$ et $(1 + i)(3i) = -3 + 3i$ :
$$z_1 = z_D = 1 + 4i, \quad z_2 = \dfrac{(1+i)(1+4i)}{2} + \dfrac{3+i}{2} = 3i, \quad z_3 = \dfrac{(1+i)(3i)}{2} + \dfrac{3+i}{2} = 2i.$$

Conclusion : $z_1 = 1 + 4i$, $z_2 = 3i$, $z_3 = 2i$.

**b)** Par récurrence, l'écriture $z' - z_I = \dfrac{1 + i}{2}(z - z_I)$ appliquée $n$ fois donne $z_n - z_I = \left(\dfrac{1+i}{2}\right)^n (z_C - z_I)$, donc $\arg(z_n - z_I) \equiv \dfrac{\pi}{4} + \dfrac{n\pi}{4}\ [2\pi]$, car $\arg(z_C - z_I) = \arg(2 + 2i) = \dfrac{\pi}{4}$.

On compare avec les directions des quatre droites depuis $I$ : $(IC)$ : $\frac{\pi}{4}$ ($z_C - z_I = 2 + 2i$) ; $(ID)$ : $\frac{\pi}{2}$ ($2i$) ; $(IB)$ : $-\frac{\pi}{4} \equiv \frac{3\pi}{4}\ [\pi]$ ($3 - 3i$) ; $(IA)$ : $0$ ($4$).

Une droite passant par $I$ est déterminée par une direction modulo $\pi$. Modulo $\pi$, la direction de $\overrightarrow{IM_n}$ ne dépend que du reste de $n$ modulo $4$ :
$n \equiv 0 \to (IC)$, $n \equiv 1 \to (ID)$, $n \equiv 2 \to (IB)$, $n \equiv 3 \to (IA)$.

Conclusion : tous les $M_n$ sont sur l'une des quatre droites ; $2019 = 4 \times 504 + 3$ : $M_{2019} \in (IA)$.
