On prend $\dfrac{AB}{2}$ comme unité et le repère orthonormé direct $\left(A ; \overrightarrow{AE}, \overrightarrow{AH}\right)$. Les affixes sont alors : $z_A = 0$, $z_B = 2$, $z_C = 2 + 2i$, $z_D = 2i$, $z_O = 1 + i$, $z_E = 1$, $z_F = 2 + i$, $z_G = 1 + 2i$, $z_H = i$.

*Remarque : à la question 4. d), le sujet écrit « milieu de $[OO']$ » ; c'est une coquille pour $[A'O']$ (c'est ce milieu qui rend la question cohérente, et c'est la lecture du corrigé de référence). On traite $K$ milieu de $[A'O']$.*

**1)** On trace le carré $ABCD$ avec $[AB]$ horizontal, son centre $O$ (intersection des diagonales) et les milieux $E$, $F$, $G$, $H$ des côtés. La figure sera complétée au fil des questions.

**2. a)** On rappelle que, pour $D \neq H$, il existe une unique rotation envoyant $D$ sur $H$ et $H$ sur $O$ si et seulement si $DH = HO$ et $\overrightarrow{DH} \neq \overrightarrow{HO}$ (sinon c'est une translation).

- $DH = \dfrac{AD}{2} = \dfrac{AB}{2}$ et $HO = \dfrac{AB}{2}$ ($[HO]$ joint le milieu d'un côté au centre), donc $DH = HO$ ;
- $\overrightarrow{DH}$ est vertical et $\overrightarrow{HO}$ horizontal : ils ne sont pas égaux.

Conclusion : il existe une unique rotation $r$ telle que $r(D) = H$ et $r(H) = O$.

**b)** *Angle.* L'angle de $r$ est $\left(\overrightarrow{DH}, \overrightarrow{HO}\right)$. En complexes :

$$\dfrac{z_O - z_H}{z_H - z_D} = \dfrac{1 + i - i}{i - 2i} = \dfrac{1}{-i} = i = e^{i\pi/2}.$$

*Écriture complexe.* $r$ s'écrit $z' = iz + b$, et $r(D) = H$ donne $i \times 2i + b = i$, soit $b = 2 + i$ : $r(z) = iz + 2 + i$.

*Centre.* Le point fixe vérifie $z_I = iz_I + 2 + i$, donc

$$z_I = \dfrac{2 + i}{1 - i} = \dfrac{(2 + i)(1 + i)}{2} = \dfrac{1 + 3i}{2}.$$

C'est l'affixe du milieu de $[OD]$ : $\dfrac{(1 + i) + 2i}{2} = \dfrac{1 + 3i}{2}$. (Géométriquement, $DHOG$ est un carré et $I$ en est le centre.)

Conclusion : $r$ a pour **centre $I$, milieu de $[OD]$**, et pour **angle $\dfrac{\pi}{2}$**.

**c)** *Image de $A$.* $r(A)$ a pour affixe $i \times 0 + 2 + i = 2 + i = z_F$. Géométriquement : $H$ est le milieu de $[DA]$ et une rotation conserve les milieux, donc $r(H) = O$ est le milieu de $[H\,r(A)]$ ; ainsi $r(A)$ est le symétrique de $H$ par rapport à $O$, c'est-à-dire $F$.

*Images de $B$ et $C$.* $r$ transforme le carré direct $DABC$ en un carré direct dont deux sommets consécutifs sont $r(D) = H$ et $r(A) = F$. En complexes :

$$z_{B'} = i \times 2 + 2 + i = 2 + 3i, \qquad z_{C'} = i(2 + 2i) + 2 + i = 3i.$$

Conclusion : **$r(A) = F$** ; $HFB'C'$ est un carré direct, avec $F$ milieu de $[BB']$ et $D$ milieu de $[HC']$.

**3. a)** La composée d'une homothétie de rapport $k > 0$ et d'une rotation est une similitude directe ; les rapports se multiplient et les angles s'ajoutent. $h$ a pour rapport $\dfrac{1}{2}$ et angle $0$ ; $r$ a pour rapport $1$ et angle $\dfrac{\pi}{2}$.

*Écriture complexe.* $h(z) = 2i + \dfrac{1}{2}(z - 2i) = \dfrac{1}{2}z + i$, d'où

$$s(z) = i\left(\dfrac{1}{2}z + i\right) + 2 + i = \dfrac{i}{2}z + 1 + i.$$

Conclusion : **$s$ est une similitude directe, de rapport $\dfrac{1}{2} \times 1 = \dfrac{1}{2}$ et d'angle $0 + \dfrac{\pi}{2} = \dfrac{\pi}{2}$**.

**b)** On calcule l'image de chaque sommet en appliquant d'abord $h$ puis $r$ :

- $h(A) = H$ (milieu de $[DA]$), puis $r(H) = O$ : $s(A) = O$ ;
- $h(B) = O$ (milieu de $[DB]$), puis $r(O) = G$ (car $i(1 + i) + 2 + i = 1 + 2i$) : $s(B) = G$ ;
- $h(C) = G$ (milieu de $[DC]$), puis $r(G) = D$ (car $i(1 + 2i) + 2 + i = 2i$) : $s(C) = D$ ;
- $h(D) = D$, puis $r(D) = H$ : $s(D) = H$.

Conclusion : **l'image du carré $ABCD$ est le carré $OGDH$.**

**4. a)** *Affixe du centre.* $\Omega$ est le point fixe de $s$ :

$$z_\Omega = \dfrac{1 + i}{1 - \frac{i}{2}} = \dfrac{2(1 + i)}{2 - i} = \dfrac{2(1 + i)(2 + i)}{5} = \dfrac{2 + 6i}{5}.$$

*Appartenance aux cercles.* L'angle de $s$ est $\dfrac{\pi}{2}$ : pour tout point $M \neq \Omega$,

$$\left(\overrightarrow{\Omega M}, \overrightarrow{\Omega\,s(M)}\right) = \dfrac{\pi}{2}.$$

Le triangle $\Omega M\,s(M)$ est donc rectangle en $\Omega$, et $\Omega$ est sur le cercle de diamètre $[M\,s(M)]$. On applique ceci avec $s(A) = O$, $s(B) = G$, $s(C) = D$ et $s(D) = H$.

Conclusion : **$\Omega$ appartient aux cercles de diamètres $[AO]$, $[BG]$, $[CD]$ et $[DH]$**.

**b)** *Image de $\Gamma$.* $\Gamma$ est le cercle de centre $A$ et de rayon $A\Omega$. Une similitude transforme un cercle en un cercle, de centre l'image du centre. Comme $s(A) = O$ et $s(\Omega) = \Omega$, $s(\Gamma)$ est le cercle de centre $O$ passant par $\Omega$, c'est-à-dire $\Gamma'$ : **$s(\Gamma) = \Gamma'$**.

*Cocyclicité.* $T$ et $\Omega$ sont sur $\Gamma$ et sur $\Gamma'$, donc $A\Omega = AT$ et $O\Omega = OT$ : $(AO)$ est la médiatrice de $[\Omega T]$. La symétrie d'axe $(AO)$ échange $\Omega$ et $T$ et fixe $A$ et $O$ ; elle change les angles orientés en leurs opposés. Comme $\left(\overrightarrow{\Omega A}, \overrightarrow{\Omega O}\right) = \dfrac{\pi}{2}$ (car $s(A) = O$), on obtient

$$\left(\overrightarrow{TA}, \overrightarrow{TO}\right) = -\dfrac{\pi}{2}.$$

$\Omega$ et $T$ voient donc tous deux $[AO]$ sous un angle droit : ils sont sur le cercle de diamètre $[AO]$. (En complexes, $(AO)$ est la droite $y = x$ et $z_T = \dfrac{6 + 2i}{5}$.)

Conclusion : **$\Omega$, $A$, $O$ et $T$ sont cocycliques**.

**c)** On a $M' = s(M) \in s(\Gamma) = \Gamma'$. On utilise le **théorème de l'angle inscrit** (modulo $\pi$) dans chacun des deux cercles :

- dans $\Gamma$ : $2\left(\overrightarrow{TM}, \overrightarrow{T\Omega}\right) = \left(\overrightarrow{AM}, \overrightarrow{A\Omega}\right)$ ;
- dans $\Gamma'$ : $2\left(\overrightarrow{T\Omega}, \overrightarrow{TM'}\right) = \left(\overrightarrow{O\Omega}, \overrightarrow{OM'}\right)$.

$s$ transforme $A$, $\Omega$, $M$ en $O$, $\Omega$, $M'$ et conserve les angles orientés : $\left(\overrightarrow{O\Omega}, \overrightarrow{OM'}\right) = \left(\overrightarrow{A\Omega}, \overrightarrow{AM}\right)$. En additionnant les deux égalités (relation de Chasles) :

$$2\left(\overrightarrow{TM}, \overrightarrow{TM'}\right) = \left(\overrightarrow{AM}, \overrightarrow{A\Omega}\right) + \left(\overrightarrow{A\Omega}, \overrightarrow{AM}\right) = 0 \pmod{2\pi},$$

donc $\left(\overrightarrow{TM}, \overrightarrow{TM'}\right) = 0 \pmod \pi$.

Conclusion : **$M$, $M'$ et $T$ sont alignés**.

**d)** *Image de $A'$.* $A'$ est le symétrique de $\Omega$ par rapport à $A$ ; une similitude conserve les milieux, donc $s(A')$ est le symétrique de $s(\Omega) = \Omega$ par rapport à $s(A) = O$, c'est-à-dire **$s(A') = O'$**.

*L'application « milieu ».* Soit $\sigma$ qui à $M$ associe le milieu $J$ de $[M\,s(M)]$. Comme $z' - z_\Omega = \dfrac{i}{2}(z - z_\Omega)$ pour $s$ :

$$z_J - z_\Omega = \dfrac{1}{2}\Big[(z - z_\Omega) + (z' - z_\Omega)\Big] = \dfrac{1}{2}\left(1 + \dfrac{i}{2}\right)(z - z_\Omega) = \dfrac{2 + i}{4}(z - z_\Omega).$$

$\sigma$ est donc la similitude directe de centre $\Omega$ et de rapport $\dfrac{\sqrt{5}}{4}$. Elle envoie $M$ sur $J$ et $A'$ sur le milieu $K$ de $[A'O']$.

*Nature du triangle.* Le triangle $\Omega JK$ est l'image par $\sigma$ du triangle $\Omega MA'$. Celui-ci est rectangle en $M$, car $[\Omega A']$ est un diamètre de $\Gamma$ et $M \in \Gamma$. Une similitude conserve les angles, donc **le triangle $\Omega JK$ est rectangle en $J$**.

*Lieu de $J$.* $K$ est fixe et $\widehat{\Omega JK}$ est droit : $J$ appartient au cercle de diamètre $[\Omega K]$. Plus précisément, $J = \sigma(M)$ décrit l'image par $\sigma$ de $\Gamma$ privé de $\Omega$ et $T$, c'est-à-dire le cercle de diamètre $[\Omega K]$ privé de $\sigma(\Omega) = \Omega$ et de $\sigma(T)$. Or

$$z_{\sigma(T)} = \dfrac{2 + 6i}{5} + \dfrac{2 + i}{4} \times \dfrac{4 - 4i}{5} = \dfrac{2 + 6i}{5} + \dfrac{(2 + i)(1 - i)}{5} = \dfrac{2 + 6i + 3 - i}{5} = 1 + i,$$

donc $\sigma(T) = O$.

Conclusion : **le lieu de $J$ est le cercle de diamètre $[\Omega K]$ privé de $\Omega$ et de $O$** (avec $z_K = \dfrac{3 - i}{5}$).
