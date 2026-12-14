**1. a)** On étudie séparément le numérateur et le dénominateur ; en $+\infty$, on sépare la fraction en deux pour utiliser la croissance comparée $\lim\limits_{X \to +\infty}\dfrac{\ln X}{X} = 0$.

En $-1^+$ : $x + 1 \to 0^+$, donc $\ln(x + 1) \to -\infty$ et $1 + \ln(x + 1) \to -\infty$ ; divisé par $x + 1 \to 0^+$, on obtient $f(x) \to -\infty$ : la droite $x = -1$ est **asymptote verticale**.

En $+\infty$, avec $X = x + 1 \to +\infty$ :
$$f(x) = \dfrac{1}{x + 1} + \dfrac{\ln(x + 1)}{x + 1} \to 0 + 0 = 0.$$

Conclusion : $\lim\limits_{x \to -1^+} f(x) = -\infty$, $\lim\limits_{x \to +\infty} f(x) = 0$ ; la droite $x = -1$ est asymptote verticale et la droite $y = 0$ est **asymptote horizontale** en $+\infty$.

**b)** $f$ est dérivable sur $]-1;+\infty[$ comme quotient ; on applique $\left(\dfrac{u}{v}\right)' = \dfrac{u'v - uv'}{v^2}$ avec $u = 1 + \ln(x + 1)$, $u' = \dfrac{1}{x + 1}$, $v = x + 1$, $v' = 1$.
$$f'(x) = \dfrac{\frac{1}{x + 1}(x + 1) - \big(1 + \ln(x + 1)\big)}{(x + 1)^2} = \dfrac{1 - 1 - \ln(x + 1)}{(x + 1)^2}.$$

Conclusion : $f'(x) = \dfrac{-\ln(x + 1)}{(x + 1)^2}$.

**c)** Le dénominateur $(x + 1)^2$ est strictement positif, donc $f'(x)$ a le signe de $-\ln(x + 1)$, qui s'annule en $x + 1 = 1$, soit $x = 0$.

$-\ln(x + 1)$ est positif sur $]-1;0[$ (car $x + 1 < 1$), négatif sur $]0;+\infty[$. $f(0) = \dfrac{1 + 0}{1} = 1$.

Conclusion :

| $x$ | $-1$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | |
| $f(x)$ | ‖ $-\infty$ | ↗ | $1$ | ↘ | $0$ |

**2.** Théorème de la bijection : une fonction continue et strictement monotone sur un intervalle réalise une bijection sur l'intervalle image ; toute valeur de l'image a alors un unique antécédent.

$g$ est continue et strictement décroissante sur $[0;+\infty[$, de $g(0) = 1$ à $0$ (limite non atteinte, car $g(x) > 0$ pour $x \ge 0$) : bijection de $[0;+\infty[$ sur $]0;1]$. Pour $n \ge 1$, $\dfrac{1}{n} \in ]0;1]$ : l'équation $g(x) = \dfrac{1}{n}$ a une unique solution $a_n \ge 0$ (avec $a_1 = 0$).

Pour comparer $a_n$ et $a_{n+1}$, on compare leurs images : $g(a_{n+1}) = \dfrac{1}{n + 1} < \dfrac{1}{n} = g(a_n)$ et $g$ est strictement décroissante, donc elle inverse l'ordre.

Conclusion : $a_n$ existe et est unique, et $a_{n+1} > a_n$ pour tout $n \in \mathbb{N}^*$.

**3. a)** On utilise les résultats précédents (asymptotes, variations, maximum) et on cherche l'intersection avec l'axe des abscisses : $f(x) = 0 \iff 1 + \ln(x + 1) = 0$.

$\ln(x + 1) = -1 \iff x + 1 = e^{-1} \iff x = \dfrac{1}{e} - 1 \approx -0{,}63$.

Conclusion : $C$ : asymptotes $x = -1$ et $y = 0$, maximum $(0;1)$, coupe l'axe des abscisses en $\left(\dfrac{1}{e} - 1;0\right)$ (car $\ln(x + 1) = -1$) ; la courbe monte depuis $-\infty$, atteint $1$ en $0$ puis redescend vers $0$ en restant au-dessus de l'axe.

**b)** L'aire entre une courbe positive et l'axe des abscisses est l'intégrale de la fonction. On reconnaît $u'(1 + u)$ avec $u = \ln(x + 1)$ et $u' = \dfrac{1}{x + 1}$.

Sur $[0;1]$, $f(x) > 0$ (car $\ln(x + 1) \ge 0$). Une primitive de $f$ est $x \mapsto \ln(x + 1) + \dfrac{\big(\ln(x + 1)\big)^2}{2}$. L'aire vaut
$$\mathcal{A} = \int_0^1 f(x)\,dx = \left[\ln(x + 1) + \dfrac{\big(\ln(x + 1)\big)^2}{2}\right]_0^1 = \ln 2 + \dfrac{(\ln 2)^2}{2} \text{ u.a.} \approx 0{,}93 \text{ u.a.}$$

Conclusion : $\mathcal{A} = \ln 2 + \dfrac{(\ln 2)^2}{2}$ u.a.

**4. a)** On compare les intégrandes sur $[0;1]$ (l'intégrale conserve l'ordre quand les bornes sont dans le bon sens), puis on applique : une suite décroissante et minorée converge.

Sur $[0;1]$ : $f(t) \ge 0$ et $0 \le t \le 1$ donne $t^{n+1} \le t^n$, donc $t^{n+1}f(t) \le t^nf(t)$ et $I_{n+1} \le I_n$. De plus $t^nf(t) \ge 0$, donc $I_n \ge 0$.

Conclusion : $(I_n)$ est **décroissante**. Elle est minorée par $0$, donc **convergente**.

**b)** On encadre $f$ sur $[0;1]$ grâce à ses variations, puis on multiplie par $t^n \ge 0$ et on intègre.

Sur $[0;1]$, $f$ décroît de $f(0) = 1$ à $f(1) = \dfrac{1 + \ln 2}{2}$ : $\dfrac{1 + \ln 2}{2} \le f(t) \le 1$. En multipliant par $t^n \ge 0$ et en intégrant ($\displaystyle\int_0^1 t^n\,dt = \dfrac{1}{n + 1}$) :
$$\dfrac{1 + \ln 2}{2} \times \dfrac{1}{n + 1} \le I_n \le \dfrac{1}{n + 1}.$$

Les deux bornes tendent vers $0$.

Conclusion : par le théorème des gendarmes, $\lim\limits_{n \to +\infty} I_n = 0$.
