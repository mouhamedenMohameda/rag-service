**1. a)** Le signe du dénominateur décide des limites en $0$ ; en $\pm\infty$, on utilise $\lim\limits_{x \to -\infty} e^x = 0$ et, en $+\infty$, on divise numérateur et dénominateur par $e^x$.

$e^x - 1 > 0 \iff e^x > 1 \iff x > 0$.
- $\lim\limits_{x \to 0^+} f(x) = +\infty$ (numérateur $\to 1$, dénominateur $\to 0^+$) ;
- $\lim\limits_{x \to 0^-} f(x) = -\infty$ (dénominateur $\to 0^-$) ;
- $\lim\limits_{x \to -\infty} f(x) = \dfrac{0}{0 - 1} = 0$ ;
- $\lim\limits_{x \to +\infty} f(x) = \lim\limits_{x \to +\infty} \dfrac{1}{1 - e^{-x}} = 1$.

Conclusion : les quatre limites valent $+\infty$, $-\infty$, $0$ et $1$.

**b)** Une limite infinie en un réel donne une asymptote verticale ; une limite finie $\ell$ en $\pm\infty$ donne l'asymptote horizontale $y = \ell$.

Conclusion : $(C)$ a trois asymptotes : la droite $x = 0$ (verticale), la droite $y = 0$ (horizontale en $-\infty$) et la droite $y = 1$ (horizontale en $+\infty$).

**2. a)** On dérive le quotient avec $\left(\dfrac{u}{v}\right)' = \dfrac{u'v - uv'}{v^2}$, $u = e^x$, $v = e^x - 1$, puis on fait apparaître $f(x)$.
$$f'(x) = \dfrac{e^x(e^x - 1) - e^x \cdot e^x}{(e^x - 1)^2} = \dfrac{-e^x}{(e^x - 1)^2} = -\dfrac{e^x}{e^x - 1} \times \dfrac{1}{e^x - 1} = -\dfrac{f(x)}{e^x - 1}.$$

Conclusion : $f'(x) = -\dfrac{f(x)}{e^x - 1}$ pour tout $x \neq 0$.

**b)** Sous la forme $\dfrac{-e^x}{(e^x - 1)^2}$, le numérateur est strictement négatif et le dénominateur strictement positif.

Conclusion : $f'(x) < 0$ sur $\mathbb{R}^*$ :

| $x$ | $-\infty$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | ‖ | $-$ | |
| $f(x)$ | $0$ | ↘ | $-\infty$ ‖ $+\infty$ | ↘ | $1$ |

**3. a)** Théorème de la bijection : continue et strictement monotone sur un intervalle, $g$ réalise une bijection sur l'intervalle délimité par ses limites aux bornes.

Sur $I = ]0;+\infty[$, $g$ est continue et strictement décroissante, de $+\infty$ (en $0^+$) à $1$ (en $+\infty$, non atteint).

Conclusion : $g$ réalise une bijection de $I$ sur $J = ]1;+\infty[$.

**b)** On résout $g(t) = x$ pour $x \in J$, en isolant $e^t$, puis on prend le logarithme.

Pour $x \in J$ et $t \in I$ : $g(t) = x \iff e^t = x(e^t - 1) \iff e^t(x - 1) = x \iff e^t = \dfrac{x}{x - 1}$ (avec $x > 1$, donc $\dfrac{x}{x - 1} > 1$ et $t > 0$).

Conclusion :
$$g^{-1}(x) = \ln\left(\dfrac{x}{x - 1}\right), \quad x \in ]1;+\infty[.$$

**4. a)** Un point $\Omega(a;b)$ est centre de symétrie de $(C)$ si, pour tout $x$ du domaine, $2a - x$ est dans le domaine et $f(2a - x) + f(x) = 2b$. Ici $a = 0$, $b = \dfrac{1}{2}$.

Pour tout $x \neq 0$, on a $-x \neq 0$ et, en multipliant numérateur et dénominateur de $f(-x)$ par $e^x$ :
$$f(-x) + f(x) = \dfrac{e^{-x}}{e^{-x} - 1} + \dfrac{e^x}{e^x - 1} = \dfrac{1}{1 - e^x} + \dfrac{e^x}{e^x - 1} = \dfrac{e^x - 1}{e^x - 1} = 1 = 2 \times \dfrac{1}{2}.$$

Conclusion : donc $\Omega\left(0;\dfrac{1}{2}\right)$ est centre de symétrie de $(C)$.

**b)** On trace les asymptotes, la branche de droite à l'aide du tableau, puis la branche de gauche par symétrie de centre $\Omega$ ; $(C')$ s'obtient par symétrie par rapport à la droite $y = x$.

Conclusion : $(C)$ : deux branches symétriques par rapport à $\Omega$, asymptotes $x = 0$, $y = 0$ et $y = 1$.

$(C')$ est la symétrique de la branche de droite par rapport à $y = x$ : asymptotes $x = 1$ (verticale) et $y = 0$ (en $+\infty$).

**5. a)** On reconnaît la forme $\dfrac{u'}{u}$, dont une primitive est $\ln|u|$, avec $u(x) = e^x - 1$ et $u'(x) = e^x$.

Conclusion : sur $I$, $e^x - 1 > 0$ et $f = \dfrac{u'}{u}$ avec $u(x) = e^x - 1$ : $F(x) = \ln(e^x - 1)$ est une primitive de $f$.

**b)** L'aire entre une courbe positive et l'axe des abscisses est l'intégrale de la fonction (en u.a., ici $1$ u.a. $= 1\ \text{cm}^2$).

$f > 0$ sur $I$ (quotient de deux nombres positifs), donc
$$U_n = \int_{1/n}^{1} f(x)\,dx = \big[\ln(e^x - 1)\big]_{1/n}^{1} = \ln(e - 1) - \ln\left(e^{1/n} - 1\right) \text{ u.a.}$$

Conclusion : $U_n = \ln(e - 1) - \ln\left(e^{1/n} - 1\right)$ u.a.

**c)** Quand $n \to +\infty$, $\dfrac{1}{n} \to 0$, donc $e^{1/n} \to 1$.

$\lim\limits_{n \to +\infty} e^{1/n} - 1 = 0^+$, donc $\lim\limits_{n \to +\infty} \ln\left(e^{1/n} - 1\right) = -\infty$ et $\lim\limits_{n \to +\infty} U_n = +\infty$.

Conclusion : interprétation : l'aire du domaine compris entre $(C)$, l'axe des abscisses et les droites $x = 0$ et $x = 1$ est infinie, à cause de l'asymptote verticale $x = 0$.
