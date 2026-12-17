**1) a)** On vérifie que $2$ est racine en remplaçant $z$ par $2$ :
$$P(2) = 8 - 4(7+3i) + 2(12+15i) - 4 - 18i = 8 - 28 - 12i + 24 + 30i - 4 - 18i = 0.$$

$2$ étant racine, $P(z)$ se factorise par $(z - 2)$. On développe $(z - 2)(z^2 + az + b) = z^3 + (a - 2)z^2 + (b - 2a)z - 2b$ et on identifie les coefficients avec ceux de $P$ :
$$a - 2 = -7 - 3i, \qquad -2b = -4 - 18i.$$
D'où $a = -5 - 3i$ et $b = 2 + 9i$ ; on contrôle avec le coefficient de $z$ : $b - 2a = 2 + 9i + 10 + 6i = 12 + 15i$.

Conclusion : $P(2) = 0$ et par identification : $a = -5 - 3i$, $b = 2 + 9i$, donc $P(z) = (z - 2)\big(z^2 - (5+3i)z + 2 + 9i\big)$.

**b)** Un produit est nul si et seulement si l'un des facteurs est nul : $z = 2$ ou $z^2 - (5+3i)z + 2 + 9i = 0$. On résout l'équation du second degré par le discriminant :
$$\Delta = (5+3i)^2 - 4(2+9i) = 16 + 30i - 8 - 36i = 8 - 6i = (3 - i)^2.$$
(On vérifie : $(3 - i)^2 = 9 - 6i - 1 = 8 - 6i$.)

Racines : $\dfrac{5 + 3i \pm (3 - i)}{2}$, soit $\dfrac{8 + 2i}{2} = 4 + i$ et $\dfrac{2 + 4i}{2} = 1 + 2i$.

Conclusion : $S = \{\,2 \ ;\ 4 + i \ ;\ 1 + 2i\,\}$.

**c)** On range les solutions par parties imaginaires croissantes ($0 \le 1 \le 2$) : $z_A = 2$, $z_B = 4 + i$, $z_D = 1 + 2i$.

Pour la nature du triangle, on compare les vecteurs issus de $A$ :
$$z_D - z_A = -1 + 2i = i(2 + i) = i(z_B - z_A).$$
Multiplier par $i$ correspond à une rotation d'angle $\dfrac{\pi}{2}$ : les longueurs sont égales et l'angle est droit.

Conclusion : $AB = AD = \sqrt{5}$ et $(\overrightarrow{AB}, \overrightarrow{AD}) = \dfrac{\pi}{2}$. $ABD$ est **rectangle isocèle direct en $A$**.

**2) a)** On détermine d'abord $C$. $ABD$ étant rectangle isocèle en $A$, le symétrique $C$ de $A$ par rapport à $(BD)$ fait de $ABCD$ un carré : $\overrightarrow{AC} = \overrightarrow{AB} + \overrightarrow{AD}$, d'où
$$z_C = z_B + z_D - z_A = 3 + 3i.$$

La somme des coefficients vaut $9 - 6 + 2 = 5 \ne 0$, donc le barycentre existe ; son affixe est la moyenne pondérée des affixes :
$$z_G = \dfrac{9\cdot 2 - 6(4+i) + 2(3+3i)}{5} = \dfrac{18 - 24 - 6i + 6 + 6i}{5} = \dfrac{0}{5} = 0.$$

Conclusion : le barycentre est le **point $O$**.

**b)** On réduit la somme pondérée grâce au barycentre $O$ (coefficients de somme $5$) : en introduisant $O$ dans chaque distance, les termes croisés s'annulent. On a $OA^2 = 4$, $OB^2 = 17$, $OC^2 = 18$ :
$$9MA^2 - 6MB^2 + 2MC^2 = 5MO^2 + 9OA^2 - 6OB^2 + 2OC^2 = 5MO^2 + 36 - 102 + 36 = 5MO^2 - 30.$$

On résout : $5MO^2 - 30 = -10 \iff MO^2 = 4 \iff MO = 2$.

Conclusion : $5MO^2 - 30 = -10 \iff MO = 2$ : $\Gamma_1$ est le **cercle de centre $O$ et de rayon $2$**.

**c)** La somme des coefficients est nulle ($4 - 6 + 2 = 0$) : il n'y a pas de barycentre, on calcule en coordonnées. Les termes en $x^2$ et $y^2$ disparaissent. Avec $M(x;y)$ :
$$4\big[(x-2)^2 + y^2\big] - 6\big[(x-4)^2 + (y-1)^2\big] + 2\big[(x-3)^2 + (y-3)^2\big] = 20x - 50.$$
(Termes en $x$ : $-16 + 48 - 12 = 20$ ; en $y$ : $12 - 12 = 0$ ; constantes : $16 - 102 + 36 = -50$.)

$20x - 50 = -10 \iff x = 2$.

Conclusion : $\Gamma_2$ est la **droite d'équation $x = 2$** (perpendiculaire à $(OA)$ en $A$).

**d)** On réduit chacun des deux vecteurs. Le premier, d'après a) : $9\overrightarrow{MA} - 6\overrightarrow{MB} + 2\overrightarrow{MC} = 5\overrightarrow{MO}$. Le second a des coefficients de somme $1$ : $\overrightarrow{MA} - \overrightarrow{MB} + \overrightarrow{MC} = \overrightarrow{MD'}$, où $D'$ a pour affixe $z_A - z_B + z_C = 1 + 2i$ : $D' = D$.

L'équation devient $5\,\overrightarrow{MO}\cdot\overrightarrow{MD} = 10 \iff \overrightarrow{MO}\cdot\overrightarrow{MD} = 2$. On utilise le milieu $K$ de $[OD]$, $K\left(\frac{1}{2};1\right)$, et $OD^2 = 5$ :
$$\overrightarrow{MO}\cdot\overrightarrow{MD} = MK^2 - \dfrac{OD^2}{4} = MK^2 - \dfrac{5}{4}.$$

$MK^2 - \dfrac{5}{4} = 2 \iff MK^2 = \dfrac{13}{4}$.

Conclusion : $\Gamma_3$ est le **cercle de centre $K\left(\frac{1}{2};1\right)$ et de rayon $\dfrac{\sqrt{13}}{2}$**.

**3)** Une similitude directe s'écrit $z' = \alpha z + \beta$. Les conditions $S(A) = B$ et $S(B) = D$ donnent par soustraction $z_D - z_B = \alpha(z_B - z_A)$ :
$$S : z' = \alpha z + \beta, \quad \alpha = \dfrac{z_D - z_B}{z_B - z_A} = \dfrac{-3 + i}{2 + i} = -1 + i, \quad \beta = z_B - \alpha z_A = 6 - i.$$

$|\alpha| = \sqrt{2}$, $\arg\alpha = \dfrac{3\pi}{4}$ ; le centre est le point fixe, $z = \alpha z + \beta$ : $S$ : rapport $\sqrt{2}$, angle $\dfrac{3\pi}{4}$, centre $\Omega$ d'affixe $\dfrac{\beta}{1 - \alpha} = \dfrac{6 - i}{2 - i} = \dfrac{13 + 4i}{5}$.

Composer $n$ fois des similitudes de même centre multiplie les rapports et additionne les angles. $S_n = S^n$ est la similitude de centre $\Omega$, de rapport $(\sqrt{2})^n$ et d'angle $\dfrac{3n\pi}{4}$.

**a)** On applique la formule pour $n = 2018$, puis on ramène l'angle à sa mesure principale. $n = 2018$ : rapport $(\sqrt{2})^{2018} = 2^{1009}$, angle
$$\dfrac{3 \times 2018\,\pi}{4} = 1513\pi + \dfrac{\pi}{2} \equiv \pi + \dfrac{\pi}{2} \equiv -\dfrac{\pi}{2}\ [2\pi].$$

Conclusion : $S_{2018}$ est la similitude directe de centre $\Omega\left(\frac{13}{5};\frac{4}{5}\right)$, de rapport $2^{1009}$ et d'angle $-\dfrac{\pi}{2}$.

**b)** Une similitude directe d'angle nul (modulo $2\pi$) est une homothétie de rapport positif. Il suffit donc que $\dfrac{3N\pi}{4}$ soit un multiple de $2\pi$, c'est-à-dire que $8$ divise $3N$, donc $N$.

$N = 2020^{2020} = 4^{2020}\times 505^{2020}$ est multiple de $8$, donc $\dfrac{3N\pi}{4}$ est un multiple de $2\pi$ : l'angle est nul.

Conclusion : $S_N$ est l'**homothétie de centre $\Omega$ et de rapport $(\sqrt{2})^N > 0$**.
