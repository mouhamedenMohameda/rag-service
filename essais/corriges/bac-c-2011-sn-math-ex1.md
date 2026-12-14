**1.** *Calcul de $P(1)$.*

$$P(1) = 1 - (1 + 2\cos\theta) + (1 + 2\cos\theta) - 1 = 0.$$

*Factorisation.* Comme $P(1) = 0$, on cherche $a$ et $b$ tels que

$$P(z) = (z - 1)(z^2 + az + b) = z^3 + (a - 1)z^2 + (b - a)z - b.$$

Par identification :

- terme constant : $-b = -1$, donc $b = 1$ ;
- coefficient de $z^2$ : $a - 1 = -(1 + 2\cos\theta)$, donc $a = -2\cos\theta$ ;
- vérification sur le coefficient de $z$ : $b - a = 1 + 2\cos\theta$ ✓.

$$P(z) = (z - 1)\left(z^2 - 2\cos\theta\,z + 1\right).$$

*Équation du second degré.* Pour $z^2 - 2\cos\theta\,z + 1 = 0$ :

$$\Delta = 4\cos^2\theta - 4 = -4\sin^2\theta = (2i\sin\theta)^2,$$

$$z = \dfrac{2\cos\theta \pm 2i\sin\theta}{2} = \cos\theta \pm i\sin\theta.$$

La solution réelle est $z_0 = 1$, et la condition « $\operatorname{Im} z_1 \geq 0$ si $\sin\theta \geq 0$ » impose le signe $+$ pour $z_1$.

Conclusion :

$$z_0 = 1, \qquad z_1 = e^{i\theta} = \cos\theta + i\sin\theta, \qquad z_2 = e^{-i\theta} = \cos\theta - i\sin\theta.$$

**2.** On a $|z_1| = |e^{i\theta}| = 1$ et $|z_2| = |e^{-i\theta}| = 1$ : $M_1$ et $M_2$ sont sur le cercle de centre $O$ et de rayon $1$. Réciproquement, tout point de ce cercle a une affixe de la forme $e^{i\varphi}$ avec $\varphi \in [0 ; 2\pi[$ ; c'est $M_1$ pour $\theta = \varphi$. Donc, quand $\theta$ décrit $[0 ; 2\pi[$, $M_1$ (et aussi $M_2$) parcourt tout le cercle.

Conclusion : **$\Gamma_1$ est le cercle trigonométrique** (de centre $O$ et de rayon $1$).

**3. a)** La somme des coefficients vaut $1 + 1 - 3 = -1 \neq 0$, donc le barycentre existe et

$$z_G = \dfrac{z_0 + z_1 - 3z_2}{-1} = -1 - e^{i\theta} + 3e^{-i\theta}.$$

En passant à la forme algébrique :

$$z_G = -1 - \cos\theta - i\sin\theta + 3\cos\theta - 3i\sin\theta = -1 + 2\cos\theta - 4i\sin\theta.$$

Les coordonnées de $G$ sont $x = -1 + 2\cos\theta$ et $y = -4\sin\theta$, donc $\cos\theta = \dfrac{x + 1}{2}$ et $\sin\theta = -\dfrac{y}{4}$. Avec $\cos^2\theta + \sin^2\theta = 1$ :

$$\left(\dfrac{x + 1}{2}\right)^2 + \left(\dfrac{y}{4}\right)^2 = 1, \quad \text{soit} \quad \dfrac{(x + 1)^2}{4} + \dfrac{y^2}{16} = 1.$$

Réciproquement, tout point vérifiant cette équation correspond à un $\theta \in [0 ; 2\pi[$ (même argument qu'en 2.).

Conclusion : le lieu $\Gamma$ est l'**ellipse** d'équation $\dfrac{(x + 1)^2}{4} + \dfrac{y^2}{16} = 1$.

**b)** L'équation est de la forme $\dfrac{(x - x_\Omega)^2}{b^2} + \dfrac{y^2}{a^2} = 1$ avec $a = 4 > b = 2$ : le grand axe est vertical.

- centre : $\Omega(-1 ; 0)$ ;
- sommets du grand axe : $(-1 ; 4)$ et $(-1 ; -4)$ ; sommets du petit axe : $(1 ; 0)$ et $(-3 ; 0)$ ;
- $c = \sqrt{a^2 - b^2} = \sqrt{16 - 4} = 2\sqrt{3}$, foyers $(-1 ; \pm 2\sqrt{3})$.

Conclusion : centre $\Omega(-1 ; 0)$, sommets $(1 ; 0)$, $(-3 ; 0)$, $(-1 ; 4)$, $(-1 ; -4)$, excentricité $e = \dfrac{c}{a} = \dfrac{2\sqrt{3}}{4} = \dfrac{\sqrt{3}}{2}$.

**4. a)** Pour $\theta = \dfrac{\pi}{2}$ : $\cos\theta = 0$ et $\sin\theta = 1$, donc

$$z_0 = 1, \quad z_1 = i, \quad z_2 = -i, \quad z_G = -1 + 0 - 4i = -1 - 4i.$$

Les points sont $M_0(1 ; 0)$, $M_1(0 ; 1)$, $M_2(0 ; -1)$ et $G(-1 ; -4)$.

Conclusion : **$G$ est un sommet de l'ellipse $\Gamma$** (une extrémité du grand axe).

**b)** *Réduction.* On introduit $G$ dans chaque distance : $\overrightarrow{MM_k} = \overrightarrow{MG} + \overrightarrow{GM_k}$. En développant les carrés scalaires et en pondérant par $1$, $1$, $-3$ :

$$MM_0^2 + MM_1^2 - 3MM_2^2 = -MG^2 + 2\,\overrightarrow{MG} \cdot \left(\overrightarrow{GM_0} + \overrightarrow{GM_1} - 3\overrightarrow{GM_2}\right) + GM_0^2 + GM_1^2 - 3GM_2^2.$$

Par définition du barycentre, $\overrightarrow{GM_0} + \overrightarrow{GM_1} - 3\overrightarrow{GM_2} = \vec{0}$.

*Calcul de la constante.* Avec $G(-1 ; -4)$ :

$$GM_0^2 = 2^2 + 4^2 = 20, \quad GM_1^2 = 1^2 + 5^2 = 26, \quad GM_2^2 = 1^2 + 3^2 = 10,$$

$$GM_0^2 + GM_1^2 - 3GM_2^2 = 20 + 26 - 30 = 16.$$

*Résolution.* L'équation devient $-MG^2 + 16 = 6$, soit $MG^2 = 10$, c'est-à-dire $MG = \sqrt{10}$.

Conclusion : **$\Gamma'$ est le cercle de centre $G(-1 ; -4)$ et de rayon $\sqrt{10}$**.
