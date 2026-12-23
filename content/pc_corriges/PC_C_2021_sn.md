## Exercice 1
@fig 1 p1 602,402,894,608 | Courbes (a) et (b) de la concentration en ions peroxodisulfate | 2.3. Identifier
@note Corrigé BacUp, non officiel. Conforme au corrigé scanné (corrigé avec barème par étape, qui semble être celui des correcteurs du bac) ; la vitesse de formation vaut $9{,}1 \times 10^{-5}$ mol/L/s sans arrondi intermédiaire (le corrigé écrit $9{,}2 \times 10^{-5}$). Lecture sur la figure : tangente à la courbe (b) à 75 s passant par (0 ; $8 \times 10^{-3}$) et (175 s ; 0), et $[S_2O_8^{2-}] = 6 \times 10^{-3}$ mol/L à 25 s sur la courbe (a).
@lire 2.4.. => 2.4.
@calc abs(Rational(8,1000)/175 - 4.57e-5) < 1e-7
@calc abs(2*Rational(8,1000)/175 - 9.14e-5) < 1e-7
@calc Eq(Rational(4,100) - 2*(Rational(1,100) - Rational(6,1000)), Rational(32,1000))
**1.1.** La **température** : la réaction est plus rapide quand la température augmente.

La **concentration des réactifs** : la réaction est plus rapide quand les concentrations augmentent.

**1.2.** La vitesse diminue car les concentrations des réactifs diminuent au cours du temps.

**2.1.**

$$2I^- \to I_2 + 2e^-$$

$$S_2O_8^{2-} + 2e^- \to 2SO_4^{2-}$$

$$S_2O_8^{2-} + 2I^- \to 2SO_4^{2-} + I_2$$

**2.2.** La vitesse de disparition de $S_2O_8^{2-}$ à $t = 75\ \text{s}$ est l'opposé du coefficient directeur de la tangente à la courbe (b). Cette tangente passe par les points $(0\ ;\ 8 \times 10^{-3}\ \text{mol/L})$ et $(175\ \text{s}\ ;\ 0)$.

$$v_d = -\dfrac{d[S_2O_8^{2-}]}{dt} = -\dfrac{0 - 8 \times 10^{-3}}{175 - 0}$$

$$\mathbf{v_d \approx 4{,}6 \times 10^{-5}\ \text{mol/L/s}}$$

D'après l'équation bilan :

$$v_f(SO_4^{2-}) = 2\,v_d(S_2O_8^{2-}) \approx \mathbf{9{,}1 \times 10^{-5}\ \text{mol/L/s}}$$

**2.3.** La courbe **(a) correspond à l'expérience 2** (30 °C), car la concentration y diminue plus vite : la température est plus élevée.

La courbe **(b) correspond à l'expérience 1** (20 °C).

**2.4.** L'eau glacée bloque la réaction : la composition de l'échantillon ne change plus pendant le dosage.

**2.5.** Sur la courbe (a), à $t = 25\ \text{s}$ : $[S_2O_8^{2-}] = 6 \times 10^{-3}\ \text{mol/L}$.

La concentration disparue est $10^{-2} - 6 \times 10^{-3} = 4 \times 10^{-3}\ \text{mol/L}$. D'après l'équation bilan :

- $[S_2O_8^{2-}] = \mathbf{6 \times 10^{-3}\ \text{mol/L}}$ ;
- $[I^-] = 4 \times 10^{-2} - 2 \times 4 \times 10^{-3} = \mathbf{3{,}2 \times 10^{-2}\ \text{mol/L}}$ ;
- $[SO_4^{2-}] = 2 \times 4 \times 10^{-3} = \mathbf{8 \times 10^{-3}\ \text{mol/L}}$ ;
- $[I_2] = \mathbf{4 \times 10^{-3}\ \text{mol/L}}$.

## Exercice 2
@note Corrigé BacUp, non officiel. Conforme au corrigé scanné ; valeurs tirées du tableau de l'énoncé.
@calc Eq(Rational(1,100)*10/Rational(1,100), 10)
@calc abs(-log(Rational(1,100)*5/25, 10).evalf() - 2.7) < 0.01
@calc abs(-log(Rational(1,100)*Rational(1,2)/Rational(41,2), 10).evalf() - 3.6) < 0.02
**1.** **Oui**, car les trois solutions ont la même concentration : la base la plus forte est celle dont le pH initial est le plus élevé.

$pH_A = 12 > pH_C = 11{,}3 > pH_B = 10{,}6$. La soude (A) est plus forte que la méthylamine (C), qui est plus forte que l'ammoniac (B).

**2.1.** L'équivalence acido-basique est atteinte quand l'acide et la base ont été mélangés dans les proportions stœchiométriques de l'équation de la réaction.

$$C_AV_{AE} = C_BV_B$$

$$V_{AE} = \dfrac{10^{-2} \times 10}{10^{-2}} = \mathbf{10\ \text{cm}^3}$$

pour chacune des trois solutions.

**2.2.** **Oui.** À l'équivalence : $pH_A = 7$, $pH_B = 5{,}75$ et $pH_C = 6{,}4$.

La soude est une base forte, car $pH_E = 7$. L'ammoniac et la méthylamine sont des bases faibles, car $pH_E < 7$. L'acide conjugué $NH_4^+$ est plus fort que $CH_3NH_3^+$ puisque $pH_B < pH_C$ : la méthylamine est donc une base plus forte que l'ammoniac.

**2.3.** Après l'équivalence, à volume égal versé, les trois pH sont **égaux** ($3{,}6$ à $10{,}5\ \text{cm}^3$ et $2{,}7$ à $15\ \text{cm}^3$).

Le pH est alors imposé par l'excès d'acide chlorhydrique, le même dans les trois cas :

$$pH = -\log\dfrac{C_A(V_A - V_{AE})}{V_A + V_B}$$

**2.4.** À la demi-équivalence ($V_A = 5\ \text{cm}^3$), $pH = pK_a$. D'après le tableau :

- $pK_a(NH_4^+/NH_3) = \mathbf{9{,}2}$ ;
- $pK_a(CH_3NH_3^+/CH_3NH_2) = \mathbf{10{,}6}$.

## Exercice 3
@fig 1 p1 785,955,875,1070 | Figure 1 : ressort vertical | 1. Calculer la raideur
@fig 2 p1 698,1095,888,1185 | Figure 2 : ressort horizontal | 2.1. Etablir
@fig 3 p2 612,76,897,237 | Figure 3 : énergies en fonction du temps | 4.1. Identifier
@note Corrigé BacUp, non officiel. Conforme au corrigé scanné. Le sens de $\vec{V}_0$ (vers $X'$) est lu sur la figure 2, comme dans le corrigé. Lectures sur la figure 3 : énergie maximale $8 \times 10^{-3}$ J, premier maximum de $C_1$ à $\pi/20$ s. À faire relire : la flèche de $\vec{V}_0$ est peu nette sur le scan.
@lire variat[?]s => variations
@calc Eq(Rational(1,10)*10/Rational(1,10), 10)
@calc Eq(Rational(4,10)/10, Rational(4,100))
@calc Eq(Rational(1,2)*10*Rational(4,100)**2, Rational(8,1000))
@calc Eq(2*Rational(8,1000)/Rational(4,10)**2, Rational(1,10))
**1.** Système : le solide $S$, à l'équilibre dans le référentiel terrestre. Forces : le poids $\vec{P}$ et la tension $\vec{T}$.

$$\vec{P} + \vec{T} = \vec{0}$$

En projetant sur la verticale : $K\Delta l = mg$.

$$K = \dfrac{mg}{\Delta l} = \dfrac{0{,}1 \times 10}{0{,}1} = \mathbf{10\ \text{N/m}}$$

**2.1.** Système : le solide $S$. Référentiel terrestre supposé galiléen. Forces : $\vec{P}$, la réaction $\vec{R}$ et la tension $\vec{T}$. D'après la deuxième loi de Newton :

$$\vec{P} + \vec{R} + \vec{T} = m\vec{a}$$

En projetant sur l'axe $X'X$ d'origine $O$ : $-Kx = m\ddot{x}$.

$$\ddot{x} + \dfrac{K}{m}x = 0$$

**2.2.** La solution est $x = x_m\cos(\omega t + \varphi)$ avec

$$\omega = \sqrt{\dfrac{K}{m}} = \sqrt{\dfrac{10}{0{,}1}} = 10\ \text{rad/s}$$

À $t = 0$ : $x = 0$ et, d'après la figure, la vitesse est dirigée vers $X'$, donc $\dot{x} = -V_0 < 0$.

$$x_m = \dfrac{V_0}{\omega} = \dfrac{0{,}4}{10} = 4 \times 10^{-2}\ \text{m}$$

$\cos\varphi = 0$ et $\sin\varphi > 0$, donc $\varphi = \dfrac{\pi}{2}$.

$$\mathbf{x = 4 \times 10^{-2}\cos\left(10t + \dfrac{\pi}{2}\right)}\quad (x \text{ en m, } t \text{ en s})$$

**3.** $E = E_C + E_{pe} + E_{pp}$ avec $E_{pp} = 0$.

$$E = \dfrac{1}{2}mV^2 + \dfrac{1}{2}Kx^2$$

Quand $x = \pm x_m$, la vitesse est nulle. L'énergie mécanique se conserve, donc :

$$E = \dfrac{1}{2}Kx_m^2$$

**4.1.** À $t = 0$, $x = 0$ donc $E_p = 0$ et $E_C$ est maximale. Par suite, **$C_1$ représente $E_p$** et **$C_2$ représente $E_C$**.

**4.2.** D'après la figure 3, $E_{max} = 8 \times 10^{-3}\ \text{J}$.

$$E_{Cmax} = \dfrac{1}{2}mV_0^2 \quad \text{donc} \quad m = \dfrac{2E_{Cmax}}{V_0^2} = \dfrac{2 \times 8 \times 10^{-3}}{0{,}4^2} = \mathbf{0{,}1\ \text{kg}}$$

$E_p$ atteint son premier maximum à $t = \dfrac{\pi}{20}\ \text{s} = \dfrac{T_0}{4}$, donc $T_0 = \dfrac{\pi}{5}\ \text{s}$, $\omega = 10\ \text{rad/s}$ et $x_m = \dfrac{V_0}{\omega} = 4 \times 10^{-2}\ \text{m}$.

$$K = \dfrac{2E_{pmax}}{x_m^2} = \dfrac{2 \times 8 \times 10^{-3}}{(4 \times 10^{-2})^2} = \mathbf{10\ \text{N/m}}$$

## Exercice 4
@fig 1 p2 765,278,866,380 | Figure 1 : circuit série avec la bobine | 2.1. Donner les expressions
@fig 2 p2 625,450,882,641 | Figure 2 : intensité en fonction du temps | 3. Exploitation de la courbe
@lire $\pi^2=10$ => $\pi^2 \approx 10$
@note Corrigé BacUp, non officiel. Conforme au corrigé scanné. Lectures sur la figure 2 : asymptote $I_0 = 5 \times 10^{-2}$ A et tangente à l'origine qui la coupe à $\tau = 0{,}1$ ms. La lettre r désigne le rayon à la question 1 puis la résistance de la bobine ensuite.
@calc abs(4*pi**2*1e-7*200**2*Rational(2,10)**2/Rational(53,100) - 1.2e-2).evalf() < 2e-4
@calc Eq(6/Rational(5,100) - 110, 10)
@calc Eq(Rational(1,10000)*120, Rational(12,1000))
**1.** Le champ magnétique créé à l'intérieur de la bobine est $B = \mu_0\dfrac{N}{l}i$. Le flux propre à travers les $N$ spires de surface $S = \pi r^2$ est :

$$\Phi = NBS = \mu_0\dfrac{N^2}{l}\pi r^2 i = Li$$

$$L = \dfrac{\mu_0 N^2\pi r^2}{l}$$

$$L = \dfrac{4\pi \times 10^{-7} \times 200^2 \times \pi \times 0{,}2^2}{0{,}53} \approx \mathbf{1{,}2 \times 10^{-2}\ \text{H}}$$

**2.1.** $u_R(t) = R\,i(t)$ et $u_B(t) = r\,i(t) + L\dfrac{di(t)}{dt}$.

**2.2.** Loi des mailles : $u_B + u_R = E$.

$$L\dfrac{di}{dt} + (R + r)i = E$$

$$\dfrac{di(t)}{dt} + \dfrac{\alpha}{L}i(t) = \dfrac{E}{L} \quad \text{avec} \quad \alpha = R + r$$

**2.3.** $i = I_0\left(1 - e^{-\frac{t}{\tau}}\right)$ donc $\dfrac{di}{dt} = \dfrac{I_0}{\tau}e^{-\frac{t}{\tau}}$. En remplaçant dans l'équation :

$$I_0e^{-\frac{t}{\tau}}\left(\dfrac{1}{\tau} - \dfrac{R + r}{L}\right) + \dfrac{R + r}{L}I_0 = \dfrac{E}{L}$$

Cette égalité est vraie à tout instant, donc $\dfrac{1}{\tau} - \dfrac{R + r}{L} = 0$ et $\dfrac{R + r}{L}I_0 = \dfrac{E}{L}$.

$$I_0 = \dfrac{E}{R + r} \quad \text{et} \quad \tau = \dfrac{L}{R + r}$$

**3.1.** L'établissement du courant **n'est pas instantané**, car l'intensité croît progressivement à partir de zéro : la bobine s'oppose à l'établissement du courant (auto-induction).

**3.2.** L'asymptote horizontale donne $\mathbf{I_0 = 5 \times 10^{-2}\ \text{A}}$. La tangente à l'origine coupe cette asymptote à $\mathbf{\tau = 10^{-4}\ \text{s}}$.

$$r = \dfrac{E}{I_0} - R = \dfrac{6}{5 \times 10^{-2}} - 110 = \mathbf{10\ \Omega}$$

$$L = \tau(R + r) = 10^{-4} \times 120 = \mathbf{1{,}2 \times 10^{-2}\ \text{H}}$$

## Exercice 5
@fig 1 p2 645,772,882,855 | Figure 1 : circuit et branchement de l'oscilloscope | Pour une fréquence
@fig 2 p2 575,866,862,1020 | Figure 2 : oscillogramme | 1. Déduire à partir
@note Corrigé BacUp, non officiel. Écart avec le corrigé scanné : il donne $C = 1{,}6 \times 10^{-6}$ F, $N_2 = 162{,}5$ Hz et $Q = 30{,}6$, mais sa propre formule donne $C = 1{,}44 \times 10^{-6}$ F, d'où $N_2 = 171$ Hz et $Q = 32$ ; de plus 162,5 Hz serait inférieur à $N_1$, ce qui contredit l'avance du courant à $N_1$. Lectures sur la figure 2 : période 6 cm, amplitudes 2 cm (courbe I) et 1 cm (courbe II), avance de la courbe II de 1 cm.
@calc Eq(1/Rational(6,1000), Rational(500,3))
@calc Eq(4*cos(pi/3)/Rational(1,10) - 10, 10)
@calc abs(1/((1000*pi/3)*(Rational(6,10)*1000*pi/3 + sqrt(40**2 - 20**2))) - 1.44e-6).evalf() < 1e-8
@calc abs(1/(2*pi*sqrt(Rational(6,10)*1.44e-6)) - 171.2).evalf() < 0.3
**1.1.** La période occupe 6 cm, donc $T = 6 \times 10^{-3}\ \text{s}$.

$$N_1 = \dfrac{1}{T} = \dfrac{1}{6 \times 10^{-3}} \approx \mathbf{167\ \text{Hz}}$$

**1.2.** $U_m = 2 \times 2 = \mathbf{4\ \text{V}}$ (courbe I) et $U_{BMm} = 1 \times 1 = \mathbf{1\ \text{V}}$ (courbe II).

**1.3.** Le décalage horaire entre les deux courbes est $\Delta t = 1\ \text{ms}$.

$$|\varphi| = \dfrac{2\pi\,\Delta t}{T} = \dfrac{2\pi \times 1}{6} = \dfrac{\pi}{3}\ \text{rad}$$

$u_{BM}$ est **en avance** sur $u$, donc $\mathbf{\varphi = +\dfrac{\pi}{3}\ \text{rad}}$.

**2.** $u_{BM} = R_1 i$, donc $i$ est en phase avec $u_{BM}$.

$$I_m = \dfrac{U_{BMm}}{R_1} = \dfrac{1}{10} = 0{,}1\ \text{A}$$

La fréquence est $N_1 = \dfrac{500}{3}\ \text{Hz}$ et la phase par rapport à $u$ est $\dfrac{\pi}{3}$.

$$\mathbf{i(t) = 0{,}1\sin\left(\dfrac{1000\pi}{3}t + \dfrac{\pi}{3}\right)}\quad (i \text{ en A, } t \text{ en s})$$

**3.** Impédance : $Z = \dfrac{U_m}{I_m} = \dfrac{4}{0{,}1} = 40\ \Omega$.

$\cos\varphi = \dfrac{R + R_1}{Z}$, donc $R = Z\cos\varphi - R_1 = 40 \times 0{,}5 - 10 = \mathbf{10\ \Omega}$.

Le courant est en avance sur la tension, donc $\dfrac{1}{C\omega} > L\omega$ avec $\omega = \dfrac{1000\pi}{3}\ \text{rad/s}$.

$$\dfrac{1}{C\omega} = L\omega + \sqrt{Z^2 - (R + R_1)^2} = 628{,}3 + \sqrt{40^2 - 20^2} \approx 663\ \Omega$$

$$\mathbf{C \approx 1{,}44 \times 10^{-6}\ \text{F}}$$

**4.1.** On a $U_{AMm} = U_{ABm} + U_{BMm}$ ($4 = 2 + 2$). Les tensions $u_{AB}$ et $u_{BM}$ sont donc en phase. Ainsi $u = u_{AB} + u_{BM}$ est en phase avec $u_{BM} = R_1 i$ : le circuit est **en résonance d'intensité**.

L'intensité efficace est :

$$I_0 = \dfrac{U_{BMm}}{R_1\sqrt{2}} = \dfrac{2}{10\sqrt{2}} \approx \mathbf{0{,}14\ \text{A}}$$

**4.2.** À la résonance, $LC\omega^2 = 1$.

$$N_2 = \dfrac{1}{2\pi\sqrt{LC}} = \dfrac{1}{2\pi\sqrt{0{,}6 \times 1{,}44 \times 10^{-6}}} \approx \mathbf{171\ \text{Hz}}$$

**4.3.** Coefficient de surtension :

$$Q = \dfrac{2\pi N_2 L}{R + R_1} = \dfrac{2\pi \times 171 \times 0{,}6}{20} \approx \mathbf{32}$$
