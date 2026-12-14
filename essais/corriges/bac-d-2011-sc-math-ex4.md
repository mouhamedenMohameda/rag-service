**1.** On utilise les limites de référence de $\ln$ ; pour $\dfrac{f(x)}{x}$, on sépare la fraction et on utilise $\lim\limits_{x \to +\infty}\dfrac{\ln x}{x} = 0$. Si $\dfrac{f(x)}{x} \to a$ et $f(x) - ax \to +\infty$, la courbe a une branche parabolique de direction $y = ax$.

$\lim\limits_{x \to 0^+} \ln x = -\infty$ et $2x - 1 \to -1$, donc $\lim\limits_{x \to 0^+} f(x) = -\infty$ : la droite $x = 0$ est **asymptote verticale**.

$\lim\limits_{x \to +\infty} f(x) = +\infty$ et $\dfrac{f(x)}{x} = 2 - \dfrac{1}{x} + \dfrac{\ln x}{x}$, donc $\lim\limits_{x \to +\infty} \dfrac{f(x)}{x} = 2$.

Conclusion : de plus $f(x) - 2x = -1 + \ln x \to +\infty$ : $(C)$ a en $+\infty$ une **branche parabolique de direction la droite $y = 2x$**.

**2. a)** On dérive terme à terme : $(2x - 1)' = 2$ et $(\ln x)' = \dfrac{1}{x}$.

$f'(x) = 2 + \dfrac{1}{x} > 0$ sur $]0;+\infty[$ (somme de deux nombres positifs).

Conclusion :

| $x$ | $0$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | ‖ | $+$ | |
| $f(x)$ | ‖ $-\infty$ | ↗ | $+\infty$ |

**b)** Théorème de la bijection : une fonction continue et strictement monotone sur un intervalle réalise une bijection sur l'intervalle délimité par ses limites aux bornes.

Conclusion : $f$ est continue et strictement croissante sur $]0;+\infty[$ : elle réalise une bijection de $]0;+\infty[$ sur $J = \mathbb{R}$.

**c)** La réciproque est définie sur $J$, a le même sens de variation que $f$, et les limites s'échangent.

Conclusion : $f^{-1}$ est définie sur $\mathbb{R}$, strictement croissante (même sens que $f$), à valeurs dans $]0;+\infty[$.

| $x$ | $-\infty$ | | $+\infty$ |
|---|---|---|---|
| $f^{-1}(x)$ | $0$ | ↗ | $+\infty$ |

**3.** $0$ a un unique antécédent par la bijection $f$ ; pour l'encadrer, on calcule $f(0{,}6)$ et $f(0{,}7)$ et on vérifie qu'ils sont de signes contraires.

$0 \in J$ : l'équation $f(x) = 0$ a une unique solution $\alpha$.

$f(0{,}6) = 0{,}2 + \ln 0{,}6 \approx -0{,}31 < 0$ et $f(0{,}7) = 0{,}4 + \ln 0{,}7 \approx 0{,}04 > 0$. Comme $f$ est croissante, $f(0{,}6) < f(\alpha) < f(0{,}7)$.

Conclusion : $0{,}6 < \alpha < 0{,}7$ ($\alpha \approx 0{,}687$).

**4. a)** Deux droites sont parallèles si elles ont le même coefficient directeur ; celui de la tangente au point d'abscisse $x$ est $f'(x)$.

Tangente parallèle à $y = 3x \iff f'(x) = 3 \iff \dfrac{1}{x} = 1 \iff x = 1$.

$f(1) = 2 - 1 + 0 = 1$ ; tangente : $y = 3(x - 1) + 1 = 3x - 2$.

Conclusion : c'est le point $(1;1)$, où la tangente a pour équation $y = 3x - 2$.

**b)** On utilise tous les éléments trouvés : asymptote, point d'intersection avec l'axe, tangente et branche infinie.

Conclusion : on trace l'asymptote $x = 0$, les points $(\alpha;0)$ et $(1;1)$ avec la tangente $y = 3x - 2$, et la branche parabolique de direction $y = 2x$.

**5. a)** Intégration par parties : $\displaystyle\int_a^b u v' = \big[uv\big]_a^b - \int_a^b u' v$. On choisit $u = \ln t$, qui se simplifie en dérivant, puis on utilise $f(\alpha) = 0$.

Par parties, avec $u = \ln t$ et $v' = 1$ ($u' = \dfrac{1}{t}$, $v = t$) :
$$\int_\alpha^1 \ln t\,dt = \big[t\ln t\big]_\alpha^1 - \int_\alpha^1 dt = -\alpha\ln\alpha - (1 - \alpha) = \alpha - 1 - \alpha\ln\alpha.$$

Conclusion : comme $f(\alpha) = 0$, $\ln\alpha = 1 - 2\alpha$, d'où $\displaystyle\int_\alpha^1 \ln t\,dt = \alpha - 1 - \alpha(1 - 2\alpha) = 2\alpha^2 - 1$.

**b)** L'aire entre une courbe positive et l'axe des abscisses est l'intégrale de la fonction ; on sépare $f(x) = (2x - 1) + \ln x$ par linéarité.

Sur $[\alpha;1]$, $f(x) \ge 0$ ($f$ croissante, $f(\alpha) = 0$), donc l'aire vaut
$$\int_\alpha^1 (2x - 1)\,dx + \int_\alpha^1 \ln x\,dx = \big[x^2 - x\big]_\alpha^1 + 2\alpha^2 - 1 = (\alpha - \alpha^2) + 2\alpha^2 - 1 = \alpha^2 + \alpha - 1 \text{ cm}^2.$$

Conclusion : l'aire vaut $\alpha^2 + \alpha - 1$ cm² (numériquement, environ $0{,}16$ cm²).

**6. a)** On cherche à écrire $g$ à l'aide de $f$ : une composée de deux fonctions strictement croissantes est strictement croissante.

Pour tout réel $x$ : $f(e^x) = 2e^x - 1 + \ln(e^x) = 2e^x - 1 + x = g(x)$, donc $g = f \circ \exp$.

$\exp$ est strictement croissante de $\mathbb{R}$ sur $]0;+\infty[$, et $f$ est strictement croissante sur $]0;+\infty[$ : $g$ est strictement croissante sur $\mathbb{R}$.

$\lim\limits_{x \to -\infty} g(x) = \lim\limits_{X \to 0^+} f(X) = -\infty$ et $\lim\limits_{x \to +\infty} g(x) = \lim\limits_{X \to +\infty} f(X) = +\infty$.

Conclusion :

| $x$ | $-\infty$ | | $+\infty$ |
|---|---|---|---|
| $g(x)$ | $-\infty$ | ↗ | $+\infty$ |

**b)** Si $g(x) - (ax + b) \to 0$, la droite $y = ax + b$ est asymptote oblique ; le signe de la différence donne la position.

Conclusion : $g(x) - (x - 1) = 2e^x \to 0$ en $-\infty$ : la droite $y = x - 1$ est **asymptote oblique** à $\Gamma$ en $-\infty$, et $\Gamma$ est au-dessus ($2e^x > 0$).

**c)** On sépare la fraction et on utilise la croissance comparée $\lim\limits_{x \to +\infty}\dfrac{e^x}{x} = +\infty$.

Conclusion : $\dfrac{g(x)}{x} = 1 - \dfrac{1}{x} + 2\dfrac{e^x}{x} \to +\infty$ en $+\infty$ : **branche parabolique de direction $(Oy)$**.

**d)** On utilise $g = f \circ \exp$ et le fait que $\alpha$ est l'unique solution de $f(X) = 0$.

$g(x) = 0 \iff f(e^x) = 0 \iff e^x = \alpha \iff x = \ln\alpha$.

Conclusion : le point d'intersection a pour abscisse $\ln\alpha = 1 - 2\alpha \approx -0{,}37$.

**e)** On rassemble l'asymptote, la branche infinie et deux points.

Conclusion : on trace l'asymptote $y = x - 1$, le point $(\ln\alpha;0)$ et le point $(0;g(0)) = (0;1)$, avec la branche parabolique verticale en $+\infty$.
