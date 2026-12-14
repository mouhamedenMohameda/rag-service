**1. a)** On sépare la fraction pour isoler la constante $2$. En $0^+$, il n'y a pas de forme indéterminée dans $\dfrac{1 + 2\ln x}{x^2}$ : le numérateur tend vers $-\infty$ et le dénominateur vers $0$ en restant positif. Une limite infinie en $0$ donne une asymptote verticale.
$$\dfrac{2x^2 - 1 - 2\ln x}{x^2} = \dfrac{2x^2}{x^2} - \dfrac{1 + 2\ln x}{x^2}, \qquad \dfrac{-\infty}{0^+} = -\infty$$

Conclusion : $f(x) = 2 - \dfrac{1 + 2\ln x}{x^2}$. Quand $x \to 0^+$, $1 + 2\ln x \to -\infty$ et $x^2 \to 0^+$ : $\dfrac{1 + 2\ln x}{x^2} \to -\infty$ et $\lim\limits_{x \to 0^+} f(x) = +\infty$. La droite $x = 0$ est **asymptote verticale** à $(C)$.

**b)** En $+\infty$, on utilise la limite de référence $\lim\limits_{x \to +\infty} \dfrac{\ln x}{x^2} = 0$ (croissances comparées) et $\dfrac{1}{x^2} \to 0$. Une limite finie $\ell$ en $+\infty$ donne une asymptote horizontale $y = \ell$.
$$\dfrac{2\ln x}{x^2} = 2 \times \dfrac{\ln x}{x^2} \xrightarrow[x \to +\infty]{} 0$$

Conclusion : $f(x) = 2 - \dfrac{1}{x^2} - \dfrac{2\ln x}{x^2} \to 2$ en $+\infty$ (croissances comparées) : **$(D) : y = 2$ est asymptote horizontale** à $(C)$.

**c)** On étudie le signe de $f(x) - 2$ : le dénominateur $x^2$ est positif, donc le signe est celui de $-(1 + 2\ln x)$. On résout $1 + 2\ln x = 0$ avec la fonction exponentielle.
$$1 + 2\ln x < 0 \iff \ln x < -\dfrac{1}{2} \iff x < e^{-1/2} = \dfrac{1}{\sqrt{e}}$$

Conclusion : $f(x) - 2 = -\dfrac{1 + 2\ln x}{x^2}$ a le signe de $-(1 + 2\ln x)$ : positif pour $x < e^{-1/2}$, négatif pour $x > e^{-1/2}$. **$(C)$ est au-dessus de $(D)$ sur $\left]0;\dfrac{1}{\sqrt{e}}\right[$, au-dessous sur $\left]\dfrac{1}{\sqrt{e}};+\infty\right[$**, et coupe $(D)$ au point d'abscisse $\dfrac{1}{\sqrt{e}} \approx 0{,}61$.

**2. a)** On dérive $f(x) = 2 - \dfrac{1 + 2\ln x}{x^2}$ avec $\left(\dfrac{u}{v}\right)' = \dfrac{u'v - uv'}{v^2}$, où $u = 1 + 2\ln x$ et $v = x^2$, puis on simplifie par $x$.
$$u' = \dfrac{2}{x}, \qquad v' = 2x, \qquad v^2 = x^4, \qquad \dfrac{-4x\ln x}{x^4} = -\dfrac{4\ln x}{x^3}$$

Conclusion : $f'(x) = -\dfrac{\frac{2}{x} \times x^2 - (1 + 2\ln x) \times 2x}{x^4} = -\dfrac{2x - 2x - 4x\ln x}{x^4} = \dfrac{4\ln x}{x^3}$.

**b)** Sur $]0;+\infty[$, $x^3 > 0$ : $f'(x)$ a le signe de $\ln x$, négatif sur $]0;1[$ et positif sur $]1;+\infty[$. On reporte les limites du 1. et la valeur du minimum, avec $\ln 1 = 0$.
$$f(1) = \dfrac{2 - 1 - 0}{1} = 1$$

Conclusion : $f'$ a le signe de $\ln x$. $f(1) = 2 - 1 = 1$.

| $x$ | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $+\infty$ | $\searrow$ | $1$ | $\nearrow$ | $2$ |

**3. a)** On applique le théorème de la bijection : $g$ est continue et strictement croissante sur l'intervalle $I$, donc c'est une bijection de $I$ sur l'intervalle délimité par $g(1)$ et la limite en $+\infty$, qui n'est pas atteinte.
$$g(1) = f(1) = 1, \qquad \lim\limits_{x \to +\infty} g(x) = 2$$

Conclusion : $g$ est continue et strictement croissante sur $I = [1;+\infty[$ : bijection de $I$ sur $J = [g(1)\,;\lim\limits_{+\infty} g[ = [1\,;2[$.

**b)** La réciproque d'une bijection strictement croissante est strictement croissante ; elle échange abscisses et ordonnées : $g(1) = 1$ donne $g^{-1}(1) = 1$, et l'asymptote horizontale $y = 2$ de $(C)$ devient une asymptote verticale $x = 2$ de $(C')$.

Conclusion : $g^{-1}$ est définie sur $J = [1;2[$, strictement croissante, de $g^{-1}(1) = 1$ vers $+\infty$ quand $x \to 2^-$ (la droite $x = 2$ est asymptote verticale à $(C')$).

| $x$ | $1$ | | $2$ |
|---|---|---|---|
| $g^{-1}(x)$ | $1$ | $\nearrow$ | $+\infty$ |

**4.** On rassemble les éléments trouvés : les asymptotes, le minimum, le point d'intersection avec $(D)$ et la position relative du 1. c). Les courbes de $g$ et de $g^{-1}$ sont symétriques par rapport à la droite $y = x$.
$$\dfrac{1}{\sqrt{e}} \approx 0{,}61, \qquad f\left(\dfrac{1}{\sqrt{e}}\right) = 2$$

Conclusion : construction : $(D) : y = 2$ ; $(C)$ part de l'asymptote verticale $x = 0$, descend au minimum $(1\,;1)$, coupe $(D)$ en $\left(\dfrac{1}{\sqrt{e}}\,;\,2\right)$ — attention : elle est alors décroissante — puis remonte en restant sous $(D)$ ; $(C')$ est la symétrique de la partie de $(C)$ sur $[1;+\infty[$ par rapport à la droite $y = x$.
