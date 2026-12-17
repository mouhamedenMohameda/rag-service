**1. a)** On étudie séparément le numérateur et le dénominateur en $0^+$, avec $\lim\limits_{x \to 0^+} \ln x = -\infty$. Une limite infinie en $0$ donne une asymptote verticale.
$$\lim\limits_{x \to 0^+} (x + 1) = 1, \qquad \dfrac{1}{x} \xrightarrow[x \to 0^+]{} +\infty$$

Conclusion : en $0^+$ : $x + 1 + \ln x \to -\infty$ et $x \to 0^+$, donc $\lim\limits_{x \to 0^+} f(x) = -\infty$ : la droite $x = 0$ est **asymptote verticale**.

**b)** On sépare la fraction en trois termes, puis on utilise la limite de référence $\lim\limits_{x \to +\infty} \dfrac{\ln x}{x} = 0$. Une limite finie en $+\infty$ donne une asymptote horizontale.
$$\dfrac{x}{x} = 1, \qquad \dfrac{1}{x} \xrightarrow[x \to +\infty]{} 0$$

Conclusion : $f(x) = 1 + \dfrac{1}{x} + \dfrac{\ln x}{x} \to 1$ en $+\infty$ : $(D) : y = 1$ est **asymptote horizontale** en $+\infty$.

**2. a)** On dérive l'écriture $f(x) = 1 + \dfrac{1}{x} + \dfrac{\ln x}{x}$ terme à terme, le dernier comme un quotient $\dfrac{u}{v}$ avec $u = \ln x$ et $v = x$.
$$\left(\dfrac{1}{x}\right)' = -\dfrac{1}{x^2}, \qquad \left(\dfrac{\ln x}{x}\right)' = \dfrac{\frac{1}{x} \times x - \ln x}{x^2} = \dfrac{1 - \ln x}{x^2}$$

Conclusion : $f'(x) = -\dfrac{1}{x^2} + \dfrac{1 - \ln x}{x^2} = -\dfrac{\ln x}{x^2}$.

**b)** Comme $x^2 > 0$, le signe de $f'$ est celui de $-\ln x$ : positif sur $]0;1[$, négatif sur $]1;+\infty[$. On calcule la valeur du maximum.
$$f(1) = \dfrac{1 + 1 + 0}{1}$$

Conclusion : $f'(x)$ a le signe de $-\ln x$. $f(1) = 2$.

| $x$ | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | ‖ | $+$ | $0$ | $-$ | |
| $f(x)$ | ‖ $-\infty$ | ↗ | $2$ | ↘ | $1$ |

**c)** On découpe selon le tableau. Sur $]0;1]$, on applique le théorème des valeurs intermédiaires à une fonction continue et strictement croissante, puis on encadre $x_0$.
$$\ln 0{,}27 \approx -1{,}309, \qquad \ln 0{,}28 \approx -1{,}273$$

Conclusion : sur $[1;+\infty[$, $f(x) > 1 > 0$ : pas de solution. Sur $]0;1]$, $f$ croît strictement de $-\infty$ à $2$ : une seule solution $x_0$.

$f(0{,}27) \approx -0{,}15 < 0$ et $f(0{,}28) \approx 0{,}03 > 0$, donc $0{,}27 < x_0 < 0{,}28$.

**3. a)** Une fonction continue et strictement monotone sur un intervalle est une bijection de cet intervalle sur son image ; on lit l'image dans le tableau.
$$\lim\limits_{x \to 0^+} g(x) = -\infty, \qquad g(1) = 2$$

Conclusion : sur $I = ]0;1]$, $g$ est continue et strictement croissante : bijection de $I$ sur $J = ]-\infty;2]$.

**b)** La réciproque d'une bijection strictement croissante est strictement croissante ; on échange abscisses et ordonnées dans le tableau de $g$.
$$g(1) = 2 \iff g^{-1}(2) = 1$$

Conclusion : $g^{-1}$ est définie sur $]-\infty;2]$, strictement croissante, de $0$ (en $-\infty$) à $g^{-1}(2) = 1$.

| $x$ | $-\infty$ | | $2$ |
|---|---|---|---|
| $g^{-1}(x)$ | $0$ | ↗ | $1$ |

**4. a)** On s'appuie sur les asymptotes, le tableau et le point $(x_0;0)$. $(C')$ s'obtient par symétrie par rapport à $y = x$ : l'asymptote $x = 0$ devient $y = 0$, et la tangente horizontale en $(1;2)$ devient verticale en $(2;1)$.

Conclusion : $(C)$ : asymptotes $x = 0$ et $(D) : y = 1$, maximum $(1;2)$, point $(x_0;0)$. $(C')$ est la symétrique de la partie de $(C)$ sur $]0;1]$ par rapport à $y = x$ : elle a l'asymptote $y = 0$ en $-\infty$ et se termine en $(2;1)$ avec une tangente verticale.

**b)** On divise par $x > 0$ pour faire apparaître $f(x)$ ; les solutions sont alors les abscisses des points d'intersection de $(C)$ avec la droite horizontale $y = m$, qu'on lit dans le tableau du 2. b).
$$(m - 1)x = 1 + \ln x \iff m - 1 = \dfrac{1 + \ln x}{x}$$

Conclusion : pour $x > 0$ : $(m - 1)x = 1 + \ln x \iff m = 1 + \dfrac{1 + \ln x}{x} \iff f(x) = m$.

On cherche les points communs à $(C)$ et à la droite horizontale $y = m$ :
- si $m > 2$ : **aucune solution** ;
- si $m = 2$ : **une solution**, $x = 1$ ;
- si $1 < m < 2$ : **deux solutions** (une dans $]0;1[$, une dans $]1;+\infty[$) ;
- si $m \le 1$ : **une solution**, dans $]0;1[$.

**5. a)** On reconnaît la forme $u' \times u$ avec $u = \ln x$ et $u' = \dfrac{1}{x}$, dont une primitive est $\dfrac{u^2}{2}$.
$$\dfrac{(\ln e)^2}{2} - \dfrac{(\ln 1)^2}{2} = \dfrac{1}{2} - 0$$

Conclusion : $\displaystyle\int_1^e \dfrac{\ln x}{x}\,dx = \left[\dfrac{(\ln x)^2}{2}\right]_1^e = \dfrac{1}{2}$.

**b)** Comme $f > 0$ sur $[1;e]$, l'aire est $\displaystyle\int_1^e f(x)\,dx$ ; on utilise l'écriture du 1. b) et la linéarité, le dernier morceau étant l'intégrale du 5. a).
$$\int_1^e 1\,dx = e - 1, \qquad \int_1^e \dfrac{dx}{x} = \ln e - \ln 1 = 1$$

Conclusion : sur $[1;e]$, $f(x) > 1 > 0$, donc
$$A = \int_1^e \left(1 + \dfrac{1}{x}\right)dx + \dfrac{1}{2} = (e - 1) + 1 + \dfrac{1}{2} = e + \dfrac{1}{2} \text{ u.a.} \approx 3{,}22 \text{ u.a.}$$
