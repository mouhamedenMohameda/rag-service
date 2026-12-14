**1. a)** On dérive $u$ terme à terme avec $(x^2)' = 2x$ et $(\ln x)' = \dfrac{1}{x}$ : sur $]0;+\infty[$, les deux termes de la dérivée sont strictement positifs. Les limites aux bornes viennent de $\ln x \to -\infty$ en $0^+$ et $\ln x \to +\infty$ en $+\infty$.
$$u'(x) = 2x + 2 \times \dfrac{1}{x}, \qquad \lim\limits_{x \to 0^+} (x^2 - 2) = -2$$

Conclusion : $u'(x) = 2x + \dfrac{2}{x} > 0$ : $u$ est strictement croissante sur $]0;+\infty[$. $\lim\limits_{x \to 0^+} u(x) = -\infty$ (à cause de $2\ln x$) et $\lim\limits_{x \to +\infty} u(x) = +\infty$.

| $x$ | $0$ | | $+\infty$ |
|---|---|---|---|
| $u'(x)$ | | $+$ | |
| $u(x)$ | $-\infty$ | $\nearrow$ | $+\infty$ |

**b)** On applique le théorème de la bijection : $u$ est continue et strictement croissante sur $]0;+\infty[$, et $0$ est compris entre ses limites. Pour l'encadrement, on vérifie que $u(1{,}2)$ et $u(1{,}3)$ sont de signes contraires.
$$1{,}2^2 = 1{,}44, \quad \ln 1{,}2 \approx 0{,}182 ; \qquad 1{,}3^2 = 1{,}69, \quad \ln 1{,}3 \approx 0{,}262$$

Conclusion : $u$ est continue et strictement croissante de $-\infty$ à $+\infty$ : l'équation $u(x) = 0$ a une unique solution $\alpha$. $u(1{,}2) = 1{,}44 - 2 + 2\ln 1{,}2 \approx -0{,}195 < 0$ et $u(1{,}3) = 1{,}69 - 2 + 2\ln 1{,}3 \approx 0{,}215 > 0$ : **$1{,}2 < \alpha < 1{,}3$**.

**c)** Une fonction strictement croissante qui s'annule en $\alpha$ est négative avant $\alpha$ et positive après.
$$x < \alpha \Rightarrow u(x) < u(\alpha) = 0, \qquad x > \alpha \Rightarrow u(x) > u(\alpha) = 0$$

Conclusion : $u(x) < 0$ sur $]0;\alpha[$, $u(\alpha) = 0$, $u(x) > 0$ sur $]\alpha;+\infty[$.

**2. a)** En $0^+$, $\ln x \to -\infty$ et $x \to 0^+$, donc $\dfrac{2\ln x}{x} \to -\infty$ (pas de forme indéterminée). En $+\infty$, on utilise la limite de référence $\lim\limits_{x \to +\infty} \dfrac{\ln x}{x} = 0$.
$$\dfrac{-\infty}{0^+} = -\infty, \qquad -\dfrac{2\ln x}{x} \xrightarrow[x \to 0^+]{} +\infty$$

Conclusion : quand $x \to 0^+$, $\dfrac{2\ln x}{x} \to -\infty$, donc $f(x) = x - 2 - \dfrac{2\ln x}{x} \to +\infty$. Quand $x \to +\infty$, $\dfrac{\ln x}{x} \to 0$ : $f(x) \to +\infty$.

**b)** La droite $y = x - 2$ est asymptote en $+\infty$ quand $f(x) - (x - 2) \to 0$ ; le signe de cette différence donne la position relative. Comme $x > 0$, ce signe est celui de $-\ln x$.
$$f(x) - (x - 2) = -\dfrac{2\ln x}{x}, \qquad -\ln x > 0 \iff x < 1, \qquad f(1) = 1 - 2 - 0 = -1$$

Conclusion : $f(x) - (x - 2) = -\dfrac{2\ln x}{x} \to 0$ en $+\infty$ : **$D : y = x - 2$ est asymptote oblique**. Le signe de $-\dfrac{2\ln x}{x}$ est celui de $-\ln x$ : **$(C)$ est au-dessus de $D$ sur $]0;1[$, au-dessous sur $]1;+\infty[$**, et la coupe en $(1\,;-1)$.

**3. a)** On dérive $\dfrac{\ln x}{x}$ avec $\left(\dfrac{u}{v}\right)' = \dfrac{u'v - uv'}{v^2}$, puis on met au même dénominateur $x^2$. Le signe de $f'$ est celui de $u$, étudié au 1. c). Pour $f(\alpha)$, on remplace $\ln\alpha$ grâce à $u(\alpha) = 0$.
$$\left(\dfrac{\ln x}{x}\right)' = \dfrac{1 - \ln x}{x^2}, \qquad \alpha^2 - 2 + 2\ln\alpha = 0 \iff 2\ln\alpha = 2 - \alpha^2$$

Conclusion : $f'(x) = 1 - 2 \times \dfrac{\frac{1}{x} \times x - \ln x}{x^2} = 1 - \dfrac{2(1 - \ln x)}{x^2} = \dfrac{x^2 - 2 + 2\ln x}{x^2} = \dfrac{u(x)}{x^2}$. $f'$ est négative sur $]0;\alpha[$ et positive sur $]\alpha;+\infty[$. Comme $u(\alpha) = 0$, on a $\ln\alpha = \dfrac{2 - \alpha^2}{2}$ et $f(\alpha) = \alpha - 2 - \dfrac{2 - \alpha^2}{\alpha} = 2\alpha - 2 - \dfrac{2}{\alpha} \approx -1{,}11$.

| $x$ | $0$ | | $\alpha$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $+\infty$ | $\searrow$ | $f(\alpha) \approx -1{,}11$ | $\nearrow$ | $+\infty$ |

**b)** On rassemble les éléments trouvés : l'asymptote verticale $x = 0$ (limite infinie en $0^+$), l'asymptote oblique $D$, le minimum en $\alpha$ et le point commun avec $D$.
$$\alpha \approx 1{,}25, \qquad f(\alpha) \approx -1{,}11$$

Conclusion : construction : $D : y = x - 2$ et $(C)$ qui part de l'asymptote verticale $x = 0$, descend au minimum $(\alpha\,;\,-1{,}11)$ avec $\alpha \approx 1{,}25$, coupe $D$ en $(1\,;-1)$ et remonte au-dessous de $D$.

**4.** On reconnaît une forme $2u'u$ avec $u = \ln x$ et $u' = \dfrac{1}{x}$, dont une primitive est $u^2 = (\ln x)^2$. Pour l'interprétation, on relie l'intégrande à l'écart entre $D$ et $(C)$, dont le signe a été trouvé au 2. b).
$$\dfrac{2\ln x}{x} = 2 \times \dfrac{1}{x} \times \ln x, \qquad (\ln n)^2 - (\ln 1)^2 = (\ln n)^2 - 0$$

Conclusion : $A(n) = \displaystyle\int_1^n \dfrac{2\ln x}{x}\,dx = \left[(\ln x)^2\right]_1^n = (\ln n)^2$.

Interprétation : pour $x \ge 1$, $-\dfrac{2\ln x}{x} = f(x) - (x - 2) \le 0$, donc $\dfrac{2\ln x}{x}$ est la distance verticale entre $D$ et $(C)$ : **$A(n) = (\ln n)^2$ est l'aire (en unités d'aire) du domaine compris entre $(C)$, $D$ et les droites $x = 1$ et $x = n$**. Elle tend vers $+\infty$ quand $n \to +\infty$ : bien que $(C)$ se rapproche de $D$, l'aire entre les deux n'est pas bornée.
