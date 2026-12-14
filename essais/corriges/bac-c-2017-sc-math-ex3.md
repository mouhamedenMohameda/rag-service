On note $a = AB$ ; alors $BC = 2a$. Repère orthonormé direct d'origine $A$, d'axes $(AB)$ et $(AD)$ : $z_A = 0$, $z_B = a$, $z_C = a + 2ai$, $z_D = 2ai$, $z_E = a + ai$, $z_F = ai$, $z_O = \dfrac{a + ai}{2}$, $z_I = 2a$.

**1. a)** On trace le rectangle avec $(AB)$ horizontale, puis on place les points définis par l'énoncé.

Conclusion : figure : rectangle $ABCD$ deux fois plus haut que large ; $E$ et $F$ milieux de $[BC]$ et $[AD]$ ($ABEF$ et $FECD$ sont des carrés de côté $a$) ; $O$ centre du carré $ABEF$ ; $I$ symétrique de $A$ par rapport à $B$.

**b)** On rappelle le critère : si $AE = ED$, $A \neq E$ et $\overrightarrow{AE} \neq \overrightarrow{ED}$, il existe un unique déplacement envoyant $A$ sur $E$ et $E$ sur $D$, et c'est une rotation.

$AE$ et $ED$ sont les diagonales des carrés $ABEF$ et $FECD$, de côté $a$ : $AE = ED = a\sqrt 2$. Elles ne sont pas parallèles, donc $\overrightarrow{AE} \neq \overrightarrow{ED}$. Il existe donc une unique rotation $r$ telle que $r(A) = E$ et $r(E) = D$.

L'angle est $(\overrightarrow{AE}, \overrightarrow{ED})$, que l'on lit sur le quotient des affixes :
$$\dfrac{z_D - z_E}{z_E - z_A} = \dfrac{-a + ai}{a + ai} = \dfrac{(-1 + i)(1 - i)}{2} = i.$$
Donc **angle $\dfrac{\pi}{2}$**.

Centre : $r(z) = iz + b$ avec $r(A) = E$ : $b = a + ai$. Le point fixe vérifie $\omega = i\omega + a + ai$, d'où
$$\omega = \dfrac{a + ai}{1 - i} = \dfrac{(a + ai)(1 + i)}{2} = ai = z_F.$$

Conclusion : $r$ est la rotation d'angle $\dfrac{\pi}{2}$ et **le centre de $r$ est $F$** (en effet $FA = FE = FD = a$ et $(\overrightarrow{FA}, \overrightarrow{FE}) = \dfrac{\pi}{2}$).

**c)** On écrit d'abord les équations des trois axes : $(AE)$ est la droite $y = x$, $(BF)$ la droite $x + y = a$ et $(DE)$ la droite $x + y = 2a$. Rappel : la symétrie d'axe $y = x$ échange les coordonnées, et la symétrie d'axe $x + y = c$ envoie $(x;y)$ sur $(c - y ; c - x)$.

On suit les images de $A$ et de $B$ à travers les trois symétries, de droite à gauche :
- $f(A)$ : $s_{(AE)}(A) = A$, $s_{(BF)}(A) = E$ (symétrique de $(0 ; 0)$ par rapport à $x + y = a$), $s_{(DE)}(E) = E$ car $E \in (DE)$. **$f(A) = E$.**
- $f(B)$ : $s_{(AE)}(B) = F$, $s_{(BF)}(F) = F$, $s_{(DE)}(F) = C$ (symétrique de $(0 ; a)$ par rapport à $x + y = 2a$ : $(a ; 2a)$). **$f(B) = C$.**

Nature de $f$ : $f$ est la composée de trois symétries orthogonales : c'est un antidéplacement, d'écriture $z' = \alpha\bar z + \beta$. $f(A) = E$ donne $\beta = a + ai$ ; $f(B) = C$ donne $\alpha a + a + ai = a + 2ai$, donc $\alpha = i$ :
$$f(z) = i\bar z + a + ai.$$

Points fixes : avec $z = x + iy$, on a $i\bar z = y + ix$, et $x + iy = y + ix + a + ai$ donne $x = y + a$ et $y = x + a$, d'où $x = x + 2a$, impossible. Un antidéplacement sans point fixe est une **symétrie glissante**.

Forme réduite : on calcule $f \circ f$, qui est la translation de vecteur $2\vec u$ :
$$f \circ f(z) = i\,\overline{i\bar z + a + ai} + a + ai = i(-iz + a - ai) + a + ai = z + 2a + 2ai.$$
Donc le vecteur est $\vec u = a + ai = \overrightarrow{AE}$. Et $t_{-\vec u} \circ f(z) = i\bar z$, qui est la symétrie d'axe la droite $y = x$, c'est-à-dire $(AE)$. Le vecteur $\overrightarrow{AE}$ dirige bien cet axe.

Conclusion : $f(A) = E$, $f(B) = C$, et **$f = t_{\overrightarrow{AE}} \circ s_{(AE)}$** : symétrie glissante d'axe $(AE)$ et de vecteur $\overrightarrow{AE}$.

**2. a)** Deux points distincts et leurs images distinctes déterminent une unique similitude directe : $O \neq E$ et $E \neq B$, donc il existe une unique similitude directe $s$ telle que $s(O) = E$ et $s(E) = B$.

Le rapport et l'angle se lisent sur le quotient $\dfrac{z_{s(E)} - z_{s(O)}}{z_E - z_O}$ :
$$\dfrac{z_B - z_E}{z_E - z_O} = \dfrac{-ai}{\frac{a + ai}{2}} = \dfrac{-2i}{1 + i} = \dfrac{-2i(1 - i)}{2} = -1 - i.$$
Or $-1 - i = \sqrt 2\,e^{-i\frac{3\pi}{4}}$.

Conclusion : **rapport $|-1 - i| = \sqrt 2$, angle $-\dfrac{3\pi}{4}$.** Écriture : $s(z) = (-1 - i)z + a + 2ai$ (car $s(O) = (-1 - i)\dfrac{a + ai}{2} + a + 2ai = -ai + a + 2ai = z_E$).

**b)** Le centre est le point fixe : $z_\Omega = (-1 - i)z_\Omega + a + 2ai$, donc
$$z_\Omega = \dfrac{a + 2ai}{1 - (-1 - i)} = \dfrac{a(1 + 2i)}{2 + i} = \dfrac{a(1 + 2i)(2 - i)}{5} = a\,\dfrac{4 + 3i}{5}.$$

Pour montrer qu'un point est sur un cercle, on compare sa distance au centre avec le rayon.

$\Gamma_1$ a pour centre $J$, milieu de $[EF]$ ($z_J = \dfrac{a}{2} + ai$) et pour rayon $\dfrac{a}{2}$ : $\Omega J = a\left|\dfrac{4 + 3i}{5} - \dfrac{1}{2} - i\right| = a\dfrac{|3 - 4i|}{10} = \dfrac{a}{2}$, donc $\Omega \in \Gamma_1$.

$\Gamma_2$ a pour centre $K$, milieu de $[EI]$ ($z_K = \dfrac{3a}{2} + \dfrac{ai}{2}$) et pour rayon $\dfrac{EI}{2} = \dfrac{a\sqrt 2}{2}$ : $\Omega K = a\left|\dfrac{4 + 3i}{5} - \dfrac{3}{2} - \dfrac{i}{2}\right| = a\dfrac{|-7 + i|}{10} = \dfrac{a\sqrt{50}}{10} = \dfrac{a\sqrt 2}{2}$, donc $\Omega \in \Gamma_2$.

Conclusion : construction : $\Gamma_1$ et $\Gamma_2$ passent tous deux par $E$ (extrémité commune des deux diamètres) ; **$\Omega$ est le second point d'intersection de $\Gamma_1$ et $\Gamma_2$**.

**3. a)** On calcule l'image de $J$ avec l'écriture complexe de $s$ :
$$s(J) = (-1 - i)\left(\dfrac{a}{2} + ai\right) + a + 2ai = \dfrac{a}{2} - \dfrac{3ai}{2} + a + 2ai = \dfrac{3a}{2} + \dfrac{ai}{2} = z_K.$$
Donc $s(J) = K$.

Une similitude de rapport $k$ transforme un cercle de centre $J$ et de rayon $\rho$ en un cercle de centre $s(J)$ et de rayon $k\rho$.

Conclusion : $s(J) = K$, et $s(\Gamma_1)$ est le cercle de centre $s(J) = K$ et de rayon $\sqrt 2 \times \dfrac{a}{2} = \dfrac{a\sqrt 2}{2}$ : c'est $\Gamma_2$.

**b)** D'après a), $M' = s(M) \in \Gamma_2$. Le triangle $\Omega MM'$ est semblable à lui-même pour tout $M$ ($\Omega M' = \sqrt 2\,\Omega M$, $(\overrightarrow{\Omega M}, \overrightarrow{\Omega M'}) = -\dfrac{3\pi}{4}$), donc l'angle $\theta_0 = (\overrightarrow{M\Omega}, \overrightarrow{MM'})$ ne dépend pas de $M$.

On calcule $\theta_0$ avec un point particulier : $O$ est sur $\Gamma_1$ ($JO = \dfrac{a}{2}$) et $s(O) = E$, donc $\theta_0 = (\overrightarrow{O\Omega}, \overrightarrow{OE})$.

On compare avec l'angle inscrit : pour $M \in \Gamma_1$, $M \neq E$, le théorème de l'angle inscrit dans $\Gamma_1$ (qui contient $O$, $\Omega$, $E$, $M$) donne $(\overrightarrow{M\Omega}, \overrightarrow{ME}) = (\overrightarrow{O\Omega}, \overrightarrow{OE}) = \theta_0 \pmod \pi$. Les droites $(ME)$ et $(MM')$ font donc le même angle avec $(M\Omega)$ : $M$, $E$, $M'$ sont alignés. Si $M = E$, $M' = s(E) = B$ et la droite $(EB)$ passe par $E$.

Conclusion : **La droite $(MM')$ passe par le point fixe $E$.**

**c)** On combine les deux propriétés de $M'$ : il est sur $\Gamma_2$ (question a) et sur la droite $(ME)$ (question b).

Conclusion : construction de $M'$ : pour $M \in \Gamma_1$ distinct de $E$ et de $\Omega$, on trace la droite $(ME)$ ; $M'$ est sur cette droite et sur $\Gamma_2$. **$M'$ est donc le second point d'intersection de $(ME)$ avec $\Gamma_2$** (si $(ME)$ est tangente à $\Gamma_2$ en $E$, ce qui arrive pour $M = O$, alors $M' = E$). Pour $M = E$, $M' = s(E) = B$.

**4. a)** Le sommet d'une parabole est le point de l'axe focal à égale distance du foyer et de la directrice. Le projeté orthogonal de $E$ sur la directrice $(AD)$ est $F$ (car $(EF) \perp (AD)$).

Conclusion : le sommet est le milieu du foyer $E$ et de son projeté $F$ sur la directrice $(AD)$ : **le sommet de $(P)$ est $J$**, milieu de $[EF]$. L'axe focal est $(EF)$.

**b)** Par définition, un point est sur $(P)$ s'il est à la même distance du foyer $E$ et de la directrice $(AD)$. On vérifie pour $B$ et $C$ ; leurs distances à $(AD)$ sont $AB$ et $CD$, car $(AB)$ et $(CD)$ sont perpendiculaires à $(AD)$.

Conclusion : $BE = a$ et $d(B, (AD)) = AB = a$ ; $CE = a$ et $d(C, (AD)) = CD = a$. Donc $B \in (P)$ et $C \in (P)$.

**c)** Propriété : la tangente en un point $N$ de $(P)$ est la médiatrice de $[EH]$, où $H$ est le projeté de $N$ sur la directrice. Pour trouver une médiatrice, il suffit d'en connaître deux points équidistants des extrémités.

Conclusion :
- En $B$ : $H = A$ ; la médiatrice de $[AE]$ passe par $B$ ($BA = BE = a$) et par $F$ ($FA = FE = a$) : **tangente $(BF)$**.
- En $C$ : $H = D$ ; la médiatrice de $[DE]$ passe par $C$ ($CD = CE = a$) et par $F$ ($FD = FE = a$) : **tangente $(CF)$**.

**d)** On raisonne sur le foyer d'une telle parabole. Si une parabole de directrice $(AD)$ et de foyer $\Phi$ passe par $B$ et $C$, alors $\Phi B = d(B, (AD)) = a$ et $\Phi C = d(C, (AD)) = a$.

Le point $\Phi$ est donc sur les deux cercles de centres $B$ et $C$ et de rayon $a$. Comme $BC = 2a$, la somme des rayons égale la distance des centres : ces cercles sont tangents en $E$, milieu de $[BC]$, et n'ont pas d'autre point commun. Donc $\Phi = E$.

Conclusion : la directrice et le foyer étant fixés, la parabole est unique : c'est $(P)$.
