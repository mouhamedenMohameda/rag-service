**1. a)** Quand $x \to +\infty$, l'exposant $-2x - 1 \to -\infty$, donc $e^{-2x-1} \to 0$. Une droite $y = ax + b$ est asymptote si $f(x) - (ax + b) \to 0$ ; le signe de cette différence donne la position.

$\lim\limits_{x \to +\infty} e^{-2x-1} = 0$ et $3x - 1 \to +\infty$, donc $\lim\limits_{x \to +\infty} f(x) = +\infty$ et $\lim\limits_{x \to +\infty} \big(f(x) - (3x - 1)\big) = \lim\limits_{x \to +\infty} e^{-2x-1} = 0$.

Conclusion : la droite $(D) : y = 3x - 1$ est **asymptote oblique** à $(C)$ en $+\infty$, et $(C)$ est au-dessus de $(D)$ (car $e^{-2x-1} > 0$).

**b)** Quand $x \to -\infty$, l'exposant $-2x - 1 \to +\infty$. Pour $\dfrac{f(x)}{x}$, on sépare la fraction : le terme exponentiel l'emporte.

$\lim\limits_{x \to -\infty} e^{-2x-1} = +\infty$, et $3x - 1 \to -\infty$ ; l'exponentielle l'emporte (croissance comparée, avec $X = -2x - 1$), donc $\lim\limits_{x \to -\infty} f(x) = +\infty$.

$\dfrac{f(x)}{x} = \dfrac{e^{-2x-1}}{x} + 3 - \dfrac{1}{x}$, et $\dfrac{e^{-2x-1}}{x} \to -\infty$ (numérateur $\to +\infty$, $x \to -\infty$).

Conclusion : $\lim\limits_{x \to -\infty} \dfrac{f(x)}{x} = -\infty$ : **branche parabolique de direction $(Oy)$** en $-\infty$.

**2. a)** On dérive avec $(e^u)' = u'e^u$, où $u = -2x - 1$, $u' = -2$ ; puis on résout $f'(x) > 0$ en appliquant $\ln$, qui est croissante.

$f'(x) = -2e^{-2x-1} + 3$.

$f'(x) > 0 \iff e^{-2x-1} < \dfrac{3}{2} \iff -2x - 1 < \ln\dfrac{3}{2} \iff x > x_0$, avec $x_0 = -\dfrac{1 + \ln\frac{3}{2}}{2} \approx -0{,}70$.

Conclusion : $f'$ est négative sur $]-\infty;x_0[$, nulle en $x_0$, positive sur $]x_0;+\infty[$.

**b)** On calcule le minimum $f(x_0)$ en utilisant $e^{-2x_0-1} = \dfrac{3}{2}$ (car $f'(x_0) = 0$).

$f(x_0) = \dfrac{3}{2} + 3x_0 - 1 = -1 - \dfrac{3}{2}\ln\dfrac{3}{2} \approx -1{,}61$.

Conclusion :

| $x$ | $-\infty$ | | $x_0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $+\infty$ | ↘ | $f(x_0) \approx -1{,}61$ | ↗ | $+\infty$ |

**3. a)** On applique le théorème de la bijection sur chacun des deux intervalles où $f$ est monotone ($0$ est atteint une fois sur chacun car $f(x_0) < 0$), puis on encadre par changement de signe.

Sur $]-\infty;x_0]$, $f$ est continue et strictement décroissante de $+\infty$ à $f(x_0) < 0$ : l'équation $f(x) = 0$ a une unique solution $\alpha$. De même sur $[x_0;+\infty[$, elle a une unique solution $\beta$. Il y a donc exactement deux solutions.

$f(-1{,}3) = e^{1{,}6} - 4{,}9 \approx 0{,}05 > 0$ et $f(-1{,}2) = e^{1{,}4} - 4{,}6 \approx -0{,}54 < 0$, donc $-1{,}3 < \alpha < -1{,}2$.

$f(0{,}2) = e^{-1{,}4} - 0{,}4 \approx -0{,}15 < 0$ et $f(0{,}3) = e^{-1{,}6} - 0{,}1 \approx 0{,}10 > 0$, donc $0{,}2 < \beta < 0{,}3$.

Conclusion : exactement deux solutions, avec $-1{,}3 < \alpha < -1{,}2$ et $0{,}2 < \beta < 0{,}3$.

**b)** On rassemble les éléments trouvés pour le tracé.

Conclusion : on trace l'asymptote $y = 3x - 1$, le minimum $(x_0;f(x_0))$, les points $(\alpha;0)$, $(\beta;0)$ et $(0;e^{-1} - 1) \approx (0;-0{,}63)$, et la branche parabolique verticale en $-\infty$.

**4) a)** Une suite à termes strictement positifs est géométrique si le quotient $\dfrac{U_{n+1}}{U_n}$ est constant ; elle décroît si cette raison est comprise entre $0$ et $1$.

$\dfrac{U_{n+1}}{U_n} = \dfrac{e^{-2n-3}}{e^{-2n-1}} = e^{-2n-3+2n+1} = e^{-2}$.

Conclusion : $(U_n)$ est géométrique de raison $e^{-2}$ et de premier terme $U_0 = e^{-1} > 0$. Comme $0 < e^{-2} < 1$, elle est **décroissante**.

**b)** Une suite est arithmétique si la différence $V_{n+1} - V_n$ est constante ; elle croît si cette raison est positive.

$V_{n+1} - V_n = 3(n + 1) - 1 - (3n - 1) = 3$.

Conclusion : $(V_n)$ est arithmétique de raison $3 > 0$, donc **croissante**.

**c)** Deux suites sont adjacentes si l'une croît, l'autre décroît, et si leur différence tend vers $0$.

Conclusion : non. Pour être adjacentes, il faudrait que $V_n - U_n$ tende vers $0$. Or $\lim\limits_{n \to +\infty} U_n = 0$ et $\lim\limits_{n \to +\infty} V_n = +\infty$, donc $V_n - U_n \to +\infty$.

**5) a)** On remarque que $f(k) = U_k + V_k$, puis on utilise les formules de somme : géométrique $U_0\dfrac{1 - q^{n+1}}{1 - q}$ et arithmétique $(n + 1)\dfrac{V_0 + V_n}{2}$, avec $V_0 = -1$ et $V_n = 3n - 1$.

$f(k) = U_k + V_k$, donc
$$S_n = \sum_{k=0}^{n} U_k + \sum_{k=0}^{n} V_k = e^{-1}\,\dfrac{1 - e^{-2(n+1)}}{1 - e^{-2}} + \dfrac{(n + 1)(3n - 2)}{2}.$$

Conclusion : $S_n = e^{-1}\,\dfrac{1 - e^{-2(n+1)}}{1 - e^{-2}} + \dfrac{(n + 1)(3n - 2)}{2}$.

**b)** On étudie chaque morceau : $e^{-2(n+1)} \to 0$, et le terme polynomial se comporte comme $\dfrac{3n^2}{2}$.

Le premier terme tend vers $\dfrac{e^{-1}}{1 - e^{-2}}$ et le second vers $+\infty$ : $\lim\limits_{n \to +\infty} S_n = +\infty$.

$\dfrac{S_n}{n^2} = \dfrac{1}{n^2} \times (\text{terme borné}) + \dfrac{(n + 1)(3n - 2)}{2n^2}$, et $\dfrac{(n + 1)(3n - 2)}{2n^2} = \dfrac{3n^2 + n - 2}{2n^2} \to \dfrac{3}{2}$.

Conclusion : $\lim\limits_{n \to +\infty} S_n = +\infty$ et $\lim\limits_{n \to +\infty} \dfrac{S_n}{n^2} = \dfrac{3}{2}$.
