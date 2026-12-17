On prend $AK$ comme unité, repère orthonormé direct $\left(A ; \overrightarrow{AK}, \overrightarrow{AJ}\right)$ : $z_A = 0$, $z_B = 2$, $z_C = 2i$, $z_I = \dfrac{z_B+z_C}{2} = 1 + i$, $z_J = i$, $z_K = 1$. $AKIJ$ est un carré de centre le milieu de $[AI]$.

**1)** On trace le triangle rectangle isocèle, puis les trois milieux.

Conclusion : figure : triangle $ABC$ rectangle isocèle en $A$ ($[AB]$ horizontal, $C$ au-dessus de $A$), les milieux $I$, $J$, $K$ ; $AKIJ$ est un carré.

**2. a)** L'angle d'une rotation de centre $I$ envoyant $J$ sur $K$ est un argument de $\dfrac{z_K - z_I}{z_J - z_I}$ :
$$\dfrac{z_K - z_I}{z_J - z_I} = \dfrac{1-(1+i)}{i-(1+i)} = \dfrac{-i}{-1} = i.$$

**L'angle de $r$ est $\dfrac{\pi}{2}$** et $r(z) = i(z - 1 - i) + 1 + i = iz + 2$. On calcule l'image de $A$ : $r(0) = 2$.

Conclusion : $r(A) = 2 = z_B$ : **$r(A) = B$** (en effet $IA = IB$ et $(IA) \perp (IB)$).

**b)** On suit le point $K$ à travers les deux transformations, puis on utilise le fait qu'un déplacement d'angle non nul ayant un point fixe est la rotation de centre ce point.

$t_{\overrightarrow{KJ}}(K) = J$, donc $f(K) = r(J) = K$. $f$ est la composée d'une translation (angle $0$) et d'une rotation d'angle $\dfrac{\pi}{2}$ : c'est un déplacement d'angle $\dfrac{\pi}{2}$, donc une rotation, qui fixe $K$.

Conclusion : **$f$ est la rotation de centre $K$ et d'angle $\dfrac{\pi}{2}$.** (En complexes : $\overrightarrow{KJ}$ a pour affixe $-1+i$, donc $f(z) = i(z - 1 + i) + 2 = iz + 1 - i$, et $f(1) = 1$.)

**3. a)** La composée de deux similitudes directes est une similitude directe ; son rapport est le produit des rapports et son angle la somme des angles (une homothétie de rapport positif a un angle nul).

Conclusion : $S$ est la composée de la rotation $r$ et de l'homothétie $h$, qui sont des similitudes directes : **$S$ est une similitude directe, de rapport $1 \times 2 = 2$ et d'angle $\dfrac{\pi}{2} + 0 = \dfrac{\pi}{2}$**.

**b)** On écrit $h$ puis $S = h\circ r$ en complexes : $h(z) = z_B + 2(z - z_B) = 2 + 2(z - 2) = 2z - 2$, donc
$$S(z) = 2(iz + 2) - 2 = 2iz + 2.$$

On applique cette écriture : $S(A) = h(B) = B$ ; $S(I) = 2i(1 + i) + 2 = 2i - 2 + 2 = 2i = z_C$ ; $S(J) = 2i \cdot i + 2 = 0$.

Conclusion : **$S(A) = B$, $S(I) = C$, $S(J) = A$.**

**c)** On calcule d'abord l'affixe du centre (point fixe de $S$), puis on cherche des coefficients $a$, $b$, $c$ tels que $z_\Omega = \dfrac{a z_A + b z_B + c z_C}{a+b+c}$.

$z_\Omega = 2iz_\Omega + 2 \iff z_\Omega = \dfrac{2}{1 - 2i} = \dfrac{2(1 + 2i)}{5} = \dfrac{2}{5} + \dfrac{4}{5}i$. On cherche $\Omega = \text{bar}\{(A, a) ; (B, b) ; (C, c)\}$ avec $a + b + c = 5$ : $z_\Omega = \dfrac{2b + 2ic}{5}$, d'où, en identifiant, $2b = 2$ et $2c = 4$ : $b = 1$, $c = 2$ et $a = 5 - 1 - 2 = 2$.

Conclusion : **$\Omega = \text{bar}\{(A, 2) ; (B, 1) ; (C, 2)\}$.**

Placement : $\Omega\left(\dfrac{2}{5} ; \dfrac{4}{5}\right)$ dans le repère. On peut aussi le construire : $S(J) = A$ et $S(A) = B$ donnent $\left(\overrightarrow{\Omega J}, \overrightarrow{\Omega A}\right) = \left(\overrightarrow{\Omega A}, \overrightarrow{\Omega B}\right) = \dfrac{\pi}{2}$ : $\Omega$ est l'intersection des cercles de diamètres $[AJ]$ et $[AB]$ autre que $A$.
