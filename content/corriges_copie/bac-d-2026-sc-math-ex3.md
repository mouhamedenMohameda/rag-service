**1.** On calcule les trois longueurs avec les modules : $OA = |z_A|$, $OB = |z_B|$ et $AB = |z_B - z_A|$, et $|x + iy| = \sqrt{x^2 + y^2}$. Un triangle dont les trois côtés sont égaux est équilatéral.
$$(2\sqrt{3})^2 = 4 \times 3 = 12, \qquad z_A - z_B = 2\sqrt{3} + 2i - 4i = 2\sqrt{3} - 2i$$

Conclusion : $OA = \sqrt{(2\sqrt{3})^2 + 2^2} = \sqrt{16} = 4$ ; $OB = |4i| = 4$ ; $AB = |2\sqrt{3} + 2i - 4i| = |2\sqrt{3} - 2i| = \sqrt{12 + 4} = 4$. Les trois côtés sont égaux : **le triangle $OAB$ est équilatéral**.

Figure : $A(2\sqrt{3}\,;2)$, $B(0\,;4)$, $C(2\,;2)$.

**2. a)** Le conjugué de $x + iy$ est $x - iy$. Pour le carré, on développe avec $(u + v)^2 = u^2 + 2uv + v^2$ et $i^2 = -1$, puis on compare avec $2z_B = 8i$.
$$(2i)^2 = -4, \qquad 2 \times 2 \times 2i = 8i$$

Conclusion : $\overline{z_C} = 2 - 2i$. $(z_C)^2 = (2 + 2i)^2 = 4 + 8i - 4 = 8i = 2 \times 4i$ : **$(z_C)^2 = 2z_B$**.

**b)** On calcule le module, puis on factorise par le module pour reconnaître $\cos\theta$ et $\sin\theta$ ; on écrit enfin $z_C = |z_C|\,e^{i\theta}$.
$$\dfrac{2}{2\sqrt{2}} = \dfrac{1}{\sqrt{2}} = \dfrac{\sqrt{2}}{2} = \cos\dfrac{\pi}{4} = \sin\dfrac{\pi}{4}$$

Conclusion : $|z_C| = \sqrt{4 + 4} = 2\sqrt{2}$ et $z_C = 2\sqrt{2}\left(\dfrac{\sqrt{2}}{2} + i\dfrac{\sqrt{2}}{2}\right)$ : **$z_C = 2\sqrt{2}\,e^{i\frac{\pi}{4}}$**.

**c)** Avec la formule de Moivre, $\left(re^{i\theta}\right)^n = r^n e^{in\theta}$, on réduit l'argument modulo $2\pi$ : $e^{i\frac{\pi}{2}} = i$. Pour $z_B = 4i$, on utilise les puissances de $i$ : $i^2 = -1$, donc $i^{2026} = (i^2)^{1013}$.
$$1013 = 2 \times 506 + 1, \qquad 506\pi = 253 \times 2\pi, \qquad (-1)^{1013} = -1 \text{ (exposant impair)}$$

Conclusion : $(z_C)^{2026} = (2\sqrt{2})^{2026}e^{i\frac{2026\pi}{4}}$ et $\dfrac{2026\pi}{4} = \dfrac{1013\pi}{2} = 506\pi + \dfrac{\pi}{2}$, donc $(z_C)^{2026} = (2\sqrt{2})^{2026}\,e^{i\frac{\pi}{2}} = (2\sqrt{2})^{2026}\,i$ : **imaginaire pur**.

$(z_B)^{2026} = (4i)^{2026} = 4^{2026}\,i^{2026} = 4^{2026} \times (-1)^{1013} = -4^{2026}$ : **réel**.

**3. a)** On simplifie par $2$, puis on multiplie numérateur et dénominateur par le conjugué du dénominateur, $1 - i$, pour obtenir un dénominateur réel.
$$(1 + i)(1 - i) = 1 + 1 = 2, \qquad (\sqrt{3} + i)(1 - i) = \sqrt{3} - i\sqrt{3} + i - i^2$$

Conclusion : $\dfrac{z_A}{z_C} = \dfrac{2\sqrt{3} + 2i}{2 + 2i} = \dfrac{\sqrt{3} + i}{1 + i} = \dfrac{(\sqrt{3} + i)(1 - i)}{2} = \dfrac{\sqrt{3} - i\sqrt{3} + i + 1}{2} = \dfrac{1 + \sqrt{3}}{2} + \dfrac{1 - \sqrt{3}}{2}\,i$.

**b)** On factorise par le module $|z_A| = OA = 4$ (calculé au 1.) et on reconnaît les valeurs remarquables du cosinus et du sinus.
$$\dfrac{2\sqrt{3}}{4} = \dfrac{\sqrt{3}}{2} = \cos\dfrac{\pi}{6}, \qquad \dfrac{2}{4} = \dfrac{1}{2} = \sin\dfrac{\pi}{6}$$

Conclusion : $z_A = 2\sqrt{3} + 2i = 4\left(\dfrac{\sqrt{3}}{2} + \dfrac{1}{2}i\right) = 4\left(\cos\dfrac{\pi}{6} + i\sin\dfrac{\pi}{6}\right)$.

**c)** Sous forme exponentielle, on divise les modules et on soustrait les arguments. On identifie ensuite deux écritures du même nombre : la forme exponentielle $\sqrt{2}\left(\cos\theta + i\sin\theta\right)$ et la forme algébrique du 3. a) ; les parties réelles sont égales, ainsi que les parties imaginaires.
$$\dfrac{4}{2\sqrt{2}} = \dfrac{2}{\sqrt{2}} = \sqrt{2}, \qquad \dfrac{\pi}{6} - \dfrac{\pi}{4} = \dfrac{2\pi - 3\pi}{12} = -\dfrac{\pi}{12}, \qquad \dfrac{1}{2\sqrt{2}} = \dfrac{\sqrt{2}}{4}$$

Conclusion : $\dfrac{z_A}{z_C} = \dfrac{4e^{i\pi/6}}{2\sqrt{2}\,e^{i\pi/4}} = \sqrt{2}\,e^{i\left(\frac{\pi}{6} - \frac{\pi}{4}\right)} = \sqrt{2}\,e^{-i\frac{\pi}{12}}$. **$\arg\dfrac{z_A}{z_C} = -\dfrac{\pi}{12}\ [2\pi]$.**

En identifiant avec la forme algébrique de 3.a : $\sqrt{2}\cos\left(-\dfrac{\pi}{12}\right) = \dfrac{1 + \sqrt{3}}{2}$ et $\sqrt{2}\sin\left(-\dfrac{\pi}{12}\right) = \dfrac{1 - \sqrt{3}}{2}$, donc
$$\cos\left(-\dfrac{\pi}{12}\right) = \dfrac{1 + \sqrt{3}}{2\sqrt{2}} = \dfrac{\sqrt{2} + \sqrt{6}}{4}, \qquad \sin\left(-\dfrac{\pi}{12}\right) = \dfrac{1 - \sqrt{3}}{2\sqrt{2}} = \dfrac{\sqrt{2} - \sqrt{6}}{4}.$$

**4. a)** On interprète les modules comme des distances : $|z - 4i| = MB$ et $|z - 2 - 2i| = |z - z_C| = MC$. L'ensemble des points équidistants de $B$ et $C$ est la médiatrice de $[BC]$ ; elle passe par le milieu de $[BC]$ et admet $\overrightarrow{BC}$ pour vecteur normal.
$$\text{milieu de } [BC] : \left(\dfrac{0 + 2}{2}\,;\dfrac{4 + 2}{2}\right) = (1\,;3), \qquad \overrightarrow{BC} = (2 - 0\,;\ 2 - 4) = (2\,;-2)$$

Conclusion : $|z - 4i| = |z - 2 - 2i| \iff MB = MC$ : **c'est la médiatrice de $[BC]$**. Elle passe par le milieu $(1\,;3)$ de $[BC]$ et est perpendiculaire à $\overrightarrow{BC} = (2, -2)$ : son équation est $x - 1 - (y - 3) = 0$, soit $y = x + 2$.

**b)** $|z - z_B|$ est la distance $MB$ ; l'ensemble des points situés à une distance fixe $r$ d'un point $\Omega$ est le cercle de centre $\Omega$ et de rayon $r$.
$$|z - 4i| = |z - z_B| = MB$$

Conclusion : $|z - 4i| = 2 \iff MB = 2$ : **c'est le cercle de centre $B(0\,;4)$ et de rayon $2$**.
