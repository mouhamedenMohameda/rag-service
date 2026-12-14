Repère orthonormé direct d'origine $A$, d'axes $(AB)$ et $(AD)$ : $z_A = 0$, $z_B = a$, $z_C = a + ai$, $z_D = ai$, $z_O = \dfrac{a + ai}{2}$, $z_I = \dfrac{a}{2}$, $z_J = a + \dfrac{ai}{2}$, $z_K = \dfrac{a}{2} + ai$, $z_L = \dfrac{ai}{2}$.

$LDEF$ est un carré direct : on passe de $\overrightarrow{LD}$ à $\overrightarrow{DE}$ par une rotation d'angle $\dfrac{\pi}{2}$, donc $z_E - z_D = i(z_D - z_L) = i \cdot \dfrac{ai}{2} = -\dfrac{a}{2}$, donc $z_E = -\dfrac{a}{2} + ai$ et $z_F = z_L + z_E - z_D = -\dfrac{a}{2} + \dfrac{ai}{2}$ ($E$ et $F$ sont à gauche de $(AD)$).

**1. a)** On trace le carré $ABCD$ puis on place les points définis par l'énoncé, en utilisant les affixes ci-dessus.

Conclusion : figure : carré $ABCD$, les milieux $I, J, K, L$, le centre $O$ et le petit carré $LDEF$ (de côté $\dfrac{a}{2}$) construit à l'extérieur, contre $[LD]$.

**b)** On rappelle le critère : si $AL = DE$, $A \neq L$ et $\overrightarrow{AL} \neq \overrightarrow{DE}$, il existe un unique déplacement qui envoie $A$ sur $D$ et $L$ sur $E$, et ce déplacement est une rotation.

Ici $AL = \dfrac{AD}{2} = \dfrac{a}{2}$ et $DE = LD = \dfrac{a}{2}$ (côté du petit carré). Le vecteur $\overrightarrow{AL}$ est vertical et $\overrightarrow{DE}$ horizontal : ils sont différents.

Conclusion : $AL = \dfrac{a}{2} = DE$ et $A \neq L$ : il existe une unique rotation $r$ (déplacement d'angle non nul, car $\overrightarrow{AL} \neq \overrightarrow{DE}$) telle que $r(A) = D$ et $r(L) = E$.

**c)** L'angle de $r$ est $(\overrightarrow{AL}, \overrightarrow{DE})$, que l'on lit sur le quotient des affixes :
$$\dfrac{z_E - z_D}{z_L - z_A} = \dfrac{-a/2}{ai/2} = i = e^{i\frac{\pi}{2}}.$$
Donc **angle $\dfrac{\pi}{2}$**.

Écriture complexe : $z' = iz + b$ ; $r(A) = D$ donne $b = ai$. Le centre est le point fixe : $\omega = i\omega + ai$, d'où
$$\omega = \dfrac{ai}{1 - i} = \dfrac{ai(1 + i)}{2} = -\dfrac{a}{2} + \dfrac{ai}{2} = z_F.$$

Conclusion : $r$ a pour angle $\dfrac{\pi}{2}$. **Le centre de $r$ est $F$.**

**2. a)** Deux points distincts et leurs images distinctes déterminent une unique similitude directe.

Conclusion : $J \neq C$ et $O \neq D$ : il existe une unique similitude directe $s_1$ telle que $s_1(J) = O$ et $s_1(C) = D$.

**b)** Le rapport est le quotient des longueurs image et antécédent : $OD$ est la demi-diagonale, $\dfrac{a\sqrt 2}{2}$, et $JC = \dfrac{a}{2}$. Donc
$$\dfrac{OD}{JC} = \dfrac{a\sqrt 2/2}{a/2} = \sqrt 2.$$

L'angle est $(\overrightarrow{JC}, \overrightarrow{OD})$ ; on le lit sur le quotient des affixes :
$$\dfrac{z_D - z_O}{z_C - z_J} = \dfrac{\frac{-a + ai}{2}}{\frac{ai}{2}} = \dfrac{-1 + i}{i} = 1 + i,$$
d'argument $\dfrac{\pi}{4}$.

Écriture complexe : $z' = (1 + i)z + b$ ; $s_1(C) = D$ donne $(1 + i)(a + ai) + b = ai$, soit $2ai + b = ai$ et $b = -ai$.

Conclusion : **rapport $\sqrt 2$, angle $\dfrac{\pi}{4}$** ; $s_1(z) = (1 + i)z - ai$.

**c)** On calcule l'image de $B$ : $(1 + i)a - ai = a + ai - ai = a$.

Une similitude directe qui n'est pas une translation (ici son rapport $\sqrt 2 \neq 1$) a un seul point fixe, son centre.

Conclusion : $s_1(B) = (1 + i)a - ai = a$ : $s_1(B) = B$, donc **$B$ est le centre de $s_1$**.

**d)** On calcule l'image de $O$ ; $(1 + i)^2 = 2i$ :
$$s_1(O) = (1 + i)\dfrac{a + ai}{2} - ai = \dfrac{(1 + i)^2a}{2} - ai = ai - ai = 0.$$
Donc **$s_1(O) = A$**.

Image du carré : on calcule l'image de chaque sommet.
- $s_1(A) = -ai$ : c'est le symétrique $D'$ de $D$ par rapport à $A$ ;
- $s_1(B) = B$ ;
- $s_1(C) = ai = D$ ;
- $s_1(D) = (1 + i)ai - ai = ai - a - ai = -a$ : c'est le symétrique $B'$ de $B$ par rapport à $A$.

Justification : une similitude conserve la forme (image d'un carré = carré), son centre est l'image de $O$, et l'un de ses sommets est $B$ (point fixe).

Conclusion : l'image de $ABCD$ est le carré direct $D'BDB'$ de centre $s_1(O) = A$ et de côté $a\sqrt 2$. On le construit donc comme le carré de centre $A$ ayant $B$ et $D$ pour sommets consécutifs.

**3)** Une similitude directe de centre $A$ (origine), de rapport $k$ et d'angle $\theta$ s'écrit $z' = ke^{i\theta}z$. Ici $\dfrac{1}{\sqrt 2}e^{i\frac{\pi}{4}} = \dfrac{1}{\sqrt 2}\cdot\dfrac{\sqrt 2}{2}(1 + i) = \dfrac{1 + i}{2}$ :
$$s_2(z) = \dfrac{1}{\sqrt 2}e^{i\frac{\pi}{4}}z = \dfrac{1 + i}{2}z.$$

On calcule les deux images, en utilisant $(1 + i)^2 = 2i$.

Conclusion :
- $s_2(O) = \dfrac{(1 + i)^2}{4}a = \dfrac{ai}{2}$ : **$s_2(O) = L$** ;
- $s_2(C) = \dfrac{(1 + i)^2}{2}a = ai$ : **$s_2(C) = D$**.

**4. a)** On calcule $f(D)$ : $s_1(C) = D$, donc $s_1^{-1}(D) = C$ et $f(D) = s_2(C) = D$.

La composée de deux similitudes directes est une similitude directe : les rapports se multiplient et les angles s'ajoutent. $s_1^{-1}$ a pour rapport $\dfrac{1}{\sqrt 2}$ et pour angle $-\dfrac{\pi}{4}$. Une similitude directe d'angle nul et de rapport différent de $1$ est une homothétie de rapport positif, centrée en son point fixe.

Conclusion : $f$ est une similitude directe de rapport $\dfrac{1}{\sqrt 2} \times \dfrac{1}{\sqrt 2} = \dfrac{1}{2}$ et d'angle $\dfrac{\pi}{4} - \dfrac{\pi}{4} = 0$, qui fixe $D$ : **$f$ est l'homothétie de centre $D$ et de rapport $\dfrac{1}{2}$**.

**b)** On relie $M_1$ et $M_2$ par $f$ : $M = s_1^{-1}(M_1)$, donc $M_2 = s_2(M) = s_2 \circ s_1^{-1}(M_1) = f(M_1)$.

Une homothétie de centre $D$ envoie tout point $N$ sur un point de la droite $(DN)$.

Conclusion : comme $f$ est une homothétie de centre $D$, les points $D$, $M_1$ et $f(M_1) = M_2$ sont alignés. Si $M_1 \neq M_2$, **la droite $(M_1M_2)$ passe par le point fixe $D$**.

**c)** On exprime d'abord le vecteur $\overrightarrow{MM_1}$ : $z_{M_1} - z_M = (1 + i)z - ai - z = iz - ai = i(z - a)$, soit $\overrightarrow{MM_1} = $ image de $\overrightarrow{BM}$ par la rotation d'angle $\dfrac{\pi}{2}$ : le triangle $BMM_1$ est rectangle isocèle en $M$ et $(\overrightarrow{MB}, \overrightarrow{MM_1}) = -\dfrac{\pi}{2}$ pour $M \neq B$.

On étudie les cas particuliers, puis le cas général.
- Si $M = B$ : $M_1 = B = M$, les trois points sont alignés.
- Si $M = C$ : $M_1 = M_2 = D$, alignés.
- Sinon, $M_1 \neq M$ et $M_1 \neq M_2$ (car $M_1 = M_2$ signifie $M_1 = D$, c'est-à-dire $M = C$) ; d'après b), $M_2 \in (DM_1)$, donc $M$, $M_1$, $M_2$ alignés $\iff M \in (DM_1) \iff M = D$ ou $(\overrightarrow{MM_1}, \overrightarrow{MD}) = 0 \pmod \pi$ $\iff M = D$ ou $(\overrightarrow{MB}, \overrightarrow{MD}) = (\overrightarrow{MB}, \overrightarrow{MM_1}) = \dfrac{\pi}{2} \pmod \pi$, c'est-à-dire $M$ sur le cercle de diamètre $[BD]$.

Les points $B$, $C$ et $D$ trouvés dans les cas particuliers sont eux aussi sur ce cercle.

**Réponse :** $\Gamma_1$ est le cercle de diamètre $[BD]$, c'est-à-dire **le cercle circonscrit au carré $ABCD$** (centre $O$, rayon $\dfrac{a\sqrt 2}{2}$).

**5. a)** La somme des coefficients vaut $1 + 3 - 2 = 2 \neq 0$ ; on calcule l'affixe du barycentre :
$$\dfrac{z_A + 3z_D - 2z_E}{1 + 3 - 2} = \dfrac{0 + 3ai + a - 2ai}{2} = \dfrac{a + ai}{2} = z_O.$$

On peut multiplier tous les coefficients par $2$ sans changer le barycentre.

Conclusion : $O$ est bien le barycentre de $\{(A, 1) ; (D, 3) ; (E, -2)\}$, donc aussi de $\{(A, 2) ; (D, 6) ; (E, -4)\}$.

**b)** Ensemble $\Gamma_2$. Par la relation (formule de réduction des sommes pondérées) (somme des coefficients $4$, barycentre $O$) :
$$2MA^2 + 6MD^2 - 4ME^2 = 4MO^2 + 2OA^2 + 6OD^2 - 4OE^2.$$

On calcule les distances : $OA^2 = OD^2 = \dfrac{a^2}{2}$ (demi-diagonale au carré) et $OE^2 = \left|-a + \dfrac{ai}{2}\right|^2 = \dfrac{5a^2}{4}$, d'où $2OA^2 + 6OD^2 - 4OE^2 = a^2 + 3a^2 - 5a^2 = -a^2$.

$M \in \Gamma_2 \iff 4MO^2 - a^2 = a^2 \iff MO^2 = \dfrac{a^2}{2} \iff MO = \dfrac{a\sqrt 2}{2}$ : **$\Gamma_2$ est le cercle de centre $O$ et de rayon $\dfrac{a\sqrt 2}{2}$**, le cercle circonscrit au carré.

Ensemble $\Gamma_3$. On réduit chaque somme de vecteurs à l'aide d'un barycentre. Pour le premier facteur (somme des coefficients $1 + 1 - 1 = 1$) : $\overrightarrow{MA} + \overrightarrow{MK} - \overrightarrow{ME} = \overrightarrow{MG}$ où $G$ est le barycentre de $\{(A, 1) ; (K, 1) ; (E, -1)\}$ : $z_G = 0 + \dfrac{a}{2} + ai + \dfrac{a}{2} - ai = a$, donc $G = B$. Pour le second (somme $2 + 2 - 1 = 3$) : $2\overrightarrow{ML} + 2\overrightarrow{MK} - \overrightarrow{MB} = 3\overrightarrow{MH}$ avec $z_H = \dfrac{ai + a + 2ai - a}{3} = ai$, donc $H = D$.

Un produit scalaire $\overrightarrow{MB} \cdot \overrightarrow{MD}$ est nul exactement quand $M$ voit $[BD]$ sous un angle droit, ou quand $M = B$ ou $M = D$.

$M \in \Gamma_3 \iff \overrightarrow{MB} \cdot 3\overrightarrow{MD} = 0 \iff \overrightarrow{MB} \cdot \overrightarrow{MD} = 0$ : **$\Gamma_3$ est le cercle de diamètre $[BD]$**.

**Remarque :** $\Gamma_1 = \Gamma_2 = \Gamma_3$ : c'est le cercle circonscrit au carré $ABCD$.
