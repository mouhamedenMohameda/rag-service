Pour calculer, on traduit la figure en nombres complexes. On prend $a$ comme unité de longueur, repère orthonormé direct d'origine $A$, d'axes $(AB)$ et $(AD)$ : $z_A = 0$, $z_B = 1$, $z_C = 1 + i$, $z_D = i$, $z_O = \dfrac{1 + i}{2}$ (milieu de $[AC]$), $z_G = \dfrac{1}{2}$.

$AEFG$ est un carré direct : on passe de $\overrightarrow{AE}$ à $\overrightarrow{AG}$ par une rotation d'angle $\dfrac{\pi}{2}$, donc $z_G - z_A = i(z_E - z_A)$, d'où $z_E = -\dfrac{i}{2}$ et $z_F = z_E + z_G = \dfrac{1}{2} - \dfrac{i}{2}$ (le petit carré est sous $[AG]$).

**1. a)** On trace d'abord le grand carré, puis le petit carré, dont le sens direct impose la position sous $[AB]$.

Conclusion : figure : carré $ABCD$ ($[AB]$ horizontal, $C$ et $D$ au-dessus), $O$ son centre, $G$ milieu de $[AB]$ et le carré $AEFG$ de côté $\dfrac{a}{2}$ sous $[AG]$.

**b)** Une rotation transformant un segment en un autre existe et est unique dès que les deux segments ont la même longueur (non nulle) et que l'on n'a pas affaire à une translation. Ici $[OB]$ doit avoir pour image $[AO]$. Les diagonales du carré se coupent en leur milieu et ont même longueur : $OB = AO = \dfrac{a\sqrt 2}{2}$ et $O \neq B$ ; de plus $\overrightarrow{OB} \neq \overrightarrow{AO}$ (ces vecteurs ne sont pas égaux, ce n'est pas une translation).

Conclusion : il existe une unique rotation $r$ telle que $r(O) = A$ et $r(B) = O$.

**c)** L'angle de $r$ est celui du couple $\left(\overrightarrow{OB}, \overrightarrow{AO}\right)$ ; on le lit sur le quotient des affixes :
$$\dfrac{z_O - z_A}{z_B - z_O} = \dfrac{\frac{1 + i}{2}}{\frac{1 - i}{2}} = \dfrac{(1 + i)^2}{2} = i.$$
D'où l'**angle $\dfrac{\pi}{2}$**. On écrit $r(z) = iz + b$ ; la condition $r(O) = A$ donne $b = -i\dfrac{1 + i}{2} = \dfrac{1 - i}{2}$. Le centre est le point fixe : $z = iz + b \iff z = \dfrac{b}{1 - i} = \dfrac{1}{2} = z_G$.

Conclusion : **$r$ est la rotation de centre $G$ et d'angle $\dfrac{\pi}{2}$** (en effet $GO = GA = GB$ et $(GO) \perp (AB)$).

**d)** Un antidéplacement s'écrit $z' = \alpha\bar z + \beta$ avec $|\alpha| = 1$. On traduit les deux conditions $g(B) = E$ et $g(O) = G$ (avec $\bar z_B = 1$, $\bar z_O = \dfrac{1 - i}{2}$) :
$$\alpha + \beta = -\dfrac{i}{2}, \qquad \alpha\dfrac{1 - i}{2} + \beta = \dfrac{1}{2}.$$
En soustrayant, $\alpha\dfrac{1 + i}{2} = -\dfrac{1 + i}{2}$, donc $\alpha = -1$ et $\beta = 1 - \dfrac{i}{2}$ :
$$g(z) = -\bar z + 1 - \dfrac{i}{2}.$$

Un antidéplacement sans point fixe est une symétrie glissante. Points fixes : $x + iy = -x + iy + 1 - \dfrac{i}{2}$ donnerait $y = y - \dfrac{1}{2}$ en partie imaginaire : impossible. $g$ est une **symétrie glissante**.

Forme réduite : on sépare la partie réelle et la partie imaginaire de $\beta$. $z \mapsto -\bar z + 1$ est la symétrie d'axe la droite $x = \dfrac{1}{2}$, c'est-à-dire **$(GO)$** (médiatrice de $[AB]$), et $-\dfrac{i}{2}$ est l'affixe de $\overrightarrow{AE}$, vecteur directeur de $(GO)$.

Conclusion : **forme réduite : $g = t_{\overrightarrow{AE}} \circ s_{(GO)}$.**

**2. a)** Deux couples de points distincts $(C, B)$ et $(F, E)$ définissent une unique similitude directe. $C \neq B$ et $F \neq E$ : il existe une unique similitude directe $s$ telle que $s(C) = F$ et $s(B) = E$.

Rapport et angle se lisent sur le quotient $\dfrac{z_E - z_F}{z_B - z_C}$ :
$$\dfrac{z_E - z_F}{z_B - z_C} = \dfrac{-\frac{1}{2}}{-i} = -\dfrac{i}{2}.$$
Donc **rapport $\dfrac{1}{2}$, angle $-\dfrac{\pi}{2}$** ; $s(z) = -\dfrac{i}{2}z + c$ avec $s(B) = E$ : $-\dfrac{i}{2} + c = -\dfrac{i}{2}$, donc $c = 0$ et $s(z) = -\dfrac{i}{2}z$.

Conclusion : $s$ a pour rapport $\dfrac{1}{2}$ et pour angle $-\dfrac{\pi}{2}$, et s'écrit $s(z) = -\dfrac{i}{2}z$.

**b)** On calcule l'image de chaque sommet avec $s(z) = -\dfrac{i}{2}z$ : $s(A) = 0 = A$, $s(B) = E$, $s(C) = -\dfrac{i}{2}(1 + i) = \dfrac{1 - i}{2} = F$, $s(D) = -\dfrac{i}{2} \times i = \dfrac{1}{2} = G$.

Conclusion : **l'image du carré $ABCD$ est le carré $AEFG$.** $s(A) = A$ : **le centre de $s$ est $A$**.

**3. a)** La composée de deux similitudes directes est une similitude directe : les rapports se multiplient et les angles s'additionnent. $r^{-1}$ a pour rapport $1$ et pour angle $-\dfrac{\pi}{2}$. $h = s \circ r^{-1}$ est une similitude directe de rapport $\dfrac{1}{2}$ et d'angle $-\dfrac{\pi}{2} - \dfrac{\pi}{2} = -\pi$.

Une similitude directe d'angle $\pi$ est une homothétie de rapport négatif.

Conclusion : **$h$ est une homothétie de rapport $-\dfrac{1}{2}$**.

**b)** On écrit $h$ en complexes, avec $r^{-1}(z) = \dfrac{z - \frac{1}{2}}{i} + \dfrac{1}{2}$ (rotation de centre $G$ et d'angle $-\dfrac{\pi}{2}$) :
$$h(z) = -\dfrac{i}{2}\left(\dfrac{z - \frac{1}{2}}{i} + \dfrac{1}{2}\right), \quad \text{soit} \quad h(z) = -\dfrac{1}{2}z + \dfrac{1 - i}{4}.$$

Le centre est le point fixe : $z_I = \dfrac{\frac{1 - i}{4}}{1 + \frac{1}{2}} = \dfrac{1 - i}{6}$. On compare avec le barycentre : $\dfrac{z_O + 2z_E}{3} = \dfrac{\frac{1 + i}{2} - i}{3} = \dfrac{1 - i}{6}$.

Conclusion : **$I = \text{bar}\{(O, 1) ; (E, 2)\}$**, situé sur $[OE]$ au tiers en partant de $E$.

**c)** On relie $M'$ et $M''$ grâce à $h$ : comme $r^{-1}(M') = M$, on a $M'' = s(M) = s \circ r^{-1}(M') = h(M')$. Or une homothétie de centre $I$ envoie tout point sur la droite qui le joint à $I$.

Conclusion : $M'' = h(M')$ ; $h$ est une homothétie de centre $I$, donc $I$, $M'$ et $h(M') = M''$ sont alignés : **lorsque $M' \neq M''$, la droite $(M'M'')$ passe par le point fixe $I$**.

**4. a)** Le nouveau repère a pour origine $G$ ; $\overrightarrow{GB}$ et $\overrightarrow{GO}$ ont pour longueur $\dfrac{a}{2}$ et sont orthogonaux. Dans le repère $\left(G ; \overrightarrow{GB}, \overrightarrow{GO}\right)$ (orthonormé, d'unité $\dfrac{a}{2}$), le point d'affixe $z$ a pour coordonnées $X = 2\left(\text{Re}(z) - \dfrac{1}{2}\right)$ et $Y = 2\,\text{Im}(z)$ :
$$O(0 ; 1), \quad E(-1 ; -1), \quad I\left(-\dfrac{2}{3} ; -\dfrac{1}{3}\right), \quad F(0 ; -1).$$

Conclusion : $(OF)$ est l'axe $X = 0$, donc le projeté de $I$ est **$J\left(0 ; -\dfrac{1}{3}\right)$**.

**b)** Une hyperbole a pour centre le milieu de ses foyers et pour axe focal la droite des foyers. Les foyers $O(0 ; 1)$ et $F(0 ; -1)$ ont pour milieu $G$ : centre $G$, axe focal $(GO)$, $c = 1$. $J$ est sur l'axe focal, c'est donc un sommet : $a' = GJ = \dfrac{1}{3}$, et $b'^2 = c^2 - a'^2 = 1 - \dfrac{1}{9} = \dfrac{8}{9}$.

Conclusion :
$$\Gamma : \dfrac{Y^2}{\frac{1}{9}} - \dfrac{X^2}{\frac{8}{9}} = 1, \quad \text{soit} \quad 9Y^2 - \dfrac{9}{8}X^2 = 1.$$

**c)** On lit les éléments sur l'équation réduite (axe focal vertical) : sommets en $(0 ; \pm a')$, asymptotes $Y = \pm\dfrac{a'}{b'}X$, excentricité $\dfrac{c}{a'}$, avec $b' = \dfrac{2\sqrt 2}{3}$.

Conclusion : **sommets** : $J\left(0 ; -\dfrac{1}{3}\right)$ et $J'\left(0 ; \dfrac{1}{3}\right)$. **Asymptotes** : $Y = \pm\dfrac{a'}{b'}X = \pm\dfrac{1/3}{2\sqrt 2/3}X$, soit $Y = \dfrac{\sqrt 2}{4}X$ et $Y = -\dfrac{\sqrt 2}{4}X$. **Excentricité** : $e = \dfrac{c}{a'} = 3$.

**d)** On s'appuie sur les éléments de c) pour tracer la courbe dans le repère de centre $G$.

Conclusion : construction : on place $G$, les foyers $O$ et $F$, les sommets $J$ et $J'$, on trace les asymptotes passant par $G$, puis les deux branches, qui passent par $J$ et $J'$ et s'ouvrent vers le haut et vers le bas en se rapprochant des asymptotes.
