**1) a)** On remplace $z$ par $i$ dans $P(z)$, puis on factorise par $(z - i)$ en identifiant les coefficients.

Puissances : $i^2 = -1$ et $i^3 = -i$. Puis chaque terme :
- $-(6 + 5i)i^2 = -(6 + 5i)(-1) = 6 + 5i$ ;
- $(1 + 20i)i = i + 20i^2 = -20 + i$.

Donc
$$P(i) = -i - (6+5i)(-1) + (1+20i)i + 14 - 5i = -i + 6 + 5i + i - 20 + 14 - 5i = 0.$$

Comme $i$ est racine de $P$, on peut factoriser par $(z - i)$. On développe la forme cherchée :
$$(z - i)(z^2 + az + b) = z^3 + (a - i)z^2 + (b - ia)z - ib.$$

Par identification avec $P(z)$ :
- coefficient de $z^2$ : $a - i = -6 - 5i$, donc $a = -6 - 4i$ ;
- terme constant : $-ib = 14 - 5i$, donc $b = \dfrac{14 - 5i}{-i} = \dfrac{(14 - 5i)\,i}{1} = 5 + 14i$ ;
- coefficient de $z$ : on vérifie $b - ia = 5 + 14i - i(-6 - 4i) = 5 + 14i + 6i - 4 = 1 + 20i$ ✓.

Conclusion : $P(i) = 0$, $a = -6 - 4i$, $b = 5 + 14i$, et $P(z) = (z - i)\big(z^2 - (6+4i)z + 5 + 14i\big)$.

**b)** Un produit est nul si et seulement si l'un des facteurs est nul : $P(z) = 0 \iff z = i$ ou $z^2 - (6+4i)z + 5 + 14i = 0$.

On calcule le discriminant de l'équation du second degré :
$$\Delta = (6+4i)^2 - 4(5+14i) = 36 + 48i - 16 - 20 - 56i = -8i.$$

On cherche une racine carrée de $-8i$. On remarque que $(2 - 2i)^2 = 4 - 8i + 4i^2 = -8i$ ; on prend $\delta = 2 - 2i$.

Les solutions sont
$$z' = \dfrac{6 + 4i + 2 - 2i}{2} = 4 + i \quad \text{et} \quad z'' = \dfrac{6 + 4i - 2 + 2i}{2} = 2 + 3i.$$

Conclusion : $S = \{\,i \ ;\ 4 + i \ ;\ 2 + 3i\,\}$.

**2) a)** Une similitude directe de centre $A$ a une écriture de la forme $z' - z_A = a(z - z_A)$, où $a$ est un complexe non nul. La condition $s(B) = C$ donne $z_C - z_A = a(z_B - z_A)$, donc
$$a = \dfrac{z_C - z_A}{z_B - z_A} = \dfrac{2 + 3i - i}{4 + i - i} = \dfrac{2 + 2i}{4} = \dfrac{1+i}{2}.$$

On remplace : $z' = \dfrac{1+i}{2}(z - i) + i$. On développe $\dfrac{1+i}{2} \times (-i) = \dfrac{-i - i^2}{2} = \dfrac{1 - i}{2}$, puis on ajoute $i$ : $\dfrac{1 - i}{2} + i = \dfrac{1 + i}{2}$.

Conclusion : $\boxed{z' = \dfrac{1+i}{2}\,z + \dfrac{1+i}{2}}$.

**b)** Le rapport de $s$ est le module de $a$ et un angle est un argument de $a$. On met $a$ sous forme exponentielle :
$$\left|\dfrac{1 + i}{2}\right| = \dfrac{\sqrt{2}}{2}, \qquad \dfrac{1+i}{2} = \dfrac{\sqrt{2}}{2}\left(\dfrac{\sqrt{2}}{2} + i\dfrac{\sqrt{2}}{2}\right) = \dfrac{\sqrt{2}}{2}e^{i\pi/4}.$$

Conclusion : $s$ a pour rapport $\dfrac{\sqrt{2}}{2}$ et pour angle $\dfrac{\pi}{4}$.

**3) a)** On interprète géométriquement le quotient. Pour $M \neq B$, on a $\dfrac{z - i}{z - 4 - i} = \dfrac{z - z_A}{z - z_B}$.

Ce quotient est imaginaire pur (ou nul) dans deux cas :
- il est nul, c'est-à-dire $z = z_A$ : $M = A$ ;
- il est non nul et a pour argument $\pm\dfrac{\pi}{2}$ : un argument de $\dfrac{z_A - z}{z_B - z}$ est une mesure de $\left(\overrightarrow{MB}, \overrightarrow{MA}\right)$, donc $(\overrightarrow{MB}, \overrightarrow{MA}) \equiv \dfrac{\pi}{2}\ [\pi]$ : les droites $(MA)$ et $(MB)$ sont perpendiculaires.

Un point $M$, distinct de $A$ et $B$, tel que l'angle $\widehat{AMB}$ soit droit est sur le cercle de diamètre $[AB]$. En ajoutant $A$ et en excluant $B$ (où le quotient n'est pas défini) :

$\Gamma_1$ est le **cercle de diamètre $[AB]$ privé de $B$**. Son centre est le milieu de $[AB]$, d'affixe $\dfrac{i + 4 + i}{2} = 2 + i$, et son rayon vaut $\dfrac{AB}{2} = \dfrac{|4|}{2} = 2$.

De même, $\dfrac{z - i}{z - 2 - 3i} = \dfrac{z - z_A}{z - z_C}$, et le même raisonnement donne :

$\Gamma_2$ est le **cercle de diamètre $[AC]$ privé de $C$**. Son centre a pour affixe $\dfrac{i + 2 + 3i}{2} = 1 + 2i$ et son rayon vaut $\dfrac{AC}{2} = \dfrac{|2 + 2i|}{2} = \sqrt{2}$.

Conclusion : $\Gamma_1$ est le cercle de centre $2 + i$ et de rayon $2$ privé de $B$ ; $\Gamma_2$ est le cercle de centre $1 + 2i$ et de rayon $\sqrt{2}$ privé de $C$.

**b)** On utilise les propriétés de la similitude $s$ : elle transforme un cercle en cercle, le centre en centre, et conserve les angles orientés.

On a $s(A) = A$ (centre de $s$) et $s(B) = C$. Le cercle de diamètre $[AB]$ a pour image le cercle de diamètre $[s(A)s(B)] = [AC]$, car l'image du milieu de $[AB]$ est le milieu de $[AC]$ et les distances sont multipliées par le rapport. De plus, $s$ est bijective, et le point exclu $B$ a pour image le point exclu $C$.

On peut aussi le vérifier par le calcul : si $M' = s(M)$, alors $z' - z_A = a(z - z_A)$ et $z' - z_C = a(z - z_B)$, donc $\dfrac{z' - z_A}{z' - z_C} = \dfrac{z - z_A}{z - z_B}$. Ces deux quotients sont imaginaires purs en même temps.

Conclusion : donc $s(\Gamma_1) = \Gamma_2$.
