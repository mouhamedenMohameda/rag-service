On prend $AB$ comme unité et le repère orthonormé direct d'origine $A$ d'axe $(AB)$. Comme $\left(\overrightarrow{AB}, \overrightarrow{AC}\right) = \dfrac{\pi}{3}$ et que $ABC$ est rectangle en $B$ : $AC = \dfrac{AB}{\cos\frac{\pi}{3}} = 2$, $BC = \sqrt{3}$ (Pythagore : $BC^2=4-1$). Donc $z_A = 0$, $z_B = 1$, $z_C = 1 + i\sqrt{3}$, $z_D = i\sqrt{3}$, $z_O = \dfrac{1 + i\sqrt{3}}{2}$, et $OA = OB = OC = OD = 1$ (demi-diagonale).

$E$ : la symétrie d'axe $(AC)$, droite passant par $0$ et d'angle polaire $\dfrac\pi3$, s'écrit $z \mapsto e^{i\frac{2\pi}{3}}\bar z$, donc $z_E = e^{i\frac{2\pi}{3}} = -\dfrac{1}{2} + i\dfrac{\sqrt{3}}{2}$. $F$ est le symétrique de $O$ par rapport à $A=0$ : $z_F = -z_O = -\dfrac{1}{2} - i\dfrac{\sqrt{3}}{2}$. Enfin $z_I = \dfrac{z_O}{2}$, $z_J = \dfrac{z_O + z_D}{2} = \dfrac{1}{4} + \dfrac{3\sqrt{3}}{4}i$.

**1)** On place les points à partir des affixes ci-dessus.

Conclusion : figure : rectangle $ABCD$ avec $AB = 1$, $BC = \sqrt{3}$ ; $E$ au-dessus de $A$ à gauche, $F$ sous $A$ à gauche, $I$ et $J$ milieux de $[OA]$ et $[OD]$.

**2)** On montre que $B$, $E$, $F$ sont régulièrement répartis sur un même cercle de centre $A$, puis on confirme l'orientation par un quotient complexe.

Une symétrie axiale conserve les distances : $AE = AB = 1$, et elle double l'angle avec l'axe : $\left(\overrightarrow{AB}, \overrightarrow{AE}\right) = 2\left(\overrightarrow{AB}, \overrightarrow{AC}\right) = \dfrac{2\pi}{3}$ ; $AF = AO = 1$ et $F$ a pour argument $-\dfrac{2\pi}{3}$. Les points $B$, $E$, $F$ sont donc sur le cercle de centre $A$ de rayon $1$, aux arguments $0$, $\dfrac{2\pi}{3}$, $\dfrac{4\pi}{3}$ : le triangle $BEF$ est équilatéral.

En complexes, avec $z_E-z_B=-\dfrac32+i\dfrac{\sqrt3}2$ et $z_F-z_B=-\dfrac32-i\dfrac{\sqrt3}2$ :
$$\dfrac{z_F - z_B}{z_E - z_B} = e^{i\frac{\pi}{3}},$$
donc $BF = BE$ et $\left(\overrightarrow{BE}, \overrightarrow{BF}\right) = \dfrac{\pi}{3}$.

Conclusion : **$BEF$ est équilatéral direct**.

**3)** Quatre points sont cocycliques dès qu'ils sont à la même distance d'un même point. D'après la question précédente et le fait que $AO=1$ :

Conclusion : $AB = AE = AF = AO = 1$ : **$O$, $E$, $F$, $B$ sont sur le cercle de centre $A$ et de rayon $AB$**.

**4. a)** Pour deux points distincts et leurs images, il existe un unique antidéplacement dès que les distances sont égales. On compare donc $FA$ et $OD$ : $FA = AO = 1$ et $OD = 1$, soit $FA = OD$ et $F \neq A$.

Conclusion : il existe donc un unique antidéplacement $f$ tel que $f(F) = O$ et $f(A) = D$.

**b)** On cherche l'écriture complexe $z' = \alpha\bar z + \beta$ avec $|\alpha|=1$, puis on calcule $f\circ f$ pour reconnaître la nature de $f$.

$f(A) = D$ donne $\beta = i\sqrt{3}$ ; $f(F) = O$ donne $\alpha\left(-\dfrac{1}{2} + i\dfrac{\sqrt{3}}{2}\right) + i\sqrt{3} = \dfrac{1}{2} + i\dfrac{\sqrt{3}}{2}$, soit $\alpha\left(-\dfrac{1}{2} + i\dfrac{\sqrt{3}}{2}\right) = \dfrac{1}{2} - i\dfrac{\sqrt{3}}{2}$, donc $\alpha = -1$ :
$$f(z) = -\bar z + i\sqrt{3}.$$

On compose : $f \circ f(z) = -\overline{\left(-\bar z + i\sqrt{3}\right)} + i\sqrt{3} = z + i\sqrt3 + i\sqrt{3} = z + 2i\sqrt{3}$. $f \circ f$ est une translation de vecteur non nul, donc $f$ n'est pas une symétrie orthogonale (qui vérifierait $f\circ f=\mathrm{Id}$) : **$f$ est une symétrie glissante**.

Son vecteur est la moitié de celui de $f\circ f$, d'affixe $i\sqrt3$. $z \mapsto -\bar z$ est la symétrie d'axe la droite des imaginaires purs, c'est-à-dire $(AD)$, et $i\sqrt{3}$ est l'affixe de $\overrightarrow{AD}$, qui dirige cet axe : la translation et la symétrie commutent.

Conclusion : **Forme réduite : $f = t_{\overrightarrow{AD}} \circ s_{(AD)}$.**

**5. a)** Pour deux points distincts et deux images distinctes, il existe une unique similitude directe qui les envoie l'un sur l'autre. On vérifie : $E \neq B$ et $O \neq C$.

Conclusion : il existe une unique similitude directe $S$ telle que $S(E) = O$ et $S(B) = C$.

**b)** Pour $S(z)=az+b$, on a $a=\dfrac{z_{S(B)}-z_{S(E)}}{z_B-z_E}$ ; le rapport est $|a|$ et l'angle $\arg a$. On multiplie par le conjugué du dénominateur :
$$\dfrac{z_C - z_O}{z_B - z_E} = \dfrac{\frac{1}{2} + i\frac{\sqrt{3}}{2}}{\frac{3}{2} - i\frac{\sqrt{3}}{2}} = \dfrac{(1 + i\sqrt{3})(3 + i\sqrt{3})}{12} = \dfrac{4i\sqrt{3}}{12} = \dfrac{\sqrt{3}}{3}i.$$

Conclusion : **Rapport $\dfrac{\sqrt{3}}{3}$, angle $\dfrac{\pi}{2}$.** Ainsi, avec $b=z_C-a\,z_B$, $S(z) = \dfrac{\sqrt{3}}{3}iz + 1 + \dfrac{2\sqrt{3}}{3}i$.

**c)** Soit $\Omega$ le centre de $S$. Une similitude d'angle $\dfrac\pi2$ fait tourner tout vecteur issu de $\Omega$ d'un angle droit.

$S(E) = O$ donne $\left(\overrightarrow{\Omega E}, \overrightarrow{\Omega O}\right) = \dfrac{\pi}{2}$ : **$\Omega$ est sur le cercle de diamètre $[OE]$** ; $S(B) = C$ donne $\left(\overrightarrow{\Omega B}, \overrightarrow{\Omega C}\right) = \dfrac{\pi}{2}$ : **$\Omega$ est sur le cercle de diamètre $[BC]$**.

Le point $J$ convient : $OD = DE = OE = 1$, le triangle $ODE$ est équilatéral et sa médiane $(EJ)$ est perpendiculaire à $(OD)$ ; de même $OCD$ est équilatéral et $(CJ) \perp (OD)$. Plus précisément,
$$\dfrac{z_O - z_J}{z_E - z_J} = \dfrac{\frac{1}{4} - i\frac{\sqrt{3}}{4}}{-\frac{3}{4} - i\frac{\sqrt{3}}{4}} = \dfrac{\sqrt{3}}{3}i,$$
donc $JO = \dfrac{\sqrt{3}}{3}JE$ et $\left(\overrightarrow{JE}, \overrightarrow{JO}\right) = \dfrac{\pi}{2}$ : $J$ est le point fixe de la similitude de rapport $\dfrac{\sqrt{3}}{3}$, d'angle $\dfrac{\pi}{2}$ qui envoie $E$ sur $O$.

Conclusion : **Le centre de $S$ est $J$.** (Les deux cercles se coupent en $I$ et $J$ ; $I$ ne convient pas car $\left(\overrightarrow{IE}, \overrightarrow{IO}\right) = -\dfrac{\pi}{2}$.)

**d)** On applique l'écriture complexe de $S$ trouvée en b), avec $i^2=-1$.
$$S(z_C) = \dfrac{\sqrt{3}}{3}i(1 + i\sqrt{3}) + 1 + \dfrac{2\sqrt{3}}{3}i = \dfrac{\sqrt3}3i - 1 + 1 + \dfrac{2\sqrt3}3i = i\sqrt{3}.$$
Conclusion : **$S(C) = D$**.

$K = S(D)$ : $S(z_D) = \dfrac{\sqrt{3}}{3}i \cdot i\sqrt{3} + 1 + \dfrac{2\sqrt{3}}{3}i = -1+1+\dfrac{2\sqrt{3}}{3}i = \dfrac{2\sqrt{3}}{3}i$.

Conclusion : **$K$ est le point de $[AD]$ tel que $AK = \dfrac{2}{3}AD$** ; on le construit comme l'intersection de $(AD)$ avec la perpendiculaire à $(BD)$ en $J$ (car $\left(\overrightarrow{JD}, \overrightarrow{JK}\right) = \dfrac{\pi}{2}$ et $J\in(BD)$).

**e)** On exprime $M_n$ à l'aide du centre $J$ : chaque application de $S$ multiplie $z-z_J$ par $a=\dfrac{\sqrt3}3i$. $M_1 = S(B) = C$ et, $J$ étant le centre de $S$, $z_{M_n} - z_J = \left(\dfrac{\sqrt{3}}{3}i\right)^{n - 1}(z_C - z_J)$ pour $n \geq 1$.

Pour $n = 2021$ : $\left(\dfrac{\sqrt{3}}{3}i\right)^{2020} = \dfrac{i^{2020}}{3^{1010}} = \dfrac{1}{3^{1010}}$ car $\left(\dfrac{\sqrt3}3\right)^{2020}=\dfrac{1}{3^{1010}}$ et $i^{2020} = (i^4)^{505} = 1$. Donc
$$\overrightarrow{JM_{2021}} = \dfrac{1}{3^{1010}}\,\overrightarrow{JC}, \quad 0 < \dfrac{1}{3^{1010}} < 1,$$
ce qui place $M_{2021}$ entre $J$ et $C$ ; en conclusion :
**$M_{2021} \in [JC]$**.
