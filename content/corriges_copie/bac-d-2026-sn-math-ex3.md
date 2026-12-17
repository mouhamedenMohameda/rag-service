**1. a)** Pour une équation $ay'' + by' + cy = 0$, on écrit l'équation caractéristique $ar^2 + br + c = 0$. Quand elle a deux racines réelles distinctes $r_1$ et $r_2$, les solutions sont $y = Ae^{r_1x} + Be^{r_2x}$.
$$\Delta = (-4)^2 - 4 \times 1 \times 3 = 4, \qquad r = \dfrac{4 \pm 2}{2}$$

Conclusion : l'équation caractéristique de $y'' - 4y' + 3y = 0$ est $r^2 - 4r + 3 = 0$, de racines $r = 1$ et $r = 3$. La solution générale est
$$y(x) = Ae^x + Be^{3x}, \quad (A, B) \in \mathbb{R}^2.$$

**b)** On traduit les deux conditions : la courbe passe par $P$ donne $h(0) = -2$, et une tangente horizontale en $P$ donne $h'(0) = 0$. On obtient un système de deux équations d'inconnues $A$ et $B$.
$$h'(x) = Ae^x + 3Be^{3x}, \qquad (A + 3B) - (A + B) = 0 - (-2) \iff 2B = 2$$

Conclusion : passer par $P(0\,;-2)$ : $h(0) = A + B = -2$ ; tangente horizontale en $P$ : $h'(0) = A + 3B = 0$. D'où $B = 1$ et $A = -3$ : **$h(x) = e^{3x} - 3e^x$**, c'est-à-dire $h = f$.

**2. a)** En $-\infty$, $3x \to -\infty$ et $x \to -\infty$, donc les deux exponentielles tendent vers $0$ : il n'y a pas de forme indéterminée. Une limite finie $\ell$ en $-\infty$ donne une asymptote horizontale $y = \ell$.
$$\lim\limits_{X \to -\infty} e^X = 0$$

Conclusion : $\lim\limits_{x \to -\infty} e^{3x} = \lim\limits_{x \to -\infty} e^x = 0$, donc $\lim\limits_{x \to -\infty} f(x) = 0$ : **$y = 0$ est asymptote horizontale** en $-\infty$.

**b)** En $+\infty$, $e^{3x} - 3e^x$ est une forme indéterminée « $\infty - \infty$ » : on factorise par $e^x$. Pour $\dfrac{f(x)}{x}$, on utilise la croissance comparée $\lim\limits_{x \to +\infty} \dfrac{e^x}{x} = +\infty$ ; une limite infinie donne une branche parabolique de direction $(Oy)$.
$$e^{3x} = e^x \times e^{2x}, \qquad \lim\limits_{x \to +\infty} \left(e^{2x} - 3\right) = +\infty$$

Conclusion : $f(x) = e^x\left(e^{2x} - 3\right) \to +\infty$. $\dfrac{f(x)}{x} = \dfrac{e^x}{x}\left(e^{2x} - 3\right) \to +\infty$ : **branche parabolique de direction $(Oy)$** en $+\infty$.

**c)** On dérive avec $(e^{ax})' = ae^{ax}$, puis on factorise par $3e^x > 0$. Le signe de $e^{2x} - 1$ s'obtient avec la croissance de l'exponentielle : $e^{2x} > 1 = e^0 \iff 2x > 0$.
$$(e^{3x})' = 3e^{3x}, \qquad (3e^x)' = 3e^x, \qquad 3e^{3x} = 3e^x \times e^{2x}$$

Conclusion : $f'(x) = 3e^{3x} - 3e^x = 3e^x\left(e^{2x} - 1\right)$, du signe de $e^{2x} - 1$ donc de $x$. $f(0) = 1 - 3 = -2$.

| $x$ | $-\infty$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $0$ | $\searrow$ | $-2$ | $\nearrow$ | $+\infty$ |

**3. a)** L'intersection avec $(Oy)$ est le point d'abscisse $0$. Pour l'intersection avec $(Ox)$, on résout $f(x) = 0$ avec la factorisation du 2. b) : $e^x \neq 0$, donc $e^{2x} - 3 = 0$, puis on applique $\ln$.
$$e^x\left(e^{2x} - 3\right) = 0 \iff e^{2x} = 3 \iff 2x = \ln 3$$

Conclusion : $(Oy)$ : $f(0) = -2$, point $(0\,;-2)$. $(Ox)$ : $f(x) = 0 \iff e^{2x} = 3 \iff x = \dfrac{\ln 3}{2}$, point $\left(\dfrac{\ln 3}{2}\,;0\right)$.

**b)** Une tangente parallèle à $(Ox)$ a une pente nulle : on résout $f'(x) = 0$. Comme $3e^x \neq 0$, il reste $e^{2x} = 1$.
$$e^{2x} = 1 \iff 2x = 0 \iff x = 0, \qquad y = f'(0)(x - 0) + f(0) = -2$$

Conclusion : $f'(x) = 0 \iff x = 0$ : le point est $(0\,;-2)$ et **$T : y = -2$**.

**4. a)** On applique le théorème de la bijection : $g$ est continue et strictement croissante sur l'intervalle $I$, donc c'est une bijection de $I$ sur l'intervalle délimité par $g(0)$ et la limite en $+\infty$.
$$g(0) = f(0) = -2, \qquad \lim\limits_{x \to +\infty} g(x) = +\infty$$

Conclusion : $g$ est continue et strictement croissante sur $I = [0;+\infty[$ : bijection de $I$ sur $J = [g(0)\,;+\infty[ = [-2\,;+\infty[$.

**b)** La réciproque d'une bijection strictement croissante est strictement croissante, définie sur $J$ ; elle échange abscisses et ordonnées : $g(0) = -2$ donne $g^{-1}(-2) = 0$.

Conclusion : $g^{-1}$ est définie sur $[-2\,;+\infty[$, strictement croissante, de $g^{-1}(-2) = 0$ vers $+\infty$.

| $x$ | $-2$ | | $+\infty$ |
|---|---|---|---|
| $g^{-1}(x)$ | $0$ | $\nearrow$ | $+\infty$ |

**c)** On reconnaît un taux d'accroissement de $g^{-1}$ en $-2$, car $g^{-1}(-2) = 0$. En posant $t = g^{-1}(x)$, ce taux est l'inverse du taux de $g$ en $0$ ; or $g'(0) = 0$ : l'inverse d'une quantité positive qui tend vers $0$ tend vers $+\infty$.
$$\dfrac{g^{-1}(x) - g^{-1}(-2)}{x - (-2)} = \dfrac{t - 0}{g(t) - g(0)} = \dfrac{1}{\dfrac{g(t) - g(0)}{t - 0}}, \qquad t \to 0^+ \text{ quand } x \to -2^+$$

Conclusion : $\dfrac{g^{-1}(x)}{x + 2} = \dfrac{g^{-1}(x) - g^{-1}(-2)}{x - (-2)}$ est le taux d'accroissement de $g^{-1}$ en $-2$. Comme $g'(0) = 0$ et $g'(t) > 0$ pour $t > 0$ (pente positive tendant vers $0$), ce taux tend vers $+\infty$ : $\lim\limits_{x \to -2^+} \dfrac{g^{-1}(x)}{x + 2} = +\infty$. Interprétation : $\Gamma'$ admet au point $(-2\,;0)$ une **demi-tangente verticale** (symétrique de la tangente horizontale $T$ de $\Gamma$).

**d)** On trace $\Gamma$ à partir du tableau de variation, de l'asymptote $y = 0$ en $-\infty$ et des points du 3. a). Les courbes de $g$ et de $g^{-1}$ sont symétriques par rapport à la droite $y = x$ ; la demi-tangente verticale du 4. c) aide au tracé de $\Gamma'$.
$$\dfrac{\ln 3}{2} \approx 0{,}55$$

Conclusion : construction : $\Gamma$, $T : y = -2$ (tangente en son point bas), $\Gamma'$ symétrique de la partie de $\Gamma$ sur $[0;+\infty[$ par rapport à $y = x$.

**5.** On transforme l'équation pour faire apparaître $f$ : on multiplie par $e^x > 0$, ce qui ne change pas les solutions. Les solutions sont alors les abscisses des points communs à $\Gamma$ et à la droite horizontale $y = -m$ ; on compte ces points avec le tableau de variation et l'asymptote $y = 0$.
$$e^{2x} \times e^x = e^{3x}, \qquad me^{-x} \times e^x = m, \qquad 3e^x$$

Conclusion : $e^{2x} + me^{-x} - 3 = 0$. En multipliant par $e^x > 0$ : $e^{3x} + m - 3e^x = 0 \iff f(x) = -m$. On lit le nombre de points d'intersection de $\Gamma$ avec la droite $y = -m$. $f$ est négative sur $]-\infty;\dfrac{\ln 3}{2}[$, de minimum $-2$ :

- $-m < -2$ (soit $m > 2$) : **aucune solution** ;
- $-m = -2$ ($m = 2$) : **une solution** ($x = 0$) ;
- $-2 < -m < 0$ ($0 < m < 2$) : **deux solutions** ;
- $-m \ge 0$ ($m \le 0$) : **une solution** (sur la branche croissante, pour $m = 0$ : $x = \dfrac{\ln 3}{2}$).
