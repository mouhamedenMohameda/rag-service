**1. a)** *En $0^+$.* On utilise la limite de référence $\lim\limits_{x \to 0^+} x\ln x = 0$ ; de plus, pour $x \in ]0 ; 1[$, $\ln x < 0$ donc $x\ln x < 0$. Ainsi $x\ln x \to 0^-$ et

$$\lim\limits_{x \to 0^+} f(x) = -\infty.$$

La droite d'équation $x = 0$ est asymptote verticale.

*En $1$.* Quand $x \to 1^-$, $\ln x \to 0^-$ donc $x\ln x \to 0^-$ et $\lim\limits_{x \to 1^-} f(x) = -\infty$. Quand $x \to 1^+$, $\ln x \to 0^+$ donc $x\ln x \to 0^+$ et $\lim\limits_{x \to 1^+} f(x) = +\infty$. La droite d'équation $x = 1$ est asymptote verticale.

*En $+\infty$.* $x\ln x \to +\infty$, donc $\lim\limits_{x \to +\infty} f(x) = 0$. L'axe des abscisses est asymptote horizontale en $+\infty$.

**b)** $f = \dfrac{1}{v}$ avec $v(x) = x\ln x$, $v'(x) = \ln x + x \times \dfrac{1}{x} = \ln x + 1$. Donc

$$f'(x) = -\dfrac{v'(x)}{v(x)^2} = -\dfrac{\ln x + 1}{(x\ln x)^2}.$$

*Signe.* Le dénominateur est strictement positif, donc $f'(x)$ a le signe de $-(\ln x + 1)$ :

$$f'(x) > 0 \iff \ln x < -1 \iff x < \dfrac{1}{e}.$$

*Valeur remarquable* : $f\left(\dfrac{1}{e}\right) = \dfrac{1}{\frac{1}{e} \times (-1)} = -e$.

| $x$ | $0$ | | $\dfrac{1}{e}$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | | $-$ | |
| $f(x)$ | $-\infty$ | $\nearrow$ | $-e$ | $\searrow$ | $-\infty \mid +\infty$ | $\searrow$ | $0$ |

**c)** On trace d'abord les asymptotes $x = 0$, $x = 1$ et $y = 0$.

- Sur $]0 ; 1[$, $(C)$ est en dessous de l'axe des abscisses ; elle monte depuis $-\infty$ jusqu'à son maximum $-e$ en $x = \dfrac{1}{e}$ (tangente horizontale), puis redescend vers $-\infty$ près de $x = 1$.
- Sur $]1 ; +\infty[$, $(C)$ est au-dessus de l'axe et décroît de $+\infty$ vers $0$.

**2. a)** Pour $n \geq 2$ et $t \in [n ; n + 1]$, on a $t > 1$ : $f$ est positive et décroissante sur $[n ; n + 1]$, donc

$$f(n + 1) \leq f(t) \leq f(n).$$

On intègre sur $[n ; n + 1]$, intervalle de longueur $1$ (croissance de l'intégrale) :

$$f(n + 1) \leq \int_n^{n+1} f(t)\,dt \leq f(n).$$

Conclusion : $\dfrac{1}{(n+1)\ln(n+1)} \leq \displaystyle\int_n^{n+1} f(t)\,dt \leq \dfrac{1}{n\ln n}$.

**b)** *Différence.* Dans $U_{n+1} - U_n$, les sommes ne diffèrent que du terme d'indice $n + 1$ :

$$U_{n+1} - U_n = \dfrac{1}{(n+1)\ln(n+1)} - \ln\big(\ln(n+1)\big) + \ln(\ln n).$$

*Calcul de l'intégrale.* Pour $t > 1$, $\big(\ln(\ln t)\big)' = \dfrac{1/t}{\ln t} = \dfrac{1}{t\ln t} = f(t)$, donc

$$\int_n^{n+1} f(t)\,dt = \Big[\ln(\ln t)\Big]_n^{n+1} = \ln\big(\ln(n+1)\big) - \ln(\ln n).$$

D'où $U_{n+1} - U_n = \dfrac{1}{(n+1)\ln(n+1)} - \displaystyle\int_n^{n+1} f(t)\,dt$.

*Sens de variation.* D'après 2. a), $\displaystyle\int_n^{n+1} f(t)\,dt \geq \dfrac{1}{(n+1)\ln(n+1)}$, donc $U_{n+1} - U_n \leq 0$.

Conclusion : **$(U_n)$ est décroissante**.

**c)** *Inégalité.* D'après 2. a), $\displaystyle\int_n^{n+1} f(t)\,dt \leq f(n)$, donc

$$U_{n+1} - U_n = f(n + 1) - \int_n^{n+1} f(t)\,dt \geq f(n + 1) - f(n).$$

*Minoration.* On écrit cette inégalité pour $k = 2, 3, \ldots, n - 1$ et on additionne ; les deux membres sont télescopiques :

$$U_n - U_2 \geq f(n) - f(2).$$

Or $U_2 = \dfrac{1}{2\ln 2} - \ln(\ln 2) = f(2) - \ln(\ln 2)$. Donc

$$U_n \geq f(n) - \ln(\ln 2) \geq -\ln(\ln 2),$$

car $f(n) > 0$ pour $n \geq 2$.

Conclusion : pour tout $n \geq 2$, $U_n \geq -\ln(\ln 2)$.

**d)** $(U_n)$ est décroissante (2. b) et minorée par $-\ln(\ln 2)$ (2. c). D'après le **théorème de la limite monotone**, elle converge vers une limite $\ell$, et par passage à la limite dans l'inégalité, $\ell \geq -\ln(\ln 2)$.

La suite étant décroissante, tous ses termes sont inférieurs à $U_2$, donc $\ell \leq U_2 = \dfrac{1}{2\ln 2} - \ln(\ln 2)$.

Conclusion : $(U_n)$ converge vers $\ell$ avec $-\ln(\ln 2) \leq \ell \leq \dfrac{1}{2\ln 2} - \ln(\ln 2)$.
