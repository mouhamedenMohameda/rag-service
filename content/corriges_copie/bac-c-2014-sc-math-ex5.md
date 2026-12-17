**1. a)** En $+\infty$, numérateur et dénominateur tendent vers $+\infty$ : la forme est indéterminée. On divise numérateur et dénominateur par $e^x$ :
$$f(x) = \dfrac{e^x}{e^x - x} = \dfrac{1}{1 - xe^{-x}}.$$

Par croissances comparées, $\displaystyle\lim_{x \to +\infty} xe^{-x} = \lim_{x \to +\infty} \dfrac{x}{e^x} = 0$. Donc le dénominateur tend vers $1$ et
$$\lim_{x \to +\infty} f(x) = 1.$$

Interprétation : la droite d'équation $y = 1$ est asymptote horizontale à $\Gamma$ en $+\infty$.

Conclusion : $\displaystyle\lim_{x \to +\infty} f(x) = 1$ et la droite $y = 1$ est asymptote horizontale à $\Gamma$ en $+\infty$.

**b)** En $-\infty$ : $\displaystyle\lim_{x \to -\infty} e^x = 0$ et $-x \to +\infty$, donc $e^x - x \to +\infty$. Le numérateur tend vers $0$ et le dénominateur vers $+\infty$ :
$$\lim_{x \to -\infty} f(x) = 0.$$

Interprétation : l'axe des abscisses (droite $y = 0$) est asymptote horizontale à $\Gamma$ en $-\infty$.

Conclusion : $\displaystyle\lim_{x \to -\infty} f(x) = 0$ et l'axe des abscisses est asymptote horizontale à $\Gamma$ en $-\infty$.

**c)** On justifie d'abord que $f$ est définie sur $\mathbb{R}$. On utilise l'inégalité classique $e^x \geq x + 1$ pour tout réel $x$ (la courbe de l'exponentielle est au-dessus de sa tangente en $0$). Donc $e^x - x \geq 1 > 0$ : le dénominateur ne s'annule jamais, et $f$ est définie et dérivable sur $\mathbb{R}$.

On dérive avec $\left(\dfrac{u}{v}\right)' = \dfrac{u'v - uv'}{v^2}$, où $u = e^x$ et $v = e^x - x$, $v' = e^x - 1$ :
$$f'(x) = \dfrac{e^x(e^x - x) - e^x(e^x - 1)}{(e^x - x)^2} = \dfrac{e^x\left(e^x - x - e^x + 1\right)}{(e^x - x)^2} = \dfrac{e^x(1 - x)}{(e^x - x)^2}.$$

Comme $e^x > 0$ et $(e^x - x)^2 > 0$, $f'(x)$ a le signe de $1 - x$ : $f$ est croissante sur $]-\infty ; 1]$ et décroissante sur $[1 ; +\infty[$. Le maximum vaut $f(1) = \dfrac{e}{e - 1}$.

| $x$ | $-\infty$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | |
| $f(x)$ | $0$ | $\nearrow$ | $\dfrac{e}{e - 1}$ | $\searrow$ | $1$ |

Pour le tracé, on place les deux asymptotes horizontales $y = 0$ (en $-\infty$) et $y = 1$ (en $+\infty$), le point $(0 ; 1)$ puisque $f(0) = \dfrac{1}{1} = 1$, et le maximum $\left(1 ; \dfrac{e}{e-1}\right) \approx (1 ; 1{,}58)$, où la tangente est horizontale.

Conclusion : $f'(x) = \dfrac{e^x(1 - x)}{(e^x - x)^2}$ ; $f$ croît de $0$ à $\dfrac{e}{e - 1}$ sur $]-\infty ; 1]$, puis décroît vers $1$.

**2.** On encadre $f$ sur $[0 ; 1]$, puis on intègre.

Sur $[0 ; 1]$, $f$ est croissante (question 1. c), donc pour tout $x$ de cet intervalle :
$$f(0) \leq f(x) \leq f(1), \quad \text{c'est-à-dire} \quad 1 \leq f(x) \leq \dfrac{e}{e - 1}.$$

La fonction $f$ est positive sur $[0 ; 1]$, donc l'aire du domaine est $\mathcal{A} = \displaystyle\int_0^1 f(x)\,dx$ (en unités d'aire). On intègre l'encadrement sur $[0 ; 1]$, intervalle de longueur $1$ : l'intégrale d'une constante $c$ y vaut $c$. Donc
$$1 \leq \mathcal{A} \leq \dfrac{e}{e - 1}.$$

Conclusion : $1 \leq \mathcal{A} \leq \dfrac{e}{e - 1}$.

**3. a)** Pour $n = 1$, $I_1 = \displaystyle\int_0^1 xe^{-x}\,dx$. On intègre par parties avec $u(x) = x$, $u'(x) = 1$, $v'(x) = e^{-x}$ et $v(x) = -e^{-x}$ ; ces fonctions sont dérivables à dérivées continues sur $[0 ; 1]$ :
$$I_1 = \Big[-xe^{-x}\Big]_0^1 + \int_0^1 e^{-x}\,dx = -e^{-1} + \Big[-e^{-x}\Big]_0^1 = -e^{-1} + 1 - e^{-1}.$$

Conclusion : $I_1 = 1 - 2e^{-1}$.

**b)** On encadre l'intégrande sur $[0 ; 1]$, puis on intègre.

Pour $x \in [0 ; 1]$ et $n \geq 1$, on a $-nx \leq 0$, donc $0 < e^{-nx} \leq 1$. En multipliant par $x^n \geq 0$ :
$$0 \leq x^n e^{-nx} \leq x^n.$$

On intègre sur $[0 ; 1]$ (positivité et croissance de l'intégrale) :
$$0 \leq I_n \leq \int_0^1 x^n\,dx = \Big[\dfrac{x^{n+1}}{n + 1}\Big]_0^1 = \dfrac{1}{n + 1}.$$

Comme $\dfrac{1}{n + 1} \to 0$, le théorème des gendarmes donne la limite.

Conclusion : $0 \leq I_n \leq \dfrac{1}{n + 1}$ et $\lim\limits_{n \to +\infty} I_n = 0$.

**4. a)** On remarque que l'intégrande de $I_k$ est une puissance. On pose $u = xe^{-x}$ ; alors $x^k e^{-kx} = \left(xe^{-x}\right)^k = u^k$, et cela reste vrai pour $k = 0$, car $I_0 = 1 = \displaystyle\int_0^1 1\,dx$.

Par linéarité de l'intégrale :
$$S_n = \sum_{k=0}^{n} I_k = \int_0^1 \left(1 + u + u^2 + \cdots + u^n\right)dx.$$

Sur $[0 ; 1]$, la fonction $x \mapsto xe^{-x}$ a pour dérivée $(1 - x)e^{-x} \geq 0$ ; elle croît de $0$ à $e^{-1}$. Donc $0 \leq u \leq \dfrac{1}{e} < 1$, et en particulier $u \neq 1$. On applique la formule de la somme des termes d'une suite géométrique de raison $u$ :
$$1 + u + \cdots + u^n = \dfrac{1 - u^{n+1}}{1 - u}.$$

Conclusion : $S_n = \displaystyle\int_0^1 \dfrac{1 - (xe^{-x})^{n+1}}{1 - xe^{-x}}\,dx$.

**b)** D'après 1. a), $f(x) = \dfrac{1}{1 - xe^{-x}} = \dfrac{1}{1 - u}$ pour tout réel $x$. Donc $\mathcal{A} = \displaystyle\int_0^1 \dfrac{dx}{1 - u}$. On soustrait, par linéarité :
$$\mathcal{A} - S_n = \int_0^1 \left[\dfrac{1}{1 - u} - \dfrac{1 - u^{n+1}}{1 - u}\right]dx = \int_0^1 \dfrac{u^{n+1}}{1 - u}\,dx.$$

Conclusion : $\mathcal{A} - S_n = \displaystyle\int_0^1 \dfrac{(xe^{-x})^{n+1}}{1 - xe^{-x}}\,dx$.

**c)** On majore le facteur $\dfrac{1}{1 - u}$, puis on se ramène à $I_{n+1}$.

D'après 4. a), $0 \leq u \leq \dfrac{1}{e}$ sur $[0 ; 1]$. Donc $1 - u \geq 1 - \dfrac{1}{e}$. Comme $e > 2$, on a $\dfrac{1}{e} < \dfrac{1}{2}$, d'où $1 - u > \dfrac{1}{2}$ et
$$0 < \dfrac{1}{1 - u} \leq 2.$$

En multipliant par $u^{n+1} \geq 0$ : $0 \leq \dfrac{u^{n+1}}{1 - u} \leq 2u^{n+1}$. On intègre sur $[0 ; 1]$, avec $\displaystyle\int_0^1 u^{n+1}\,dx = I_{n+1}$ :
$$0 \leq \mathcal{A} - S_n \leq 2I_{n+1} \leq \dfrac{2}{n + 2},$$
la dernière inégalité venant de 3. b) appliqué au rang $n + 1$.

Le majorant $\dfrac{2}{n + 2}$ tend vers $0$ ; d'après le théorème des gendarmes, $\mathcal{A} - S_n \to 0$.

Conclusion : $0 \leq \mathcal{A} - S_n \leq \dfrac{2}{n + 2}$, donc $\lim\limits_{n \to +\infty} S_n = \mathcal{A}$.

**d)** On veut que l'erreur $\mathcal{A} - S_n$ soit au plus $10^{-2}$. D'après 4. c), il suffit que le majorant le soit :
$$\dfrac{2}{n + 2} \leq 10^{-2} \iff n + 2 \geq 200 \iff n \geq 198.$$

Pour tout $n > 197$, c'est-à-dire $n \geq 198$, on a donc $0 \leq \mathcal{A} - S_n \leq 10^{-2}$.

Conclusion : on peut prendre $n_0 = 197$ : pour tout $n > 197$, $S_n$ est une valeur approchée de $\mathcal{A}$ à $10^{-2}$ près. (Avec $n_0 = 198$, c'est vrai a fortiori.)
