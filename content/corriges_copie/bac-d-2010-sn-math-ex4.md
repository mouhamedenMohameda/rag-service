**1. a)** Pas de forme indéterminée : on additionne les limites de $x + 2$ et de $e^x$.

$\lim\limits_{x \to -\infty} e^x = 0$ et $\lim\limits_{x \to -\infty}(x + 2) = -\infty$, donc $\lim\limits_{x \to -\infty} f(x) = -\infty$ ; en $+\infty$, les deux termes tendent vers $+\infty$.

Conclusion : $\lim\limits_{x \to -\infty} f(x) = -\infty$ ; $\lim\limits_{x \to +\infty} f(x) = +\infty$.

**b)** Si $f(x) - (ax + b) \to 0$, la droite $y = ax + b$ est asymptote oblique. Si $\dfrac{f(x)}{x} \to +\infty$, la courbe a une branche parabolique de direction $(Oy)$.

$f(x) - (x + 2) = e^x$ et $\lim\limits_{x \to -\infty} e^x = 0$ : la droite $(\Delta) : y = x + 2$ est **asymptote oblique** à $(C)$ en $-\infty$. Comme $e^x > 0$, $(C)$ est au-dessus de $(\Delta)$.

$\dfrac{f(x)}{x} = 1 + \dfrac{2}{x} + \dfrac{e^x}{x}$ et $\lim\limits_{x \to +\infty} \dfrac{e^x}{x} = +\infty$ (croissance comparée).

Conclusion : $\lim\limits_{x \to +\infty} \dfrac{f(x)}{x} = +\infty$ : $(C)$ admet en $+\infty$ une **branche parabolique de direction $(Oy)$**.

**2)** On dérive : $(x + 2)' = 1$ et $(e^x)' = e^x$, puis on étudie le signe de $f'$.

$f'(x) = 1 + e^x > 0$ (car $e^x > 0$) : $f$ est strictement croissante sur $\mathbb{R}$.

Conclusion :

| $x$ | $-\infty$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | | $+$ | |
| $f(x)$ | $-\infty$ | ↗ | $+\infty$ |

**3°)** Théorème de la bijection : une fonction continue et strictement monotone sur un intervalle réalise une bijection sur l'intervalle délimité par ses limites aux bornes.

Conclusion : $f$ est continue et strictement croissante sur $\mathbb{R}$ : elle réalise une bijection de $\mathbb{R}$ sur $J = \left]\lim\limits_{-\infty} f ; \lim\limits_{+\infty} f\right[ = \mathbb{R}$.

**4°)** $0$ a un unique antécédent par la bijection $f$. Pour l'encadrer, on calcule $f$ aux bornes proposées et on vérifie que les signes sont opposés.

$0 \in J$, donc l'équation $f(x) = 0$ admet une unique solution $\alpha$.

$f(-2{,}5) = -2{,}5 + 2 + e^{-2{,}5} = -0{,}5 + e^{-2{,}5} \approx -0{,}418 < 0$ et $f(-2) = e^{-2} \approx 0{,}135 > 0$. Comme $f$ est croissante, $f(-2{,}5) < f(\alpha) = 0 < f(-2)$ impose $-2{,}5 < \alpha < -2$.

Conclusion : $-2{,}5 < \alpha < -2$ (en fait $\alpha \approx -2{,}12$).

**5°)** On trace $(C)$ avec ses asymptote et branche infinie, puis $(C')$ par symétrie par rapport à la droite $y = x$ (les asymptotes et branches se transforment aussi par cette symétrie).

$(C)$ passe par $(0;3)$ et $(\alpha;0)$, admet l'asymptote $y = x + 2$ en $-\infty$ et une branche parabolique verticale en $+\infty$.

Conclusion : $(C')$ est la symétrique de $(C)$ par rapport à la droite $y = x$ : elle passe par $(3;0)$ et $(0;\alpha)$, admet l'asymptote $y = x - 2$ en $-\infty$ et une branche parabolique de direction $(Ox)$ en $+\infty$.

**6. a)** On prend une primitive de chaque terme, puis on fixe la constante avec la condition $F(0) = 0$.

Les primitives de $f$ sont $x \mapsto \dfrac{x^2}{2} + 2x + e^x + c$. $F(0) = 0 + 0 + 1 + c = 1 + c = 0$ donne $c = -1$.

Conclusion :
$$F(x) = \dfrac{x^2}{2} + 2x + e^x - 1.$$

**b)** L'aire entre une courbe positive et l'axe des abscisses est l'intégrale de la fonction. On simplifie ensuite avec la relation $f(\alpha) = 0$, qui donne $e^\alpha$ en fonction de $\alpha$.

Sur $[\alpha;0]$, $f$ est croissante et $f(\alpha) = 0$, donc $f \ge 0$ et
$$A(\alpha) = \int_\alpha^0 f(x)\,dx = F(0) - F(\alpha) = -\left(\dfrac{\alpha^2}{2} + 2\alpha + e^\alpha - 1\right) \text{ u.a.}$$

Comme $f(\alpha) = 0$, $e^\alpha = -\alpha - 2$, d'où
$$A(\alpha) = -\left(\dfrac{\alpha^2}{2} + 2\alpha - \alpha - 2 - 1\right) = -\dfrac{\alpha^2}{2} - \alpha + 3 = \dfrac{6 - 2\alpha - \alpha^2}{2} \text{ cm}^2.$$

Conclusion : $A(\alpha) = \dfrac{6 - 2\alpha - \alpha^2}{2}$ cm² (numériquement, $A(\alpha) \approx 2{,}87$ cm²).

**7. a)** La tangente au point d'abscisse $\alpha$ a pour équation $y = f'(\alpha)(x - \alpha) + f(\alpha)$ ; on remplace $e^\alpha$ par $-\alpha - 2$.

$(T) : y = f'(\alpha)(x - \alpha) + f(\alpha)$ avec $f(\alpha) = 0$ et $f'(\alpha) = 1 + e^\alpha = 1 - \alpha - 2 = -(\alpha + 1)$.

Conclusion :
$$(T) : y = -(\alpha + 1)(x - \alpha).$$

**b)** Dérivée d'une réciproque : si $f(a) = b$ et $f'(a) \neq 0$, alors $f^{-1}$ est dérivable en $b$ et $\left(f^{-1}\right)'(b) = \dfrac{1}{f'(a)}$.

$f(\alpha) = 0$ et $f'(\alpha) = 1 + e^\alpha > 0$, donc $f^{-1}$ est dérivable en $0$ et
$$\left(f^{-1}\right)'(0) = \dfrac{1}{f'(\alpha)} = \dfrac{1}{-(\alpha + 1)} = \dfrac{-1}{\alpha + 1}.$$

Conclusion : $\left(f^{-1}\right)'(0) = \dfrac{-1}{\alpha + 1}$.

**8) a)** Le logarithme n'est défini que pour un nombre strictement positif ; on utilise le signe de $f$ obtenu grâce à sa croissance et à $f(\alpha) = 0$.

$g(x)$ existe si et seulement si $f(x) > 0$. Comme $f$ est strictement croissante et $f(\alpha) = 0$ : $f(x) > 0 \iff x > \alpha$.

Conclusion :
$$D_g = ]\alpha;+\infty[.$$

**b)** $g = \ln \circ f$, donc $g' = \dfrac{f'}{f}$ ; on étudie son signe et les limites aux bornes de $D_g$.

$g'(x) = \dfrac{f'(x)}{f(x)} = \dfrac{1 + e^x}{x + 2 + e^x} > 0$ sur $D_g$ : $g$ est strictement croissante.

$\lim\limits_{x \to \alpha^+} f(x) = 0^+$ donc $\lim\limits_{x \to \alpha^+} g(x) = -\infty$ ; $\lim\limits_{x \to +\infty} g(x) = +\infty$.

Conclusion :

| $x$ | $\alpha$ | | $+\infty$ |
|---|---|---|---|
| $g'(x)$ | ‖ | $+$ | |
| $g(x)$ | ‖ $-\infty$ | ↗ | $+\infty$ |

**c)** On rassemble les éléments utiles au tracé : asymptotes, points particuliers et position par rapport à une asymptote. Pour l'asymptote en $+\infty$, on écrit $x + 2 + e^x = e^x\big(1 + (x + 2)e^{-x}\big)$, donc $g(x) = x + \ln\big(1 + (x + 2)e^{-x}\big)$.

Éléments pour le tracé de $(\Gamma)$ :
- la droite $x = \alpha$ est asymptote verticale ;
- $g(0) = \ln 3 \approx 1{,}10$ ;
- $g(x) = 0 \iff f(x) = 1 \iff x + 1 + e^x = 0$, de solution $x \approx -1{,}28$ ;
- $g(x) - x = \ln\big(1 + (x + 2)e^{-x}\big) \xrightarrow[x \to +\infty]{} 0$ : la droite $y = x$ est asymptote à $(\Gamma)$ en $+\infty$, et $(\Gamma)$ est au-dessus.

Conclusion : on trace $(\Gamma)$ croissante, partant de $-\infty$ le long de $x = \alpha$, coupant l'axe des abscisses vers $x \approx -1{,}28$, passant par $(0;\ln 3)$ et se rapprochant de $y = x$ par-dessus.
