Pour vérifier les résultats par le calcul, on fixe un repère. On prend $AD$ comme unité, repère orthonormé direct d'origine $A$ d'axe $(AB)$ ; on note $w = e^{i\frac{\pi}{4}} = \dfrac{\sqrt 2}{2}(1 + i)$. Alors $z_B = 2$, $z_D = w$, $z_C = z_B + z_D = 2 + w$ (car $\overrightarrow{AC} = \overrightarrow{AB} + \overrightarrow{AD}$ dans le parallélogramme).

$AFEB$ direct : on passe de $\overrightarrow{AF}$ à $\overrightarrow{AB}$ par la rotation d'angle $\dfrac{\pi}{2}$, donc $z_B = i z_F$, d'où $z_F = -2i$ et $z_E = z_F + z_B = 2 - 2i$ (le carré est sous $[AB]$). $ADGH$ direct : $z_H = i z_D = iw$ et $z_G = z_D + z_H = (1 + i)w = i\sqrt 2$.

*Remarque : le sujet numérote deux fois « a) » dans la question 2° ; on lit a), b), c).*

**1°** On construit d'abord le parallélogramme, puis les deux carrés dans le sens direct, enfin les milieux.

Conclusion : figure : parallélogramme $ABCD$ (angle de $45°$ en $A$), carré $AFEB$ de côté $2$ sous $[AB]$, carré $ADGH$ de côté $1$ à gauche de $[AD]$, et les milieux $I$, $J$, $K$.

**2° a)** La composée de deux déplacements est un déplacement, et son angle est la somme des angles. $f = T \circ R_A$ est un déplacement d'angle $\dfrac{\pi}{2} + 0 = \dfrac{\pi}{2}$ (une translation ne change pas l'angle). Un déplacement d'angle non nul est une rotation.

Conclusion : **$f$ est une rotation d'angle $\dfrac{\pi}{2}$**.

**b)** On calcule l'image de $D$ en deux temps. $R_A(D) = H$ (carré direct $ADGH$) et $\overrightarrow{BC} = \overrightarrow{AD} = \overrightarrow{HG}$, donc $f(D) = T(H) = G$.

Le centre $\omega$ vérifie $\omega D = \omega G$ et $(\overrightarrow{\omega D}, \overrightarrow{\omega G}) = \dfrac{\pi}{2}$ : c'est le centre du carré direct $ADGH$, c'est-à-dire le milieu $K$ de $[AG]$. **$f$ est la rotation de centre $K$ et d'angle $\dfrac{\pi}{2}$.**

Image de $F$ : $R_A(F) = B$ (car $AFEB$ est un carré direct) et $T(B) = C$.

Conclusion : $f$ est la rotation de centre $K$ et d'angle $\dfrac{\pi}{2}$, et **$f(F) = C$**.

**c)** On utilise les propriétés d'une rotation : elle conserve les distances, et l'angle entre un vecteur et son image est l'angle de la rotation. $f(D) = G$ et $f(F) = C$, donc $f$ transforme le segment $[DF]$ en $[GC]$ : une rotation conserve les longueurs, donc $DF = GC$, et l'angle $(\overrightarrow{DF}, \overrightarrow{GC}) = \dfrac{\pi}{2}$.

Conclusion : **$[DF]$ et $[CG]$ sont perpendiculaires et de même longueur**.

**3° a)** On décompose $\overrightarrow{CE}$ avec la relation de Chasles, en utilisant les égalités de vecteurs du parallélogramme et du carré : $\overrightarrow{CE} = \overrightarrow{CB} + \overrightarrow{BE} = \overrightarrow{DA} + \overrightarrow{AF} = \overrightarrow{DF}$ (car $\overrightarrow{CB} = \overrightarrow{DA}$ et $\overrightarrow{BE} = \overrightarrow{AF}$).

On utilise alors 2° c) : $CE = DF = CG$ et $(\overrightarrow{CE}, \overrightarrow{GC}) = (\overrightarrow{DF}, \overrightarrow{GC}) = \dfrac{\pi}{2}$, d'où $(\overrightarrow{CG}, \overrightarrow{CE}) = \dfrac{\pi}{2}$ (on change le sens de $\overrightarrow{GC}$, ce qui ajoute $\pi$, puis on inverse le couple).

Conclusion : $\overrightarrow{CE} = \overrightarrow{DF}$, et **le triangle $ECG$ est rectangle isocèle en $C$**, et direct.

**b)** Il existe un unique antidéplacement transformant un couple de points distincts en un autre couple de points à la même distance. $EC = CG$ et $E \neq C$.

Conclusion : il existe un unique antidéplacement $g$ tel que $g(E) = C$ et $g(C) = G$.

**c)** On raisonne par l'absurde. Si $g$ était une symétrie orthogonale, elle serait involutive et on aurait $g(C) = g(g(E)) = E$, or $g(C) = G \neq E$. Un antidéplacement qui n'est pas une symétrie orthogonale est une **symétrie glissante**.

Axe : pour une symétrie glissante, le milieu de $[M\,g(M)]$ est sur l'axe : les milieux $I$ de $[EC]$ et $J$ de $[CG]$ sont sur l'axe, qui est **la droite $(IJ)$**.

Vecteur : il vérifie $g \circ g = t_{2\vec u}$ ; $g \circ g(E) = G$, donc $2\vec u = \overrightarrow{EG}$ et $\vec u = \dfrac{1}{2}\overrightarrow{EG} = \overrightarrow{IJ}$ (théorème des milieux dans $ECG$), qui dirige bien $(IJ)$.

Conclusion : $g$ est une symétrie glissante ; **forme réduite : $g = t_{\overrightarrow{IJ}} \circ s_{(IJ)}$.**

**4° a)** Le rapport de $S$ est le quotient des longueurs image et antécédent, l'angle est celui du couple (vecteur, vecteur image). Rapport : $\dfrac{AD}{BA} = \dfrac{1}{2}$ (car $AB = 2AD$). Angle, par Chasles :
$$(\overrightarrow{BA}, \overrightarrow{AD}) = (\overrightarrow{BA}, \overrightarrow{AB}) + (\overrightarrow{AB}, \overrightarrow{AD}) = \pi + \dfrac{\pi}{4} = -\dfrac{3\pi}{4} \pmod{2\pi}.$$

Conclusion : **rapport $\dfrac{1}{2}$, angle $-\dfrac{3\pi}{4}$.**

**b)** On identifie d'abord les deux cercles. $\Gamma_1$ est le cercle de diamètre $[AE]$ (diagonale du carré $AFEB$), $\Gamma_2$ le cercle de diamètre $[AG]$ (diagonale du carré $ADGH$).

On utilise ensuite la caractérisation des points cocycliques par les angles orientés de droites (égalité modulo $\pi$). $S(B) = A$ et $S(A) = D$ donnent $(\overrightarrow{\Omega B}, \overrightarrow{\Omega A}) = -\dfrac{3\pi}{4}$ et $(\overrightarrow{\Omega A}, \overrightarrow{\Omega D}) = -\dfrac{3\pi}{4}$.

Dans le carré $AFEB$ : $(\overrightarrow{EB}, \overrightarrow{EA}) = \dfrac{\pi}{4}$, et $-\dfrac{3\pi}{4} \equiv \dfrac{\pi}{4} \pmod \pi$ ; donc $(\overrightarrow{\Omega B}, \overrightarrow{\Omega A}) = (\overrightarrow{EB}, \overrightarrow{EA}) \pmod \pi$ : $\Omega$, $E$, $A$, $B$ sont cocycliques, **$\Omega \in \Gamma_1$**.

Dans le carré $ADGH$ : $(\overrightarrow{GA}, \overrightarrow{GD}) = \dfrac{\pi}{4} \equiv -\dfrac{3\pi}{4} \pmod \pi$ ; donc $\Omega$, $G$, $A$, $D$ sont cocycliques, **$\Omega \in \Gamma_2$**.

Conclusion : $\Omega \neq A$ (car $S(A) = D \neq A$) et les deux cercles passent par $A$ : **$\Omega$ est le second point d'intersection de $\Gamma_1$ et $\Gamma_2$**.

**c)** On écrit $S$ en complexes pour calculer $S(F)$. Écriture complexe : $S(z) = mz + p$ avec $S(B) = A$ et $S(A) = D$, d'où $p = w$ et $2m + w = 0$, soit $m = -\dfrac{w}{2}$ et $S(z) = -\dfrac{w}{2}z + w$. Alors $S(F) = -\dfrac{w}{2}(-2i) + w = (1 + i)w = z_G$ : **$S(F) = G$**.

Ainsi $S$ transforme $A$, $F$ et $B$ en $D$, $G$ et $A$ : l'image du carré $AFEB$ est le carré $ADGH$ (une similitude transforme un carré en carré).

Une similitude transforme le cercle circonscrit à une figure en le cercle circonscrit à la figure image.

Conclusion : $S(\Gamma_1)$ est le cercle circonscrit à l'image du carré $AFEB$, c'est-à-dire au carré $ADGH$ : **$S(\Gamma_1) = \Gamma_2$**.

**d)** D'après c), $M' = S(M) \in \Gamma_2$. On montre que l'angle $(\overrightarrow{MM'}, \overrightarrow{MA})$ est nul modulo $\pi$. L'angle $\theta_0 = (\overrightarrow{M\Omega}, \overrightarrow{MM'})$ ne dépend pas de $M$ (le triangle $\Omega MM'$ reste semblable à lui-même, puisque $\dfrac{\Omega M'}{\Omega M} = \dfrac{1}{2}$ et $(\overrightarrow{\Omega M}, \overrightarrow{\Omega M'}) = -\dfrac{3\pi}{4}$). Pour $M = B$, $M' = A$ : $\theta_0 = (\overrightarrow{B\Omega}, \overrightarrow{BA})$.

Pour $M \in \Gamma_1$, $M \neq A$, l'angle inscrit donne $(\overrightarrow{M\Omega}, \overrightarrow{MA}) = (\overrightarrow{B\Omega}, \overrightarrow{BA}) = \theta_0 \pmod \pi$. Les droites $(MM')$ et $(MA)$ font le même angle avec $(M\Omega)$ : elles sont confondues, donc $M$, $A$, $M'$ sont alignés. Si $M = A$, c'est immédiat.

Conclusion : **$A$, $M$ et $M'$ sont alignés.**
