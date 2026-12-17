Pour faire les calculs, on se place dans un repère. On prend $\dfrac{a}{2}$ comme unité de longueur et le repère orthonormé direct $\left(A ; \overrightarrow{AI}, \overrightarrow{AL}\right)$ ; il est direct car le carré $ABCD$ est direct. Les affixes des points sont alors : $z_A = 0$, $z_B = 2$, $z_C = 2 + 2i$, $z_D = 2i$, $z_O = 1 + i$, $z_I = 1$, $z_J = 2 + i$, $z_K = 1 + 2i$, $z_L = i$. Le point $E$, symétrique de $C$ par rapport à $B$, vérifie $z_B = \dfrac{z_C + z_E}{2}$, donc $z_E = 2z_B - z_C = 2 - 2i$.

**1. a)** On trace le carré direct $ABCD$, son centre $O$ (intersection des diagonales) et les milieux $I$, $J$, $K$, $L$ des côtés. On place aussi $E$, sous $B$, de sorte que $B$ soit le milieu de $[CE]$. La figure sera complétée par les points $P$ et $Q$ obtenus plus loin.

**b)** On utilise la propriété suivante : si $CK = OI$ et $\overrightarrow{CK} \neq \overrightarrow{OI}$, il existe une unique rotation qui transforme $C$ en $O$ et $K$ en $I$.

Longueurs : $K$ est le milieu de $[CD]$, donc $CK = \dfrac{a}{2}$ ; $O$ et $I$ sont le centre du carré et le milieu de $[AB]$, donc $OI = \dfrac{a}{2}$. Ainsi $CK = OI \neq 0$.

Vecteurs : $\overrightarrow{CK}$ a pour affixe $z_K - z_C = -1$ et $\overrightarrow{OI}$ a pour affixe $z_I - z_O = -i$. Ces vecteurs ne sont pas égaux.

Conclusion : il existe une unique rotation $r$ qui transforme $C$ en $O$ et $K$ en $I$.

**c)** L'angle de $r$ est une mesure de $\left(\overrightarrow{CK}, \overrightarrow{OI}\right)$, c'est-à-dire un argument de
$$\dfrac{z_I - z_O}{z_K - z_C} = \dfrac{-i}{-1} = i.$$
Comme $\arg(i) = \dfrac{\pi}{2}$, la rotation $r$ a pour angle $\dfrac{\pi}{2}$.

Son écriture complexe est donc de la forme $z' = iz + b$. La condition $r(C) = O$ donne $i(2 + 2i) + b = 1 + i$, soit $-2 + 2i + b = 1 + i$, d'où $b = 3 - i$. Ainsi $r : z' = iz + 3 - i$.

Le centre $\omega$ est le point fixe : $\omega = i\omega + 3 - i$, donc
$$\omega = \dfrac{3 - i}{1 - i} = \dfrac{(3 - i)(1 + i)}{2} = \dfrac{3 + 3i - i + 1}{2} = 2 + i = z_J.$$

Vérification géométrique : $JC = JO = \dfrac{a}{2}$, $JK = JI$ et $\left(\overrightarrow{JC}, \overrightarrow{JO}\right) = \dfrac{\pi}{2}$.

Conclusion : **$r$ est la rotation de centre $J$ et d'angle $\dfrac{\pi}{2}$.**

**2. a)** On regroupe les deux premières symétries. Les droites $(JO)$ et $(IJ)$ se coupent en $J$. La composée $S_{(IJ)} \circ S_{(JO)}$ est donc la rotation de centre $J$ et d'angle $2\left(\overrightarrow{JO}, \overrightarrow{JI}\right)$.

$\overrightarrow{JO}$ a pour affixe $-1$ et $\overrightarrow{JI}$ a pour affixe $-1 - i$. Le quotient $\dfrac{-1 - i}{-1} = 1 + i$ a pour argument $\dfrac{\pi}{4}$, donc $\left(\overrightarrow{JO}, \overrightarrow{JI}\right) = \dfrac{\pi}{4}$. La composée est la rotation de centre $J$ et d'angle $2 \times \dfrac{\pi}{4} = \dfrac{\pi}{2}$ : c'est $r$. Ainsi
$$f = \left(S_{(IJ)} \circ S_{(JO)}\right) \circ S_{(OK)} = r \circ S_{(OK)}.$$

Images : la droite $(OK)$ est la médiatrice commune de $[AB]$ et de $[DC]$. Donc $S_{(OK)}(D) = C$, et $K$, $O$, qui sont sur l'axe, sont invariants. On en déduit :
- $f(D) = r(C) = O$ ;
- $f(K) = r(K) = I$ ;
- $f(O) = r(O)$. Avec l'écriture de $r$ : $i(1 + i) + 3 - i = 2 = z_B$, donc $r(O) = B$ (en effet $JO = JB$ et $\left(\overrightarrow{JO}, \overrightarrow{JB}\right) = \dfrac{\pi}{2}$).

Conclusion : **$f = r \circ S_{(OK)}$ ; $f(D) = r(C) = O$, $f(K) = r(K) = I$, $f(O) = r(O) = B$.**

**b)** La transformation $f$ est la composée de trois symétries orthogonales : c'est un antidéplacement. Un antidéplacement est soit une symétrie orthogonale, soit une symétrie glissante ; on regarde $f \circ f$ pour trancher.

Écriture complexe : la symétrie d'axe $(OK)$ (droite $x = 1$) s'écrit $z \mapsto 2 - \bar z$. Donc
$$f(z) = i\left(2 - \bar z\right) + 3 - i = -i\bar z + 3 + i.$$

On compose :
$$f \circ f(z) = -i\,\overline{\left(-i\bar z + 3 + i\right)} + 3 + i = -i\left(iz + 3 - i\right) + 3 + i = z + 2 - 2i.$$

Ainsi $f \circ f$ est la translation de vecteur d'affixe $2 - 2i = z_B - z_D$, c'est-à-dire de vecteur $\overrightarrow{DB}$, qui n'est pas l'identité. Une symétrie orthogonale vérifierait $f \circ f = \mathrm{Id}$ ; donc $f$ est une symétrie glissante, de vecteur $\vec u$ tel que $2\vec u = \overrightarrow{DB}$, soit $\vec u = \dfrac{1}{2}\overrightarrow{DB} = \overrightarrow{DO}$.

Axe : pour une symétrie glissante, le milieu de $[M\,f(M)]$ est sur l'axe. Les milieux de $[DO]$, de $[KI]$ (c'est $O$) et de $[OB]$ sont tous sur la diagonale $(BD)$. L'axe est donc la droite $(BD)$, qui est bien dirigée par $\overrightarrow{DO}$.

Conclusion : **$f$ est une symétrie glissante** d'axe $(BD)$ et de vecteur $\overrightarrow{DO}$ ; sa forme réduite est **$f = t_{\overrightarrow{DO}} \circ S_{(BD)}$.**

**3. a)** On utilise la propriété : étant donnés quatre points $B$, $L$, $I$, $A$ avec $B \neq L$ et $I \neq A$, il existe une unique similitude directe qui transforme $B$ en $I$ et $L$ en $A$.

Ici $B \neq L$ et $I \neq A$, donc $s_1$ existe et est unique. Son rapport est le quotient des distances images sur les distances de départ :
$$\lambda_1 = \dfrac{IA}{BL} = \dfrac{|z_A - z_I|}{|z_L - z_B|} = \dfrac{|-1|}{|-2 + i|} = \dfrac{1}{\sqrt{2^2 + 1^2}} = \dfrac{1}{\sqrt{5}}.$$

Conclusion : **$\lambda_1 = \dfrac{\sqrt{5}}{5}$**.

**b)** Une mesure $\alpha$ de l'angle de $s_1$ est une mesure de $\left(\overrightarrow{BL}, \overrightarrow{IA}\right)$, c'est-à-dire un argument de
$$\dfrac{z_A - z_I}{z_L - z_B} = \dfrac{-1}{-2 + i} = \dfrac{1}{2 - i} = \dfrac{2 + i}{5}.$$

On met ce nombre sous forme trigonométrique : son module vaut $\dfrac{\sqrt{5}}{5}$, et
$$\dfrac{2 + i}{5} = \dfrac{\sqrt{5}}{5}\left(\dfrac{2}{\sqrt{5}} + \dfrac{i}{\sqrt{5}}\right).$$
Donc $\cos\alpha = \dfrac{2}{\sqrt{5}}$ et $\sin\alpha = \dfrac{1}{\sqrt{5}}$, d'où $\tan\alpha = \dfrac{1}{2}$.

Conclusion : **$\cos\alpha = \dfrac{2\sqrt{5}}{5}$** (avec $\sin\alpha = \dfrac{\sqrt{5}}{5}$ et $\tan\alpha = \dfrac{1}{2}$).

**c)** On montre que chacun des deux angles inscrits correspondants vaut $\alpha$, puis on utilise la caractérisation des points cocycliques.

Cercle $BEI$ : comme $P$ est le centre de $s_1$ et $s_1(B) = I$, on a $\left(\overrightarrow{PB}, \overrightarrow{PI}\right) = \alpha$. D'autre part
$$\dfrac{z_I - z_E}{z_B - z_E} = \dfrac{1 - 2 + 2i}{2i} = \dfrac{-1 + 2i}{2i} = 1 + \dfrac{i}{2}.$$
Ce nombre a une partie réelle positive et vérifie $\dfrac{1/2}{1} = \dfrac{1}{2} = \tan\alpha$ : son argument est $\alpha$. Donc $\left(\overrightarrow{EB}, \overrightarrow{EI}\right) = \alpha = \left(\overrightarrow{PB}, \overrightarrow{PI}\right)$, et les points $P$, $E$, $B$, $I$ sont cocycliques. Ainsi **$P$ est sur le cercle circonscrit à $BEI$**.

Cercle $BAL$ : de même, $s_1(L) = A$ donne $\left(\overrightarrow{PL}, \overrightarrow{PA}\right) = \alpha$. Et
$$\dfrac{z_A - z_B}{z_L - z_B} = \dfrac{-2}{-2 + i} = \dfrac{2(2 + i)}{5},$$
qui a le même argument $\alpha$ que $\dfrac{2 + i}{5}$. Donc $\left(\overrightarrow{BL}, \overrightarrow{BA}\right) = \alpha = \left(\overrightarrow{PL}, \overrightarrow{PA}\right)$, et **$P$ est sur le cercle circonscrit à $BAL$**. Comme l'angle $\widehat{BAL}$ est droit, ce cercle est le cercle de diamètre $[BL]$.

Position de $P$ : ces deux cercles passent par $B$. Or $P \neq B$, car $s_1(B) = I \neq B$ alors que le centre est invariant. Donc **$P$ est le second point commun** des deux cercles.

Pour le placer, on calcule $s_1$ : $s_1(z) = \dfrac{2 + i}{5}(z - 2) + 1$ (on vérifie $s_1(2) = 1$). Le point fixe vérifie $z\left(1 - \dfrac{2 + i}{5}\right) = 1 - \dfrac{2(2 + i)}{5}$, soit $z \times \dfrac{3 - i}{5} = \dfrac{1 - 2i}{5}$, d'où
$$z_P = \dfrac{1 - 2i}{3 - i} = \dfrac{(1 - 2i)(3 + i)}{10} = \dfrac{5 - 5i}{10} = \dfrac{1 - i}{2}.$$

Conclusion : $P$ est le second point d'intersection des cercles circonscrits à $BEI$ et à $BAL$ ; c'est le centre du carré construit sur $[AI]$ à l'extérieur de $ABCD$.

**d)** On calcule l'angle avec les affixes :
$$\dfrac{z_A - z_P}{z_I - z_P} = \dfrac{-\frac{1}{2} + \frac{i}{2}}{\frac{1}{2} + \frac{i}{2}} = \dfrac{-1 + i}{1 + i} = \dfrac{(-1 + i)(1 - i)}{2} = \dfrac{2i}{2} = i.$$
Comme $\arg(i) = \dfrac{\pi}{2}$, on obtient $\left(\overrightarrow{PI}, \overrightarrow{PA}\right) = \dfrac{\pi}{2}$.

Alignement : les points $P$, $B$, $I$, $E$ sont cocycliques (question c), donc les angles inscrits interceptant l'arc $IE$ sont égaux modulo $\pi$ :
$$\left(\overrightarrow{PI}, \overrightarrow{PE}\right) = \left(\overrightarrow{BI}, \overrightarrow{BE}\right) \pmod \pi.$$
Les vecteurs $\overrightarrow{BI}$ et $\overrightarrow{BE}$ ont pour affixes $-1$ et $-2i$ ; leur quotient $\dfrac{-2i}{-1} = 2i$ a pour argument $\dfrac{\pi}{2}$. Donc $\left(\overrightarrow{PI}, \overrightarrow{PE}\right) = \dfrac{\pi}{2} \pmod \pi$.

Par la relation de Chasles :
$$\left(\overrightarrow{PA}, \overrightarrow{PE}\right) = \left(\overrightarrow{PA}, \overrightarrow{PI}\right) + \left(\overrightarrow{PI}, \overrightarrow{PE}\right) = -\dfrac{\pi}{2} + \dfrac{\pi}{2} = 0 \pmod \pi.$$

Conclusion : **$\left(\overrightarrow{PI}, \overrightarrow{PA}\right) = \dfrac{\pi}{2}$** et les vecteurs $\overrightarrow{PA}$ et $\overrightarrow{PE}$ sont colinéaires : **$A$, $P$ et $E$ sont alignés**.

**4. a)** La composée de deux similitudes directes est une similitude directe : $g = s_1 \circ s_2$ est donc **une similitude directe**.

On calcule les images en appliquant d'abord $s_2$, puis $s_1$ :
- $B$ est le centre de $s_2$, donc $s_2(B) = B$ et $g(B) = s_1(B) = I$ ;
- $s_2(C) = L$, donc $g(C) = s_1(L) = A$.

Conclusion : **$g(B) = I$ et $g(C) = A$**.

**b)** Une mesure $\beta$ de l'angle de $s_2$ est un argument de
$$\dfrac{z_L - z_B}{z_C - z_B} = \dfrac{-2 + i}{2i} = \dfrac{(-2 + i)(-i)}{2} = \dfrac{1 + 2i}{2} = \dfrac{1}{2} + i.$$
Son module vaut $\dfrac{\sqrt{5}}{2}$, donc $\cos\beta = \dfrac{1}{\sqrt{5}}$ et $\sin\beta = \dfrac{2}{\sqrt{5}}$.

On utilise les formules d'addition, avec $\cos\alpha = \dfrac{2}{\sqrt{5}}$ et $\sin\alpha = \dfrac{1}{\sqrt{5}}$ :
$$\cos(\alpha + \beta) = \cos\alpha\cos\beta - \sin\alpha\sin\beta = \dfrac{2}{5} - \dfrac{2}{5} = 0,$$
$$\sin(\alpha + \beta) = \sin\alpha\cos\beta + \cos\alpha\sin\beta = \dfrac{1}{5} + \dfrac{4}{5} = 1.$$
Donc **$\alpha + \beta = \dfrac{\pi}{2} \, [2\pi]$**.

L'angle de la composée $g$ est la somme des angles : $\alpha + \beta = \dfrac{\pi}{2}$. Si $Q$ est le centre de $g$, alors pour tout point $M \neq Q$, $\left(\overrightarrow{QM}, \overrightarrow{Q\,g(M)}\right) = \dfrac{\pi}{2}$. Avec $g(B) = I$ et $g(C) = A$ :
$$\left(\overrightarrow{QB}, \overrightarrow{QI}\right) = \dfrac{\pi}{2} \quad \text{et} \quad \left(\overrightarrow{QC}, \overrightarrow{QA}\right) = \dfrac{\pi}{2}.$$
Un point qui voit un segment sous un angle droit est sur le cercle de diamètre ce segment.

Pour placer $Q$, on calcule $g$ : $s_2(z) = \left(\dfrac{1}{2} + i\right)(z - 2) + 2$, donc
$$g(z) = \dfrac{2 + i}{5}\left(\dfrac{1}{2} + i\right)(z - 2) + 1 = \dfrac{i}{2}(z - 2) + 1.$$
Le point fixe vérifie $z\left(1 - \dfrac{i}{2}\right) = 1 - i$, d'où $z_Q = \dfrac{2(1 - i)}{2 - i} = \dfrac{2(1 - i)(2 + i)}{5} = \dfrac{6 - 2i}{5}$.

Conclusion : $\alpha + \beta = \dfrac{\pi}{2}$ ; **$Q$ est sur le cercle de diamètre $[BI]$ et sur le cercle de diamètre $[AC]$** ($z_Q = \dfrac{6 - 2i}{5}$).

**c)** On calcule d'abord $s_2(O)$, puis on applique $s_1$.

Le rapport de $s_2$ est $\dfrac{BL}{BC} = \dfrac{\sqrt{5}}{2}$. On compare $\overrightarrow{BP}$ et $\overrightarrow{BO}$ : $BP = \left|\dfrac{1 - i}{2} - 2\right| = \left|-\dfrac{3}{2} - \dfrac{i}{2}\right| = \dfrac{\sqrt{10}}{2}$ et $BO = |-1 + i| = \sqrt{2}$, donc $BP = \dfrac{\sqrt{5}}{2}BO$. De plus
$$\dfrac{z_P - z_B}{z_O - z_B} = \dfrac{-\frac{3}{2} - \frac{i}{2}}{-1 + i} = \dfrac{(-3 - i)(-1 - i)}{2 \times 2} = \dfrac{2 + 4i}{4} = \dfrac{1}{2} + i = \dfrac{z_L - z_B}{z_C - z_B}.$$
Ainsi $s_2(O) = P$. Comme $P$ est le centre de $s_1$, $s_1(P) = P$, donc **$g(O) = P$**.

Construction : une similitude directe transforme un carré direct en un carré direct, et le centre en centre. L'image de $ABCD$ par $g$ est donc un carré direct de centre $g(O) = P$, dont deux sommets consécutifs sont $g(B) = I$ et $g(C) = A$. Les deux autres sommets sont les symétriques de ceux-ci par rapport au centre : $g(D)$ est le symétrique de $I$ par rapport à $P$ (affixe $-i$) et $g(A)$ est le symétrique de $A$ par rapport à $P$ (affixe $1 - i$).

Conclusion : **$g(O) = P$, et l'image de $ABCD$ est le carré de centre $P$ construit sur $[AI]$ à l'extérieur de $ABCD$**, avec $g(A)$ symétrique de $A$ par rapport à $P$ et $g(D)$ symétrique de $I$ par rapport à $P$.
