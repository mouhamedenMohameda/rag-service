**1) a)** Plutôt que de calculer le discriminant, on utilise les relations entre coefficients et racines : pour $Az^2 + Bz + C = 0$, deux nombres sont les racines si et seulement si leur somme vaut $-\dfrac{B}{A}$ et leur produit $\dfrac{C}{A}$. Ici $A = 1 + i$, $B = -2(a + 1)$ et $C = -(-1 + i)(a^2 + 1)$.

On vérifie que $z' = a - i$ et $z'' = 1 - ia$ conviennent :

somme $z' + z'' = (a + 1) - i(a + 1) = (a+1)(1 - i) = \dfrac{2(a+1)}{1+i}$ (car $(1 - i)(1 + i) = 2$) ;

produit $z'z'' = (a - i)(1 - ia) = a - ia^2 - i - a = -i(a^2 + 1) = \dfrac{(1 - i)(a^2+1)}{1+i}$ (car $\dfrac{1 - i}{1 + i} = -i$).

Conclusion : ce sont bien la somme $\dfrac{2(a+1)}{1+i}$ et le produit $\dfrac{-(-1+i)(a^2+1)}{1+i}$ des racines. $S = \{\,a - i \ ;\ 1 - ia\,\}$.

**b)** On reconnaît chaque écriture.

Pour $f$ : l'écriture $z' = -iz + 1$ est de la forme $z' = e^{i\theta}z + b$ avec $|{-i}| = 1$ et $-i \neq 1$ : c'est une rotation, dont l'angle est un argument de $-i$ et dont le centre est le point fixe.

Pour $g$ : l'écriture $z'' = z + b$ est celle d'une translation de vecteur d'affixe $b$.

Conclusion : $f : z' = -iz + 1$ avec $-i = e^{-i\pi/2}$ : **rotation d'angle $-\dfrac{\pi}{2}$**, de centre $\omega$ tel que $\omega = 1 - i\omega$, soit $\omega = \dfrac{1}{1+i} = \dfrac{1 - i}{2}$. $g : z'' = z - i$ : **translation de vecteur $-\vec{v}$** (affixe $-i$).

**2) a)** On compare les vecteurs issus de $I$ par leurs affixes :
- $z_1 - z_0 = 1 - ia - 1 + i = i(1 - a)$ ;
- $z_2 - z_0 = a - i - 1 + i = a - 1$.

Or $i \times i(1 - a) = -(1 - a) = a - 1$, donc $z_2 - z_0 = i(z_1 - z_0)$. Le quotient $\dfrac{z_2 - z_0}{z_1 - z_0} = i$ a pour module $1$ et pour argument $\dfrac{\pi}{2}$ ; ce quotient est défini car $a \neq 1$ pour $\alpha \in \,]0;2\pi[$.

Conclusion : $IM_2 = IM_1$ et $(\overrightarrow{IM_1}, \overrightarrow{IM_2}) = \dfrac{\pi}{2}$ : $IM_1M_2$ est rectangle isocèle direct en $I$.

**b)** On relie $M_1$ et $M_2$ au point $N$ d'affixe $a = e^{i\alpha}$, à l'aide des transformations de 1) b). Pour $\alpha \in \,]0;\pi[$, $N$ décrit le demi-cercle unité supérieur (privé de $\pm 1$).

$M_1 = f(N)$, car $f(a) = 1 - ia = z_1$. On écrit $-i = e^{-i\pi/2}$ : $z_1 = 1 + e^{i(\alpha - \pi/2)}$ avec $\alpha - \dfrac{\pi}{2} \in \left]-\dfrac{\pi}{2};\dfrac{\pi}{2}\right[$. Le point $M_1$ est donc à distance $1$ de $(1;0)$, et son abscisse $1 + \cos\left(\alpha - \dfrac{\pi}{2}\right)$ est strictement supérieure à $1$.

$M_2 = g(N)$, car $g(a) = a - i = z_2$ : on translate le demi-cercle de $-\vec v$. Son ordonnée $\sin\alpha - 1$ est strictement supérieure à $-1$.

Conclusion : $M_1$ décrit le **demi-cercle de centre $(1;0)$ et de rayon $1$ situé dans le demi-plan $x > 1$** (extrémités exclues). $M_2$ décrit le **demi-cercle de centre $(0;-1)$ et de rayon $1$ situé dans le demi-plan $y > -1$** (extrémités exclues).

**c)** On utilise la factorisation par l'angle moitié : $e^{ip} + e^{iq} = e^{i\frac{p + q}{2}}\left(e^{i\frac{p - q}{2}} + e^{-i\frac{p - q}{2}}\right) = 2\cos\left(\dfrac{p - q}{2}\right)e^{i\frac{p + q}{2}}$.

Pour $z_1 = e^{i0} + e^{i(\alpha - \pi/2)}$ et pour $z_2 = e^{i\alpha} + e^{-i\pi/2}$, la demi-somme des angles vaut $\dfrac{\alpha}{2} - \dfrac{\pi}{4}$ dans les deux cas :

$z_1 = 1 + e^{i(\alpha - \pi/2)} = 2\cos\left(\dfrac{\alpha}{2} - \dfrac{\pi}{4}\right) e^{i\left(\frac{\alpha}{2} - \frac{\pi}{4}\right)}$ ;

$z_2 = e^{i\alpha} + e^{-i\pi/2} = 2\cos\left(\dfrac{\alpha}{2} + \dfrac{\pi}{4}\right) e^{i\left(\frac{\alpha}{2} - \frac{\pi}{4}\right)}$.

Une écriture $re^{i\theta}$ est une forme exponentielle seulement si $r > 0$ : il faut vérifier le signe des cosinus.

Conclusion : pour $\alpha \in \left]0;\frac{\pi}{2}\right[$, $\frac{\alpha}{2} - \frac{\pi}{4} \in \left]-\frac{\pi}{4};0\right[$ et $\frac{\alpha}{2} + \frac{\pi}{4} \in \left]\frac{\pi}{4};\frac{\pi}{2}\right[$ : les deux cosinus sont strictement positifs, ce sont donc les formes exponentielles (modules $2\cos(\cdot)$, argument $\frac{\alpha}{2} - \frac{\pi}{4}$).

**3) a)** L'isobarycentre a pour affixe la moyenne des trois affixes. On additionne, en remplaçant $a$ par $\cos\alpha + i\sin\alpha$ ; les termes $-ia$ et $ia$ s'éliminent :
$$z_1 + z_2 + z_3 = 1 - ia + a - i + i\sin\alpha + ia = 1 + \cos\alpha + i(2\sin\alpha - 1).$$
En divisant par $3$, on obtient la formule de $z_G$.

On élimine le paramètre $\alpha$. Avec $x = \dfrac{1 + \cos\alpha}{3}$ et $y = \dfrac{-1 + 2\sin\alpha}{3}$ : $\cos\alpha = 3x - 1$, $\sin\alpha = \dfrac{3y + 1}{2}$. Comme $\cos^2\alpha + \sin^2\alpha = 1$ :
$$(3x - 1)^2 + \dfrac{(3y + 1)^2}{4} = 1 \iff 9\left(x - \dfrac{1}{3}\right)^2 + \dfrac{9}{4}\left(y + \dfrac{1}{3}\right)^2 = 1.$$

Conclusion : $G$ appartient à l'ellipse
$$\Gamma : \frac{\left(x - \frac{1}{3}\right)^2}{\frac{1}{9}} + \frac{\left(y + \frac{1}{3}\right)^2}{\frac{4}{9}} = 1.$$
(Pour $\alpha \in \,]0;\pi[$, $\sin\alpha > 0$ : $G$ décrit la partie de $\Gamma$ où $y > -\frac{1}{3}$.)

**b)** On lit les éléments sur l'équation réduite. Le plus grand dénominateur, $\dfrac{4}{9}$, est sous le terme en $y$ : le grand axe est vertical. Les demi-axes sont les racines des dénominateurs, et $c^2 = a^2 - b^2$ ; l'excentricité est $\dfrac{c}{a}$.

Conclusion : centre $\Omega\left(\frac{1}{3};-\frac{1}{3}\right)$, grand axe vertical : $a = \dfrac{2}{3}$, $b = \dfrac{1}{3}$, $c = \sqrt{a^2 - b^2} = \dfrac{\sqrt{3}}{3}$. Sommets : $\left(\frac{1}{3};\frac{1}{3}\right)$, $\left(\frac{1}{3};-1\right)$, $\left(0;-\frac{1}{3}\right)$, $\left(\frac{2}{3};-\frac{1}{3}\right)$. Excentricité $e = \dfrac{c}{a} = \dfrac{\sqrt{3}}{2}$. On trace l'ellipse à partir de son centre et de ses quatre sommets.
