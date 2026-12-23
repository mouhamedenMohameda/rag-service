## Exercice 1
@fig 1 p1 562,398,868,584 | Avancement en fonction du temps | 1.1.
@note Corrigé BacUp, non officiel. Corrigé scanné manuscrit, auteur non indiqué. Sur la figure agrandie : palier $x_f = 80$ mmol, tangente à l'origine passant par (10 min ; 80 mmol), $t_{1/2} \approx 7$ min (le corrigé scanné lit 7,5 min). Sa définition du temps de demi-réaction (moitié du réactif limitant) ne convient pas à une réaction limitée : on prend la moitié de l'avancement final. Il écrit la vitesse volumique 0,3 mol/L/min, ici 0,33 ; il trouve $m(E) = 13{,}43$ g par arrondi de la quantité d'anhydride, ici 13,5 g. Le volume des gouttes d'acide sulfurique est négligé.
@calc abs(Rational(956,1000)*11/88 - Rational(12,100)) < Rational(1,1000)
@calc Eq(Rational(8,100)**2/(Rational(12,100)-Rational(8,100))**2, 4)
@calc abs(8/(11+Rational(12,100)*88/Rational(81,100)) - Rational(333,1000)) < Rational(1,1000)
@calc abs(Rational(966,1000)*14/158*158 - Rational(1352,100)) < Rational(1,100)
**1.1.** Le temps de demi-réaction $t_{1/2}$ est la durée au bout de laquelle l'avancement atteint la moitié de sa valeur finale.

Le palier donne $x_f = 80\ \text{mmol}$, donc $x(t_{1/2}) = 40\ \text{mmol}$. La courbe donne **$t_{1/2} \approx 7\ \text{min}$**.

**1.2.** La vitesse initiale est le coefficient directeur de la tangente à l'origine, qui passe par $(0\ ;\ 0)$ et $(10\ \text{min}\ ;\ 80\ \text{mmol})$ :

$$v_0 = \dfrac{80 - 0}{10 - 0} = \mathbf{8\ mmol/min}$$

Volume du mélange : $V_B = \dfrac{n_B M_B}{\rho_B} = \dfrac{0{,}12 \times 88}{0{,}810} \approx 13\ \text{mL}$, donc $V = V_A + V_B = 24\ \text{mL}$.

Vitesse volumique initiale : $v_{V0} = \dfrac{v_0}{V} = \dfrac{8}{24} \approx \mathbf{0{,}33\ mol \cdot L^{-1} \cdot min^{-1}}$.

**2.1.**

$$CH_3-CH_2-CH_2-COOH + HO-CH_2-CH_2-CH(CH_3)-CH_3 \rightleftharpoons CH_3-CH_2-CH_2-COO-CH_2-CH_2-CH(CH_3)-CH_3 + H_2O$$

A : **acide butanoïque**. B : **3-méthylbutan-1-ol**. E : **butanoate de 3-méthylbutyle**.

**2.2.** $n_A = \dfrac{\rho_A V_A}{M_A} = \dfrac{0{,}956 \times 11}{88} \approx \mathbf{0{,}12\ mol}$.

**2.3.** À l'équilibre, $x_f = 0{,}08\ \text{mol}$ :

$$K = \dfrac{x_f^2}{(n_A - x_f)(n_B - x_f)} = \dfrac{0{,}08^2}{0{,}04 \times 0{,}04} = \mathbf{4}$$

**3.**

$$CH_3-CH(CH_3)-CH_2-CH_2OH + (CH_3-CH_2-CH_2-CO)_2O \to CH_3-CH_2-CH_2-COO-CH_2-CH_2-CH(CH_3)-CH_3 + CH_3-CH_2-CH_2-COOH$$

$n_B = \dfrac{0{,}810 \times 13}{88} \approx 0{,}12\ \text{mol}$ et $n_{AN} = \dfrac{0{,}966 \times 14}{158} \approx 0{,}086\ \text{mol}$.

L'anhydride est le réactif limitant et la réaction est totale, donc $n_E = n_{AN}$ :

$m(E) = n_E\,M(E) = 0{,}0856 \times 158 \approx \mathbf{13{,}5\ g}$.

## Exercice 2
@note Corrigé BacUp, non officiel. Conforme au corrigé scanné manuscrit, auteur non indiqué.
@calc abs(10**(-Rational(29,10)) - Rational(126,100000)) < 1e-5
@calc abs(-log((10**(-2.9))**2/(0.01-10**(-2.9)),10) - 3.74) < 0.01
@calc abs(0.01*0.01/10**(-3.4) - 0.01 - 0.241) < 0.001
**1.** $[H_3O^+]_1 = 10^{-pH_1} = 10^{-2}\ \text{mol/L} = C$ : $S_1$ est la solution d'**acide fort**.

$[H_3O^+]_2 = 10^{-pH_2} = 10^{-2{,}9} \approx 1{,}26 \times 10^{-3}\ \text{mol/L} < C$ : $S_2$ est la solution d'**acide faible**.

$$HCl + H_2O \to H_3O^+ + Cl^-$$

$$HCOOH + H_2O \rightleftharpoons H_3O^+ + HCOO^-$$

**2.1.** Électroneutralité ($[OH^-]$ négligeable) : $[HCOO^-] = [H_3O^+] = 1{,}26 \times 10^{-3}\ \text{mol/L}$.

Conservation de la matière : $[HCOOH] = C - [HCOO^-] = 8{,}74 \times 10^{-3}\ \text{mol/L}$.

$$pK_a = -\log \dfrac{[H_3O^+][HCOO^-]}{[HCOOH]} = -\log \dfrac{(1{,}26 \times 10^{-3})^2}{8{,}74 \times 10^{-3}}$$

D'où **$pK_a = 3{,}74$**.

**2.2.** $\alpha = \dfrac{[HCOO^-]}{C} = \dfrac{1{,}26 \times 10^{-3}}{10^{-2}} \approx \mathbf{0{,}126}$, soit $12{,}6\ \%$.

**3.** La dilution conserve la quantité d'acide et $S'_1$ reste une solution d'acide fort :

$CV = [H_3O^+]'\,V'_1$ avec $[H_3O^+]' = 10^{-3{,}4}\ \text{mol/L}$.

$V'_1 = \dfrac{10^{-2} \times 10^{-2}}{10^{-3{,}4}} \approx 0{,}25\ \text{L}$.

$V_1 = V'_1 - V = 0{,}251 - 0{,}010 \approx \mathbf{0{,}24\ L}$.

## Exercice 3
@fig 1 p1 682,886,862,1170 | Trajectoires des deux ions | 1. Préciser
@note Corrigé BacUp, non officiel. Corrigé scanné manuscrit, auteur non indiqué. Conforme pour le sens de B et les valeurs ; il se trompe en 2 en donnant la force horizontale vers la droite : au point O elle est perpendiculaire à la vitesse, dirigée vers le centre, donc vers le bas de la figure. Diamètres lus sur la figure : 3 cm pour Li+ et 6 cm pour l'autre ion.
@calc Eq(Rational(1,10**26)*3*10**5/(Rational(16,10**20)*Rational(15,1000)), Rational(5,4))
@calc Eq(Rational(16,10**20)*3*10**5*Rational(5,4), Rational(6,10**14))
@calc abs(4e-26/1.67e-27 - 24) < 0.1
**1.** La force $\vec{F} = e\,\vec{V} \wedge \vec{B}$ est dirigée vers le centre de la trajectoire. La règle de la main droite donne : $\vec{B}$ est perpendiculaire au plan de la figure, **sortant**.

**2.** Au point O, la force de Lorentz a les caractéristiques suivantes :

- point d'application : O ;
- direction : perpendiculaire à $\vec{V}$ et à $\vec{B}$ (verticale sur la figure) ;
- sens : vers le centre de la trajectoire (vers le bas sur la figure) ;
- valeur : $F = eVB = 1{,}6 \times 10^{-19} \times 3 \times 10^{5} \times 1{,}25 = \mathbf{6 \times 10^{-14}\ N}$, avec $B$ calculé en 4.

**3.** Système : l'ion $Li^+$. Référentiel du laboratoire, galiléen. Force : $\vec{F} = e\,\vec{V} \wedge \vec{B}$.

Deuxième loi de Newton : $m_{Li}\,\vec{a} = e\,\vec{V} \wedge \vec{B}$.

La force est perpendiculaire à la vitesse, donc $a_t = \dfrac{dV}{dt} = 0$ : $V$ est constante, le mouvement est **uniforme**.

Sur la normale : $eVB = m_{Li}\dfrac{V^2}{r}$, donc $r = \dfrac{m_{Li}V}{eB} = \text{cte}$. La trajectoire, plane et de rayon de courbure constant, est **circulaire**.

**4.** D'après la figure, $r_{Li^+} = \dfrac{3}{2} = 1{,}5\ \text{cm}$.

$$B = \dfrac{m_{Li}V}{e\,r_{Li^+}} = \dfrac{10^{-26} \times 3 \times 10^{5}}{1{,}6 \times 10^{-19} \times 1{,}5 \times 10^{-2}} = \mathbf{1{,}25\ T}$$

**5.** D'après la figure, $r_{X^{2+}} = \dfrac{6}{2} = 3\ \text{cm}$, donc

$\dfrac{r_{X^{2+}}}{r_{Li^+}} = \dfrac{3}{1{,}5} = \mathbf{2}$.

**6.** $\dfrac{r_{X^{2+}}}{r_{Li^+}} = \dfrac{m_X V/(2eB)}{m_{Li}V/(eB)} = \dfrac{m_X}{2\,m_{Li}} = 2$, donc $m_X = 4\,m_{Li} = 4 \times 10^{-26}\ \text{kg}$.

$A = \dfrac{m_X}{m_p} = \dfrac{4 \times 10^{-26}}{1{,}67 \times 10^{-27}} \approx 24$ : $X^{2+}$ est l'ion **$^{24}_{12}Mg^{2+}$**.

## Exercice 4
@fig 1 p2 688,236,858,396 | Circuit RC | 1. Reproduire
@fig 2 p2 598,490,854,678 | Figure 2 : tensions en fonction du temps | 3.1.
@note Corrigé BacUp, non officiel. Conforme au corrigé scanné manuscrit (auteur non indiqué) pour 2 et 3. En 1 son schéma met la masse en M et la voie Y en B sans préciser que la voie Y doit être inversée. Lu sur la figure 2 à la date $t_1$ : environ 11 V sur $(C_1)$ et 1 V sur $(C_2)$.
**1.** Schéma : le circuit de la figure 1, avec la masse de l'oscilloscope reliée au point M, la voie X reliée au point A et la voie Y reliée au point B. La voie X donne $u_{AM}$. La voie Y donne $u_{BM}$ : on appuie sur le bouton INV pour visualiser $u_{MB}$.

**2.1.** Loi d'additivité des tensions : $u_{AM} + u_{MB} = E$.

Or $u_{MB} = Ri$ et $i = \dfrac{dq}{dt} = C\dfrac{du_{AM}}{dt}$, donc $RC\dfrac{du_{AM}}{dt} + u_{AM} = E$.

D'où

$$\dfrac{du_{AM}(t)}{dt} + \dfrac{1}{RC}u_{AM}(t) = \dfrac{E}{RC}$$

**2.2.** $\dfrac{du_{AM}}{dt} = \dfrac{U_P}{\tau}e^{-\frac{t}{\tau}}$. En remplaçant dans l'équation :

$$U_P\,e^{-\frac{t}{\tau}}\left(\dfrac{1}{\tau} - \dfrac{1}{RC}\right) + \dfrac{U_P}{RC} = \dfrac{E}{RC}$$

Cette égalité est vraie à tout instant, donc **$U_P = E$** et **$\tau = RC$**.

**3.1.** Le condensateur est initialement déchargé : $u_{AM}(0) = 0$. Donc **$(C_1)$ représente $u_{AM}$** et **$(C_2)$ représente $u_{MB}$**.

**3.2.** À $t = 0$, $u_{AM} = 0$, donc $E = u_{MB}(0)$. La courbe $(C_2)$ donne **$E = 12\ \text{V}$**.

**3.3.** À $t_1$, $u_{AM} \approx 11\ \text{V} < E = 12\ \text{V}$ : le régime permanent n'est pas encore atteint.

## Exercice 5
@note Corrigé BacUp, non officiel. Exercice imprimé « Exercice 1 » sur le sujet, c'est le cinquième. Conforme au corrigé scanné manuscrit (auteur non indiqué) pour 1 et 2. En 3 il se trompe en donnant à $k + 1/2$ des valeurs entières (0,8 ; 0,66 ; 0,57 ; 0,5 ; 0,44 ; 0,4 µm) ; les bonnes valeurs, avec $k$ entier, sont données ici.
@calc Eq(Rational(3,10)*Rational(6,10)/(Rational(36,100)-Rational(3,10)), 3)
@calc Eq(Rational(6,1000)*Rational(15,10)-Rational(3,1000), Rational(6,1000))
@calc len([k for k in range(-20,21) if abs(k*Rational(36,100))<=3])==17 and len([k for k in range(-20,21) if abs((k+Rational(1,2))*Rational(36,100))<=3])==16
@calc [k for k in range(30) if Rational(4,10)<=4/(k+Rational(1,2))<=Rational(8,10)]==[5,6,7,8,9]
**1.1.** L'interfrange est la distance qui sépare les milieux de deux franges consécutives de même nature.

**1.2.** $i_1 = \dfrac{\lambda D}{a_1}$ et $i_2 = \dfrac{\lambda D}{a_1 + \varepsilon}$, donc $i_1 a_1 = i_2(a_1 + \varepsilon)$.

$$a_1 = \dfrac{i_2\,\varepsilon}{i_1 - i_2} = \dfrac{0{,}3 \times 0{,}6}{0{,}36 - 0{,}3} = \mathbf{3\ mm}$$

$$\lambda = \dfrac{a_1 i_1}{D} = \dfrac{3 \times 10^{-3} \times 0{,}36 \times 10^{-3}}{1{,}5} = 7{,}2 \times 10^{-7}\ \text{m} = \mathbf{0{,}72\ \mu m}$$

**2.1.** Schéma : les deux faisceaux, de même ouverture $\alpha$, issus de $S_1$ et $S_2$, ont leurs bords parallèles deux à deux. On hachure leur partie commune, qui commence au point où le bord inférieur du faisceau de $S_1$ coupe le bord supérieur de celui de $S_2$ et s'élargit jusqu'à l'écran.

Ce point est à la distance $d = \dfrac{a}{\alpha}$ des sources, et $l = \alpha(D - d)$, donc

$$l = \alpha D - a = 0{,}006 \times 1{,}5 - 3 \times 10^{-3} = 6 \times 10^{-3}\ \text{m} = \mathbf{6\ mm}$$

**2.2.** Pour $a = 3\ \text{mm}$, $i = 0{,}36\ \text{mm}$.

Franges brillantes : $x = ki$ avec $-\dfrac{l}{2} \le x \le \dfrac{l}{2}$, donc $-8{,}33 \le k \le 8{,}33$ : **17 franges brillantes**.

Franges sombres : $x = \left(k + \dfrac{1}{2}\right)i$, donc $-8{,}83 \le k \le 7{,}83$ : **16 franges sombres**.

**3.** Frange obscure : $x = \left(k + \dfrac{1}{2}\right)\dfrac{\lambda D}{a}$, donc

$$\lambda = \dfrac{a x}{\left(k + \dfrac{1}{2}\right)D} = \dfrac{3 \times 10^{-3} \times 2 \times 10^{-3}}{\left(k + \dfrac{1}{2}\right) \times 1{,}5} = \dfrac{4}{k + \dfrac{1}{2}}\ \mu\text{m}$$

$0{,}4 \le \lambda \le 0{,}8$ donne $4{,}5 \le k \le 9{,}5$, donc $k$ va de 5 à 9.

| $k$ | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|
| $\lambda$ (µm) | 0,727 | 0,615 | 0,533 | 0,471 | 0,421 |
