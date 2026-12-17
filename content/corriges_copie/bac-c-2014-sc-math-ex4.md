*Le sujet numérote ses parties 1, 2, 4 et 5 (aucune partie numérotée 3) ; on garde sa numérotation.*

Pour les calculs, on prend $a$ comme unité de longueur et le repère orthonormé direct d'origine $A$, dont l'axe des abscisses est $(AB)$. On note $w = e^{i\frac{\pi}{3}} = \dfrac{1}{2} + i\dfrac{\sqrt{3}}{2}$. Comme $ABC$ est équilatéral direct, $C$ est l'image de $B$ par la rotation de centre $A$ et d'angle $\dfrac{\pi}{3}$. Les affixes sont : $z_A = 0$, $z_B = 1$, $z_C = w$, $z_O = \dfrac{1}{2} + i\dfrac{\sqrt{3}}{6}$ (centre de gravité, $\dfrac{z_A + z_B + z_C}{3}$), $z_I = \dfrac{3}{4} + i\dfrac{\sqrt{3}}{4}$, $z_J = \dfrac{1}{4} + i\dfrac{\sqrt{3}}{4}$, $z_K = \dfrac{1}{2}$. Les symétriques par rapport à $K$ s'obtiennent par $z \mapsto 2z_K - z$ : $z_D = 2z_K - z_I = \dfrac{1}{4} - i\dfrac{\sqrt{3}}{4}$ et $z_E = 2z_K - z_J = \dfrac{3}{4} - i\dfrac{\sqrt{3}}{4}$ ($D$ et $E$ sont aussi les symétriques de $J$ et $I$ par rapport à $(AB)$).

**1. a)** On trace le triangle équilatéral $ABC$ avec $(AB)$ horizontale et $C$ au-dessus, son centre $O$ (intersection des médianes), les milieux $I$, $J$, $K$ des côtés, puis, sous la droite $(AB)$, les points $D$ et $E$. La figure sera complétée au fil des questions.

**b)** On utilise la propriété : si $AC = BA$, avec $A \neq C$ et $\overrightarrow{CA} \neq \overrightarrow{AB}$, il existe une unique rotation qui transforme $A$ en $B$ et $C$ en $A$.

Le triangle est équilatéral, donc $CA = AB = a$, et $A \neq C$. Les vecteurs $\overrightarrow{CA}$ (affixe $-w$) et $\overrightarrow{AB}$ (affixe $1$) ne sont pas égaux.

Conclusion : il existe une unique rotation $r_1$ telle que $r_1(A) = B$ et $r_1(C) = A$.

**c)** L'angle de $r_1$ est une mesure de $\left(\overrightarrow{CA}, \overrightarrow{AB}\right)$, c'est-à-dire un argument de
$$\dfrac{z_B - z_A}{z_A - z_C} = \dfrac{1}{-w} = -e^{-i\frac{\pi}{3}} = e^{i\pi}e^{-i\frac{\pi}{3}} = e^{i\frac{2\pi}{3}}.$$
Donc $r_1$ a pour **angle $\dfrac{2\pi}{3}$**.

Centre : le centre $O$ du triangle équilatéral vérifie $OA = OB = OC$, et les angles $\left(\overrightarrow{OA}, \overrightarrow{OB}\right)$, $\left(\overrightarrow{OC}, \overrightarrow{OA}\right)$ valent $\dfrac{2\pi}{3}$ (le triangle est direct). La rotation de centre $O$ et d'angle $\dfrac{2\pi}{3}$ envoie donc $A$ sur $B$ et $C$ sur $A$ ; par unicité, c'est $r_1$.

Conclusion : $r_1$ a pour angle $\dfrac{2\pi}{3}$ et **le centre de $r_1$ est $O$**.

**d)** On calcule l'image de $B$ en appliquant d'abord $r_2$. La rotation $r_2$ de centre $A$ et d'angle $\dfrac{\pi}{3}$ envoie $B$ sur $C$, car $ABC$ est équilatéral direct. Donc
$$r_1 \circ r_2(B) = r_1(C) = A.$$

Nature : la composée de deux rotations est un déplacement dont l'angle est la somme des angles : $\dfrac{2\pi}{3} + \dfrac{\pi}{3} = \pi$. Un déplacement d'angle $\pi$ est une symétrie centrale. Son centre est le milieu de $[B\,A]$, puisqu'elle envoie $B$ sur $A$ : c'est $K$.

Conclusion : $r_1 \circ r_2(B) = A$ et **$r_1 \circ r_2$ est la symétrie de centre $K$.**

**2. a)** On utilise la propriété : si $AJ = KE \neq 0$, il existe un unique antidéplacement qui transforme $A$ en $K$ et $J$ en $E$.

$J$ est le milieu de $[CA]$, donc $AJ = \dfrac{a}{2}$. $E$ est le symétrique de $J$ par rapport à $K$, donc $KE = KJ$ ; or $KJ = \dfrac{BC}{2} = \dfrac{a}{2}$ (théorème des milieux dans le triangle $ABC$). Ainsi $AJ = KE = \dfrac{a}{2}$, avec $A \neq J$.

Conclusion : il existe un unique antidéplacement $g$ tel que $g(A) = K$ et $g(J) = E$.

**b)** Un antidéplacement a une écriture complexe de la forme $g(z) = \alpha\bar z + \beta$, avec $|\alpha| = 1$.

- $g(A) = K$ : $\alpha \times 0 + \beta = \dfrac{1}{2}$, donc $\beta = \dfrac{1}{2}$.
- $g(J) = E$ : $\alpha\left(\dfrac{1}{4} - i\dfrac{\sqrt{3}}{4}\right) + \dfrac{1}{2} = \dfrac{3}{4} - i\dfrac{\sqrt{3}}{4}$, donc $\alpha\left(\dfrac{1}{4} - i\dfrac{\sqrt{3}}{4}\right) = \dfrac{1}{4} - i\dfrac{\sqrt{3}}{4}$ et $\alpha = 1$.

Ainsi $g(z) = \bar z + \dfrac{1}{2}$.

Points fixes : avec $z = x + iy$, l'égalité $g(z) = z$ s'écrit $x - iy + \dfrac{1}{2} = x + iy$. Les parties réelles donnent $x + \dfrac{1}{2} = x$ : c'est impossible. Un antidéplacement sans point fixe n'est pas une symétrie orthogonale : **$g$ est une symétrie glissante**.

Image de $D$ :
$$g(z_D) = \overline{\dfrac{1}{4} - i\dfrac{\sqrt{3}}{4}} + \dfrac{1}{2} = \dfrac{3}{4} + i\dfrac{\sqrt{3}}{4} = z_I,$$
donc **$g(D) = I$**.

Forme réduite : $z \mapsto \bar z$ est la symétrie d'axe $(AB)$ (l'axe réel), et $z \mapsto z + \dfrac{1}{2}$ est la translation de vecteur d'affixe $\dfrac{1}{2}$, c'est-à-dire $\overrightarrow{AK}$. Ce vecteur dirige l'axe $(AB)$, donc la décomposition est bien la forme réduite.

Conclusion : $g$ est une symétrie glissante, $g(D) = I$, et **sa forme réduite est $g = t_{\overrightarrow{AK}} \circ s_{(AB)}$.**

**4. a)** On utilise la propriété : si $B \neq C$ et $I \neq J$, il existe une unique similitude directe qui transforme $B$ en $I$ et $C$ en $J$.

Ici $B \neq C$, et $I \neq J$ car ce sont les milieux de deux côtés différents.

Conclusion : il existe une unique similitude directe $s_1$ telle que $s_1(B) = I$ et $s_1(C) = J$.

**b)** Le rapport et l'angle de $s_1$ sont le module et un argument de
$$\dfrac{z_J - z_I}{z_C - z_B} = \dfrac{-\frac{1}{2}}{-\frac{1}{2} + i\frac{\sqrt{3}}{2}} = \dfrac{-\frac{1}{2}\left(-\frac{1}{2} - i\frac{\sqrt{3}}{2}\right)}{1} = \dfrac{1}{4} + i\dfrac{\sqrt{3}}{4} = \dfrac{1}{2}e^{i\frac{\pi}{3}}.$$
Donc $s_1$ a pour **rapport $\dfrac{1}{2}$ et pour angle $\dfrac{\pi}{3}$**, et son écriture est $s_1(z) = \dfrac{w}{2}(z - 1) + z_I$.

Centre : on calcule d'abord l'image de $A$ :
$$s_1(z_A) = -\dfrac{w}{2} + z_I = -\dfrac{1}{4} - i\dfrac{\sqrt{3}}{4} + \dfrac{3}{4} + i\dfrac{\sqrt{3}}{4} = \dfrac{1}{2} = z_K.$$
Ainsi $s_1$ transforme le triangle $ABC$ en le triangle $KIJ$. Une similitude conserve les barycentres, donc elle envoie le centre de gravité $O$ de $ABC$ sur celui de $KIJ$. Or le triangle des milieux a le même centre de gravité : $\dfrac{z_K + z_I + z_J}{3} = \dfrac{z_A + z_B + z_C}{3} = z_O$. Donc $s_1(O) = O$.

Conclusion : $s_1$ a pour rapport $\dfrac{1}{2}$ et pour angle $\dfrac{\pi}{3}$ ; **$s_1(O) = O$, donc $O$ est le centre de $s_1$.**

**5. a)** On montre que la rotation $r_1$ envoie $P$ sur $M$, $M$ sur $N$ et $N$ sur $P$.

La rotation $r_1$ (centre $O$, angle $\dfrac{2\pi}{3}$) envoie $A$, $B$, $C$ sur $B$, $C$, $A$. Elle transforme donc le segment $[AB]$ en $[BC]$, $[BC]$ en $[CA]$ et $[CA]$ en $[AB]$, en conservant les longueurs.

Le point $P$ est sur $[AB]$ avec $AP = x$. Son image $r_1(P)$ est sur $[BC]$ et vérifie $B\,r_1(P) = AP = x$ : c'est donc $M$. De même, $r_1(M)$ est sur $[CA]$ avec $C\,r_1(M) = BM = x$, donc $r_1(M) = N$, et $r_1(N) = P$.

Comme une rotation conserve les distances au centre et les angles :
$$OP = OM = ON \quad \text{et} \quad \left(\overrightarrow{OP}, \overrightarrow{OM}\right) = \left(\overrightarrow{OM}, \overrightarrow{ON}\right) = \dfrac{2\pi}{3}.$$
Par conséquent $PM = MN = NP$ (car $r_1$ envoie $[PM]$ sur $[MN]$ et $[MN]$ sur $[NP]$).

Conclusion : **$MNP$ est équilatéral de centre $O$** (pour tout $x \in [0, a]$).

**b)** Dans le triangle équilatéral $MNP$ de centre $O$, la médiane issue de $P$ passe par $O$ et par le milieu $H$ de $[MN]$, avec $\overrightarrow{OH} = -\dfrac{1}{2}\overrightarrow{OP}$ (le centre de gravité est aux deux tiers de la médiane). Donc $H$ est l'image de $P$ par l'homothétie $h$ de centre $O$ et de rapport $-\dfrac{1}{2}$.

Quand $M$ décrit $[BC]$, $x = BM$ décrit $[0, a]$, donc $P$ décrit le segment $[AB]$. Le lieu de $H$ est l'image de $[AB]$ par $h$. Or, dans le triangle $ABC$ de centre $O$, on a de même $h(A) = I$ et $h(B) = J$ (milieux des côtés opposés).

Conclusion : **le lieu de $H$ est le segment $[IJ]$.**

**c)** On a $A \neq B$, et $P \neq M$ car $MNP$ est un triangle équilatéral de centre $O$ (non réduit à un point, puisque $OM > 0$). Il existe donc une unique similitude directe $s_2$ telle que $s_2(A) = P$ et $s_2(B) = M$.

Une similitude directe conserve les angles orientés et les rapports de longueurs. Elle transforme le triangle équilatéral direct $ABC$ en un triangle équilatéral direct construit sur $[PM]$. Le triangle $PMN$ est équilatéral et direct (même orientation que $ABC$, puisque $M = r_1(P)$ et $N = r_1(M)$) : par unicité du troisième sommet, $s_2(C) = N$. Ainsi **$s_2$ transforme $(A, B, C)$ en $(P, M, N)$.**

Centre : $s_2$ conserve les barycentres, donc envoie le centre $O$ de $ABC$ sur le centre de $PMN$, qui est aussi $O$ (question 5. a). Le point $O$ est invariant. Si $s_2$ n'est pas l'identité, son seul point invariant est son centre.

Conclusion : **$O$ est le centre de $s_2$** (pour $x = 0$, $s_2$ est l'identité et tout point est fixe).

**d)** La similitude $s_2$ a pour centre $O$ et envoie $B$ sur $M$, donc son rapport est
$$\lambda = \dfrac{OM}{OB}.$$
La longueur $OB$ est fixe ; $\lambda$ est minimal quand $OM$ l'est. Quand $M$ décrit $[BC]$, la distance $OM$ est minimale lorsque $M$ est le projeté orthogonal de $O$ sur $(BC)$. Dans le triangle équilatéral, ce projeté est le milieu $I$ de $[BC]$ (la médiatrice de $[BC]$ passe par $O$). Donc $M = I$, c'est-à-dire $x = \dfrac{a}{2}$, et
$$\lambda = \dfrac{OI}{OB} = \dfrac{1}{2},$$
car le centre de gravité partage la médiane $[AI]$ dans le rapport $OI = \dfrac{1}{2}OA = \dfrac{1}{2}OB$.

Aire : une similitude de rapport $\lambda$ multiplie les aires par $\lambda^2$. L'aire de $MNP$ vaut donc $\lambda^2$ fois l'aire de $ABC$, et elle est minimale quand $\lambda$ l'est, c'est-à-dire pour $M = I$. Le triangle $MNP$ est alors $IJK$, d'aire $\dfrac{1}{4} \times \dfrac{\sqrt{3}}{4}a^2 = \dfrac{\sqrt{3}}{16}a^2$.

Conclusion : $\lambda$ est minimal pour **$M = I$** ($\lambda = \dfrac{1}{2}$), et l'aire de $MNP$ est alors minimale, égale à $\dfrac{\sqrt{3}}{16}a^2$.
