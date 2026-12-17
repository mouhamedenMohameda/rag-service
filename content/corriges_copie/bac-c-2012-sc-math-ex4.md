On prend $a$ comme unité et le repère orthonormé direct $\left(A ; \overrightarrow{AB}, \overrightarrow{AD}\right)$ : $z_A = 0$, $z_B = 1$, $z_C = 1 + i$, $z_D = i$. La symétrie d'axe $(AD)$ (l'axe des ordonnées) s'écrit $z \mapsto -\bar z$, d'où $z_E = -1 + i$ et $z_F = -1$. Le triangle $DBG$ étant équilatéral direct, $z_G = z_D + e^{i\frac{\pi}{3}}(z_B - z_D) = \dfrac{1 + \sqrt{3}}{2}(1 + i)$. Enfin $z_I = \dfrac{1 + i}{2}$ et $z_J = \dfrac{-1 + i}{2}$. On note que $ADEF$ est un carré direct de centre $J$.

**1. a)** On trace les carrés $ABCD$ et $FADE$, accolés le long de $[AD]$, le triangle équilatéral $DBG$ construit sur la diagonale $[DB]$ du côté de $C$, et les centres $I$ (de $ABCD$) et $J$ (de $FADE$). La figure sera complétée au fil des questions.

**b)** *Existence et unicité.* Il existe une unique rotation envoyant $D$ sur $G$ et $F$ sur $B$ dès que $DF = GB$, $D \neq F$, et que l'angle $\left(\overrightarrow{DF}, \overrightarrow{GB}\right)$ n'est pas nul.

- $DF$ est la diagonale du carré $FADE$ : $DF = \sqrt{2}\,a$ ; $GB = DB = \sqrt{2}\,a$ (triangle équilatéral). Donc $DF = GB$.
- En complexes :

$$\dfrac{z_B - z_G}{z_F - z_D} = e^{i\frac{\pi}{6}} \neq 1.$$

Il existe donc une unique rotation $r_1$, **d'angle $\dfrac{\pi}{6}$**.

*Centre.* $r_1(z) = e^{i\frac{\pi}{6}}z + b_1$ ; en résolvant $r_1(D) = G$ puis en cherchant le point fixe, on trouve pour centre l'affixe $i(2 + \sqrt{3})$.

Conclusion : $r_1$ a pour angle $\dfrac{\pi}{6}$ et pour **centre le point $\Omega_1$ de la demi-droite $[AD)$ tel que $A\Omega_1 = (2 + \sqrt{3})a$**.

**c)** *Angle.* L'angle de $r_2$ est $\left(\overrightarrow{GB}, \overrightarrow{EA}\right)$ :

$$\dfrac{z_A - z_E}{z_B - z_G} = e^{i\frac{\pi}{3}},$$

donc **l'angle est $\dfrac{\pi}{3}$**.

*Centre.* Le centre $\omega_2$ vérifie $\omega_2 B = \omega_2 A$ et $\left(\overrightarrow{\omega_2 B}, \overrightarrow{\omega_2 A}\right) = \dfrac{\pi}{3}$ : le triangle $\omega_2 BA$ est isocèle en $\omega_2$ avec un angle au sommet de $\dfrac{\pi}{3}$, donc équilatéral, et direct.

Conclusion : **le centre de $r_2$ est le point $\omega_2$ tel que $AB\omega_2$ soit équilatéral, situé sous $(AB)$**, d'affixe $\dfrac{1}{2} - i\dfrac{\sqrt{3}}{2}$.

**d)** *Images.* $r(D) = r_2\big(r_1(D)\big) = r_2(G) = E$ et $r(F) = r_2\big(r_1(F)\big) = r_2(B) = A$.

*Nature.* La composée de deux rotations d'angles $\dfrac{\pi}{6}$ et $\dfrac{\pi}{3}$ est un déplacement d'angle $\dfrac{\pi}{6} + \dfrac{\pi}{3} = \dfrac{\pi}{2} \neq 0$, donc une rotation d'angle $\dfrac{\pi}{2}$.

*Centre.* Dans le carré direct $FADE$ de centre $J$, on a $JD = JE$, $JF = JA$, et les angles $\left(\overrightarrow{JD}, \overrightarrow{JE}\right)$ et $\left(\overrightarrow{JF}, \overrightarrow{JA}\right)$ valent $\dfrac{\pi}{2}$. La rotation de centre $J$ et d'angle $\dfrac{\pi}{2}$ envoie donc $D$ sur $E$ et $F$ sur $A$ ; par unicité, c'est $r$.

Conclusion : $r(D) = E$, $r(F) = A$, et **$r$ est la rotation de centre $J$ et d'angle $\dfrac{\pi}{2}$** ; $r(z) = i(z + 1)$.

**2. a)** $h$ est une similitude directe de rapport $\dfrac{1}{2}$ et d'angle $0$ ; $r$ est une similitude directe de rapport $1$ et d'angle $\dfrac{\pi}{2}$. Leur composée est une similitude directe ; les rapports se multiplient et les angles s'ajoutent.

*Écriture complexe.* $h(z) = 1 + \dfrac{1}{2}(z - 1) = \dfrac{1}{2}z + \dfrac{1}{2}$, donc

$$s(z) = \dfrac{1}{2}\,i(z + 1) + \dfrac{1}{2} = \dfrac{i}{2}z + \dfrac{1 + i}{2}.$$

Conclusion : **$s$ est une similitude directe de rapport $\dfrac{1}{2}$ et d'angle $\dfrac{\pi}{2}$**.

**b)** *Deux images utiles.*

- $r(E) = F$ ($E$ et $F$ sont deux sommets consécutifs du carré direct $FADE$ de centre $J$), puis $h(F) = A$ ($A$ est le milieu de $[BF]$) : **$s(E) = A$** ;
- $r(A) = D$, puis $h(D) = I$ ($I$ est le milieu de $[BD]$) : **$s(A) = I$**.

*Cercles.* L'angle de $s$ vaut $\dfrac{\pi}{2}$, donc pour tout point $M \neq \Omega$, $\left(\overrightarrow{\Omega M}, \overrightarrow{\Omega\,s(M)}\right) = \dfrac{\pi}{2}$ : le triangle $\Omega M\,s(M)$ est rectangle en $\Omega$. Ainsi $\left(\overrightarrow{\Omega E}, \overrightarrow{\Omega A}\right) = \dfrac{\pi}{2}$ et $\left(\overrightarrow{\Omega A}, \overrightarrow{\Omega I}\right) = \dfrac{\pi}{2}$.

Conclusion : **$\Omega$ appartient au cercle $\Gamma_1$ de diamètre $[AE]$ et au cercle $\Gamma_2$ de diamètre $[AI]$.**

**c)** $s \circ s$ est la similitude de centre $\Omega$, de rapport $\dfrac{1}{4}$ et d'angle $\pi$ : c'est l'homothétie de centre $\Omega$ et de rapport $-\dfrac{1}{4}$. Or $s \circ s(E) = s(A) = I$, donc

$$\overrightarrow{\Omega I} = -\dfrac{1}{4}\overrightarrow{\Omega E}, \quad \text{soit} \quad \overrightarrow{\Omega E} + 4\,\overrightarrow{\Omega I} = \vec 0.$$

Par définition du barycentre, $\Omega = \text{bar}\{(E, 1) ; (I, 4)\}$. En complexes :

$$z_\Omega = \dfrac{z_E + 4z_I}{5} = \dfrac{-1 + i + 2 + 2i}{5} = \dfrac{1 + 3i}{5}.$$

Conclusion : **$\alpha = 1$, $\beta = 4$** ; $\Omega$ est sur $[EI]$ avec $I\Omega = \dfrac{1}{5}IE$.

**3. a)** On rappelle que, si $F_1F_2 < 2\ell$, l'ensemble des points $M$ tels que $MF_1 + MF_2 = 2\ell$ est l'ellipse de foyers $F_1$, $F_2$ et de grand axe $2\ell$. Ici $AE$ est la diagonale du carré $FADE$, donc $AE = \sqrt{2}\,a < 2a$.

*$D \in \Gamma$* : $DA = a$ (côté de $ABCD$) et $DE = a$ (côté de $FADE$), donc $DA + DE = 2a$.

Conclusion : $\Gamma$ est **l'ellipse de foyers $A$ et $E$ et de grand axe $2a$**, et **$D \in \Gamma$**.

**b)** *Éléments.* Le centre est le milieu $J$ de $[AE]$. Le demi-grand axe vaut $a$ et la demi-distance focale $c = \dfrac{AE}{2} = \dfrac{\sqrt{2}}{2}a$. Le demi-petit axe vaut

$$b = \sqrt{a^2 - c^2} = \sqrt{a^2 - \dfrac{a^2}{2}} = \dfrac{\sqrt{2}}{2}a.$$

*Sommets.* Le petit axe est porté par la médiatrice $(DF)$ de $[AE]$, et $JD = JF = \dfrac{\sqrt{2}}{2}a = b$ : les sommets du petit axe sont $D$ et $F$. Les sommets du grand axe sont les deux points de $(AE)$ à la distance $a$ de $J$, d'affixes $\dfrac{-1 + i}{2}\left(1 \pm \sqrt{2}\right)$.

Conclusion : **axes de longueurs $2a$ (grand axe, porté par $(AE)$) et $\sqrt{2}\,a$ (petit axe, porté par $(DF)$)** ; sommets $D$, $F$ et les deux points ci-dessus ; **excentricité $e = \dfrac{c}{a} = \dfrac{\sqrt{2}}{2}$.**

**c)** Une similitude de rapport $k$ multiplie les distances par $k$ ; elle transforme donc l'ellipse de foyers $A$, $E$ et de grand axe $2a$ en l'ellipse de foyers $s(A)$, $s(E)$ et de grand axe $2a \times \dfrac{1}{2} = a$. Avec $s(A) = I$ et $s(E) = A$ :

Conclusion : **$\Gamma'$ est l'ensemble des points $M$ tels que $MA + MI = a$**, l'ellipse de foyers $A$ et $I$. Son centre est $s(J)$, milieu de $[AI]$ ; son excentricité est encore $\dfrac{\sqrt{2}}{2}$ (une similitude conserve les rapports de distances) ; les sommets de son petit axe sont $s(D)$ et $s(F)$, milieux respectifs de $[AD]$ et $[AB]$. On construit $\Gamma$ et $\Gamma'$ à partir de leurs sommets.
