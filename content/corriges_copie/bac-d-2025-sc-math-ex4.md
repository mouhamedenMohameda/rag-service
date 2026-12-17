**1.** On lit sur la figure le sens de variation de $(C_g)$ et la position de son point le plus bas ; on peut confirmer par le signe de la dérivée. Une fonction dont le minimum est strictement positif est strictement positive partout.
$$g'(x) = 1 - \dfrac{2}{x} = \dfrac{x - 2}{x}, \qquad \ln 2 \approx 0{,}69$$

Conclusion : la courbe $(C_g)$ descend sur $]0;2]$ puis monte sur $[2;+\infty[$ : $g$ est décroissante sur $]0;2]$, croissante sur $[2;+\infty[$, avec un minimum en $x = 2$. (Par le calcul : $g'(x) = 1 - \dfrac{2}{x} = \dfrac{x - 2}{x}$.) Ce minimum vaut $g(2) = 2 - 2\ln 2 \approx 0{,}61 > 0$, donc **$g(x) > 0$ pour tout $x > 0$**.

**2. a)** On étudie séparément le numérateur et le dénominateur : en $0^+$, $\ln x \to -\infty$ et $x + 2 \to 2$, donc le numérateur tend vers $-\infty$, tandis que le dénominateur tend vers $0$ en restant positif. Une limite infinie en un réel $a$ donne une asymptote verticale $x = a$.
$$\lim\limits_{x \to 0^+} (x + 2)\ln x = 2 \times (-\infty) = -\infty, \qquad \dfrac{-\infty}{0^+} = -\infty$$

Conclusion : quand $x \to 0^+$, $2 + (x + 2)\ln x \to -\infty$ (car $(x + 2)\ln x \to -\infty$) et $x \to 0^+$ : $\lim\limits_{x \to 0^+} f(x) = -\infty$. La droite $x = 0$ est asymptote verticale à $(C)$.

**b)** On utilise l'écriture du 5. b), obtenue en séparant la fraction, et les limites de référence $\lim\limits_{x \to +\infty} \dfrac{\ln x}{x} = 0$ et $\lim\limits_{x \to +\infty} \dfrac{\ln x}{x^2} = 0$. Une limite nulle de $\dfrac{f(x)}{x}$ alors que $f(x) \to +\infty$ donne une branche parabolique de direction $(Ox)$.
$$\dfrac{2}{x} \to 0, \qquad \ln x \to +\infty, \qquad \dfrac{2\ln x}{x} \to 0$$

Conclusion : $f(x) = \dfrac{2}{x} + \ln x + \dfrac{2\ln x}{x} \to +\infty$ en $+\infty$. $\dfrac{f(x)}{x} = \dfrac{2}{x^2} + \dfrac{\ln x}{x} + \dfrac{2\ln x}{x^2} \to 0$ : **branche parabolique de direction $(Ox)$**.

**3.** On dérive le quotient avec $\left(\dfrac{u}{v}\right)' = \dfrac{u'v - uv'}{v^2}$, où $u(x) = 2 + (x + 2)\ln x$ et $v(x) = x$ ; $u'$ s'obtient par la dérivée d'un produit. Le signe de $f'$ est celui de $g$, étudié au 1.
$$u'(x) = 1 \times \ln x + (x + 2) \times \dfrac{1}{x} = \ln x + \dfrac{x + 2}{x}, \qquad v'(x) = 1$$

Conclusion : $f'(x) = \dfrac{\left(\ln x + \frac{x + 2}{x}\right)x - \left(2 + (x + 2)\ln x\right)}{x^2} = \dfrac{x\ln x + x + 2 - 2 - x\ln x - 2\ln x}{x^2} = \dfrac{x - 2\ln x}{x^2} = \dfrac{g(x)}{x^2}$. Comme $g > 0$, $f' > 0$ : $f$ est strictement croissante.

| $x$ | $0$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | | $+$ | |
| $f(x)$ | $-\infty$ | $\nearrow$ | $+\infty$ |

**4. a)** On applique le théorème de la bijection : $f$ est continue et strictement monotone sur l'intervalle $]0;+\infty[$, donc elle réalise une bijection sur l'intervalle délimité par ses limites aux bornes.
$$\lim\limits_{x \to 0^+} f(x) = -\infty, \qquad \lim\limits_{x \to +\infty} f(x) = +\infty$$

Conclusion : $f$ est continue et strictement croissante sur $]0;+\infty[$, de $-\infty$ à $+\infty$ : c'est une bijection de $]0;+\infty[$ sur $J = \mathbb{R}$.

**b)** On place quelques points de $(C)$ : le point d'abscisse $1$, et le point d'intersection avec $(Ox)$, que l'on encadre par un changement de signe de $f$. Les courbes de $f$ et de $f^{-1}$ sont symétriques par rapport à la droite $y = x$.
$$f(1) = \dfrac{2 + 3 \times 0}{1} = 2, \qquad f(0{,}4) = \dfrac{2 + 2{,}4\ln 0{,}4}{0{,}4} \approx -0{,}50 < 0, \qquad f(0{,}5) = \dfrac{2 + 2{,}5\ln 0{,}5}{0{,}5} \approx 0{,}53 > 0$$

Conclusion : construction : $(C)$ coupe $(Ox)$ une fois (en un point d'abscisse entre $0{,}4$ et $0{,}5$ environ), passe par $(1\,;2)$ ; $(C')$ est la symétrique de $(C)$ par rapport à la droite $y = x$.

**5. a)** On intègre par parties, $\displaystyle\int_a^b u v' = [uv]_a^b - \int_a^b u'v$, en écrivant $\ln x = \ln x \times 1$ : on dérive le logarithme et on intègre la constante $1$.
$$u = \ln x, \quad u' = \dfrac{1}{x}, \qquad v' = 1, \quad v = x, \qquad \int_1^e \dfrac{1}{x} \times x\,dx = e - 1$$
$$[x\ln x]_1^e - (e - 1) = (e - 0) - e + 1 = 1$$

Conclusion : par parties : $K = \displaystyle\int_1^e \ln x\,dx = \left[x\ln x - x\right]_1^e = 0 - (-1) = 1$.

**b)** On développe le numérateur, puis on sépare la fraction en trois fractions de dénominateur $x$ et on simplifie.
$$(x + 2)\ln x = x\ln x + 2\ln x, \qquad \dfrac{x\ln x}{x} = \ln x$$

Conclusion : $f(x) = \dfrac{2 + x\ln x + 2\ln x}{x} = \dfrac{2}{x} + \ln x + \dfrac{2\ln x}{x}$.

**c)** L'aire entre la courbe et l'axe des abscisses vaut $\displaystyle\int_1^e f(x)\,dx$ quand $f \ge 0$ sur $[1;e]$. On intègre terme à terme l'écriture du 5. b) : $\dfrac{2}{x}$ a pour primitive $2\ln x$, et $\dfrac{2\ln x}{x} = 2 \times \dfrac{1}{x} \times \ln x$ est de la forme $2u'u$, de primitive $u^2 = (\ln x)^2$.
$$2[\ln x]_1^e = 2(1 - 0) = 2, \qquad \left[(\ln x)^2\right]_1^e = 1^2 - 0^2 = 1$$

Conclusion : $f$ est croissante et $f(1) = 2 > 0$ : $f > 0$ sur $[1;e]$. L'aire est
$$\mathcal{S} = \int_1^e f(x)\,dx = 2\left[\ln x\right]_1^e + K + \left[(\ln x)^2\right]_1^e = 2 + 1 + 1 = 4 \text{ unités d'aire}.$$
