On peut écrire $f(x) = \ln(x + 1) - 1 + \dfrac{1}{x + 1}$, car $\dfrac{x}{x + 1} = \dfrac{(x + 1) - 1}{x + 1} = 1 - \dfrac{1}{x + 1}$.

**1. a)** En $-1^+$, on a une forme « $-\infty + \infty$ ». Posons $u = x + 1 \to 0^+$ et réduisons au même dénominateur : $f(x) = \ln u - 1 + \dfrac{1}{u} = \dfrac{u\ln u - u + 1}{u}$. On utilise la limite de référence $\lim\limits_{u \to 0^+} u\ln u = 0$ : le numérateur tend vers $1$ et $u \to 0^+$, donc $f(x) \to +\infty$.

En $+\infty$ : $\ln(x + 1) \to +\infty$ et $\dfrac{x}{x + 1} \to 1$ (quotient des termes de plus haut degré), donc $f(x) \to +\infty$.

Pour le quotient, on fait apparaître la croissance comparée $\lim\limits_{X \to +\infty}\dfrac{\ln X}{X} = 0$ avec $X = x + 1$ :
$$\dfrac{f(x)}{x} = \dfrac{\ln(x + 1)}{x + 1} \times \dfrac{x + 1}{x} - \dfrac{1}{x + 1} \to 0 \times 1 - 0 = 0.$$

**Interprétation :** la droite $x = -1$ est **asymptote verticale** ; en $+\infty$, $(C)$ admet une **branche parabolique de direction $(Ox)$**.

**b)** On dérive l'écriture $f(x) = \ln(x + 1) - 1 + \dfrac{1}{x + 1}$, avec $\left(\dfrac{1}{u}\right)' = -\dfrac{u'}{u^2}$, puis on réduit au même dénominateur :
$$f'(x) = \dfrac{1}{x + 1} - \dfrac{1}{(x + 1)^2} = \dfrac{(x + 1) - 1}{(x + 1)^2} = \dfrac{x}{(x + 1)^2}.$$
Le dénominateur est un carré strictement positif : $f'(x)$ est du signe de $x$. On calcule $f(0) = \ln 1 - 0 = 0$.

| $x$ | $-1$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | ‖ $+\infty$ | ↘ | $0$ | ↗ | $+\infty$ |

Conclusion : $f$ est décroissante sur $]-1;0]$, croissante sur $[0;+\infty[$, avec un minimum $f(0) = 0$ ; donc $f(x) \ge 0$ sur $]-1;+\infty[$.

**c)** Un point d'inflexion correspond à un changement de signe de la dérivée seconde. On dérive $f'(x) = \dfrac{1}{x + 1} - \dfrac{1}{(x + 1)^2}$ terme à terme :
$$f''(x) = -\dfrac{1}{(x + 1)^2} + \dfrac{2}{(x + 1)^3} = \dfrac{-(x + 1) + 2}{(x + 1)^3} = \dfrac{1 - x}{(x + 1)^3}.$$
Sur $]-1;+\infty[$, $(x + 1)^3 > 0$ : $f''(x)$ a le signe de $1 - x$, positif avant $1$ et négatif après.

On calcule l'ordonnée : $f(1) = \ln 2 - \dfrac{1}{2}$.

Conclusion : $f''$ s'annule en changeant de signe en $x = 1$. $(C)$ admet le point d'inflexion $I\left(1;\ln 2 - \dfrac{1}{2}\right)$.

**d)** On rassemble les éléments obtenus.

Conclusion : on trace l'asymptote $x = -1$, le minimum $O(0;0)$ (tangente horizontale), le point d'inflexion $I$ ($\ln 2 - \frac{1}{2} \approx 0{,}19$) et la branche parabolique ; la courbe est convexe sur $]-1;1]$ et concave sur $[1;+\infty[$.

**2. a)** On intègre par parties avec $u(t) = \ln(1 + t)$, $u'(t) = \dfrac{1}{1 + t}$, $v'(t) = 1$, en prenant $v(t) = 1 + t$ (ce choix simplifie le produit $u'v = 1$) :
$$\int_0^x \ln(1 + t)\,dt = \big[(1 + t)\ln(1 + t)\big]_0^x - \int_0^x 1\,dt = (1 + x)\ln(1 + x) - x.$$

La primitive de $f$ qui s'annule en $0$ est $F(x) = \displaystyle\int_0^x f(t)\,dt$. Avec l'écriture $f(t) = \ln(1 + t) - 1 + \dfrac{1}{1 + t}$, on intègre chaque terme : $\displaystyle\int_0^x 1\,dt = x$ et $\displaystyle\int_0^x \dfrac{dt}{1 + t} = \ln(1 + x)$. Donc $F(x) = (1 + x)\ln(1 + x) - x - x + \ln(1 + x)$.

Conclusion : $\displaystyle\int_0^x \ln(1 + t)\,dt = (1 + x)\ln(1 + x) - x$ et
$$F(x) = (x + 2)\ln(x + 1) - 2x.$$

**b)** D'après 1. b), $f(x) \ge 0$ sur $\left[0;\dfrac{1}{n}\right]$ : l'aire est l'intégrale de $f$ entre $0$ et $\dfrac{1}{n}$, soit $F\left(\dfrac{1}{n}\right) - F(0) = F\left(\dfrac{1}{n}\right)$.

Conclusion :
$$A_n = F\left(\dfrac{1}{n}\right) = \left(\dfrac{1}{n} + 2\right)\ln\left(1 + \dfrac{1}{n}\right) - \dfrac{2}{n} \text{ u.a.}$$

**3) a)** On change d'indice ($j = k - 1$) et on reconnaît la somme des $n + 1$ premiers termes d'une suite géométrique de raison $-x \neq 1$ :
$$\sum_{k=1}^{n+1}(-1)^{k-1}x^{k-1} = \sum_{j=0}^{n}(-x)^j = \dfrac{1 - (-x)^{n+1}}{1 + x} = \dfrac{1}{1 + x} - \dfrac{(-1)^{n+1}x^{n+1}}{1 + x}.$$

Conclusion : en faisant passer le dernier terme de l'autre côté, on obtient l'égalité demandée.

**b)** L'égalité de a) est vraie pour tout $t \in [0;x]$. On l'intègre de $0$ à $x$, terme à terme (linéarité) :
- $\displaystyle\int_0^x \dfrac{dt}{1 + t} = \ln(1 + x)$ ;
- $\displaystyle\int_0^x t^{k-1}\,dt = \dfrac{x^k}{k}$ ;
- le dernier terme donne $(-1)^{n+1}\displaystyle\int_0^x \dfrac{t^{n+1}}{1 + t}\,dt$.

Conclusion : $\ln(1 + x) = \displaystyle\sum_{k=1}^{n+1} (-1)^{k-1}\dfrac{x^k}{k} + (-1)^{n+1}\int_0^x \dfrac{t^{n+1}}{1 + t}\,dt$.

**c)** On écrit $f(x) = \ln(1 + x) - x \times \dfrac{1}{1 + x}$. On multiplie l'égalité de a) par $x$ : $x \times \dfrac{1}{1 + x} = \displaystyle\sum_{k=1}^{n+1}(-1)^{k-1}x^k + \dfrac{(-1)^{n+1}x^{n+2}}{1 + x}$. On soustrait cette égalité à celle de b) et on regroupe les deux sommes :
$$f(x) = \sum_{k=1}^{n+1}(-1)^{k-1}\left(\dfrac{1}{k} - 1\right)x^k - \dfrac{(-1)^{n+1}x^{n+2}}{1 + x} + (-1)^{n+1}\int_0^x \dfrac{t^{n+1}}{1 + t}\,dt.$$

Conclusion : comme $\dfrac{1}{k} - 1 = \dfrac{1 - k}{k}$ et $-(-1)^{n+1} = (-1)^{n+2}$, c'est l'égalité demandée.

**d)** On encadre l'intégrande. Pour $t \in [0;x]$ : $t^{n+1} \ge 0$ et $1 + t \ge 1$, donc $0 \le \dfrac{t^{n+1}}{1 + t} \le t^{n+1}$.

On intègre sur $[0;x]$, avec $x > 0$ (les bornes sont dans le bon ordre), et $\displaystyle\int_0^x t^{n+1}\,dt = \dfrac{x^{n+2}}{n + 2}$.

Conclusion : $0 \le \displaystyle\int_0^x \dfrac{t^{n+1}}{1 + t}\,dt \le \dfrac{x^{n+2}}{n + 2}$.

**e)** D'après c), l'écart entre $f(x)$ et la somme est formé de deux termes. On majore leurs valeurs absolues : $\left|\dfrac{(-1)^{n+2}x^{n+2}}{x + 1}\right| = \dfrac{x^{n+2}}{1 + x} \le x^{n+2}$, et l'intégrale est majorée grâce à d) par $\dfrac{x^{n+2}}{n + 2} \le x^{n+2}$. Par l'inégalité triangulaire :
$$\left|f(x) - \sum_{k=1}^{n+1}(-1)^{k-1}\dfrac{1 - k}{k}x^k\right| \le \dfrac{x^{n+2}}{1 + x} + \dfrac{x^{n+2}}{n + 2} \le 2x^{n+2}.$$

Comme $0 < x < 1$, $x^{n+2} \to 0$ ; l'écart tend vers $0$.

Conclusion : $f(x) = \lim\limits_{n \to +\infty} \displaystyle\sum_{k=1}^{n+1}(-1)^{k-1}\dfrac{1 - k}{k}x^k$.
