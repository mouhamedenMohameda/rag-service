**1. a)** On calcule le discriminant de $E_\theta$ :

$$\Delta = 36\cos^2\theta - 4\left(4 + 5\cos^2\theta\right) = 16\cos^2\theta - 16 = -16\sin^2\theta = (4i\sin\theta)^2.$$

Les solutions sont donc

$$z = \dfrac{6\cos\theta \pm 4i\sin\theta}{2} = 3\cos\theta \pm 2i\sin\theta.$$

Pour $\theta \in [0 ; \pi[$, $\sin\theta \geq 0$ : la solution avec le signe $+$ vérifie donc $\operatorname{Im}(z_1) \geq 0$.

Conclusion :

$$z_1 = 3\cos\theta + 2i\sin\theta, \qquad z_2 = 3\cos\theta - 2i\sin\theta.$$

**b)** *Solution double.* $E_\theta$ a une solution double si et seulement si $\Delta = 0$, c'est-à-dire $\sin\theta = 0$, soit $\theta = 0$ ou $\theta = \pi$ dans $[0 ; 2\pi[$.

- pour $\theta = 0$ : $z_1 = z_2 = 3$ ;
- pour $\theta = \pi$ : $z_1 = z_2 = -3$.

La condition $\operatorname{Re}(z_1) \geq 0$ retient $\theta = 0$ : $z_1 = z_2 = 3$ et $A_1 = A_2 = A(3)$.

*Deux solutions imaginaires pures.* Il faut $\operatorname{Re} z = 3\cos\theta = 0$, soit $\theta = \dfrac{\pi}{2}$ ou $\theta = \dfrac{3\pi}{2}$. Alors $\sin\theta = \pm 1$ et les solutions sont $2i$ et $-2i$. Avec $\operatorname{Im}(z_1) \geq 0$ :

Conclusion : $A_1(3)$ (pour $\theta = 0$) ; $B_1(2i)$ et $B_2(-2i)$ (pour $\theta = \dfrac{\pi}{2}$ ou $\dfrac{3\pi}{2}$).

**2. a)** Les points $M_1$ et $M_2$ ont pour coordonnées $x = 3\cos\theta$ et $y = \pm 2\sin\theta$. Donc $\cos\theta = \dfrac{x}{3}$ et $\sin^2\theta = \dfrac{y^2}{4}$, et avec $\cos^2\theta + \sin^2\theta = 1$ :

$$\dfrac{x^2}{9} + \dfrac{y^2}{4} = 1.$$

*Réciproque.* Si $\dfrac{x^2}{9} + \dfrac{y^2}{4} = 1$, le point $\left(\dfrac{x}{3} ; \dfrac{y}{2}\right)$ est sur le cercle trigonométrique : il existe $\theta \in [0 ; 2\pi[$ tel que $\dfrac{x}{3} = \cos\theta$ et $\dfrac{y}{2} = \sin\theta$, et le point $(x ; y)$ est $M_1$ ou $M_2$ pour ce $\theta$.

Conclusion : $\Gamma : \dfrac{x^2}{9} + \dfrac{y^2}{4} = 1$.

**b)** L'équation est la forme réduite $\dfrac{x^2}{a^2} + \dfrac{y^2}{b^2} = 1$ avec $a = 3 > b = 2$ :

- centre $O$, grand axe porté par $(Ox)$ ;
- sommets $(\pm 3 ; 0)$ et $(0 ; \pm 2)$ ;
- $c = \sqrt{a^2 - b^2} = \sqrt{9 - 4} = \sqrt{5}$, foyers $F(\sqrt{5} ; 0)$ et $F'(-\sqrt{5} ; 0)$ ;
- excentricité $e = \dfrac{c}{a} = \dfrac{\sqrt{5}}{3}$.

Conclusion : $\Gamma$ est une **ellipse** de centre $O$, de demi-axes $3$ et $2$, d'excentricité $\dfrac{\sqrt{5}}{3}$ ; on la construit à partir de ses quatre sommets.

**3. a)** La somme des coefficients vaut $-4 + 2 + 3 = 1 \neq 0$, donc le barycentre existe et

$$z' = \dfrac{-4z_{A_1} + 2z_{B_1} + 3z}{1} = -4 \times 3 + 2 \times 2i + 3z = 3z - 12 + 4i.$$

Une application d'écriture $z' = kz + b$ avec $k$ réel, $k \neq 0$ et $k \neq 1$, est une homothétie de rapport $k$. Son centre $\omega$ est le point fixe :

$$\omega = 3\omega - 12 + 4i \iff 2\omega = 12 - 4i \iff \omega = 6 - 2i.$$

Conclusion : $z' = 3z - 12 + 4i$ ; $f$ est l'**homothétie de centre $\Omega(6 - 2i)$ et de rapport $3$**.

**b)** Une homothétie de rapport $3$ transforme une ellipse en une ellipse : le centre a pour image le centre, et les longueurs sont multipliées par $3$.

- centre : $f(O)$, d'affixe $3 \times 0 - 12 + 4i = -12 + 4i$ ;
- demi-axes : $3 \times 3 = 9$ (horizontal) et $3 \times 2 = 6$ (vertical).

Conclusion :

$$\Gamma' : \dfrac{(x + 12)^2}{81} + \dfrac{(y - 4)^2}{36} = 1.$$

Centre $\Omega'(-12 ; 4)$ ; sommets $(-3 ; 4)$, $(-21 ; 4)$, $(-12 ; 10)$, $(-12 ; -2)$ ; $c' = \sqrt{81 - 36} = 3\sqrt{5}$, foyers $\left(-12 \pm 3\sqrt{5} ; 4\right)$ ; excentricité $\dfrac{3\sqrt{5}}{9} = \dfrac{\sqrt{5}}{3}$ (inchangée, car une homothétie conserve les rapports de longueurs).
