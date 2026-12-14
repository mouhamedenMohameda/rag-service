**1° a)** On sait que $\lim\limits_{x \to -\infty} e^x = 0$ et $\lim\limits_{x \to -\infty} (-3x + 2) = +\infty$. Par somme :

$$\lim\limits_{x \to -\infty} f(x) = +\infty.$$

De plus $f(x) - (-3x + 2) = e^x$, donc

$$\lim\limits_{x \to -\infty} \big(f(x) - (-3x + 2)\big) = \lim\limits_{x \to -\infty} e^x = 0.$$

*Interprétation graphique* : la droite $(D)$ d'équation $y = -3x + 2$ est asymptote oblique à $(C)$ en $-\infty$. Comme $f(x) - (-3x + 2) = e^x > 0$ pour tout réel $x$, la courbe $(C)$ est toujours au-dessus de $(D)$.

**b)** En $+\infty$, la somme $-3x + e^x$ est une forme indéterminée. On factorise par $x$ (pour $x > 0$) :

$$f(x) = x\left(-3 + \dfrac{2}{x} + \dfrac{e^x}{x}\right).$$

Par croissance comparée, $\lim\limits_{x \to +\infty} \dfrac{e^x}{x} = +\infty$, et $\lim\limits_{x \to +\infty} \dfrac{2}{x} = 0$ ; la parenthèse tend vers $+\infty$, donc par produit $\lim\limits_{x \to +\infty} f(x) = +\infty$.

De même

$$\dfrac{f(x)}{x} = -3 + \dfrac{2}{x} + \dfrac{e^x}{x} \xrightarrow[x \to +\infty]{} +\infty.$$

*Interprétation graphique* : comme $f(x) \to +\infty$ et $\dfrac{f(x)}{x} \to +\infty$, la courbe $(C)$ admet en $+\infty$ une branche parabolique de direction l'axe $(Oy)$.

**2° a)** $f$ est dérivable sur $\mathbb{R}$ comme somme d'une fonction affine et de la fonction exponentielle, et $(e^x)' = e^x$ :

$$f'(x) = -3 + e^x.$$

**b)** $f'(\ln 3) = -3 + e^{\ln 3} = -3 + 3 = 0$.

La fonction exponentielle est strictement croissante sur $\mathbb{R}$, donc :

- si $x < \ln 3$, alors $e^x < e^{\ln 3} = 3$, d'où $f'(x) < 0$ ;
- si $x > \ln 3$, alors $e^x > 3$, d'où $f'(x) > 0$.

Conclusion : $f'(x) < 0$ sur $]-\infty ; \ln 3[$, $f'(\ln 3) = 0$ et $f'(x) > 0$ sur $]\ln 3 ; +\infty[$.

**c)** D'après le signe de $f'$, $f$ est strictement décroissante sur $]-\infty ; \ln 3]$ et strictement croissante sur $[\ln 3 ; +\infty[$. Elle admet un minimum en $\ln 3$ :

$$f(\ln 3) = -3\ln 3 + 2 + 3 = 5 - 3\ln 3 \approx 1{,}70.$$

Les limites aux bornes viennent de la question 1°.

| $x$ | $-\infty$ | | $\ln 3$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $+\infty$ | ↘ | $5 - 3\ln 3$ | ↗ | $+\infty$ |

**3° a)** Pour tout $n \in \mathbb{N}$ :

$$f(2n) = -3 \times 2n + 2 + e^{2n} = -(6n - 2) + e^{2n}.$$

Conclusion : $f(2n) = v_n - u_n$.

**b)** Pour tout $n \in \mathbb{N}$ :

$$u_{n+1} - u_n = \big(6(n + 1) - 2\big) - (6n - 2) = 6.$$

La différence entre deux termes consécutifs est constante, donc $(u_n)$ est arithmétique de raison $r = 6$ et de premier terme $u_0 = -2$.

Comme $\lim\limits_{n \to +\infty} 6n = +\infty$, on a $\lim\limits_{n \to +\infty} u_n = +\infty$.

**c)** Pour tout $n \in \mathbb{N}$, $v_n = e^{2n} > 0$ et

$$\dfrac{v_{n+1}}{v_n} = \dfrac{e^{2n + 2}}{e^{2n}} = e^2.$$

Le quotient de deux termes consécutifs est constant, donc $(v_n)$ est géométrique de raison $q = e^2$ et de premier terme $v_0 = e^0 = 1$.

*Monotonie* : $v_{n+1} - v_n = v_n\,(e^2 - 1)$, avec $v_n > 0$ et $e^2 > 1$, donc $v_{n+1} - v_n > 0$.

Conclusion : $(v_n)$ est géométrique de raison $e^2$ et strictement croissante.

**d)** Les nombres $0, 2, 4, \dots, 2020$ s'écrivent $2n$ pour $n$ allant de $0$ à $1010$ : la somme compte $1011$ termes. D'après 3° a) :

$$S = \sum_{n=0}^{1010} f(2n) = \sum_{n=0}^{1010} v_n - \sum_{n=0}^{1010} u_n.$$

*Somme géométrique* (raison $e^2 \neq 1$) : on rappelle que $v_0 + \dots + v_N = v_0\,\dfrac{q^{N+1} - 1}{q - 1}$, donc

$$\sum_{n=0}^{1010} v_n = \dfrac{\left(e^2\right)^{1011} - 1}{e^2 - 1} = \dfrac{e^{2022} - 1}{e^2 - 1}.$$

*Somme arithmétique* : nombre de termes multiplié par la moyenne du premier et du dernier terme, avec $u_{1010} = 6 \times 1010 - 2 = 6058$ :

$$\sum_{n=0}^{1010} u_n = 1011 \times \dfrac{u_0 + u_{1010}}{2} = 1011 \times \dfrac{-2 + 6058}{2} = 1011 \times 3028 = 3\,061\,308.$$

Conclusion :

$$S = \dfrac{e^{2022} - 1}{e^2 - 1} - 3\,061\,308.$$
