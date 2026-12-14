**1° a)** On étudie séparément le numérateur et le dénominateur en $0^+$, avec $\lim\limits_{x \to 0^+} \ln x = -\infty$. Une limite infinie en $0$ donne une asymptote verticale.
$$\lim\limits_{x \to 0^+} (4x^2 + 1) = 1, \qquad \lim\limits_{x \to 0^+} 2\ln x = -\infty$$

Conclusion : en $0^+$ : $4x^2 + 1 + 2\ln x \to -\infty$ et $2x^2 \to 0^+$, donc $\lim\limits_{x \to 0^+} f(x) = -\infty$ : la droite $x = 0$ est **asymptote verticale**.

**b)** On sépare la fraction en trois termes, puis on utilise la limite de référence $\lim\limits_{x \to +\infty} \dfrac{\ln x}{x} = 0$. Une limite finie en $+\infty$ donne une asymptote horizontale.
$$\dfrac{4x^2}{2x^2} = 2, \qquad \dfrac{1}{2x^2} \xrightarrow[x \to +\infty]{} 0, \qquad \dfrac{2\ln x}{2x^2} = \dfrac{\ln x}{x^2}$$

Conclusion : $f(x) = 2 + \dfrac{1}{2x^2} + \dfrac{\ln x}{x^2}$, et $\dfrac{\ln x}{x^2} = \dfrac{1}{x} \times \dfrac{\ln x}{x} \to 0$, donc $\lim\limits_{x \to +\infty} f(x) = 2$ : $(D) : y = 2$ est **asymptote horizontale** en $+\infty$.

**2° a)** On dérive l'écriture $f(x) = 2 + \dfrac{1}{2}x^{-2} + \dfrac{\ln x}{x^2}$ terme à terme ; le dernier terme est un quotient $\dfrac{u}{v}$ avec $u = \ln x$ et $v = x^2$.
$$\left(\dfrac{1}{2}x^{-2}\right)' = -x^{-3} = -\dfrac{1}{x^3}, \qquad \left(\dfrac{u}{v}\right)' = \dfrac{u'v - uv'}{v^2}, \qquad \dfrac{x - 2x\ln x}{x^4} = \dfrac{1 - 2\ln x}{x^3}$$

Conclusion : $f'(x) = -\dfrac{1}{x^3} + \dfrac{\frac{1}{x} \cdot x^2 - 2x\ln x}{x^4} = -\dfrac{1}{x^3} + \dfrac{1 - 2\ln x}{x^3} = \dfrac{-2\ln x}{x^3}$.

**b)** Sur $]0;+\infty[$, $x^3 > 0$ : le signe de $f'$ est celui de $-\ln x$, positif sur $]0;1[$ et négatif sur $]1;+\infty[$. On calcule la valeur du maximum.
$$f(1) = \dfrac{4 + 1 + 2\ln 1}{2} = \dfrac{5}{2}$$

Conclusion : $f'(x)$ a le signe de $-\ln x$. $f(1) = \dfrac{5}{2}$.

| $x$ | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | ‖ | $+$ | $0$ | $-$ | |
| $f(x)$ | ‖ $-\infty$ | ↗ | $\frac{5}{2}$ | ↘ | $2$ |

**3° a)** Une fonction continue et strictement monotone sur un intervalle est une bijection de cet intervalle sur son image ; on lit l'image dans le tableau, en notant que la limite $2$ n'est pas atteinte.
$$g(1) = \dfrac{5}{2}, \qquad \lim\limits_{x \to +\infty} g(x) = 2$$

Conclusion : sur $I = [1;+\infty[$, $g$ est continue et strictement décroissante de $\dfrac{5}{2}$ vers $2$ (sans l'atteindre) : bijection de $I$ sur $J = \left]2;\dfrac{5}{2}\right]$.

**b)** La réciproque d'une bijection strictement décroissante est strictement décroissante, et on échange le rôle des abscisses et des ordonnées : les bornes de $J$ correspondent aux bornes de $I$.
$$g(1) = \dfrac{5}{2} \iff g^{-1}\left(\dfrac{5}{2}\right) = 1, \qquad x \to +\infty \text{ quand } g(x) \to 2$$

Conclusion : $g^{-1}$ est définie sur $J$, strictement décroissante, de $+\infty$ (quand $x \to 2^+$) à $g^{-1}\left(\frac{5}{2}\right) = 1$.

| $x$ | $2$ | | $\frac{5}{2}$ |
|---|---|---|---|
| $g^{-1}(x)$ | ‖ $+\infty$ | ↘ | $1$ |

**4° a)** On traite séparément les deux intervalles du tableau. Sur $]0;1]$, on applique le théorème des valeurs intermédiaires à une fonction continue et strictement croissante, puis on encadre $x_0$.
$$f(0{,}4) = \dfrac{1{,}64 + 2\ln 0{,}4}{0{,}32}, \qquad f(0{,}5) = \dfrac{2 + 2\ln 0{,}5}{0{,}5}$$

Conclusion : sur $[1;+\infty[$, $f(x) > 2 > 0$ : pas de solution. Sur $]0;1]$, $f$ croît strictement de $-\infty$ à $\dfrac{5}{2}$ : une seule solution $x_0$.

$f(0{,}4) \approx -0{,}60 < 0$ et $f(0{,}5) \approx 1{,}23 > 0$, donc $0{,}4 < x_0 < 0{,}5$.

**b)** On s'appuie sur les asymptotes, le tableau et le point $(x_0;0)$. $(C')$ s'obtient par symétrie par rapport à la droite $y = x$ : la tangente horizontale de $(C)$ en $\left(1;\frac{5}{2}\right)$ devient verticale, et l'asymptote $y = 2$ devient $x = 2$.

Conclusion : $(C)$ : asymptotes $x = 0$ et $(D) : y = 2$, maximum $\left(1;\frac{5}{2}\right)$, point $(x_0;0)$. $(C')$ est la symétrique de la partie de $(C)$ sur $[1;+\infty[$ par rapport à $y = x$ : elle part de $\left(\frac{5}{2};1\right)$ avec une tangente verticale et a l'asymptote verticale $x = 2$.

**5° a)** On applique $\displaystyle\int_a^b uv' = [uv]_a^b - \int_a^b u'v$, en dérivant $\ln x$ et en primitivant $\dfrac{1}{x^2}$.
$$u' = \dfrac{1}{x}, \qquad u'v = -\dfrac{1}{x^2}, \qquad \int_1^e \dfrac{dx}{x^2} = \left[-\dfrac{1}{x}\right]_1^e = 1 - \dfrac{1}{e}$$

Conclusion : par parties, avec $u = \ln x$ et $v' = \dfrac{1}{x^2}$ ($v = -\dfrac{1}{x}$) :
$$I = \left[-\dfrac{\ln x}{x}\right]_1^e + \int_1^e \dfrac{dx}{x^2} = -\dfrac{1}{e} + 1 - \dfrac{1}{e} = 1 - \dfrac{2}{e}.$$

**b)** Comme $f > 0$ sur $[1;e]$, l'aire est $\displaystyle\int_1^e f(x)\,dx$ ; on utilise l'écriture du 1° b) et la linéarité, le dernier morceau étant $I$.
$$\int_1^e 2\,dx = 2(e - 1), \qquad \int_1^e \dfrac{dx}{2x^2} = \dfrac{1}{2}\left(1 - \dfrac{1}{e}\right)$$

Conclusion : sur $[1;e]$, $f(x) > 2 > 0$, donc
$$A = \int_1^e \left(2 + \dfrac{1}{2x^2}\right)dx + I = 2(e - 1) + \dfrac{1}{2}\left(1 - \dfrac{1}{e}\right) + 1 - \dfrac{2}{e} = 2e - \dfrac{1}{2} - \dfrac{5}{2e} \text{ u.a.} \approx 4{,}02 \text{ u.a.}$$
