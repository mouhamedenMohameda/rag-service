Pour vérifier chaque résultat par le calcul, on fixe un repère. On prend $a$ comme unité et le repère orthonormé direct d'origine $A$ d'axe $(AB)$ : $z_A = 0$, $z_B = 1$, $z_C = e^{i\frac{\pi}{3}} = \dfrac{1}{2} + i\dfrac{\sqrt{3}}{2}$, $z_D = \dfrac{3}{4} + \dfrac{\sqrt 3}{4}i$, $z_E = \dfrac{1}{4} + \dfrac{\sqrt 3}{4}i$, $z_F = \dfrac{1}{2}$, $z_I = \dfrac{3}{4}z_C = \dfrac{3}{8} + \dfrac{3\sqrt 3}{8}i$.

$AGHD$ carré direct : on passe de $\overrightarrow{AG}$ à $\overrightarrow{AD}$ par la rotation d'angle $\dfrac{\pi}{2}$, donc $z_D = i z_G$, d'où $z_G = -iz_D = \dfrac{\sqrt 3}{4} - \dfrac{3}{4}i$ et $z_H = z_G + z_D$. Le carré a pour côté $AD = \dfrac{\sqrt 3}{2}$ et se trouve à droite de $[AD]$.

**1)** On trace d'abord le triangle et ses milieux, puis le carré dans le sens direct.

Conclusion : figure : triangle équilatéral $ABC$ ($[AB]$ horizontal), les milieux $D$, $E$, $F$, le carré $AGHD$ construit sur $[AD]$ du côté de $B$ (en dessous de $(AD)$), et les points $I$, $J$, $K$.

**2. a)** Il existe un unique antidéplacement transformant un couple de points distincts en un couple de points à la même distance. $E$ et $D$ sont des milieux de côtés de longueur $a$.

Conclusion : $AE = \dfrac{a}{2} = CD$ et $A \neq E$ : il existe un unique antidéplacement $f$ tel que $f(A) = C$ et $f(E) = D$.

**b)** Un antidéplacement s'écrit $z' = \alpha\bar z + \beta$ ; on traduit les deux conditions. Écriture $z' = \alpha\bar z + \beta$ : $f(A) = C$ donne $\beta = z_C$ ; $f(E) = D$ donne $\alpha\bar z_E + z_C = z_D$, soit $\alpha\left(\dfrac{1}{4} - \dfrac{\sqrt 3}{4}i\right) = \dfrac{1}{4} - \dfrac{\sqrt 3}{4}i$, donc $\alpha = 1$ :
$$f(z) = \bar z + \dfrac{1}{2} + \dfrac{\sqrt 3}{2}i.$$

Points fixes : $x - iy + \dfrac{1}{2} + \dfrac{\sqrt 3}{2}i = x + iy$ donne, en parties réelles, $x + \dfrac{1}{2} = x$ : impossible. $f$ est un antidéplacement sans point fixe : c'est une **symétrie glissante**.

Forme réduite : on sépare $\beta$ en une partie imaginaire (qui fixe l'axe) et une partie réelle (le vecteur, parallèle à l'axe horizontal). $z \mapsto \bar z + \dfrac{\sqrt 3}{2}i$ est la symétrie d'axe la droite $y = \dfrac{\sqrt 3}{4}$, qui est la droite $(ED)$ ; $\dfrac{1}{2}$ est l'affixe de $\overrightarrow{AF}$, qui dirige $(ED)$.

Conclusion : **forme réduite : $f = t_{\overrightarrow{AF}} \circ s_{(ED)}$.**

**3. a)** Une rotation envoyant $[HD]$ sur $[BE]$ existe si les longueurs sont égales ; elle est unique si ce n'est pas une translation. $HD = AG = AD = \dfrac{\sqrt 3}{2}$ et $BE = \dfrac{\sqrt 3}{2}$ (médiane du triangle équilatéral) : $HD = BE$, $H \neq D$.

On cherche le déplacement $z' = mz + p$ : $m = \dfrac{z_E - z_B}{z_D - z_H} = \dfrac{z_E - z_B}{-z_G}$ ; on trouve $|m| = 1$ et $m = e^{i\frac{\pi}{6}}$. Comme $m \neq 1$, ce n'est pas une translation.

Conclusion : **il existe une unique rotation $r$ telle que $r(H) = B$ et $r(D) = E$ ; son angle est $\dfrac{\pi}{6}$**.

Centre : $p = z_B - m z_H$ et $z_\Omega = \dfrac{p}{1 - m} = \dfrac{1}{2} - \dfrac{1}{2}i$.

**b)** On vérifie les deux appartenances avec l'affixe de $\Omega$.

$(CF)$ est la médiatrice de $[AB]$ (le triangle est équilatéral), d'équation $x = \dfrac{1}{2}$ : $\text{Re}(z_\Omega) = \dfrac{1}{2}$, donc **$\Omega \in (CF)$**.

Le cercle de diamètre $[AB]$ a pour centre $F$ et pour rayon $\dfrac{1}{2}$ : $\left|z_\Omega - \dfrac{1}{2}\right| = \left|-\dfrac{i}{2}\right| = \dfrac{1}{2}$, donc **$\Omega$ appartient au cercle de diamètre $[AB]$**.

Conclusion : $\Omega$ est le point du cercle de diamètre $[AB]$ situé sur la médiatrice de $[AB]$, sous $(AB)$.

**c)** On calcule les deux angles proposés, puis on les additionne par Chasles.

Premier angle : $z_E - z_D = -\dfrac{1}{2}$ et $z_\Omega - z_D = -\dfrac{1}{4} - \dfrac{2 + \sqrt 3}{4}i$. Comme $\tan\dfrac{5\pi}{12} = 2 + \sqrt 3$, un argument de $z_\Omega - z_D$ est $-\dfrac{7\pi}{12}$ et celui de $z_E - z_D$ est $\pi$, d'où
$$\left(\overrightarrow{D\Omega}, \overrightarrow{DE}\right) = \pi + \dfrac{7\pi}{12} = -\dfrac{5\pi}{12} \pmod{2\pi}.$$

Second angle : $(DE) \parallel (AB)$ (droite des milieux), donc $(\overrightarrow{DE}, \overrightarrow{DA}) = (\overrightarrow{BA}, \overrightarrow{DA}) = \dfrac{\pi}{6}$, et $[DG]$ est une diagonale du carré $AGHD$ : $(\overrightarrow{DA}, \overrightarrow{DG}) = \dfrac{\pi}{4}$. Donc $\left(\overrightarrow{DE}, \overrightarrow{DG}\right) = \dfrac{\pi}{6} + \dfrac{\pi}{4} = \dfrac{5\pi}{12}$.

Ainsi $\left(\overrightarrow{D\Omega}, \overrightarrow{DG}\right) = -\dfrac{5\pi}{12} + \dfrac{5\pi}{12} = 0$ : **$D$, $\Omega$ et $G$ sont alignés, $\Omega \in (DG)$**.

Conclusion : $\Omega$ est le point d'intersection de $(DG)$ et de $(CF)$, sur le cercle de diamètre $[AB]$, sous $(AB)$.

**4. a)** Deux couples de points distincts définissent une unique similitude directe qui envoie l'un sur l'autre.

Conclusion : $B \neq D$ et $D \neq I$ : il existe une unique similitude directe $S$ telle que $S(B) = D$ et $S(D) = I$.

**b)** Une similitude directe de centre $A$ (origine) s'écrit $z' = ke^{i\theta}z$. Ici $\dfrac{\sqrt 3}{2}e^{i\frac{\pi}{6}} = \dfrac{\sqrt 3}{2}\left(\dfrac{\sqrt 3}{2} + \dfrac{i}{2}\right) = \dfrac{3}{4} + \dfrac{\sqrt 3}{4}i$, donc $S'(z) = \left(\dfrac{3}{4} + \dfrac{\sqrt 3}{4}i\right)z$.

$S'(B) = \dfrac{3}{4} + \dfrac{\sqrt 3}{4}i = z_D$, et $S'(D) = \dfrac{\sqrt 3}{2}e^{i\frac{\pi}{6}} \times \dfrac{\sqrt 3}{2}e^{i\frac{\pi}{6}} = \dfrac{3}{4}e^{i\frac{\pi}{3}} = \dfrac{3}{4}z_C = z_I$ : **$S'(B) = D$ et $S'(D) = I$**.

On conclut par l'unicité de a) : $S$ et $S'$ sont deux similitudes directes qui coïncident en deux points distincts $B$ et $D$, donc $S = S'$.

Conclusion : **$S$ est la similitude directe de centre $A$, de rapport $\dfrac{\sqrt 3}{2}$ et d'angle $\dfrac{\pi}{6}$**.

**5. a)** Un triangle est rectangle en $M_{n+1}$ quand le quotient $\dfrac{z_{M_n} - z_{M_{n+1}}}{z_A - z_{M_{n+1}}}$ est un imaginaire pur non nul. On pose $q = \dfrac{\sqrt 3}{2}e^{i\frac{\pi}{6}}$, de sorte que $z_{M_{n+1}} = q\,z_{M_n}$ et $z_{M_n} = q^n \neq 0$. Alors
$$\dfrac{z_{M_n} - z_{M_{n+1}}}{z_A - z_{M_{n+1}}} = \dfrac{(1 - q)z_{M_n}}{-q\,z_{M_n}} = 1 - \dfrac{1}{q} = 1 - \dfrac{2}{\sqrt 3}e^{-i\frac{\pi}{6}} = 1 - \left(1 - \dfrac{i}{\sqrt 3}\right) = \dfrac{i}{\sqrt 3},$$
imaginaire pur non nul.

Conclusion : **le triangle $AM_nM_{n+1}$ est rectangle en $M_{n+1}$**.

**b)** On cherche l'angle en $A$ : $z_{M_{2019}} = q^{2019}$ a pour argument $2019 \times \dfrac{\pi}{6} = \dfrac{2019\pi}{6} = 336\pi + \dfrac{\pi}{2}$, et $336\pi$ est un multiple de $2\pi$ : $\left(\overrightarrow{AB}, \overrightarrow{AM_{2019}}\right) = \dfrac{\pi}{2}$. **Le triangle $ABM_{2019}$ est rectangle en $A$.**

Aire d'un triangle rectangle : demi-produit des côtés de l'angle droit, avec $AB = a$ et $AM_{2019} = |q|^{2019}a = \left(\dfrac{\sqrt 3}{2}\right)^{2019}a$ :
$$\mathcal{A} = \dfrac{1}{2}\,AB \times AM_{2019} = \dfrac{a^2}{2}\left(\dfrac{\sqrt 3}{2}\right)^{2019}.$$

Conclusion : $ABM_{2019}$ est rectangle en $A$, d'aire $\dfrac{a^2}{2}\left(\dfrac{\sqrt 3}{2}\right)^{2019}$.
