Pour les calculs, on prend le repère orthonormé direct d'origine $A$, d'axe des abscisses $(AB)$ : $z_A = 0$, $z_B = a$, $z_C = a\,e^{i\frac{\pi}{3}} = a\left(\dfrac{1}{2} + i\dfrac{\sqrt 3}{2}\right)$, car $C$ est l'image de $B$ par la rotation de centre $A$ et d'angle $\dfrac{\pi}{3}$ (triangle équilatéral direct). On en déduit $z_O = \dfrac{z_A + z_B + z_C}{3} = a\left(\dfrac{1}{2} + i\dfrac{\sqrt 3}{6}\right)$, $z_I = a\left(\dfrac{3}{4} + i\dfrac{\sqrt 3}{4}\right)$, $z_J = a\left(\dfrac{1}{4} + i\dfrac{\sqrt 3}{4}\right)$, $z_K = \dfrac{a}{2}$.

**1. a)** On trace le triangle équilatéral $ABC$ avec $[AB]$ horizontal et $C$ au-dessus, les milieux $I$, $J$, $K$ des côtés, et le centre $O$, intersection des médianes $(AI)$, $(BJ)$, $(CK)$. On complétera la figure avec l'ellipse $\Gamma$ et ses sommets.

**b)** On utilise la propriété : si $BJ = CK$, avec $B \neq J$ et $\overrightarrow{BJ} \neq \overrightarrow{CK}$, il existe une unique rotation qui transforme $B$ en $C$ et $J$ en $K$.

$[BJ]$ et $[CK]$ sont deux médianes du triangle équilatéral, donc deux hauteurs : $BJ = CK = \dfrac{a\sqrt 3}{2}$. De plus $B \neq J$, et ces vecteurs ne sont pas égaux (ils ne sont pas parallèles). Il existe donc une unique rotation $r_1$ telle que $r_1(B) = C$ et $r_1(J) = K$.

Identification : la rotation de centre $O$ et d'angle $\dfrac{2\pi}{3}$ envoie $A$ sur $B$, $B$ sur $C$ et $C$ sur $A$, car $ABC$ est un triangle équilatéral direct de centre $O$. Une rotation conserve les milieux : elle envoie le milieu $J$ de $[CA]$ sur le milieu de $[AB]$, c'est-à-dire $K$. Elle vérifie donc les deux conditions ; par unicité, c'est $r_1$.

Conclusion : **$r_1$ est la rotation de centre $O$ et d'angle $\dfrac{2\pi}{3}$**.

**c)** On cherche une rotation naturelle qui envoie $B$ sur $C$ et $K$ sur $J$.

La rotation de centre $A$ et d'angle $\dfrac{\pi}{3}$ envoie $B$ sur $C$, puisque $AB = AC$ et $(\overrightarrow{AB}, \overrightarrow{AC}) = \dfrac{\pi}{3}$. Elle envoie donc le milieu $K$ de $[AB]$ sur le milieu $J$ de $[AC]$ (car $A$ est fixe).

Unicité : $BK = CJ = \dfrac{a}{2}$ et $\overrightarrow{BK} \neq \overrightarrow{CJ}$, donc une seule rotation envoie $B$ sur $C$ et $K$ sur $J$.

Conclusion : **$r_2$ est la rotation de centre $A$ et d'angle $\dfrac{\pi}{3}$**.

**2. a)** La composée de deux rotations est un déplacement dont l'angle est la somme des angles.

$f = r_1 \circ r_2$ a pour angle $\dfrac{2\pi}{3} + \dfrac{\pi}{3} = \pi$ : c'est une symétrie centrale. On cherche son centre, qui est son unique point fixe :
$$f(K) = r_1(r_2(K)) = r_1(J) = K.$$
Donc **$f$ est la symétrie centrale de centre $K$**.

De même, $g = r_2 \circ r_1$ a pour angle $\pi$, et
$$g(J) = r_2(r_1(J)) = r_2(K) = J.$$
Donc **$g$ est la symétrie centrale de centre $J$**.

Conclusion : $f = s_K$ et $g = s_J$.

**b)** On utilise la propriété : la composée de deux symétries centrales $s_J \circ s_K$ est la translation de vecteur $2\overrightarrow{KJ}$.

Donc $g \circ f = s_J \circ s_K = t_{2\overrightarrow{KJ}}$. Par le théorème des milieux dans le triangle $ABC$ ($K$ milieu de $[AB]$, $J$ milieu de $[AC]$), $\overrightarrow{KJ} = \dfrac{1}{2}\overrightarrow{BC}$, donc $2\overrightarrow{KJ} = \overrightarrow{BC}$.

Conclusion : donc $g \circ f = t_{\overrightarrow{BC}}$.

**3. a)** On utilise la propriété : si $B \neq C$ et $I \neq J$, il existe une unique similitude directe qui transforme $B$ en $I$ et $C$ en $J$. Les deux conditions sont vérifiées.

Rapport : c'est le quotient $\dfrac{IJ}{BC}$. Par le théorème des milieux, $IJ = \dfrac{AB}{2} = \dfrac{a}{2}$, donc le rapport vaut $\dfrac{IJ}{BC} = \dfrac{1}{2}$.

Angle : c'est une mesure de $(\overrightarrow{BC}, \overrightarrow{IJ})$. Toujours par le théorème des milieux, $\overrightarrow{IJ} = \dfrac{1}{2}\overrightarrow{BA}$, donc
$$(\overrightarrow{BC}, \overrightarrow{IJ}) = (\overrightarrow{BC}, \overrightarrow{BA}) = \dfrac{\pi}{3},$$
car le triangle est direct, donc $(\overrightarrow{BA}, \overrightarrow{BC}) = -\dfrac{\pi}{3}$.

Écriture complexe : le coefficient est $\dfrac{1}{2}e^{i\frac{\pi}{3}} = \dfrac{1 + i\sqrt 3}{4}$, et la condition $s(B) = I$ donne le terme constant $z_I - \dfrac{1 + i\sqrt 3}{4}a = \dfrac{a}{2}$.

**Réponse :** $s$ a pour rapport $\dfrac{1}{2}$ et pour angle $\dfrac{\pi}{3}$. Écriture complexe : $s(z) = \dfrac{1 + i\sqrt 3}{4}\,z + \dfrac{a}{2}$.

**b)** On utilise l'écriture complexe : $s(z_A) = \dfrac{1 + i\sqrt 3}{4} \times 0 + \dfrac{a}{2} = \dfrac{a}{2} = z_K$, donc **$s(A) = K$**.

Ainsi $s$ transforme le triangle $ABC$ en le triangle $KIJ$. Une similitude conserve les barycentres, donc elle envoie le centre de gravité $O$ de $ABC$ sur celui de $KIJ$. Or le triangle des milieux a le même centre de gravité : $\dfrac{z_K + z_I + z_J}{3} = \dfrac{z_A + z_B + z_C}{3} = z_O$.

Conclusion : $s(A) = K$ et **$s(O) = O$**, donc $O$ est le centre de $s$.

**c)** La composée de deux similitudes directes est une similitude directe : son rapport est le produit des rapports et son angle la somme des angles. La rotation $r_1$ est une similitude de rapport $1$.

$h = r_1 \circ s$ a donc pour rapport $1 \times \dfrac{1}{2} = \dfrac{1}{2}$ et pour angle $\dfrac{2\pi}{3} + \dfrac{\pi}{3} = \pi$. Elle fixe $O$, centre commun de $s$ et de $r_1$. Une similitude directe d'angle $\pi$ et de rapport $\dfrac{1}{2}$ est l'homothétie de rapport $-\dfrac{1}{2}$.

Conclusion : **$h$ est l'homothétie de centre $O$ et de rapport $-\dfrac{1}{2}$**.

**4. a)** Un point $M$ est sur l'ellipse de foyers $I$ et $J$ si et seulement si $MI + MJ$ est égal à une constante $2a'$. Comme $C \in \Gamma$, cette constante vaut
$$CI + CJ = \dfrac{a}{2} + \dfrac{a}{2} = a,$$
car $I$ et $J$ sont les milieux de $[CB]$ et $[CA]$.

Pour $K$ : par le théorème des milieux, $KI = \dfrac{AC}{2} = \dfrac{a}{2}$ et $KJ = \dfrac{BC}{2} = \dfrac{a}{2}$. Donc $KI + KJ = a$.

Conclusion : **$K \in \Gamma$**.

**b)** On calcule d'abord les éléments de $\Gamma$.
- Grand axe : $2a' = a$, donc $a' = \dfrac{a}{2}$.
- Distance focale : $IJ = \dfrac{a}{2} = 2c$, donc $c = \dfrac{a}{4}$.
- Petit axe : $b'^2 = a'^2 - c^2 = \dfrac{a^2}{4} - \dfrac{a^2}{16} = \dfrac{3a^2}{16}$, donc $b' = \dfrac{a\sqrt 3}{4}$.

Le centre $\Omega$ de l'ellipse est le milieu de $[IJ]$, et l'axe focal est la droite $(IJ)$, parallèle à $(AB)$.

- **Sommets secondaires :** ils sont sur la médiatrice de $[IJ]$, à la distance $b' = \dfrac{a\sqrt 3}{4}$ de $\Omega$. La médiatrice de $[IJ]$ est la droite $(CK)$, car $CI = CJ$ et $KI = KJ$. Les points $C$ et $K$ sont à la fois sur $\Gamma$ et sur cette médiatrice, avec $CK = \dfrac{a\sqrt 3}{2} = 2b'$ : **les sommets secondaires sont $C$ et $K$** ($\Omega$ est aussi le milieu de $[CK]$).
- **Sommets principaux :** ce sont les points $V$ et $V'$ de $(IJ)$ tels que $\Omega V = \Omega V' = a' = \dfrac{a}{2}$. On les construit avec le cercle de centre $\Omega$ et de rayon $CI = \dfrac{a}{2}$, qui coupe $(IJ)$ en $V\left(a ; \dfrac{a\sqrt 3}{4}\right)$ et $V'\left(0 ; \dfrac{a\sqrt 3}{4}\right)$.

Justification : un sommet secondaire $S$ vérifie $SI = SJ = a'$ ; ici $CI = a'$, donc le rayon $CI$ reporte bien la longueur $a'$ sur l'axe focal à partir du centre.

Conclusion : les sommets de $\Gamma$ sont $C$ et $K$ (sommets secondaires) et les points $V\left(a ; \dfrac{a\sqrt 3}{4}\right)$ et $V'\left(0 ; \dfrac{a\sqrt 3}{4}\right)$ de la droite $(IJ)$ (sommets principaux).
