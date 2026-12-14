**1) a)** On remplace $z$ par $2\sqrt{2}$ en calculant d'abord ses puissances, puis on met $\sqrt{2}$ en facteur.
$$(2\sqrt{2})^2 = 4 \times 2 = 8, \qquad (2\sqrt{2})^3 = 8 \times 2\sqrt{2} = 16\sqrt{2}, \qquad 12 \times 2\sqrt{2} = 24\sqrt{2}$$

Conclusion : $P(2\sqrt{2}) = 16\sqrt{2} - 4\sqrt{2} \times 8 + 24\sqrt{2} - 8\sqrt{2} = (16 - 32 + 24 - 8)\sqrt{2} = 0$.

**b)** Comme $P(2\sqrt{2}) = 0$, on peut factoriser par $z - 2\sqrt{2}$. On développe la forme proposée et on identifie les coefficients avec ceux de $P$ : $a - 2\sqrt{2} = -4\sqrt{2}$ et $-2\sqrt{2}\,b = -8\sqrt{2}$.

Conclusion : $(z - 2\sqrt{2})(z^2 + az + b) = z^3 + (a - 2\sqrt{2})z^2 + (b - 2\sqrt{2}\,a)z - 2\sqrt{2}\,b$. Par identification : $a = -2\sqrt{2}$ et $b = 4$ (on vérifie $b - 2\sqrt{2}\,a = 4 + 8 = 12$).

**c)** $P(z) = 0 \iff z = 2\sqrt{2}$ ou $z^2 - 2\sqrt{2}\,z + 4 = 0$. On résout l'équation du second degré avec le discriminant réduit ($b' = -\sqrt{2}$), qui est négatif.
$$z = -b' \pm i\sqrt{2} = \sqrt{2} \pm i\sqrt{2}$$

Conclusion : $z^2 - 2\sqrt{2}\,z + 4 = 0$ : $\Delta' = 2 - 4 = -2 = (i\sqrt{2})^2$, d'où $z = \sqrt{2} \pm i\sqrt{2}$. Solutions : $2\sqrt{2}$, $\sqrt{2} + i\sqrt{2}$ et $\sqrt{2} - i\sqrt{2}$.

**2) a)** Chaque affixe $x + iy$ donne le point de coordonnées $(x;y)$ ; on prend $\sqrt{2} \approx 1{,}41$ et $2\sqrt{2} \approx 2{,}83$.

Conclusion : on place $A(\sqrt{2};-\sqrt{2})$, $B(2\sqrt{2};0)$ et $C(\sqrt{2};\sqrt{2})$ : l'abscisse est la partie réelle de l'affixe, l'ordonnée sa partie imaginaire.

**b)** Pour le triangle, on calcule le quotient $\dfrac{z_C - z_B}{z_A - z_B}$ (module : rapport des longueurs ; argument : angle en $B$). Pour le quadrilatère, on compare les milieux des diagonales, puis on utilise le triangle.
$$\dfrac{-1 + i}{-1 - i} = \dfrac{(-1 + i)(-1 + i)}{(-1)^2 + 1^2} = \dfrac{1 - 2i - 1}{2} = -i$$

Conclusion : $\dfrac{z_C - z_B}{z_A - z_B} = \dfrac{-\sqrt{2} + i\sqrt{2}}{-\sqrt{2} - i\sqrt{2}} = \dfrac{-1 + i}{-1 - i} = -i$. Donc $BC = BA$ et $(\overrightarrow{BA}, \overrightarrow{BC}) \equiv -\dfrac{\pi}{2} \ [2\pi]$ : $ABC$ est **rectangle isocèle en $B$**.

$z_A + z_C = 2\sqrt{2} = z_O + z_B$ : les diagonales $[AC]$ et $[OB]$ ont le même milieu, donc $OABC$ est un parallélogramme. Il a un angle droit en $B$ et deux côtés consécutifs égaux ($BA = BC = 2$) : $OABC$ est un **carré**.

**3) a)** On remplace $z$ par $2\sqrt{2}$, on simplifie par $\sqrt{2}$, puis on multiplie par le conjugué du dénominateur.
$$(1 - i)^2 = 1 - 2i + i^2 = -2i, \qquad (1 + i)(1 - i) = 2$$

Conclusion : $f(z_B) = \dfrac{\sqrt{2} - i\sqrt{2}}{\sqrt{2} + i\sqrt{2}} = \dfrac{1 - i}{1 + i} = \dfrac{(1 - i)^2}{2} = -i$.

Comme $f(z) = \dfrac{z - z_C}{z - z_A}$ : $BC = BA$ et $(\overrightarrow{BA}, \overrightarrow{BC}) \equiv -\dfrac{\pi}{2}$ ; on retrouve que $ABC$ est rectangle isocèle en $B$.

**b)** On écrit $f(z) = \dfrac{z - z_C}{z - z_A}$, donc $|f(z)| = \dfrac{MC}{MA}$. Un module égal à $1$ signifie que $M$ est à égale distance de $A$ et de $C$.

$A$ et $C$ ont la même abscisse et des ordonnées opposées.

Conclusion : $|f(z)| = 1 \iff MC = MA$ : $\Gamma_1$ est la **médiatrice de $[AC]$**, c'est-à-dire l'axe des abscisses ($A$ et $C$ sont symétriques par rapport à cet axe).

**c)** Un complexe non nul est imaginaire pur quand son argument vaut $\dfrac{\pi}{2}$ modulo $\pi$ ; ici l'argument de $f(z)$ est $(\overrightarrow{MA}, \overrightarrow{MC})$. On ajoute le cas $f(z) = 0$, c'est-à-dire $M = C$.

Le milieu de $[AC]$ a pour affixe $\dfrac{z_A + z_C}{2} = \sqrt{2}$, et $\dfrac{AC}{2} = \dfrac{|2i\sqrt{2}|}{2} = \sqrt{2}$.

Conclusion : $f(z)$ imaginaire pur $\iff M = C$ ou $(\overrightarrow{MA}, \overrightarrow{MC}) \equiv \dfrac{\pi}{2} \ [\pi]$ : $\Gamma_2$ est le **cercle de diamètre $[AC]$ privé de $A$**, de centre le point d'affixe $\sqrt{2}$ et de rayon $\sqrt{2}$.

**d)** On réduit $f(z) - 1$ au même dénominateur : le $z$ disparaît du numérateur, ce qui ramène la condition à une distance $MA$.
$$z_A - z_C = (\sqrt{2} - i\sqrt{2}) - (\sqrt{2} + i\sqrt{2}) = -2i\sqrt{2}, \qquad \dfrac{2\sqrt{2}}{MA} = \sqrt{2} \iff MA = 2$$

Conclusion : $f(z) - 1 = \dfrac{z_A - z_C}{z - z_A} = \dfrac{-2i\sqrt{2}}{z - z_A}$, donc $|f(z) - 1| = \dfrac{2\sqrt{2}}{MA}$. Ainsi $|f(z) - 1| = \sqrt{2} \iff MA = 2$ : $\Gamma_3$ est le **cercle de centre $A$ et de rayon $2$**.

**e)** On vérifie, pour $O$ et $B$, la propriété qui définit chaque ensemble (la description géométrique trouvée en b), c) et d)).
$$|z_A| = \sqrt{2 + 2} = 2, \qquad |z_O - \sqrt{2}| = |z_B - \sqrt{2}| = \sqrt{2}$$

Conclusion : $O$ et $B$ sont sur l'axe des abscisses : ils sont sur $\Gamma_1$. Ils sont à la distance $\sqrt{2}$ du point d'affixe $\sqrt{2}$, donc sur $\Gamma_2$. Enfin $OA = |z_A| = 2$ et $BA = 2$, donc $O, B \in \Gamma_3$.
