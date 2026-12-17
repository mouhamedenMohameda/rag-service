**1) a)** On cherche une solution $z = x$ avec $x$ réel. On remplace et on sépare partie réelle et partie imaginaire ; un nombre complexe est nul si et seulement si ses deux parties sont nulles.

Pour $z = x$ réel :
- partie réelle : $-x^2 - 2x$ ;
- partie imaginaire : $x^3 - x^2 - 2x + 8$.

Donc $ix^3 - (1+i)x^2 - (2+2i)x + 8i = 0 \iff \begin{cases} -x^2 - 2x = 0 \\ x^3 - x^2 - 2x + 8 = 0 \end{cases}$.

La première équation s'écrit $-x(x + 2) = 0$ et donne $x = 0$ ou $x = -2$. On teste dans la seconde : pour $x = 0$, on obtient $8 \neq 0$ ; pour $x = -2$, on obtient $-8 - 4 + 4 + 8 = 0$.

Conclusion : seul $x = -2$ vérifie les deux équations. La solution réelle est $\boxed{-2}$.

**b)** Comme $-2$ est solution, le polynôme se factorise par $(z + 2)$. On cherche $iz^2 + bz + c$ tel que le produit redonne le polynôme ; par identification (coefficient de $z^2$ : $b + 2i = -(1 + i)$, terme constant : $2c = 8i$), on obtient $b = -(1 + 3i)$ et $c = 4i$ :
$$iz^3 - (1+i)z^2 - (2+2i)z + 8i = (z + 2)\big(iz^2 - (1+3i)z + 4i\big).$$

On résout l'équation du second degré en divisant par $i$ ; comme $\dfrac{1 + 3i}{i} = (1 + 3i)(-i) = 3 - i$ :
$$iz^2 - (1+3i)z + 4i = 0 \iff z^2 - (3 - i)z + 4 = 0.$$

On calcule le discriminant et on en cherche une racine carrée :
$$\Delta = (3 - i)^2 - 16 = 8 - 6i - 16 = -8 - 6i, \qquad (1 - 3i)^2 = 1 - 6i - 9 = -8 - 6i.$$

Donc $z = \dfrac{3 - i \pm (1 - 3i)}{2}$, ce qui donne $2 - 2i$ et $1 + i$.

Conclusion : $S = \{\,-2 \ ;\ 2 - 2i \ ;\ 1 + i\,\}$.

**c)** On place $A(-2;0)$, $B(2;-2)$ et $C(1;1)$, puis on calcule les longueurs des côtés à partir des affixes :
$$CA = |{-3 - i}| = \sqrt{10}, \quad CB = |1 - 3i| = \sqrt{10}, \quad AB = |4 - 2i| = 2\sqrt{5}.$$

On a $CA = CB$, et la réciproque du théorème de Pythagore s'applique : $CA^2 + CB^2 = 10 + 10 = 20 = AB^2$.

Conclusion : $ABC$ est **rectangle isocèle en $C$**.

**2) a)** On forme $z' = x' + iy'$ et on regroupe les termes en $x$ et en $y$ :
$$z' = (x + y) + i(-x + y - 2) = (1 - i)x + (1 + i)y - 2i.$$

On remarque que $1 + i = i(1 - i)$, donc $(1 - i)x + (1 + i)y = (1 - i)(x + iy) = (1 - i)z$.

Conclusion : $\boxed{z' = (1 - i)z - 2i}$.

**b)** L'écriture est de la forme $z' = az + b$ avec $a = 1 - i$. On met $a$ sous forme exponentielle : $|a| = \sqrt{2}$ et $1 - i = \sqrt{2}\left(\dfrac{\sqrt 2}{2} - i\dfrac{\sqrt 2}{2}\right) = \sqrt{2}\,e^{-i\pi/4}$. Comme $a \neq 1$, $s$ n'est pas une translation.

Le centre est le point fixe : $\omega = (1 - i)\omega - 2i \iff i\omega = -2i \iff \omega = -2$.

On calcule l'image de $C$ : $(1 - i)(1 + i) = 1 - i^2 = 2$, donc $s(C) = 2 - 2i$.

Conclusion : $1 - i = \sqrt{2}\,e^{-i\pi/4} \neq 1$ : $s$ est une **similitude directe** de rapport $\sqrt{2}$ et d'angle $-\dfrac{\pi}{4}$, de centre le point $A$. $s(C) = (1 - i)(1 + i) - 2i = 2 - 2i$, donc $s(C) = B$.

**3) a)** Le centre de gravité est l'isobarycentre des trois sommets : son affixe est la moyenne des affixes,
$$z_G = \dfrac{-2 + 2 - 2i + 1 + i}{3} = \dfrac{1}{3} - \dfrac{1}{3}i.$$

On interprète $f$ géométriquement : $|z + 2| = |z - z_A| = MA$, $|z - 2 + 2i| = MB$ et $|z - 1 - i| = MC$. On introduit $G$ dans chaque carré ; les doubles produits s'annulent car $\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} = \vec{0}$ :
$$f(z) = MA^2 + MB^2 + MC^2 = 3MG^2 + GA^2 + GB^2 + GC^2.$$

On calcule les trois distances :
$GA^2 = \left|-\tfrac{7}{3} + \tfrac{1}{3}i\right|^2 = \tfrac{50}{9}$, $GB^2 = \left|\tfrac{5}{3} - \tfrac{5}{3}i\right|^2 = \tfrac{50}{9}$, $GC^2 = \left|\tfrac{2}{3} + \tfrac{4}{3}i\right|^2 = \tfrac{20}{9}$.

Leur somme vaut $\dfrac{120}{9} = \dfrac{40}{3}$.

Conclusion : $z_G = \dfrac{1}{3} - \dfrac{1}{3}i$, d'où $f(z) = 3|z - z_G|^2 + \dfrac{40}{3}$.

**b)** D'après a), en notant $MG = |z - z_G|$ :
$$f(z) = k \iff 3MG^2 + \dfrac{40}{3} = k \iff MG^2 = \dfrac{3k - 40}{9}.$$

On discute suivant le signe de $3k - 40$, puisqu'un carré est positif ou nul.

Conclusion :
- $k < \dfrac{40}{3}$ : $\Gamma_k = \varnothing$ ;
- $k = \dfrac{40}{3}$ : $\Gamma_k = \{G\}$ ;
- $k > \dfrac{40}{3}$ : $\Gamma_k$ est le cercle de centre $G$ et de rayon $\dfrac{\sqrt{3k - 40}}{3}$.

Pour $k = 20 > \dfrac{40}{3}$, on a $3k - 40 = 20$. $\Gamma_{20}$ : cercle de centre $G\left(\frac{1}{3};-\frac{1}{3}\right)$ et de rayon $\dfrac{\sqrt{20}}{3} = \dfrac{2\sqrt{5}}{3}$.
