**1. a)** *Calcul de $P(-2i)$.* On a $(-2i)^2 = -4$ et $(-2i)^3 = -8i^3 = 8i$. Donc

$$P(-2i) = 8i - (4 - 2i)(-4) + (4 - 6i)(-2i) - 4 + 8i = 8i + 16 - 8i - 8i - 12 - 4 + 8i.$$

Parties réelles : $16 - 12 - 4 = 0$ ; parties imaginaires : $8i - 8i - 8i + 8i = 0$. Donc $P(-2i) = 0$.

*Factorisation.* On développe :

$$(z + 2i)(z^2 + az + b) = z^3 + (a + 2i)z^2 + (b + 2ia)z + 2ib.$$

Par identification avec $P(z)$ :

- coefficient de $z^2$ : $a + 2i = -4 + 2i$, donc $a = -4$ ;
- coefficient de $z$ : $b + 2ia = 4 - 6i$, donc $b = 4 - 6i + 8i = 4 + 2i$ ;
- vérification sur le terme constant : $2ib = 2i(4 + 2i) = 8i - 4$ ✓.

Conclusion : $a = -4$, $b = 4 + 2i$, et

$$P(z) = (z + 2i)\left(z^2 - 4z + 4 + 2i\right).$$

**b)** $P(z) = 0 \iff z = -2i$ ou $z^2 - 4z + 4 + 2i = 0$. Pour l'équation du second degré :

$$\Delta = 16 - 4(4 + 2i) = -8i.$$

On cherche une racine carrée de $-8i$ : $(2 - 2i)^2 = 4 - 8i - 4 = -8i$, donc $\Delta = (2 - 2i)^2$. Les solutions sont

$$z = \dfrac{4 + (2 - 2i)}{2} = 3 - i \qquad \text{ou} \qquad z = \dfrac{4 - (2 - 2i)}{2} = 1 + i.$$

Conclusion :

$$\mathcal{S} = \{-2i\ ;\ 1 + i\ ;\ 3 - i\}.$$

**2. a)** On compare les modules :

$$|1 + i| = \sqrt{2}, \qquad |-2i| = 2, \qquad |3 - i| = \sqrt{10},$$

et $\sqrt{2} < 2 < \sqrt{10}$.

Conclusion : **$A(1 + i)$, $B(-2i)$, $C(3 - i)$**, que l'on place dans le repère.

**b)** *Affixe de $G$.* La somme des coefficients vaut $3 - 4 + 1 + 2 = 2 \neq 0$, donc le barycentre existe et

$$z_G = \dfrac{3 \times 0 - 4(1 + i) + (-2i) + 2(3 - i)}{2} = \dfrac{-4 - 4i - 2i + 6 - 2i}{2} = \dfrac{2 - 8i}{2} = 1 - 4i.$$

*Vérification.* Pour le système $\{(O, 5) ; (B, -5) ; (G, 2)\}$, la somme des coefficients vaut $5 - 5 + 2 = 2$, et

$$\dfrac{5 \times 0 - 5(-2i) + 2(1 - 4i)}{2} = \dfrac{10i + 2 - 8i}{2} = \dfrac{2 + 2i}{2} = 1 + i = z_A.$$

On retrouve bien le point $A$.

Conclusion : $z_G = 1 - 4i$, et $A$ est bien le barycentre de $\{(O, 5) ; (B, -5) ; (G, 2)\}$.

**c)** On reconnaît $\dfrac{z - 1 - i}{z + 2i} = \dfrac{z - z_A}{z - z_B}$, défini pour $M \neq B$. Ce quotient est imaginaire pur non nul si et seulement si $M \neq A$ et

$$\arg\dfrac{z - z_A}{z - z_B} = \left(\overrightarrow{MB}, \overrightarrow{MA}\right) = \pm\dfrac{\pi}{2},$$

c'est-à-dire si les vecteurs $\overrightarrow{MA}$ et $\overrightarrow{MB}$ sont orthogonaux. Le triangle $MAB$ est alors rectangle en $M$, et $M$ est sur le cercle de diamètre $[AB]$.

- centre : milieu de $[AB]$, d'affixe $\dfrac{(1 + i) + (-2i)}{2} = \dfrac{1 - i}{2}$ ;
- rayon : $\dfrac{AB}{2} = \dfrac{|-2i - 1 - i|}{2} = \dfrac{|1 + 3i|}{2} = \dfrac{\sqrt{10}}{2}$.

Conclusion : **$\Gamma$ est le cercle de diamètre $[AB]$, privé de $A$ et $B$** (centre d'affixe $\dfrac{1 - i}{2}$, rayon $\dfrac{\sqrt{10}}{2}$).

**3. a)** *Réduction.* La somme des coefficients vaut $3 - 4 + 1 + 2 = 2 \neq 0$ et $G$ est le barycentre associé. En écrivant $\overrightarrow{MP} = \overrightarrow{MG} + \overrightarrow{GP}$ pour chaque point $P$ et en utilisant $3\overrightarrow{GO} - 4\overrightarrow{GA} + \overrightarrow{GB} + 2\overrightarrow{GC} = \vec{0}$, on obtient

$$\varphi(M) = 2MG^2 + \varphi(G).$$

*Calcul de $\varphi(G)$*, avec $z_G = 1 - 4i$ :

$$GO^2 = |1 - 4i|^2 = 17, \quad GA^2 = |-5i|^2 = 25, \quad GB^2 = |1 - 2i|^2 = 5, \quad GC^2 = |-2 - 3i|^2 = 13.$$

$$\varphi(G) = 3 \times 17 - 4 \times 25 + 5 + 2 \times 13 = 51 - 100 + 5 + 26 = -18.$$

Donc $\varphi(M) = 2MG^2 - 18$, et

$$\varphi(M) = k \iff MG^2 = \dfrac{k + 18}{2}.$$

Conclusion :

- si $k < -18$ : $\Gamma_k = \varnothing$ ;
- si $k = -18$ : $\Gamma_k = \{G\}$ ;
- si $k > -18$ : $\Gamma_k$ est le cercle de centre $G$ et de rayon $\sqrt{\dfrac{k + 18}{2}}$.

**b)** Pour $k = 16 > -18$ : $MG^2 = \dfrac{16 + 18}{2} = 17$, donc $MG = \sqrt{17}$. On remarque que $GO^2 = 17$ : le cercle passe par l'origine.

Conclusion : **$\Gamma_{16}$ est le cercle de centre $G(1 ; -4)$ et de rayon $\sqrt{17}$** ; il passe par $O$.
