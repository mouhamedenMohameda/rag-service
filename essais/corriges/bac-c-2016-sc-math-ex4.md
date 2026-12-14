On prend $a$ comme unité de longueur et le repère orthonormé direct d'origine $A$ d'axe $(AB)$ : $z_A = 0$, $z_B = 1$, $z_C = \dfrac{1}{2} + i\dfrac{\sqrt{3}}{2}$, $z_G = \dfrac{1}{2} + i\dfrac{\sqrt 3}{6}$, $z_I = \dfrac{3}{4} + i\dfrac{\sqrt 3}{4}$, $z_J = \dfrac{1}{4} + i\dfrac{\sqrt 3}{4}$, $z_K = \dfrac{1}{2}$, $z_L = \dfrac{3}{8} + i\dfrac{\sqrt 3}{8}$, $z_D = 2z_J - z_I = -\dfrac{1}{4} + i\dfrac{\sqrt 3}{4}$.

**1)** On trace le triangle équilatéral direct $ABC$, puis on place les points définis dans l'énoncé.

Conclusion : figure : triangle $ABC$, ses milieux $I, J, K$, son centre $G$, $L$ milieu de $[AI]$ et $D$ sur la droite $(IJ)$, au-delà de $J$, avec $JD = IJ = \dfrac{a}{2}$.

**2. a)** On rappelle le critère : si $BI = CJ$, $B \neq I$ et $\overrightarrow{BI} \neq \overrightarrow{CJ}$, il existe un unique déplacement envoyant $B$ sur $C$ et $I$ sur $J$, et ce n'est pas une translation : c'est une rotation.

Ici $BI = \dfrac{BC}{2} = \dfrac{a}{2}$ et $CJ = \dfrac{CA}{2} = \dfrac{a}{2}$. Les vecteurs $\overrightarrow{BI}$ (porté par $(BC)$) et $\overrightarrow{CJ}$ (porté par $(CA)$) ne sont pas colinéaires, donc différents.

Conclusion : $BI = \dfrac{a}{2} = CJ$ et $B \neq I$ ; de plus $\overrightarrow{BI} \neq \overrightarrow{CJ}$. Il existe donc une unique rotation $r_1$ telle que $r_1(B) = C$ et $r_1(I) = J$.

**b)** On cherche une rotation connue qui vérifie les deux conditions. Le triangle $ABC$ est équilatéral direct de centre $G$ : $GA = GB = GC$ et les angles $(\overrightarrow{GA}, \overrightarrow{GB})$, $(\overrightarrow{GB}, \overrightarrow{GC})$, $(\overrightarrow{GC}, \overrightarrow{GA})$ valent $\dfrac{2\pi}{3}$.

La rotation de centre $G$ et d'angle $\dfrac{2\pi}{3}$ envoie $A \mapsto B \mapsto C \mapsto A$ ; une rotation conserve les milieux, elle envoie donc le milieu $I$ de $[BC]$ sur le milieu $J$ de $[CA]$ et le milieu $K$ de $[AB]$ sur le milieu $I$ de $[BC]$.

Conclusion : par unicité, **$r_1$ est la rotation de centre $G$ et d'angle $\dfrac{2\pi}{3}$**, et **$r_1(K) = I$**.

**3. a)** Par le théorème des milieux, chaque côté du triangle $IJK$ vaut la moitié d'un côté de $ABC$ : $KB = KI = IJ = JK = \dfrac{a}{2}$.

Pour l'image de $B$ : $KB = KI = \dfrac{a}{2}$ et le triangle $KBI$ est équilatéral direct (ses côtés valent $\dfrac{a}{2}$) : $(\overrightarrow{KB}, \overrightarrow{KI}) = \dfrac{\pi}{3}$, donc **$r_2(B) = I$**. En affixes : $\dfrac{z_I - z_K}{z_B - z_K} = \dfrac{\frac{1}{4} + i\frac{\sqrt 3}{4}}{\frac{1}{2}} = e^{i\frac{\pi}{3}}$.

Pour l'image de $I$ : de même $KIJ$ est équilatéral direct, donc **$r_2(I) = J$**.

Conclusion : $r_2(B) = I$ et $r_2(I) = J$.

**b)** $I$ est le milieu de $[BC]$, donc $C$ est le symétrique de $B$ par rapport à $I$. Une rotation conserve les milieux ; l'image de $C$ est donc le symétrique de $r_2(B)$ par rapport à $r_2(I)$.

Conclusion : $C$ est le symétrique de $B$ par rapport à $I$ ; une rotation conserve le milieu, donc $r_2(C)$ est le symétrique de $r_2(B) = I$ par rapport à $r_2(I) = J$ : **$r_2(C) = D$**.

**4. a)** Même critère pour les isométries indirectes : deux points distincts $B \neq I$ et deux points $C$, $J$ avec $CJ = BI$ déterminent un unique antidéplacement.

Conclusion : $BI = CJ = \dfrac{a}{2}$ et $B \neq I$ : il existe un unique antidéplacement $f$ tel que $f(B) = C$ et $f(I) = J$.

**b)** Un antidéplacement s'écrit $z' = \alpha\bar z + \beta$ avec $|\alpha| = 1$. Les conditions donnent $\alpha + \beta = z_C$ et $\alpha\bar z_I + \beta = z_J$. En soustrayant, $\alpha(1 - \bar z_I) = z_C - z_J = \dfrac{1}{4} + i\dfrac{\sqrt 3}{4} = 1 - \bar z_I$, donc $\alpha = 1$ et $\beta = z_C - 1 = -\dfrac{1}{2} + i\dfrac{\sqrt 3}{2}$ :
$$f(z) = \bar z - \dfrac{1}{2} + i\dfrac{\sqrt 3}{2}.$$

Points fixes : avec $z = x + iy$, la partie réelle donne $x = x - \dfrac{1}{2}$, impossible ; $f$ n'a pas de point fixe, c'est une **symétrie glissante**.

Forme réduite : on sépare la partie « symétrie » et la partie « translation ». L'application $s_\Delta(z) = \bar z + i\dfrac{\sqrt 3}{2}$ envoie $x + iy$ sur $x + i\left(\dfrac{\sqrt 3}{2} - y\right)$ : c'est la symétrie d'axe la droite $y = \dfrac{\sqrt 3}{4}$. Cette droite contient $I$ et $J$, dont l'ordonnée est $\dfrac{\sqrt 3}{4}$.

Conclusion : $f = t_{\vec u} \circ s_{\Delta}$ avec $s_\Delta(z) = \bar z + i\dfrac{\sqrt 3}{2}$, symétrie d'axe la droite $y = \dfrac{\sqrt 3}{4}$, qui est **la droite $(IJ)$**, et $\vec u$ d'affixe $-\dfrac{1}{2}$, c'est-à-dire **$\vec u = \overrightarrow{KA}$**, parallèle à $(IJ)$. Forme réduite : $f = t_{\overrightarrow{KA}} \circ s_{(IJ)}$.

**c)** La composée d'un antidéplacement et d'un déplacement est un antidéplacement. On cherche des points fixes : $r_1^{-1}(C) = B$ et $r_1^{-1}(J) = I$, donc $g(C) = f(B) = C$ et $g(J) = f(I) = J$.

Un antidéplacement qui fixe deux points distincts est la symétrie orthogonale d'axe la droite qui les joint.

Conclusion : $g = f \circ r_1^{-1}$ est un antidéplacement qui fixe $C$ et $J$ : c'est donc **la symétrie orthogonale d'axe $(CJ)$, c'est-à-dire $(AC)$**.

**5. a)** La composée de deux rotations est un déplacement dont l'angle est la somme des angles. Ici $\dfrac{2\pi}{3} + \dfrac{\pi}{3} = \pi$ : $\sigma$ est une rotation d'angle $\pi$, c'est-à-dire une symétrie centrale.

On cherche son centre avec un point : $\sigma(A) = r_2(r_1(A)) = r_2(B) = I$. Le centre d'une symétrie centrale est le milieu de $[M\,\sigma(M)]$ pour tout point $M$.

Conclusion : $\sigma = r_2 \circ r_1$ est un déplacement d'angle $\pi$, une symétrie centrale ; le centre est le milieu de $[A\,\sigma(A)] = [AI]$ : **$\sigma$ est la symétrie centrale de centre $L$**.

**b)** Pour une symétrie centrale de centre $L$, tout point $M$ et son image $M'$ vérifient : $L$ est le milieu de $[MM']$.

Conclusion : si $M \neq M'$, $L$ est le milieu de $[MM']$, donc **la droite $(MM')$ passe par le point fixe $L$**.

**c)** On utilise la caractérisation : un quadrilatère dont les diagonales ont le même milieu est un parallélogramme. Les diagonales de $AMIM'$ sont $[AI]$ et $[MM']$ ; $L$ est le milieu de $[AI]$ par définition et celui de $[MM']$ d'après b).

Conclusion : les diagonales $[AI]$ et $[MM']$ du quadrilatère $AMIM'$ ont le même milieu $L$ : **$AMIM'$ est un parallélogramme** (éventuellement aplati si $M \in (AI)$).

**6)** On exprime les angles en $M$ à l'aide des écritures complexes des rotations.

Pour $r_1$ : $z_{M_1} - z_G = e^{i\frac{2\pi}{3}}(z_M - z_G)$, d'où $z_{M_1} - z_M = (e^{i\frac{2\pi}{3}} - 1)(z_M - z_G)$ avec $e^{i\frac{2\pi}{3}} - 1 = -\dfrac{3}{2} + i\dfrac{\sqrt 3}{2} = \sqrt 3\,e^{i\frac{5\pi}{6}}$, donc pour $M \neq G$ : $(\overrightarrow{MG}, \overrightarrow{MM_1}) = \dfrac{5\pi}{6} - \pi = -\dfrac{\pi}{6}$ (le $-\pi$ vient de $z_G - z_M = -(z_M - z_G)$).

Pour $r_2$ : $z_{M_2} - z_M = (e^{i\frac{\pi}{3}} - 1)(z_M - z_K)$ avec $e^{i\frac{\pi}{3}} - 1 = -\dfrac{1}{2} + i\dfrac{\sqrt 3}{2} = e^{i\frac{2\pi}{3}}$, donc pour $M \neq K$ : $(\overrightarrow{MK}, \overrightarrow{MM_2}) = \dfrac{2\pi}{3} - \pi = -\dfrac{\pi}{3}$.

Par la relation de Chasles :
$$(\overrightarrow{MM_1}, \overrightarrow{MM_2}) = (\overrightarrow{MM_1}, \overrightarrow{MG}) + (\overrightarrow{MG}, \overrightarrow{MK}) + (\overrightarrow{MK}, \overrightarrow{MM_2}) = \dfrac{\pi}{6} + (\overrightarrow{MG}, \overrightarrow{MK}) - \dfrac{\pi}{3}.$$
Les trois points sont alignés si et seulement si cet angle vaut $0 \pmod \pi$, soit $(\overrightarrow{MG}, \overrightarrow{MK}) = \dfrac{\pi}{6} \pmod \pi$.

On reconnaît un arc capable. Le point $B$ vérifie $(\overrightarrow{BG}, \overrightarrow{BK}) = \dfrac{\pi}{6}$ ($(BG)$ est une bissectrice de l'angle de $60°$ en $B$). L'ensemble des points $M$ tels que $(\overrightarrow{MG}, \overrightarrow{MK}) = \dfrac{\pi}{6} \pmod \pi$ est donc le cercle passant par $G$, $K$ et $B$, privé de $G$ et $K$. Pour $M = G$ ($M_1 = M$) et $M = K$ ($M_2 = M$), les points sont aussi alignés.

On identifie ce cercle : $(GK)$ est la médiane issue de $C$, perpendiculaire à $(AB)$ dans le triangle équilatéral. Le triangle $GKB$ est donc rectangle en $K$, et son cercle circonscrit a pour diamètre l'hypoténuse $[GB]$.

Conclusion : comme $(GK) \perp (AB)$, le triangle $GKB$ est rectangle en $K$ : **$\Gamma$ est le cercle de diamètre $[GB]$**.
