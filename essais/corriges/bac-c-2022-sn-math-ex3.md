On prend $AB$ comme unité, repère orthonormé direct d'origine $A$ d'axe $(AB)$, $w = e^{i\frac{\pi}{3}}$ : $z_A = 0$, $z_B = 1$, $z_C = w = \dfrac{1}{2} + i\dfrac{\sqrt{3}}{2}$, $z_O = \dfrac{z_A+z_B+z_C}{3} = \dfrac{1 + w}{3} = \dfrac{1}{2} + i\dfrac{\sqrt{3}}{6}$.

La symétrie d'axe $(AC)$ (droite passant par $0$ d'angle polaire $\dfrac\pi3$) s'écrit $z \mapsto w^2\bar z$, donc $z_D = w^2\bar z_O = \dfrac{\sqrt{3}}{3}i$. $z_I = \dfrac{1}{2}$, $z_J = \dfrac{3}{4} + i\dfrac{\sqrt{3}}{4}$, $z_K = \dfrac{1}{4} + i\dfrac{\sqrt{3}}{4}$.

**1)** On construit le triangle sur $[AB]$ horizontal, puis les points définis par les affixes ci-dessus.

Conclusion : figure : triangle équilatéral $ABC$ ($[AB]$ horizontal), son centre $O$, $D$ symétrique de $O$ par rapport à $(AC)$ (à l'extérieur du triangle, du côté de $(AC)$ opposé à $B$), et les milieux $I$, $J$, $K$.

**2. a)** Un déplacement est déterminé de façon unique par deux points distincts et leurs images, dès que les distances sont égales. On compare donc $BO$ et $CD$.

$BO = CO$ ($O$ centre du triangle, équidistant des sommets) et $CO = CD$ (symétrie d'axe $(AC)$, $C$ sur l'axe) : $BO = CD$, avec $B \neq O$.

Conclusion : il existe donc un unique déplacement $f$ tel que $f(B) = C$ et $f(O) = D$.

**b)** L'angle du déplacement se lit sur le quotient $\dfrac{z_D - z_C}{z_O - z_B}$ ; s'il est différent de $1$, ce n'est pas une translation. Avec $z_D-z_C=-\dfrac12-i\dfrac{\sqrt3}6$ et $z_O-z_B=-\dfrac12+i\dfrac{\sqrt3}6$ (nombres conjugués) :
$$\dfrac{z_D - z_C}{z_O - z_B} = \dfrac{-\frac{1}{2} - i\frac{\sqrt{3}}{6}}{-\frac{1}{2} + i\frac{\sqrt{3}}{6}} = w.$$

$\overrightarrow{BO} \neq \overrightarrow{CD}$, donc $f$ n'est pas une translation : **$f$ est une rotation d'angle $\dfrac{\pi}{3}$**. Son écriture est $f(z) = wz + b$, et $f(B) = C$ donne $w + b = w$, $b = 0$ ; le point fixe est $0$.

Conclusion : **$f$ est la rotation de centre $A$ et d'angle $\dfrac{\pi}{3}$** (en effet $AB = AC$ et $(\overrightarrow{AB}, \overrightarrow{AC}) = \dfrac{\pi}{3}$).

**c)** On décompose $f$ et la translation en produits de symétries axiales choisis pour qu'une symétrie commune se simplifie.

Soit $d$ la perpendiculaire à $(AB)$ en $A$. L'angle de $(AC)$ à $d$ vaut $\dfrac{\pi}{2} - \dfrac{\pi}{3} = \dfrac{\pi}{6}$, donc $f = s_d \circ s_{(AC)}$ (rotation de centre $A$ d'angle $2 \times \dfrac{\pi}{6}$). La translation de vecteur $\overrightarrow{AB}$ s'écrit $t_{\overrightarrow{AB}} = s_{d'} \circ s_d$, où $d'$ est l'image de $d$ par la translation de vecteur $\dfrac{1}{2}\overrightarrow{AB}$ : c'est la médiatrice de $[AB]$, c'est-à-dire $(CI)$. Comme $s_d\circ s_d=\mathrm{Id}$ :
$$t_{\overrightarrow{AB}} \circ f = s_{(CI)} \circ s_d \circ s_d \circ s_{(AC)} = s_{(CI)} \circ s_{(AC)}.$$

$(AC)$ et $(CI)$ se coupent en $C$ et l'angle de $(CA)$ à $(CI)$ vaut $\dfrac{\pi}{6}$ (la hauteur $(CI)$ est aussi bissectrice de l'angle de $60°$ en $C$).

Conclusion : **$t_{\overrightarrow{AB}} \circ f$ est la rotation de centre $C$ et d'angle $\dfrac{\pi}{3}$**. (Vérification : $z \mapsto wz + 1$ fixe $\dfrac{1}{1 - w} = w = z_C$.)

**3. a)** Un antidéplacement est déterminé de façon unique par deux points distincts et leurs images, à distances égales. $K$ et $J$ étant des milieux de côtés de longueur $1$ : $AK = \dfrac{1}{2} = CJ$ et $A \neq K$.

Conclusion : il existe un unique antidéplacement $g$ tel que $g(A) = C$ et $g(K) = J$.

**b)** On cherche l'écriture $g(z) = \alpha\bar z + \beta$ avec $|\alpha|=1$, puis on calcule $g\circ g$.

$g(A)=C$ donne $\beta = w$, et $g(K)=J$ donne $\alpha\bar z_K + w = z_J$, soit $\alpha\left(\dfrac{1}{4} - i\dfrac{\sqrt{3}}{4}\right) = z_J-w = \dfrac{1}{4} - i\dfrac{\sqrt{3}}{4}$, donc $\alpha = 1$ :
$$g(z) = \bar z + \dfrac{1}{2} + i\dfrac{\sqrt{3}}{2}.$$

$g \circ g(z) = \overline{\bar z+w}+w = z + \bar w + w = z + 1$ : $g \circ g$ est la translation de vecteur $\overrightarrow{AB} \neq \vec 0$, donc $g$ n'est pas une symétrie orthogonale : **$g$ est une symétrie glissante**, de vecteur $\vec u = \dfrac{1}{2}\overrightarrow{AB} = \overrightarrow{AI}$. Son axe contient les milieux de $[A\,g(A)] = [AC]$ et de $[K\,g(K)] = [KJ]$ : $K$ et le milieu de $[KJ]$, c'est-à-dire la droite $(KJ)$ (d'équation $y = \dfrac{\sqrt{3}}{4}$).

Conclusion : **Forme réduite : $g = t_{\overrightarrow{AI}} \circ s_{(KJ)}$.**

**4. a)** On calcule l'image de $O$ en enchaînant $f$ puis $h$. $S(O) = h(f(O)) = h(D)$ : l'homothétie de centre $B$ et de rapport $\dfrac12$ envoie $D$ sur le milieu de $[BD]$, d'affixe $\dfrac{1}{2}\left(1 + \dfrac{\sqrt{3}}{3}i\right) = \dfrac{1}{2} + i\dfrac{\sqrt{3}}{6} = z_O$.

Conclusion : **$S(O) = O$.**

La composée d'une rotation et d'une homothétie de rapport positif est une similitude directe : rapport $1\times\dfrac12$ et angle $\dfrac\pi3+0$. $S = h \circ f$ est une similitude directe de rapport $\dfrac{1}{2}$ et d'angle $\dfrac{\pi}{3}$, qui fixe $O$.

Conclusion : **$S$ est la similitude directe de centre $O$, de rapport $\dfrac{1}{2}$ et d'angle $\dfrac{\pi}{3}$**.

**b)** On compose $S$ trois fois : rapports multipliés, angles additionnés. $S \circ S \circ S$ est la similitude de centre $O$, de rapport $\left(\dfrac12\right)^3=\dfrac{1}{8}$ et d'angle $3\times\dfrac\pi3=\pi$, c'est-à-dire l'homothétie de centre $O$ et de rapport $-\dfrac{1}{8}$. Donc $\overrightarrow{OM_{n+3}} = -\dfrac{1}{8}\overrightarrow{OM_n}$.

Conclusion : **$\left(\overrightarrow{OM_n}, \overrightarrow{OM_{n+3}}\right) = \pi$** (les $M_n$ sont distincts de $O$ puisque $M_0 = A \neq O$ et que $S$ fixe seulement $O$).

Par récurrence, $\overrightarrow{OM_{3k}} = \left(-\dfrac{1}{8}\right)^k\overrightarrow{OA}$. $2022 = 3 \times 674$ et $674$ est pair, donc
$$\overrightarrow{OM_{2022}} = \left(-\dfrac{1}{8}\right)^{674}\overrightarrow{OA} = \dfrac{1}{8^{674}}\,\overrightarrow{OA}, \quad 0 < \dfrac{1}{8^{674}} < 1 :$$
**$M_{2022} \in [OA]$**.
