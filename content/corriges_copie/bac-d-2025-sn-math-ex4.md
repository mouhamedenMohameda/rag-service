**1. a)** On dérive terme à terme avec $(x^2)' = 2x$ et $(\ln x)' = \dfrac{1}{x}$. Sur $I$, $x > 0$, donc les deux termes de la dérivée sont strictement positifs. Les limites aux bornes viennent de $\ln x \to -\infty$ en $0^+$ et $\ln x \to +\infty$ en $+\infty$.
$$g'(x) = 2x + \dfrac{1}{x}, \qquad \lim\limits_{x \to 0^+} (x^2 - 1) = -1$$

Conclusion : $g'(x) = 2x + \dfrac{1}{x} > 0$ pour tout $x > 0$ : $g$ est strictement croissante sur $I$ (de $-\infty$ en $0^+$ à $+\infty$ en $+\infty$).

**b)** On calcule $g(1)$ avec $\ln 1 = 0$. Une fonction strictement croissante qui s'annule en $1$ est négative avant $1$ et positive après.
$$x < 1 \Rightarrow g(x) < g(1) = 0, \qquad x > 1 \Rightarrow g(x) > g(1) = 0$$

Conclusion : $g(1) = 1 - 1 + \ln 1 = 0$. Comme $g$ est croissante : $g(x) < 0$ sur $]0;1[$, $g(1) = 0$, $g(x) > 0$ sur $]1;+\infty[$.

**2. a)** En $0^+$, $\ln x \to -\infty$ et $2x \to 0^+$, donc le quotient $\dfrac{\ln x}{2x}$ tend vers $-\infty$ (pas de forme indéterminée). En $+\infty$, on utilise la limite de référence $\lim\limits_{x \to +\infty} \dfrac{\ln x}{x} = 0$.
$$\dfrac{-\infty}{0^+} = -\infty, \qquad \dfrac{\ln x}{2x} = \dfrac{1}{2} \times \dfrac{\ln x}{x} \xrightarrow[x \to +\infty]{} 0$$

Conclusion : quand $x \to 0^+$, $\dfrac{\ln x}{2x} \to -\infty$, donc $f(x) = \dfrac{x}{2} - \dfrac{\ln x}{2x} \to +\infty$. Quand $x \to +\infty$, $\dfrac{\ln x}{x} \to 0$, donc $f(x) \to +\infty$.

**b)** Une limite infinie en $0$ donne une asymptote verticale. La droite $\Delta$ est asymptote en $+\infty$ quand $f(x) - \dfrac{x}{2} \to 0$ ; le signe de cette différence donne la position relative. Comme $2x > 0$, ce signe est celui de $-\ln x$.
$$f(x) - \dfrac{x}{2} = -\dfrac{\ln x}{2x}, \qquad -\ln x > 0 \iff x < 1, \qquad f(1) = \dfrac{1}{2}$$

Conclusion : $\lim\limits_{x \to 0^+} f(x) = +\infty$ : $x = 0$ est asymptote verticale. $f(x) - \dfrac{x}{2} = -\dfrac{\ln x}{2x} \to 0$ en $+\infty$ : $\Delta : y = \dfrac{x}{2}$ est asymptote oblique. Le signe de $-\dfrac{\ln x}{2x}$ est celui de $-\ln x$ : **$(C)$ est au-dessus de $\Delta$ sur $]0;1[$, au-dessous sur $]1;+\infty[$**, et la coupe en $\left(1\,;\dfrac{1}{2}\right)$.

**3. a)** On dérive $\dfrac{\ln x}{2x} = \dfrac{1}{2} \times \dfrac{\ln x}{x}$ avec $\left(\dfrac{u}{v}\right)' = \dfrac{u'v - uv'}{v^2}$, puis on met au même dénominateur $2x^2$.
$$\left(\dfrac{\ln x}{x}\right)' = \dfrac{\frac{1}{x} \times x - \ln x \times 1}{x^2} = \dfrac{1 - \ln x}{x^2}, \qquad \dfrac{1}{2} = \dfrac{x^2}{2x^2}$$

Conclusion : $f'(x) = \dfrac{1}{2} - \dfrac{\frac{1}{x} \times x - \ln x}{2x^2} = \dfrac{1}{2} - \dfrac{1 - \ln x}{2x^2} = \dfrac{x^2 - 1 + \ln x}{2x^2} = \dfrac{g(x)}{2x^2}$.

**b)** Le dénominateur $2x^2$ est strictement positif : $f'$ a le signe de $g$, étudié au 1. b). On reporte les limites du 2. a) et la valeur du minimum.
$$f(1) = \dfrac{1}{2} - \dfrac{\ln 1}{2} = \dfrac{1}{2}$$

Conclusion : $f'$ a le signe de $g$. $f(1) = \dfrac{1}{2}$.

| $x$ | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $+\infty$ | $\searrow$ | $\dfrac{1}{2}$ | $\nearrow$ | $+\infty$ |

**4. a)** Une tangente est parallèle à $\Delta$ quand elle a la même pente $\dfrac{1}{2}$. Avec l'écriture $f'(x) = \dfrac{1}{2} - \dfrac{1 - \ln x}{2x^2}$ du 3. a), l'équation se ramène à $1 - \ln x = 0$. On écrit ensuite $y = f'(e)(x - e) + f(e)$.
$$\ln x = 1 \iff x = e, \qquad f(e) = \dfrac{e}{2} - \dfrac{\ln e}{2e} = \dfrac{e}{2} - \dfrac{1}{2e}$$

Conclusion : $T \parallel \Delta \iff f'(x) = \dfrac{1}{2} \iff \dfrac{1 - \ln x}{2x^2} = 0 \iff x = e$. $f(e) = \dfrac{e}{2} - \dfrac{1}{2e}$ et $f'(e) = \dfrac{1}{2}$ :
$$T : y = \dfrac{1}{2}(x - e) + \dfrac{e}{2} - \dfrac{1}{2e} = \dfrac{x}{2} - \dfrac{1}{2e}.$$

**b)** On trace les deux droites parallèles $\Delta$ et $T$, puis $(C)$ avec l'asymptote verticale $x = 0$, le minimum, le point de contact avec $T$ et la position par rapport à $\Delta$ trouvée au 2. b).
$$\dfrac{1}{2e} \approx 0{,}18, \qquad f(e) \approx 1{,}18$$

Conclusion : construction : $\Delta$, $T$ (parallèle à $\Delta$, légèrement en dessous) et $(C)$ qui passe par $\left(1\,;\dfrac{1}{2}\right)$ (minimum).

**c)** On transforme l'équation pour faire apparaître $f$ : on divise par $2x > 0$. Les solutions sont alors les abscisses des points communs à $(C)$ et à la droite $y = \dfrac{x}{2} + m$, parallèle à $\Delta$. On compte ces points à l'aide des variations de $\psi(x) = f(x) - \dfrac{x}{2}$, dont la dérivée s'annule en $e$ (là où la tangente $T$ touche $(C)$).
$$\ln x + 2mx = 0 \iff \dfrac{\ln x}{2x} + m = 0 \iff m = -\dfrac{\ln x}{2x}, \qquad \psi(e) = -\dfrac{1}{2e}$$

Conclusion : $\ln x + 2mx = 0 \iff -\dfrac{\ln x}{2x} = m \iff f(x) = \dfrac{x}{2} + m$ : points communs de $(C)$ et de la droite $y = \dfrac{x}{2} + m$ (parallèle à $\Delta$). Posons $\psi(x) = -\dfrac{\ln x}{2x}$ : $\psi'(x) = -\dfrac{1 - \ln x}{2x^2}$, donc $\psi$ décroît de $+\infty$ à $\psi(e) = -\dfrac{1}{2e}$ sur $]0;e]$ (en s'annulant en $1$), puis croît de $-\dfrac{1}{2e}$ vers $0^-$. Donc l'équation $\psi(x) = m$ a :

- **aucune solution** si $m < -\dfrac{1}{2e}$ ;
- **une solution** si $m = -\dfrac{1}{2e}$ ;
- **deux solutions** si $-\dfrac{1}{2e} < m < 0$ ;
- **une solution** si $m \ge 0$.

**5.** Pour comparer $u_{n+1}$ et $u_n$, on compare $\dfrac{1}{n+1}$ et $\dfrac{1}{n}$, qui sont dans $]0;1]$, intervalle où $f$ est décroissante : une fonction décroissante renverse l'ordre. Pour la limite, on compose la limite de $\dfrac{1}{n}$ avec celle de $f$ en $0^+$.
$$\dfrac{1}{n+1} < \dfrac{1}{n} \le 1, \qquad u_n = \dfrac{1}{2n} - \dfrac{\ln\frac{1}{n}}{\frac{2}{n}} = \dfrac{1}{2n} + \dfrac{n\ln n}{2}$$

Conclusion : pour $n \ge 1$, $\dfrac{1}{n} \in\, ]0;1]$ et $f$ est décroissante sur $]0;1]$. Comme $\dfrac{1}{n+1} < \dfrac{1}{n}$, on a $f\left(\dfrac{1}{n+1}\right) > f\left(\dfrac{1}{n}\right)$, c'est-à-dire $u_{n+1} > u_n$ : **$(u_n)$ est croissante**. Comme $\dfrac{1}{n} \to 0^+$ et $\lim\limits_{x \to 0^+} f(x) = +\infty$ : **$\lim\limits_{n \to +\infty} u_n = +\infty$**. (Explicitement, $u_n = \dfrac{1}{2n} + \dfrac{n\ln n}{2}$.)
