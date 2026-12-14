**I. 1.** Pour $x > -1$, le dénominateur $x + 1$ est strictement positif. Le numérateur $2x^2 + 3x + 2$ est un trinôme de discriminant

$$\Delta = 3^2 - 4 \times 2 \times 2 = 9 - 16 = -7 < 0.$$

Un trinôme de discriminant négatif garde le signe de son coefficient dominant, ici $2 > 0$ : $2x^2 + 3x + 2 > 0$ pour tout réel $x$.

Conclusion : quotient de deux nombres strictement positifs, $g(x) > 0$ pour tout $x > -1$.

**2.** On effectue la division euclidienne de $2x^2 + 3x + 2$ par $x + 1$ :

$$2x^2 + 3x + 2 = (x + 1)(2x + 1) + 1,$$

ce que l'on vérifie en développant : $(x + 1)(2x + 1) + 1 = 2x^2 + x + 2x + 1 + 1 = 2x^2 + 3x + 2$. En divisant par $x + 1 \neq 0$ :

$$g(x) = 2x + 1 + \dfrac{1}{x + 1}.$$

Conclusion : $a = 2$, $b = 1$, $c = 1$.

**3.** Sur $I$, $x + 1 > 0$, donc une primitive de $\dfrac{1}{x + 1}$ est $\ln(x + 1)$. Les primitives de $g$ sur $I$ sont donc

$$G(x) = x^2 + x + \ln(x + 1) + k, \quad k \in \mathbb{R}.$$

La condition $G(0) = 1$ donne $0 + 0 + \ln 1 + k = 1$, soit $k = 1$.

Conclusion : $G(x) = x^2 + x + 1 + \ln(x + 1)$. On remarque que $G = f$ (partie II), donc $f' = g$.

**II. 1. a)** *En $-1^+$.* Quand $x \to -1^+$, $x + 1 \to 0^+$ donc $\ln(x + 1) \to -\infty$, et $x^2 + x + 1 \to 1$. Par somme :

$$\lim\limits_{x \to -1^+} f(x) = -\infty.$$

La droite d'équation $x = -1$ est asymptote verticale à $(C)$.

*En $+\infty$.* $x^2 + x + 1 \to +\infty$ et $\ln(x + 1) \to +\infty$, donc $\lim\limits_{x \to +\infty} f(x) = +\infty$. De plus

$$\dfrac{f(x)}{x} = x + 1 + \dfrac{1}{x} + \dfrac{\ln(x + 1)}{x},$$

où $\dfrac{\ln(x + 1)}{x} \to 0$ (croissance comparée) ; donc $\lim\limits_{x \to +\infty} \dfrac{f(x)}{x} = +\infty$.

Conclusion : asymptote verticale $x = -1$, et branche parabolique de direction $(Oy)$ en $+\infty$.

**b)** D'après I. 3., $f$ est dérivable sur $I$ et $f'(x) = g(x)$. D'après I. 1., $g(x) > 0$ sur $I$, donc $f$ est strictement croissante sur $I$.

| $x$ | $-1$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | | $+$ | |
| $f(x)$ | $-\infty$ | $\nearrow$ | $+\infty$ |

**2. a)** $f$ est continue (car dérivable) et strictement croissante sur l'intervalle $I$. D'après le **théorème de la bijection** (une fonction continue et strictement monotone sur un intervalle réalise une bijection de cet intervalle sur l'intervalle image), $f$ réalise une bijection de $I$ sur

$$J = \left]\lim\limits_{x \to -1^+} f(x) ; \lim\limits_{x \to +\infty} f(x)\right[ = ]-\infty ; +\infty[.$$

Conclusion : $f$ est une bijection de $I$ sur $J = \mathbb{R}$.

**b)** Comme $0 \in J$, il a un unique antécédent par $f$ : l'équation $f(x) = 0$ admet une unique solution $\alpha$ dans $I$.

*Encadrement* :

$$f(-0{,}53) \approx -0{,}0041 < 0 \qquad \text{et} \qquad f(-0{,}52) \approx 0{,}0164 > 0.$$

$f$ est strictement croissante et $f(\alpha) = 0$ est compris entre ces deux valeurs, donc $-0{,}53 < \alpha < -0{,}52$.

Conclusion : $f(x) = 0$ a une unique solution $\alpha$, avec $-0{,}53 < \alpha < -0{,}52$ ($\alpha \approx -0{,}528$).

**3. a)** Pour $x > 0$ :

$$f(x) - (x + 1) = x^2 + x + 1 + \ln(x + 1) - x - 1 = x^2 + \ln(x + 1).$$

Or $x^2 > 0$, et $x + 1 > 1$ donne $\ln(x + 1) > 0$. Donc $f(x) - (x + 1) > 0$.

Conclusion : pour tout $x > 0$, $f(x) \geq x + 1$ ; graphiquement, $(C)$ est au-dessus de la droite d'équation $y = x + 1$ sur $]0 ; +\infty[$.

**b)** *Les points communs sont sur la droite $y = x$.* $(C')$ est la symétrique de $(C)$ par rapport à la droite d'équation $y = x$. Soit $(x_0 ; y_0)$ un point commun : $y_0 = f(x_0)$ et, comme il est sur $(C')$, $x_0 = f(y_0)$.

- Si $x_0 < y_0$, la stricte croissance de $f$ donne $f(x_0) < f(y_0)$, soit $y_0 < x_0$ : contradiction.
- Si $x_0 > y_0$, on obtient de même $y_0 > x_0$ : contradiction.

Donc $x_0 = y_0$, et les points communs sont les points de $(C)$ situés sur $y = x$ : il faut résoudre $f(x) = x$.

*Résolution.* $f(x) = x \iff h(x) = 0$ avec $h(x) = x^2 + 1 + \ln(x + 1)$ sur $I$. $h$ est dérivable et

$$h'(x) = 2x + \dfrac{1}{x + 1} = \dfrac{2x^2 + 2x + 1}{x + 1}.$$

Le trinôme $2x^2 + 2x + 1$ a pour discriminant $4 - 8 = -4 < 0$, donc il est strictement positif ; avec $x + 1 > 0$, $h'(x) > 0$. $h$ est continue, strictement croissante, de limite $-\infty$ en $-1^+$ et $+\infty$ en $+\infty$ : d'après le théorème de la bijection, $h(x) = 0$ a une unique solution $\beta$.

*Encadrement* : $h(-0{,}81) \approx -0{,}0046 < 0$ et $h(-0{,}80) \approx 0{,}0306 > 0$, donc $-0{,}81 < \beta < -0{,}80$.

Conclusion : $(C)$ et $(C')$ se coupent en un unique point $(\beta ; \beta)$, avec $-0{,}81 < \beta < -0{,}80$ ($\beta \approx -0{,}809$).

**c)** On a $f(\beta) = \beta$, donc $f^{-1}(\beta) = \beta$. On rappelle que si $f$ est dérivable en $f^{-1}(y)$ avec $f'\big(f^{-1}(y)\big) \neq 0$, alors $f^{-1}$ est dérivable en $y$ et $(f^{-1})'(y) = \dfrac{1}{f'\big(f^{-1}(y)\big)}$. Ici $f'(\beta) = g(\beta) > 0$, donc

$$(f^{-1})'(\beta) = \dfrac{1}{f'(\beta)} = \dfrac{1}{g(\beta)} = \dfrac{\beta + 1}{2\beta^2 + 3\beta + 2}.$$

Conclusion : $(f^{-1})'(\beta) = \dfrac{\beta + 1}{2\beta^2 + 3\beta + 2}$.

**4. a)** Une tangente est parallèle à la droite $y = 2x$ si et seulement si son coefficient directeur vaut $2$, c'est-à-dire $f'(x) = 2$. Pour $x > -1$ :

$$\dfrac{2x^2 + 3x + 2}{x + 1} = 2 \iff 2x^2 + 3x + 2 = 2x + 2 \iff 2x^2 + x = 0 \iff x(2x + 1) = 0,$$

soit $x = 0$ ou $x = -\dfrac{1}{2}$, deux valeurs de $I$. On calcule les ordonnées :

$$f(0) = 1, \qquad f\left(-\dfrac{1}{2}\right) = \dfrac{1}{4} - \dfrac{1}{2} + 1 + \ln\dfrac{1}{2} = \dfrac{3}{4} - \ln 2 \approx 0{,}057.$$

Conclusion : les points cherchés sont $(0 ; 1)$ et $\left(-\dfrac{1}{2} ; \dfrac{3}{4} - \ln 2\right)$.

**b)** On remarque que $x^2 - x + 1 + \ln(x + 1) = f(x) - 2x$. On pose $h(x) = f(x) - 2x$ sur $I$ ; l'équation s'écrit $h(x) = k$, et son nombre de solutions est le nombre de points d'intersection de la courbe de $h$ avec la droite horizontale $y = k$.

$h$ est dérivable et, d'après la question précédente,

$$h'(x) = g(x) - 2 = \dfrac{2x^2 + x}{x + 1} = \dfrac{x(2x + 1)}{x + 1},$$

du signe de $x(2x + 1)$ puisque $x + 1 > 0$ : positif sur $\left]-1 ; -\dfrac{1}{2}\right[$, négatif sur $\left]-\dfrac{1}{2} ; 0\right[$, positif sur $]0 ; +\infty[$.

Valeurs utiles : $h\left(-\dfrac{1}{2}\right) = \dfrac{3}{4} - \ln 2 + 1 = \dfrac{7}{4} - \ln 2 \approx 1{,}057$ (maximum local), $h(0) = 1$ (minimum local) ; $\lim\limits_{x \to -1^+} h(x) = -\infty$ et $\lim\limits_{x \to +\infty} h(x) = +\infty$ (car $h(x) = x^2 - x + 1 + \ln(x + 1)$).

| $x$ | $-1$ | | $-\frac{1}{2}$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $h'(x)$ | | $+$ | $0$ | $-$ | $0$ | $+$ | |
| $h(x)$ | $-\infty$ | $\nearrow$ | $\frac{7}{4} - \ln 2$ | $\searrow$ | $1$ | $\nearrow$ | $+\infty$ |

En appliquant le théorème de la bijection sur chacun des trois intervalles de monotonie :

- $k < 1$ : **1 solution** ;
- $k = 1$ : **2 solutions** ;
- $1 < k < \dfrac{7}{4} - \ln 2$ : **3 solutions** ;
- $k = \dfrac{7}{4} - \ln 2$ : **2 solutions** ;
- $k > \dfrac{7}{4} - \ln 2$ : **1 solution**.

**c)** On trace d'abord l'asymptote $x = -1$, puis $(C)$ en plaçant les points $(0 ; 1)$, $(\alpha ; 0)$ avec $\alpha \approx -0{,}53$, $(\beta ; \beta)$ avec $\beta \approx -0{,}81$, et les tangentes de coefficient $2$ trouvées en 4. a). On obtient $(C')$ par symétrie par rapport à la droite $y = x$ : elle admet l'asymptote horizontale $y = -1$ et passe par $(1 ; 0)$ et $(0 ; \alpha)$.

**5. a)** Le domaine est limité par $(C)$, $(C')$ et les axes ; ses sommets sont $(\beta ; \beta)$, $(\alpha ; 0)$, $O$ et $(0 ; \alpha)$. Comme $(C)$ et $(C')$ sont symétriques par rapport à $y = x$, et les deux axes aussi, le domaine est symétrique par rapport à $y = x$ : son aire est le double de celle de sa partie située au-dessus de la droite $y = x$.

Cette partie se découpe en deux morceaux :

- pour $x \in [\beta ; \alpha]$, entre la droite $y = x$ et $(C)$, avec $f(x) - x = x^2 + 1 + \ln(x + 1) \geq 0$ (car $h$ croissante et $h(\beta) = 0$) : aire $\displaystyle\int_\beta^\alpha \left(x^2 + 1 + \ln(x + 1)\right)dx$ ;
- pour $x \in [\alpha ; 0]$, entre la droite $y = x$ et l'axe $(Ox)$ : aire $\displaystyle\int_\alpha^0 (-x)\,dx = \dfrac{\alpha^2}{2}$.

Donc

$$\mathcal{A} = 2\left[\int_\beta^\alpha\left(x^2 + 1 + \ln(x + 1)\right)dx + \dfrac{\alpha^2}{2}\right] = \alpha^2 + \int_\beta^\alpha\left(2x^2 + 2 + 2\ln(x + 1)\right)dx.$$

Conclusion : $\mathcal{A} = \alpha^2 + \displaystyle\int_\beta^\alpha \left(2x^2 + 2 + 2\ln(x + 1)\right)dx$.

**b)** *Primitive de $\ln(x + 1)$.* Par parties, avec $u = \ln(x + 1)$, $u' = \dfrac{1}{x + 1}$, $v' = 1$, $v = x + 1$ :

$$\int \ln(x + 1)\,dx = (x + 1)\ln(x + 1) - \int 1\,dx = (x + 1)\ln(x + 1) - x.$$

Une primitive de $2x^2 + 2 + 2\ln(x + 1)$ est donc $\dfrac{2}{3}x^3 + 2x + 2(x + 1)\ln(x + 1) - 2x = \dfrac{2}{3}x^3 + 2(x + 1)\ln(x + 1)$.

*Élimination des logarithmes.* $f(\alpha) = 0$ donne $\ln(\alpha + 1) = -(\alpha^2 + \alpha + 1)$, et $f(\beta) = \beta$ donne $\ln(\beta + 1) = -(\beta^2 + 1)$. D'où

$$2(\alpha + 1)\ln(\alpha + 1) = -2(\alpha^3 + 2\alpha^2 + 2\alpha + 1), \qquad 2(\beta + 1)\ln(\beta + 1) = -2(\beta^3 + \beta^2 + \beta + 1).$$

*Calcul.* En reportant et en ajoutant $\alpha^2$ :

$$\mathcal{A} = \alpha^2 + \dfrac{2}{3}\alpha^3 - 2(\alpha^3 + 2\alpha^2 + 2\alpha + 1) - \dfrac{2}{3}\beta^3 + 2(\beta^3 + \beta^2 + \beta + 1).$$

Conclusion :

$$\mathcal{A} = -\dfrac{4}{3}\alpha^3 - 3\alpha^2 - 4\alpha + \dfrac{4}{3}\beta^3 + 2\beta^2 + 2\beta \quad (\text{cm}^2), \qquad \mathcal{A} \approx 0{,}457\ \text{cm}^2.$$
