**1.** On place les points $(t\,;\,V)$ du tableau dans un repère (par exemple $1\ \text{cm}$ pour $0{,}1\ \text{s}$ et $1\ \text{cm}$ pour $0{,}5\ \text{m/s}$) et on regarde leur disposition.

Les écarts de vitesse sont constants : $+0{,}4\ \text{m/s}$ toutes les $0{,}2\ \text{s}$.

Conclusion : les points $(0{,}2\,;\,2{,}4)$, $(0{,}4\,;\,2{,}8)$, …, $(1\,;\,4)$ sont alignés : le graphe $V = f(t)$ est une **droite**.

**2.** Une vitesse qui varie de façon affine avec le temps, sur une trajectoire rectiligne, caractérise un mouvement rectiligne uniformément varié : $V = at + V_0$, où $a$ est le coefficient directeur et $V_0$ l'ordonnée à l'origine.

$V$ est une fonction affine croissante du temps et le mouvement est rectiligne : mouvement **rectiligne uniformément accéléré**. L'accélération est le coefficient directeur :
$$a = \dfrac{4 - 2{,}4}{1 - 0{,}2} = \dfrac{1{,}6}{0{,}8} = 2\ \text{m/s}^2.$$

L'ordonnée à l'origine donne $V_0$ : $V = 2t + V_0$ et $2{,}4 = 2 \times 0{,}2 + V_0$, donc $V_0 = 2\ \text{m/s}$.

Conclusion : mouvement rectiligne uniformément accéléré, $a = 2\ \text{m/s}^2$ et $V_0 = 2\ \text{m/s}$.

**3.** Système : le solide $S$, dans le référentiel terrestre supposé galiléen. Forces : le poids $\vec P$ et la réaction $\vec R$ du plan, perpendiculaire au plan sans frottement. On applique la R.F.D. $\sum \vec F = m\vec a$ et on projette sur la ligne de pente, orientée vers le bas.

Le plan fait l'angle $\alpha = 60^\circ$ avec la verticale, donc la composante du poids le long de la pente est $mg\cos\alpha$ ; $\vec R$ a une projection nulle. Sans frottement :
$$a_0 = g\cos\alpha = 10 \times 0{,}5 = 5\ \text{m/s}^2.$$

$a = 2\ \text{m/s}^2 < a_0$ : il existe une force de frottement $\vec{f}$, parallèle à la pente et opposée au mouvement. R.F.D. projetée : $mg\cos\alpha - f = ma$, donc
$$f = m(a_0 - a) = 0{,}2 \times (5 - 2) = 0{,}6\ \text{N}.$$

Conclusion : $a_0 = 5\ \text{m/s}^2 > a$, donc les frottements existent et $f = 0{,}6\ \text{N}$.

**4.1.** Après $B$, le solide n'est soumis qu'à son poids (résistance de l'air négligée) : la R.F.D. donne $\vec a = \vec g$. On intègre deux fois avec les conditions initiales en $B$ (origine du repère).

En $B$ ($t = 1\ \text{s}$), $V_B = 4\ \text{m/s}$, dirigée suivant la pente vers le bas : elle fait l'angle $\alpha$ avec la verticale. Composantes : $V_{Bx} = V_B\sin\alpha$, $V_{By} = -V_B\cos\alpha$.

Dans l'air, seul le poids agit : $a_x = 0$, $a_y = -g$. Avec $x(0) = y(0) = 0$ :
$$x = V_B\sin\alpha\,t, \qquad y = -\dfrac{1}{2}gt^2 - V_B\cos\alpha\,t.$$

On élimine le temps : $t = \dfrac{x}{V_B\sin\alpha}$, d'où
$$y = -\dfrac{g}{2V_B^2\sin^2\alpha}x^2 - \dfrac{x}{\tan\alpha}.$$

Conclusion : la trajectoire est un arc de parabole ; numériquement ($V_B^2\sin^2\alpha = 16 \times \dfrac34 = 12$, $\tan\alpha = \sqrt{3}$) : $y = -\dfrac{5}{12}x^2 - \dfrac{\sqrt{3}}{3}x \approx -0{,}417\,x^2 - 0{,}577\,x$.

**4.2.** Le point $D$ est sur le sol, à la hauteur $h = 2\ \text{m}$ sous $B$ : on écrit que ses coordonnées vérifient l'équation de la trajectoire avec $y_D = -h$, puis on garde la racine positive ($D$ est du côté de $\vec i$).

Le sol est à $y_D = -h = -2\ \text{m}$ :
$$\dfrac{5}{12}x^2 + \dfrac{\sqrt{3}}{3}x - 2 = 0.$$

Discriminant : $\Delta = \dfrac{1}{3} + 4 \times \dfrac{5}{12} \times 2 = \dfrac{11}{3} \approx 3{,}67$, $\sqrt{\Delta} \approx 1{,}915$. Racine positive : $x_D = \dfrac{-0{,}577 + 1{,}915}{2 \times 0{,}417} \approx 1{,}61\ \text{m}$ (l'autre racine est négative).

Conclusion : dont la racine positive est $x_D \approx 1{,}61\ \text{m}$. Donc $D(1{,}61\ \text{m}\,;\,-2\ \text{m})$.
