Pour pouvoir vérifier chaque résultat par le calcul, on fixe un repère adapté à la figure. On prend le repère orthonormé direct $\left(A ; \overrightarrow{AI}, \overrightarrow{AK}\right)$ (l'unité est $AI = \dfrac{AB}{2}$) : $z_A = 0$, $z_B = 2$, $z_C = 2i$, $z_I = 1$, $z_J = 1 + i$, $z_K = i$, $z_O = \dfrac{1 + i}{2}$, $z_D = 2z_J - z_A = 2 + 2i$. $AIJK$ est un carré et $ABDC$ aussi.

**1)** On place d'abord le triangle, puis les milieux, puis $D$.

Conclusion : figure : triangle $ABC$ rectangle isocèle en $A$ ($[AB]$ horizontal, $C$ au-dessus de $A$), le carré $AIJK$, $O$ milieu de $[AJ]$ et $D$ qui complète le carré $ABDC$.

**2)** Un antidéplacement s'écrit $z' = \alpha\bar z + \beta$ avec $|\alpha| = 1$ ; on traduit les deux conditions. Écriture $z' = \alpha\bar z + \beta$ : $f(K) = J$ donne $\alpha\,\overline{i} + \beta = 1 + i$, soit $-i\alpha + \beta = 1 + i$ ; $f(I) = D$ donne $\alpha + \beta = 2 + 2i$. En soustrayant : $(1 + i)\alpha = 1 + i$, donc $\alpha = 1$ et $\beta = 1 + 2i$ :
$$f(z) = \bar z + 1 + 2i.$$

Un antidéplacement sans point fixe est une symétrie glissante. Points fixes : $x - iy + 1 + 2i = x + iy$ donne, en parties réelles, $x + 1 = x$ : impossible. $f$ n'a pas de point fixe, c'est donc une **symétrie glissante**.

Forme réduite : on sépare $\beta = 1 + 2i$ en une partie qui définit l'axe et une partie parallèle à l'axe. $z \mapsto \bar z + 2i$ est la symétrie d'axe la droite $y = 1$, c'est-à-dire $(KJ)$, et $1$ est l'affixe de $\overrightarrow{AI}$, qui dirige $(KJ)$.

Conclusion : **forme réduite : $f = t_{\overrightarrow{AI}} \circ s_{(KJ)}$.**

**3. a)** Deux couples de points distincts définissent une unique similitude directe qui envoie l'un sur l'autre.

Conclusion : $A \neq B$ et $I \neq J$ : il existe une unique similitude directe $S$ telle que $S(A) = I$ et $S(B) = J$.

**b)** On cherche l'écriture complexe. $S(z) = mz + p$ : $S(A) = I$ donne $p = 1$ ; $S(B) = J$ donne $2m + 1 = 1 + i$, donc $m = \dfrac{i}{2}$ et $S(z) = \dfrac{i}{2}z + 1$. Le rapport est $|m|$, l'angle est $\arg m$ : **rapport $\dfrac{1}{2}$, angle $\dfrac{\pi}{2}$.**

Le centre est le point fixe, solution de $z = \dfrac{i}{2}z + 1$ : $z_\Omega = \dfrac{1}{1 - \frac{i}{2}} = \dfrac{2}{2 - i} = \dfrac{4 + 2i}{5}$.

Conclusion : $S(z) = \dfrac{i}{2}z + 1$, de rapport $\dfrac{1}{2}$ et d'angle $\dfrac{\pi}{2}$, de centre $\Omega\left(\dfrac{4}{5};\dfrac{2}{5}\right)$.

**c)** L'angle de $S$ est l'angle sous lequel on voit, depuis $\Omega$, un point et son image. $S(A) = I$ donne $(\overrightarrow{\Omega A}, \overrightarrow{\Omega I}) = \dfrac{\pi}{2}$ : $\Omega$ est sur le cercle de diamètre $[AI]$. Or $\overrightarrow{OA}$ et $\overrightarrow{OI}$ sont orthogonaux (diagonales du carré $AIJK$), donc ce cercle est le cercle circonscrit au triangle $AOI$ : **$\Omega$ appartient au cercle circonscrit à $AOI$**.

De même $S(B) = J$ donne $(\overrightarrow{\Omega B}, \overrightarrow{\Omega J}) = \dfrac{\pi}{2}$, et le triangle $BIJ$ est rectangle en $I$ : **$\Omega$ appartient au cercle de diamètre $[BJ]$, circonscrit à $BIJ$**.

Pour l'alignement, on additionne des angles inscrits (modulo $\pi$) : dans le cercle $AOI$, $(\overrightarrow{\Omega O}, \overrightarrow{\Omega A}) = (\overrightarrow{IO}, \overrightarrow{IA}) = \dfrac{\pi}{4}$ ; dans le cercle $BIJ$, $(\overrightarrow{\Omega I}, \overrightarrow{\Omega B}) = (\overrightarrow{JI}, \overrightarrow{JB}) = \dfrac{\pi}{4}$. Par Chasles, avec $(\overrightarrow{\Omega A}, \overrightarrow{\Omega I}) = \dfrac{\pi}{2}$ :
$$(\overrightarrow{\Omega O}, \overrightarrow{\Omega B}) = \dfrac{\pi}{4} + \dfrac{\pi}{2} + \dfrac{\pi}{4} = \pi \pmod \pi,$$

Conclusion : **$\Omega$, $O$ et $B$ sont alignés : $\Omega \in (BO)$**. (Vérification : $\dfrac{z_B - z_\Omega}{z_O - z_\Omega} = \dfrac{\frac{6 - 2i}{5}}{\frac{-3 + i}{10}} = -4$, réel.)

**d)** On calcule l'image de $C$ avec l'écriture complexe : $S(C) = \dfrac{i}{2}(2i) + 1 = -1 + 1 = 0$ : **$S(C) = A$**.

On applique alors deux fois la propriété de l'angle : $(\overrightarrow{\Omega C}, \overrightarrow{\Omega A}) = \dfrac{\pi}{2}$ et $(\overrightarrow{\Omega A}, \overrightarrow{\Omega I}) = \dfrac{\pi}{2}$, d'où $(\overrightarrow{\Omega C}, \overrightarrow{\Omega I}) = \pi$.

Conclusion : **$\Omega$, $C$ et $I$ sont alignés** ($\Omega$ est entre $C$ et $I$).

**e)** On compare les longueurs grâce au rapport $\dfrac{1}{2}$ : $\Omega A = \dfrac{1}{2}\Omega C$ (car $S(C) = A$) et $\Omega I = \dfrac{1}{2}\Omega A$ (car $S(A) = I$). Donc $\Omega I = \dfrac{1}{2}\Omega A = \dfrac{1}{4}\Omega C$ et $\overrightarrow{\Omega C}$, $\overrightarrow{\Omega I}$ sont de sens contraires : $\overrightarrow{\Omega C} = -4\,\overrightarrow{\Omega I}$, soit $\overrightarrow{\Omega C} + 4\,\overrightarrow{\Omega I} = \vec 0$.

Conclusion : **$\Omega = \text{bar}\{(C, 1) ; (I, 4)\}$** ($a = 1$, $b = 4$, ou tout couple proportionnel). Vérification : $\dfrac{2i + 4}{5} = z_\Omega$.

**4. a)** Une homothétie transforme une droite en une droite parallèle. On compare $\overrightarrow{BC}$ et $\overrightarrow{OI}$ : $\overrightarrow{BC} = -2 + 2i = -4 \times \dfrac{1 - i}{2} = -4\,\overrightarrow{OI}$, donc $(BC) \parallel (OI)$. L'image de $I$ par $h$ est sur la droite $(\Omega I)$ et sur la parallèle à $(OI)$ passant par $h(O) = B$, c'est-à-dire $(BC)$ ; or $(\Omega I)$ coupe $(BC)$ en $C$ (question 3. d). Donc **$h(I) = C$**.

Rapport : $\overrightarrow{\Omega C} = -4\,\overrightarrow{\Omega I}$, donc **$h$ a pour rapport $-4$** (on a aussi $\overrightarrow{BC} = -4\,\overrightarrow{OI}$). Écriture : $h(z) = z_\Omega - 4(z - z_\Omega) = 5z_\Omega - 4z = 4 + 2i - 4z$.

Conclusion : $h(I) = C$ et $h$ est l'homothétie de centre $\Omega$ et de rapport $-4$.

**b)** Composer deux similitudes directes de même centre donne une similitude directe de ce centre ; les rapports se multiplient et les angles s'additionnent. L'homothétie de rapport $-4$ a pour rapport $4$ et pour angle $\pi$.

Conclusion : **$g$ est la similitude directe de centre $\Omega$, de rapport $4 \times \dfrac{1}{2} = 2$ et d'angle $\pi + \dfrac{\pi}{2} = -\dfrac{\pi}{2} \pmod{2\pi}$**.

Images : $g(A) = h(S(A)) = h(I) = C$. $S(I) = \dfrac{i}{2} + 1$ et $h\left(1 + \dfrac{i}{2}\right) = 4 + 2i - 4 - 2i = 0$ : **$g(A) = C$ et $g(I) = A$**.

**c)** On calcule les images des deux autres sommets du carré, en passant par $S$ puis $h$. $S(J) = \dfrac{i}{2}(1 + i) + 1 = \dfrac{1 + i}{2} = z_O$, donc $g(J) = h(O) = B$. $S(K) = \dfrac{i}{2} \cdot i + 1 = \dfrac{1}{2} = z_L$, donc $g(K) = h(L) = 4 + 2i - 2 = 2 + 2i = z_D$.

Ainsi $g$ envoie $A$, $I$, $J$, $K$ sur $C$, $A$, $B$, $D$ : **l'image du carré $AIJK$ par $g$ est le carré $CABD$.**

Pour l'alignement, on utilise que $h$ est une homothétie de centre $\Omega$ : un point, son image et le centre sont alignés. $g(K) = h(S(K)) = h(L) = D$ : $D$ est l'image de $L$ par l'homothétie $h$ de centre $\Omega$.

Conclusion : **$\Omega$, $L$ et $D$ sont alignés : la droite $(\Omega D)$ passe par $L$**.
