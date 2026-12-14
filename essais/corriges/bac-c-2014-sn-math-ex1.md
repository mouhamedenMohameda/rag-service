**1.** On calcule d'abord $P(2i)$, puis on factorise $P(z)$ pour résoudre l'équation.

Puissances : $(2i)^2 = -4$ et $(2i)^3 = -8i$. Donc
$$P(2i) = -8i + (1 - 2i)(-4) + (1 - 2i)(2i) - 2i = -8i - 4 + 8i + 2i + 4 - 2i = 0,$$
car $(1 - 2i)(2i) = 2i - 4i^2 = 2i + 4$.

Comme $2i$ est racine, on factorise : $P(z) = (z - 2i)(z^2 + az + b)$. En développant :
$$(z - 2i)(z^2 + az + b) = z^3 + (a - 2i)z^2 + (b - 2ia)z - 2ib.$$
Par identification avec $P(z)$ :
- coefficient de $z^2$ : $a - 2i = 1 - 2i$, donc $a = 1$ ;
- terme constant : $-2ib = -2i$, donc $b = 1$ ;
- coefficient de $z$ : on vérifie $b - 2ia = 1 - 2i$ ✓.

Ainsi $P(z) = (z - 2i)(z^2 + z + 1)$. Pour $z^2 + z + 1 = 0$, le discriminant vaut $\Delta = 1 - 4 = -3 = \left(i\sqrt{3}\right)^2$, d'où les solutions $z = \dfrac{-1 \pm i\sqrt{3}}{2}$.

On range les trois solutions par parties imaginaires décroissantes : $2 > \dfrac{\sqrt{3}}{2} > -\dfrac{\sqrt{3}}{2}$.

Conclusion : $P(2i) = 0$ et
$$z_0 = 2i, \qquad z_1 = -\dfrac{1}{2} + i\dfrac{\sqrt{3}}{2}, \qquad z_2 = -\dfrac{1}{2} - i\dfrac{\sqrt{3}}{2}.$$

**2. a)** Les points $B$ et $C$ ont pour affixes $z_1$ et $z_2$. Leurs coordonnées sont $B\left(-\dfrac{1}{2} ; \dfrac{\sqrt{3}}{2}\right)$ et $C\left(-\dfrac{1}{2} ; -\dfrac{\sqrt{3}}{2}\right)$. Ils ont la même abscisse $-\dfrac{1}{2}$ et sont distincts : la droite $(BC)$ est la droite verticale d'équation $x = -\dfrac{1}{2}$.

Conclusion : une équation cartésienne de $(BC)$ est $x = -\dfrac{1}{2}$, soit $2x + 1 = 0$.

**b)** Soit $M$ un point de $(BC)$ distinct de $B$ et $C$. Son affixe s'écrit $z = -\dfrac{1}{2} + iy$, avec $y$ réel et $y \neq \pm\dfrac{\sqrt{3}}{2}$.

On utilise la forme canonique proposée, $z^2 + z + 1 = \left(z + \dfrac{1}{2}\right)^2 + \dfrac{3}{4}$. Ici $z + \dfrac{1}{2} = iy$, donc
$$z^2 + z + 1 = (iy)^2 + \dfrac{3}{4} = \dfrac{3}{4} - y^2.$$

C'est un nombre réel. Il est non nul, car $\dfrac{3}{4} - y^2 = 0 \iff y = \pm\dfrac{\sqrt{3}}{2}$, valeurs exclues (ce sont $B$ et $C$). Donc $z'$ est défini et
$$z' = \dfrac{1}{\frac{3}{4} - y^2}$$
est l'inverse d'un réel non nul : c'est un réel.

Conclusion : si $M$ décrit $(BC)$ privée de $B$ et $C$, alors $z'$ est réel et $M'$ est situé sur l'axe des abscisses.

**3. a)** On suppose $|z| = 1$. Alors $z\bar{z} = |z|^2 = 1$, donc $z \neq 0$ et $\dfrac{1}{z} = \bar{z}$.

On factorise le dénominateur par $z$ :
$$z^2 + z + 1 = z\left(z + 1 + \dfrac{1}{z}\right) = z(1 + z + \bar{z}).$$

Donc
$$f(z) = \dfrac{1}{z(1 + z + \bar{z})} = \dfrac{1}{z} \times \dfrac{1}{1 + z + \bar{z}} = \dfrac{\bar{z}}{1 + z + \bar{z}}.$$

Conclusion : si $|z| = 1$, alors $f(z) = \dfrac{\bar{z}}{1 + z + \bar{z}}$.

**b)** On prend $z = e^{i\theta}$, qui vérifie $|z| = 1$, et on applique 3. a).

On a $\bar{z} = e^{-i\theta} = \cos\theta - i\sin\theta$ et $z + \bar{z} = 2\operatorname{Re}(z) = 2\cos\theta$. Donc
$$f(z) = \dfrac{\cos\theta - i\sin\theta}{1 + 2\cos\theta}.$$

Le dénominateur s'annule si et seulement si $\cos\theta = -\dfrac{1}{2}$, c'est-à-dire, sur $[-\pi ; \pi]$, $\theta = \pm\dfrac{2\pi}{3}$. Ces valeurs correspondent à $e^{\pm i2\pi/3} = z_1$ ou $z_2$, c'est-à-dire aux points $B$ et $C$, qui sont exclus.

Conclusion : pour $\theta \in [-\pi ; \pi] \setminus \left\{-\dfrac{2\pi}{3} ; \dfrac{2\pi}{3}\right\}$, $f(e^{i\theta}) = \dfrac{\cos\theta - i\sin\theta}{1 + 2\cos\theta}$.

**4. a)** Si $M$ décrit le cercle unité privé de $B$ et $C$, son affixe est $z = e^{i\theta}$ avec $\theta \neq \pm\dfrac{2\pi}{3}$. On écrit $z' = x + iy$ et on identifie parties réelle et imaginaire dans 3. b) :
$$x = \dfrac{\cos\theta}{1 + 2\cos\theta}, \qquad y = \dfrac{-\sin\theta}{1 + 2\cos\theta}.$$

On calcule chaque membre de l'équation de $\Gamma$. D'une part, avec $\cos^2\theta + \sin^2\theta = 1$ :
$$x^2 + y^2 = \dfrac{\cos^2\theta + \sin^2\theta}{(1 + 2\cos\theta)^2} = \dfrac{1}{(1 + 2\cos\theta)^2}.$$
D'autre part :
$$2x - 1 = \dfrac{2\cos\theta - (1 + 2\cos\theta)}{1 + 2\cos\theta} = \dfrac{-1}{1 + 2\cos\theta}, \quad \text{donc} \quad (2x - 1)^2 = \dfrac{1}{(1 + 2\cos\theta)^2}.$$

Les deux membres sont égaux.

Conclusion : $(2x - 1)^2 = x^2 + y^2$, donc $M'$ est situé sur la courbe $\Gamma : x^2 + y^2 = (2x - 1)^2$.

**b)** On développe l'équation de $\Gamma$, puis on la met sous forme réduite :
$$x^2 + y^2 = 4x^2 - 4x + 1 \iff 3x^2 - 4x + 1 - y^2 = 0.$$

Forme canonique en $x$ : $3x^2 - 4x = 3\left(x - \dfrac{2}{3}\right)^2 - \dfrac{4}{3}$. L'équation devient
$$3\left(x - \dfrac{2}{3}\right)^2 - y^2 = \dfrac{4}{3} - 1 = \dfrac{1}{3}.$$
On divise par $\dfrac{1}{3}$ :
$$\dfrac{\left(x - \frac{2}{3}\right)^2}{\frac{1}{9}} - \dfrac{y^2}{\frac{1}{3}} = 1.$$

C'est l'équation réduite d'une **hyperbole** de centre $\Omega\left(\dfrac{2}{3} ; 0\right)$, d'axe focal l'axe des abscisses, avec $a^2 = \dfrac{1}{9}$, soit $a = \dfrac{1}{3}$, et $b^2 = \dfrac{1}{3}$.

Sommets : ils sont sur l'axe focal, à la distance $a = \dfrac{1}{3}$ du centre : $S\left(\dfrac{1}{3} ; 0\right)$ et $S'(1 ; 0)$.

Excentricité : pour une hyperbole, $c^2 = a^2 + b^2 = \dfrac{1}{9} + \dfrac{1}{3} = \dfrac{4}{9}$, donc $c = \dfrac{2}{3}$, et
$$e = \dfrac{c}{a} = \dfrac{2/3}{1/3} = 2.$$

Éléments pour la construction : les foyers sont à la distance $c$ du centre, en $(0 ; 0)$ et $\left(\dfrac{4}{3} ; 0\right)$ ; les asymptotes ont pour équations $y = \pm\dfrac{b}{a}\left(x - \dfrac{2}{3}\right)$, avec $\dfrac{b}{a} = \dfrac{1/\sqrt{3}}{1/3} = \sqrt{3}$, soit $y = \pm\sqrt{3}\left(x - \dfrac{2}{3}\right)$.

*Construction* : placer le centre, les sommets $\left(\dfrac{1}{3} ; 0\right)$ et $(1 ; 0)$, tracer les asymptotes de pente $\pm\sqrt{3}$ passant par le centre, puis les deux branches, qui passent par les sommets et se rapprochent des asymptotes.

Conclusion : $\Gamma$ est une hyperbole de centre $\Omega\left(\dfrac{2}{3} ; 0\right)$, de sommets $\left(\dfrac{1}{3} ; 0\right)$ et $(1 ; 0)$, d'excentricité $e = 2$.
