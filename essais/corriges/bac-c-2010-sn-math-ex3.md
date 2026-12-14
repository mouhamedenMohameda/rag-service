**1. a)** La fonction $u$ est dérivable sur $]0 ; +\infty[$ comme somme de fonctions dérivables, et

$$u'(x) = 1 + \dfrac{1}{x}.$$

Pour $x > 0$, $u'(x) > 0$ : $u$ est strictement croissante sur $]0 ; +\infty[$.

*Limites.* Quand $x \to 0^+$, $\ln x \to -\infty$ et $x - 2 \to -2$, donc $\lim\limits_{x \to 0^+} u(x) = -\infty$. Quand $x \to +\infty$, $x - 2 \to +\infty$ et $\ln x \to +\infty$, donc $\lim\limits_{x \to +\infty} u(x) = +\infty$.

| $x$ | $0$ | | $+\infty$ |
|---|---|---|---|
| $u'(x)$ | | $+$ | |
| $u(x)$ | $-\infty$ | $\nearrow$ | $+\infty$ |

**b)** On applique le **théorème de la bijection** : une fonction continue et strictement monotone sur un intervalle réalise une bijection de cet intervalle sur l'intervalle image. Ici $u$ est continue (car dérivable) et strictement croissante sur $]0 ; +\infty[$, donc elle réalise une bijection de $]0 ; +\infty[$ sur

$$\left]\lim\limits_{x \to 0^+} u(x) ; \lim\limits_{x \to +\infty} u(x)\right[ = ]-\infty ; +\infty[.$$

Conclusion : $u$ réalise une bijection de $]0 ; +\infty[$ sur $\mathbb{R}$.

**c)** Comme $0 \in \mathbb{R}$, le réel $0$ a un unique antécédent par $u$ : l'équation $u(x) = 0$ admet une unique solution $\alpha$ dans $]0 ; +\infty[$.

*Encadrement* :

$$u(1) = 1 - 2 + \ln 1 = -1 < 0, \qquad u(2) = 2 - 2 + \ln 2 = \ln 2 > 0.$$

$u$ est strictement croissante et $u(1) < u(\alpha) = 0 < u(2)$, donc $1 < \alpha < 2$.

Conclusion : $u(x) = 0$ a une unique solution $\alpha$ et $1 \leq \alpha \leq 2$ ($\alpha \approx 1{,}557$).

**d)** $u$ est strictement croissante et s'annule en $\alpha$. Donc :

- pour $0 < x < \alpha$ : $u(x) < u(\alpha) = 0$ ;
- $u(\alpha) = 0$ ;
- pour $x > \alpha$ : $u(x) > 0$.

Conclusion : $u(x) < 0$ sur $]0 ; \alpha[$, $u(\alpha) = 0$, $u(x) > 0$ sur $]\alpha ; +\infty[$.

**2. a)** Il faut montrer que $\lim\limits_{x \to 0^+} f(x) = f(0) = 0$. On utilise la limite de référence $\lim\limits_{x \to 0^+} x\ln x = 0$ ; alors $x^2\ln x = x \cdot x\ln x \to 0 \times 0 = 0$. Donc

$$\lim\limits_{x \to 0^+} f(x) = -\dfrac{3}{4} \times 0 + 0 - \dfrac{1}{2} \times 0 = 0 = f(0).$$

Conclusion : $f$ est continue à droite en $0$.

**b)** On étudie le taux d'accroissement en $0$ : pour $x > 0$,

$$\dfrac{f(x) - f(0)}{x - 0} = \dfrac{-\dfrac{3}{4}x^2 + x - \dfrac{1}{2}x^2\ln x}{x} = -\dfrac{3}{4}x + 1 - \dfrac{1}{2}x\ln x.$$

Quand $x \to 0^+$, $-\dfrac{3}{4}x \to 0$ et $x\ln x \to 0$, donc ce taux tend vers $1$.

Conclusion : $f$ est dérivable à droite en $0$ et $f_d'(0) = 1$ ; graphiquement, la courbe admet à l'origine une **demi-tangente de pente $1$** (portée par la droite $y = x$).

**c)** Pour $x > 0$, on dérive $x^2\ln x$ comme un produit : $(x^2\ln x)' = 2x\ln x + x^2 \times \dfrac{1}{x} = 2x\ln x + x$. Donc

$$f'(x) = -\dfrac{3}{2}x + 1 - \dfrac{1}{2}(2x\ln x + x) = -\dfrac{3}{2}x + 1 - x\ln x - \dfrac{1}{2}x = 1 - 2x - x\ln x.$$

D'autre part, avec $\ln\dfrac{1}{x} = -\ln x$ :

$$x\,u\!\left(\dfrac{1}{x}\right) = x\left(\dfrac{1}{x} - 2 + \ln\dfrac{1}{x}\right) = 1 - 2x - x\ln x.$$

Donc $f'(x) = x\,u\!\left(\dfrac{1}{x}\right)$.

*Signe.* Comme $x > 0$, $f'(x)$ a le signe de $u\!\left(\dfrac{1}{x}\right)$. D'après 1. d) :

$$f'(x) > 0 \iff \dfrac{1}{x} > \alpha \iff x < \dfrac{1}{\alpha}.$$

Conclusion : $f'(x) > 0$ sur $\left]0 ; \dfrac{1}{\alpha}\right[$, $f'\!\left(\dfrac{1}{\alpha}\right) = 0$, et $f'(x) < 0$ sur $\left]\dfrac{1}{\alpha} ; +\infty\right[$.

**d)** *Limite en $+\infty$.* On factorise par $x^2$ : $f(x) = x^2\left(-\dfrac{3}{4} + \dfrac{1}{x} - \dfrac{1}{2}\ln x\right)$, et la parenthèse tend vers $-\infty$, donc $\lim\limits_{x \to +\infty} f(x) = -\infty$.

| $x$ | $0$ | | $\dfrac{1}{\alpha}$ | | $\beta$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | | $-$ | |
| $f(x)$ | $0$ | $\nearrow$ | max | $\searrow$ | $0$ | $\searrow$ | $-\infty$ |

*Sur $\left]0 ; \dfrac{1}{\alpha}\right]$* : $f$ est strictement croissante et $f(0) = 0$, donc $f(x) > 0$ : pas de solution.

*Sur $\left[\dfrac{1}{\alpha} ; +\infty\right[$* : $f$ est continue et strictement décroissante, de $f\left(\dfrac{1}{\alpha}\right) > 0$ jusqu'à $-\infty$ ; d'après le théorème de la bijection, elle s'annule une seule fois, en un réel $\beta$.

*Encadrement* : $\dfrac{1}{\alpha} < 1$ car $\alpha > 1$, et

$$f(1) = -\dfrac{3}{4} + 1 - 0 = \dfrac{1}{4} > 0, \qquad f(2) = -3 + 2 - 2\ln 2 = -1 - 2\ln 2 < 0.$$

Conclusion : $f(x) = 0$ a une unique solution $\beta$ dans $]0 ; +\infty[$ et $1 \leq \beta \leq 2$ ($\beta \approx 1{,}193$).

**e)** On trace la demi-tangente $y = x$ à l'origine, puis on place le maximum en $x = \dfrac{1}{\alpha} \approx 0{,}64$ (avec $f \approx 0{,}33$) et le point $(\beta ; 0)$ avec $\beta \approx 1{,}19$. La courbe part de $O$, monte jusqu'au maximum, redescend, coupe l'axe des abscisses en $\beta$ et tend vers $-\infty$.

**3. a)** *Primitive de $x^2\ln x$.* Par parties, avec $u = \ln x$, $u' = \dfrac{1}{x}$, $v' = x^2$, $v = \dfrac{x^3}{3}$ :

$$\int x^2\ln x\,dx = \dfrac{x^3\ln x}{3} - \int \dfrac{x^2}{3}\,dx = \dfrac{x^3\ln x}{3} - \dfrac{x^3}{9}.$$

*Primitive de $f$.* Donc $\displaystyle\int\left(-\dfrac{1}{2}x^2\ln x\right)dx = -\dfrac{x^3\ln x}{6} + \dfrac{x^3}{18}$, et $\displaystyle\int\left(-\dfrac{3}{4}x^2 + x\right)dx = -\dfrac{x^3}{4} + \dfrac{x^2}{2}$. Comme $-\dfrac{1}{4} + \dfrac{1}{18} = -\dfrac{7}{36}$, une primitive de $f$ sur $]0 ; +\infty[$ est

$$F(x) = \dfrac{x^2}{2} - \dfrac{7}{36}x^3 - \dfrac{x^3\ln x}{6}.$$

*Calcul de $I_n$.* Avec $\ln\dfrac{1}{n} = -\ln n$ :

$$I_n = F(\beta) - F\left(\dfrac{1}{n}\right) = F(\beta) - \dfrac{1}{2n^2} + \dfrac{7}{36n^3} - \dfrac{\ln n}{6n^3}.$$

*Simplification de $F(\beta)$.* $f(\beta) = 0$ donne, après division par $\dfrac{1}{2}\beta^2 \neq 0$, $\ln\beta = \dfrac{2}{\beta} - \dfrac{3}{2}$. Alors $\dfrac{\beta^3\ln\beta}{6} = \dfrac{\beta^2}{3} - \dfrac{\beta^3}{4}$ et

$$F(\beta) = \dfrac{\beta^2}{2} - \dfrac{7}{36}\beta^3 - \dfrac{\beta^2}{3} + \dfrac{\beta^3}{4} = \dfrac{\beta^2}{6} + \dfrac{\beta^3}{18}.$$

Conclusion : $I_n = \dfrac{\beta^2}{6} + \dfrac{\beta^3}{18} - \dfrac{1}{2n^2} + \dfrac{7}{36n^3} - \dfrac{\ln n}{6n^3}$.

**b)** Quand $n \to +\infty$ : $\dfrac{1}{2n^2} \to 0$, $\dfrac{7}{36n^3} \to 0$, et $\dfrac{\ln n}{6n^3} \to 0$ par croissance comparée. Donc

$$\lim\limits_{n \to +\infty} I_n = F(\beta) = \dfrac{\beta^2}{6} + \dfrac{\beta^3}{18} \approx 0{,}33.$$

*Interprétation.* $f$ est positive sur $[0 ; \beta]$ (d'après le tableau). La limite est donc l'**aire** (en cm²) du domaine limité par $(C)$, l'axe des abscisses et la droite d'équation $x = \beta$.

Conclusion : $\lim\limits_{n \to +\infty} I_n = \dfrac{\beta^2}{6} + \dfrac{\beta^3}{18}$, aire du domaine compris entre $(C)$ et l'axe des abscisses sur $[0 ; \beta]$.
