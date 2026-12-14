**1. a)** Pour dresser le tableau de variation, on étudie le signe de la dérivée, puis on calcule les limites aux bornes.

La fonction $g$ est dérivable sur $]0 ; +\infty[$ et
$$g'(x) = -2x - \dfrac{1}{x}.$$
Pour $x > 0$, les deux termes $-2x$ et $-\dfrac{1}{x}$ sont strictement négatifs, donc $g'(x) < 0$ : $g$ est strictement décroissante sur $]0 ; +\infty[$.

Limites :
- en $0^+$ : $-x^2 \to 0$ et $-\ln x \to +\infty$, donc $\displaystyle\lim_{x \to 0^+} g(x) = +\infty$ ;
- en $+\infty$ : $-x^2 \to -\infty$ et $-\ln x \to -\infty$, donc $\displaystyle\lim_{x \to +\infty} g(x) = -\infty$.

| $x$ | $0$ | | $+\infty$ |
|---|---|---|---|
| $g'(x)$ | | $-$ | |
| $g(x)$ | $+\infty$ | $\searrow$ | $-\infty$ |

Conclusion : $g'(x) = -2x - \dfrac{1}{x} < 0$ ; $g$ décroît strictement de $+\infty$ à $-\infty$.

**b)** On applique le théorème des valeurs intermédiaires à une fonction strictement monotone.

La fonction $g$ est continue et strictement décroissante sur $]0 ; +\infty[$, et elle prend toutes les valeurs de $]-\infty ; +\infty[$ (limites $+\infty$ et $-\infty$). La valeur $0$ est donc atteinte une seule fois : l'équation $g(x) = 0$ admet une unique solution $\alpha$.

Encadrement : on calcule
$$g\left(\dfrac{1}{e}\right) = -\dfrac{1}{e^2} - \ln\dfrac{1}{e} = 1 - \dfrac{1}{e^2} > 0 \quad \text{et} \quad g(1) = -1 - 0 = -1 < 0.$$
Comme $g$ change de signe entre $\dfrac{1}{e}$ et $1$, on a $\dfrac{1}{e} < \alpha < 1$ (valeur approchée : $\alpha \approx 0{,}653$).

Signe : $g$ est décroissante et s'annule en $\alpha$, donc $g$ est positive avant $\alpha$ et négative après.

Conclusion : $g(x) > 0$ sur $]0 ; \alpha[$, $g(\alpha) = 0$, $g(x) < 0$ sur $]\alpha ; +\infty[$.

**2. a)** On écrit $f(x) = -x + 1 + \dfrac{1 + \ln x}{x}$ et on étudie chaque terme quand $x \to 0^+$.

On a $-x + 1 \to 1$. Pour le quotient : $1 + \ln x \to -\infty$ et $\dfrac{1}{x} \to +\infty$ ; le produit $(1 + \ln x) \times \dfrac{1}{x}$ tend donc vers $-\infty$. Par somme :
$$\lim_{x \to 0^+} f(x) = -\infty.$$

Interprétation : la droite d'équation $x = 0$ (l'axe des ordonnées) est asymptote verticale à la courbe de $f$.

Conclusion : $\displaystyle\lim_{x \to 0^+} f(x) = -\infty$ et la droite $x = 0$ est asymptote verticale.

**b)** On calcule l'écart entre $f(x)$ et $1 - x$ :
$$f(x) - (1 - x) = \dfrac{1 + \ln x}{x} = \dfrac{1}{x} + \dfrac{\ln x}{x}.$$
Quand $x \to +\infty$, $\dfrac{1}{x} \to 0$ et, par croissances comparées, $\dfrac{\ln x}{x} \to 0$. Donc
$$\lim_{x \to +\infty}\big(f(x) - (1 - x)\big) = 0.$$

Interprétation : la droite d'équation $y = 1 - x$ est asymptote oblique à $(C)$ en $+\infty$.

Conclusion : la limite vaut $0$ et la droite $y = 1 - x$ est asymptote oblique à $(C)$ en $+\infty$.

**c)** La fonction $f$ est dérivable sur $]0 ; +\infty[$. On dérive le quotient $\dfrac{1 + \ln x}{x}$ avec $\left(\dfrac{u}{v}\right)' = \dfrac{u'v - uv'}{v^2}$, où $u = 1 + \ln x$, $u' = \dfrac{1}{x}$, $v = x$, $v' = 1$ :
$$\left(\dfrac{1 + \ln x}{x}\right)' = \dfrac{\frac{1}{x} \cdot x - (1 + \ln x)}{x^2} = \dfrac{1 - 1 - \ln x}{x^2} = -\dfrac{\ln x}{x^2}.$$

Donc
$$f'(x) = -1 - \dfrac{\ln x}{x^2} = \dfrac{-x^2 - \ln x}{x^2} = \dfrac{g(x)}{x^2}.$$

Comme $x^2 > 0$, $f'(x)$ a le signe de $g(x)$, étudié en 1. b) : $f$ est croissante sur $]0 ; \alpha]$ et décroissante sur $[\alpha ; +\infty[$. En $+\infty$, $f(x) = (1 - x) + \dfrac{1 + \ln x}{x}$ avec $1 - x \to -\infty$ et le quotient qui tend vers $0$, donc $f(x) \to -\infty$.

Valeur du maximum : comme $g(\alpha) = 0$, on a $\ln\alpha = -\alpha^2$. Donc
$$f(\alpha) = -\alpha + 1 + \dfrac{1 - \alpha^2}{\alpha} = -\alpha + 1 + \dfrac{1}{\alpha} - \alpha = 1 - 2\alpha + \dfrac{1}{\alpha} \approx 1{,}226.$$

| $x$ | $0$ | | $\alpha$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | |
| $f(x)$ | $-\infty$ | $\nearrow$ | $f(\alpha)$ | $\searrow$ | $-\infty$ |

Conclusion : $f'(x) = \dfrac{g(x)}{x^2}$ ; $f$ admet un maximum $f(\alpha) = 1 - 2\alpha + \dfrac{1}{\alpha} \approx 1{,}226$.

**d)** On trace d'abord les deux asymptotes : la droite $x = 0$ et la droite $y = 1 - x$. On place le maximum $\left(\alpha ; f(\alpha)\right) \approx (0{,}65 ; 1{,}23)$, où la tangente est horizontale.

Pour placer la courbe par rapport à l'asymptote oblique, on étudie le signe de $f(x) - (1 - x) = \dfrac{1 + \ln x}{x}$ : il est du signe de $1 + \ln x$, négatif pour $x < \dfrac{1}{e}$ et positif pour $x > \dfrac{1}{e}$. La courbe coupe donc l'asymptote au point d'abscisse $\dfrac{1}{e}$ et reste au-dessus d'elle ensuite.

Conclusion : la courbe part de $-\infty$ le long de l'axe des ordonnées, monte jusqu'au maximum $\left(\alpha ; f(\alpha)\right)$, puis descend en se rapprochant de la droite $y = 1 - x$ par au-dessus.

**3. a)** On étudie les limites de $f_m$ aux bornes, comme pour $f$. On écrit $1 + \ln x - \ln m = 1 + \ln\dfrac{x}{m}$.

En $0^+$ : $1 + \ln\dfrac{x}{m} \to -\infty$ et $\dfrac{m^2}{x} \to +\infty$, donc
$$f_m(x) = -x + 1 + m^2\,\dfrac{1 + \ln\frac{x}{m}}{x} \to -\infty.$$
La droite $x = 0$ est asymptote verticale de $(C_m)$.

En $+\infty$ :
$$f_m(x) - (1 - x) = \dfrac{m^2}{x}\left(1 + \ln x - \ln m\right) = m^2\left(\dfrac{1 - \ln m}{x} + \dfrac{\ln x}{x}\right) \to 0,$$
car $\dfrac{1}{x} \to 0$ et $\dfrac{\ln x}{x} \to 0$. La droite $y = 1 - x$ est asymptote oblique de $(C_m)$.

Ces deux droites ne dépendent pas de $m$. Elles se coupent au point d'abscisse $0$ et d'ordonnée $1 - 0 = 1$.

Conclusion : toutes les courbes $(C_m)$ ont les mêmes asymptotes $x = 0$ et $y = 1 - x$, qui se coupent au point **$G(0 ; 1)$**.

**b)** On cherche une homothétie de centre $G(0 ; 1)$ qui envoie $(C_1)$ sur $(C_m)$. L'homothétie $h$ de centre $G$ et de rapport $m$ associe au point $M(x ; y)$ le point $M'(X ; Y)$ tel que $\overrightarrow{GM'} = m\,\overrightarrow{GM}$, c'est-à-dire
$$X = mx, \qquad Y - 1 = m(y - 1).$$

Soit $M(x ; f(x))$ un point de $(C_1)$ (on remarque que $f_1 = f$). Alors
$$Y - 1 = m\left(f(x) - 1\right) = m\left(-x + \dfrac{1 + \ln x}{x}\right).$$
On exprime tout en fonction de $X = mx$ : $mx = X$, $\dfrac{m}{x} = \dfrac{m^2}{X}$ et $\ln x = \ln\dfrac{X}{m} = \ln X - \ln m$. Donc
$$Y - 1 = -X + \dfrac{m^2}{X}(1 + \ln X - \ln m), \quad \text{soit} \quad Y = f_m(X).$$
Le point $M'$ est donc sur $(C_m)$. Réciproquement, tout point de $(C_m)$ s'obtient ainsi, car $x = \dfrac{X}{m}$ décrit $]0 ; +\infty[$ quand $X$ décrit $]0 ; +\infty[$.

Conclusion : **$(C_m)$ est l'image de $(C_1)$ par l'homothétie de centre $G$ et de rapport $m$.**

**c)** D'après 3. b), $f_m(X) = 1 + m\left(f\left(\dfrac{X}{m}\right) - 1\right)$. Comme $m > 0$, la fonction $X \mapsto \dfrac{X}{m}$ est croissante et la multiplication par $m$ conserve l'ordre : $f_m$ a les mêmes variations que $f$, avec les abscisses multipliées par $m$.

Le maximum de $f$ en $\alpha$ devient un maximum de $f_m$ en $m\alpha$, de valeur
$$f_m(m\alpha) = 1 + m\left(f(\alpha) - 1\right) = 1 + m\left(\dfrac{1}{\alpha} - 2\alpha\right).$$
Les limites restent $-\infty$ en $0^+$ et en $+\infty$.

| $x$ | $0$ | | $m\alpha$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f_m(x)$ | $-\infty$ | $\nearrow$ | $1 + m\left(\dfrac{1}{\alpha} - 2\alpha\right)$ | $\searrow$ | $-\infty$ |

Conclusion : $f_m$ est croissante sur $]0 ; m\alpha]$ et décroissante sur $[m\alpha ; +\infty[$, avec un maximum égal à $1 + m\left(\dfrac{1}{\alpha} - 2\alpha\right)$.
