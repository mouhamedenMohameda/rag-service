**1. a)** On cherche $\delta = x + iy$ tel que $\delta^2 = 15 + 8i$ : on identifie parties réelles et imaginaires, et on utilise l'égalité des modules $x^2 + y^2 = |15 + 8i|$.
$$x^2 - y^2 = 15, \qquad 2xy = 8, \qquad x^2 + y^2 = \sqrt{225 + 64} = 17 \Rightarrow x^2 = 16,\ y^2 = 1$$

Conclusion : $(4 + i)^2 = 16 - 1 + 8i = 15 + 8i$. Les racines carrées de $15 + 8i$ sont $4 + i$ et $-4 - i$ ($xy > 0$, donc $x$ et $y$ sont de même signe).

**b)** On calcule le discriminant $\Delta = b^2 - 4ac$ avec $b = -(2 + 3i)$ et $c = -5 + i$ ; on reconnaît le nombre du 1. a), puis on applique $z = \dfrac{-b \pm \delta}{2}$.
$$(2 + 3i)^2 = 4 + 12i - 9 = -5 + 12i, \qquad -4(-5 + i) = 20 - 4i$$

Conclusion : $\Delta = (2 + 3i)^2 - 4(-5 + i) = 4 + 12i - 9 + 20 - 4i = 15 + 8i = (4 + i)^2$. Les solutions sont
$$z_1 = \dfrac{2 + 3i - (4 + i)}{2} = -1 + i \qquad \text{et} \qquad z_2 = \dfrac{2 + 3i + 4 + i}{2} = 3 + 2i.$$

**2. a)** Chaque point d'affixe $x + iy$ a pour coordonnées $(x;y)$.

Conclusion : figure : $A(3\,;2)$, $B(-1\,;1)$, $C(2\,;-2)$. On remarque que $z_B = -1 + i$ et $z_A = 3 + 2i$ sont les solutions trouvées en 1.b.

**b)** On calcule $f(z_A)$ en multipliant par le conjugué du dénominateur ($|1 + 4i|^2 = 17$). On reconnaît ensuite $f(z) = \dfrac{z - z_B}{z - z_C}$ : le module de $f(z_A)$ est le rapport $\dfrac{AB}{AC}$.
$$z_A + 1 - i = 4 + i, \qquad z_A - 2 + 2i = 1 + 4i, \qquad (4 + i)(1 - 4i) = 4 - 16i + i - 4i^2 = 8 - 15i$$

Conclusion : $f(z_A) = \dfrac{4 + i}{1 + 4i} = \dfrac{(4 + i)(1 - 4i)}{17} = \dfrac{8 - 15i}{17}$, de module $\dfrac{\sqrt{64 + 225}}{17} = 1$.

Or $f(z) = \dfrac{z - z_B}{z - z_C}$ (car $z + 1 - i = z - z_B$ et $z - 2 + 2i = z - z_C$), donc $|f(z_A)| = \dfrac{AB}{AC} = 1$ : $AB = AC$. **Le triangle $ABC$ est isocèle en $A$** ($AB = AC = \sqrt{17}$, $BC = 3\sqrt{2}$).

**c)** On multiplie par $z - 2 + 2i$ (avec $z \neq z_C$), on regroupe les termes en $z$, puis on divise par $1 - i$ en multipliant par son conjugué ($|1 - i|^2 = 2$). Pour l'interprétation, le module et l'argument de $i$ donnent les distances et l'angle.
$$i \times 2i = 2i^2 = -2, \qquad (-3 - i)(1 + i) = -3 - 3i - i - i^2 = -2 - 4i$$

Conclusion : $f(z) = i \iff z + 1 - i = i(z - 2 + 2i) = iz - 2i - 2 \iff z(1 - i) = -3 - i \iff z = \dfrac{(-3 - i)(1 + i)}{2} = -1 - 2i$.

**Interprétation** : $f(z) = i$ signifie $\dfrac{z - z_B}{z - z_C} = i$, c'est-à-dire $MB = MC$ et $\left(\overrightarrow{MC}, \overrightarrow{MB}\right) = \dfrac{\pi}{2}$ : le point $M(-1\,;-2)$ est le point tel que $MBC$ soit **isocèle et rectangle en $M$** ($MB = MC = 3$).

**d)** Un nombre non nul est imaginaire pur lorsque son argument vaut $\dfrac{\pi}{2}$ modulo $\pi$. L'argument de $f(z)$ est l'angle $(\overrightarrow{MC}, \overrightarrow{MB})$ : un angle droit en $M$ place $M$ sur le cercle de diamètre $[BC]$.
$$BC = |z_C - z_B| = |3 - 3i| = 3\sqrt{2}, \qquad \dfrac{z_B + z_C}{2} = \dfrac{-1 + i + 2 - 2i}{2}$$

Conclusion : $f(z)$ imaginaire pur $\iff \arg\dfrac{z - z_B}{z - z_C} = \dfrac{\pi}{2}\ [\pi] \iff \left(\overrightarrow{MC}, \overrightarrow{MB}\right) = \dfrac{\pi}{2}\ [\pi] \iff (MB) \perp (MC)$. **$\Gamma$ est le cercle de diamètre $[BC]$**, de centre $\dfrac{z_B + z_C}{2} = \dfrac{1 - i}{2}$ et de rayon $\dfrac{BC}{2} = \dfrac{3\sqrt{2}}{2}$, privé de $B$ et de $C$.

*Convention* : un nombre imaginaire pur est un nombre de partie réelle nulle **et non nul** ; le point où $f(z) = 0$ est donc exclu des ensembles ci-dessous.

**3. a)** On écrit $z_B$ sous forme exponentielle (module $\sqrt{2}$, $\cos\theta = -\dfrac{\sqrt{2}}{2}$, $\sin\theta = \dfrac{\sqrt{2}}{2}$), puis on utilise $(re^{i\theta})^k = r^k e^{ik\theta}$.
$$(\sqrt{2})^4 = 4, \qquad 4 \times \dfrac{3\pi}{4} = 3\pi, \qquad e^{i3\pi} = -1$$

Conclusion : $z_B = -1 + i = \sqrt{2}\,e^{i\frac{3\pi}{4}}$, donc $(z_B)^4 = 4e^{i3\pi} = -4$ et $z_n = (z_B)^{4n} = (-4)^n = 4^n e^{in\pi}$, soit
$$z_n = 4^n(\cos n\pi + i\sin n\pi).$$

**b)** Un point est sur l'axe des abscisses quand son affixe est réelle : on regarde la partie imaginaire $4^n\sin n\pi$.
$$\sin n\pi = 0 \text{ pour tout entier } n$$

Conclusion : $z_n = (-4)^n$ est réel pour tout entier $n$ : **$M_n$ appartient à l'axe des abscisses pour tout $n \in \mathbb{N}$**.
