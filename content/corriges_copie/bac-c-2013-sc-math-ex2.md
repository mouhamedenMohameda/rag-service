**1. a)** *Calcul de $P(2)$* :

$$P(2) = 8 - (4 + 6i) \times 4 + 2(-5 + 18i) + 18 - 12i = 8 - 16 - 24i - 10 + 36i + 18 - 12i.$$

Parties réelles : $8 - 16 - 10 + 18 = 0$ ; parties imaginaires : $-24i + 36i - 12i = 0$. Donc $P(2) = 0$.

*Calcul de $P(3i)$.* On a $(3i)^2 = -9$ et $(3i)^3 = -27i$ :

$$P(3i) = -27i + 9(4 + 6i) + 3i(-5 + 18i) + 18 - 12i = -27i + 36 + 54i - 15i - 54 + 18 - 12i.$$

Parties réelles : $36 - 54 + 18 = 0$ ; parties imaginaires : $-27i + 54i - 15i - 12i = 0$.

Conclusion : $P(2) = 0$ et $P(3i) = 0$.

**b)** $2$ et $3i$ sont racines de $P$, donc $P(z) = (z - 2)(z - 3i)(z - z_0)$. En développant, le coefficient de $z^2$ est l'opposé de la somme des racines :

$$2 + 3i + z_0 = 4 + 6i \iff z_0 = 2 + 3i.$$

*Vérification* avec le terme constant, égal à l'opposé du produit des racines : $2 \times 3i \times (2 + 3i) = 6i(2 + 3i) = -18 + 12i = -(18 - 12i)$ ✓.

*Classement.* Les modules valent $|2| = 2$, $|3i| = 3$ et $|2 + 3i| = \sqrt{13}$, avec $2 < 3 < \sqrt{13}$.

Conclusion :

$$z_1 = 2, \qquad z_2 = 3i, \qquad z_3 = 2 + 3i.$$

**2.** Les points sont $A(2)$, $B(3i)$, $C(2 + 3i)$, soit $A(2 ; 0)$, $B(0 ; 3)$, $C(2 ; 3)$.

**a)** La somme des coefficients vaut $1 - 3 + 4 = 2 \neq 0$, donc le barycentre existe et

$$z_G = \dfrac{z_A - 3z_B + 4z_C}{2} = \dfrac{2 - 9i + 8 + 12i}{2} = \dfrac{10 + 3i}{2} = 5 + \dfrac{3}{2}i.$$

Conclusion : $z_G = 5 + \dfrac{3}{2}i$.

**b)** *Réduction de $\varphi_1$.* La somme des coefficients vaut $2 \neq 0$ et $G$ est le barycentre associé. En écrivant $\overrightarrow{MP} = \overrightarrow{MG} + \overrightarrow{GP}$ pour chaque point $P$, les doubles produits s'annulent (car $\overrightarrow{GA} - 3\overrightarrow{GB} + 4\overrightarrow{GC} = \vec{0}$) et

$$\varphi_1(M) = 2MG^2 + \varphi_1(G).$$

Avec $G\left(5 ; \dfrac{3}{2}\right)$ :

$$GA^2 = 9 + \dfrac{9}{4} = \dfrac{45}{4}, \quad GB^2 = 25 + \dfrac{9}{4} = \dfrac{109}{4}, \quad GC^2 = 9 + \dfrac{9}{4} = \dfrac{45}{4}.$$

$$\varphi_1(G) = \dfrac{45}{4} - \dfrac{327}{4} + \dfrac{180}{4} = -\dfrac{102}{4} = -\dfrac{51}{2}.$$

$$\varphi_1(M) = 2MG^2 - \dfrac{51}{2}.$$

*Réduction de $\varphi_2$.* La somme des coefficients est nulle ($4 - 2 - 2 = 0$) : les termes en $x^2$ et $y^2$ s'éliminent et $\varphi_2$ est une expression du premier degré en $x$ et $y$. Avec $M(x ; y)$ :

$$\varphi_2(M) = 4\left[(x - 2)^2 + y^2\right] - 2\left[x^2 + (y - 3)^2\right] - 2\left[(x - 2)^2 + (y - 3)^2\right].$$

En développant : $2(x - 2)^2 - 2x^2 = -8x + 8$ et $4y^2 - 4(y - 3)^2 = 24y - 36$, donc

$$\varphi_2(M) = -8x + 24y - 28.$$

**c)** *Ensemble $\Gamma_1$.*

$$\varphi_1(M) = -3 \iff 2MG^2 = \dfrac{51}{2} - 3 = \dfrac{45}{2} \iff MG^2 = \dfrac{45}{4} \iff MG = \dfrac{3\sqrt{5}}{2}.$$

*Ensemble $\Gamma_2$.*

$$\varphi_2(M) = 44 \iff -8x + 24y = 72 \iff x - 3y + 9 = 0.$$

Conclusion : **$\Gamma_1$ est le cercle de centre $G\left(5 ; \dfrac{3}{2}\right)$ et de rayon $\dfrac{3\sqrt{5}}{2}$** (il passe par $A$ et $C$, car $GA^2 = GC^2 = \dfrac{45}{4}$) ; **$\Gamma_2$ est la droite d'équation $x - 3y + 9 = 0$**, qui passe par $B(0 ; 3)$ car $0 - 9 + 9 = 0$.
