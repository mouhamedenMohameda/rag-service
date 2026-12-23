## Exercice 1
@fig 1 p1 562,236,808,388 | Concentration en diiode en fonction du temps | 1.1. Calculer la concentration initiale
@note Corrigé BacUp, non officiel. Conforme au corrigé scanné (corrigé avec barème par étape, qui semble être celui des correcteurs du bac) ; $[I_2]_{max} = 2 \times 10^{-2}\ \text{mol/L}$ lu sur le palier et tangente à l'origine passant par le point (10 min ; $2 \times 10^{-2}\ \text{mol/L}$), comme le corrigé ; $[I_2] \approx 1{,}3 \times 10^{-2}\ \text{mol/L}$ lu à $t = 10\ \text{min}$ ; dans la question 4, l'avancement maximal est pris en mol.
@calc Eq(Rational(1,10)*50/100, Rational(5,100))
@calc Eq(Rational(2,100)*100/50, Rational(4,100))
@calc Eq((Rational(2,100)-0)/(10-0), Rational(2,1000))
@calc Eq(2*Rational(13,1000)*10/Rational(2,100), 13)
**1.1.** $[I^-]_0 = \dfrac{C_2V_2}{V_1+V_2} = \dfrac{0{,}1 \times 50}{100}$, donc **$[I^-]_0 = 5 \times 10^{-2}\ \text{mol/L}$**.

**1.2.** D'après le palier de la courbe, $[I_2]_{max} = 2 \times 10^{-2}\ \text{mol/L}$. Or $\dfrac{[I^-]_0}{2} = 2{,}5 \times 10^{-2}\ \text{mol/L} > [I_2]_{max}$. Les ions $I^-$ sont donc en excès et, la réaction étant totale, **$S_2O_8^{2-}$ est le réactif limitant**.

D'après l'équation, $[S_2O_8^{2-}]_0 = [I_2]_{max}$, donc **$[S_2O_8^{2-}]_0 = 2 \times 10^{-2}\ \text{mol/L}$**.

$[S_2O_8^{2-}]_0 = \dfrac{C_1V_1}{V_1+V_2}$, donc $C_1 = \dfrac{2 \times 10^{-2} \times 100}{50}$, soit **$C_1 = 4 \times 10^{-2}\ \text{mol/L}$**.

**1.3.** Les concentrations sont en mol/L et $y$ est l'avancement volumique.

| État de la réaction | Avancement volumique | $[I^-]$ | $[S_2O_8^{2-}]$ | $[I_2]$ | $[SO_4^{2-}]$ |
|---|---|---|---|---|---|
| État initial | $0$ | $5 \times 10^{-2}$ | $2 \times 10^{-2}$ | $0$ | $0$ |
| État en cours | $y$ | $5 \times 10^{-2} - 2y$ | $2 \times 10^{-2} - y$ | $y$ | $2y$ |
| État final | $y_f = 2 \times 10^{-2}$ | $10^{-2}$ | $0$ | $2 \times 10^{-2}$ | $4 \times 10^{-2}$ |

**2.** La vitesse volumique est $v(t) = \dfrac{dy}{dt}$. D'après le tableau, $[I^-] = [I^-]_0 - 2y$, donc $\dfrac{d[I^-]}{dt} = -2\dfrac{dy}{dt}$. D'où **$v(t) = -\dfrac{d[I^-]}{2dt}$**.

Comme $y = [I_2]$, la vitesse initiale est le coefficient directeur de la tangente à la courbe à $t = 0$, qui passe par les points (0 ; 0) et (10 min ; $2 \times 10^{-2}\ \text{mol/L}$) :

$$v(0) = \dfrac{2 \times 10^{-2} - 0}{10 - 0}$$

**$v(0) = 2 \times 10^{-3}\ \text{mol}\cdot\text{L}^{-1}\cdot\text{min}^{-1}$**.

**3.1.** $$I_2 + 2S_2O_3^{2-} \rightarrow 2I^- + S_4O_6^{2-}$$

**3.2.** À l'équivalence : $\dfrac{n(I_2)}{1} = \dfrac{n(S_2O_3^{2-})}{2}$, soit $2[I_2]V_0 = CV$, donc $V = \dfrac{2[I_2]V_0}{C}$.

D'après la courbe, à $t = 10\ \text{min}$, $[I_2] \approx 1{,}3 \times 10^{-2}\ \text{mol/L}$ :

$$V = \dfrac{2 \times 1{,}3 \times 10^{-2} \times 10}{0{,}02}$$

**$V \approx 13\ \text{mL}$**.

**4.** L'avancement maximal **reste le même**, car l'ajout d'eau ne change pas les quantités de matière des réactifs.

Le temps de demi-réaction **augmente**, car la dilution diminue les concentrations des réactifs, donc la vitesse de la réaction.

## Exercice 2
@note Corrigé BacUp, non officiel. Conforme au corrigé scanné (corrigé avec barème par étape, qui semble être celui des correcteurs du bac) pour les questions 1 et 3. À faire relire : la donnée « 30 mL » de la question 2 est fausse : il faut lire 300 mL ($C = 0{,}5\ \text{mol/L}$), sinon on ne peut pas prélever 40 mL et le mélange de 2.3 n'est pas une solution tampon ; le corrigé scanné ne traite pas la question 2 et accorde deux points à tous les élèves.
@calc Eq(Rational(2,100)*10/20, Rational(1,100))
@calc abs(10**Rational(-26,10)/Rational(1,2) - Rational(5,1000)) < Rational(1,10000)
@calc abs(-log((10**Rational(-26,10))**2/(Rational(1,2)-10**Rational(-26,10)), 10) - Rational(49,10)) < Rational(1,100)
@calc Eq((Rational(5,100)+Rational(7,100))**2/((Rational(1,10)-Rational(7,100))*(Rational(1,10)+Rational(189,100)-Rational(7,100))), Rational(1,4))
**1.1.** À l'équivalence : $C_aV_a = C_bV_{bE}$, donc $C_a = \dfrac{0{,}02 \times 10}{20}$, soit **$C_a = 10^{-2}\ \text{mol/L}$**.

**1.2.** $C_a = \dfrac{m}{MV}$, donc $M = \dfrac{m}{C_aV} = \dfrac{0{,}6}{10^{-2} \times 1}$, soit **$M = 60\ \text{g/mol}$**.

Un acide $C_nH_{2n}O_2$ a pour masse molaire $M = 14n + 32 = 60$, donc $n = 2$. La formule semi-développée est **$CH_3-COOH$** (acide éthanoïque).

**2.1.** La valeur « 30 mL » de l'énoncé est une erreur d'impression : on prend 300 mL.

$C = \dfrac{m}{MV} = \dfrac{11{,}1}{74 \times 0{,}3} = 0{,}5\ \text{mol/L}$ et $[H_3O^+] = 10^{-2{,}6} \approx 2{,}5 \times 10^{-3}\ \text{mol/L}$.

$\alpha = \dfrac{[H_3O^+]}{C} = \dfrac{2{,}5 \times 10^{-3}}{0{,}5}$, soit **$\alpha \approx 5 \times 10^{-3} = 0{,}5\ \%$**. L'acide est faiblement ionisé : **c'est un acide faible**.

**2.2.** $[C_2H_5COO^-] \approx [H_3O^+]$ et $[C_2H_5COOH] = C - [H_3O^+]$.

$$K_a = \dfrac{[H_3O^+]^2}{C - [H_3O^+]} = \dfrac{(2{,}5 \times 10^{-3})^2}{0{,}5 - 2{,}5 \times 10^{-3}} \approx 1{,}27 \times 10^{-5}$$

**$pK_a = -\log K_a \approx 4{,}9$**.

**2.3.** $n_a = 0{,}5 \times 0{,}04 = 2 \times 10^{-2}\ \text{mol}$ et $n_b = 0{,}4 \times 0{,}025 = 10^{-2}\ \text{mol}$.

$n_b = \dfrac{n_a}{2}$ : c'est la demi-équivalence. Le mélange est une **solution tampon**, de **$pH = pK_a \approx 4{,}9$**.

**3.1.**

$$C_2H_5-COO-C_2H_5 + H_2O \rightleftharpoons C_2H_5-COOH + C_2H_5-OH$$

**3.2.** $n_E(0) = \dfrac{15{,}3}{102} = 0{,}15\ \text{mol}$ ; $n_{eau}(0) = \dfrac{2{,}7}{18} = 0{,}15\ \text{mol}$ ; à l'équilibre, $n_{ac} = \dfrac{3{,}7}{74} = 0{,}05\ \text{mol}$.

Composition à l'équilibre :

- **ester : 0,1 mol** ;
- **eau : 0,1 mol** ;
- **acide : 0,05 mol** ;
- **alcool : 0,05 mol**.

$K = \dfrac{n_{ac} \times n_{al}}{n_E \times n_{eau}} = \dfrac{0{,}05 \times 0{,}05}{0{,}1 \times 0{,}1}$, soit **$K = 0{,}25$**.

**3.3.** Pour passer de 0,05 mol à 0,12 mol d'acide, il se forme encore 0,07 mol. Au nouvel équilibre : $n_E = 0{,}03\ \text{mol}$ ; $n_{eau} = 0{,}1 + x - 0{,}07 = 0{,}03 + x$ ; $n_{ac} = n_{al} = 0{,}12\ \text{mol}$.

$K$ ne change pas : $\dfrac{0{,}12^2}{0{,}03 \times (0{,}03 + x)} = 0{,}25$, donc **$x = 1{,}89\ \text{mol}$**.

## Exercice 3
@lire [?] étudie le mouvement => On étudie le mouvement
@lire [?]- Dans une première expérience => 1. Dans une première expérience
@lire sans vitesse [?]tiale => sans vitesse initiale
@lire et sont [?]célérés => et sont accélérés
@lire [?]ntrer que la valeur => Montrer que la valeur
@lire [?] donne : $e => On donne : $e
@lire [?]- Dans une deuxième expérience => 2. Dans une deuxième expérience
@lire ayant [?]valeur => ayant la valeur
@lire [?]amp magnétique uniforme => champ magnétique uniforme
@lire [?]- Déterminer le sens du champ => 2.1. Déterminer le sens du champ
@lire sortent de ce [?]amp => sortent de ce champ
@lire [?]- Montrer que le mouvement => 2.2. Montrer que le mouvement
@lire [?]nner l'expression => donner l'expression
@lire [?]- Représenter sur le schéma => 2.3. Représenter sur le schéma
@lire [?]- Préciser les caractéristiques => 2.4. Préciser les caractéristiques
@lire [?]- Dans une troisième expérience => 3. Dans une troisième expérience
@lire de valeur [?] dans => de valeur $V_0$ dans
@lire d'un [?]ndensateur => d'un condensateur
@lire [?]it l' la longueur => Soit l' la longueur
@lire [?]- La vitesse => 3.1. La vitesse
@lire [?]ec Ox => avec Ox
@lire [?]ssent par => passent par
@lire [?]- Etablir => 3.2. Etablir
@lire les [?]matures C et D => les armatures C et D
@lire [?]- Calculer alors => 3.3. Calculer alors
@lire [?]- Déterminer la distance => 3.4. Déterminer la distance
@lire [?]trajectoire => la trajectoire
@lire des [?]matures => des armatures
@fig 1 p2 672,88,752,160 | Plaques accélératrices P et P' | 1. Dans une première expérience
@fig 2 p2 676,227,785,341 | Zone où règne le champ magnétique | 2. Dans une deuxième expérience
@fig 3 p2 638,377,805,542 | Condensateur plan à armatures C et D | 3. Dans une troisième expérience
@note Corrigé BacUp, non officiel. Conforme au corrigé scanné (corrigé avec barème par étape, qui semble être celui des correcteurs du bac), sauf 3.4 où l'on trouve $d \approx 4{,}3\ \text{cm}$ (le corrigé de la série D écrit 4,25 cm à partir de valeurs arrondies) ; les mots et les numéros coupés au bord du scan sont rétablis d'après le sujet de la série C et la copie nette du sujet D jointe au corrigé.
@calc abs(sqrt(2*Rational(16,10)*10**(-19)*Rational(12525,10)/(6*Rational(167,100)*10**(-27))) - 200000) < 100
@calc abs(6*Rational(167,100)*10**(-27)*200000/(Rational(16,10)*10**(-19)*Rational(25,100)) - Rational(501,10000)) < Rational(1,10000)
@calc abs(sqrt(Rational(16,10)*10**(-19)*25000*Rational(2,10)/(6*Rational(167,100)*10**(-27)*Rational(1,2))) - 399600) < 500
@calc abs(2*(20*tan(pi/12)/4 + Rational(8,10)) - Rational(428,100)) < Rational(1,100)
**1.** Le théorème de l'énergie cinétique entre $O_1$ et $O_2$ donne $\dfrac{1}{2}mV_0^2 - 0 = eU_0$, avec $m = 6m_p$.

$$V_0 = \sqrt{\dfrac{2eU_0}{6m_p}} = \sqrt{\dfrac{2 \times 1{,}6 \times 10^{-19} \times 1252{,}5}{6 \times 1{,}67 \times 10^{-27}}}$$

**$V_0 = 2 \times 10^{5}\ \text{m/s}$**.

**2.1.** La force de Lorentz $\vec{F} = q\vec{V}_0 \wedge \vec{B}$ doit être dirigée vers le bas en $O$. D'après la règle de la main droite, **$\vec{B}$ est perpendiculaire au plan de la figure et sortant**.

**2.2.** Système : l'ion. Référentiel terrestre supposé galiléen. La seule force est la force de Lorentz, le poids étant négligeable. D'après la deuxième loi de Newton : $\vec{F} = m\vec{a}$.

Sur la tangente : $m a_t = 0$, donc $a_t = \dfrac{dV}{dt} = 0$ et $V = V_0$ : **le mouvement est uniforme**.

Sur la normale : $eV_0B = m\dfrac{V_0^2}{r}$, donc **$r = \dfrac{mV_0}{eB} = \dfrac{6m_pV_0}{eB}$**.

$$r = \dfrac{6 \times 1{,}67 \times 10^{-27} \times 2 \times 10^{5}}{1{,}6 \times 10^{-19} \times 2{,}5 \times 10^{-1}}$$

**$r \approx 5 \times 10^{-2}\ \text{m} = 5\ \text{cm}$**.

**2.3.** Schéma : la trajectoire est un arc de cercle de $O$ à $S$, courbé vers le bas, dont le centre est sur la verticale de $O$, en dessous. La déviation $\alpha$ est l'angle entre l'horizontale et la tangente à la trajectoire en $S$.

$\sin\alpha = \dfrac{l}{r} = \dfrac{1}{5} = 0{,}2$, donc **$\alpha \approx 11{,}5°$**.

**2.4.** Le vecteur vitesse $\vec{V}_S$ a les caractéristiques suivantes :

- point d'application : $S$ ;
- direction : la tangente à la trajectoire en $S$, qui fait l'angle $\alpha \approx 11{,}5°$ avec l'horizontale ;
- sens : celui du mouvement, vers la droite et vers le bas ;
- valeur : **$V_S = V_0 = 2 \times 10^{5}\ \text{m/s}$**, car le mouvement est uniforme.

**3.1.** Les ions partent vers le bas et doivent repasser par l'axe $Ox$ en $S$. La force électrique $\vec{F}$ est donc **verticale, dirigée vers le haut** (de $D$ vers $C$).

**3.2.** Système : l'ion. Référentiel terrestre supposé galiléen. La seule force est $\vec{F} = e\vec{E}$, le poids étant négligeable. D'après la deuxième loi de Newton : $\vec{a} = \dfrac{e\vec{E}}{m}$, avec $m = 6m_p$.

Conditions initiales : $x_0 = 0$, $y_0 = 0$, $V_{0x} = V_0\cos\alpha$, $V_{0y} = -V_0\sin\alpha$.

Équations horaires : $x = (V_0\cos\alpha)\,t$ et $y = \dfrac{eE}{2m}t^2 - (V_0\sin\alpha)\,t$.

On remplace $t = \dfrac{x}{V_0\cos\alpha}$ :

$$y = \dfrac{eE}{12m_pV_0^2\cos^2\alpha}x^2 - x\tan\alpha$$

**3.3.** Au point $S$ : $x = l'$ et $y = 0$. On obtient $\dfrac{eEl'}{12m_pV_0^2\cos^2\alpha} = \tan\alpha$, donc $V_0 = \sqrt{\dfrac{eEl'}{6m_p\sin 2\alpha}}$.

$$V_0 = \sqrt{\dfrac{1{,}6 \times 10^{-19} \times 2{,}5 \times 10^{4} \times 0{,}2}{6 \times 1{,}67 \times 10^{-27} \times \sin 30°}}$$

**$V_0 \approx 4 \times 10^{5}\ \text{m/s}$**.

**3.4.** Au point le plus bas, $\dfrac{dy}{dx} = 0$. Par symétrie de la parabole, $x = \dfrac{l'}{2} = 10\ \text{cm}$. Alors $y_{min} = -\dfrac{l'\tan\alpha}{4} = -\dfrac{20 \times \tan 15°}{4} \approx -1{,}34\ \text{cm}$.

$O$ est équidistant des armatures, donc $\dfrac{d}{2} = |y_{min}| + 0{,}8 = 2{,}14\ \text{cm}$, soit **$d \approx 4{,}3\ \text{cm}$**.
