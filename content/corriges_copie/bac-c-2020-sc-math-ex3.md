**1. a)** On remplace $z$ par $2i$, avec $(2i)^2=-4$, $(2i)^3=-8i$ :
$$P(2i)=-8i+4(3\sqrt{3}+7i)+(-8+12i\sqrt{3})(2i)+12\sqrt{3}-4i=-8i+12\sqrt{3}+28i-16i-24\sqrt{3}+12\sqrt{3}-4i=0.$$

Donc $2i$ est racine et $P(z)$ se factorise par $(z - 2i)$. On trouve le second facteur par identification (la somme des racines vaut $3\sqrt{3}+7i$ et leur produit $-12\sqrt{3}+4i$) : $P(z)=(z-2i)\big(z^2-(3\sqrt{3}+5i)z+2+6i\sqrt{3}\big)$.

On résout le second facteur par le discriminant, en cherchant une racine carrée de la forme $\sqrt{3} + 3i$ : $(\sqrt{3} + 3i)^2 = 3 + 6i\sqrt{3} - 9 = -6 + 6i\sqrt{3}$. Le discriminant du second facteur est $\Delta=(3\sqrt{3}+5i)^2-4(2+6i\sqrt{3})=-6+6i\sqrt{3}=(\sqrt{3}+3i)^2$, d'où les racines
$$z=\frac{3\sqrt{3}+5i\pm(\sqrt{3}+3i)}{2}\ :\quad 2\sqrt{3}+4i\quad\text{et}\quad\sqrt{3}+i.$$

Les solutions sont $2i$, $\sqrt{3}+i$ et $2\sqrt{3}+4i$. On les range avec $\text{Im}(z_B)<\text{Im}(z_A)<\text{Im}(z_C)$ (parties imaginaires $1<2<4$).

Conclusion :
$$A(2i),\qquad B(\sqrt{3}+i),\qquad C(2\sqrt{3}+4i).$$

**b)** On calcule les trois longueurs, puis on teste la réciproque de Pythagore. $\overrightarrow{AB}=\sqrt{3}-i$ donc $AB=2$ ; $\overrightarrow{BC}=\sqrt{3}+3i$ donc $BC=\sqrt{12}=2\sqrt{3}$ ; $\overrightarrow{AC}=2\sqrt{3}+2i$ donc $AC=4$.

Comme $AB^2+BC^2=4+12=16=AC^2$, le triangle $ABC$ est **rectangle en $B$** ; de plus $\cos\widehat{BAC}=\dfrac{AB}{AC}=\dfrac{1}{2}$, donc $\widehat{BAC}=60^\circ$ et $\widehat{ACB}=30^\circ$.

Conclusion : $ABC$ est un demi-triangle équilatéral, rectangle en $B$.

**c)** Un point est barycentre quand la somme pondérée des affixes, divisée par la somme des coefficients (non nulle), donne son affixe. $1\times z_A+2z_B-z_C=2i+2\sqrt{3}+2i-2\sqrt{3}-4i=0$, et la somme des coefficients vaut $1+2-1=2\neq0$.

Conclusion : $O$ est le barycentre de $\{(A;1);(B;2);(C;-1)\}$ ($z_O=\dfrac{z_A+2z_B-z_C}{2}=0$).

**d)** Pour $OAB$, on compare les trois longueurs : $OA=2$, $OB=|\sqrt{3}+i|=2$ et $AB=2$ : le triangle $OAB$ est **équilatéral**.

Pour le quadrilatère, on compare les vecteurs portés par les côtés opposés : $\overrightarrow{AC}=2\sqrt{3}+2i=2\,\overrightarrow{OB}$ : les droites $(AC)$ et $(OB)$ sont parallèles et $AC=2\,OB$.

Conclusion : $OAB$ est équilatéral ; les quatre points $A$, $O$, $B$, $C$ forment donc un **trapèze** de bases $[OB]$ et $[AC]$ (dans l'ordre $A,O,B,C$ ; l'ordre « $AOCB$ » du sujet donnerait un quadrilatère croisé, car $[AC]$ et $[OB]$ sont les diagonales).

**2. a)** La somme des coefficients vaut $2$ et $O$ est le barycentre : en introduisant $O$ dans chaque distance, les termes croisés s'annulent. Avec $OA^2 = 4$, $OB^2 = 4$, $OC^2=12+16=28$ :
$$MA^2+2MB^2-MC^2=2MO^2+OA^2+2OB^2-OC^2=2MO^2+4+8-28=2MO^2-16.$$

L'égalité devient $2MO^2 - 16 = -8$, soit $MO^2=4$.

Conclusion : $\Gamma_1$ est le **cercle de centre $O$ et de rayon $2$** (il passe par $A$ et $B$).

**b)** Ici la somme des coefficients est nulle ($1 - 2 + 1 = 0$) : pas de barycentre, on introduit $O$ et le terme en $MO^2$ disparaît. Avec $M(x\,;y)$ : $MA^2-2MB^2+MC^2=\big(OA^2-2OB^2+OC^2\big)-2\,\overrightarrow{OM}\cdot\big(\overrightarrow{OA}-2\overrightarrow{OB}+\overrightarrow{OC}\big)$.

Or $OA^2-2OB^2+OC^2=4-8+28=24$ et $z_A-2z_B+z_C=2i - 2\sqrt{3} - 2i + 2\sqrt{3} + 4i = 4i$, soit le vecteur $4\vec v$. Donc l'expression vaut $24-2 \times 4y = 24 - 8y$, et elle est égale à $8$ si et seulement si $y=2$.

Conclusion : $\Gamma_2$ est la **droite d'équation $y=2$**, parallèle à l'axe des abscisses et passant par $A$.

**c)** On réduit chacun des deux vecteurs. Le premier a des coefficients de somme $2$ et de barycentre $O$ ; le second a des coefficients de somme nulle, il est donc constant : $\overrightarrow{MA}+2\overrightarrow{MB}-\overrightarrow{MC}=2\overrightarrow{MO}$ et $\overrightarrow{MA}-2\overrightarrow{MB}+\overrightarrow{MC}=\overrightarrow{OA}-2\overrightarrow{OB}+\overrightarrow{OC}=4\vec v$ (vecteur constant).

Avec $\overrightarrow{MO}(-x;-y)$, le produit scalaire vaut $2\overrightarrow{MO}\cdot4\vec v=-8y$, égal à $-16$ si et seulement si $y=2$.

Conclusion : $\Gamma_3=\Gamma_2$, la droite d'équation $y=2$.

**3. a)** Une similitude directe de centre $A$ s'écrit $z'-z_A=k(z-z_A)$ ; la condition $S(B) = C$ donne $k$. L'écriture complexe est $z'-z_A=k(z-z_A)$ avec
$$k=\dfrac{z_C-z_A}{z_B-z_A}=\dfrac{2\sqrt{3}+2i}{\sqrt{3}-i}=\dfrac{(2\sqrt{3}+2i)(\sqrt{3}+i)}{4}=\dfrac{6 + 2i\sqrt{3} + 2i\sqrt{3} - 2}{4}=1+i\sqrt{3}.$$
D'où $z'=(1+i\sqrt{3})(z-2i)+2i = (1 + i\sqrt{3})z - 2i + 2\sqrt{3} + 2i$, soit
$$\boxed{z'=(1+i\sqrt{3})\,z+2\sqrt{3}}.$$
Vérification : $S(B)=(1+i\sqrt{3})(\sqrt{3}+i)+2\sqrt{3}=4i+2\sqrt{3}=z_C$.

**b)** Le rapport est le module de $k$ et l'angle un argument de $k$ : $|1 + i\sqrt{3}| = \sqrt{1 + 3} = 2$, et $1+i\sqrt{3}=2\left(\dfrac{1}{2} + i\dfrac{\sqrt{3}}{2}\right) = 2e^{i\pi/3}$ (car $\cos\dfrac{\pi}{3}=\dfrac{1}{2}$ et $\sin\dfrac{\pi}{3}=\dfrac{\sqrt{3}}{2}$).

Conclusion : le rapport de $S$ est $2$ et une mesure de son angle est $\dfrac{\pi}{3}$.

**c)** On applique l'écriture complexe à $z_C$, avec $(1 + i\sqrt{3})(2\sqrt{3} + 4i) = 2\sqrt{3} + 4i + 6i - 4\sqrt{3}$ :
$$z_D=(1+i\sqrt{3})(2\sqrt{3}+4i)+2\sqrt{3}=2\sqrt{3}+4i+6i-4\sqrt{3}+2\sqrt{3}=10i.$$

Conclusion : $z_D = 10i$.

**d)** On résout l'équation $S(E) = O$, puis on multiplie par le conjugué du dénominateur :
$$S(E)=O\iff(1+i\sqrt{3})z_E+2\sqrt{3}=0\iff z_E=\dfrac{-2\sqrt{3}}{1+i\sqrt{3}}=\dfrac{-2\sqrt{3}(1-i\sqrt{3})}{4}.$$

Conclusion : $z_E=-\dfrac{\sqrt{3}}{2}+\dfrac{3}{2}\,i$.
