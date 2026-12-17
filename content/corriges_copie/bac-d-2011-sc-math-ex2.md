**1. a)** On remplace $z$ par $a$ puis par $b$, en développant les carrés avec $i^2 = -1$ : $(1 + i)^2 = 1 + 2i - 1 = 2i$ et $(1 + i\sqrt{3})^2 = 1 + 2i\sqrt{3} - 3$.
$$f(a) = (1 + i)^2 - 2(1 + i) = 2i - 2 - 2i = -2.$$

$$f(b) = (1 + i\sqrt{3})^2 - 2(1 + i\sqrt{3}) = 1 - 3 + 2i\sqrt{3} - 2 - 2i\sqrt{3} = -4.$$

Conclusion : $f(a) = -2$ et $f(b) = -4$.

**b)** On réécrit chaque équation à l'aide de $f$ ; une solution est alors connue grâce au a). Une équation du second degré à coefficients réels a pour solutions deux nombres conjugués lorsque son discriminant est négatif.

$z^2 - 2z + 2 = 0 \iff f(z) = -2$ : $a = 1 + i$ est solution. Les coefficients sont réels, donc $\overline{a} = 1 - i$ l'est aussi.
$$S_1 = \{1 + i ;\ 1 - i\}.$$

$z^2 - 2z + 4 = 0 \iff f(z) = -4$ : de même, $b$ et $\overline{b}$ sont solutions.
$$S_2 = \{1 + i\sqrt{3} ;\ 1 - i\sqrt{3}\}.$$

Conclusion : on vérifie avec la somme des racines, égale à $2$ dans les deux cas ; les ensembles de solutions sont $S_1$ et $S_2$.

**2. a)** On calcule le module, puis on le met en facteur pour reconnaître le cosinus et le sinus d'un angle connu.

$|a| = \sqrt{1 + 1} = \sqrt{2}$ et $|b| = \sqrt{1 + 3} = 2$.

$a = \sqrt{2}\left(\dfrac{\sqrt{2}}{2} + i\dfrac{\sqrt{2}}{2}\right) = \sqrt{2}\left(\cos\dfrac{\pi}{4} + i\sin\dfrac{\pi}{4}\right) = \sqrt{2}\,e^{i\frac{\pi}{4}}$.

$b = 2\left(\dfrac{1}{2} + i\dfrac{\sqrt{3}}{2}\right) = 2\left(\cos\dfrac{\pi}{3} + i\sin\dfrac{\pi}{3}\right) = 2e^{i\frac{\pi}{3}}$.

Conclusion : $a = \sqrt{2}\,e^{i\frac{\pi}{4}}$ et $b = 2e^{i\frac{\pi}{3}}$.

**b)** Forme algébrique : on développe. Forme exponentielle : les modules se multiplient et les arguments s'ajoutent.

$c = (1 + i)(1 + i\sqrt{3}) = 1 + i\sqrt{3} + i - \sqrt{3} = (1 - \sqrt{3}) + i(1 + \sqrt{3})$.

Avec $\dfrac{\pi}{4} + \dfrac{\pi}{3} = \dfrac{3\pi + 4\pi}{12} = \dfrac{7\pi}{12}$ :

Conclusion : $c = \sqrt{2}e^{i\frac{\pi}{4}} \times 2e^{i\frac{\pi}{3}} = 2\sqrt{2}\,e^{i\frac{7\pi}{12}}$.

**c)** Deux écritures d'un même nombre ont même partie réelle et même partie imaginaire. On identifie, puis on rend les dénominateurs rationnels en multipliant par $\sqrt{2}$.

En identifiant les deux écritures de $c$ : $2\sqrt{2}\cos\dfrac{7\pi}{12} = 1 - \sqrt{3}$ et $2\sqrt{2}\sin\dfrac{7\pi}{12} = 1 + \sqrt{3}$.

Conclusion :
$$\cos\dfrac{7\pi}{12} = \dfrac{1 - \sqrt{3}}{2\sqrt{2}} = \dfrac{\sqrt{2} - \sqrt{6}}{4}, \qquad \sin\dfrac{7\pi}{12} = \dfrac{1 + \sqrt{3}}{2\sqrt{2}} = \dfrac{\sqrt{2} + \sqrt{6}}{4}.$$
