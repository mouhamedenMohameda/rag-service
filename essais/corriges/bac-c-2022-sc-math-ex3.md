On prend $AB$ comme unité, repère orthonormé direct d'origine $A$ d'axe $(AB)$, et on note $w = e^{i\frac{\pi}{3}}$ : $z_A = 0$, $z_B = 1$, $z_D = w$, $z_C = z_B+z_D = 1 + w$ (losange : $\overrightarrow{AC}=\overrightarrow{AB}+\overrightarrow{AD}$), $z_E = 2z_B = 2$, $z_F = 2z_D = 2w$. Les triangles $ABD$ et $BCD$ sont équilatéraux. On utilisera $w^2=w-1$ et $w\bar w=1$.

**1. a)** On construit le losange à partir de l'angle de $60°$, puis $E$ et $F$ par symétrie centrale.

Conclusion : figure : losange $ABCD$ d'angle $60°$ en $A$, $E$ sur $(AB)$ avec $B$ milieu de $[AE]$, $F$ sur $(AD)$ avec $D$ milieu de $[AF]$.

**b)** Un triangle est équilatéral direct s'il a deux côtés égaux issus d'un sommet formant un angle orienté de $\dfrac\pi3$. $E$ et $F$ étant les symétriques de $A$ par rapport à $B$ et $D$ : $AE = 2AB = 2AD = AF$, et $E\in[AB)$, $F\in[AD)$ donnent $\left(\overrightarrow{AE}, \overrightarrow{AF}\right) = \left(\overrightarrow{AB}, \overrightarrow{AD}\right) = \dfrac{\pi}{3}$.

Conclusion : **le triangle $AEF$ est équilatéral direct**. De plus le milieu de $[EF]$ a pour affixe $\dfrac{2+2w}{2}=1 + w = z_C$ : **$C$ est le milieu de $[EF]$** (théorème des milieux : $\overrightarrow{BC} = \overrightarrow{AD} = \dfrac{1}{2}\overrightarrow{AF}$).

**2. a)** Une isométrie conserve les distances ; on vérifie d'abord la compatibilité, puis on cherche l'écriture $f(z) = \alpha\bar z + \beta$ avec $|\alpha|=1$. $DF = BE = 1$ et $D \neq F$, donc un tel antidéplacement existe et est unique.

On traduit $f(D)=B$ et $f(F)=E$ : $\alpha\bar w + \beta = 1$ et $2\alpha\bar w + \beta = 2$. Par soustraction, $\alpha\bar w = 1$, donc $\alpha = w$ (car $w\bar w=1$) et $\beta = 0$ : $f(z) = w\bar z$.

$f(A) = A$ : un antidéplacement ayant un point fixe est une symétrie orthogonale, **$f$ est une symétrie orthogonale** ; son axe passe par $A$ et par le milieu $C$ de $[EF]$ ($f$ échange $E$ et $F$ puisque $f(F) = E$ et $f\circ f=\mathrm{Id}$, donc l'axe est la médiatrice de $[EF]$).

Conclusion : **$f = s_{(AC)}$.**

**b)** Un déplacement est une translation ou une rotation ; on écarte la translation en comparant les vecteurs. $f$ est un déplacement. $\overrightarrow{DF} = \overrightarrow{AD}$ et $\overrightarrow{BE} = \overrightarrow{AB}$ ne sont pas égaux, donc $f$ n'est pas une translation : **$f$ est une rotation $r$**, d'angle $\left(\overrightarrow{DF}, \overrightarrow{BE}\right) = \left(\overrightarrow{AD}, \overrightarrow{AB}\right) = -\dfrac{\pi}{3}$.

Son écriture est donc $r(z) = \bar w z + b$ (car $e^{-i\pi/3}=\bar w$), et $r(D) = B$ donne $\bar w w + b = 1$, donc $b = 0$ ; le centre est le point fixe $0$.

Conclusion : **$r$ est la rotation de centre $A$ et d'angle $-\dfrac{\pi}{3}$**.

**3. a)** Une similitude directe est déterminée de façon unique par deux points distincts et leurs deux images distinctes. On vérifie : $A \neq F$ et $E \neq C$.

Conclusion : il existe une unique similitude directe $s$ telle que $s(A) = E$ et $s(F) = C$.

**b)** Le coefficient $a$ de $s(z)=az+b$ vaut $\dfrac{z_C - z_E}{z_F - z_A}$ ; son module est le rapport et son argument l'angle. Avec $w - 1 = w^2 = e^{i\frac{2\pi}{3}}$ :
$$\dfrac{z_C - z_E}{z_F - z_A} = \dfrac{w - 1}{2w} = \dfrac{e^{i\frac{2\pi}{3}}}{2e^{i\frac{\pi}{3}}} = \dfrac{1}{2}e^{i\frac{\pi}{3}}.$$

Conclusion : **Rapport $\dfrac{1}{2}$, angle $\dfrac{\pi}{3}$** ; avec $s(0)=2$, $s(z) = \dfrac{w}{2}z + 2$.

**c)** On utilise le critère angulaire de cocyclicité : deux angles orientés égaux interceptant la même corde $[AE]$. $s(A) = E$ donne $\left(\overrightarrow{IA}, \overrightarrow{IE}\right) = \dfrac{\pi}{3}$ et, dans le triangle équilatéral direct, $\left(\overrightarrow{FA}, \overrightarrow{FE}\right) = \dfrac{\pi}{3}$.

Conclusion : ces angles sont égaux, donc **$I$, $A$, $E$, $F$ sont cocycliques : $I$ est sur le cercle circonscrit à $AEF$**.

**d)** On montre que $[AI]$ est un diamètre du cercle, puis on utilise la position du centre. Dans le triangle $IAE$ : $IE = \dfrac{1}{2}IA$ et $\widehat{AIE} = \dfrac{\pi}{3}$ ; la formule d'Al-Kashi donne
$$AE^2 = IA^2 + \dfrac{IA^2}{4} - IA^2 \cdot \dfrac{1}{2} = \dfrac{3}{4}IA^2 = IA^2 - IE^2,$$
donc $IA^2=AE^2+IE^2$ : le triangle $IAE$ est rectangle en $E$. $[AI]$ est donc un diamètre du cercle circonscrit à $AEF$, qui passe par son centre ; ce centre est sur la médiane $(AC)$ du triangle équilatéral.

Conclusion : **$I \in (AC)$.**

En complexes, $I$ est le point fixe de $s$ : $z_I = \dfrac{w}{2}z_I+2$, donc $z_I = \dfrac{2}{1 - \frac{w}{2}} = 2 + \dfrac{2\sqrt{3}}{3}i = \dfrac{4}{3}z_C$ : $I$ est sur $(AC)$ au-delà de $C$, avec $AI = \dfrac{4}{3}AC$ (point diamétralement opposé à $A$).

**4. a)** La composée de deux similitudes directes est une similitude directe dont le rapport est le produit des rapports et l'angle la somme des angles. $h = s \circ r$ est une similitude directe de rapport $\dfrac{1}{2} \times 1 = \dfrac{1}{2}$ et d'angle $\dfrac{\pi}{3} - \dfrac{\pi}{3} = 0$ ; une similitude directe d'angle nul et de rapport différent de $1$ est une homothétie.

Conclusion : **$h$ est une homothétie de rapport $\dfrac{1}{2}$**. En complexes : $h(z) = \dfrac{w}{2}\bar w z + 2 = \dfrac{1}{2}z + 2$.

**b)** On utilise l'image d'un point connu : $A$ est fixe par $r$. $h(A) = s(r(A)) = s(A) = E$, donc, $\Omega$ étant le centre et $\dfrac12$ le rapport, $\overrightarrow{\Omega E} = \dfrac{1}{2}\overrightarrow{\Omega A}$, soit $\overrightarrow{\Omega A} - 2\overrightarrow{\Omega E} = \vec 0$ (somme des coefficients $1-2=-1\neq0$).

Conclusion : **$\Omega = \text{bar}\{(A, 1) ; (E, -2)\}$**. $z_\Omega = \dfrac{0 - 2 \times 2}{1 - 2} = 4$ : $\Omega$ est sur $(AB)$, avec $E$ milieu de $[A\Omega]$.
