**Partie A**

**1. a)** On étudie chaque terme : $\ln x \to -\infty$ quand $x \to 0^+$, et tous les termes tendent vers $+\infty$ en $+\infty$.

En $0^+$ : $x^3 \to 0$ et $2\ln x \to -\infty$. En $+\infty$ : $x^3 \to +\infty$ et $2\ln x \to +\infty$.

Conclusion : $\lim\limits_{x \to 0^+} g(x) = 0 - 3 - \infty = -\infty$ et $\lim\limits_{x \to +\infty} g(x) = +\infty$.

**b)** On dérive terme à terme ($(\ln x)' = \dfrac{1}{x}$) et on étudie le signe sur $]0;+\infty[$.

$$g'(x) = 3x^2 + \dfrac{2}{x}.$$

Sur $]0;+\infty[$, $3x^2 > 0$ et $\dfrac{2}{x} > 0$.

Conclusion : $g'(x) = 3x^2 + \dfrac{2}{x} > 0$ sur $]0;+\infty[$ : $g$ est strictement croissante.

| $x$ | $0$ | | $+\infty$ |
|---|---|---|---|
| $g'(x)$ | ‖ | $+$ | |
| $g(x)$ | ‖ $-\infty$ | ↗ | $+\infty$ |

**2. a)** On applique le théorème de la bijection : continuité, stricte monotonie, et limites aux bornes pour l'intervalle image.

Conclusion : $g$ est continue et strictement croissante : elle réalise une bijection de $]0;+\infty[$ sur $J = \mathbb{R}$.

**b)** Comme $0 \in J$, il a un unique antécédent ; on encadre par changement de signe.

$g(1{,}34) = 1{,}34^3 - 3 + 2\ln 1{,}34 \approx 2{,}406 - 3 + 0{,}585 \approx -0{,}009$ et $g(1{,}35) \approx 2{,}460 - 3 + 0{,}600 \approx 0{,}06$.

Conclusion : $0 \in J$ : une unique solution $\alpha$. $g(1{,}34) \approx -0{,}009 < 0$ et $g(1{,}35) \approx 0{,}06 > 0$, donc $1{,}34 \le \alpha \le 1{,}35$.

**c)** $g$ est strictement croissante et s'annule en $\alpha$ : elle est négative avant et positive après.

Conclusion : $g(x) < 0$ sur $]0;\alpha[$, $g(\alpha) = 0$, et $g(x) > 0$ sur $]\alpha;+\infty[$.

**Partie B**

**1. a)** En $0^+$, on étudie le quotient $\dfrac{1 - \ln x}{x^2}$ ; en $+\infty$, on le sépare pour faire apparaître la limite de référence $\lim\limits_{x \to +\infty} \dfrac{\ln x}{x} = 0$.

En $0^+$ : $1 - \ln x \to +\infty$ et $\dfrac{1}{x^2} \to +\infty$, donc $\dfrac{1 - \ln x}{x^2} \to +\infty$ ; et $x - 2 \to -2$.

En $+\infty$ :
$$\dfrac{1 - \ln x}{x^2} = \dfrac{1}{x^2} - \dfrac{1}{x} \times \dfrac{\ln x}{x} \to 0 - 0 \times 0 = 0.$$

Conclusion : $\lim\limits_{x \to 0^+} f(x) = +\infty$ ; $\lim\limits_{x \to +\infty} f(x) = +\infty$ et $\lim\limits_{x \to +\infty}\big(f(x) - (x - 2)\big) = 0$.

**b)** Une limite infinie en un point fini donne une asymptote verticale ; $f(x) - (ax + b) \to 0$ donne une asymptote oblique.

Conclusion : la droite $x = 0$ est **asymptote verticale** ; la droite $\Delta : y = x - 2$ est **asymptote oblique** en $+\infty$.

**c)** Le dénominateur $x^2$ est strictement positif, donc $d(x)$ a le signe de son numérateur. On résout $1 - \ln x > 0 \iff \ln x < 1 \iff x < e$.

$d(x) = \dfrac{1 - \ln x}{x^2}$ a le signe de $1 - \ln x$.

| $x$ | $0$ | | $e$ | | $+\infty$ |
|---|---|---|---|---|---|
| $d(x)$ | ‖ | $+$ | $0$ | $-$ | |

Conclusion : $\Gamma$ est au-dessus de $\Delta$ sur $]0;e[$ et au-dessous sur $]e;+\infty[$ ; elles se coupent au point $(e;e - 2)$.

**2. a)** On dérive le quotient $\dfrac{u}{v}$ avec $u = 1 - \ln x$, $u' = -\dfrac{1}{x}$, $v = x^2$, $v' = 2x$, puis on réduit au même dénominateur $x^3$.

$$f'(x) = 1 + \dfrac{-\frac{1}{x} \cdot x^2 - 2x(1 - \ln x)}{x^4} = 1 + \dfrac{-x - 2x + 2x\ln x}{x^4} = 1 + \dfrac{-3 + 2\ln x}{x^3}.$$

Conclusion : $f'(x) = \dfrac{x^3 - 3 + 2\ln x}{x^3} = \dfrac{g(x)}{x^3}$. Comme $x^3 > 0$, $f'(x)$ a le même signe que $g(x)$.

**b)** On remplace $\ln\alpha$ grâce à $g(\alpha) = 0$, puis on réduit au même dénominateur.

$g(\alpha) = 0$ donne $\ln\alpha = \dfrac{3 - \alpha^3}{2}$, donc $1 - \ln\alpha = \dfrac{\alpha^3 - 1}{2}$ et
$$f(\alpha) = \alpha - 2 + \dfrac{1 - \frac{3 - \alpha^3}{2}}{\alpha^2} = \alpha - 2 + \dfrac{\alpha^3 - 1}{2\alpha^2} = \dfrac{2\alpha^3 - 4\alpha^2 + \alpha^3 - 1}{2\alpha^2} = \dfrac{3\alpha^3 - 4\alpha^2 - 1}{2\alpha^2}.$$

Conclusion : avec $\alpha \approx 1{,}341$ : $f(\alpha) \approx -0{,}27$, soit $f(\alpha) \approx -0{,}3$ à $10^{-1}$ près.

**c)** Le signe de $f'$ est celui de $g$, connu en partie A 2) c).

Conclusion :

| $x$ | $0$ | | $\alpha$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | ‖ | $-$ | $0$ | $+$ | |
| $f(x)$ | ‖ $+\infty$ | ↘ | $f(\alpha)$ | ↗ | $+\infty$ |

**3. a)** La tangente au point d'abscisse $1$ a pour équation $y = f'(1)(x - 1) + f(1)$, avec $f'(1) = \dfrac{g(1)}{1}$.

$f(1) = 1 - 2 + \dfrac{1 - 0}{1} = 0$ et $g(1) = 1 - 3 + 0 = -2$.

Conclusion : $f(1) = -1 + 1 = 0$ et $f'(1) = g(1) = -2$ : $T : y = -2(x - 1)$, soit $y = -2x + 2$.

**b)** $A$ est déjà sur l'axe des abscisses ; on applique le théorème de la bijection sur l'intervalle $[\alpha;+\infty[$, où $f$ est strictement croissante, puis on encadre par changement de signe.

$f(1) = 0$ et $1 < \alpha$ : $A(1;0)$ est sur l'axe des abscisses. Sur $[\alpha;+\infty[$, $f$ est continue et strictement croissante de $f(\alpha) < 0$ à $+\infty$ : elle s'annule une seule fois, en $\beta$.

Conclusion : $f(1{,}9) \approx -0{,}0008 < 0$ et $f(2) = \dfrac{1 - \ln 2}{4} \approx 0{,}08 > 0$, donc $1{,}9 \le \beta \le 2$ ($\beta \approx 1{,}901$).

**c)** On rassemble les éléments trouvés pour le tracé.

Conclusion : on trace l'asymptote $x = 0$, l'asymptote $\Delta$, le point $(e;e - 2)$ commun avec $\Delta$, les points $A(1;0)$ et $(\beta;0)$, la tangente $T$ et le minimum $(\alpha;f(\alpha))$.

**4) a)** L'aire entre deux courbes est l'intégrale de (courbe du dessus) $-$ (courbe du dessous). On utilise la position relative étudiée en B 1) c).

Pour $x \ge 3 > e$, $d(x) < 0$ : $\Gamma$ est au-dessous de $\Delta$. L'aire vaut
$$I_n = \int_3^n \big((x - 2) - f(x)\big)\,dx = \int_3^n \dfrac{-1 + \ln x}{x^2}\,dx.$$

Conclusion : $I_n = \displaystyle\int_3^n \dfrac{-1 + \ln x}{x^2}\,dx$ (en cm², l'unité étant 1 cm).

**b)** On intègre par parties : $\displaystyle\int_a^b u v' = [uv]_a^b - \int_a^b u'v$, en dérivant le logarithme.

Par parties, avec $u = \ln x$ et $v' = \dfrac{1}{x^2}$ ($u' = \dfrac{1}{x}$, $v = -\dfrac{1}{x}$) :
$$J_n = \left[-\dfrac{\ln x}{x}\right]_3^n + \int_3^n \dfrac{dx}{x^2} = -\dfrac{\ln n}{n} + \dfrac{\ln 3}{3} + \dfrac{1}{3} - \dfrac{1}{n}.$$

Comme $\displaystyle\int_3^n \dfrac{dx}{x^2} = \left[-\dfrac{1}{x}\right]_3^n = \dfrac{1}{3} - \dfrac{1}{n}$ :
$$I_n = J_n - \int_3^n \dfrac{dx}{x^2} = J_n - \left(\dfrac{1}{3} - \dfrac{1}{n}\right) = \dfrac{\ln 3}{3} - \dfrac{\ln n}{n}.$$

Conclusion : $J_n = \dfrac{\ln 3}{3} + \dfrac{1}{3} - \dfrac{\ln n}{n} - \dfrac{1}{n}$ et $I_n = \dfrac{\ln 3}{3} - \dfrac{\ln n}{n}$.

**c)** On utilise la limite de référence $\lim\limits_{n \to +\infty} \dfrac{\ln n}{n} = 0$.

Conclusion : $\lim\limits_{n \to +\infty} \dfrac{\ln n}{n} = 0$, donc $\lim\limits_{n \to +\infty} I_n = \dfrac{\ln 3}{3} \approx 0{,}37$ cm².
