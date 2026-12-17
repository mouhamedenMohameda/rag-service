**1.** On cherche l'équation de la droite du graphe sous la forme $V^2 = a\,x + b$. L'ordonnée à l'origine se lit en $x=0$ : $b = 30{,}25\ \text{m}^2/\text{s}^2$. Le coefficient directeur se calcule avec les deux points lus $(0\,;30{,}25)$ et $(1{,}5\,;4)$ :
$$a = \dfrac{4 - 30{,}25}{1{,}5 - 0} = \dfrac{-26{,}25}{1{,}5} = -17{,}5.$$

Conclusion : droite de coefficient directeur $-17{,}5$ et d'ordonnée à l'origine $30{,}25$ :
$$V^2 = -17{,}5\,x + 30{,}25 \quad (V \text{ en m/s}, x \text{ en m}).$$

**2.** On applique le théorème de l'énergie cinétique au solide entre $O$ et $M$ : la variation d'énergie cinétique est égale à la somme des travaux des forces extérieures (poids $\vec P$, réaction normale $\vec R_N$, frottement $\vec f$).

Entre $O$ et $M$ ($OM = x$), $S$ s'élève de $x\cos\alpha$ (le plan fait $\alpha$ avec la verticale), donc $W(\vec P) = -mgx\cos\alpha$ ; la réaction normale, perpendiculaire au déplacement, ne travaille pas ; le frottement, opposé au déplacement, donne $W(\vec f) = -fx$ :
$$\dfrac{1}{2}mV^2 - \dfrac{1}{2}mV_0^2 = -mgx\cos\alpha - fx.$$

En multipliant par $\dfrac2m$ :

Conclusion :
$$V^2 = -2\left(g\cos\alpha + \dfrac{f}{m}\right)x + V_0^2.$$

**3.** On identifie l'expression théorique de la question 2 avec l'équation expérimentale de la question 1 : même ordonnée à l'origine et même coefficient directeur.

Par identification : $V_0^2 = 30{,}25$, donc $V_0 = 5{,}5\ \text{m/s}$ ; et, avec $\dfrac{f}{m} = \dfrac{0{,}55}{0{,}2} = 2{,}75\ \text{m/s}^2$ :
$$2\left(10\cos\alpha + \dfrac{0{,}55}{0{,}2}\right) = 17{,}5 \iff 10\cos\alpha = 8{,}75 - 2{,}75 = 6 \iff \cos\alpha = 0{,}6.$$

Conclusion : $V_0 = 5{,}5\ \text{m/s}$ et, d'après les données ($\cos 52^\circ = 0{,}6$), $\alpha = 52^\circ$.

**4.** On exprime chaque énergie en fonction de $x$ : $E_c$ avec l'équation de la question 1, $E_p$ avec l'altitude $x\cos\alpha$ au-dessus du plan de référence passant par $O$ ($m = 0{,}2\ \text{kg}$).

$E_c = \dfrac{1}{2}mV^2 = 0{,}1 \times (30{,}25 - 17{,}5\,x) = 3{,}025 - 1{,}75\,x$ (J).

$E_p = mgx\cos\alpha = 0{,}2 \times 10 \times 0{,}6\,x = 1{,}2\,x$ (J).

Conclusion : $E = E_c + E_p = 3{,}025 - 0{,}55\,x$ (J) : elle diminue de $f\,x$, le travail des frottements ($0{,}55\ \text{N}\times x$), ce qui est cohérent avec la non-conservation de l'énergie mécanique en présence de frottements.

**5.1.** On calcule la valeur de la vitesse en $A$ avec l'équation de la question 1, puis on donne les quatre caractéristiques du vecteur (origine, direction, sens, valeur).

En $A$ ($x = 1{,}5\ \text{m}$) : $V_A^2 = -17{,}5\times1{,}5+30{,}25 = 4$, $V_A = 2\ \text{m/s}$.

Conclusion : le vecteur $\vec{V}_A$ a pour origine $A$, pour direction la droite $(OA)$ (à $52^\circ$ de la verticale, soit $38^\circ$ au-dessus de l'horizontale), pour sens de $O$ vers $A$ (vers le haut) et pour valeur $2\ \text{m/s}$.

**5.2.** Après $A$, le solide n'est soumis qu'à son poids (chute libre) ; on applique la deuxième loi de Newton, $\vec a = \vec g$, et on intègre avec les conditions initiales en $A$ (origine du repère, $t=0$).

Composantes initiales (le vecteur vitesse fait $\alpha$ avec la verticale) : $V_{Ax} = V_A\sin\alpha = 2\times0{,}79 = 1{,}58\ \text{m/s}$ et $V_{Ay} = V_A\cos\alpha = 2\times0{,}6 = 1{,}2\ \text{m/s}$. Seul le poids agit ($a_x = 0$, $a_y = -g$), d'où $v_x = 1{,}58$ et $v_y=-10t+1{,}2$, puis :
$$x = 1{,}58\,t, \qquad y = -5t^2 + 1{,}2\,t.$$

On élimine $t = \dfrac{x}{V_A\sin\alpha}$ dans l'expression de $y$ :

Conclusion : trajectoire parabolique :
$$y = -\dfrac{g}{2V_A^2\sin^2\alpha}x^2 + \dfrac{\cos\alpha}{\sin\alpha}x \approx -2{,}0\,x^2 + 0{,}76\,x.$$
