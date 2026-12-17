**1. a)** On étudie chaque terme en $+\infty$ ; pour $\dfrac{f(x)}{x}$, on fait apparaître la limite de référence $\lim\limits_{X \to +\infty} \dfrac{\ln X}{X} = 0$ avec $X = x + 1$.

$\dfrac{2x + 1}{x + 1} \to 2$ et $\ln(x + 1) \to +\infty$, donc $\lim\limits_{x \to +\infty} f(x) = -\infty$.

$$\dfrac{f(x)}{x} = \dfrac{2x + 1}{x(x + 1)} - \dfrac{\ln(x + 1)}{x + 1} \times \dfrac{x + 1}{x}.$$
Le premier terme tend vers $0$, $\dfrac{\ln(x + 1)}{x + 1} \to 0$ et $\dfrac{x + 1}{x} \to 1$, donc $\dfrac{f(x)}{x} \to 0$.

Conclusion : $\lim\limits_{x \to +\infty} f(x) = -\infty$ et $\lim\limits_{x \to +\infty} \dfrac{f(x)}{x} = 0$ : $(C)$ a en $+\infty$ une **branche parabolique de direction $(Ox)$**.

**b)** En $-1^+$, la forme « $\dfrac{-1}{0^+} - (-\infty)$ » est indéterminée. On réduit au même dénominateur et on utilise la limite de référence $\lim\limits_{X \to 0^+} X\ln X = 0$ avec $X = x + 1$.

$$f(x) = \dfrac{2x + 1 - (x + 1)\ln(x + 1)}{x + 1}.$$
Quand $x \to -1^+$ : $(x + 1)\ln(x + 1) \to 0$, donc le numérateur tend vers $-1$, et le dénominateur tend vers $0^+$.

Conclusion : $\lim\limits_{x \to -1^+} f(x) = -\infty$ : la droite $x = -1$ est **asymptote verticale** à $(C)$.

**2. a)** On simplifie d'abord la fraction pour dériver plus vite, puis on utilise $(\ln u)' = \dfrac{u'}{u}$. Une tangente est horizontale au point où la dérivée s'annule.

$\dfrac{2x + 1}{x + 1} = 2 - \dfrac{1}{x + 1}$, donc
$$f'(x) = \dfrac{1}{(x + 1)^2} - \dfrac{1}{x + 1} = \dfrac{1 - (x + 1)}{(x + 1)^2} = \dfrac{-x}{(x + 1)^2}.$$

$f'(0) = 0$ et $f(0) = \dfrac{1}{1} - \ln 1 = 1$.

Conclusion : $(C)$ a au point $(0;1)$ une tangente horizontale d'équation $y = 1$.

**b)** Le dénominateur $(x + 1)^2$ est strictement positif, donc $f'(x)$ a le signe de $-x$.

Conclusion :

| $x$ | $-1$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | ‖ | $+$ | $0$ | $-$ | |
| $f(x)$ | ‖ $-\infty$ | ↗ | $1$ | ↘ | $-\infty$ |

**3. a)** On dérive $f'$ avec la formule du quotient. Un point d'inflexion correspond à une valeur où $f''$ s'annule en changeant de signe.

$$f''(x) = \dfrac{-(x + 1)^2 + 2x(x + 1)}{(x + 1)^4} = \dfrac{(x + 1)(-x - 1 + 2x)}{(x + 1)^4} = \dfrac{x - 1}{(x + 1)^3}.$$

Sur $]-1;+\infty[$, $(x + 1)^3 > 0$, donc $f''(x)$ a le signe de $x - 1$ : négatif avant $1$, positif après.

$f(1) = \dfrac{3}{2} - \ln 2 \approx 0{,}81$.

Conclusion : $f''$ s'annule en $1$ en changeant de signe : $(C)$ a donc un point d'inflexion $A\left(1;\dfrac{3}{2} - \ln 2\right)$, avec $\dfrac{3}{2} - \ln 2 \approx 0{,}81$.

**b)** La tangente au point d'abscisse $1$ a pour équation $y = f'(1)(x - 1) + f(1)$.

$f'(1) = \dfrac{-1}{2^2} = -\dfrac{1}{4}$, donc
$$(T) : y = -\dfrac{1}{4}(x - 1) + \dfrac{3}{2} - \ln 2 = -\dfrac{1}{4}x + \dfrac{7}{4} - \ln 2.$$

Conclusion : $(T) : y = -\dfrac{1}{4}x + \dfrac{7}{4} - \ln 2$.

**4. a)** On applique le théorème de la bijection : une fonction continue et strictement monotone sur un intervalle réalise une bijection de cet intervalle sur l'intervalle image.

Sur $I = [0;+\infty[$, $g$ est continue et strictement décroissante (car $f'(x) < 0$ pour $x > 0$), avec $g(0) = 1$ et $\lim\limits_{x \to +\infty} g(x) = -\infty$.

Conclusion : $g$ réalise une bijection de $I$ sur $J = ]-\infty;1]$.

**b)** La réciproque d'une bijection strictement décroissante est strictement décroissante, et on échange les rôles des valeurs de départ et d'arrivée.

$g^{-1}$ est définie sur $]-\infty;1]$, strictement décroissante (même sens que $g$), de $+\infty$ (en $-\infty$) à $g^{-1}(1) = 0$.

Conclusion :

| $x$ | $-\infty$ | | $1$ |
|---|---|---|---|
| $g^{-1}(x)$ | $+\infty$ | ↘ | $0$ |

**c)** On utilise la formule $\left(g^{-1}\right)'(y_0) = \dfrac{1}{g'(x_0)}$, où $y_0 = g(x_0)$ et $g'(x_0) \neq 0$. Il faut donc reconnaître $\dfrac{3 - 2\ln 2}{2}$ comme une image par $g$.

$\dfrac{3 - 2\ln 2}{2} = \dfrac{3}{2} - \ln 2 = g(1)$ et $g'(1) = -\dfrac{1}{4} \neq 0$, donc
$$\left(g^{-1}\right)'\left(\dfrac{3 - 2\ln 2}{2}\right) = \dfrac{1}{g'(1)} = -4.$$

Conclusion : $\left(g^{-1}\right)'\left(\dfrac{3 - 2\ln 2}{2}\right) = -4$.

**5. a)** On applique le théorème de la bijection sur chacun des deux intervalles de monotonie : $0$ est atteint une fois sur chacun car le maximum vaut $1 > 0$. Puis on encadre par changement de signe.

Sur $]-1;0]$, $f$ est continue, strictement croissante de $-\infty$ à $1$ : une seule solution $\alpha$. Sur $[0;+\infty[$, $f$ est strictement décroissante de $1$ à $-\infty$ : une seule solution $\beta$.

$f(-0{,}7) = -\dfrac{0{,}4}{0{,}3} - \ln 0{,}3 \approx -0{,}13 < 0$ et $f(-0{,}6) = -\dfrac{0{,}2}{0{,}4} - \ln 0{,}4 \approx 0{,}42 > 0$, donc $-0{,}7 < \alpha < -0{,}6$.

$f(5{,}3) \approx 0{,}0007 > 0$ et $f(5{,}4) \approx -0{,}01 < 0$, donc $5{,}3 < \beta < 5{,}4$.

Conclusion : l'équation $f(x) = 0$ a exactement deux solutions, avec $-0{,}7 < \alpha < -0{,}6$ et $5{,}3 < \beta < 5{,}4$.

**b)** On rassemble les éléments trouvés pour le tracé.

Conclusion : les points d'intersection avec les axes sont $(0;1)$, $(\alpha;0)$ et $(\beta;0)$. On place aussi le point d'inflexion $A(1;0{,}81)$, les tangentes $y = 1$ et $(T)$, et l'asymptote $x = -1$.

**c)** Dans un repère orthonormé, la courbe de la réciproque est la symétrique de celle de la fonction par rapport à la droite $y = x$.

Conclusion : $(C')$ est la symétrique, par rapport à la droite $y = x$, de la partie de $(C)$ d'abscisses $x \ge 0$. Elle passe par $(1;0)$ et $(0;\beta)$.

**6. a)** Toute fonction continue sur un intervalle admet des primitives sur cet intervalle.

Conclusion : $f$ est continue sur $]-1;+\infty[$ (somme d'une fonction rationnelle et d'un logarithme définis sur cet intervalle), donc elle y admet des primitives.

**b)** $F$ est une primitive de $f$ si $F' = f$. On dérive $F$ (le produit $(x + b)\ln(x + 1)$ avec $(uv)' = u'v + uv'$), puis on identifie les coefficients.

$$F'(x) = a - \ln(x + 1) - \dfrac{x + b}{x + 1}.$$

$F' = f \iff a - \dfrac{x + b}{x + 1} = \dfrac{2x + 1}{x + 1} \iff a(x + 1) - x - b = 2x + 1$ pour tout $x$, soit $a - 1 = 2$ et $a - b = 1$.

D'où $a = 3$ et $b = 2$ :
$$F(x) = 3x - (x + 2)\ln(x + 1).$$

Conclusion : $a = 3$, $b = 2$ et $F(x) = 3x - (x + 2)\ln(x + 1)$.

**c)** L'aire entre la courbe et l'axe des abscisses sur $[0;\beta]$ est $\displaystyle\int_0^{\beta} f(x)\,dx$ si $f \ge 0$ sur cet intervalle. Pour simplifier, on utilise que $\beta$ est solution de $f(x) = 0$.

Sur $[0;\beta]$, $f$ décroît de $1$ à $0$, donc $f \ge 0$ et l'aire vaut
$$\mathcal{A} = F(\beta) - F(0) = 3\beta - (\beta + 2)\ln(\beta + 1) \text{ cm}^2.$$

Comme $f(\beta) = 0$, $\ln(\beta + 1) = \dfrac{2\beta + 1}{\beta + 1}$, d'où $\mathcal{A} = 3\beta - \dfrac{(\beta + 2)(2\beta + 1)}{\beta + 1}$.

Conclusion : avec $\beta \approx 5{,}305$ : $\mathcal{A} \approx 2{,}46$ cm².
