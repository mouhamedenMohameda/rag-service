**1. a)** On remplace $z$ par $3$ dans $P(z)$, en calculant séparément chaque terme, puis on regroupe parties réelles et parties imaginaires. Pour la factorisation, on développe $(z - 3)(z^2 + az + b)$ et on identifie les coefficients avec ceux de $P$ ; le coefficient restant sert de vérification.
$$3^3 = 27, \qquad 9(2 + i) = 18 + 9i, \qquad 3(1 - 4i) = 3 - 12i$$

Conclusion : $P(3) = 27 - 9(2 + i) - 3(1 - 4i) - 6 - 3i = 27 - 18 - 9i - 3 + 12i - 6 - 3i = 0$.

$(z - 3)(z^2 + az + b) = z^3 + (a - 3)z^2 + (b - 3a)z - 3b$. Par identification : $a - 3 = -(2 + i)$, d'où $a = 1 - i$ ; $-3b = -6 - 3i$, d'où $b = 2 + i$ ; et $b - 3a = 2 + i - 3 + 3i = -1 + 4i = -(1 - 4i)$ ✓.
$$P(z) = (z - 3)\left(z^2 + (1 - i)z + 2 + i\right).$$

**b)** On développe avec l'identité remarquable $(u - v)^2 = u^2 - 2uv + v^2$, en se rappelant que $i^2 = -1$.
$$(3i)^2 = 9i^2 = -9, \qquad 2 \times 1 \times 3i = 6i$$

Conclusion : $(1 - 3i)^2 = 1 - 9 - 6i = -8 - 6i$.

**c)** $P(z) = 0$ équivaut à $z = 3$ ou $z^2 + (1 - i)z + 2 + i = 0$. On calcule $\Delta = a^2 - 4b$ ; le 1. b) en donne une racine carrée $\delta = 1 - 3i$, et les solutions sont $\dfrac{-a \pm \delta}{2}$.
$$(1 - i)^2 = 1 - 2i + i^2 = -2i, \qquad -(1 - i) + (1 - 3i) = -2i, \qquad -(1 - i) - (1 - 3i) = -2 + 4i$$

Conclusion : pour $z^2 + (1 - i)z + 2 + i = 0$ : $\Delta = (1 - i)^2 - 4(2 + i) = -2i - 8 - 4i = -8 - 6i = (1 - 3i)^2$. Les solutions sont $\dfrac{-(1 - i) \pm (1 - 3i)}{2}$ : $\dfrac{-2i}{2} = -i$ et $\dfrac{-2 + 4i}{2} = -1 + 2i$.
Les solutions de $P(z) = 0$ sont $z = 3$, $z = -i$ et $z = -1 + 2i$ (ce sont $z_C$, $z_B$ et $z_A$) : $S = \{3\,;\ -i\,;\ -1 + 2i\}$.

**2. a)** Le point d'affixe $x + iy$ a pour coordonnées $(x;y)$ : l'abscisse est la partie réelle, l'ordonnée la partie imaginaire.
$$z_A = -1 + 2i, \qquad z_B = 0 - i, \qquad z_C = 3 + 0i$$

Conclusion : figure : $A(-1\,;2)$, $B(0\,;-1)$, $C(3\,;0)$.

**b)** $ABCD$ est un parallélogramme si et seulement si $\overrightarrow{AB} = \overrightarrow{DC}$, ce qui se traduit sur les affixes par $z_B - z_A = z_C - z_D$. On isole $z_D$.
$$z_D = z_C - z_B + z_A = 3 - (-i) + (-1 + 2i)$$

Conclusion : $ABCD$ parallélogramme $\iff \overrightarrow{AB} = \overrightarrow{DC} \iff z_D = z_A + z_C - z_B = -1 + 2i + 3 + i = 2 + 3i$. **$D(2\,;3)$.**

**c)** On reconnaît $\dfrac{z - z_C}{z - z_A}$ ; pour $M \neq A$ et $M \neq C$, un argument de ce quotient est l'angle $\left(\overrightarrow{MA}, \overrightarrow{MC}\right)$. Un imaginaire pur non nul a pour argument $\dfrac{\pi}{2}$ à $\pi$ près : l'angle en $M$ est droit, ce qui caractérise le cercle de diamètre $[AC]$.
$$\dfrac{z_A + z_C}{2} = \dfrac{-1 + 2i + 3}{2} = 1 + i, \qquad AC = |3 - (-1 + 2i)| = |4 - 2i| = \sqrt{20} = 2\sqrt{5}$$

Conclusion : $\dfrac{z - 3}{z + 1 - 2i} = \dfrac{z - z_C}{z - z_A}$ est imaginaire pur $\iff \left(\overrightarrow{MA}, \overrightarrow{MC}\right) = \dfrac{\pi}{2}\ [\pi] \iff (MA) \perp (MC)$. **$\Gamma$ est le cercle de diamètre $[AC]$**, de centre $\dfrac{z_A + z_C}{2} = 1 + i$ et de rayon $\dfrac{AC}{2} = \sqrt{5}$, privé de $A$ et de $C$.

*Convention* : un nombre imaginaire pur est un nombre de partie réelle nulle **et non nul** ; le point où $f(z) = 0$ est donc exclu des ensembles ci-dessous.

**3.** $I$ est le centre de $ABCD$, milieu de $[AC]$ : $z_I = 1 + i$.

**a)** Le centre d'un parallélogramme est le milieu de ses diagonales, d'affixe $\dfrac{z_A + z_C}{2}$. On écrit $1 + i$ sous forme exponentielle (module $\sqrt{2}$, argument $\dfrac{\pi}{4}$), puis on applique la formule de Moivre $\left(re^{i\theta}\right)^n = r^n e^{in\theta}$.
$$|1 + i| = \sqrt{1 + 1} = \sqrt{2}, \qquad \cos\theta = \sin\theta = \dfrac{1}{\sqrt{2}} = \dfrac{\sqrt{2}}{2}, \qquad (\sqrt{2})^n = 2^{n/2}$$

Conclusion : $z_1 = z_I = 1 + i = \sqrt{2}\,e^{i\frac{\pi}{4}}$, donc $z_n = (z_1)^n = (\sqrt{2})^n e^{i\frac{n\pi}{4}} = 2^{n/2}e^{i\frac{n\pi}{4}}$.

**b)** La distance $OM_n$ est le module $|z_n|$. On résout l'inéquation en appliquant $\ln$, fonction croissante qui conserve le sens, puis on divise par $\dfrac{\ln 2}{2} > 0$.
$$\ln 2026 \approx 7{,}614, \qquad \ln 2 \approx 0{,}693, \qquad \dfrac{2 \times 7{,}614}{0{,}693} \approx 21{,}97$$

Conclusion : $OM_n = |z_n| = 2^{n/2}$. $2^{n/2} \ge 2026 \iff \dfrac{n}{2}\ln 2 \ge \ln 2026 \iff n \ge \dfrac{2\ln 2026}{\ln 2} \approx 21{,}97$. **L'ensemble cherché est $\{n \in \mathbb{N} : n \ge 22\}$** ($2^{11} = 2048 \ge 2026 > 2^{10}$).

**4. a)** On factorise $z_{n+1} - z_n$ par $z_n$, car $z_{n+1} = z_n \times z_1$ ; le module d'un produit est le produit des modules. On calcule ensuite le quotient $\dfrac{u_{n+1}}{u_n}$.
$$z_{n+1} - z_n = z_n z_1 - z_n = z_n(z_1 - 1), \qquad z_1 - 1 = i, \qquad \dfrac{2^{(n+1)/2}}{2^{n/2}} = 2^{1/2} = \sqrt{2}$$

Conclusion : $u_n = |z_{n+1} - z_n| = |z_n(z_1 - 1)| = |z_n| \times |i| = 2^{n/2}$. Donc $u_{n+1} = \sqrt{2}\,u_n$ : $(u_n)$ est **géométrique de raison $\sqrt{2}$ et de premier terme $u_0 = 1$**.

**b)** La longueur $M_kM_{k+1}$ est le module $|z_{k+1} - z_k| = u_k$. On applique la formule de la somme des $n + 1$ premiers termes d'une suite géométrique, puis on multiplie par la quantité conjuguée $\sqrt{2} + 1$ pour rendre le dénominateur entier.
$$(\sqrt{2} - 1)(\sqrt{2} + 1) = 2 - 1 = 1, \qquad \dfrac{1}{\sqrt{2} - 1} = \sqrt{2} + 1$$

Conclusion : $M_kM_{k+1} = u_k$, donc
$$M_0M_1 + \dots + M_nM_{n+1} = \sum_{k=0}^{n} (\sqrt{2})^k = \dfrac{(\sqrt{2})^{n+1} - 1}{\sqrt{2} - 1} = (\sqrt{2} + 1)\left(2^{\frac{n+1}{2}} - 1\right).$$
