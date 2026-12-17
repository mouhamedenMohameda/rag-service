**I. 1.** On écrit l'équation sous la forme $ay'' + by' + cy = 0$, puis on résout l'équation caractéristique $ar^2 + br + c = 0$. Une racine double $r_0$ donne les solutions $(Ax + B)e^{r_0x}$.
$$y'' + y = 2y' \iff y'' - 2y' + y = 0, \qquad \Delta = (-2)^2 - 4 \times 1 \times 1 = 0$$

Conclusion : l'équation caractéristique de $y'' - 2y' + y = 0$ est $r^2 - 2r + 1 = (r - 1)^2 = 0$ : racine double $r = 1$. La solution générale est
$$y(x) = (Ax + B)e^x, \quad (A, B) \in \mathbb{R}^2.$$

**2.** On remplace $x$ par $0$ puis par $1$ dans la solution générale et on résout le système obtenu ; comme $e \neq 0$, la seconde condition donne $A + B = 0$.
$$g(0) = (0 + B)e^0 = B, \qquad g(1) = (A + B)e^1$$

Conclusion : $g(0) = B = -1$ et $g(1) = (A + B)e = 0$ donne $A = 1$. **$g(x) = (x - 1)e^x$.**

**II. 1. a)** En $-\infty$, on développe $(x - 1)e^x = xe^x - e^x$ et on utilise les limites de référence. En $+\infty$, on divise chaque terme par $x$ ; une limite infinie de $\dfrac{f(x)}{x}$ donne une branche parabolique de direction $(Oy)$.
$$\dfrac{x - 1}{x} = 1 - \dfrac{1}{x} \xrightarrow[x \to +\infty]{} 1, \qquad \lim\limits_{x \to +\infty} e^x = +\infty$$

Conclusion : $\lim\limits_{x \to -\infty} xe^x = 0$ et $\lim\limits_{x \to -\infty} e^x = 0$, donc $\lim\limits_{x \to -\infty} f(x) = 1$. En $+\infty$, $\dfrac{f(x)}{x} = \left(1 - \dfrac{1}{x}\right)e^x + \dfrac{1}{x} \to +\infty$. Interprétation : $\Gamma$ admet la droite $y = 1$ comme asymptote horizontale en $-\infty$, et une **branche parabolique de direction $(Oy)$** en $+\infty$.

**b)** Une limite finie en $-\infty$ donne une asymptote horizontale. Pour la position relative, on étudie le signe de $f(x) - 1$ ; comme $e^x > 0$, c'est le signe de $x - 1$.
$$f(x) - 1 = (x - 1)e^x + 1 - 1, \qquad f(1) = 0 + 1 = 1$$

Conclusion : $\lim\limits_{x \to -\infty} f(x) = 1$ : la droite $(\Delta) : y = 1$ est asymptote horizontale à $\Gamma$ en $-\infty$. $f(x) - 1 = (x - 1)e^x$ a le signe de $x - 1$ : $\Gamma$ est **au-dessous de $(\Delta)$ pour $x < 1$**, **au-dessus pour $x > 1$**, et la coupe au point $(1\,;1)$.

**2. a)** On dérive le produit $(x - 1)e^x$ avec $(uv)' = u'v + uv'$ ; la constante $1$ a une dérivée nulle. Puis on factorise par $e^x$.
$$u' = 1, \qquad v' = e^x, \qquad e^x + (x - 1)e^x = (1 + x - 1)e^x$$

Conclusion : $f'(x) = e^x + (x - 1)e^x = xe^x$. Comme $e^x > 0$, $f'(x)$ a le signe de $x$ : négatif sur $]-\infty;0[$, nul en $0$, positif sur $]0;+\infty[$.

**b)** On reporte le signe de $f'$, les limites du 1. et la valeur du minimum. En $+\infty$, $f(x)$ est un produit de facteurs qui tendent vers $+\infty$, plus $1$.
$$f(0) = (0 - 1)e^0 + 1, \qquad \lim\limits_{x \to +\infty} f(x) = +\infty$$

Conclusion : $f(0) = -1 + 1 = 0$.

| $x$ | $-\infty$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $1$ | $\searrow$ | $0$ | $\nearrow$ | $+\infty$ |

**3. a)** Un point d'inflexion correspond à une dérivée seconde qui s'annule en changeant de signe. On dérive $f'(x) = xe^x$ comme un produit ; $f''(x)$ a le signe de $x + 1$.
$$(xe^x)' = 1 \times e^x + x \times e^x, \qquad f(-1) = (-1 - 1)e^{-1} + 1$$

Conclusion : $f''(x) = e^x + xe^x = (x + 1)e^x$ s'annule en $-1$ en changeant de signe : **$\Gamma$ admet un point d'inflexion $A\left(-1\,;\,1 - \dfrac{2}{e}\right)$** (car $f(-1) = -2e^{-1} + 1$).

**b)** La tangente en $A$ a pour équation $y = f'(-1)(x + 1) + f(-1)$ ; on développe ensuite.
$$f'(-1) = -1 \times e^{-1}, \qquad -\dfrac{1}{e} \times 1 - \dfrac{2}{e} = -\dfrac{3}{e}$$

Conclusion : $f'(-1) = -e^{-1}$. $T : y = -\dfrac{1}{e}(x + 1) + 1 - \dfrac{2}{e}$, soit **$T : y = -\dfrac{1}{e}x + 1 - \dfrac{3}{e}$**.

**c)** On rassemble l'asymptote, la position relative, le tableau de variation, le point d'inflexion et sa tangente.
$$1 - \dfrac{2}{e} \approx 1 - 0{,}74 = 0{,}26$$

Conclusion : construction : on trace $(\Delta) : y = 1$, la tangente $T$ (pente $-\dfrac{1}{e} \approx -0{,}37$) et $\Gamma$, qui passe par $(0\,;0)$ (minimum, tangente horizontale), par $(1\,;1)$ et par $A(-1\,;\,0{,}26)$.
