On travaille dans le repère orthonormé direct d'origine $A$ dont l'axe des abscisses est $(AB)$ et l'axe des ordonnées $(AD)$ (unité de longueur quelconque) : $A$ a pour affixe $0$, $B$ a pour affixe $a$ et $D$ a pour affixe $2ai$. Alors $C = a + 2ai$, $I = \dfrac{a}{2}$, $J = a + ai$, $K = \dfrac{a}{2} + 2ai$, $L = ai$ et $O = \dfrac{a}{2} + ai$.

**1. a)** On trace le rectangle $ABCD$, deux fois plus haut que large ($AB = a$, $AD = 2a$), puis les milieux $I, J, K, L$ des côtés et le centre $O$.

Conclusion : $L, O, J$ sont alignés sur la médiane parallèle à $(AB)$, et $I, O, K$ sur la médiane parallèle à $(AD)$.

**b)** On rappelle le critère : si $BJ = CD$ et $B \neq J$, il existe un unique déplacement qui envoie $B$ sur $C$ et $J$ sur $D$ ; c'est une rotation si son angle $\left(\overrightarrow{BJ}, \overrightarrow{CD}\right)$ n'est pas nul.

Ici $BJ = a$ (moitié de $BC = 2a$) et $CD = AB = a$, donc $BJ = CD$. On calcule l'angle avec les affixes : $\overrightarrow{BJ}$ a pour affixe $ai$ et $\overrightarrow{CD}$ a pour affixe $-a$, d'où
$$\dfrac{-a}{ai} = i = e^{i\frac{\pi}{2}}.$$
L'angle vaut $\dfrac{\pi}{2} \neq 0$ : ce déplacement est une rotation, et elle est unique.

On cherche son centre $\Omega$ d'affixe $\omega$ avec l'écriture $z' = i(z - \omega) + \omega$. La condition $r(B) = C$ donne $a + 2ai = i(a - \omega) + \omega$, soit $\omega(1 - i) = a + ai$, donc
$$\omega = \dfrac{a(1 + i)}{1 - i} = ai.$$
Le centre est $L$. Vérification : $r(J) = i(a + ai - ai) + ai = 2ai = D$.

**Réponse :** $r$ est la rotation de centre $L$ et d'angle $\dfrac{\pi}{2}$.

**2. a)** Même critère pour les isométries indirectes : si $IA = CK$ et $I \neq A$, il existe un unique antidéplacement qui envoie $I$ sur $C$ et $A$ sur $K$.

Ici $IA = \dfrac{AB}{2} = \dfrac{a}{2}$ et $CK = \dfrac{CD}{2} = \dfrac{a}{2}$.

Conclusion : $IA = CK$ et $I \neq A$, donc il existe un unique antidéplacement $g$ tel que $g(I) = C$ et $g(A) = K$.

**b)** Un antidéplacement s'écrit $z' = \alpha\bar z + \beta$ avec $|\alpha| = 1$. On utilise les deux conditions :
- $g(A) = K$ : $\beta = \dfrac{a}{2} + 2ai$ ;
- $g(I) = C$ : $\alpha\dfrac{a}{2} + \dfrac{a}{2} + 2ai = a + 2ai$, donc $\alpha = 1$.

$$g(z) = \bar z + \dfrac{a}{2} + 2ai.$$

On reconnaît la composée : $z \mapsto \bar z$ est la symétrie $s_{(AB)}$ (l'axe réel est $(AB)$), et $\dfrac{a}{2} + 2ai = z_C - z_I$ est l'affixe de $\overrightarrow{IC}$. Donc $g = t_{\overrightarrow{IC}} \circ s_{(AB)}$.

On cherche les points fixes : $z = \bar z + \dfrac{a}{2} + 2ai$. En posant $z = x + iy$, la partie réelle donne $x = x + \dfrac{a}{2}$, soit $0 = \dfrac{a}{2}$, impossible. $g$ n'a aucun point fixe ; or un antidéplacement sans point fixe est une symétrie glissante.

Conclusion : $g$ est une symétrie glissante et $g = t_{\overrightarrow{IC}} \circ s_{(AB)}$.

**c)** On utilise la propriété : si $\Delta$ est parallèle à $(AB)$ et se déduit de $(AB)$ par la translation de vecteur $\vec u$ orthogonal à $(AB)$, alors $s_{\Delta} \circ s_{(AB)} = t_{2\vec u}$.

Ici $\overrightarrow{BC}$ est orthogonal à $(AB)$. Il faut $2\vec u = \overrightarrow{BC}$, donc $\vec u = \overrightarrow{BJ}$ : $\Delta$ est l'image de $(AB)$ par $t_{\overrightarrow{BJ}}$, c'est-à-dire la parallèle à $(AB)$ passant par $J$, qui passe aussi par $O$ et $L$. **$\Delta$ est la droite $(LJ)$**.

On décompose $g$ grâce à l'indication $t_{\overrightarrow{IC}} = t_{\overrightarrow{IB}} \circ t_{\overrightarrow{BC}}$, puis on utilise $s_{(AB)} \circ s_{(AB)} = \mathrm{Id}$ :
$$g = t_{\overrightarrow{IB}} \circ t_{\overrightarrow{BC}} \circ s_{(AB)} = t_{\overrightarrow{IB}} \circ s_{(LJ)} \circ s_{(AB)} \circ s_{(AB)} = t_{\overrightarrow{IB}} \circ s_{(LJ)}.$$

Le vecteur $\overrightarrow{IB}$ est parallèle à $(AB)$, donc à $(LJ)$ : la translation et la symétrie commutent, et l'écriture est réduite.

Conclusion : c'est la **forme réduite** : $g$ est la symétrie glissante d'axe $(LJ)$ et de vecteur $\overrightarrow{IB} = \dfrac{1}{2}\overrightarrow{AB}$.

**3. a)** Deux points distincts $A \neq B$ et leurs images distinctes $C \neq L$ déterminent une unique similitude directe : il existe une unique $s$ avec $s(A) = C$ et $s(B) = L$.

On cherche son écriture $z' = mz + p$ :
- $s(A) = C$ : $p = a + 2ai$ ;
- $s(B) = L$ : $ma + a + 2ai = ai$, donc $ma = -a - ai$ et $m = -1 - i$.

$$s(z) = (-1 - i)z + a + 2ai.$$

Le rapport est $|m| = \sqrt{1 + 1} = \sqrt 2$. Pour l'angle, $-1 - i = \sqrt 2\left(-\dfrac{\sqrt 2}{2} - i\dfrac{\sqrt 2}{2}\right) = \sqrt 2\, e^{-i\frac{3\pi}{4}}$ : **rapport $\sqrt 2$, angle $-\dfrac{3\pi}{4}$**.

On calcule l'image de $J$ :
$$s(J) = (-1 - i)(a + ai) + a + 2ai = (-a - ai - ai + a) + a + 2ai = -2ai + a + 2ai = a.$$

Conclusion : $s$ a pour rapport $\sqrt 2$ et pour angle $-\dfrac{3\pi}{4}$, et $s(J) = B$.

**b)** Une similitude de rapport $k$ transforme un cercle de centre $\Omega$ et de rayon $\rho$ en un cercle de centre $s(\Omega)$ et de rayon $k\rho$.

$\Gamma_1$ a pour centre $A$ et pour rayon $AB = a$ ; son image est le cercle de centre $s(A) = C$ et de rayon $\sqrt 2\,a$. Or
$$CL = |ai - a - 2ai| = |-a - ai| = a\sqrt 2.$$

Conclusion : le cercle image est le cercle de centre $C$ passant par $L$, donc $s(\Gamma_1) = \Gamma_2$.

**4. a)** Le centre $P$ est le point fixe de $s$ : $z_P = mz_P + p$, donc
$$z_P = \dfrac{p}{1 - m} = \dfrac{a + 2ai}{2 + i} = \dfrac{a(1 + 2i)(2 - i)}{5} = a\,\dfrac{4 + 3i}{5}.$$

On calcule les distances de $P$ aux deux centres :
$$AP = a\left|\dfrac{4 + 3i}{5}\right| = a\,\dfrac{\sqrt{16 + 9}}{5} = a, \qquad CP = \left|a\dfrac{4 + 3i}{5} - a - 2ai\right| = a\left|\dfrac{-1 - 7i}{5}\right| = a\dfrac{\sqrt{50}}{5} = a\sqrt 2.$$
Donc $P \in \Gamma_1$ et $P \in \Gamma_2$.

Les deux cercles ont un autre point commun : $L$, car $AL = a$ et $CL = a\sqrt 2$. Comme $z_P \neq ai$, $P \neq L$.

Conclusion : **$P$ est le second point d'intersection de $\Gamma_1$ et $\Gamma_2$**, de coordonnées $\left(\dfrac{4a}{5} ; \dfrac{3a}{5}\right)$.

**b)** La symétrie orthogonale d'axe une droite passant par l'origine et dirigée par le complexe $w$ s'écrit $z' = \dfrac{w}{\bar w}\bar z = \dfrac{w^2}{|w|^2}\bar z$. La droite $(AC)$ passe par $A$ (origine) et est dirigée par $w = 1 + 2i$, avec $|w|^2 = 5$ et $w^2 = -3 + 4i$ :
$$z' = \dfrac{-3 + 4i}{5}\bar z.$$

Pour $L$ : $\bar z_L = -ai$, donc
$$z' = \dfrac{-3 + 4i}{5}(-ai) = \dfrac{3ai + 4a}{5} = a\dfrac{4 + 3i}{5} = z_P.$$

Conclusion : $P$ est le symétrique de $L$ par rapport à $(AC)$.

**c)** $D$ est le milieu de $[LE]$, donc $z_E = 2z_D - z_L = 4ai - ai = 3ai$.

On teste l'alignement de $B$, $P$, $E$ par le quotient :
$$\dfrac{z_P - z_B}{z_E - z_B} = \dfrac{a\frac{-1 + 3i}{5}}{a(-1 + 3i)} = \dfrac{1}{5}.$$
Ce quotient est réel, donc les vecteurs $\overrightarrow{BP}$ et $\overrightarrow{BE}$ sont colinéaires.

Conclusion : $P$, $B$, $E$ sont alignés, $P \in (BE)$.

**5. a)** $J$ est le milieu de $[LR]$, donc $z_R = 2z_J - z_L = 2a + 2ai - ai = 2a + ai$.

On calcule l'image de $L$ : $(-1 - i)(ai) = -ai - ai^2 = a - ai$, donc
$$s(L) = a - ai + a + 2ai = 2a + ai = z_R.$$

Conclusion : $s(L) = R$.

**b) i)** Comme $M \in \Gamma_1$ et $s(\Gamma_1) = \Gamma_2$, on a $M' \in \Gamma_2$.

On montre d'abord qu'un angle est constant. De $z_{M'} - z_P = m(z_M - z_P)$ on tire $z_{M'} - z_M = (m - 1)(z_M - z_P)$, puis
$$\dfrac{z_{M'} - z_M}{z_P - z_M} = 1 - m = 2 + i.$$
Ce quotient ne dépend pas de $M$ : le triangle $PMM'$ est toujours semblable à lui-même ($PM' = \sqrt 2\,PM$ et $(\overrightarrow{PM}, \overrightarrow{PM'}) = -\dfrac{3\pi}{4}$), donc l'angle $\theta_0 = (\overrightarrow{MP}, \overrightarrow{MM'})$ ne dépend pas de $M$.

On calcule $\theta_0$ avec un point particulier. Pour $M = B$ (qui est sur $\Gamma_1$), $M' = s(B) = L$, donc $\theta_0 = (\overrightarrow{BP}, \overrightarrow{BL})$.

On compare avec l'angle inscrit. $B$, $L$, $P$ et $M$ sont sur le cercle $\Gamma_1$ ; par le théorème de l'angle inscrit, $(\overrightarrow{MP}, \overrightarrow{ML}) = (\overrightarrow{BP}, \overrightarrow{BL}) = \theta_0 \pmod \pi$ (pour $M \neq L$).

Donc $(\overrightarrow{MP}, \overrightarrow{ML}) = (\overrightarrow{MP}, \overrightarrow{MM'}) \pmod \pi$ : les droites $(ML)$ et $(MM')$ font le même angle avec $(MP)$ et passent par $M$, elles sont confondues. $M$, $L$ et $M'$ sont alignés. Si $M = L$, $M' = R$ et la droite $(LR)$ passe aussi par $L$.

Conclusion : **La droite $(MM')$ passe par le point fixe $L$.**

**ii)** En appliquant deux fois $s$ autour de son centre $P$ :
$$z_{M'} - z_P = m(z_M - z_P), \qquad z_{M''} - z_P = m^2(z_M - z_P), \qquad m^2 = (-1 - i)^2 = 2i.$$

On forme le quotient qui compare $\overrightarrow{MM''}$ et $\overrightarrow{MM'}$ ; le facteur $z_M - z_P$, non nul car $M \neq P$, se simplifie :
$$\dfrac{z_{M''} - z_M}{z_{M'} - z_M} = \dfrac{(m^2 - 1)(z_M - z_P)}{(m - 1)(z_M - z_P)} = \dfrac{m^2 - 1}{m - 1} = m + 1 = -i.$$

Ce quotient a pour module $1$ et pour argument $-\dfrac{\pi}{2}$. Donc $MM'' = MM'$ et $\left(\overrightarrow{MM'}, \overrightarrow{MM''}\right) = -\dfrac{\pi}{2}$.

Conclusion : **le triangle $MM'M''$ est rectangle isocèle en $M$** (vrai pour tout $M \neq P$).

**6. a)** Par définition, un point $N$ est sur la parabole de foyer $L$ et de directrice $(BC)$ si et seulement s'il est à égale distance de $L$ et de $(BC)$. La droite $(BC)$ a pour équation $x = a$. Pour un point $N(x ; y)$ : $N \in \Gamma \iff NL = d(N, (BC)) \iff x^2 + (y - a)^2 = (x - a)^2$.

On vérifie pour les trois points :
- $A(0 ; 0)$ : $AL = a$ et $d(A, (BC)) = a$ ;
- $O\left(\dfrac{a}{2} ; a\right)$ : $OL = \dfrac{a}{2}$ et $d(O, (BC)) = \dfrac{a}{2}$ ;
- $D(0 ; 2a)$ : $DL = a$ et $d(D, (BC)) = a$.

En développant, $x^2 + (y - a)^2 = x^2 - 2ax + a^2$ donne l'équation réduite.

Conclusion : $\Gamma$ passe par $A$, $O$ et $D$. Son équation est $(y - a)^2 = -2a\left(x - \dfrac{a}{2}\right)$ : **$O$ est le sommet** et l'axe focal est $(LJ)$.

**b)** Propriété de la tangente : en un point $N$ d'une parabole, la tangente est la médiatrice du segment $[FH]$, où $F$ est le foyer et $H$ le projeté orthogonal de $N$ sur la directrice.

Pour $N = A$, le projeté de $A$ sur la directrice $(BC)$ est $H = B$. On cherche la médiatrice de $[LB]$ :
- elle passe par $A$, car $AL = AB = a$ ;
- elle passe par $J$, car $JL = JB = a$.

La parabole est symétrique par rapport à son axe $(LJ)$ ; $D$ est le symétrique de $A$ et $J$ est sur l'axe, donc la tangente en $D$ est $(DJ)$.

Conclusion : **la tangente en $A$ est la droite $(AJ)$**. Tracé : parabole de sommet $O$, tournée vers la gauche, passant par $A$ et $D$, tangente à $(AJ)$ et $(DJ)$.

**c)** Une similitude conserve les rapports de distances, donc l'image d'une parabole de foyer $F$ et de directrice $\mathcal{D}$ est la parabole de foyer $s(F)$ et de directrice $s(\mathcal{D})$.

Le foyer de $\Gamma'$ est $s(L) = R$ (question 5. a). La directrice est l'image de $(BC)$, c'est-à-dire la droite passant par $s(B)$ et $s(C)$. On a $s(B) = L$ et
$$s(C) = (-1 - i)(a + 2ai) + a + 2ai = (a - 3ai) + a + 2ai = 2a - ai.$$

La droite passant par $L(0 ; a)$ et $B(a ; 0)$ a pour équation $x + y = a$ ; le point $(2a ; -a)$ la vérifie aussi. La droite $(L\,s(C))$ est donc la droite $(LB)$.

**Réponse :** $\Gamma'$ a pour **foyer $R(2a ; a)$** et pour **directrice la droite $(LB)$**, qui passe par $L(0 ; a)$, $B(a ; 0)$ et $s(C)(2a ; -a)$, d'équation $x + y = a$.
