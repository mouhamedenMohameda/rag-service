## Exercice 1
@fig 1 p1 606,452,850,699 | Concentration en diiode à deux températures | 2.1. Définir
@note Corrigé BacUp, non officiel. Conforme au corrigé scanné (auteur : Abderrahmane Mohamed Ahmed), sauf pour l'ion formé au 1.2 : il écrit S2O6 2-, la bonne formule est S4O6 2- comme dans le sujet. Tangentes à l'origine lues sur la figure : (150 min ; 5 × 10⁻² mol/L) à 380 °C et (300 min ; 5 × 10⁻² mol/L) à 280 °C. La température basse est peu lisible sur ce scan, elle est lue 280 °C sur le sujet de la série C.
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
@note Corrigé BacUp, non officiel. Conforme au corrigé scanné (auteur : Abderrahmane Mohamed Ahmed), sauf dans le tableau d'avancement : il met 10⁻⁸ comme quantité initiale d'ions H3O+, la valeur retenue ici est 0 (ions de l'eau négligés).
@calc abs(10**(-2.49)/0.06 - 0.054) < 0.001
@calc Eq(Rational(5,100)*6/5, Rational(6,100))
@calc Eq(Rational(6,100)*Rational(5,1000), 2*Rational(5,100)*Rational(3,1000))
**1.1.** Un acide fort est un acide qui réagit totalement avec l'eau. Un acide faible est un acide qui réagit partiellement avec l'eau.

$-\log C_A = -\log(6 \times 10^{-2}) \approx 1{,}22$. Comme $pH = 2{,}49 > -\log C_A$, l'acide méthanoïque est un **acide faible**.

**1.2.**

$$HCOOH + H_2O \rightleftharpoons HCOO^- + H_3O^+$$

**1.3.** Quantité initiale d'acide : $n_A = C_AV = 6 \times 10^{-2} \times 0{,}1 = 6 \times 10^{-3}\ \text{mol}$.

| État | Avancement (mol) | $HCOOH$ | $H_2O$ | $HCOO^-$ | $H_3O^+$ |
|---|---|---|---|---|---|
| initial | $0$ | $6 \times 10^{-3}$ | excès | $0$ | $0$ |
| intermédiaire | $x$ | $6 \times 10^{-3} - x$ | excès | $x$ | $x$ |
| final | $x_f$ | $6 \times 10^{-3} - x_f$ | excès | $x_f$ | $x_f$ |

$x_f = [H_3O^+]V$ et $x_{max} = C_AV$, d'où :

$$\tau = \dfrac{x_f}{x_{max}} = \dfrac{[H_3O^+]}{C_A} = \dfrac{10^{-2{,}49}}{6 \times 10^{-2}} \approx \mathbf{0{,}054 = 5{,}4\ \%}$$

$\tau < 1$ : la réaction est limitée (non totale), ce qui confirme que l'acide est faible.

**2.1.**

$$HCOOH + OH^- \to HCOO^- + H_2O$$

**2.2.** À l'équivalence, $C_AV_A = C_BV_{BE}$ :

$$C_A = \dfrac{C_BV_{BE}}{V_A} = \dfrac{0{,}05 \times 6}{5} = \mathbf{6 \times 10^{-2}\ \text{mol/L}}$$

**2.3.** L'indicateur adéquat est le **bleu de thymol**, car le pH à l'équivalence, $8{,}7$, appartient à sa zone de virage $8 - 9{,}6$.

**2.4.** $3\ \text{mL} = \dfrac{V_{BE}}{2}$ : c'est la demi-équivalence. Le pH du mélange correspond au **$pKa$** du couple $HCOOH/HCOO^-$.

## Exercice 4
@fig 1 p2 712,785,858,898 | Figure 3 : accélération et déviation électrique | 2.1. Etablir
@fig 2 p2 735,993,862,1106 | Figure 4 : zone carrée du champ magnétique | 3.1. Déterminer
@note Corrigé BacUp, non officiel. Conforme au corrigé scanné (auteur : Abderrahmane Mohamed Ahmed) sauf au 3.2 : il écrit α' = 20°, alors que sin α' = 0,2 donne α' = 11,5°. Le sens de la déviation est lu sur les figures 3 et 4.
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
