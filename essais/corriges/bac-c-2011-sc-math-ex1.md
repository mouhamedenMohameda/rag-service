**1. a)** On remplace $z$ par $2$ :

$$P(2) = 2^3 - (6 - 2i) \times 4 + (10 - 8i) \times 2 - 4 + 8i = 8 - 24 + 8i + 20 - 16i - 4 + 8i.$$

Parties réelles : $8 - 24 + 20 - 4 = 0$ ; parties imaginaires : $8i - 16i + 8i = 0$.

Conclusion : $P(2) = 0$.

**b)** *Factorisation.* Comme $P(2) = 0$, on peut factoriser par $z - 2$ : on cherche $a$ et $b$ tels que

$$P(z) = (z - 2)(z^2 + az + b) = z^3 + (a - 2)z^2 + (b - 2a)z - 2b.$$

Par identification :

- coefficient de $z^2$ : $a - 2 = -6 + 2i$, donc $a = -4 + 2i$ ;
- coefficient de $z$ : $b - 2a = 10 - 8i$, donc $b = 10 - 8i - 8 + 4i = 2 - 4i$ ;
- vérification sur le terme constant : $-2b = -4 + 8i$ ✓.

*Équation du second degré.* On résout $z^2 - (4 - 2i)z + 2 - 4i = 0$ :

$$\Delta = (4 - 2i)^2 - 4(2 - 4i) = 16 - 16i - 4 - 8 + 16i = 4 = 2^2.$$

$$z = \dfrac{4 - 2i + 2}{2} = 3 - i \qquad \text{ou} \qquad z = \dfrac{4 - 2i - 2}{2} = 1 - i.$$

Conclusion :

$$\mathcal{S} = \{2\ ;\ 1 - i\ ;\ 3 - i\}.$$

**2.** *Identification des points.* On compare les modules :

$$|1 - i| = \sqrt{2}, \qquad |2| = 2, \qquad |3 - i| = \sqrt{10},$$

et $\sqrt{2} < 2 < \sqrt{10}$. Donc **$A(1 - i)$, $B(2)$, $C(3 - i)$**.

*Triangle $ABC$.* On calcule les affixes des vecteurs :

$$z_{\overrightarrow{AB}} = 2 - (1 - i) = 1 + i, \quad z_{\overrightarrow{BC}} = 3 - i - 2 = 1 - i, \quad z_{\overrightarrow{AC}} = 3 - i - (1 - i) = 2.$$

Donc $AB = |1 + i| = \sqrt{2}$, $BC = |1 - i| = \sqrt{2}$ et $AC = 2$. On a $AB = BC$ et

$$AB^2 + BC^2 = 2 + 2 = 4 = AC^2.$$

D'après la **réciproque du théorème de Pythagore**, le triangle est rectangle en $B$.

*Quadrilatère $OACB$.* Un quadrilatère $OACB$ est un parallélogramme si et seulement si $\overrightarrow{OA} = \overrightarrow{BC}$. Or

$$z_{\overrightarrow{OA}} = 1 - i = z_{\overrightarrow{BC}}.$$

Conclusion : le triangle $ABC$ est **rectangle isocèle en $B$**, et **$OACB$ est un parallélogramme**.

**3. a)** L'écriture complexe de $s$ est de la forme $z' = az + b$ avec

$$a = \dfrac{1 + i}{2}, \qquad b = -i, \qquad a \neq 0.$$

Toute transformation d'écriture complexe $z' = az + b$ avec $a \neq 0$ est une similitude directe ; de plus $a \neq 1$, donc ce n'est pas une translation.

Conclusion : $s$ est une similitude directe.

**b)** *Rapport* : $k = |a| = \dfrac{|1 + i|}{2} = \dfrac{\sqrt{2}}{2}$.

*Angle* : $1 + i = \sqrt{2}\,e^{i\pi/4}$, donc $\arg a = \dfrac{\pi}{4}$.

*Centre* : c'est l'unique point invariant, d'affixe $\omega$ vérifiant $\omega = a\omega + b$ :

$$\omega\left(1 - \dfrac{1 + i}{2}\right) = -i \iff \omega\,\dfrac{1 - i}{2} = -i \iff \omega = \dfrac{-2i}{1 - i} = \dfrac{-2i(1 + i)}{2} = 1 - i.$$

Conclusion : $s$ est la similitude directe de **centre $A$**, de rapport $\dfrac{\sqrt{2}}{2}$ et d'angle $\dfrac{\pi}{4}$.

**c)** On applique l'écriture complexe de $s$ à $z_C = 3 - i$ :

$$\dfrac{1 + i}{2}(3 - i) - i = \dfrac{3 - i + 3i + 1}{2} - i = \dfrac{4 + 2i}{2} - i = 2 + i - i = 2.$$

Conclusion : $s(C)$ a pour affixe $2 = z_B$, donc $s(C) = B$.
