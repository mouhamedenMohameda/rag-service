On utilise dès maintenant le repère orthonormé direct $\left(O ; \overrightarrow{OE}, \overrightarrow{OD}\right)$ de la question 4 (son unité est $OD$).

- $OEFD$ est un carré direct : $z_E = 1$, $z_D = i$, $z_F = 1 + i$.
- $O$ est le milieu de $[BD]$ : $z_B = -i$.
- Les diagonales d'un losange sont perpendiculaires : $A$ et $C$ sont sur l'axe des abscisses. $(BO)$ est la bissectrice de l'angle $\widehat{ABC} = \dfrac{\pi}{4}$, donc dans le triangle $AOB$ rectangle en $O$ : $OA = OC = OB\tan\dfrac{\pi}{8} = \sqrt{2} - 1$. Comme $ABCD$ est direct, $z_A = 1 - \sqrt{2}$ et $z_C = \sqrt{2} - 1$.

**1)** On trace le losange $ABCD$, très allongé (diagonale $[BD]$ verticale, $[AC]$ horizontale), puis le carré $OEFD$ construit sur $[OD]$, à droite de $(BD)$. La figure sera complétée au fil des questions.

**2. a)** On rappelle qu'étant donnés $A \neq D$, il existe un unique déplacement envoyant $A$ sur $B$ et $D$ sur $A$ si et seulement si $DA = AB$ ; c'est une rotation si de plus $\overrightarrow{DA} \neq \overrightarrow{AB}$.

- $AB = DA$ : ce sont deux côtés du losange ;
- $\overrightarrow{DA}$ et $\overrightarrow{AB}$ ne sont pas colinéaires, donc pas égaux : le déplacement n'est pas une translation.

Conclusion : **il existe une unique rotation $r$** telle que $r(A) = B$ et $r(D) = A$.

**b)** *Angle.* Pour une rotation $z \mapsto e^{i\theta}z + b$, on a $z_{r(A)} - z_{r(D)} = e^{i\theta}(z_A - z_D)$, donc

$$e^{i\theta} = \dfrac{z_B - z_A}{z_A - z_D} = \dfrac{-(1 - \sqrt{2}) - i}{(1 - \sqrt{2}) - i} = e^{i\frac{\pi}{4}}.$$

*Centre.* Le centre $\Omega$ vérifie $\Omega A = \Omega B$ et $\Omega D = \Omega A$ : il est équidistant de $A$, $B$ et $D$, c'est le centre du cercle circonscrit au triangle $ABD$. Or

$$EA = 1 + (\sqrt{2} - 1) = \sqrt{2}, \qquad EB = |1 + i| = \sqrt{2}, \qquad ED = |1 - i| = \sqrt{2}.$$

Conclusion : $r$ a pour **angle $\dfrac{\pi}{4}$** et **son centre est $E$**.

**3. a)** Étant donnés deux points distincts $B$, $D$ et deux points distincts $D$, $F$, il existe une unique similitude directe envoyant $B$ sur $D$ et $D$ sur $F$.

Conclusion : $s$ existe et est unique.

**b)** *Rapport.* $s$ envoie le segment $[BD]$ sur $[DF]$ :

$$k = \dfrac{DF}{BD} = \dfrac{OD}{2\,OD} = \dfrac{1}{2}.$$

*Angle.* $\left(\overrightarrow{BD}, \overrightarrow{DF}\right) = \left(\overrightarrow{OD}, \overrightarrow{OE}\right) = -\dfrac{\pi}{2}$, car $\overrightarrow{BD}$ a la direction de $\overrightarrow{OD}$, $\overrightarrow{DF} = \overrightarrow{OE}$, et $OEFD$ est direct.

Conclusion : **rapport $\dfrac{1}{2}$, angle $-\dfrac{\pi}{2}$.**

**c)** *Image de $(BH)$.* $(BH) = (BF)$ passe par $B$, et $s(B) = D$. Une similitude d'angle $-\dfrac{\pi}{2}$ transforme une droite en une droite perpendiculaire. L'image de $(BF)$ est donc la droite passant par $D$ et perpendiculaire à $(BF)$ : c'est $(DH)$, puisque $H$ est le projeté orthogonal de $D$ sur $(BF)$. Ainsi **$s\big((BH)\big) = (DH)$**.

*Image de $(DH)$.* Elle passe par $s(D) = F$ et est perpendiculaire à $(DH)$, donc parallèle à $(BF)$ ; passant par $F$, c'est $(BF)$. Ainsi **$s\big((DH)\big) = (BH)$**.

*Centre.* $H$ est l'intersection de $(BH)$ et $(DH)$, donc $s(H)$ est l'intersection de leurs images $(DH)$ et $(BH)$ : $s(H) = H$. Une similitude directe qui n'est pas l'identité a un seul point fixe, son centre.

Conclusion : **$H$ est le centre de $s$.**

**d)** On utilise l'écriture complexe trouvée en 4. b), $s(z) = -\dfrac{i}{2}z + \dfrac{1}{2} + i$ :

- $s(O)$ : affixe $\dfrac{1}{2} + i$, milieu de $[DF]$ ;
- $s(E)$ : affixe $-\dfrac{i}{2} + \dfrac{1}{2} + i = \dfrac{1}{2} + \dfrac{i}{2}$, centre du carré $OEFD$ ;
- $s(F)$ : affixe $-\dfrac{i}{2}(1 + i) + \dfrac{1}{2} + i = 1 + \dfrac{i}{2}$, milieu de $[EF]$ ;
- $s(D) = F$.

Conclusion : **l'image du carré $OEFD$ est le carré de sommets le milieu de $[DF]$, le centre de $OEFD$, le milieu de $[EF]$ et $F$** (carré de côté $\dfrac{OD}{2}$).

**4. a)** D'après les affixes établies au début :

Conclusion : **$E(1 ; 0)$, $D(0 ; 1)$, $B(0 ; -1)$, $F(1 ; 1)$.**

**b)** Une similitude directe s'écrit $s(z) = mz + p$. On traduit les deux conditions :

$$s(B) = D : \ -im + p = i, \qquad s(D) = F : \ im + p = 1 + i.$$

En soustrayant la première équation de la seconde : $2im = 1$, donc $m = \dfrac{1}{2i} = -\dfrac{i}{2}$. Puis $p = i + im = i + \dfrac{1}{2}$.

Conclusion : **$s(z) = -\dfrac{i}{2}z + \dfrac{1}{2} + i$**.

**c)** *Rapport et angle.* $m = -\dfrac{i}{2} = \dfrac{1}{2}e^{-i\frac{\pi}{2}}$ : rapport $|m| = \dfrac{1}{2}$ et angle $\arg m = -\dfrac{\pi}{2}$, comme en 3. b).

*Centre.* Le point fixe vérifie $z_H = mz_H + p$, donc

$$z_H = \dfrac{p}{1 - m} = \dfrac{\frac{1}{2} + i}{1 + \frac{i}{2}} = \dfrac{1 + 2i}{2 + i} = \dfrac{(1 + 2i)(2 - i)}{5} = \dfrac{4 + 3i}{5}.$$

*Vérification* : $\overrightarrow{BH}$ a pour affixe $\dfrac{4}{5} + \dfrac{8}{5}i = \dfrac{4}{5}(1 + 2i)$ et $\overrightarrow{BF}$ a pour affixe $1 + 2i$, donc $\overrightarrow{BH} = \frac{4}{5}\overrightarrow{BF}$ et $H \in (BF)$.

Conclusion : rapport $\dfrac{1}{2}$, angle $-\dfrac{\pi}{2}$, et **$H\left(\dfrac{4}{5} ; \dfrac{3}{5}\right)$**.
