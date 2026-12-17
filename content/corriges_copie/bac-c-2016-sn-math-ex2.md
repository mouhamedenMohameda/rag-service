**1) a)** *Calcul de $P(2i)$.* On a $(2i)^2 = -4$ et $(2i)^3 = -8i$, donc

$$\begin{aligned}
P(2i) &= -8i - (4 + 8i)(-4) + (-14 + 24i)(2i) + 32 + 4i \\
&= -8i + 16 + 32i - 28i - 48 + 32 + 4i \\
&= (16 - 48 + 32) + (-8 + 32 - 28 + 4)\,i = 0.
\end{aligned}$$

Ainsi $2i$ est une racine de $P$, et $P(z)$ se factorise par $z - 2i$.

*Recherche de $a$ et $b$.* On développe :

$$(z - 2i)(z^2 + az + b) = z^3 + (a - 2i)z^2 + (b - 2ia)z - 2ib.$$

Par identification avec $P(z)$ :

$$\begin{cases} a - 2i = -4 - 8i \\ -2ib = 32 + 4i \end{cases} \iff \begin{cases} a = -4 - 6i \\ b = \dfrac{32 + 4i}{-2i} = -2 + 16i \end{cases}$$

On vérifie le coefficient de $z$ : $b - 2ia = -2 + 16i - 2i(-4 - 6i) = -2 + 16i + 8i - 12 = -14 + 24i$, ce qui est bien le coefficient de $P$.

Conclusion : $a = -4 - 6i$, $b = -2 + 16i$, et $P(z) = (z - 2i)\big(z^2 - (4 + 6i)z - 2 + 16i\big)$.

**b)** $P(z) = 0 \iff z = 2i$ ou $z^2 - (4 + 6i)z - 2 + 16i = 0$.

Pour l'équation du second degré, le discriminant vaut

$$\Delta = (4 + 6i)^2 - 4(-2 + 16i) = (16 + 48i - 36) + 8 - 64i = -12 - 16i.$$

On cherche une racine carrée $\delta = x + iy$ de $\Delta$ : $x^2 - y^2 = -12$, $2xy = -16$ et $x^2 + y^2 = |\Delta| = 20$. On obtient $x^2 = 4$, $y^2 = 16$, et $xy < 0$, d'où $\delta = 2 - 4i$ ; on vérifie que $(2 - 4i)^2 = 4 - 16i - 16 = -12 - 16i$.

Les deux racines sont

$$z = \dfrac{(4 + 6i) \pm (2 - 4i)}{2}, \quad \text{soit} \quad z = 3 + i \quad \text{ou} \quad z = 1 + 5i.$$

On range les solutions par module croissant :

$$|2i| = 2, \qquad |3 + i| = \sqrt{10}, \qquad |1 + 5i| = \sqrt{26}, \qquad \text{et} \quad 2 < \sqrt{10} < \sqrt{26}.$$

Conclusion : l'ensemble des solutions est $\{2i ;\ 3 + i ;\ 1 + 5i\}$, avec $z_1 = 2i$, $z_2 = 3 + i$ et $z_3 = 1 + 5i$.

**c)** La somme des coefficients vaut $5 - 7 + 4 = 2 \neq 0$, donc le barycentre $G$ existe, et son affixe est la moyenne pondérée des affixes :

$$z_G = \dfrac{5 \times 0 - 7 \times 2i + 4\,(1 + 5i)}{5 - 7 + 4} = \dfrac{-14i + 4 + 20i}{2} = \dfrac{4 + 6i}{2} = 2 + 3i.$$

Conclusion : $z_G = 2 + 3i$. On place $A(0 ; 2)$, $B(3 ; 1)$, $C(1 ; 5)$ et $G(2 ; 3)$.

**2) a)** On pose $z = x + iy$ avec $x$, $y$ réels. Alors $z^2 = x^2 - y^2 + 2ixy$ et

$$(4 + 6i)(x + iy) = (4x - 6y) + i\,(6x + 4y).$$

Donc la partie réelle de $Q(z)$ est

$$\operatorname{Re} Q(z) = x^2 - y^2 - (4x - 6y) - 2 = x^2 - y^2 - 4x + 6y - 2.$$

$Q(z)$ est imaginaire pur (ou nul) si et seulement si sa partie réelle est nulle. On complète les carrés : $x^2 - 4x = (x - 2)^2 - 4$ et $-y^2 + 6y = -(y - 3)^2 + 9$, donc

$$M \in \Gamma \iff (x - 2)^2 - (y - 3)^2 + 3 = 0 \iff (y - 3)^2 - (x - 2)^2 = 3,$$

soit

$$\Gamma : \frac{(y - 3)^2}{3} - \frac{(x - 2)^2}{3} = 1.$$

On reconnaît l'équation réduite d'une hyperbole dans le repère de centre $\Omega(2 ; 3)$. Or $\Omega$ a pour affixe $2 + 3i = z_G$.

Conclusion : $\Gamma$ est une hyperbole (équilatère, car les deux dénominateurs sont égaux) de centre $G$, d'axe focal la droite d'équation $x = 2$.

**b)** Dans l'équation $\dfrac{Y^2}{a^2} - \dfrac{X^2}{b^2} = 1$ avec $X = x - 2$ et $Y = y - 3$, on a $a = b = \sqrt{3}$ et $c = \sqrt{a^2 + b^2} = \sqrt{6}$.

- *Sommets* : sur l'axe focal, à la distance $a$ du centre : $S\left(2 ; 3 + \sqrt{3}\right)$ et $S'\left(2 ; 3 - \sqrt{3}\right)$.
- *Foyers* : à la distance $c$ du centre : $F\left(2 ; 3 + \sqrt{6}\right)$ et $F'\left(2 ; 3 - \sqrt{6}\right)$.
- *Excentricité* : $e = \dfrac{c}{a} = \dfrac{\sqrt{6}}{\sqrt{3}} = \sqrt{2}$.
- *Asymptotes* : $Y = \pm X$, soit $y - 3 = \pm\,(x - 2)$.

Pour la construction, on trace les asymptotes, on place les sommets puis les deux branches. On peut contrôler la figure : $B$ et $C$, d'affixes les racines de $Q$, appartiennent à $\Gamma$ puisque $Q$ s'y annule.

Conclusion : sommets $\left(2 ; 3 \pm \sqrt{3}\right)$ et excentricité $e = \sqrt{2}$.
