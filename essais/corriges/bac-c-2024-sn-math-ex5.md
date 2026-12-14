On prend $AB$ comme unité, repère orthonormé direct d'origine $A$ dont l'axe des abscisses est $(AI)$ : $z_A = 0$, $z_B = e^{-i\frac{\pi}{3}}$, $z_C = e^{i\frac{\pi}{3}} = \dfrac{1}{2} + i\dfrac{\sqrt{3}}{2}$, $z_I = \dfrac{1}{2}$, $z_D = 1$. $ABDC$ est un losange et les triangles $ACD$ et $ABD$ sont équilatéraux de côté $1$.

$z_J = \dfrac{3}{4} + i\dfrac{\sqrt{3}}{4}$, $z_K = \dfrac{1}{4} + i\dfrac{\sqrt{3}}{4}$, $z_L = \dfrac{7}{8} + i\dfrac{\sqrt{3}}{8}$.

**1)** On trace d'abord le triangle, puis les points qui en dépendent.

Conclusion : figure : triangle $ABC$ d'angle $120°$ en $A$, $I$ milieu de $[BC]$, $D$ symétrique de $A$ par rapport à $I$ (losange $ABDC$), les milieux $J$, $K$, $L$ et le cercle $\Gamma$ circonscrit au triangle équilatéral $ADC$.

**2. a)** Théorème : si $AB = A'B'$ avec $A \neq B$, il existe un unique déplacement envoyant $A$ sur $A'$ et $B$ sur $B'$.

$K$ milieu de $[CA]$ donne $CK = \dfrac{1}{2}$ ; $I$ milieu de $[AD]$ (diagonales du losange) donne $DI = \dfrac{1}{2}$.

Conclusion : $CK = \dfrac{1}{2} = DI$ et $C \neq K$ : il existe un unique déplacement $r$ tel que $r(C) = D$ et $r(K) = I$.

**b)** L'angle du déplacement est un argument de $\dfrac{z_I - z_D}{z_K - z_C}$ ; s'il est non nul, $r$ est une rotation, et on trouve son centre avec l'écriture complexe.
$$\dfrac{z_I - z_D}{z_K - z_C} = \dfrac{-\frac{1}{2}}{-\frac{1}{4} - i\frac{\sqrt{3}}{4}} = \dfrac{1}{2} - i\dfrac{\sqrt{3}}{2} = e^{-i\frac{\pi}{3}} \neq 1.$$

$r$ n'est pas une translation, **c'est une rotation d'angle $-\dfrac{\pi}{3}$**. $r(z) = e^{-i\frac{\pi}{3}}z + b$ et $r(C) = D$ donne $e^{-i\frac{\pi}{3}}e^{i\frac{\pi}{3}} + b = 1$, soit $1 + b = 1$, $b = 0$.

Conclusion : **$r$ est la rotation de centre $A$ et d'angle $-\dfrac{\pi}{3}$** (en effet $AC = AD$, $AK = AI$ et $\left(\overrightarrow{AC}, \overrightarrow{AD}\right) = -\dfrac{\pi}{3}$).

**3. a)** Une isométrie qui conserve les angles orientés est un déplacement ; celle qui les change en leurs opposés est un antidéplacement. On compare l'orientation du triangle $CAD$ et de son image $ADB$.

Les triangles $CAD$ et $ADB$ sont équilatéraux de côté $1$ : $CA = AD$, $AD = DB$, $CD = AB$, donc une telle isométrie existe (et elle est unique, $C$, $A$, $D$ n'étant pas alignés). Le triangle $CAD$ est indirect : $\left(\overrightarrow{AC}, \overrightarrow{AD}\right) = -\dfrac{\pi}{3}$, alors que son image $ADB$ vérifie $\left(\overrightarrow{DA}, \overrightarrow{DB}\right) = \dfrac{\pi}{3}$.

Conclusion : $f$ change l'orientation des angles : **$f$ est un antidéplacement**.

**b)** On écrit $f$ en complexes, $f(z) = \alpha\bar z + \beta$ avec $|\alpha| = 1$, puis on calcule $f \circ f$ : si c'est une translation de vecteur non nul, $f$ est une symétrie glissante.

$f(A) = D$ donne $\beta = 1$ ; $f(C) = A$ donne $\alpha e^{-i\frac{\pi}{3}} + 1 = 0$, $\alpha = -e^{i\frac{\pi}{3}} = e^{-i\frac{2\pi}{3}}$. Vérification : $f(D) = e^{-i\frac{2\pi}{3}} + 1 = \dfrac{1}{2} - i\dfrac{\sqrt{3}}{2} = z_B$.
$$f \circ f(z) = z + \alpha\bar\beta + \beta = z + e^{-i\frac{2\pi}{3}} + 1 = z + e^{-i\frac{\pi}{3}}.$$

$f \circ f$ est la translation de vecteur $\overrightarrow{AB} \neq \vec 0$, donc $f$ n'est pas une symétrie orthogonale : **$f$ est une symétrie glissante**, de vecteur $\vec u = \dfrac{1}{2}\overrightarrow{AB} = \overrightarrow{KI}$ (car $z_I - z_K = \dfrac{1}{4} - i\dfrac{\sqrt{3}}{4} = \dfrac{1}{2}z_B$).

Son axe contient les milieux de $[A\,f(A)] = [AD]$, c'est-à-dire $I$, et de $[C\,f(C)] = [CA]$, c'est-à-dire $K$.

Conclusion : **Forme réduite : $f = t_{\overrightarrow{KI}} \circ s_{(KI)}$.**

**4. a)** Pour une similitude directe $s$ avec $s(A) = D$ et $s(C) = J$, le quotient $\dfrac{z_J - z_D}{z_C - z_A}$ a pour module le rapport et pour argument l'angle.
$$\dfrac{z_J - z_D}{z_C - z_A} = \dfrac{-\frac{1}{4} + i\frac{\sqrt{3}}{4}}{\frac{1}{2} + i\frac{\sqrt{3}}{2}} = \dfrac{\frac{1}{2}e^{i\frac{2\pi}{3}}}{e^{i\frac{\pi}{3}}} = \dfrac{1}{2}e^{i\frac{\pi}{3}}.$$

Conclusion : **rapport $\dfrac{1}{2}$, angle $\dfrac{\pi}{3}$**, et $s(z) = \dfrac{1}{2}e^{i\frac{\pi}{3}}z + 1$ (car $s(0) = 1$).

**b)** Quatre points $\Omega$, $A$, $D$, $C$ sont cocycliques si $\left(\overrightarrow{\Omega A}, \overrightarrow{\Omega D}\right) = \left(\overrightarrow{CA}, \overrightarrow{CD}\right) \pmod \pi$.

$s(A) = D$ donne $\left(\overrightarrow{\Omega A}, \overrightarrow{\Omega D}\right) = \dfrac{\pi}{3}$. Dans le triangle équilatéral direct $ADC$, $\left(\overrightarrow{CA}, \overrightarrow{CD}\right) = \dfrac{\pi}{3}$.

Conclusion : les deux angles sont égaux, donc **$\Omega$, $A$, $D$, $C$ sont cocycliques : $\Omega \in \Gamma$**. En complexes, $z_\Omega = \dfrac{1}{1 - \frac{1}{2}e^{i\frac{\pi}{3}}} = \dfrac{4}{3 - i\sqrt{3}} = 1 + i\dfrac{\sqrt{3}}{3}$, c'est le point de $\Gamma$ diamétralement opposé à $A$.

**c)** Une similitude conserve les milieux. Puis on applique le même critère de cocyclicité qu'en b).

$K$ est le milieu de $[CA]$, donc $s(K)$ est le milieu de $[s(C)\,s(A)] = [JD]$ : **$s(K) = L$**.

$K \in [CA]$ et $L \in [CD]$ (car $J \in [CD]$), donc $\left(\overrightarrow{CK}, \overrightarrow{CL}\right) = \left(\overrightarrow{CA}, \overrightarrow{CD}\right) = \dfrac{\pi}{3}$ ; et $s(K) = L$ donne $\left(\overrightarrow{\Omega K}, \overrightarrow{\Omega L}\right) = \dfrac{\pi}{3}$.

Conclusion : ces angles sont égaux : **$\Omega$, $C$, $K$ et $L$ sont cocycliques**.

**d)** Pour tout point $M \neq \Omega$, le triangle $\Omega MM'$ a la même forme (angle en $\Omega$ égal à $\dfrac{\pi}{3}$, rapport $\dfrac{1}{2}$), donc l'angle $\left(\overrightarrow{M\Omega}, \overrightarrow{MM'}\right)$ est constant ; on le compare à un angle inscrit dans $\Gamma$.

Le triangle $\Omega MM'$ est semblable à $\Omega AD$ : l'angle $\left(\overrightarrow{M\Omega}, \overrightarrow{MM'}\right)$ ne dépend pas de $M$ et vaut $\left(\overrightarrow{A\Omega}, \overrightarrow{AD}\right)$. Pour $M \in \Gamma$, $M \neq \Omega$, l'angle inscrit donne $\left(\overrightarrow{M\Omega}, \overrightarrow{MD}\right) = \left(\overrightarrow{A\Omega}, \overrightarrow{AD}\right) \pmod \pi$ (si $M \neq D$).

Donc $\left(\overrightarrow{MM'}, \overrightarrow{MD}\right) = 0 \pmod \pi$ : $M$, $M'$, $D$ sont alignés.

Conclusion : **la droite $(MM')$ passe par le point fixe $D$** (pour $M = D$, c'est immédiat).
