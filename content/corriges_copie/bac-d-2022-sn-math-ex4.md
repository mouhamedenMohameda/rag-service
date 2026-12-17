**I. 1°** L'équation $(E) : y'' + 2y' + y = 0$ est linéaire du second ordre à coefficients constants. Son équation caractéristique est

$$r^2 + 2r + 1 = 0, \quad \text{soit} \quad (r + 1)^2 = 0.$$

Elle admet une racine double $r = -1$. On rappelle que dans ce cas les solutions sont les fonctions $x \mapsto (Ax + B)e^{rx}$, avec $A$ et $B$ réels.

Conclusion : la solution générale de $(E)$ est

$$y(x) = (Ax + B)e^{-x}, \quad A, B \in \mathbb{R}.$$

**2°** On cherche $h(x) = (Ax + B)e^{-x}$ avec les deux conditions :

- $h(0) = (0 + B)e^{0} = B$, donc $B = -1$ ;
- $h(-1) = (-A + B)e^{1} = 0$ ; comme $e \neq 0$, on a $-A + B = 0$, donc $A = B = -1$.

Conclusion : $h(x) = (-x - 1)e^{-x} = -(x + 1)e^{-x}$.

**II. 1° a)** *Limite de $f$ en $-\infty$.* Quand $x \to -\infty$ : $x + 1 \to -\infty$ et $-x \to +\infty$, donc $e^{-x} \to +\infty$. Par produit, $(x + 1)e^{-x} \to -\infty$, donc $-(x + 1)e^{-x} \to +\infty$ et

$$\lim\limits_{x \to -\infty} f(x) = +\infty.$$

*Limite de $\dfrac{f(x)}{x}$.* Pour $x < 0$ :

$$\dfrac{f(x)}{x} = -\left(1 + \dfrac{1}{x}\right)e^{-x} - \dfrac{1}{x}.$$

Quand $x \to -\infty$ : $1 + \dfrac{1}{x} \to 1$, $e^{-x} \to +\infty$ et $\dfrac{1}{x} \to 0$, donc $\lim\limits_{x \to -\infty} \dfrac{f(x)}{x} = -\infty$.

*Interprétation graphique* : $\Gamma$ admet en $-\infty$ une branche parabolique de direction l'axe $(Oy)$.

**b)** *Asymptote.* Pour tout réel $x$, $(x + 1)e^{-x} = xe^{-x} + e^{-x}$. Par croissance comparée, $\lim\limits_{x \to +\infty} xe^{-x} = 0$, et $\lim\limits_{x \to +\infty} e^{-x} = 0$. Donc $\lim\limits_{x \to +\infty} f(x) = -1$ : la droite $(\Delta)$ d'équation $y = -1$ est asymptote horizontale à $\Gamma$ en $+\infty$.

*Position relative.* On étudie le signe de

$$f(x) - (-1) = -(x + 1)e^{-x}.$$

Comme $e^{-x} > 0$, cette différence a le signe de $-(x + 1)$ :

- si $x < -1$, elle est positive : $\Gamma$ est au-dessus de $(\Delta)$ ;
- si $x > -1$, elle est négative : $\Gamma$ est au-dessous de $(\Delta)$ ;
- si $x = -1$, elle est nulle : $\Gamma$ et $(\Delta)$ se coupent au point $(-1 ; -1)$.

**2° a)** $f$ est dérivable sur $\mathbb{R}$. On dérive le produit $u\,v$ avec $u(x) = x + 1$, $u'(x) = 1$, $v(x) = e^{-x}$, $v'(x) = -e^{-x}$, en utilisant $(uv)' = u'v + uv'$ :

$$f'(x) = -\big[1 \times e^{-x} + (x + 1)(-e^{-x})\big] = -e^{-x} + (x + 1)e^{-x} = xe^{-x}.$$

Comme $e^{-x} > 0$ pour tout réel $x$, $f'(x)$ a le signe de $x$.

Conclusion : $f'(x) = xe^{-x}$ ; $f'(x) < 0$ sur $]-\infty ; 0[$, $f'(0) = 0$ et $f'(x) > 0$ sur $]0 ; +\infty[$.

**b)** $f$ est strictement décroissante sur $]-\infty ; 0]$ et strictement croissante sur $[0 ; +\infty[$. Son minimum vaut $f(0) = -(0 + 1)e^{0} - 1 = -2$. Les limites viennent de la question 1°.

| $x$ | $-\infty$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $+\infty$ | ↘ | $-2$ | ↗ | $-1$ |

**3° a)** *Sur $[0 ; +\infty[$* : $f$ est strictement croissante de $-2$ vers la limite $-1$, donc $f(x) < -1 < 0$ : $f$ ne s'annule pas.

*Sur $]-\infty ; 0]$* : $f$ est continue et strictement décroissante, de $+\infty$ à $-2$. Comme $0 \in \,]-2 ; +\infty[$, d'après le **théorème de la bijection** (une fonction continue et strictement monotone sur un intervalle y prend une fois et une seule chaque valeur comprise entre ses bornes), l'équation $f(x) = 0$ a une unique solution $\alpha$ sur cet intervalle.

*Encadrement* :

$$f(-1{,}3) = 0{,}3\,e^{1{,}3} - 1 \approx 0{,}10 > 0 \qquad \text{et} \qquad f(-1{,}2) = 0{,}2\,e^{1{,}2} - 1 \approx -0{,}34 < 0.$$

Comme $f(-1{,}3)$ et $f(-1{,}2)$ sont de signes contraires, on a $-1{,}3 < \alpha < -1{,}2$.

Conclusion : $\Gamma$ coupe $(Ox)$ en un unique point, d'abscisse $\alpha \in \,]-1{,}3 ; -1{,}2[$.

**b)** On dérive $f'(x) = xe^{-x}$ comme un produit :

$$f''(x) = 1 \times e^{-x} + x \times (-e^{-x}) = (1 - x)e^{-x}.$$

$e^{-x} > 0$, donc $f''(x)$ a le signe de $1 - x$ : positif pour $x < 1$, négatif pour $x > 1$. La dérivée seconde s'annule en $1$ en changeant de signe, donc $\Gamma$ admet un point d'inflexion d'abscisse $1$, avec

$$f(1) = -2e^{-1} - 1 = -\dfrac{2}{e} - 1 \approx -1{,}74.$$

Conclusion : $A\left(1 ; -\dfrac{2}{e} - 1\right)$ est le point d'inflexion de $\Gamma$.

**c)** On trace d'abord la droite $(\Delta) : y = -1$, puis on place les points utiles : le minimum $(0 ; -2)$, le point d'inflexion $A(1 ; -1{,}74)$, le point d'intersection $(-1 ; -1)$ avec $(\Delta)$ et le point $(\alpha ; 0)$ avec $\alpha \approx -1{,}25$. La courbe vient de $+\infty$ (branche verticale à gauche), passe au-dessus de $(\Delta)$ jusqu'en $x = -1$, descend jusqu'au minimum, remonte et se rapproche de $(\Delta)$ par en dessous en $+\infty$.
