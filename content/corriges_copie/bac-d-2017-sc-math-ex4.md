**1° a)** En $0^+$, le produit $x\ln x$ est une forme « $0 \times \infty$ » : on utilise la limite de référence $\lim\limits_{x \to 0^+} x\ln x = 0$. En $+\infty$, $x \to +\infty$ et $\ln x \to +\infty$, donc leur produit aussi.

Conclusion : $\lim\limits_{x \to 0^+} x\ln x = 0$, donc $\lim\limits_{x \to 0^+} u(x) = 1$ ; et $\lim\limits_{x \to +\infty} u(x) = +\infty$.

**b)** On dérive $x\ln x$ comme un produit ($1 \times \ln x + x \times \dfrac{1}{x}$), puis on cherche où la dérivée s'annule.
$$\ln x + 1 = 0 \iff \ln x = -1 \iff x = e^{-1} = \dfrac{1}{e}, \qquad u\left(\dfrac{1}{e}\right) = 1 + \dfrac{1}{e} \times (-1)$$

Conclusion : $u'(x) = \ln x + 1$, qui s'annule pour $x = \dfrac{1}{e}$ (négative avant, positive après). $u\left(\dfrac{1}{e}\right) = 1 - \dfrac{1}{e}$.

| $x$ | $0$ | | $\frac{1}{e}$ | | $+\infty$ |
|---|---|---|---|---|---|
| $u'(x)$ | | $-$ | $0$ | $+$ | |
| $u(x)$ | $1$ | ↘ | $1 - \frac{1}{e}$ | ↗ | $+\infty$ |

**c)** Le tableau montre que $u$ atteint son minimum en $\dfrac{1}{e}$ ; il suffit de vérifier que ce minimum est positif ($e > 1$, donc $\dfrac{1}{e} < 1$).

Conclusion : le minimum de $u$ est $1 - \dfrac{1}{e}$, donc $u(x) \ge 1 - \dfrac{1}{e} > 0$ : $u(x) > 0$ pour tout $x > 0$.

**2° a)** En $0^+$, on calcule séparément les limites du numérateur et du dénominateur : il n'y a pas de forme indéterminée. Une limite infinie en $0$ donne une asymptote verticale.

$\dfrac{-\infty}{-1} = +\infty$.

Conclusion : en $0^+$ : $2x - 1 + \ln x \to -\infty$ et $x - 1 \to -1$, donc $\lim\limits_{x \to 0^+} f(x) = +\infty$ : la droite $x = 0$ est **asymptote verticale**.

**b)** En $1$, le dénominateur tend vers $0$ et le numérateur vers une limite non nulle : la limite est infinie, et son signe dépend du signe de $x - 1$ selon le côté.
$$2 \times 1 - 1 + \ln 1 = 1$$

Conclusion : en $1$ : le numérateur tend vers $1$, et $x - 1 \to 0^-$ (à gauche) ou $0^+$ (à droite). Donc $\lim\limits_{x \to 1^-} f(x) = -\infty$ et $\lim\limits_{x \to 1^+} f(x) = +\infty$ : la droite $x = 1$ est **asymptote verticale**.

**3° a)** On fait apparaître le dénominateur dans le numérateur : $2x - 1 = 2(x - 1) + 1$, puis on sépare la fraction.

Conclusion : $\dfrac{2x - 1 + \ln x}{x - 1} = \dfrac{2(x - 1) + 1 + \ln x}{x - 1} = 2 + \dfrac{1}{x - 1} + \dfrac{\ln x}{x - 1}$.

**b)** On utilise la forme de a). Pour $\dfrac{\ln x}{x - 1}$, on fait apparaître la limite de référence $\lim\limits_{x \to +\infty} \dfrac{\ln x}{x} = 0$, avec $\dfrac{x}{x - 1} \to 1$.

Conclusion : en $+\infty$ : $\dfrac{1}{x - 1} \to 0$ et $\dfrac{\ln x}{x - 1} = \dfrac{\ln x}{x} \times \dfrac{x}{x - 1} \to 0$, donc $\lim\limits_{x \to +\infty} f(x) = 2$ : $(\Delta) : y = 2$ est **asymptote horizontale** en $+\infty$.

**c)** On étudie le signe de $f(x) - 2$ avec un tableau de signes : numérateur $1 + \ln x$ et dénominateur $x - 1$.
$$1 + \ln x = 0 \iff \ln x = -1 \iff x = \dfrac{1}{e}$$

Conclusion : $f(x) - 2 = \dfrac{1 + \ln x}{x - 1}$. Le numérateur s'annule en $\dfrac{1}{e}$, le dénominateur en $1$.

| $x$ | $0$ | | $\frac{1}{e}$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $1 + \ln x$ | | $-$ | $0$ | $+$ | | $+$ | |
| $x - 1$ | | $-$ | | $-$ | ‖ | $+$ | |
| $f(x) - 2$ | | $+$ | $0$ | $-$ | ‖ | $+$ | |

$(C)$ est au-dessus de $(\Delta)$ sur $\left]0;\dfrac{1}{e}\right[ \cup ]1;+\infty[$ et au-dessous sur $\left]\dfrac{1}{e};1\right[$ ; elles se coupent en $\left(\dfrac{1}{e};2\right)$.

**4° a)** On dérive le quotient $\dfrac{N}{D}$ avec $N = 2x - 1 + \ln x$ ($N' = 2 + \dfrac{1}{x}$) et $D = x - 1$ ($D' = 1$), puis on multiplie numérateur et dénominateur par $x$.
$$\left(2 + \dfrac{1}{x}\right)(x - 1) = 2x - 2 + 1 - \dfrac{1}{x} = 2x - 1 - \dfrac{1}{x}$$

Conclusion :
$$f'(x) = \dfrac{\left(2 + \frac{1}{x}\right)(x - 1) - (2x - 1 + \ln x)}{(x - 1)^2} = \dfrac{-\frac{1}{x} - \ln x}{(x - 1)^2} = \dfrac{-(1 + x\ln x)}{x(x - 1)^2} = \dfrac{-u(x)}{x(x - 1)^2}.$$

**b)** Sur $D_f$, $x > 0$ et $(x - 1)^2 > 0$, et $u(x) > 0$ d'après 1° c) : le signe de $f'$ est négatif. Les limites viennent de 2° et 3°.

Conclusion : $u(x) > 0$, donc $f'(x) < 0$ sur $D_f$ :

| $x$ | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | ‖ | $-$ | ‖ | $-$ | |
| $f(x)$ | ‖ $+\infty$ | ↘ | $-\infty$ ‖ $+\infty$ | ↘ | $2$ |

**5° a)** On applique le théorème de la bijection : continuité, stricte monotonie sur l'intervalle, et image donnée par les limites aux bornes ($0^+$ et $1^-$).

Conclusion : sur $]0;1[$, $g$ est continue et strictement décroissante de $+\infty$ à $-\infty$ : bijection de $]0;1[$ sur $I = \mathbb{R}$.

**b)** La réciproque d'une bijection a le même sens de variation, et on échange le rôle des ensembles : $g^{-1}$ va de $I$ dans $]0;1[$, et les limites s'échangent aussi.

Conclusion : $g^{-1}$ est définie sur $\mathbb{R}$, strictement décroissante, à valeurs dans $]0;1[$ :

| $x$ | $-\infty$ | | $+\infty$ |
|---|---|---|---|
| $g^{-1}(x)$ | $1$ | ↘ | $0$ |

**6° a)** On cherche les zéros de $f$ sur chacun des deux intervalles. Sur $]1;+\infty[$, $f$ décroît vers $2$ donc reste au-dessus de $2$ ; sur $]0;1[$, on utilise la bijection de 5° a), puis un changement de signe.
$$f(0{,}6) = \dfrac{0{,}2 + \ln 0{,}6}{-0{,}4}, \qquad f(0{,}8) = \dfrac{0{,}6 + \ln 0{,}8}{-0{,}2}$$

Conclusion : sur $]1;+\infty[$, $f(x) > 2 > 0$ : pas de point d'intersection. Sur $]0;1[$, $g$ est une bijection sur $\mathbb{R}$ : elle s'annule une seule fois, en $\alpha$.

$f(0{,}6) \approx 0{,}78 > 0$ et $f(0{,}8) \approx -1{,}88 < 0$, donc $0{,}6 < \alpha < 0{,}8$ ($\alpha \approx 0{,}687$, solution de $2x - 1 + \ln x = 0$).

**b)** On trace d'abord les asymptotes et les points remarquables, puis $(C)$ en suivant le tableau de variation. La courbe d'une réciproque est la symétrique par rapport à la droite $y = x$, et les asymptotes verticales deviennent horizontales.

Conclusion : on trace les asymptotes $x = 0$, $x = 1$ et $(\Delta) : y = 2$, le point $\left(\dfrac{1}{e};2\right)$ et le point $A(\alpha;0)$.

$(C')$ est la symétrique de la branche de $(C)$ sur $]0;1[$ par rapport à $y = x$ : elle a les asymptotes horizontales $y = 0$ (en $+\infty$) et $y = 1$ (en $-\infty$).
