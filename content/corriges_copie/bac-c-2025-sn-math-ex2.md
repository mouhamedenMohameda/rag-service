**1)** On cherche d'abord la solution réelle : pour $x$ réel, $P(x) = 0$ si et seulement si sa partie réelle et sa partie imaginaire sont nulles. Puis on factorise par $(z - z_0)$ et on résout le trinôme restant.

Notons $s = \sin\alpha$. Pour $z = x$ réel, la partie imaginaire de $P(x)$ vaut $s(-4x^2 + 16x - 16) = -4s(x - 2)^2$ et la partie réelle $x^3 - 6x^2 + 8x = x(x - 2)(x - 4)$ : $x = 2$ annule les deux (quel que soit $s$), donc $z_0 = 2$.

On écrit $P(z) = (z - 2)(z^2 + bz + c) = z^3 + (b - 2)z^2 + (c - 2b)z - 2c$. En identifiant : $b - 2 = -6 - 4is$ donne $b = -4 - 4is$, et $-2c = -16is$ donne $c = 8is$ (on vérifie $c - 2b = 8 + 16is$). Ainsi
$$P(z) = (z - 2)\big(z^2 - (4 + 4is)z + 8is\big).$$

Pour le trinôme, on vérifie les racines proposées par la somme et le produit. Les nombres $2 + 2e^{i\alpha}$ et $2 - 2e^{-i\alpha}$ ont pour somme $4 + 2(e^{i\alpha} - e^{-i\alpha}) = 4 + 4is$ et pour produit $4 + 4e^{i\alpha} - 4e^{-i\alpha} - 4 = 8is$ : ce sont les racines du trinôme.

Conclusion : $S = \{\,2 \ ;\ 2 + 2e^{i\alpha} \ ;\ 2 - 2e^{-i\alpha}\,\}$.

**2) a)** Une transformation d'écriture $z' - \omega = e^{i\theta}(z - \omega)$ est la rotation de centre $\omega$ et d'angle $\theta$. On fait donc apparaître $z_2 - 2$ en fonction de $z_1 - 2$.

$z_1 - 2 = 2e^{i\alpha}$, donc $-e^{-2i\alpha}(z_1 - 2) = -2e^{-i\alpha} = z_2 - 2$, ce qui donne $z_2 = 2 - e^{-2i\alpha}(z_1 - 2)$.

Comme $-1 = e^{i\pi}$ :
$$z_2 - 2 = e^{i(\pi - 2\alpha)}(z_1 - 2).$$

Conclusion : $R$ est la **rotation de centre $A(2)$ et d'angle $\pi - 2\alpha$**.

**b)** Un triangle isocèle en $A$ est équilatéral si et seulement si son angle en $A$ vaut $\pm\dfrac{\pi}{3}$.

$AM_1 = AM_2 = 2$ ; le triangle est équilatéral si et seulement si $\pi - 2\alpha \equiv \pm\dfrac{\pi}{3}\ [2\pi]$. Avec $\alpha \in \left]-\frac{\pi}{2};\frac{\pi}{2}\right[$ (donc $\pi - 2\alpha \in \,]0;2\pi[$) : $\pi - 2\alpha = \dfrac{\pi}{3}$ ou $\dfrac{5\pi}{3}$.

Conclusion : $AM_1M_2$ est équilatéral pour $\alpha = \dfrac{\pi}{3}$ ou $\alpha = -\dfrac{\pi}{3}$.

**c)** On calcule les distances de $M_1$ et $M_2$ au point $A$, qui ne dépend pas de $\alpha$ : $|e^{i\alpha}| = |e^{-i\alpha}| = 1$.

$|z_1 - 2| = |2e^{i\alpha}| = 2$ et $|z_2 - 2| = |-2e^{-i\alpha}| = 2$.

Conclusion : $M_1$ et $M_2$ restent sur le **cercle de centre $A(2;0)$ et de rayon $2$**.

**d)** La direction de $(M_1M_2)$ est donnée par l'argument de $z_1 - z_2$ ; si ce nombre est toujours réel, la droite reste horizontale.
$$z_1 - z_2 = 2(e^{i\alpha} + e^{-i\alpha}) = 4\cos\alpha.$$

Comme $\alpha \in \left]-\frac{\pi}{2};\frac{\pi}{2}\right[$, $\cos\alpha > 0$ : $z_1 - z_2$ est un réel non nul.

Conclusion : $(M_1M_2)$ est toujours **parallèle à l'axe des abscisses**.

**e)** La somme des coefficients $-12 + 21 + 3 = 12$ est non nulle ; $z_G$ est la moyenne pondérée des affixes. Puis on sépare $x$ et $y$ et on élimine $\alpha$ avec $\cos^2\alpha + \sin^2\alpha = 1$.
$$z_G = \dfrac{-12\cdot 2 + 21(2 + 2e^{i\alpha}) + 3(2 - 2e^{-i\alpha})}{12} = \dfrac{24 + 42e^{i\alpha} - 6e^{-i\alpha}}{12} = 2 + 3\cos\alpha + 4i\sin\alpha.$$

(En effet $42e^{i\alpha} - 6e^{-i\alpha} = 36\cos\alpha + 48i\sin\alpha$.) Donc $x - 2 = 3\cos\alpha$, $y = 4\sin\alpha$, et
$$\frac{(x - 2)^2}{9} + \frac{y^2}{16} = 1.$$

Conclusion : $G$ est sur l'ellipse de centre $(2;0)$, grand axe vertical : $a = 4$, $b = 3$, $c = \sqrt{16 - 9} = \sqrt{7}$, $e = \dfrac{\sqrt{7}}{4}$. (Comme $\cos\alpha > 0$, $G$ décrit la demi-ellipse $x > 2$.)
