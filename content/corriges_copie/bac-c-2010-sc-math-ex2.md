**1. a)** On calcule d'abord les puissances de $1 + i$ :

$$(1 + i)^2 = 1 + 2i + i^2 = 2i, \qquad (1 + i)^3 = 2i(1 + i) = -2 + 2i.$$

On remplace dans $P$ :

$$\begin{aligned}
P(1 + i) &= (-2 + 2i) - (4 + 6i)(2i) + (-6 + 16i)(1 + i) + 12 - 4i \\
&= (-2 + 2i) - (8i - 12) + (-6 - 6i + 16i - 16) + 12 - 4i \\
&= (-2 + 12 - 22 + 12) + (2 - 8 + 10 - 4)\,i = 0.
\end{aligned}$$

Conclusion : $P(1 + i) = 0$, donc $1 + i$ est une racine de $P$.

**b)** On développe :

$$(z - 1 - i)(z^2 + az + b) = z^3 + (a - 1 - i)z^2 + \big(b - (1 + i)a\big)z - (1 + i)b.$$

Deux polynômes sont égaux si et seulement si leurs coefficients de même degré sont égaux. Par identification avec $P(z)$ :

- coefficient de $z^2$ : $a - 1 - i = -4 - 6i$, donc $a = -3 - 5i$ ;
- terme constant : $-(1 + i)b = 12 - 4i$, donc
$$b = \dfrac{-12 + 4i}{1 + i} = \dfrac{(-12 + 4i)(1 - i)}{(1 + i)(1 - i)} = \dfrac{-12 + 12i + 4i + 4}{2} = \dfrac{-8 + 16i}{2} = -4 + 8i.$$

On vérifie le coefficient de $z$ : $b - (1 + i)a = -4 + 8i + (1 + i)(3 + 5i) = -4 + 8i + (3 + 5i + 3i - 5) = -6 + 16i$, qui est bien celui de $P$.

Conclusion : $a = -3 - 5i$, $b = -4 + 8i$, et $P(z) = (z - 1 - i)\big(z^2 - (3 + 5i)z - 4 + 8i\big)$.

**c)** Un produit est nul si et seulement si l'un des facteurs est nul : $P(z) = 0 \iff z = 1 + i$ ou $z^2 - (3 + 5i)z - 4 + 8i = 0$.

Pour l'équation du second degré :

$$\Delta = (3 + 5i)^2 - 4(-4 + 8i) = (9 + 30i - 25) + 16 - 32i = -2i.$$

On cherche $\delta$ tel que $\delta^2 = -2i$ : $(1 - i)^2 = 1 - 2i - 1 = -2i$, donc $\delta = 1 - i$ convient. Les solutions sont

$$z = \dfrac{(3 + 5i) \pm (1 - i)}{2}, \quad \text{soit} \quad z = \dfrac{4 + 4i}{2} = 2 + 2i \quad \text{ou} \quad z = \dfrac{2 + 6i}{2} = 1 + 3i.$$

Conclusion :

$$\mathcal{S} = \{1 + i\ ;\ 2 + 2i\ ;\ 1 + 3i\}.$$

**2. a)** *Ordre des points.* On calcule les modules :

$$|1 + i| = \sqrt{2}, \qquad |2 + 2i| = \sqrt{8} = 2\sqrt{2}, \qquad |1 + 3i| = \sqrt{10},$$

et $\sqrt{2} < \sqrt{8} < \sqrt{10}$. Donc $A$, $B$, $C$ ont pour affixes $z_A = 1 + i$, $z_B = 2 + 2i$, $z_C = 1 + 3i$.

*Nature du triangle.* On calcule les affixes des vecteurs et les longueurs :

$$z_B - z_A = 1 + i, \qquad z_C - z_B = -1 + i, \qquad z_C - z_A = 2i,$$

$$AB = \sqrt{2}, \qquad BC = \sqrt{2}, \qquad AC = 2.$$

Donc $AB = BC$, et $AB^2 + BC^2 = 2 + 2 = 4 = AC^2$ : d'après la réciproque du théorème de Pythagore, le triangle est rectangle en $B$.

Conclusion : $A(1 + i)$, $B(2 + 2i)$, $C(1 + 3i)$, et le triangle $ABC$ est rectangle isocèle en $B$.

**b)** On rappelle qu'une similitude directe de centre $\Omega$ a une écriture complexe $z' - z_\Omega = k\,(z - z_\Omega)$ avec $k \in \mathbb{C}^*$. Une telle similitude de centre $A$ envoie $C$ sur $B$ si et seulement si

$$z_B - z_A = k\,(z_C - z_A), \quad \text{c'est-à-dire} \quad k = \dfrac{z_B - z_A}{z_C - z_A},$$

ce qui a un sens car $C \neq A$. Le nombre $k$ est non nul (car $B \neq A$) et déterminé de façon unique.

Conclusion : il existe une unique similitude directe $s$ de centre $A$ qui transforme $C$ en $B$.

**c)** On calcule $k$ :

$$k = \dfrac{1 + i}{2i} = \dfrac{(1 + i)(-i)}{2i \times (-i)} = \dfrac{-i + 1}{2} = \dfrac{1 - i}{2}.$$

L'écriture complexe est $z' - z_A = k(z - z_A)$, soit $z' = kz + z_A(1 - k)$, avec

$$z_A(1 - k) = (1 + i)\left(1 - \dfrac{1 - i}{2}\right) = (1 + i)\,\dfrac{1 + i}{2} = \dfrac{(1 + i)^2}{2} = \dfrac{2i}{2} = i.$$

Le rapport est le module de $k$ et un angle est un argument de $k$ :

$$|k| = \dfrac{|1 - i|}{2} = \dfrac{\sqrt{2}}{2}, \qquad k = \dfrac{\sqrt{2}}{2}\left(\dfrac{\sqrt{2}}{2} - i\dfrac{\sqrt{2}}{2}\right), \quad \text{donc} \quad \arg k \equiv -\dfrac{\pi}{4} \ [2\pi].$$

Conclusion : $s : z' = \dfrac{1 - i}{2}z + i$, de rapport $\dfrac{\sqrt{2}}{2}$ et d'angle $-\dfrac{\pi}{4}$.

**3. a)** L'écriture complexe de $f$ est exactement celle de $s$ trouvée en 2. c).

Conclusion : $f = s$ est la similitude directe de centre $A(1 + i)$, de rapport $\dfrac{\sqrt{2}}{2}$ et d'angle $-\dfrac{\pi}{4}$.

**b)** On a $M_0 = C$ et $M_1 = f(C) = B$. Pour tout $n$, $M_{n+1} = f(M_n)$, donc $z_{n+1} - z_A = k(z_n - z_A)$, et de proche en proche

$$z_n - z_A = k^n(z_C - z_A) = 2i\,k^n.$$

La transformation $f^n$ est une similitude directe de centre $A$ ; elle conserve les angles orientés et multiplie les longueurs par une même constante. Elle envoie $A$ sur $A$, $M_0$ sur $M_n$ et $M_1$ sur $M_{n+1}$ : le triangle $AM_nM_{n+1}$ est l'image du triangle $AM_0M_1 = ACB$, rectangle isocèle en $B = M_1$.

Conclusion : pour tout $n$, le triangle $AM_nM_{n+1}$ est rectangle isocèle en $M_{n+1}$.

**c)** On exprime chaque longueur :

$$z_{n+1} - z_n = (z_{n+1} - z_A) - (z_n - z_A) = (k - 1)(z_n - z_A),$$

donc $M_nM_{n+1} = |k - 1| \times |z_n - z_A|$. Or

$$|k - 1| = \left|\dfrac{1 - i}{2} - 1\right| = \left|\dfrac{-1 - i}{2}\right| = \dfrac{\sqrt{2}}{2}, \qquad |z_n - z_A| = |2i| \times |k|^n = 2\left(\dfrac{\sqrt{2}}{2}\right)^n.$$

Avec $q = \dfrac{\sqrt{2}}{2}$, on obtient $M_nM_{n+1} = 2q^{n+1}$ : c'est une suite géométrique de raison $q \neq 1$. On rappelle que $1 + q + \dots + q^n = \dfrac{1 - q^{n+1}}{1 - q}$, donc

$$S_n = \sum_{j=0}^{n} 2q^{j+1} = 2q\,\dfrac{1 - q^{n+1}}{1 - q}.$$

On simplifie $\dfrac{2q}{1 - q} = \dfrac{\sqrt{2}}{1 - \frac{\sqrt{2}}{2}} = \dfrac{2\sqrt{2}}{2 - \sqrt{2}} = \dfrac{2\sqrt{2}\left(2 + \sqrt{2}\right)}{4 - 2} = 2\sqrt{2} + 2$.

Conclusion :

$$S_n = \left(2 + 2\sqrt{2}\right)\left(1 - \left(\dfrac{\sqrt{2}}{2}\right)^{n+1}\right).$$

**d)** Comme $0 < \dfrac{\sqrt{2}}{2} < 1$, on a $\lim\limits_{n \to +\infty}\left(\dfrac{\sqrt{2}}{2}\right)^{n+1} = 0$, donc

$$\lim\limits_{n \to +\infty} S_n = 2 + 2\sqrt{2}.$$

*Interprétation* : les points $M_n$ se rapprochent de $A$ en tournant autour de lui (chaque étape fait tourner de $-\dfrac{\pi}{4}$ et réduit la distance à $A$). La ligne brisée $M_0M_1M_2\ldots$ est une spirale qui s'enroule vers $A$, et sa longueur totale est finie.

Conclusion : $\lim\limits_{n \to +\infty} S_n = 2 + 2\sqrt{2}$, longueur totale de la ligne brisée.
