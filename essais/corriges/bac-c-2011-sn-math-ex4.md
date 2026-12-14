On prend $a$ comme unité et le repère orthonormé direct d'origine $A$ et d'axe $(AB)$. On note $w = e^{i\frac{\pi}{3}}$. Les affixes sont : $z_A = 0$, $z_B = 1$, $z_C = w = \dfrac{1}{2} + i\dfrac{\sqrt{3}}{2}$, $z_G = \dfrac{1}{2} + i\dfrac{\sqrt{3}}{6}$, $z_I = \dfrac{3}{4} + i\dfrac{\sqrt{3}}{4}$, $z_J = \dfrac{1}{4} + i\dfrac{\sqrt{3}}{4}$, $z_K = \dfrac{1}{2}$.

**1. a)** On trace le triangle équilatéral direct $ABC$ avec $[AB]$ horizontal, son centre $G$ (intersection des médianes) et les milieux $I$, $J$, $K$ des côtés. La figure sera complétée au fil des questions.

**b)** On rappelle qu'un déplacement qui envoie deux points distincts $I$, $B$ sur deux points $A$, $J$ existe et est unique dès que $IB = AJ$ ; c'est une rotation si $\overrightarrow{IB} \neq \overrightarrow{AJ}$, une translation sinon.

- $IB = \dfrac{BC}{2} = \dfrac{a}{2}$ et $AJ = \dfrac{AC}{2} = \dfrac{a}{2}$, donc $IB = AJ$, avec $I \neq B$ ;
- $\overrightarrow{IB}$ est parallèle à $(BC)$ et $\overrightarrow{AJ}$ à $(AC)$ : ils ne sont pas colinéaires, donc pas égaux.

Conclusion : il existe **une unique rotation $r_1$** qui transforme $I$ en $A$ et $B$ en $J$.

**c)** *Angle.* L'angle de $r_1$ est $\left(\overrightarrow{IB}, \overrightarrow{AJ}\right)$ :

$$\dfrac{z_J - z_A}{z_B - z_I} = \dfrac{\frac{1}{4} + i\frac{\sqrt{3}}{4}}{\frac{1}{4} - i\frac{\sqrt{3}}{4}} = \dfrac{e^{i\pi/3}}{e^{-i\pi/3}} = e^{i\frac{2\pi}{3}}.$$

*Centre.* $r_1(z) = e^{i\frac{2\pi}{3}}z + b$ avec $r_1(I) = A$, donc $b = -e^{i\frac{2\pi}{3}}z_I = \dfrac{3}{4} - i\dfrac{\sqrt{3}}{4}$. Le centre a pour affixe

$$\dfrac{b}{1 - e^{i\frac{2\pi}{3}}} = \dfrac{\frac{3}{4} - i\frac{\sqrt{3}}{4}}{\frac{3}{2} - i\frac{\sqrt{3}}{2}} = \dfrac{1}{2} = z_K.$$

Géométriquement, on vérifie $KI = KA = \dfrac{a}{2}$, $KB = KJ = \dfrac{a}{2}$ et $\left(\overrightarrow{KI}, \overrightarrow{KA}\right) = \dfrac{2\pi}{3}$.

Conclusion : **$r_1$ est la rotation de centre $K$ et d'angle $\dfrac{2\pi}{3}$**.

**2. a)** *Image de $C$.* $IC = \dfrac{a}{2}$ et $IJ = \dfrac{AB}{2} = \dfrac{a}{2}$ (théorème des milieux), et $CJ = \dfrac{a}{2}$ : le triangle $CIJ$ est équilatéral. Il est direct, donc $\left(\overrightarrow{IC}, \overrightarrow{IJ}\right) = \dfrac{\pi}{3}$ et **$r_2(C) = J$**.

*Image de $J$.* De même, $IJK$ est le triangle des milieux, équilatéral direct ($IJ = JK = KI = \dfrac{a}{2}$), donc $\left(\overrightarrow{IJ}, \overrightarrow{IK}\right) = \dfrac{\pi}{3}$ et **$r_2(J) = K$**.

**b)** Une rotation transforme une droite en une droite. Les points $C$ et $J$ sont sur $(AC)$, distincts, donc $(AC) = (CJ)$ et

$$r_2\big((AC)\big) = \big(r_2(C)\,r_2(J)\big) = (JK).$$

Conclusion : **$r_2\big((AC)\big) = (JK)$**, la droite des milieux parallèle à $(BC)$.

**3. a)** $G$ est situé aux deux tiers de chaque médiane à partir du sommet. Sur la médiane $[AI]$ : $\overrightarrow{GA} = -2\overrightarrow{GI}$, donc $\overrightarrow{GI} = -\dfrac{1}{2}\overrightarrow{GA}$, c'est-à-dire $h(A) = I$. De même sur les médianes $[BJ]$ et $[CK]$ : $h(B) = J$ et $h(C) = K$.

Conclusion : **l'image du triangle $ABC$ par $h$ est le triangle $IJK$.**

**b)** Une homothétie de rapport $-\dfrac{1}{2}$ est une similitude directe de rapport $\dfrac{1}{2}$ et d'angle $\pi$ ; une rotation est une similitude directe de rapport $1$. La composée de deux similitudes directes est une similitude directe ; les rapports se multiplient et les angles s'ajoutent.

Conclusion : **$s$ est une similitude directe, de rapport $\dfrac{1}{2} \times 1 = \dfrac{1}{2}$ et d'angle $\pi + \dfrac{2\pi}{3} = -\dfrac{\pi}{3} \pmod{2\pi}$**.

**c)** $s(A) = r_1\big(h(A)\big) = r_1(I) = A$. Une similitude directe qui n'est pas une translation a un unique point fixe, son centre.

Conclusion : $s(A) = A$, donc **$A$ est le centre de $s$**.

**d)** Une similitude directe de centre $A$, de rapport $k$ et d'angle $\theta$ est la composée (commutative) de l'homothétie de centre $A$ et de rapport $k$ et de la rotation de centre $A$ et d'angle $\theta$.

Conclusion : **$s = h_{\left(A, \frac{1}{2}\right)} \circ r_{\left(A, -\frac{\pi}{3}\right)}$** ; en complexes, $s(z) = \dfrac{1}{2}e^{-i\frac{\pi}{3}}z$.

**4. a)** Par récurrence, $s_n = s^n$ a pour écriture complexe $z \mapsto \left(\dfrac{1}{2}e^{-i\frac{\pi}{3}}\right)^n z$ : c'est la similitude de centre $A$, de rapport $\left(\dfrac{1}{2}\right)^n$ et d'angle $-\dfrac{n\pi}{3}$. Pour $n = 3$, l'angle vaut $-\pi$ et

$$\left(\dfrac{1}{2}e^{-i\frac{\pi}{3}}\right)^3 = \dfrac{1}{8}e^{-i\pi} = -\dfrac{1}{8}.$$

Conclusion : **$s_3$ est l'homothétie de centre $A$ et de rapport $-\dfrac{1}{8}$**.

**b)** $p - 1 = 10^{2011} - 1$ s'écrit avec $2011$ chiffres $9$.

- La somme de ses chiffres, $9 \times 2011$, est divisible par $3$, donc $p - 1$ est divisible par $3$ : $p - 1 = 3m$.
- $p - 1$ est impair (il finit par $9$), donc $m$ est impair.

Alors $s_{p-1} = (s_3)^m$ est l'homothétie de centre $A$ et de rapport $\left(-\dfrac{1}{8}\right)^m$, négatif car $m$ est impair.

Conclusion : **$s_{p-1}$ est une homothétie de rapport négatif.**

**5. a)** *$M$ en $I$* : $M_1 = r_1(I) = A$ (par définition de $r_1$) et $M_2 = r_2(I) = I$ ($I$ est le centre de $r_2$).

*$M$ en $K$* : $M_1 = r_1(K) = K$ ($K$ est le centre de $r_1$). Le triangle $IKB$ est équilatéral direct (côtés $\dfrac{a}{2}$), donc $M_2 = r_2(K) = B$.

*$M$ en $A$* : on calcule les deux images :

$$r_1(A) = e^{i\frac{2\pi}{3}} \times 0 + b = \dfrac{3}{4} - i\dfrac{\sqrt{3}}{4}, \qquad r_2(A) = z_I + w(0 - z_I) = \dfrac{3}{4} - i\dfrac{\sqrt{3}}{4}.$$

Conclusion : pour $M = I$ : $M_1 = A$, $M_2 = I$ ; pour $M = K$ : $M_1 = K$, $M_2 = B$ ; pour $M = A$ : **$M_1 = M_2$**, symétrique de $I$ par rapport à $(AB)$.

**b)** L'écriture complexe de $s$ est $z_{M'} = q\,z_M$ avec $q = \dfrac{1}{2}e^{-i\frac{\pi}{3}} = \dfrac{1}{4} - i\dfrac{\sqrt{3}}{4}$. Pour $M \neq A$, on a $M' \neq M$ et on calcule :

$$\dfrac{z_A - z_{M'}}{z_M - z_{M'}} = \dfrac{-q\,z_M}{(1 - q)\,z_M} = \dfrac{-q}{1 - q} = \dfrac{-\frac{1}{4} + i\frac{\sqrt{3}}{4}}{\frac{3}{4} + i\frac{\sqrt{3}}{4}} = i\dfrac{\sqrt{3}}{3}.$$

Ce quotient est imaginaire pur non nul, donc $\left(\overrightarrow{M'M}, \overrightarrow{M'A}\right) = \dfrac{\pi}{2}$.

Conclusion : **le triangle $AMM'$ est rectangle en $M'$**.

**c)** *Cas général* ($M$ distinct de $K$ et de $I$).

- Le triangle $KMM_1$ est isocèle en $K$ avec $\left(\overrightarrow{KM}, \overrightarrow{KM_1}\right) = \dfrac{2\pi}{3}$ ; ses angles à la base valent $\dfrac{\pi}{6}$, et $\left(\overrightarrow{MM_1}, \overrightarrow{MK}\right) = \dfrac{\pi}{6}$.
- Le triangle $IMM_2$ est équilatéral (angle $\dfrac{\pi}{3}$ en $I$), et $\left(\overrightarrow{MI}, \overrightarrow{MM_2}\right) = -\dfrac{\pi}{3}$.

Par la relation de Chasles :

$$\left(\overrightarrow{MM_1}, \overrightarrow{MM_2}\right) = \dfrac{\pi}{6} + \left(\overrightarrow{MK}, \overrightarrow{MI}\right) - \dfrac{\pi}{3} = \left(\overrightarrow{MK}, \overrightarrow{MI}\right) - \dfrac{\pi}{6}.$$

$M$, $M_1$, $M_2$ sont alignés si et seulement si cet angle est nul modulo $\pi$, c'est-à-dire $\left(\overrightarrow{MK}, \overrightarrow{MI}\right) = \dfrac{\pi}{6} \pmod \pi$.

Or $\left(\overrightarrow{AK}, \overrightarrow{AI}\right) = \dfrac{\pi}{6}$ ($[AI]$ est la bissectrice de l'angle $\widehat{BAC} = \dfrac{\pi}{3}$). D'après le **théorème de l'angle inscrit**, l'ensemble des points $M$ vérifiant cette condition est le cercle circonscrit au triangle $AKI$, privé de $K$ et $I$.

*Cas $M = K$ ou $M = I$* : deux des trois points sont confondus, ils sont donc alignés.

*Identification du cercle.* $JA = \dfrac{a}{2}$, et par le théorème des milieux $JK = \dfrac{BC}{2} = \dfrac{a}{2}$ et $JI = \dfrac{AB}{2} = \dfrac{a}{2}$. Le cercle circonscrit à $AKI$ est donc le cercle de centre $J$ et de rayon $\dfrac{a}{2}$, qui passe aussi par $C$.

Conclusion : **$\Gamma$ est le cercle de centre $J$ et de rayon $\dfrac{a}{2}$, c'est-à-dire le cercle de diamètre $[AC]$**.

**6. a)** $M \in \Gamma$, donc $M$, $M_1$, $M_2$ sont alignés ; pour $M \neq A$, on a $M_1 \neq M_2$ et $(M_1M_2) = (MM_1)$.

Par le théorème de l'angle inscrit dans $\Gamma$ (modulo $\pi$) : $\left(\overrightarrow{MK}, \overrightarrow{MA}\right) = \left(\overrightarrow{IK}, \overrightarrow{IA}\right) = -\dfrac{\pi}{6}$. D'autre part, d'après 5. c), $\left(\overrightarrow{MK}, \overrightarrow{MM_1}\right) = -\dfrac{\pi}{6}$. Les droites $(MA)$ et $(MM_1)$ font le même angle avec $(MK)$ : elles sont confondues, donc $M$, $M_1$, $A$ sont alignés.

Conclusion : **la droite $(M_1M_2)$ passe par le point fixe $A$**.

**b)** D'après 5. b),

$$\left(\overrightarrow{MA}, \overrightarrow{MM'}\right) = \arg\dfrac{z_{M'} - z_M}{z_A - z_M} = \arg\dfrac{(q - 1)z_M}{-z_M} = \arg(1 - q) = \dfrac{\pi}{6},$$

car $1 - q = \dfrac{3}{4} + i\dfrac{\sqrt{3}}{4} = \dfrac{\sqrt{3}}{2}e^{i\pi/6}$. Par l'angle inscrit, $\left(\overrightarrow{MA}, \overrightarrow{MK}\right) = \dfrac{\pi}{6} \pmod \pi$. Donc $(MM') = (MK)$ et $M$, $M'$, $K$ sont alignés (pour $M \neq K$ ; si $M = K$, la droite $(MM')$ passe évidemment par $K$).

Conclusion : **la droite $(MM')$ passe par le point fixe $K$**.

**c)** D'après a) et b), $(M_1M_2) = (MA)$ et $(MM') = (MK)$. Donc, modulo $\pi$ :

$$\left(\overrightarrow{M_1M_2}, \overrightarrow{MM'}\right) = \left(\overrightarrow{MA}, \overrightarrow{MK}\right) = \dfrac{\pi}{6}.$$

Conclusion : l'angle est constant et **$\alpha = \dfrac{\pi}{6}$**.
