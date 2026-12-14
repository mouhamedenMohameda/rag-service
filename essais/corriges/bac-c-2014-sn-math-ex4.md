**Partie A**

Pour les calculs, on utilise le repère orthonormé direct d'origine $A$ tel que $z_B = a$ et $z_D = ia$ ; il est direct car le carré $ABCD$ est direct. On a alors $z_C = a + ia$, $z_O = \dfrac{z_A + z_C}{2} = \dfrac{a}{2}(1 + i)$, $z_K = \dfrac{z_C + z_D}{2} = \dfrac{a}{2} + ia$ et $z_L = \dfrac{z_D + z_A}{2} = \dfrac{ia}{2}$.

**1)** On trace le carré direct $ABCD$, son centre $O$ (intersection des diagonales), les milieux $K$ de $[CD]$ et $L$ de $[DA]$. On complétera la figure avec le point $P$ et les droites $(BL)$ et $(AK)$.

**2)** On montre d'abord l'existence d'un unique déplacement, puis on l'identifie par son écriture complexe.

Longueurs : dans le triangle $ADK$, rectangle en $D$, de côtés $AD = a$ et $DK = \dfrac{a}{2}$, le théorème de Pythagore donne $AK = \sqrt{a^2 + \dfrac{a^2}{4}} = \dfrac{a\sqrt{5}}{2}$. De même, dans le triangle $BAL$, rectangle en $A$, $BL = \dfrac{a\sqrt{5}}{2}$. Donc $AK = BL$, avec $A \neq K$ : il existe un unique déplacement $r$ tel que $r(A) = B$ et $r(K) = L$.

Écriture complexe : un déplacement s'écrit $z' = qz + b$ avec $|q| = 1$, et $q = \dfrac{z_L - z_B}{z_K - z_A}$ :
$$q = \dfrac{\frac{ia}{2} - a}{\frac{a}{2} + ia} = \dfrac{i - 2}{1 + 2i} = \dfrac{(i - 2)(1 - 2i)}{5} = \dfrac{i + 2 - 2 + 4i}{5} = i.$$

Comme $q = i \neq 1$, ce déplacement est une rotation, d'angle $\arg(i) = \dfrac{\pi}{2}$. La condition $r(A) = B$ donne $i \times 0 + b = a$, donc $b = a$ et $r : z' = iz + a$.

Le centre est le point fixe : $z = iz + a$, d'où
$$z = \dfrac{a}{1 - i} = \dfrac{a(1 + i)}{2} = z_O.$$

Conclusion : **$r$ est la rotation de centre $O$ et d'angle $\dfrac{\pi}{2}$.**

**3. a)** On utilise la propriété : si $D \neq B$ et $L \neq O$, il existe une unique similitude directe qui transforme $D$ en $L$ et $B$ en $O$. Les deux conditions sont vérifiées.

Le rapport et l'angle sont le module et un argument de
$$q_1 = \dfrac{z_O - z_L}{z_B - z_D} = \dfrac{\frac{a}{2} + \frac{ia}{2} - \frac{ia}{2}}{a - ia} = \dfrac{\frac{a}{2}}{a(1 - i)} = \dfrac{1}{2(1 - i)} = \dfrac{1 + i}{4}.$$
On écrit $\dfrac{1 + i}{4} = \dfrac{\sqrt{2}}{4}\left(\dfrac{\sqrt{2}}{2} + i\dfrac{\sqrt{2}}{2}\right) = \dfrac{\sqrt{2}}{4}e^{i\frac{\pi}{4}}$.

Écriture complète : $f_1(z) = q_1 z + b_1$, et $f_1(B) = O$ donne $b_1 = z_O - q_1 a = \dfrac{a}{2}(1 + i) - \dfrac{a}{4}(1 + i) = \dfrac{a}{4}(1 + i)$. Donc
$$f_1(z) = \dfrac{1 + i}{4}z + \dfrac{a}{4}(1 + i).$$

Conclusion : $f_1$ a pour **rapport $\dfrac{\sqrt{2}}{4}$ et pour angle $\dfrac{\pi}{4}$.**

**b)** On calcule d'abord l'affixe du centre $P$, point fixe de $f_1$ :
$$z = \dfrac{1 + i}{4}z + \dfrac{a(1 + i)}{4} \iff z\,\dfrac{3 - i}{4} = \dfrac{a(1 + i)}{4} \iff z = \dfrac{a(1 + i)}{3 - i}.$$
On multiplie par le conjugué $3 + i$ :
$$z_P = \dfrac{a(1 + i)(3 + i)}{10} = \dfrac{a(3 + i + 3i - 1)}{10} = \dfrac{a(1 + 2i)}{5}.$$

*Cercle de diamètre $[AB]$* : son centre est le milieu de $[AB]$, d'affixe $\dfrac{a}{2}$, et son rayon vaut $\dfrac{a}{2}$. On calcule la distance :
$$z_P - \dfrac{a}{2} = \dfrac{2a + 4ia - 5a}{10} = \dfrac{a(-3 + 4i)}{10}, \quad \text{de module} \quad \dfrac{a\sqrt{9 + 16}}{10} = \dfrac{5a}{10} = \dfrac{a}{2}.$$
Donc $P$ est sur ce cercle.

*Cercle de diamètre $[OD]$* : son centre est le milieu de $[OD]$, d'affixe $\dfrac{z_O + z_D}{2} = \dfrac{a}{4} + \dfrac{3ia}{4}$, et son rayon vaut $\dfrac{OD}{2} = \dfrac{1}{2} \times \dfrac{a\sqrt{2}}{2} = \dfrac{a\sqrt{2}}{4}$. On calcule :
$$z_P - \dfrac{a}{4} - \dfrac{3ia}{4} = \dfrac{4a + 8ia - 5a - 15ia}{20} = \dfrac{a(-1 - 7i)}{20}, \quad \text{de module} \quad \dfrac{a\sqrt{50}}{20} = \dfrac{5a\sqrt{2}}{20} = \dfrac{a\sqrt{2}}{4}.$$
Donc $P$ est aussi sur ce cercle.

Ces deux cercles passent par $O$ : les diagonales du carré sont perpendiculaires, donc l'angle $\widehat{AOB}$ est droit et $O$ est sur le cercle de diamètre $[AB]$ ; et $O$ est une extrémité de $[OD]$. Ils se coupent donc en $O$ et en $P$.

*Droites $(BL)$ et $(AK)$* : on vérifie que $P$ appartient à chacune.
- $z_B + \dfrac{4}{5}(z_L - z_B) = a + \dfrac{4}{5}\left(\dfrac{ia}{2} - a\right) = \dfrac{a}{5} + \dfrac{2ia}{5} = z_P$ : donc $\overrightarrow{BP} = \dfrac{4}{5}\overrightarrow{BL}$ et $P \in (BL)$.
- $\dfrac{2}{5}z_K = \dfrac{2}{5}\left(\dfrac{a}{2} + ia\right) = \dfrac{a}{5} + \dfrac{2ia}{5} = z_P$ : donc $\overrightarrow{AP} = \dfrac{2}{5}\overrightarrow{AK}$ et $P \in (AK)$.

Les droites $(AK)$ et $(BL)$ ne sont pas parallèles : la rotation $r$ d'angle $\dfrac{\pi}{2}$ envoie $(AK)$ sur $(BL)$, donc elles sont perpendiculaires. Elles ont donc un unique point commun.

Conclusion : **le centre de $f_1$ est le point $P$ d'affixe $\dfrac{a}{5}(1 + 2i)$** ; il est sur les cercles de diamètres $[AB]$ et $[OD]$ (leur point commun autre que $O$), et **$P$ est le point d'intersection des droites $(BL)$ et $(AK)$.**

**4. a)** On calcule le coefficient de $f_2$, qui transforme $B$ en $D$ et $O$ en $L$ :
$$q_2 = \dfrac{z_L - z_D}{z_O - z_B} = \dfrac{\frac{ia}{2} - ia}{\frac{a}{2}(1 + i) - a} = \dfrac{-\frac{ia}{2}}{\frac{a}{2}(-1 + i)} = \dfrac{-i}{-1 + i}.$$
On multiplie par le conjugué $-1 - i$ :
$$q_2 = \dfrac{-i(-1 - i)}{2} = \dfrac{i + i^2}{2} = \dfrac{-1 + i}{2} = \dfrac{\sqrt{2}}{2}e^{i\frac{3\pi}{4}}.$$

La condition $f_2(B) = D$ donne $b_2 = ia - \dfrac{-1 + i}{2}a = \dfrac{a}{2}(1 + i)$, donc $f_2(z) = \dfrac{-1 + i}{2}z + \dfrac{a}{2}(1 + i)$.

Conclusion : $f_2$ a pour **rapport $\dfrac{\sqrt{2}}{2}$ et pour angle $\dfrac{3\pi}{4}$.**

**b)** On vérifie que $P$ est invariant par $f_2$ :
$$f_2(z_P) = \dfrac{-1 + i}{2} \cdot \dfrac{a(1 + 2i)}{5} + \dfrac{a(1 + i)}{2}.$$
On développe $(-1 + i)(1 + 2i) = -1 - 2i + i - 2 = -3 - i$, donc
$$f_2(z_P) = \dfrac{a(-3 - i)}{10} + \dfrac{a(5 + 5i)}{10} = \dfrac{a(2 + 4i)}{10} = \dfrac{a(1 + 2i)}{5} = z_P.$$

La similitude $f_2$ n'est pas une translation, car $q_2 \neq 1$ : elle a un unique point fixe, son centre.

Conclusion : **le centre de $f_2$ est $P$**, comme celui de $f_1$.

**5. a)** La composée de deux similitudes directes est une similitude directe, dont le coefficient est le produit des coefficients :
$$q_1 q_2 = \dfrac{1 + i}{4} \times \dfrac{-1 + i}{2} = \dfrac{(1 + i)(-1 + i)}{8} = \dfrac{-1 + i - i + i^2}{8} = -\dfrac{2}{8} = -\dfrac{1}{4}.$$
Le rapport vaut $\dfrac{\sqrt{2}}{4} \times \dfrac{\sqrt{2}}{2} = \dfrac{1}{4}$ et l'angle vaut $\dfrac{\pi}{4} + \dfrac{3\pi}{4} = \pi$. Le coefficient est un réel différent de $1$ : $h$ est une homothétie de rapport $-\dfrac{1}{4}$.

Son centre est son point fixe : $f_2(P) = P$ et $f_1(P) = P$, donc $h(P) = P$.

Conclusion : **$h$ est l'homothétie de centre $P$ et de rapport $-\dfrac{1}{4}$.**

Barycentre : $h(B) = f_1(f_2(B)) = f_1(D) = L$. Par définition de l'homothétie,
$$\overrightarrow{PL} = -\dfrac{1}{4}\overrightarrow{PB}, \quad \text{donc} \quad \overrightarrow{PB} + 4\overrightarrow{PL} = \vec{0}.$$

Conclusion : **$P = \mathrm{bar}\{(B, 1) ; (L, 4)\}$**, soit $\beta = 1$ et $\gamma = 4$ (ou tout couple proportionnel, de somme non nulle).

**b)** D'après 3. b), $z_P = \dfrac{2}{5}z_K$, c'est-à-dire $\overrightarrow{AP} = \dfrac{2}{5}\overrightarrow{AK}$. On cherche une relation de la forme $\alpha\overrightarrow{PA} + \lambda\overrightarrow{PK} = \vec{0}$. Avec la relation de Chasles, $\overrightarrow{PK} = \overrightarrow{AK} - \overrightarrow{AP}$ :
$$3\overrightarrow{PA} + 2\overrightarrow{PK} = -3\overrightarrow{AP} + 2\left(\overrightarrow{AK} - \overrightarrow{AP}\right) = 2\overrightarrow{AK} - 5\overrightarrow{AP} = 2\overrightarrow{AK} - 2\overrightarrow{AK} = \vec{0}.$$

Conclusion : **$P = \mathrm{bar}\{(A, 3) ; (K, 2)\}$**, soit $\alpha = 3$ et $\lambda = 2$ (ou tout couple proportionnel).

**Partie B**

On se place dans le repère orthonormé $\left(A ; \dfrac{1}{a}\overrightarrow{AB}, \dfrac{1}{a}\overrightarrow{AD}, \dfrac{1}{a}\overrightarrow{AE}\right)$. Les plans ont pour équations : $(ABCD)$ : $z = 0$ ; $(AEHD)$ : $x = 0$ ; $(ABFE)$ : $y = 0$ ; $(DCGH)$ : $y = a$.

**1)** On utilise la propriété : la composée de deux réflexions de plans perpendiculaires est le demi-tour (rotation d'angle $\pi$) dont l'axe est la droite d'intersection des deux plans.

Les plans $(ABCD)$ et $(AEHD)$ sont perpendiculaires (deux faces adjacentes du cube) et se coupent suivant la droite $(AD)$.

Vérification en coordonnées : $s_2 : (x, y, z) \mapsto (-x, y, z)$ et $s_1 : (x, y, z) \mapsto (x, y, -z)$, donc
$$r = s_1 \circ s_2 : (x, y, z) \mapsto (-x, y, -z).$$
Les points fixes vérifient $x = 0$ et $z = 0$ : ce sont exactement les points de l'axe des ordonnées, c'est-à-dire la droite $(AD)$.

Conclusion : **$r$ est le demi-tour d'axe $(AD)$.**

**2)** On utilise la propriété : la composée de deux réflexions de plans parallèles est une translation, de vecteur égal au double du vecteur qui va du premier plan au second, orthogonalement.

Les plans $(DCGH)$ et $(ABFE)$ sont parallèles (faces opposées du cube), à la distance $a$ l'un de l'autre.

En coordonnées : $s_4 : (x, y, z) \mapsto (x, 2a - y, z)$ et $s_3 : (x, y, z) \mapsto (x, -y, z)$. Donc
$$t = s_3 \circ s_4 : (x, y, z) \mapsto (x, -(2a - y), z) = (x, y - 2a, z).$$
C'est la translation de vecteur de coordonnées $(0, -2a, 0)$. Comme $\overrightarrow{DA}$ a pour coordonnées $(0, -a, 0)$, ce vecteur est $2\overrightarrow{DA}$.

Conclusion : **$t$ est la translation de vecteur $2\overrightarrow{DA}$.**

**3)** On regroupe : $f = s_1 \circ s_2 \circ s_3 \circ s_4 = (s_1 \circ s_2) \circ (s_3 \circ s_4) = r \circ t$. En coordonnées :
$$f : (x, y, z) \mapsto (-x, y - 2a, -z).$$

Le vecteur $2\overrightarrow{DA}$ de la translation dirige l'axe $(AD)$ du demi-tour. La transformation $f$ est donc la composée d'une rotation d'axe $(AD)$ et d'angle $\pi$, et d'une translation de vecteur non nul parallèle à cet axe ; ces deux transformations commutent ($r \circ t = t \circ r$). De plus, $f$ n'a aucun point fixe, car l'égalité $y - 2a = y$ est impossible.

Conclusion : **$f$ est le vissage d'axe $(AD)$, d'angle $\pi$ et de vecteur $2\overrightarrow{DA}$.**
