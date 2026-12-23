## Exercice 1
@fig 1 p1 604,408,878,596 | Alcool formé en fonction du temps | Montrer, en exploitant
@note Corrigé BacUp, non officiel. Conforme au corrigé scanné (auteur : El Mokhtar Abdellahi Mahmatt, professeur). Paliers écrits sur la figure : $20 \times 10^{-2}$ mol et $13{,}72 \times 10^{-2}$ mol. Les graduations du temps sont irrégulières sur la figure (10, 20, 40, 60) ; aucune valeur de temps n'est utilisée.
@calc Eq(Rational(2,10)**2/Rational(4,10)**2, Rational(1,4))
@calc abs(Rational(1372,10000)**2/((Rational(3,10)-Rational(1372,10000))*(Rational(6,10)-Rational(1372,10000))) - Rational(1,4)) < Rational(1,1000)
@calc Rational(2*3,2*4) > Rational(1,4)
**1.**

$$HCOO-CH_2-CH_3 + H_2O \rightleftharpoons HCOOH + CH_3-CH_2-OH$$

Méthanoate d'éthyle et eau donnent acide méthanoïque et éthanol.

**2.** Les réactions sont **lentes**, car la quantité d'alcool augmente progressivement avant d'atteindre un palier.

Elles sont **limitées**, car au palier la quantité d'alcool reste inférieure aux quantités initiales : $0{,}2 < 0{,}6$ mol dans (A) et $0{,}137 < 0{,}3$ mol dans (B).

**3.1.** À l'équilibre, $n(\text{alcool}) = n(\text{acide}) = x_f$, $n(\text{ester}) = n_i(\text{ester}) - x_f$ et $n(\text{eau}) = n_i(\text{eau}) - x_f$.

| Ballon | ester (mol) | eau (mol) | acide (mol) | alcool (mol) |
|---|---|---|---|---|
| (A) | 0,4 | 0,4 | 0,2 | 0,2 |
| (B) | 0,1628 | 0,4628 | 0,1372 | 0,1372 |

**3.2.** $K = \dfrac{n(\text{acide})\,n(\text{alcool})}{n(\text{ester})\,n(\text{eau})}$

Ballon (A) : $K_A = \dfrac{0{,}2 \times 0{,}2}{0{,}4 \times 0{,}4} = \mathbf{0{,}25}$.

Ballon (B) : $K_B = \dfrac{0{,}1372^2}{0{,}1628 \times 0{,}4628} \approx \mathbf{0{,}25}$.

**3.3.** $K$ est la même à $60\ °\text{C}$ et à $80\ °\text{C}$ : les réactions d'hydrolyse et d'estérification sont **athermiques**.

**4.** À la date $t$, l'acide est passé de 2 mol à 1,8 mol : il est consommé. La réaction évolue donc spontanément dans le **sens de l'estérification**.

## Exercice 2
@note Corrigé BacUp, non officiel. Conforme au corrigé scanné (auteur : El Mokhtar Abdellahi Mahmatt, professeur), sauf 2.3 où il écrit 12,5 % au lieu de 12,6 %. À faire relire : en 2.4 la valeur attendue 3,37 vient de la formule de 2.2, mais à cette dilution l'acide n'est plus très faiblement ionisé : le calcul exact donne pH = 3,46.
@calc abs(10**(-Rational(29,10)) - Rational(126,100000)) < 1e-5
@calc abs(-log((10**(-2.9))**2/(0.01-10**(-2.9)),10) - 3.74) < 0.01
@calc abs((3.74 - log(0.001,10))/2 - 3.37) < 0.001
@calc abs(0.01*0.01/10**(-3.4) - 0.01 - 0.241) < 0.001
**1.** $[H_3O^+]_1 = 10^{-pH_1} = 10^{-2}\ \text{mol/L} = C$ : $S_1$ est la solution d'**acide fort**.

$[H_3O^+]_2 = 10^{-pH_2} = 10^{-2{,}9} \approx 1{,}26 \times 10^{-3}\ \text{mol/L} < C$ : $S_2$ est la solution d'**acide faible**.

$$HCl + H_2O \to H_3O^+ + Cl^-$$

$$HCOOH + H_2O \rightleftharpoons H_3O^+ + HCOO^-$$

**2.1.** Électroneutralité ($[OH^-]$ négligeable) : $[HCOO^-] = [H_3O^+] = 1{,}26 \times 10^{-3}\ \text{mol/L}$.

Conservation de la matière : $[HCOOH] = C - [HCOO^-] = 8{,}74 \times 10^{-3}\ \text{mol/L}$.

$$pK_a = -\log \dfrac{[H_3O^+][HCOO^-]}{[HCOOH]} = -\log \dfrac{(1{,}26 \times 10^{-3})^2}{8{,}74 \times 10^{-3}}$$

D'où **$pK_a = 3{,}74$**.

**2.2.** $K_a = \dfrac{[H_3O^+][HCOO^-]}{[HCOOH]}$ avec $[HCOO^-] = [H_3O^+]$ et, l'acide étant très faiblement ionisé, $[HCOOH] \approx C$.

Donc $K_a = \dfrac{[H_3O^+]^2}{C}$, d'où **$pH = \dfrac{1}{2}(pK_a - \log C)$**.

**2.3.** $\alpha = \dfrac{[HCOO^-]}{C} = \dfrac{1{,}26 \times 10^{-3}}{10^{-2}} \approx \mathbf{0{,}126}$, soit $12{,}6\ \%$.

**2.4.** $C' = \dfrac{C}{10} = \mathbf{10^{-3}\ mol/L}$.

$pH' = \dfrac{1}{2}(pK_a - \log C') = \dfrac{1}{2}(3{,}74 + 3)$, soit **$pH' = 3{,}37$**.

**3.** La dilution conserve la quantité d'acide et $S'_1$ reste une solution d'acide fort :

$CV = [H_3O^+]'\,V'_1$ avec $[H_3O^+]' = 10^{-3{,}4}\ \text{mol/L}$.

$V'_1 = \dfrac{10^{-2} \times 10^{-2}}{10^{-3{,}4}} \approx 0{,}25\ \text{L}$.

$V_1 = V'_1 - V = 0{,}251 - 0{,}010 \approx \mathbf{0{,}24\ L}$.

## Exercice 4
@note Corrigé BacUp, non officiel. Conforme au corrigé scanné (auteur : El Mokhtar Abdellahi Mahmatt, professeur).
@calc Eq(Rational(3,10)*Rational(6,10)/(Rational(36,100)-Rational(3,10)), 3)
@calc len([k for k in range(-20,21) if abs(k*Rational(36,100))<=3])==17 and len([k for k in range(-20,21) if abs((k+Rational(1,2))*Rational(36,100))<=3])==16
@calc Eq(9*Rational(48,100)*Rational(15,10)/3, Rational(216,100))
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

**3.1.** On observe la **superposition de deux systèmes de franges**, d'interfranges différents. Les deux franges centrales brillantes coïncident.

**3.2.** Coïncidence de franges brillantes : $k_1\lambda_1 = k_2\lambda_2$, donc $\dfrac{k_1}{k_2} = \dfrac{\lambda_2}{\lambda_1} = \dfrac{0{,}54}{0{,}48} = \dfrac{9}{8}$.

La première coïncidence correspond à $k_1 = 9$ et $k_2 = 8$ :

$$x = \dfrac{k_1\lambda_1 D}{a} = \dfrac{9 \times 0{,}48 \times 10^{-6} \times 1{,}5}{3 \times 10^{-3}} = 2{,}16 \times 10^{-3}\ \text{m} = \mathbf{2{,}16\ mm}$$

**4.** Frange obscure : $x = \left(k + \dfrac{1}{2}\right)\dfrac{\lambda D}{a}$, donc

$$\lambda = \dfrac{a x}{\left(k + \dfrac{1}{2}\right)D} = \dfrac{3 \times 10^{-3} \times 2 \times 10^{-3}}{\left(k + \dfrac{1}{2}\right) \times 1{,}5} = \dfrac{4}{k + \dfrac{1}{2}}\ \mu\text{m}$$

$0{,}4 \le \lambda \le 0{,}8$ donne $4{,}5 \le k \le 9{,}5$, donc $k$ va de 5 à 9.

| $k$ | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|
| $\lambda$ (µm) | 0,727 | 0,615 | 0,533 | 0,471 | 0,421 |
