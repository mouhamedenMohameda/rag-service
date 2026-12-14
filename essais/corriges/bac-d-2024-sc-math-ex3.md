**1. a)** Il n'y a pas de forme indéterminée : on regarde la limite de chaque facteur, avec $\lim\limits_{x \to -\infty} e^{-x} = +\infty$ et $\lim\limits_{x \to +\infty} e^{-x} = 0$. Pour $\dfrac{f(x)}{x}$, on divise le facteur $x + 1$ par $x$ ; une limite infinie donne une branche parabolique de direction $(Oy)$.
$$\dfrac{x + 1}{x} = 1 + \dfrac{1}{x} \xrightarrow[x \to -\infty]{} 1$$

Conclusion : quand $x \to -\infty$, $x + 1 \to -\infty$ et $1 + e^{-x} \to +\infty$ : $\lim\limits_{x \to -\infty} f(x) = -\infty$. Quand $x \to +\infty$, $x + 1 \to +\infty$ et $1 + e^{-x} \to 1$ : $\lim\limits_{x \to +\infty} f(x) = +\infty$.

$\dfrac{f(x)}{x} = \left(1 + \dfrac{1}{x}\right)(1 + e^{-x}) \to +\infty$ quand $x \to -\infty$ (car $e^{-x} \to +\infty$). Interprétation : $\Gamma$ admet en $-\infty$ une **branche parabolique de direction $(Oy)$**.

**b)** On développe $f(x) = (x + 1) + (x + 1)e^{-x}$ ; en $+\infty$, on utilise les croissances comparées $xe^{-x} = \dfrac{x}{e^x} \to 0$. Pour la position relative, $e^{-x} > 0$ : le signe de la différence est celui de $x + 1$.
$$(x + 1)e^{-x} = \dfrac{x}{e^x} + \dfrac{1}{e^x} \xrightarrow[x \to +\infty]{} 0$$

Conclusion : $f(x) - (x + 1) = (x + 1)e^{-x} \to 0$ quand $x \to +\infty$ : $(\Delta) : y = x + 1$ est asymptote oblique à $\Gamma$ en $+\infty$. Le signe de $(x + 1)e^{-x}$ est celui de $x + 1$ : **$\Gamma$ est au-dessus de $(\Delta)$ sur $]-1;+\infty[$, au-dessous sur $]-\infty;-1[$**, et la coupe en $(-1\,;0)$.

**2. a)** On dérive le produit $(x + 1)(1 + e^{-x})$ avec $(uv)' = u'v + uv'$ et $(e^{-x})' = -e^{-x}$, puis on simplifie.
$$u' = 1, \qquad v' = -e^{-x}, \qquad e^{-x} - (x + 1)e^{-x} = -xe^{-x}$$

Conclusion : $f'(x) = (1 + e^{-x}) - (x + 1)e^{-x} = 1 - xe^{-x}$.

**b)** On part de l'inégalité donnée et on la multiplie par un nombre strictement positif, ce qui conserve le sens de l'inégalité.
$$e^x \times e^{-x} = 1$$

Conclusion : pour tout $x$, $e^x > x$ ; en multipliant par $e^{-x} > 0$ : $1 > xe^{-x}$, donc $f'(x) = 1 - xe^{-x} > 0$.

**c)** La dérivée est strictement positive sur $\mathbb{R}$ ; on reporte les limites du 1. a).

Conclusion : $f$ est strictement croissante sur $\mathbb{R}$.

| $x$ | $-\infty$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | | $+$ | |
| $f(x)$ | $-\infty$ | $\nearrow$ | $+\infty$ |

**3. a)** Un point d'inflexion correspond à une dérivée seconde qui s'annule en changeant de signe. On dérive $f'(x) = 1 - xe^{-x}$ : $(xe^{-x})' = e^{-x} - xe^{-x}$. Le signe de $f''$ est celui de $x - 1$.
$$f''(x) = -(e^{-x} - xe^{-x}), \qquad f(1) = 2(1 + e^{-1}) = 2 + \dfrac{2}{e}$$

Conclusion : $f''(x) = -e^{-x} + xe^{-x} = (x - 1)e^{-x}$ s'annule en $1$ en changeant de signe : **point d'inflexion $A\left(1\,;\,2 + \dfrac{2}{e}\right)$** (car $f(1) = 2\left(1 + e^{-1}\right)$).

**b)** Deux droites sont parallèles quand elles ont le même coefficient directeur ; celui de $(\Delta)$ est $1$. On résout donc $f'(x) = 1$, puis on écrit la tangente $y = f'(0)(x - 0) + f(0)$.
$$f(0) = 1 \times (1 + 1) = 2, \qquad e^{-x} > 0$$

Conclusion : $T$ parallèle à $(\Delta)$ $\iff f'(x) = 1 \iff xe^{-x} = 0 \iff x = 0$ : il y a une seule telle tangente, au point d'abscisse $0$, où $f(0) = 2$ et $f'(0) = 1$ : **$T : y = x + 2$**.

**c)** On rassemble l'asymptote, la position relative, la tangente parallèle et le point d'inflexion.
$$2 + \dfrac{2}{e} \approx 2 + 0{,}74$$

Conclusion : construction : $(\Delta) : y = x + 1$, $T : y = x + 2$ (parallèles) et $\Gamma$ qui passe par $(-1\,;0)$, $(0\,;2)$, et $A(1\,;\,2{,}74)$.

**d)** On multiplie par $e^{-x}$ pour faire apparaître $f(x) - (x + 1)$ : les solutions sont les abscisses des points communs à $\Gamma$ et à une droite parallèle à $(\Delta)$. On confirme avec $\varphi(x) = (x + 1)e^{-x}$, dont on étudie les variations.
$$\varphi'(x) = e^{-x} - (x + 1)e^{-x} = -xe^{-x}, \qquad \varphi(-1) = 0$$

Conclusion : $(m - 1)e^x = x + 1 \iff m - 1 = (x + 1)e^{-x} \iff f(x) = x + m$ : les points communs de $\Gamma$ et de la droite $y = x + m$ (parallèle à $(\Delta)$). Posons $\varphi(x) = (x + 1)e^{-x}$ : $\varphi'(x) = -xe^{-x}$ ; $\varphi$ croît de $-\infty$ à $\varphi(0) = 1$ sur $]-\infty;0]$ puis décroît de $1$ vers $0^+$ sur $[0;+\infty[$ (elle est positive pour $x > -1$). L'équation $\varphi(x) = m - 1$ a donc :

- **aucune solution** si $m > 2$ ;
- **une solution** ($x = 0$) si $m = 2$ ;
- **deux solutions** si $1 < m < 2$ ;
- **une solution** si $m \le 1$ (pour $m = 1$, $x = -1$).
