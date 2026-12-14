**1. a)** En $0^+$, $\dfrac{1}{x} \to +\infty$ et $\ln x \to -\infty$ : forme indéterminée. On réduit au même dénominateur pour utiliser la limite connue $\lim\limits_{x \to 0^+} x\ln x = 0$.

$f(x) = \dfrac{1 + x\ln x}{x}$ et $\lim\limits_{x \to 0^+} x\ln x = 0$, donc le numérateur tend vers $1$ ; le dénominateur tend vers $0^+$, d'où $\lim\limits_{x \to 0^+} f(x) = +\infty$.

Conclusion : la droite d'équation $x = 0$ (l'axe des ordonnées) est **asymptote verticale** à $(C)$.

**b)** Pas de forme indéterminée en $+\infty$ : on additionne les limites. Pour l'écart avec $\ln$, on simplifie d'abord la différence.

$\lim\limits_{x \to +\infty} \dfrac{1}{x} = 0$ et $\lim\limits_{x \to +\infty} \ln x = +\infty$, donc $\lim\limits_{x \to +\infty} f(x) = +\infty$.

$f(x) - \ln x = \dfrac{1}{x}$, donc $\lim\limits_{x \to +\infty} \big(f(x) - \ln x\big) = 0$.

Conclusion : les courbes $(C)$ et $\Gamma$ sont **asymptotes** en $+\infty$, et $(C)$ est au-dessus de $\Gamma$ (car $\dfrac{1}{x} > 0$).

**2. a)** $f$ est dérivable sur $]0;+\infty[$ comme somme de fonctions dérivables ; $\left(\dfrac{1}{x}\right)' = -\dfrac{1}{x^2}$ et $(\ln x)' = \dfrac{1}{x}$.

On met au même dénominateur $x^2$ :
$$f'(x) = -\dfrac{1}{x^2} + \dfrac{1}{x} = \dfrac{-1 + x}{x^2}.$$

Conclusion : $f'(x) = -\dfrac{1}{x^2} + \dfrac{1}{x} = \dfrac{x - 1}{x^2}$.

**b)** Le dénominateur $x^2$ est strictement positif, donc $f'(x)$ a le signe de $x - 1$ : négatif sur $]0;1[$, nul en $1$, positif sur $]1;+\infty[$.

$f'(x)$ a le signe de $x - 1$ ; $f(1) = \dfrac{1}{1} + \ln 1 = 1$.

Conclusion :

| $x$ | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | ‖ | $-$ | $0$ | $+$ | |
| $f(x)$ | ‖ $+\infty$ | ↘ | $1$ | ↗ | $+\infty$ |

**3. a)** On utilise la dérivée de $\ln$ et ses limites de référence : $\lim\limits_{x \to 0^+}\ln x = -\infty$, $\lim\limits_{x \to +\infty}\ln x = +\infty$.

Conclusion : $\ln'(x) = \dfrac{1}{x} > 0$ : $\ln$ est strictement croissante sur $]0;+\infty[$, de $-\infty$ (en $0^+$) à $+\infty$, et $\ln 1 = 0$.

**b)** On place les points remarquables et on respecte asymptotes et position relative trouvées au 1.

Conclusion : $(C)$ a pour minimum le point $(1;1)$, l'asymptote $x = 0$ et se rapproche de $\Gamma$ par-dessus en $+\infty$. $\Gamma$ passe par $(1;0)$ et $(e;1)$.

**4. a)** Théorème de la bijection : une fonction continue et strictement monotone sur un intervalle réalise une bijection sur l'intervalle image, délimité par ses limites aux bornes.

D'après le tableau, sur $I = ]1;+\infty[$, $h$ est continue et strictement croissante, donc elle réalise une bijection de $I$ sur
$$J = \left]\lim\limits_{x \to 1^+} h(x) ; \lim\limits_{x \to +\infty} h(x)\right[ = ]1;+\infty[.$$

Conclusion : $h$ est une bijection de $I$ sur $J = ]1;+\infty[$.

**b)** La courbe de $h^{-1}$ est la symétrique de celle de $h$ par rapport à la droite $y = x$ ; une tangente horizontale devient une tangente verticale.

$f'(1) = 0$ : $(C)$ a une tangente horizontale au point $(1;1)$. Par symétrie par rapport à $y = x$, $(C')$ a au point $(1;1)$ une (demi-)tangente **verticale**, d'équation $x = 1$.

Conclusion : $(C')$ est définie pour $x \in J = ]1;+\infty[$ : elle est entièrement **à droite** de cette tangente.

**c)** On trace la droite $y = x$ et on reporte, point par point, les symétriques de quelques points de $(C)$ pour $x > 1$ (par exemple $(e;1 + e^{-1})$ donne $(1 + e^{-1};e)$).

Conclusion : $(C')$ est la symétrique de la partie de $(C)$ située sur $]1;+\infty[$ par rapport à la droite $y = x$.

**5. a)** Intégration par parties : $\displaystyle\int_a^b u v' = \big[uv\big]_a^b - \int_a^b u' v$. On choisit $u = \ln x$ (qui se simplifie en dérivant).

Par parties, avec $u = \ln x$ et $v' = 1$ ($u' = \dfrac{1}{x}$, $v = x$) :
$$A = \big[x\ln x\big]_1^e - \int_1^e 1\,dx = (e \times 1 - 0) - (e - 1) = 1.$$

Conclusion : $A = 1$.

**b)** L'aire entre une courbe positive et l'axe des abscisses est l'intégrale de la fonction, exprimée en unités d'aire (ici $1$ u.a. $= 1\ \text{cm}^2$).

Sur $[1;e]$, $f(x) \ge 1 > 0$ (minimum $1$ en $x = 1$), donc
$$S = \int_1^e \left(\dfrac{1}{x} + \ln x\right)dx = \big[\ln x\big]_1^e + A = 1 + 1 = 2 \text{ u.a.} = 2 \text{ cm}^2.$$

Conclusion : $S = 2\ \text{cm}^2$.
