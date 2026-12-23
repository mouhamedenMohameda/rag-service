## Exercice 1
@fig 1 p1 569,388,866,600 | Avancement en fonction du temps | 1.1. L'ion
@note Corrigé BacUp, non officiel. Conforme au corrigé scanné (page manuscrite marquée « Bac C sujets ») pour les quantités de matière et les vitesses lues sur les tangentes tracées ; écart en 3 : la courbe $C_1$ coupe $x = 0{,}5$ mmol vers $t \approx 7$ min (valeur retenue aussi par le corrigé scanné de la série D), le corrigé scanné lit 7,5 min.
@calc Eq(Rational(1,10)*90/1000, Rational(9,1000))
@calc abs((1-0.6)*1e-3/30 - 1.33e-5) < 1e-7
@calc abs((0.5-0.05)*1e-3/50 - 9e-6) < 1e-8
**1.1.** $H_3O^+$ est un **réactif** car il figure parmi les réactifs de l'équation bilan et il est consommé.

**1.2.** $n(H_2O_2) = C_2 V_2$ et $n(I^-) = C_1 V_1$.

Expérience 1 : $n(H_2O_2) = 0{,}1 \times 10 \times 10^{-3} = \mathbf{10^{-3}\ \text{mol}}$ et $n(I^-) = 0{,}1 \times 90 \times 10^{-3} = \mathbf{9 \times 10^{-3}\ \text{mol}}$.

Expérience 2 : $n(H_2O_2) = \mathbf{10^{-3}\ \text{mol}}$ et $n(I^-) = 0{,}1 \times 50 \times 10^{-3} = \mathbf{5 \times 10^{-3}\ \text{mol}}$.

Dans les deux mélanges, $n(H_2O_2) < \dfrac{n(I^-)}{2}$ : le réactif limitant est **$H_2O_2$**.

**2.1.** La vitesse instantanée $v = \dfrac{dx}{dt}$ est le coefficient directeur de la tangente à la courbe à $t = 20$ min.

Courbe $C_1$, tangente passant par $(0\ ;\ 0{,}6\ \text{mmol})$ et $(30\ \text{min}\ ;\ 1\ \text{mmol})$ :

$$v_1 = \frac{(1 - 0{,}6) \times 10^{-3}}{30 - 0} \approx \mathbf{1{,}33 \times 10^{-5}\ \text{mol/min}}$$

Courbe $C_2$, tangente passant par $(0\ ;\ 0{,}05\ \text{mmol})$ et $(50\ \text{min}\ ;\ 0{,}5\ \text{mmol})$ :

$$v_2 = \frac{(0{,}5 - 0{,}05) \times 10^{-3}}{50 - 0} = \mathbf{9 \times 10^{-6}\ \text{mol/min}}$$

**2.2.** D'après l'équation bilan, $v(I^-) = 2v$.

Courbe $C_1$ : $v_1(I^-) = \mathbf{2{,}67 \times 10^{-5}\ \text{mol/min}}$. Courbe $C_2$ : $v_2(I^-) = \mathbf{1{,}8 \times 10^{-5}\ \text{mol/min}}$.

**2.3.** Le facteur cinétique est la **concentration initiale des ions iodure**. Le volume total est de 100 mL dans les deux cas : $[I^-]_0 = 9 \times 10^{-2}$ mol/L dans l'expérience 1 et $5 \times 10^{-2}$ mol/L dans l'expérience 2.

La réaction la plus rapide est celle de l'expérience 1 : **$C_1$ correspond à l'expérience 1 et $C_2$ à l'expérience 2**.

**3.** À $t_{1/2}$, $x = \dfrac{x_f}{2} = \dfrac{1}{2} = 0{,}5$ mmol. Sur la courbe $C_1$, on lit $\mathbf{t_{1/2} \approx 7\ \text{min}}$.

## Exercice 2
@note Corrigé BacUp, non officiel. Conforme au corrigé scanné (page manuscrite marquée « Bac C sujets »).
@calc Eq(Rational(1,10)*Rational(76,10)/10, Rational(76,1000))
@calc abs(0.076*46 - 3.5) < 0.01
@calc Eq(Rational(1,10)*Rational(1,4)*68, Rational(17,10))
**1.** $HCOOH + OH^- \to HCOO^- + H_2O$

**2.1.** Le domaine de virage doit se situer en **milieu basique**, car on dose un acide faible par une base forte.

**2.2.** À l'équivalence, $C_a V_a = C_b V_{bE}$ :

$$C_a = \frac{C_b V_{bE}}{V_a} = \frac{0{,}1 \times 7{,}6}{10} = \mathbf{0{,}076\ \text{mol/L}}$$

**2.3.** $m = C_a V M$ avec $M(HCOOH) = 46$ g/mol :

$$m = 0{,}076 \times 1 \times 46 \approx \mathbf{3{,}5\ \text{g}}$$

**2.4.** $pH = pK_a + \log\dfrac{[HCOO^-]}{[HCOOH]}$. Comme $pH = pK_a = 3{,}8$, on a $[HCOO^-] = [HCOOH]$.

Donc $n(HCOONa) = n(HCOOH) = 0{,}1 \times 0{,}25 = 0{,}025$ mol. Avec $M(HCOONa) = 68$ g/mol :

$$m = 0{,}025 \times 68 = \mathbf{1{,}7\ \text{g}}$$

C'est une **solution tampon** : son pH varie très peu lors d'un ajout modéré d'acide ou de base, ou lors d'une dilution modérée.

## Exercice 3
@note Corrigé BacUp, non officiel. Conforme au corrigé scanné (page manuscrite marquée « Bac C sujets »).
@calc abs(sqrt(6.67e-11*6e24/6.8e6) - 7.67e3) < 5
@calc abs(2*pi*6.8e6/sqrt(6.67e-11*6e24/6.8e6) - 5570) < 2
**1.1.** Système : le satellite. Référentiel géocentrique supposé galiléen. Force : l'attraction de la terre $\vec{F}$, dirigée vers le centre de la terre.

D'après la deuxième loi de Newton, $\vec{F} = m\vec{a}$. La projection sur la tangente donne $a_t = \dfrac{dV}{dt} = 0$, donc $V$ est constante. La trajectoire est un cercle : le mouvement est **circulaire uniforme**.

**1.2.** Projection sur la normale : $\dfrac{GmM}{r_0^2} = m\dfrac{V_0^2}{r_0}$ avec $r_0 = R + h_0$, d'où

$$V_0 = \sqrt{\frac{GM}{R + h_0}} = \sqrt{\frac{6{,}67 \times 10^{-11} \times 6 \times 10^{24}}{6{,}8 \times 10^{6}}} \approx \mathbf{7{,}67 \times 10^{3}\ \text{m/s}}$$

**1.3.** La période est la durée d'un tour :

$$T_0 = \frac{2\pi (R + h_0)}{V_0} = \frac{2\pi \times 6{,}8 \times 10^{6}}{7{,}67 \times 10^{3}} \approx \mathbf{5{,}57 \times 10^{3}\ \text{s}}$$

**2.1.** $E_{m0} = E_{C0} + E_{P0} = \dfrac{1}{2}mV_0^2 - \dfrac{GmM}{r_0}$ avec $V_0^2 = \dfrac{GM}{r_0}$, d'où

$$\mathbf{E_{m0} = -\frac{GmM}{2r_0}}$$

**2.2.** $E_{P0} = -\dfrac{GmM}{r_0}$, donc $\mathbf{E_{m0} = \dfrac{E_{P0}}{2}}$.

$E_{C0} = E_{m0} - E_{P0}$, donc $\mathbf{E_{C0} = -\dfrac{E_{P0}}{2}}$.

**2.3.** $W = E_m - E_{m0} = -\dfrac{GmM}{2r} + \dfrac{GmM}{2r_0}$, soit

$$\mathbf{W = \frac{GmM}{2}\left(\frac{1}{r_0} - \frac{1}{r}\right)}$$

## Exercice 4
@fig 1 p2 686,362,866,420 | Pendule élastique horizontal | 1. Trouver
@fig 2 p2 579,612,835,746 | Énergies mécanique et potentielle en fonction de l'abscisse | 3.1. En se basant
@note Corrigé BacUp, non officiel. Conforme au corrigé scanné (page manuscrite marquée « Bac C sujets ») ; valeurs lues sur la figure : $x_m = 3$ cm et $E_m = 4{,}5$ mJ. Écart : $\varphi \approx 0{,}73$ rad, le corrigé scanné écrit 0,75 rad à cause de l'arrondi de $x_0$. Le sujet donne $x_0$ comme une distance, on prend $x_0$ positive.
@calc Eq(2*Rational(45,10000)/Rational(9,10000), 10)
@calc abs(sqrt(2*(4.5e-3 - 0.5*0.1*0.2**2)/10) - 2.24e-2) < 1e-4
@calc abs(acos(sqrt(5e-4)/0.03) - 0.73) < 0.005
**1.** Système : le solide S, dans un repère terrestre galiléen. Forces : le poids $\vec{P}$, la réaction $\vec{R}$ du support et la tension $\vec{T}$ du ressort.

D'après la deuxième loi de Newton, $\vec{P} + \vec{R} + \vec{T} = m\vec{a}$. La projection sur $Ox$ donne $-Kx = m\ddot{x}$, d'où

$$\mathbf{\ddot{x} + \frac{K}{m}x = 0}$$

**2.1.** L'énergie potentielle de pesanteur est nulle, donc

$$\mathbf{E_m = \frac{1}{2}mV^2 + \frac{1}{2}Kx^2}$$

**2.2.** $\dfrac{dE_m}{dt} = mV\ddot{x} + KxV = V(m\ddot{x} + Kx) = 0$ d'après l'équation différentielle : **$E_m$ est constante**. Elle est égale à sa valeur à $t = 0$ :

$$\mathbf{E_m = \frac{1}{2}mV_0^2 + \frac{1}{2}Kx_0^2}$$

**3.1.** La courbe $E_P$ rejoint la droite $E_m$ aux abscisses extrêmes : $\mathbf{x_m = 3\ \text{cm}}$.

$E_m = \dfrac{1}{2}Kx_m^2$ avec $E_m = 4{,}5$ mJ :

$$K = \frac{2E_m}{x_m^2} = \frac{2 \times 4{,}5 \times 10^{-3}}{(3 \times 10^{-2})^2} = \mathbf{10\ \text{N/m}}$$

De $E_m = \dfrac{1}{2}mV_0^2 + \dfrac{1}{2}Kx_0^2$ on tire

$$x_0 = \sqrt{\frac{2E_m - mV_0^2}{K}} = \sqrt{\frac{9 \times 10^{-3} - 0{,}1 \times 0{,}2^2}{10}} \approx \mathbf{2{,}24 \times 10^{-2}\ \text{m}}$$

**3.2.** $x = x_m \cos(\omega t + \varphi)$ avec $\omega = \sqrt{\dfrac{K}{m}} = \sqrt{\dfrac{10}{0{,}1}} = 10$ rad/s.

À $t = 0$ : $\cos\varphi = \dfrac{x_0}{x_m} \approx 0{,}745$. La vitesse initiale est négative, donc $\sin\varphi > 0$ et $\varphi \approx 0{,}73$ rad.

$$\mathbf{x = 3 \times 10^{-2}\cos(10t + 0{,}73)\ \text{(m)}}$$

**3.3.** $E_C = E_m - E_P$, donc

$$\mathbf{E_C = \frac{1}{2}K\left(x_m^2 - x^2\right)}$$

## Exercice 5
@fig 1 p2 656,868,865,943 | Barre MN sur les rails | 1. Expliquer
@note Corrigé BacUp, non officiel. Conforme au corrigé scanné (page manuscrite marquée « Bac C sujets »).
@calc Eq(Rational(1,2)*Rational(2,10)*2/2, Rational(1,10))
@calc Eq(Rational(1,2)*Rational(2,10)*6/2, Rational(3,10))
**1.** Le déplacement de la barre fait varier la surface du circuit, donc le **flux magnétique** qui le traverse : il apparaît une f.e.m induite et, le circuit étant fermé, un courant induit.

**2.** D'après la loi de Lenz, le courant induit s'oppose au déplacement de la barre par la force de Laplace : il circule dans la barre **de M vers N**.

**3.1.** Avec l'orientation choisie, la normale $\vec{n}$ est dirigée vers le bas, en sens contraire de $\vec{B}$. En notant $x$ la distance parcourue par la barre à partir de sa position initiale et $S_0$ la surface initiale :

$$\Phi = \vec{B} \cdot S\vec{n} = \mathbf{-Bl\,x - BS_0}$$

**3.2.** $e = -\dfrac{d\Phi}{dt} = Bl\dfrac{dx}{dt}$, d'où $\mathbf{e = Blv}$.

**3.3.** $i = \dfrac{e}{R} = \dfrac{Blv}{R}$.

Phase accélérée, $0 \le t \le 3$ s : $v = at = 2t$, donc $i = \dfrac{0{,}5 \times 0{,}2 \times 2t}{2}$, soit $\mathbf{i = 0{,}1\,t}$ (en A).

Phase uniforme, $t \ge 3$ s : $v = 2 \times 3 = 6$ m/s, donc l'intensité est constante et vaut $\dfrac{0{,}5 \times 0{,}2 \times 6}{2} = \mathbf{0{,}3\ \text{A}}$.

**3.4.** De $0$ à $3$ s, on trace le segment qui joint l'origine au point $(3\ \text{s}\ ;\ 0{,}3\ \text{A})$. De $3$ à $5$ s, on trace le segment horizontal d'ordonnée 0,3 A. À l'échelle demandée, le point $(3\ \text{s}\ ;\ 0{,}3\ \text{A})$ est à 3 cm en abscisse et 6 cm en ordonnée.
