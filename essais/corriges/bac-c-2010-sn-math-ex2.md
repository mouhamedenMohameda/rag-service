**1. a)** *$z_0 = i$ est solution.* On calcule $P(i)$ en utilisant $i^2 = -1$ et $i^3 = -i$ :

$$P(i) = -i - (6\cos\theta + i)(-1) + \left(4 + 5\cos^2\theta + 6i\cos\theta\right)i - \left(4 + 5\cos^2\theta\right)i.$$

En développant :

$$P(i) = -i + 6\cos\theta + i + \left(4 + 5\cos^2\theta\right)i - 6\cos\theta - \left(4 + 5\cos^2\theta\right)i = 0.$$

Donc $z_0 = i$ est solution de $P(z) = 0$.

*Factorisation.* On développe :

$$(z - i)(z^2 + az + b) = z^3 + (a - i)z^2 + (b - ia)z - ib.$$

Par identification des coefficients avec $P(z)$ :

- coefficient de $z^2$ : $a - i = -(6\cos\theta + i)$, donc $a = -6\cos\theta$ ;
- terme constant : $-ib = -\left(4 + 5\cos^2\theta\right)i$, donc $b = 4 + 5\cos^2\theta$ ;
- vérification sur le coefficient de $z$ : $b - ia = 4 + 5\cos^2\theta + 6i\cos\theta$ ✓.

Conclusion :

$$P(z) = (z - i)\left(z^2 - 6\cos\theta\,z + 4 + 5\cos^2\theta\right).$$

**b)** Les deux autres solutions sont celles de $z^2 - 6\cos\theta\,z + 4 + 5\cos^2\theta = 0$. Son discriminant est

$$\Delta = 36\cos^2\theta - 4\left(4 + 5\cos^2\theta\right) = 16\cos^2\theta - 16 = -16\sin^2\theta = (4i\sin\theta)^2.$$

Les solutions sont donc

$$z = \dfrac{6\cos\theta \pm 4i\sin\theta}{2} = 3\cos\theta \pm 2i\sin\theta.$$

Pour que $\operatorname{Im} z_1 \geq 0$ quand $\sin\theta \geq 0$, on choisit le signe $+$ pour $z_1$.

Conclusion : $z_1 = 3\cos\theta + 2i\sin\theta$ et $z_2 = 3\cos\theta - 2i\sin\theta$.

**2. a)** Le centre de gravité d'un triangle a pour affixe la moyenne des affixes des sommets :

$$z_G = \dfrac{z_0 + z_1 + z_2}{3} = \dfrac{i + 3\cos\theta + 2i\sin\theta + 3\cos\theta - 2i\sin\theta}{3} = \dfrac{6\cos\theta + i}{3}.$$

Conclusion : $z_G = 2\cos\theta + \dfrac{1}{3}i$.

**b)** Le point $G$ a pour coordonnées $\left(2\cos\theta ; \dfrac{1}{3}\right)$.

- Son ordonnée est constante : $G$ est sur la droite d'équation $y = \dfrac{1}{3}$.
- Quand $\theta$ décrit $[0 ; 2\pi]$, $\cos\theta$ prend toutes les valeurs de $[-1 ; 1]$, donc l'abscisse $2\cos\theta$ décrit exactement $[-2 ; 2]$.

Conclusion : **$\Gamma$ est le segment** d'extrémités $\left(-2 ; \dfrac{1}{3}\right)$ et $\left(2 ; \dfrac{1}{3}\right)$, porté par la droite $y = \dfrac{1}{3}$.

**3. a)** Les points $M_1$ et $M_2$ ont pour coordonnées $x = 3\cos\theta$ et $y = \pm 2\sin\theta$. Donc $\cos\theta = \dfrac{x}{3}$ et $\sin\theta = \pm\dfrac{y}{2}$, et comme $\cos^2\theta + \sin^2\theta = 1$ :

$$\dfrac{x^2}{9} + \dfrac{y^2}{4} = 1.$$

*Réciproque.* Si $\dfrac{x^2}{9} + \dfrac{y^2}{4} = 1$, le point $\left(\dfrac{x}{3} ; \dfrac{y}{2}\right)$ est sur le cercle trigonométrique ; il existe donc $\theta \in [0 ; 2\pi]$ avec $\dfrac{x}{3} = \cos\theta$ et $\dfrac{y}{2} = \sin\theta$, et le point $(x ; y)$ est $M_1$ ou $M_2$ pour ce $\theta$.

Conclusion : **$\Gamma'$ est l'ellipse d'équation $\dfrac{x^2}{9} + \dfrac{y^2}{4} = 1$.**

**b)** L'équation est de la forme réduite $\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = 1$ avec $a = 3 > b = 2$ :

- centre : $O$ ;
- grand axe porté par $(Ox)$, sommets $(\pm 3 ; 0)$ ; petit axe porté par $(Oy)$, sommets $(0 ; \pm 2)$ ;
- $c = \sqrt{a^2 - b^2} = \sqrt{9 - 4} = \sqrt{5}$, foyers $(\pm\sqrt{5} ; 0)$.

L'excentricité est $e = \dfrac{c}{a}$.

Conclusion : centre $O$, sommets $(\pm 3 ; 0)$ et $(0 ; \pm 2)$, excentricité $e = \dfrac{\sqrt{5}}{3}$. On construit l'ellipse à partir de ses quatre sommets, dans le même repère que $\Gamma$.
