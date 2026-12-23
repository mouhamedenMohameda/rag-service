## Exercice 1
@fig 1 p1 606,438,848,686 | Concentration en diiode à deux températures | 2.1. Définir
@note Corrigé BacUp, non officiel. Conforme au corrigé scanné (auteur non indiqué). Tangentes à l'origine lues sur la figure : (150 min ; 5 × 10⁻² mol/L) à 380 °C et (300 min ; 5 × 10⁻² mol/L) à 280 °C. La figure du scan porte aussi une troisième droite, qui part de (0 ; 2 × 10⁻²) et ne sert à aucune question.
@calc Eq(Rational(5,100)/150, Rational(1,3000))
@calc Eq(Rational(5,100)/300, Rational(1,6000))
@calc abs(0.05/150 - 3.33e-4) < 1e-6
**1.1.** On refroidit rapidement l'ampoule pour bloquer la décomposition de $HI$ (trempe) : la quantité de diiode ne change plus pendant le dosage.

**1.2.** Demi-équations :

$$I_2 + 2e^- \to 2I^-$$

$$2S_2O_3^{2-} \to S_4O_6^{2-} + 2e^-$$

Équation bilan :

$$I_2 + 2S_2O_3^{2-} \to 2I^- + S_4O_6^{2-}$$

**1.3.** À l'équivalence, les réactifs sont dans les proportions stœchiométriques :

$$\dfrac{n(I_2)}{1} = \dfrac{n(S_2O_3^{2-})}{2}$$

avec $n(S_2O_3^{2-}) = CV$, d'où $n(I_2) = \dfrac{CV}{2}$.

**2.1.** La vitesse instantanée de formation du diiode est la dérivée par rapport au temps de sa quantité de matière : $v = \dfrac{dn(I_2)}{dt}$. La vitesse volumique est $v_{vol} = \dfrac{dC_0}{dt}$ : c'est le coefficient directeur de la tangente à la courbe $C_0 = f(t)$ au point considéré.

**2.2.** À $t = 0$, on prend le coefficient directeur de la tangente à l'origine.

À $\theta = 380\ ^\circ\text{C}$, la tangente passe par $(0\ ;\ 0)$ et $(150\ \text{min}\ ;\ 5 \times 10^{-2}\ \text{mol/L})$ :

$$v_{vol} = \dfrac{5 \times 10^{-2}}{150} \approx \mathbf{3{,}3 \times 10^{-4}\ \text{mol.L}^{-1}\text{.min}^{-1}}$$

À $\theta = 280\ ^\circ\text{C}$, la tangente passe par $(0\ ;\ 0)$ et $(300\ \text{min}\ ;\ 5 \times 10^{-2}\ \text{mol/L})$ :

$$v_{vol} = \dfrac{5 \times 10^{-2}}{300} \approx \mathbf{1{,}7 \times 10^{-4}\ \text{mol.L}^{-1}\text{.min}^{-1}}$$

**2.3.** Ces deux expériences mettent en évidence la **température** : la vitesse de formation du diiode est plus grande à $380\ ^\circ\text{C}$ qu'à $280\ ^\circ\text{C}$.

## Exercice 2
@note Corrigé BacUp, non officiel. Conforme au corrigé scanné sauf au 2.2 : il trouve 3,15 × 10⁻¹² mol, ce qui correspond à un volume de 50 mL, alors que le mélange fait 45 mL, soit 2,8 × 10⁻¹² mol. À faire relire : la question 2.2 est lue comme la quantité d'ions OH⁻ présents dans le mélange, comme dans le corrigé scanné ; la quantité de soude versée serait environ 1,1 × 10⁻⁴ mol.
@calc Eq(Rational(122,1000)/(122*Rational(1,10)), Rational(1,100))
@calc abs(-log((10**(-3.1))**2/(0.01-10**(-3.1)),10) - 4.16) < 0.01
@calc abs(0.045*10**(3.8-14) - 2.84e-12) < 1e-14
**1.1.** $M(C_6H_5COOH) = 7 \times 12 + 6 \times 1 + 2 \times 16 = 122\ \text{g/mol}$.

$$C_A = \dfrac{n}{V} = \dfrac{m}{MV} = \dfrac{0{,}122}{122 \times 0{,}1} = \mathbf{10^{-2}\ \text{mol/L}}$$

**1.2.**

$$C_6H_5COOH + H_2O \rightleftharpoons C_6H_5COO^- + H_3O^+$$

**1.3.** $K_a = \dfrac{[H_3O^+][A^-]}{[AH]}$.

En négligeant les ions $OH^-$, l'électroneutralité donne $[A^-] = [H_3O^+]$. La conservation de la matière donne $[AH] = C_A - [A^-] = C_A - [H_3O^+]$.

Donc $K_a = \dfrac{[H_3O^+]^2}{C_A - [H_3O^+]}$, d'où $pKa = -\log\dfrac{[H_3O^+]^2}{C_A - [H_3O^+]}$.

Avec $[H_3O^+] = 10^{-3{,}1} \approx 7{,}9 \times 10^{-4}\ \text{mol/L}$ :

$$pKa = -\log\dfrac{(7{,}9 \times 10^{-4})^2}{10^{-2} - 7{,}9 \times 10^{-4}} \approx \mathbf{4{,}16}$$

**2.1.**

$$C_6H_5COOH + OH^- \to C_6H_5COO^- + H_2O$$

**2.2.** $[OH^-] = 10^{pH - 14} = 10^{-10{,}2} \approx 6{,}3 \times 10^{-11}\ \text{mol/L}$.

$$n(OH^-) = [OH^-](V_A + V_B) = 6{,}3 \times 10^{-11} \times 45 \times 10^{-3} \approx \mathbf{2{,}8 \times 10^{-12}\ \text{mol}}$$

## Exercice 3
@fig 1 p2 660,196,845,392 | Figure 2 : solide tiré sur le plan incliné | 1.1. Déterminer
@note Corrigé BacUp, non officiel. Conforme au corrigé scanné (auteur non indiqué) sauf au 1.3 : il écrit −125 J pour le travail du poids, la valeur juste est −500 J. L'énoncé ne donne pas g ; on prend g = 10 m/s², comme dans le corrigé scanné.
@calc Eq(Rational(1525,10)*Rational(9,10)/25 - 10*Rational(1,2), Rational(49,100))
@calc Eq(Rational(1525,10)*4*Rational(9,10), 549)
@calc Eq((Rational(1625,10)-Rational(1525,10))*Rational(9,10), 9)
@calc Eq(25*Rational(49,100)*4/(25*10*Rational(1,2)), Rational(392,1000))
**1.1.** Système : le solide. Référentiel : terrestre, supposé galiléen. Forces : le poids $\vec{P}$, la réaction $\vec{R}$ du plan (normale au plan) et la tension $\vec{T}$ de la corde, de valeur $T = F$.

Deuxième loi de Newton : $\vec{P} + \vec{R} + \vec{T} = m\vec{a}$.

Projection sur la ligne de plus grande pente, vers le haut : $F\cos\beta - mg\sin\alpha = ma$, d'où avec $g = 10\ \text{m/s}^2$ :

$$a = \dfrac{F\cos\beta}{m} - g\sin\alpha = \dfrac{152{,}5 \times 0{,}9}{25} - 10 \times 0{,}5 = \mathbf{0{,}49\ \text{m/s}^2}$$

La trajectoire est une droite et $a$ est constante : le mouvement est **rectiligne uniformément varié** (accéléré).

Avec $x_0 = 0$ et $V_0 = 0$ : $x = \dfrac{1}{2}at^2$, soit $\mathbf{x = 0{,}245\,t^2}$ ($x$ en m, $t$ en s).

**1.2.**

$$W_{AB}(\vec{T}) = F\,d\cos\beta = 152{,}5 \times 4 \times 0{,}9 = \mathbf{549\ \text{J}}$$

$W > 0$ : le travail est moteur.

**1.3.** Poids :

$$W_{AB}(\vec{P}) = -mgd\sin\alpha = -25 \times 10 \times 4 \times 0{,}5 = \mathbf{-500\ \text{J}}$$

C'est un travail résistant.

Réaction du plan : $W_{AB}(\vec{R}) = 0$, car $\vec{R}$ est perpendiculaire au déplacement. Ce travail est nul.

**2.** L'accélération est la même. Avec le frottement, la projection donne $F'\cos\beta - mg\sin\alpha - f = ma$. Sans frottement, $F\cos\beta - mg\sin\alpha = ma$. Donc :

$$f = (F' - F)\cos\beta = (162{,}5 - 152{,}5) \times 0{,}9 = \mathbf{9\ \text{N}}$$

**3.** L'altitude du solide par rapport au plan horizontal passant par $B$ est $-(d - x)\sin\alpha$, donc :

$$E_P(x) = -mg(d - x)\sin\alpha = \mathbf{125\,x - 500}$$

$v^2 = 2ax$, donc :

$$E_c(x) = \dfrac{1}{2}mv^2 = max = \mathbf{12{,}25\,x}$$

$$E_m(x) = E_c(x) + E_P(x) = \mathbf{137{,}25\,x - 500}$$

($x$ en m, énergies en J.)

**4.** De $B$ à $C$, sans la force $\vec{F}$ et sans frottement, l'énergie mécanique se conserve : $E_m(B) = E_m(C)$, avec $E_P(B) = 0$ et $E_c(C) = 0$.

$$E_c(B) = mg\,BC\sin\alpha$$

$$BC = \dfrac{E_c(B)}{mg\sin\alpha} = \dfrac{12{,}25 \times 4}{25 \times 10 \times 0{,}5} = \mathbf{0{,}392\ \text{m}}$$

## Exercice 4
@fig 1 p2 668,895,846,1018 | Figure 3 : accélération et déviation électrique | 2.1. Etablir
@fig 2 p3 748,100,862,212 | Figure 4 : zone carrée du champ magnétique | 3.1. Déterminer
@note Corrigé BacUp, non officiel. Conforme au corrigé scanné (auteur non indiqué). Le sens de la déviation est lu sur les figures 3 et 4.
@calc Eq(6000*Rational(3,100), 180)
@calc abs(8.0e6 - sqrt(2*1.6e-19*180/9e-31)) < 1
@calc Eq(2*180*Rational(3,10), 108)
@calc abs(asin(0.04/(9e-31*8e6/(1.6e-19*2.25e-4)))*180/pi - 11.5) < 0.1
**1.1.** L'électron, de charge négative, est accéléré de $C$ vers $A$ : la plaque $A$ l'attire, donc $V_A > V_C$ et $\mathbf{U_0 > 0}$.

$$U_0 = E\,d_0 = 6 \times 10^{3} \times 3 \times 10^{-2} = \mathbf{180\ \text{V}}$$

**1.2.** Théorème de l'énergie cinétique entre $C$ et $A$ :

$$\dfrac{1}{2}mV_0^2 - 0 = eU_0$$

$$V_0 = \sqrt{\dfrac{2eU_0}{m}} = \sqrt{\dfrac{2 \times 1{,}6 \times 10^{-19} \times 180}{9 \times 10^{-31}}} = \mathbf{8 \times 10^{6}\ \text{m/s}}$$

Il n'y a pas de force entre $A$ et $O$ : l'électron arrive en $O'$ puis en $O$ avec cette vitesse.

**2.1.** Système : l'électron, dans le référentiel du laboratoire supposé galiléen. Seule force : $\vec{F} = -e\vec{E}$, dirigée vers $P_1$, avec $E = \dfrac{U}{d}$.

Deuxième loi de Newton : $m\vec{a} = -e\vec{E}$, d'où $a_x = 0$ et $a_y = \dfrac{eU}{md}$.

Conditions initiales en $O$ : $x_0 = y_0 = 0$, $V_{0x} = V_0$, $V_{0y} = 0$. Les équations horaires sont :

$$x = V_0t \qquad y = \dfrac{eU}{2md}t^2$$

On élimine $t$ : $y = \dfrac{eU}{2mdV_0^2}x^2$. Avec $V_0^2 = \dfrac{2eU_0}{m}$ :

$$\mathbf{y = \dfrac{U}{4dU_0}x^2}$$

La trajectoire est un **arc de parabole** ($0 \le x \le l$).

**2.2.** À la sortie, $\tan\alpha$ est la pente de la tangente à la trajectoire au point d'abscisse $x = l$ :

$$\tan\alpha = \left(\dfrac{dy}{dx}\right)_{x = l} = \dfrac{Ul}{2dU_0}$$

$$U = \dfrac{2dU_0\tan\alpha}{l} = 2 \times 180 \times 0{,}3 = \mathbf{108\ \text{V}}$$

**3.1.** Seule force : la force magnétique $\vec{F} = -e\vec{V} \wedge \vec{B}$. D'après la deuxième loi de Newton, $m\vec{a} = \vec{F}$.

$\vec{F}$ est perpendiculaire à $\vec{V}$, donc $a_t = \dfrac{dV}{dt} = 0$ : la vitesse reste égale à $V_0$.

Suivant la normale : $a_n = \dfrac{V_0^2}{R} = \dfrac{eV_0B}{m}$, donc $R = \dfrac{mV_0}{eB}$ est constant. Le mouvement est **circulaire uniforme**.

Avec $V_0 = \sqrt{\dfrac{2eU_0}{m}}$ :

$$\mathbf{R = \dfrac{1}{B}\sqrt{\dfrac{2mU_0}{e}}}$$

**3.2.**

$$R = \dfrac{mV_0}{eB} = \dfrac{9 \times 10^{-31} \times 8 \times 10^{6}}{1{,}6 \times 10^{-19} \times 2{,}25 \times 10^{-4}} = 0{,}2\ \text{m} = 20\ \text{cm}$$

L'électron sort par le côté $[PN]$ :

$$\sin\alpha' = \dfrac{a}{R} = \dfrac{4}{20} = 0{,}2$$

$$\mathbf{\alpha' \approx 11{,}5^\circ}$$

**3.3.** L'électron effectue un quart de cercle et sort par le côté $[MN]$ : le centre de la trajectoire est $M$, donc $R = \dfrac{a}{2} = 2\ \text{cm}$.

$$B = \dfrac{mV_0}{eR} = \dfrac{9 \times 10^{-31} \times 8 \times 10^{6}}{1{,}6 \times 10^{-19} \times 2 \times 10^{-2}} = \mathbf{2{,}25 \times 10^{-3}\ \text{T}}$$

## Exercice 5
@fig 1 p3 572,405,848,556 | Figure 5 : tige sur les rails reliée à une masse | 1. Déterminer le sens
@note Corrigé BacUp, non officiel. Conforme au corrigé scanné (auteur non indiqué). Les bornes du générateur sont lues sur la figure 5 (borne positive du côté du rail AB). L'énoncé ne donne pas g ; on prend g = 10 m/s², comme dans le corrigé scanné. La longueur utile de la tige dans le champ est la distance d entre les rails.
@calc Eq(Rational(3,10000)/1, Rational(3,10**4))
@calc Eq(Rational(3,10000)*10/Rational(5,100), Rational(6,100))
@calc Eq(15*Rational(5,100)*Rational(6,100)/(Rational(15,1000)*10), Rational(3,10))
@calc abs(atan(0.3)*180/pi - 16.7) < 0.05
**1.** La masse $m$ tire la tige vers la poulie. À l'équilibre, la force de Laplace $\vec{F} = I\,\vec{d} \wedge \vec{B}$ doit être horizontale, dirigée vers $B$ et $B'$. D'après la figure, le courant va de $P$ vers $P'$ dans la tige. D'après la règle de la main droite, **$\vec{B}$ est vertical ascendant**.

Tige : $\vec{P_t} + \vec{R} + \vec{T} + \vec{F} = \vec{0}$. En projection sur les rails : $T = F = IdB$.

Masse $m$ : $\vec{P} + \vec{T'} = \vec{0}$, donc $T' = mg$.

Comme $T = T'$ : $IdB = mg$, d'où

$$\mathbf{B = \dfrac{mg}{Id}}$$

**2.1.** On porte $I$ en abscisse ($1\ \text{cm}$ pour $0{,}5\ \text{A}$) et $m$ en ordonnée ($1\ \text{cm}$ pour $0{,}15 \times 10^{-3}\ \text{kg}$). Les sept points sont alignés sur une droite passant par l'origine, qui va jusqu'au point $(3\ \text{A}\ ;\ 0{,}9 \times 10^{-3}\ \text{kg})$.

**2.2.** La courbe est une droite passant par l'origine : $m = kI$. Avec le point $(1\ \text{A}\ ;\ 0{,}3 \times 10^{-3}\ \text{kg})$ :

$$k = \dfrac{0{,}3 \times 10^{-3}}{1} = 3 \times 10^{-4}\ \text{kg/A}$$

$$\mathbf{m = 3 \times 10^{-4}\,I}$$

($m$ en kg, $I$ en A.)

**2.3.** D'après 1, $m = \dfrac{Bd}{g}I$, donc $k = \dfrac{Bd}{g}$ :

$$B = \dfrac{kg}{d} = \dfrac{3 \times 10^{-4} \times 10}{5 \times 10^{-2}} = \mathbf{6 \times 10^{-2}\ \text{T}}$$

**3.** Les rails montent vers $B$ et $B'$. Équilibre de la tige : $\vec{P_t} + \vec{R} + \vec{F} = \vec{0}$, avec $\vec{F}$ horizontale.

En projection sur la direction des rails : $m_tg\sin\alpha = IdB\cos\alpha$, donc

$$\tan\alpha = \dfrac{IdB}{m_tg} = \dfrac{15 \times 5 \times 10^{-2} \times 6 \times 10^{-2}}{15 \times 10^{-3} \times 10} = 0{,}3$$

$$\mathbf{\alpha \approx 16{,}7^\circ}$$
