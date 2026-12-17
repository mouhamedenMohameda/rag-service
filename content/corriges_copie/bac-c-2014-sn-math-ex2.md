**1. a)** Pour dresser le tableau de variation, on calcule la dérivée et les limites aux bornes.

La fonction $f$ est dérivable sur $\mathbb{R}$ comme produit de fonctions dérivables. Avec $(uv)' = u'v + uv'$, où $u(x) = x$ et $v(x) = e^x$ :
$$f'(x) = e^x + xe^x = (x + 1)e^x.$$
Comme $e^x > 0$, $f'(x)$ a le signe de $x + 1$ : $f$ est décroissante sur $]-\infty ; -1]$ et croissante sur $[-1 ; +\infty[$. Le minimum vaut $f(-1) = -e^{-1} = -\dfrac{1}{e}$.

Limites :
- en $-\infty$ : par croissances comparées, $\displaystyle\lim_{x \to -\infty} xe^x = 0$ ;
- en $+\infty$ : $x \to +\infty$ et $e^x \to +\infty$, donc $\displaystyle\lim_{x \to +\infty} xe^x = +\infty$.

| $x$ | $-\infty$ | | $-1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $0$ | $\searrow$ | $-\dfrac{1}{e}$ | $\nearrow$ | $+\infty$ |

Conclusion : $f'(x) = (x + 1)e^x$ ; $f$ admet un minimum $-\dfrac{1}{e}$ en $x = -1$.

**b)** On rassemble les éléments utiles au tracé.

- $f(0) = 0$ : la courbe passe par l'origine $O$, avec une tangente de coefficient directeur $f'(0) = 1$, c'est-à-dire la droite $y = x$.
- L'axe des abscisses est asymptote horizontale en $-\infty$, puisque $f(x) \to 0$ ; pour $x < 0$, $f(x) < 0$, donc la courbe est sous l'axe.
- Minimum au point $\left(-1 ; -\dfrac{1}{e}\right) \approx (-1 ; -0{,}37)$, avec tangente horizontale.
- En $+\infty$, $\dfrac{f(x)}{x} = e^x \to +\infty$ : branche parabolique de direction l'axe des ordonnées.

Conclusion : la courbe $(C)$ longe l'axe des abscisses par-dessous en $-\infty$, descend jusqu'au minimum $\left(-1 ; -\dfrac{1}{e}\right)$, passe par $O$ puis monte rapidement.

**c)** On calcule la dérivée seconde en dérivant $f'(x) = (x + 1)e^x$ de la même façon :
$$f''(x) = e^x + (x + 1)e^x = (x + 2)e^x.$$

On remplace dans le membre de gauche de l'équation, en factorisant par $e^x$ :
$$f''(x) - 2f'(x) + f(x) = e^x\left[(x + 2) - 2(x + 1) + x\right] = e^x\left[x + 2 - 2x - 2 + x\right] = 0.$$

Conclusion : $f$ est solution de l'équation différentielle $y'' - 2y' + y = 0$.

**d)** Sur $[0 ; 1]$, $x \geq 0$ et $e^x > 0$, donc $f(x) \geq 0$. L'aire, en unités d'aire, est $\mathcal{A} = \displaystyle\int_0^1 xe^x\,dx$.

On intègre par parties avec $u(x) = x$, $u'(x) = 1$, $v'(x) = e^x$ et $v(x) = e^x$ ; ces fonctions sont dérivables à dérivées continues sur $[0 ; 1]$ :
$$\int_0^1 xe^x\,dx = \Big[xe^x\Big]_0^1 - \int_0^1 e^x\,dx = (e - 0) - \Big[e^x\Big]_0^1 = e - (e - 1) = 1.$$

Conclusion : l'aire vaut **1 unité d'aire**.

**2. a)** Pour $n = 1$, on a $(-1)^1 = -1$, donc
$$I_1 = (-1)^1\int_0^1 xe^x\,dx = -\int_0^1 xe^x\,dx.$$
L'intégrale a été calculée en 1. d) et vaut $1$.

Conclusion : $I_1 = -1$.

**b)** On remarque d'abord que $|I_n| = |(-1)^n| \times \left|\displaystyle\int_0^1 x^n e^x\,dx\right| = \displaystyle\int_0^1 x^n e^x\,dx$, car $|(-1)^n| = 1$ et l'intégrale d'une fonction positive sur $[0 ; 1]$ est positive.

On encadre l'intégrande. Pour $x \in [0 ; 1]$, la fonction exponentielle étant croissante, $e^0 \leq e^x \leq e^1$, soit $1 \leq e^x \leq e$. En multipliant par $x^n \geq 0$ :
$$x^n \leq x^n e^x \leq e\,x^n.$$

On intègre sur $[0 ; 1]$, avec $\displaystyle\int_0^1 x^n\,dx = \Big[\dfrac{x^{n+1}}{n + 1}\Big]_0^1 = \dfrac{1}{n + 1}$ :
$$\dfrac{1}{n+1} \leq \int_0^1 x^n e^x\,dx \leq \dfrac{e}{n+1}, \quad \text{c'est-à-dire} \quad \dfrac{1}{n+1} \leq |I_n| \leq \dfrac{e}{n+1}.$$

Limite : les deux bornes tendent vers $0$ quand $n \to +\infty$. D'après le théorème des gendarmes, $|I_n| \to 0$. Comme $-|I_n| \leq I_n \leq |I_n|$, on a aussi $I_n \to 0$.

Conclusion : $\dfrac{1}{n+1} \leq |I_n| \leq \dfrac{e}{n+1}$ et $\lim\limits_{n \to +\infty} I_n = 0$.

**c)** On intègre par parties l'intégrale $\displaystyle\int_0^1 x^{n+1}e^x\,dx$, avec $u(x) = x^{n+1}$, $u'(x) = (n + 1)x^n$, $v'(x) = e^x$ et $v(x) = e^x$ :
$$\int_0^1 x^{n+1}e^x\,dx = \Big[x^{n+1}e^x\Big]_0^1 - (n + 1)\int_0^1 x^n e^x\,dx = e - (n + 1)\int_0^1 x^n e^x\,dx.$$

On revient aux $I_n$. Par définition, $I_n = (-1)^n\displaystyle\int_0^1 x^n e^x\,dx$ ; comme $(-1)^n \times (-1)^n = 1$, on a $\displaystyle\int_0^1 x^n e^x\,dx = (-1)^n I_n$. De même, $I_{n+1} = (-1)^{n+1}\displaystyle\int_0^1 x^{n+1}e^x\,dx$. Donc
$$I_{n+1} = (-1)^{n+1}\left[e - (n + 1)(-1)^n I_n\right] = (-1)^{n+1}e - (n + 1)(-1)^{2n+1} I_n.$$
Comme $(-1)^{2n+1} = -1$ :
$$I_{n+1} = (-1)^{n+1}e + (n + 1)I_n.$$

Conclusion : pour tout $n \geq 1$, $I_{n+1} = (-1)^{n+1} e + (n + 1) I_n$.

**d)** On simplifie d'abord la fraction en factorisant le numérateur par $x + 1$. On remarque que $-1$ annule le polynôme : $(-1)^3 + 4(-1)^2 - 3(-1) - 6 = -1 + 4 + 3 - 6 = 0$. Par identification ou division, on obtient
$$x^3 + 4x^2 - 3x - 6 = (x + 1)(x^2 + 3x - 6).$$
(Vérification : $(x + 1)(x^2 + 3x - 6) = x^3 + 3x^2 - 6x + x^2 + 3x - 6 = x^3 + 4x^2 - 3x - 6$.)

Sur $[0 ; 1]$, $x + 1 \neq 0$, donc
$$J = \int_0^1 (x^2 + 3x - 6)e^x\,dx = \int_0^1 x^2 e^x\,dx + 3\int_0^1 xe^x\,dx - 6\int_0^1 e^x\,dx.$$

On exprime chaque intégrale :
- $\displaystyle\int_0^1 x^2 e^x\,dx = (-1)^2 I_2 = I_2$. D'après 2. c) avec $n = 1$ : $I_2 = (-1)^2 e + 2I_1 = e - 2$ ;
- $\displaystyle\int_0^1 xe^x\,dx = -I_1 = 1$ ;
- $\displaystyle\int_0^1 e^x\,dx = e - 1$.

Donc
$$J = (e - 2) + 3 \times 1 - 6(e - 1) = e - 2 + 3 - 6e + 6 = \boxed{-5e + 7}, \quad a = -5,\ b = 7.$$

Conclusion : $J = -5e + 7$ ($\approx -6{,}59$).
