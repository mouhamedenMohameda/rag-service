**1) a)** On développe le carré avec $(a+b)^2=a^2+2ab+b^2$, où $a=2iz$ et $b=-4+3i$ : $(2iz)^2=-4z^2$, $2\cdot2iz(-4+3i)=(-12-16i)z$ et $(-4+3i)^2=16-24i-9=7-24i$.
$$(2iz - 4 + 3i)^2 = -4z^2 + 2\cdot 2iz(-4 + 3i) + (-4 + 3i)^2 = -4z^2 - (12 + 16i)z + 7 - 24i.$$

Conclusion : l'identité est vérifiée pour tout $z\in\mathbb C$.

**b)** On calcule le discriminant de $(E)$ et on reconnaît l'expression du a) avec $z$ remplacé par $m$. Avec $(2m+2+i)^2=4m^2+(8+4i)m+3+4i$ :
$$\Delta = (2m + 2 + i)^2 - 4\big(2m^2 + (5+5i)m - 1 + 7i\big) = -4m^2 - (12 + 16i)m + 7 - 24i = (2im - 4 + 3i)^2.$$

Une racine carrée de $\Delta$ est donc $2im-4+3i$, et :
$$z = \dfrac{2m + 2 + i \pm (2im - 4 + 3i)}{2}.$$

Conclusion : les deux solutions sont
$$z_1 = (1 + i)m - 1 + 2i \quad\text{et}\quad z_2 = (1 - i)m + 3 - i.$$

**2) a)** Pour $z'=az+b$ avec $a\notin\{0;1\}$ : le rapport est $|a|$, l'angle $\arg a$, et le centre $\omega$ est le point fixe, solution de $\omega=a\omega+b$.

$S_1$ : $1 + i = \sqrt{2}e^{i\pi/4}$, rapport $\sqrt{2}$, angle $\dfrac{\pi}{4}$ ; centre : $\omega = (1+i)\omega - 1 + 2i \iff i\omega = 1 - 2i \iff \omega = \dfrac{1-2i}{i} = -2 - i$ : **centre $A$**.

$S_2$ : $1 - i = \sqrt{2}e^{-i\pi/4}$, rapport $\sqrt{2}$, angle $-\dfrac{\pi}{4}$ ; centre : $-i\omega = -3 + i \iff \omega = \dfrac{-3+i}{-i} = -1 - 3i$ : **centre $B$**.

Conclusion : $S_1$ a pour centre $A$, rapport $\sqrt2$, angle $\dfrac\pi4$ ; $S_2$ a pour centre $B$, rapport $\sqrt2$, angle $-\dfrac\pi4$.

**b)** On compose les écritures complexes (on applique d'abord $S_2$), avec $(1+i)(1-i)=2$ et $(1+i)(3-i)=4+2i$ :
$$S_1 \circ S_2(m) = (1 + i)\big((1 - i)m + 3 - i\big) - 1 + 2i = 2m + 3 + 4i.$$

Une écriture $z'=kz+b$ avec $k$ réel différent de $1$ est une homothétie de rapport $k$. C'est l'**homothétie de rapport $2$** et de centre $C$ tel que $c = 2c + 3 + 4i$.

Conclusion : $z_C = -3 - 4i$.

**c)** On exprime $m$ en fonction de $z_1$, puis on reporte dans $z_2$ pour obtenir $z_2$ directement en fonction de $z_1$ :
$$m = \dfrac{z_1 + 1 - 2i}{1 + i},\qquad z_2 = \dfrac{1 - i}{1 + i}(z_1 + 1 - 2i) + 3 - i = -i(z_1 + 1 - 2i) + 3 - i,$$
car $\dfrac{1-i}{1+i}=\dfrac{(1-i)^2}{2}=-i$. En développant, $-i(1-2i)=-i-2$, soit
$$R : z_2 = -iz_1 + 1 - 2i.$$

$|-i|=1$ et $-i = e^{-i\pi/2}$ : **rotation d'angle $-\dfrac{\pi}{2}$**, de centre $D$ tel que $d=-id+1-2i$, c'est-à-dire $(1 + i)d = 1 - 2i$, soit $d=\dfrac{(1-2i)(1-i)}{2}=\dfrac{-1-3i}{2}$.

Conclusion : $R$ est la rotation de centre $D$ d'affixe $z_D = -\dfrac{1}{2} - \dfrac{3}{2}i$ et d'angle $-\dfrac\pi2$.

**d)** On place $A(-2;-1)$, $B(-1;-3)$, $C(-3;-4)$, $D\left(-\frac12;-\frac32\right)$, puis on calcule le quotient qui compare $\overrightarrow{DA}$ et $\overrightarrow{DB}$ :
$$\dfrac{z_A - z_D}{z_B - z_D} = \dfrac{-\frac{3}{2} + \frac{1}{2}i}{-\frac{1}{2} - \frac{3}{2}i} = -i.$$
Son module est $1$ et son argument $-\dfrac\pi2$ : $DA = DB$ et $(\overrightarrow{DB}, \overrightarrow{DA}) = -\dfrac{\pi}{2}$.

Conclusion : $ABD$ est **rectangle isocèle en $D$**.

**3) a)** Le centre est le milieu des foyers : $z_I = \dfrac{z_A + z_B}{2} = -\dfrac{3}{2} - 2i$.

$DA = DB$ : $D$ est sur la médiatrice de $[AB]$, qui est l'axe non focal ; c'est donc un sommet du petit axe. Pour tout point de $\mathcal{E}$, $MA + MB = 2a$ ; en $D$ :
$$2a = DA + DB = 2\left|-\tfrac{3}{2} + \tfrac{1}{2}i\right| = 2\cdot\dfrac{\sqrt{10}}{2} = \sqrt{10}.$$

(On a $c = \dfrac{AB}{2} = \dfrac{\sqrt{5}}{2}$, $b = ID = \dfrac{\sqrt{5}}{2}$, $a = \dfrac{\sqrt{10}}{2}$, $e = \dfrac{\sqrt{2}}{2}$ ; on vérifie $a^2=b^2+c^2$ : $\dfrac{10}4=\dfrac54+\dfrac54$.)

Conclusion : $I\left(-\frac32;-2\right)$ et le grand axe mesure $2a=\sqrt{10}$.

**b)** On traduit la définition bifocale en coordonnées, avec $M(x;y)$, $A(-2;-1)$, $B(-1;-3)$ : $M \in \mathcal{E} \iff MA + MB = \sqrt{10}$. On isole une racine, on élève au carré, on isole la racine restante et on élève à nouveau au carré ; après développement :
$$36x^2 + 16xy + 24y^2 + 140x + 120y + 175 = 0.$$

(Dans le repère centré en $I$ porté par les axes de l'ellipse : $\dfrac{X^2}{5/2} + \dfrac{Y^2}{5/4} = 1$, avec $a^2=\dfrac52$ et $b^2=\dfrac54$.)

Conclusion : $\mathcal E$ a pour équation $36x^2 + 16xy + 24y^2 + 140x + 120y + 175 = 0$.

**c)** Les sommets du grand axe sont sur $(AB)$, à la distance $a$ de $I$ ; ceux du petit axe sont $D$ et son symétrique par rapport à $I$. Le vecteur unitaire de $\overrightarrow{AB}$ (affixe $1-2i$, module $\sqrt5$) est $\dfrac{1-2i}{\sqrt5}$, et $a\cdot\dfrac{1}{\sqrt5}=\dfrac{\sqrt{10}}{2\sqrt5}=\dfrac{\sqrt2}2$.

Conclusion : sommets du grand axe : $I \pm \dfrac{\sqrt{2}}{2}(1 - 2i)$, soit $\left(-\frac{3}{2} \pm \frac{\sqrt{2}}{2} ; -2 \mp \sqrt{2}\right)$ ; sommets du petit axe : $D\left(-\frac{1}{2};-\frac{3}{2}\right)$ et $D'\left(-\frac{5}{2};-\frac{5}{2}\right)$. On trace l'ellipse passant par ces quatre sommets, de foyers $A$ et $B$.
