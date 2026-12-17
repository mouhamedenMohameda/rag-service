**1° a)** On utilise $\lim\limits_{x \to +\infty} e^{-x} = 0$ : la limite de $f$ est alors celle de $x - 2$, et la différence $f(x) - (x - 2)$ se réduit à $e^{-x}$.
$$f(x) - (x - 2) = x - 2 + e^{-x} - x + 2 = e^{-x}, \qquad \lim\limits_{x \to +\infty} (x - 2) = +\infty$$

Conclusion : $\lim\limits_{x \to +\infty} e^{-x} = 0$, donc $\lim\limits_{x \to +\infty} f(x) = +\infty$ et $\lim\limits_{x \to +\infty}\big(f(x) - (x - 2)\big) = \lim\limits_{x \to +\infty} e^{-x} = 0$.

**b)** Une droite $y = ax + b$ est asymptote en $+\infty$ quand $f(x) - (ax + b) \to 0$. Pour la position relative, on étudie le signe de cette différence.
$$e^{-x} > 0 \text{ pour tout réel } x$$

Conclusion : $(\Delta) : y = x - 2$ est **asymptote oblique** à $(C)$ en $+\infty$. Comme $f(x) - (x - 2) = e^{-x} > 0$, $(C)$ est toujours **au-dessus** de $(\Delta)$.

**2° a)** On réduit au même dénominateur $e^x$ en écrivant $e^{-x} = \dfrac{1}{e^x}$. Pour $\dfrac{f(x)}{x}$ ($x \neq 0$), on divise chaque terme par $x$.
$$x - 2 = \dfrac{(x - 2)e^x}{e^x}, \qquad \dfrac{x - 2 + e^{-x}}{x} = \dfrac{x}{x} - \dfrac{2}{x} + \dfrac{e^{-x}}{x}$$

Conclusion : $f(x) = \dfrac{(x - 2)e^x + 1}{e^x} = \dfrac{xe^x - 2e^x + 1}{e^x}$, et $\dfrac{f(x)}{x} = 1 - \dfrac{2}{x} + \dfrac{e^{-x}}{x} = 1 - \dfrac{2}{x} + \dfrac{1}{xe^x}$.

**b)** En $-\infty$, on utilise les écritures du 2° a) et les limites de référence $\lim\limits_{x \to -\infty} e^x = 0$ et $\lim\limits_{x \to -\infty} xe^x = 0$. Le signe de $xe^x$ ($x < 0$, $e^x > 0$) donne le signe de l'infini.
$$\lim\limits_{x \to -\infty} \dfrac{2}{x} = 0, \qquad xe^x < 0 \text{ pour } x < 0$$

Conclusion : en $-\infty$ : $xe^x - 2e^x + 1 \to 1$ et $e^x \to 0^+$, donc $\lim\limits_{x \to -\infty} f(x) = +\infty$.

$xe^x \to 0^-$, donc $\dfrac{1}{xe^x} \to -\infty$ et $\lim\limits_{x \to -\infty} \dfrac{f(x)}{x} = -\infty$ : **branche parabolique de direction $(Oy)$** en $-\infty$.

**3°** On dérive terme à terme avec $(e^{-x})' = -e^{-x}$. Pour le signe, on utilise la croissance stricte de l'exponentielle : $e^{-x} < 1 = e^0 \iff -x < 0$.
$$(x - 2)' = 1, \qquad f(0) = 0 - 2 + e^0$$

Conclusion : $f'(x) = 1 - e^{-x}$ ; $f'(x) > 0 \iff e^{-x} < 1 \iff x > 0$. $f(0) = -1$.

| $x$ | $-\infty$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $+\infty$ | ↘ | $-1$ | ↗ | $+\infty$ |

**4° a)** On applique le théorème des valeurs intermédiaires (cas d'une fonction continue et strictement monotone) sur chacun des deux intervalles du tableau, puis on encadre $\alpha$ en calculant $f(1{,}8)$ et $f(1{,}9)$.
$$e^{-1{,}8} \approx 0{,}165, \qquad e^{-1{,}9} \approx 0{,}150$$

Conclusion : sur $]-\infty;0]$, $f$ décroît strictement de $+\infty$ à $-1$ : une solution $\beta < 0$. Sur $[0;+\infty[$, elle croît strictement de $-1$ à $+\infty$ : une solution $\alpha > 0$. Donc $\beta < \alpha$.

$f(1{,}8) = -0{,}2 + e^{-1{,}8} \approx -0{,}03 < 0$ et $f(1{,}9) = -0{,}1 + e^{-1{,}9} \approx 0{,}05 > 0$, donc $1{,}8 < \alpha < 1{,}9$ ($\beta \approx -1{,}15$).

**b)** On utilise la relation $f(\alpha) = 0$ pour exprimer $e^{-\alpha}$, puis on la remplace dans $f'(\alpha)$.
$$\alpha - 2 + e^{-\alpha} = 0$$

Conclusion : $f(\alpha) = 0$ donne $e^{-\alpha} = 2 - \alpha$, donc $f'(\alpha) = 1 - (2 - \alpha) = \alpha - 1$.

**5°** On rassemble les résultats : asymptote, position relative, tableau de variation et points d'intersection avec l'axe des abscisses.

Conclusion : on trace $(\Delta)$, le minimum $(0;-1)$, les points $(\beta;0)$ et $(\alpha;0)$, avec la branche parabolique verticale en $-\infty$. $(C)$ est au-dessus de $(\Delta)$ et s'en rapproche en $+\infty$.
