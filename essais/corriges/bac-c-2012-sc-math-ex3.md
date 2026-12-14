**1. a)** *En $+\infty$.* On écrit $f(x) = \left(2x^3 - 3x^2 + 1\right)e^{-x} = 2x^3e^{-x} - 3x^2e^{-x} + e^{-x}$. Par croissance comparée, $x^ne^{-x} \to 0$ quand $x \to +\infty$ pour tout entier $n$. Donc $\lim\limits_{x \to +\infty} f(x) = 0$ : l'axe des abscisses est asymptote horizontale à $(C)$ en $+\infty$.

*En $-\infty$.* $2x^3 - 3x^2 + 1$ a la limite de son terme dominant $2x^3$, soit $-\infty$, et $e^{-x} \to +\infty$. Par produit, $\lim\limits_{x \to -\infty} f(x) = -\infty$.

*Quotient $\dfrac{f(x)}{x}$.* Pour $x \neq 0$ :

$$\dfrac{f(x)}{x} = \left(2x^2 - 3x + \dfrac{1}{x}\right)e^{-x}.$$

Quand $x \to -\infty$, la parenthèse tend vers $+\infty$ et $e^{-x} \to +\infty$, donc $\lim\limits_{x \to -\infty} \dfrac{f(x)}{x} = +\infty$.

Conclusion : asymptote $y = 0$ en $+\infty$ ; en $-\infty$, $(C)$ admet une **branche parabolique de direction l'axe $(Oy)$**.

**b)** $f$ est dérivable sur $\mathbb{R}$ ; avec la dérivée d'un produit :

$$f'(x) = (6x^2 - 6x)e^{-x} - (2x^3 - 3x^2 + 1)e^{-x} = \left(-2x^3 + 9x^2 - 6x - 1\right)e^{-x}.$$

*Factorisation.* $x = 1$ annule le polynôme : $-2 + 9 - 6 - 1 = 0$. On vérifie que

$$(x - 1)(2x^2 - 7x - 1) = 2x^3 - 7x^2 - x - 2x^2 + 7x + 1 = 2x^3 - 9x^2 + 6x + 1,$$

donc $-2x^3 + 9x^2 - 6x - 1 = -(x - 1)(2x^2 - 7x - 1)$.

*Racines.* $2x^2 - 7x - 1 = 0$ a pour discriminant $\Delta = 49 + 8 = 57 > 0$, d'où

$$x_1 = \dfrac{7 - \sqrt{57}}{4} \approx -0{,}14 \qquad \text{et} \qquad x_3 = \dfrac{7 + \sqrt{57}}{4} \approx 3{,}64.$$

Comme $e^{-x} \neq 0$, $f'(x) = 0$ en exactement trois points : $x_1$, $1$ et $x_3$. En chacun, la tangente a un coefficient directeur nul.

Conclusion : $(C)$ admet **trois tangentes horizontales**, aux points d'abscisses $x_1$, $1$ et $x_3$.

**2. a)** $e^{-x} > 0$, donc $f'(x)$ a le signe de $-(x - 1)(2x^2 - 7x - 1)$. Le trinôme $2x^2 - 7x - 1$ est positif à l'extérieur de ses racines et négatif entre elles. Un tableau de signes donne : $f'$ positive sur $]-\infty ; x_1[$, négative sur $]x_1 ; 1[$, positive sur $]1 ; x_3[$, négative sur $]x_3 ; +\infty[$.

*Valeurs* : $f(1) = 0$, $f(x_1) \approx 1{,}08$, $f(x_3) \approx 1{,}51$.

| $x$ | $-\infty$ | | $x_1$ | | $1$ | | $x_3$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | $0$ | $+$ | $0$ | $-$ | |
| $f(x)$ | $-\infty$ | $\nearrow$ | $\approx 1{,}08$ | $\searrow$ | $0$ | $\nearrow$ | $\approx 1{,}51$ | $\searrow$ | $0$ |

**b)** On remarque que $2x^3 - 3x^2 + 1 = (x - 1)^2(2x + 1)$ : $(C)$ coupe l'axe des abscisses en $x = -\dfrac{1}{2}$ et le touche en $x = 1$ ; $f \geq 0$ pour $x \geq -\dfrac{1}{2}$.

On place $f(0) = 1$, le maximum local en $x_1 \approx -0{,}14$, le minimum local $(1 ; 0)$ où la courbe est tangente à l'axe des abscisses, le maximum local en $x_3 \approx 3{,}64$, puis on trace l'asymptote $y = 0$ en $+\infty$ et la branche parabolique en $-\infty$.

**3. a)** Pour tout entier $n$, la fonction $x \mapsto x^ne^{-x}$ est continue sur $[0 ; 1]$ (produit de fonctions continues). Son intégrale sur $[0 ; 1]$ existe donc pour chaque $n$.

Conclusion : $I_n$ est défini pour tout $n \in \mathbb{N}$, ce qui définit une suite $(I_n)$.

**b)** *Positivité.* Sur $[0 ; 1]$, $x^n \geq 0$ et $e^{-x} > 0$, donc $x^ne^{-x} \geq 0$ et $I_n \geq 0$.

*Décroissance.* Pour $x \in [0 ; 1]$, $x^{n+1} = x \cdot x^n \leq x^n$ ; en multipliant par $e^{-x} > 0$ et en intégrant :

$$I_{n+1} - I_n = \int_0^1 x^n(x - 1)e^{-x}\,dx \leq 0.$$

Conclusion : $(I_n)$ est positive et décroissante ; décroissante et minorée par $0$, elle est **convergente** (théorème de la limite monotone).

**c)** Sur $[0 ; 1]$, la fonction $x \mapsto e^{-x}$ est décroissante, donc $e^{-1} \leq e^{-x} \leq 1$. En multipliant par $x^n \geq 0$ et en intégrant, avec $\displaystyle\int_0^1 x^n\,dx = \dfrac{1}{n + 1}$ :

$$\dfrac{1}{e(n + 1)} \leq I_n \leq \dfrac{1}{n + 1}.$$

Les deux bornes tendent vers $0$ ; d'après le **théorème des gendarmes** :

Conclusion : $\lim\limits_{n \to +\infty} I_n = 0$.

**4. a)** Une primitive de $e^{-x}$ est $-e^{-x}$ :

$$I_0 = \int_0^1 e^{-x}\,dx = \Big[-e^{-x}\Big]_0^1 = -e^{-1} + 1.$$

Conclusion : $I_0 = 1 - \dfrac{1}{e}$.

**b)** On intègre par parties, avec $u = x^{n+1}$, $u' = (n + 1)x^n$, $v' = e^{-x}$, $v = -e^{-x}$ (fonctions dérivables à dérivées continues) :

$$I_{n+1} = \Big[-x^{n+1}e^{-x}\Big]_0^1 + (n + 1)\int_0^1 x^ne^{-x}\,dx = -e^{-1} + 0 + (n + 1)I_n.$$

Conclusion : $I_{n+1} = -\dfrac{1}{e} + (n + 1)I_n$.

**c)** D'après 2. b), $f \geq 0$ sur $[0 ; 1]$, donc l'aire est l'intégrale de $f$ :

$$\mathcal{A} = \int_0^1 \left(2x^3 - 3x^2 + 1\right)e^{-x}\,dx = 2I_3 - 3I_2 + I_0.$$

*Calcul des $I_n$* par la relation de 4. b) :

$$I_1 = -\dfrac{1}{e} + I_0 = 1 - \dfrac{2}{e}, \quad I_2 = -\dfrac{1}{e} + 2I_1 = 2 - \dfrac{5}{e}, \quad I_3 = -\dfrac{1}{e} + 3I_2 = 6 - \dfrac{16}{e}.$$

*Aire* :

$$\mathcal{A} = 12 - \dfrac{32}{e} - 6 + \dfrac{15}{e} + 1 - \dfrac{1}{e} = 7 - \dfrac{18}{e}.$$

Conclusion : $\mathcal{A} = 7 - \dfrac{18}{e}$ **unités d'aire** ($\approx 0{,}378$).
