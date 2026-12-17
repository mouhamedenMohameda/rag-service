**1) a)** On calcule d'abord les puissances de $-1+i$, puis on remplace dans $P$ ; ensuite on développe la forme factorisée et on identifie les coefficients. $(-1 + i)^2 = 1-2i-1 = -2i$, $(-1 + i)^3 = -2i(-1+i) = 2 + 2i$.
$$P(-1 + i) = 2 + 2i + 2i(5 + 6i) + (-6 + 16i)(-1 + i) + 20 + 10i = 2 + 2i + 10i - 12 + 6 - 22i - 16 + 20 + 10i = 0.$$

En développant : $(z + 1 - i)(z^2 + az + b) = z^3 + (a+1-i)z^2 + \big(b+a(1-i)\big)z + b(1-i)$. On identifie : $a+1-i = -5-6i$ donne $a=-6-5i$ ; $b(1-i)=20+10i$ donne $b=\dfrac{(20+10i)(1+i)}{2}=5+15i$ (on vérifie le coefficient de $z$ : $5+15i+(-6-5i)(1-i)=5+15i-11+i=-6+16i$).

Conclusion : $P(-1+i)=0$ et, par identification : $a = -6 - 5i$, $b = 5 + 15i$.

**b)** Les solutions sont $-1+i$ et les racines du facteur du second degré, qu'on trouve avec le discriminant. Pour $z^2 - (6 + 5i)z + 5 + 15i = 0$ :
$$\Delta = (6 + 5i)^2 - 4(5 + 15i) = 11+60i-20-60i = -9 = (3i)^2,$$
d'où $z = \dfrac{6 + 5i \pm 3i}{2}$ : $3 + 4i$ et $3 + i$.

On range les solutions par module croissant : $|{-1 + i}| = \sqrt{2} < |3 + i| = \sqrt{10} < |3 + 4i| = 5$.

Conclusion : $z_1 = -1 + i$, $z_2 = 3 + i$, $z_3 = 3 + 4i$.

**2) a)** On place chaque point par ses coordonnées (partie réelle, partie imaginaire), et le milieu par $z_I=\dfrac{z_A+z_B}{2}=\dfrac{2+2i}{2}=1+i$.

Conclusion : $A(-1;1)$, $B(3;1)$, $C(3;4)$, $I(1;1)$.

**b)** L'affixe du barycentre est la moyenne pondérée des affixes (somme des coefficients $3+1=4$) :
$$z_D = \dfrac{3(-1 + i) + (3 + i)}{4} = \dfrac{-3+3i+3+i}{4} = \dfrac{4i}{4} = i.$$

Conclusion : $z_D=i$, donc $D(0;1)$, sur le segment $[AB]$.

**3) a)** Le centre d'une hyperbole est le milieu de ses foyers, et l'excentricité vaut $e=\dfrac ca$, où $c$ est la distance du centre à un foyer et $a$ celle du centre à un sommet.

Le centre est le milieu des foyers : $I(1;1)$. $c = IA = 2$ ; $D(0;1)$ est sur l'axe focal $y = 1$, donc $a = ID = 1$.

Conclusion : centre $I(1;1)$ et $e = \dfrac{c}{a} = 2$.

**b)** Pour une hyperbole d'axe focal horizontal et de centre $I(1;1)$, l'équation réduite est $\dfrac{(x-1)^2}{a^2}-\dfrac{(y-1)^2}{b^2}=1$, avec $b^2=c^2-a^2$.

Conclusion : $b^2 = c^2 - a^2 = 4-1 = 3$, axe focal horizontal : $(x - 1)^2 - \dfrac{(y - 1)^2}{3} = 1$.

**c)** On utilise les éléments $a=1$, $b=\sqrt3$, $c=2$ et le centre $I(1;1)$.

2e sommet : symétrique de $D$ par rapport à $I$, soit $(2;1)$.

Directrices (perpendiculaires à l'axe focal, à la distance $\dfrac{a^2}{c}$ du centre) : $x = 1 \pm \dfrac{a^2}{c} = 1 \pm \dfrac{1}{2}$, soit $x = \dfrac{1}{2}$ et $x = \dfrac{3}{2}$.

Asymptotes (pentes $\pm\dfrac ba$) : $y - 1 = \pm\sqrt{3}(x - 1)$.

Conclusion : on trace les asymptotes, on place les sommets $(0;1)$ et $(2;1)$ et les foyers $A$ et $B$, puis les deux branches qui s'appuient sur les sommets et se rapprochent des asymptotes.
