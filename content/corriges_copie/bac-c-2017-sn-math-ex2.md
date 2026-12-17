Repère orthonormé direct d'origine $A$, d'axe des abscisses $(AB)$, unité le cm : $z_A = 0$, $z_B = 4$, $z_C = 2 + 2i\sqrt 3$, $z_I = 3 + i\sqrt 3$, $z_J = 1 + i\sqrt 3$, $z_K = 2$, $z_{A'} = 8$. Le centre de $\Gamma$ est le centre de gravité $G$ : $z_G = 2 + \dfrac{2\sqrt 3}{3}i$, rayon $R = \dfrac{4\sqrt 3}{3}$.

**1) a)** On trace le triangle avec $(AB)$ horizontale, puis on place les points de l'énoncé ($A'$ est tel que $B$ soit le milieu de $[AA']$).

Conclusion : figure : triangle équilatéral $ABC$ ($[AB]$ horizontal, $C$ au-dessus), son cercle circonscrit $\Gamma$, les milieux $I, J, K$, et $A'$ sur la demi-droite $[AB)$ avec $AA' = 8$.

**b)** Existence et unicité : on applique le critère des isométries. $BA' = 4 = AB$ et $B \neq A'$ : il existe un unique antidéplacement $g$ tel que $g(B) = A$ et $g(A') = B$.

Écriture complexe : $z' = \alpha\bar z + \beta$ avec $|\alpha| = 1$. Les affixes $4$ et $8$ sont réelles, donc égales à leurs conjugués : $4\alpha + \beta = 0$ et $8\alpha + \beta = 4$. En soustrayant, $4\alpha = 4$, d'où $\alpha = 1$, $\beta = -4$ :
$$g(z) = \bar z - 4.$$

Points fixes : $x + iy = x - iy - 4$ donnerait, en partie réelle, $x = x - 4$ : c'est impossible, donc $g$ n'a aucun point fixe. Un antidéplacement sans point fixe est une symétrie glissante.

Forme réduite : $z \mapsto \bar z$ est $s_{(AB)}$ (l'axe réel est $(AB)$) et $-4$ est l'affixe de $\overrightarrow{BA}$, vecteur directeur de $(AB)$ : la translation et la symétrie ont des éléments parallèles.

Conclusion : **$g$ est une symétrie glissante** ; **forme réduite $g = t_{\overrightarrow{BA}} \circ s_{(AB)}$** (axe $(AB)$, vecteur $\overrightarrow{BA}$).

**c)** La rotation existe car $CJ = 2 = BK$. Son angle est $(\overrightarrow{CJ}, \overrightarrow{BK})$, lu sur le quotient des affixes :
$$\dfrac{z_K - z_B}{z_J - z_C} = \dfrac{-2}{-1 - i\sqrt 3} = \dfrac{2}{1 + i\sqrt 3} = \dfrac{2(1 - i\sqrt 3)}{4} = \dfrac{1 - i\sqrt 3}{2} = e^{-i\frac{\pi}{3}}.$$
Donc **angle $-\dfrac{\pi}{3}$**.

Pour le centre, on cherche une rotation connue qui convient. La rotation de centre $A$ et d'angle $-\dfrac{\pi}{3}$ envoie $C$ sur $B$ (car $AC = AB$ et $(\overrightarrow{AC}, \overrightarrow{AB}) = -\dfrac{\pi}{3}$) et donc, puisqu'elle fixe $A$ et conserve les milieux, le milieu $J$ de $[AC]$ sur le milieu $K$ de $[AB]$.

Conclusion : par unicité, $r$ a pour angle $-\dfrac{\pi}{3}$ et **le centre de $r$ est $A$**.

**2) a)** Le rapport et l'angle se lisent sur le quotient $\dfrac{z_{s(C)} - z_{s(A)}}{z_C - z_A}$ ; on multiplie numérateur et dénominateur par le conjugué $2 - 2i\sqrt 3$ du dénominateur :
$$\dfrac{z_I - z_B}{z_C - z_A} = \dfrac{-1 + i\sqrt 3}{2 + 2i\sqrt 3} = \dfrac{(-1 + i\sqrt 3)(2 - 2i\sqrt 3)}{16} = \dfrac{4 + 4i\sqrt 3}{16} = \dfrac{1 + i\sqrt 3}{4} = \dfrac{1}{2}e^{i\frac{\pi}{3}}.$$

L'écriture est $z' = mz + b$ avec $m = \dfrac{1 + i\sqrt 3}{4}$ ; $s(A) = B$ donne $b = 4$.

Conclusion : **rapport $\dfrac{1}{2}$, angle $\dfrac{\pi}{3}$** ; $s(z) = \dfrac{1 + i\sqrt 3}{4}z + 4$.

**b)** Le centre est le point fixe : $z_\Omega = \dfrac{b}{1 - m}$, et $1 - m = \dfrac{3 - i\sqrt 3}{4}$ :
$$z_\Omega = \dfrac{4}{1 - \frac{1 + i\sqrt 3}{4}} = \dfrac{16}{3 - i\sqrt 3} = \dfrac{16(3 + i\sqrt 3)}{12} = 4 + \dfrac{4\sqrt 3}{3}i.$$

Appartenance à $\Gamma$ : $z_\Omega - z_G = 2 + \dfrac{2\sqrt 3}{3}i = z_G - z_A$ : $G$ est le milieu de $[A\Omega]$, donc **$\Omega$ est le point de $\Gamma$ diamétralement opposé à $A$** ; en particulier $\Omega \in \Gamma$.

Alignement : $z_\Omega = \dfrac{4}{3}(3 + i\sqrt 3) = \dfrac{4}{3}z_I$ ; le quotient $\dfrac{z_\Omega - z_A}{z_I - z_A} = \dfrac{4}{3}$ est réel, donc $\Omega$, $A$, $I$ sont alignés.

Conclusion : $\Omega \in \Gamma$ et $\Omega$, $A$, $I$ sont alignés. On place $\Omega$ à l'intersection de la droite $(AI)$ (médiane) avec $\Gamma$, autre que $A$.

**c)** La composée de deux similitudes directes est une similitude directe : les rapports se multiplient ($1 \times \dfrac{1}{2}$) et les angles s'ajoutent. On calcule l'écriture : $r(z) = e^{-i\frac{\pi}{3}}z = \dfrac{1 - i\sqrt 3}{2}z$, et $(1 + i\sqrt 3)(1 - i\sqrt 3) = 4$.

$h = s \circ r$ est une similitude directe de rapport $\dfrac{1}{2}$ et d'angle $\dfrac{\pi}{3} - \dfrac{\pi}{3} = 0$ : c'est une homothétie de rapport $\dfrac{1}{2}$. $h(z) = \dfrac{1 + i\sqrt 3}{4} \cdot \dfrac{1 - i\sqrt 3}{2}z + 4 = \dfrac{1}{2}z + 4$, de point fixe $8$ (car $\omega = \dfrac{\omega}{2} + 4$ donne $\omega = 8$).

Conclusion : **$h$ est l'homothétie de centre $A'$ et de rapport $\dfrac{1}{2}$.**

**3) a)** On pose $m = \dfrac{1 + i\sqrt 3}{4}$ : $z_{M'} - z_\Omega = m(z_M - z_\Omega)$. On exprime les deux côtés issus de $M'$ en fonction de $z_M - z_\Omega$, non nul car $M \neq \Omega$ : $z_M - z_{M'} = (1 - m)(z_M - z_\Omega)$ et $z_\Omega - z_{M'} = -m(z_M - z_\Omega)$. Comme $\dfrac{1}{m} = \dfrac{4}{1 + i\sqrt 3} = 1 - i\sqrt 3$ :
$$\dfrac{z_M - z_{M'}}{z_\Omega - z_{M'}} = \dfrac{(1 - m)(z_M - z_\Omega)}{-m(z_M - z_\Omega)} = 1 - \dfrac{1}{m} = 1 - (1 - i\sqrt 3) = i\sqrt 3.$$

Un quotient imaginaire pur non nul signifie que les vecteurs $\overrightarrow{M'M}$ et $\overrightarrow{M'\Omega}$ sont orthogonaux.

Conclusion : le quotient est imaginaire pur : **le triangle $\Omega MM'$ est rectangle en $M'$**.

**b)** On montre d'abord qu'un angle est constant :
$$\dfrac{z_{M'} - z_M}{z_\Omega - z_M} = 1 - m = \dfrac{3 - i\sqrt 3}{4} = \dfrac{\sqrt 3}{2}e^{-i\frac{\pi}{6}},$$
d'argument $-\dfrac{\pi}{6}$ : l'angle $(\overrightarrow{M\Omega}, \overrightarrow{MM'}) = -\dfrac{\pi}{6}$ ne dépend pas de $M$.

On le compare à un angle inscrit. Pour $M = A$ : $M' = s(A) = B$, donc $(\overrightarrow{A\Omega}, \overrightarrow{AB}) = -\dfrac{\pi}{6}$. Pour $M \in \Gamma$, $M \neq B$, le théorème de l'angle inscrit dans $\Gamma$ donne $(\overrightarrow{M\Omega}, \overrightarrow{MB}) = (\overrightarrow{A\Omega}, \overrightarrow{AB}) = -\dfrac{\pi}{6} = (\overrightarrow{M\Omega}, \overrightarrow{MM'}) \pmod \pi$, donc $M$, $B$, $M'$ sont alignés. Si $M = B$, la droite $(BM')$ passe par $B$.

Conclusion : **La droite $(MM')$ passe par le point fixe $B$.**

**c)** On exprime l'angle en $M$ dans le triangle $AMM_1$. Comme $r$ est la rotation de centre $A$ (affixe $0$) et d'angle $-\dfrac{\pi}{3}$, $z_{M_1} = e^{-i\frac{\pi}{3}}z_M$, et $e^{-i\frac{\pi}{3}} - 1 = -\dfrac{1}{2} - i\dfrac{\sqrt 3}{2} = e^{-i\frac{2\pi}{3}}$ : $z_{M_1} - z_M = \left(e^{-i\frac{\pi}{3}} - 1\right)z_M = e^{-i\frac{2\pi}{3}}z_M$, donc $(\overrightarrow{MA}, \overrightarrow{MM_1}) = \arg\left(-e^{-i\frac{2\pi}{3}}\right) = \dfrac{\pi}{3}$ (pour $M \neq A$ ; le triangle $AMM_1$ est équilatéral).

On compare avec l'angle inscrit. Pour $M \in \Gamma$ distinct de $A$ et $B$ : $(\overrightarrow{MA}, \overrightarrow{MB}) = (\overrightarrow{CA}, \overrightarrow{CB}) = \dfrac{\pi}{3} \pmod \pi$. Donc $(\overrightarrow{MA}, \overrightarrow{MM_1}) = (\overrightarrow{MA}, \overrightarrow{MB}) \pmod \pi$ : $M_1 \in (MB)$. Comme $M' \in (MB)$ d'après **b)**, **$M_1$, $M$ et $M'$ sont alignés** (sur la droite $(MB)$).

Cas particuliers : si $M = A$, $M_1 = A = M$ ; si $M = B$, $z_{M_1} = 2 - 2i\sqrt 3$ et $z_{M'} = 5 + i\sqrt 3$, et $\dfrac{z_{M_1} - 4}{z_{M'} - 4} = \dfrac{-2 - 2i\sqrt 3}{1 + i\sqrt 3} = -2$ est réel : alignés aussi.

Conclusion : pour tout $M \in \Gamma$ distinct de $\Omega$, les points $M_1$, $M$ et $M'$ sont alignés.

**4) a)** On applique $s$ : $M_1 = s(A) = B$. $M_2 = s(B)$ : $z_{M_2} = \dfrac{1 + i\sqrt 3}{4} \times 4 + 4 = 5 + i\sqrt 3$.

Construction : on fait apparaître $h$. Comme $r(C) = B$, on a $r^{-1}(B) = C$, donc $M_2 = s(B) = s \circ r(C) = h(C)$. Comme $h$ est l'homothétie de centre $A'$ et de rapport $\dfrac{1}{2}$, l'image de $C$ est le milieu de $[A'C]$.

Conclusion : $M_1 = B$ et **$M_2$ est le milieu de $[A'C]$** (on vérifie : $\dfrac{z_{A'} + z_C}{2} = \dfrac{8 + 2 + 2i\sqrt 3}{2} = 5 + i\sqrt 3$).

**b)** En itérant $s$ autour de son centre, $z_{M_n} - z_\Omega = m^n(z_A - z_\Omega)$ et $z_B - z_\Omega = m(z_A - z_\Omega)$, donc
$$\dfrac{z_{M_n} - z_\Omega}{z_B - z_\Omega} = m^{n-1} = \dfrac{1}{2^{n-1}}e^{i\frac{(n - 1)\pi}{3}}.$$
$M_n \in (\Omega B)$ si et seulement si ce quotient est réel, c'est-à-dire $\dfrac{(n - 1)\pi}{3}$ est un multiple de $\pi$, soit $n \equiv 1 \pmod 3$.

Conclusion : or $2017 = 3 \times 672 + 1$ : **$M_{2017} \in (\Omega B)$**.

**c)** Une similitude de rapport $k$ multiplie les distances par $k$. Comme $M_n = s^n(M_0)$ et $M_{n+1} = s^n(M_1)$, avec $s^n$ de rapport $\left(\dfrac{1}{2}\right)^n$ :
$$L_n = M_nM_{n+1} = s^n(M_0)s^n(M_1) = \left(\dfrac{1}{2}\right)^n M_0M_1 = \left(\dfrac{1}{2}\right)^n AB = \dfrac{4}{2^n}.$$

$(L_n)$ est géométrique de premier terme $4$ et de raison $\dfrac{1}{2}$ ; on somme ses $n + 1$ premiers termes :
$$S_n = \sum_{k=0}^{n}\dfrac{4}{2^k} = 4 \times \dfrac{1 - \left(\frac{1}{2}\right)^{n+1}}{1 - \frac{1}{2}} = 8\left(1 - \dfrac{1}{2^{n+1}}\right).$$

Comme $0 < \dfrac{1}{2} < 1$, $\dfrac{1}{2^{n+1}} \to 0$.

Conclusion : $S_n = 8\left(1 - \dfrac{1}{2^{n+1}}\right)$, et **$\lim\limits_{n \to +\infty} S_n = 8$**.
