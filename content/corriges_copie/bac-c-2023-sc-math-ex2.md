On prend $AB$ comme unité, repère orthonormé direct $\left(A ; \overrightarrow{AB}, \overrightarrow{AC}\right)$ : $z_A = 0$, $z_B = 1$, $z_C = i$.

$ACDE$ direct : $z_E - z_A = i(z_C - z_A)$, donc $z_E = -1$ et $z_D = z_C + z_E = -1 + i$. $AFGB$ direct : $z_B = i z_F$, donc $z_F = -i$ et $z_G = 1 - i$. Les centres sont les milieux des diagonales et $J$ vérifie $z_J=2z_I$ : $z_O = \dfrac{-1 + i}{2}$, $z_{O'} = \dfrac{1 - i}{2}$, $z_I = \dfrac{1 + i}{2}$, $z_J = 1 + i$.

**1)** Une translation de vecteur $\vec v$ ajoute l'affixe de $\vec v$ à celle de chaque point. $\overrightarrow{CB}$ a pour affixe $z_B-z_C=1 - i$.

$T(D) = -1 + i + 1 - i = 0$ et $T(E) = -1 + 1 - i = -i$.

Conclusion : **$T(D) = A$ et $T(E) = F$** (en effet $\overrightarrow{DA} = \overrightarrow{CB}$ et $\overrightarrow{EF} = \overrightarrow{CB}$).

**2. a)** La composée de deux déplacements est un déplacement dont l'angle est la somme des angles ; un déplacement d'angle non nul est une rotation. $f = R \circ T$ est un déplacement d'angle $\dfrac{\pi}{2} + 0 = \dfrac{\pi}{2} \neq 0$.

Conclusion : **$f$ est une rotation d'angle $\dfrac{\pi}{2}$**.

**b)** On écrit $T$ et $R$ comme composées de deux symétries axiales ayant un axe commun, $(AI)$, pour qu'il se simplifie.

$(AI)$ est perpendiculaire à $(BC)$ ($ABC$ est isocèle en $A$, la médiane est aussi hauteur). La parallèle à $(AI)$ passant par $C$ est la droite $(CE)$, car $\overrightarrow{CE} = -1 - i = -2\,\overrightarrow{AI}$. $I$ est le projeté orthogonal de $C$ sur $(AI)$ et $\overrightarrow{CB} = 2\,\overrightarrow{CI}$ ; la composée des symétries d'axes parallèles $(CE)$ puis $(AI)$ est la translation de vecteur $2\,\overrightarrow{CI} = \overrightarrow{CB}$ :
$$T = s_{(AI)} \circ s_{(CE)}.$$

$R$ est de centre $A$ et d'angle $\dfrac{\pi}{2}$ ; l'angle de $(AI)$ à $(AC)$ vaut $\dfrac{\pi}{4}$ (moitié de l'angle droit), donc $R = s_{(AC)} \circ s_{(AI)}$. Alors, avec $s_{(AI)}\circ s_{(AI)}=\mathrm{Id}$ :
$$f = R \circ T = s_{(AC)} \circ s_{(AI)} \circ s_{(AI)} \circ s_{(CE)} = s_{(AC)} \circ s_{(CE)}.$$

Conclusion : $(AC)$ et $(CE)$ se coupent en $C$ : **$f$ est la rotation de centre $C$ et d'angle $\dfrac{\pi}{2}$**. (Vérification : $f(z) = i(z + 1 - i) = iz + 1 + i$ et $f(i) = -1 + 1 + i = i$.)

**3. a)** Une rotation et une homothétie sont des similitudes directes, et la composée de similitudes directes en est une.

Conclusion : $S$ est la composée de la rotation $f$ et de l'homothétie $h$, qui sont des similitudes directes : **$S$ est une similitude directe**.

**b)** Le rapport de $S$ est le produit des rapports, son angle la somme des angles (l'homothétie de rapport positif a un angle nul).

**Rapport $1 \times \dfrac{1}{2} = \dfrac{1}{2}$, angle $\dfrac{\pi}{2}$.** $h(z) = \dfrac{1}{2}(z-z_J)+z_J = \dfrac{1}{2}z + \dfrac{1 + i}{2}$, donc $S(z) = h(iz+1+i) = \dfrac{i}{2}z + 1 + i$. Centre (point fixe) : $z_K = \dfrac{1 + i}{1 - \frac{i}{2}} = \dfrac{2(1 + i)(2 + i)}{5} = \dfrac{2 + 6i}{5}$.

Construction : $T(A) = G$ (car $\overrightarrow{AG} = \overrightarrow{CB}$) et $R(G) = J$ (car $i(1 - i) = 1 + i$), donc $f(A) = J$ et $S(A) = h(J) = J$ ; et $S(C) = h(C)$ est le milieu $M$ de $[JC]$. Comme l'angle de $S$ est $\dfrac{\pi}{2}$, $\left(\overrightarrow{KA}, \overrightarrow{KJ}\right) = \dfrac{\pi}{2}$ et $\left(\overrightarrow{KC}, \overrightarrow{KM}\right) = \dfrac{\pi}{2}$ : $K$ est sur le cercle de diamètre $[AJ]$ (qui passe par $B$ et $C$) et sur le cercle de diamètre $[CM]$.

Conclusion : ces deux cercles se coupent en $C$ et en $K$ : **$K$ est leur second point commun**, $K\left(\dfrac{2}{5} ; \dfrac{6}{5}\right)$.

**4. a)** Le rapport et l'angle de $S'$ se lisent sur $\dfrac{z_O - z_E}{z_F - z_E}$ (centre $E$). Avec $z_O-z_E=\dfrac{1+i}2$ et $z_F-z_E=1-i$ :
$$\dfrac{z_O - z_E}{z_F - z_E} = \dfrac{\frac{1 + i}{2}}{1 - i} = \dfrac{(1 + i)^2}{4} = \dfrac{i}{2}.$$

Conclusion : **$S'$ est la similitude directe de centre $E$, de rapport $\dfrac{1}{2}$ et d'angle $\dfrac{\pi}{2}$**, $S'(z) = -1 + \dfrac{i}{2}(z + 1)$.

On enchaîne : $S'(B) = -1 + \dfrac i2\times2 = -1 + i = z_D$, puis $S(D) = \dfrac{i}{2}(-1 + i) + 1 + i = -\dfrac i2-\dfrac12+1+i = \dfrac{1 + i}{2} = z_I$.

Conclusion : **$S \circ S'(B) = I$**.

**b)** La composée a pour rapport le produit des rapports et pour angle la somme des angles ; une similitude directe d'angle $\pi$ est une homothétie de rapport négatif.

$S \circ S'$ est une similitude directe de rapport $\dfrac{1}{2} \times \dfrac{1}{2} = \dfrac{1}{4}$ et d'angle $\dfrac{\pi}{2} + \dfrac{\pi}{2} = \pi$.

Conclusion : **c'est une homothétie de rapport $-\dfrac{1}{4}$**. En complexes : $S \circ S'(z) = -\dfrac{1}{4}z + \dfrac{3}{4} + \dfrac{i}{2}$.

**c)** On traduit $S \circ S'(B) = I$ avec le centre $\Omega$ et le rapport $-\dfrac14$ : $\overrightarrow{\Omega I} = -\dfrac{1}{4}\overrightarrow{\Omega B}$, soit $\overrightarrow{\Omega B} + 4\,\overrightarrow{\Omega I} = \vec 0$.

Conclusion : **$\Omega = \text{bar}\{(B, 1) ; (I, 4)\}$**, $z_\Omega = \dfrac{1 + 2(1 + i)}{5} = \dfrac{3 + 2i}{5}$ : $\Omega$ est sur $[BI]$ avec $I\Omega = \dfrac{1}{5}IB$.
