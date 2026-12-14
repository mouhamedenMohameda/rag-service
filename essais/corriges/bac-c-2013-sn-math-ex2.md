**1. a)** On calcule d'abord $P(4)$ en remplaçant $z$ par $4$, puis on factorise $P(z)$ par $(z - 4)$ en identifiant les coefficients.

$$P(4) = 4^3 - (9 - i)\times 4^2 + (28 - 5i)\times 4 - 32 + 4i.$$
On développe chaque terme : $4^3 = 64$, $(9 - i)\times 16 = 144 - 16i$ et $(28 - 5i)\times 4 = 112 - 20i$. Donc
$$P(4) = 64 - 144 + 16i + 112 - 20i - 32 + 4i = 0.$$
Le nombre $4$ est donc une racine de $P$, ce qui permet de factoriser $P(z)$ par $(z - 4)$.

On développe la forme cherchée :
$$(z - 4)(z^2 + az + b) = z^3 + (a - 4)z^2 + (b - 4a)z - 4b.$$

Deux polynômes égaux pour tout $z$ ont les mêmes coefficients. Par identification avec $P(z)$ :
- coefficient de $z^2$ : $a - 4 = -9 + i$, donc $a = -5 + i$ ;
- coefficient de $z$ : $b - 4a = 28 - 5i$, donc $b = 28 - 5i + 4(-5 + i) = 8 - i$ ;
- terme constant : on vérifie que $-4b = -32 + 4i$ ✓.

Conclusion : $a = -5 + i$, $b = 8 - i$ et
$$P(z) = (z - 4)\left(z^2 - (5 - i)z + 8 - i\right) = (z - 4)\,Q(z).$$

**b)** Un produit est nul si et seulement si l'un de ses facteurs est nul : $P(z) = 0 \iff z = 4$ ou $Q(z) = 0$. On résout donc l'équation du second degré $z^2 - (5 - i)z + 8 - i = 0$.

Son discriminant est
$$\Delta = (5 - i)^2 - 4(8 - i) = 25 - 10i - 1 - 32 + 4i = -8 - 6i.$$

On cherche une racine carrée $\delta$ de $\Delta$. On remarque que $(1 - 3i)^2 = 1 - 6i - 9 = -8 - 6i$ ; on prend donc $\delta = 1 - 3i$.

Les solutions sont $z = \dfrac{(5 - i) \pm \delta}{2}$ :
$$z_1 = \dfrac{5 - i + 1 - 3i}{2} = 3 - 2i, \qquad z_2 = \dfrac{5 - i - 1 + 3i}{2} = 2 + i.$$

Conclusion : l'ensemble des solutions de $P(z) = 0$ est
$$\mathcal{S} = \{4\ ;\ 2 + i\ ;\ 3 - 2i\}.$$

**2.** D'après 1. b), les trois solutions sont $4$, $2 + i$ et $3 - 2i$. Le point $B$ est celui dont l'affixe a une partie imaginaire positive et $C$ celui dont l'affixe a une partie imaginaire négative : $A(4)$, $B(2 + i)$ et $C(3 - 2i)$.

**a)** On cherche l'écriture complexe de la similitude directe $s$ de centre $C$ telle que $s(A) = B$.

Une similitude directe de centre $C$ a une écriture de la forme $z' - z_C = k(z - z_C)$, où $k$ est un complexe non nul. La condition $s(A) = B$ donne $z_B - z_C = k(z_A - z_C)$, donc
$$k = \dfrac{z_B - z_C}{z_A - z_C} = \dfrac{(2 + i) - (3 - 2i)}{4 - (3 - 2i)} = \dfrac{-1 + 3i}{1 + 2i}.$$

On multiplie par le conjugué du dénominateur :
$$k = \dfrac{(-1 + 3i)(1 - 2i)}{(1 + 2i)(1 - 2i)} = \dfrac{-1 + 2i + 3i + 6}{5} = \dfrac{5 + 5i}{5} = 1 + i.$$

On remplace dans l'écriture : $z' - (3 - 2i) = (1 + i)\left(z - (3 - 2i)\right)$. On développe $(1 + i)(3 - 2i) = 3 - 2i + 3i + 2 = 5 + i$, d'où
$$z' = (1 + i)z - (5 + i) + 3 - 2i = (1 + i)z - 2 - 3i.$$

Conclusion : l'expression complexe de $s$ est $z' = (1 + i)z - 2 - 3i$.

**b)** Pour une similitude directe d'écriture $z' = kz + c$, le rapport est $|k|$ et un angle est un argument de $k$. Ici $k = 1 + i$.

Le module vaut $|1 + i| = \sqrt{1^2 + 1^2} = \sqrt{2}$. On écrit $1 + i = \sqrt{2}\left(\dfrac{\sqrt{2}}{2} + i\dfrac{\sqrt{2}}{2}\right) = \sqrt{2}\,e^{i\pi/4}$, donc un argument de $k$ est $\dfrac{\pi}{4}$.

Conclusion : $s$ a pour rapport $\sqrt{2}$ et pour angle $\dfrac{\pi}{4}$.

**3. a)** On cherche une équation cartésienne de $\Gamma$ en séparant partie réelle et partie imaginaire de $Q(z)$. On pose $z = x + iy$ avec $x$ et $y$ réels.

On calcule chaque terme :
- $z^2 = (x + iy)^2 = x^2 - y^2 + 2ixy$ ;
- $(5 - i)z = (5 - i)(x + iy) = 5x + 5iy - ix + y = (5x + y) + i(5y - x)$.

Donc
$$Q(z) = \left(x^2 - y^2 - 5x - y + 8\right) + i\left(2xy - 5y + x - 1\right).$$

Un nombre complexe est imaginaire pur ou nul si et seulement si sa partie réelle est nulle. Une équation de $\Gamma$ est donc
$$\Gamma : x^2 - y^2 - 5x - y + 8 = 0.$$

Pour reconnaître la courbe, on met chaque variable sous forme canonique :
$$x^2 - 5x = \left(x - \dfrac{5}{2}\right)^2 - \dfrac{25}{4}, \qquad -y^2 - y = -\left(y + \dfrac{1}{2}\right)^2 + \dfrac{1}{4}.$$
L'équation devient $\left(x - \dfrac{5}{2}\right)^2 - \left(y + \dfrac{1}{2}\right)^2 - \dfrac{25}{4} + \dfrac{1}{4} + 8 = 0$, c'est-à-dire $\left(x - \dfrac{5}{2}\right)^2 - \left(y + \dfrac{1}{2}\right)^2 + 2 = 0$. Ainsi
$$\left(y + \dfrac{1}{2}\right)^2 - \left(x - \dfrac{5}{2}\right)^2 = 2, \qquad \text{c'est-à-dire}\qquad \dfrac{\left(y + \frac{1}{2}\right)^2}{2} - \dfrac{\left(x - \frac{5}{2}\right)^2}{2} = 1.$$

Dans le repère d'origine $\Omega\left(\dfrac{5}{2} ; -\dfrac{1}{2}\right)$, avec $X = x - \dfrac{5}{2}$ et $Y = y + \dfrac{1}{2}$, on reconnaît l'équation réduite $\dfrac{Y^2}{2} - \dfrac{X^2}{2} = 1$ d'une hyperbole.

Conclusion : $\Gamma$ a pour équation $x^2 - y^2 - 5x - y + 8 = 0$ ; c'est une hyperbole (équilatère, car $a = b = \sqrt{2}$) de centre $\Omega\left(\dfrac{5}{2} ; -\dfrac{1}{2}\right)$.

**b)** On lit les éléments de $\Gamma$ sur l'équation réduite $\dfrac{Y^2}{2} - \dfrac{X^2}{2} = 1$, où $a^2 = b^2 = 2$.

Sommets : le terme positif porte sur $Y$, donc l'axe focal est vertical : c'est la droite $x = \dfrac{5}{2}$. Les sommets vérifient $X = 0$ et $Y = \pm\sqrt{2}$, soit
$$S_1\left(\dfrac{5}{2} ; -\dfrac{1}{2} + \sqrt{2}\right) \quad \text{et} \quad S_2\left(\dfrac{5}{2} ; -\dfrac{1}{2} - \sqrt{2}\right).$$

Asymptotes : pour l'hyperbole $\dfrac{Y^2}{a^2} - \dfrac{X^2}{b^2} = 1$, ce sont les droites $Y = \pm\dfrac{a}{b}X$, ici $Y = \pm X$. En revenant à $x$ et $y$ : $y + \dfrac{1}{2} = \pm\left(x - \dfrac{5}{2}\right)$, c'est-à-dire
$$y = x - 3 \quad \text{et} \quad y = -x + 2.$$

Construction : on trace les deux asymptotes, qui se coupent en $\Omega$ et sont perpendiculaires (coefficients directeurs $1$ et $-1$), on place les sommets $S_1$ et $S_2$ sur la droite $x = \dfrac{5}{2}$, puis on dessine les deux branches qui passent par les sommets et se rapprochent des asymptotes.

Conclusion : $\Gamma$ a pour sommets $S_1\left(\dfrac{5}{2} ; -\dfrac{1}{2} + \sqrt{2}\right)$ et $S_2\left(\dfrac{5}{2} ; -\dfrac{1}{2} - \sqrt{2}\right)$, et pour asymptotes $y = x - 3$ et $y = -x + 2$.
