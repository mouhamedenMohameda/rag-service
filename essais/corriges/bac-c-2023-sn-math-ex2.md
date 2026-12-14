On prend $AB$ comme unité, repère orthonormé direct d'origine $A$ d'axe $(AB)$. $ABD$ est rectangle en $B$ avec un angle de $\dfrac{\pi}{3}$ en $A$, donc $AD = \dfrac{AB}{\cos\frac\pi3} = 2$ et $BD = \sqrt{3}$ : $z_A = 0$, $z_B = 1$, $z_D = 1 + i\sqrt{3}$, $z_O = \dfrac{1}{2} + i\dfrac{\sqrt{3}}{2}$.

$(BD)$ est la droite $x = 1$ ; la symétrie d'axe $(BD)$ s'écrit $z \mapsto 2 - \bar z$, d'où $z_C = \dfrac{3}{2} + i\dfrac{\sqrt{3}}{2}$. $z_E = 2z_O - z_B = i\sqrt{3}$, $z_F = 2z_O - z_C = -\dfrac{1}{2} + i\dfrac{\sqrt{3}}{2}$.

$OA = OB = OC = OD = OE = OF = 1$ : les six points sont sur le cercle de centre $O$ de rayon $1$, et $ABCDEF$ est un hexagone régulier (triangles équilatéraux $OAB$, $OBC$, …). $z_G = \dfrac{3}{4} + i\dfrac{\sqrt{3}}{4}$, $z_H = 1 + i\dfrac{\sqrt{3}}{2}$, $z_I = \dfrac{3}{4} + i\dfrac{3\sqrt{3}}{4}$, $z_J = \dfrac{1}{4} + i\dfrac{3\sqrt{3}}{4}$, $z_K = i\dfrac{\sqrt{3}}{2}$.

**1)** On trace le triangle $ABD$, puis on place les points à l'aide des affixes ci-dessus ; on remarque l'hexagone régulier.

Conclusion : figure : l'hexagone régulier $ABCDEF$ de centre $O$ et les milieux $G$, $H$, $I$, $J$, $K$ des rayons $[OB]$, $[OC]$, $[OD]$, $[OE]$, $[OF]$.

**2)** Une homothétie qui envoie $A$ sur $I$ et $B$ sur $J$ vérifie $\overrightarrow{IJ} = k\,\overrightarrow{AB}$, où $k$ est son rapport ; on calcule donc $\overrightarrow{IJ}$, puis on cherche le centre.

$\overrightarrow{IJ} = \dfrac{1}{2}\overrightarrow{DE}$ (droite des milieux dans $ODE$) et $\overrightarrow{DE} = \overrightarrow{BA}$ ($E$ et $D$ symétriques de $B$ et $A$ par rapport à $O$). Donc $\overrightarrow{IJ} = -\dfrac{1}{2}\overrightarrow{AB}$ : **le rapport de $h$ est $-\dfrac{1}{2}$**.

$O$, $A$, $I$ sont alignés avec $\overrightarrow{OI} = \dfrac12\overrightarrow{OD} = -\dfrac{1}{2}\overrightarrow{OA}$ et de même $\overrightarrow{OJ} = -\dfrac{1}{2}\overrightarrow{OB}$ : $O$ est le point fixe.

Conclusion : **$h$ est l'homothétie de centre $O$ et de rapport $-\dfrac{1}{2}$**.

**3)** Un déplacement envoyant $A$ sur $B$ et $G$ sur $H$ existe et est unique si $AG=BH$ ; c'est une rotation si son angle n'est pas nul. On compare les distances et on calcule l'angle.

$AG = BH = \dfrac{\sqrt{3}}{2}$ (médianes des triangles équilatéraux $OAB$ et $OBC$ de côté $1$) et
$$\dfrac{z_H - z_B}{z_G - z_A} = \dfrac{i\frac{\sqrt{3}}{2}}{\frac{3}{4} + i\frac{\sqrt{3}}{4}} = e^{i\frac{\pi}{3}} \neq 1.$$

Il existe donc une seule rotation $r$ telle que $r(A) = B$ et $r(G) = H$, d'**angle $\dfrac{\pi}{3}$**. Pour le centre : $OA = OB$ et $\left(\overrightarrow{OA}, \overrightarrow{OB}\right) = \dfrac{\pi}{3}$ ; de même $OG = OH$ et $\left(\overrightarrow{OG}, \overrightarrow{OH}\right) = \dfrac{\pi}{3}$.

Conclusion : **$r$ est la rotation de centre $O$ et d'angle $\dfrac{\pi}{3}$**.

**4. a)** Un antidéplacement est déterminé de façon unique par deux points distincts et leurs images, à distances égales.

Conclusion : $AO = 1 = FE$ (côté de l'hexagone) et $A \neq O$ : il existe un unique antidéplacement $f$ tel que $f(A) = F$ et $f(O) = E$.

**b)** On cherche l'écriture $f(z) = \alpha\bar z + \beta$ avec $|\alpha|=1$, puis on calcule $f\circ f$.

$f(A)=F$ donne $\beta = z_F$ ; $f(O)=E$ donne $\alpha\bar z_O = z_E - z_F = \dfrac{1}{2} + i\dfrac{\sqrt{3}}{2} = z_O$, donc $\alpha = \dfrac{z_O}{\bar z_O} = e^{i\frac{2\pi}{3}}$.

$f \circ f(z) = \alpha\overline{\alpha\bar z + \beta} + \beta = z + \alpha\bar\beta + \beta = z + \dfrac{1}{2} + i\dfrac{\sqrt{3}}{2}$ : $f \circ f$ est la translation de vecteur $\overrightarrow{AO} \neq \vec 0$, donc $f$ n'est pas une symétrie orthogonale : **$f$ est une symétrie glissante**, de vecteur $\vec u = \dfrac{1}{2}\overrightarrow{AO}$.

Son axe passe par le milieu de $[A\,f(A)] = [AF]$ et par le milieu $J$ de $[O\,f(O)] = [OE]$, et il est dirigé par $\vec u$ : c'est la parallèle à $(AD)$ passant par $J$, qui contient aussi $K$ ($\overrightarrow{KJ} = \dfrac{1}{4} + i\dfrac{\sqrt{3}}{4} = \dfrac{1}{2}\overrightarrow{AO}$).

Conclusion : **Forme réduite : $f = t_{\overrightarrow{KJ}} \circ s_{(KJ)}$.**

**5. a)** Deux similitudes directes de même centre se composent en une similitude directe de ce centre, de rapport le produit des rapports et d'angle la somme des angles. L'homothétie de rapport $-\dfrac12$ est une similitude de rapport $\dfrac12$ et d'angle $\pi$.

$S = h \circ r$ est donc la similitude directe de centre $O$, de rapport $\dfrac{1}{2} \times 1 = \dfrac{1}{2}$ et d'angle $\pi + \dfrac{\pi}{3} = \dfrac{4\pi}{3} = -\dfrac{2\pi}{3} \pmod{2\pi}$.

Conclusion : **$S$ : centre $O$, rapport $\dfrac{1}{2}$, angle $-\dfrac{2\pi}{3}$.**

**b)** On compose $S$ avec elle-même trois fois : rapport élevé au cube, angle multiplié par $3$.

$S^3$ a pour centre $O$, pour rapport $\left(\dfrac{1}{2}\right)^3 = \dfrac{1}{8}$ et pour angle $3 \times \left(-\dfrac{2\pi}{3}\right) = -2\pi \equiv 0$ : **$S^3$ est l'homothétie de centre $O$ et de rapport $\dfrac{1}{8}$**.

On utilise ensuite le critère de divisibilité par $3$ : $20062023$ a pour somme des chiffres $2+0+0+6+2+0+2+3=15$, il est divisible par $3$ : $20062023 = 3 \times 6687341$.

Conclusion : $S^{20062023} = \left(S^3\right)^{6687341}$ est **l'homothétie de centre $O$ et de rapport $\left(\dfrac{1}{8}\right)^{6687341} > 0$**.
