**1° a)** On dérive terme à terme avec $(\ln x)' = \dfrac{1}{x}$, on réduit au même dénominateur $x$, puis on factorise $x^2 - 1 = (x - 1)(x + 1)$. Sur $I$, $x > 0$ et $x + 1 > 0$ : le signe est celui de $x - 1$.
$$(x^2)' = 2x, \qquad (-2\ln x)' = -\dfrac{2}{x}, \qquad 2x - \dfrac{2}{x} = \dfrac{2x^2 - 2}{x}$$

Conclusion : $g'(x) = 2x - \dfrac{2}{x} = \dfrac{2(x^2 - 1)}{x}$ : négative sur $]0;1[$, nulle en $1$, positive sur $]1;+\infty[$.

**b)** D'après a), $g$ décroît sur $]0;1]$ puis croît sur $[1;+\infty[$ : elle admet un minimum en $1$. Il suffit de montrer que ce minimum est positif.
$$g(1) = 1 + 2 - 2\ln 1 = 3$$

Conclusion : $g(1) = 3$. C'est le minimum de $g$, donc $g(x) \ge 3 > 0$ sur $I$.

**2° a)** En $0^+$, $\dfrac{\ln x}{x}$ n'est pas une forme indéterminée : $\ln x \to -\infty$ et $\dfrac{1}{x} \to +\infty$. En $+\infty$, on utilise la limite de référence $\lim\limits_{x \to +\infty} \dfrac{\ln x}{x} = 0$.
$$\lim\limits_{x \to 0^+} (x - 2) = -2, \qquad \lim\limits_{x \to +\infty} (x - 2) = +\infty$$

Conclusion : en $0^+$ : $\dfrac{\ln x}{x} \to -\infty$, donc $\lim\limits_{x \to 0^+} f(x) = -\infty$ : la droite $x = 0$ est **asymptote verticale**. En $+\infty$ : $\dfrac{\ln x}{x} \to 0$, donc $\lim\limits_{x \to +\infty} f(x) = +\infty$.

**b)** On calcule $f(x) - (x - 2)$ : si elle tend vers $0$ en $+\infty$, la droite est asymptote. Son signe donne la position relative ; comme $x > 0$, c'est le signe de $\ln x$.
$$f(x) - (x - 2) = 2\left(\dfrac{\ln x}{x}\right), \qquad f(1) = 1 - 2 + 0 = -1$$

Conclusion : $f(x) - (x - 2) = \dfrac{2\ln x}{x} \to 0$ en $+\infty$ : $\Delta : y = x - 2$ est **asymptote oblique**.

Cette différence a le signe de $\ln x$ : $\Gamma$ est au-dessous de $\Delta$ sur $]0;1[$, au-dessus sur $]1;+\infty[$, et elles se coupent en $(1;-1)$.

**3° a)** On dérive $x - 2$ et $2 \times \dfrac{\ln x}{x}$, ce dernier comme un quotient $\dfrac{u}{v}$ avec $u = \ln x$ et $v = x$, puis on réduit au même dénominateur $x^2$.
$$\left(\dfrac{u}{v}\right)' = \dfrac{u'v - uv'}{v^2}, \qquad \dfrac{1}{x} \times x - \ln x \times 1 = 1 - \ln x, \qquad 1 = \dfrac{x^2}{x^2}$$

Conclusion : $f'(x) = 1 + 2\,\dfrac{\frac{1}{x} \cdot x - \ln x}{x^2} = \dfrac{x^2 + 2 - 2\ln x}{x^2} = \dfrac{g(x)}{x^2}$.

**b)** Le signe de $f'$ est celui de $g$, puisque $x^2 > 0$ ; on utilise le résultat du 1° b) et les limites du 2° a).

Conclusion : $g(x) > 0$, donc $f'(x) > 0$ : $f$ est strictement croissante sur $I$, de $-\infty$ à $+\infty$.

| $x$ | $0$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | ‖ | $+$ | |
| $f(x)$ | ‖ $-\infty$ | ↗ | $+\infty$ |

**c)** On applique le théorème des valeurs intermédiaires à une fonction continue et strictement croissante dont l'image est $\mathbb{R}$, puis on encadre $\beta$ par deux calculs.
$$\ln 1{,}47 \approx 0{,}385, \qquad \ln 1{,}48 \approx 0{,}392$$

Conclusion : $f$ est continue et strictement croissante de $-\infty$ à $+\infty$ : $\Gamma$ coupe $(Ox)$ en un seul point $A(\beta;0)$.

$f(1{,}47) \approx -0{,}006 < 0$ et $f(1{,}48) \approx 0{,}010 > 0$, donc $1{,}47 < \beta < 1{,}48$.

**4° a)** La tangente au point d'abscisse $e$ a pour équation $y = f'(e)(x - e) + f(e)$ ; on utilise $\ln e = 1$ et la formule du 3° a).
$$g(e) = e^2 + 2 - 2 \times 1 = e^2, \qquad f(e) = e - 2 + 2 \times \dfrac{1}{e}$$

Conclusion : $f(e) = e - 2 + \dfrac{2}{e}$ et $f'(e) = \dfrac{g(e)}{e^2} = \dfrac{e^2}{e^2} = 1$ :
$$T : y = (x - e) + e - 2 + \dfrac{2}{e} = x - 2 + \dfrac{2}{e}.$$

$T$ est parallèle à $\Delta$.

**b)** On rassemble l'asymptote verticale, l'asymptote oblique avec la position relative, le point $A$ et la tangente $T$.

Conclusion : on trace l'asymptote $x = 0$, $\Delta$, le point $(1;-1)$ commun à $\Gamma$ et $\Delta$, le point $A(\beta;0)$ et la tangente $T$ au point d'abscisse $e$.

**c)** On transforme l'équation pour faire apparaître $f(x)$ : ses solutions sont les abscisses des points communs à $\Gamma$ et à une droite de coefficient directeur $1$. On confirme avec la fonction $k(x) = \dfrac{2\ln x}{x}$, dont on étudie les variations.
$$k'(x) = 2 \times \dfrac{1 - \ln x}{x^2}, \qquad k(e) = \dfrac{2}{e}, \qquad \lim\limits_{x \to 0^+} k(x) = -\infty, \qquad \lim\limits_{x \to +\infty} k(x) = 0$$

Conclusion : pour $x > 0$ : $(m + 2)x = 2\ln x \iff \dfrac{2\ln x}{x} = m + 2 \iff f(x) - (x - 2) = m + 2 \iff f(x) = x + m$.

On cherche les points communs à $\Gamma$ et à $D_m : y = x + m$, parallèle à $\Delta$ et à $T$.

$k(x) = \dfrac{2\ln x}{x}$ a pour dérivée $\dfrac{2(1 - \ln x)}{x^2}$ : elle croît de $-\infty$ jusqu'à $k(e) = \dfrac{2}{e}$, puis décroît vers $0$ (sans l'atteindre). L'équation $k(x) = m + 2$ a :
- **aucune solution** si $m > \dfrac{2}{e} - 2$ ;
- **une solution** ($x = e$) si $m = \dfrac{2}{e} - 2$ ($D_m = T$) ;
- **deux solutions** si $-2 < m < \dfrac{2}{e} - 2$ ;
- **une solution** si $m \le -2$.

**5° a)** Une fonction continue et strictement monotone sur un intervalle réalise une bijection de cet intervalle sur son image ; on lit l'image dans le tableau de variation.

Conclusion : $f$ est continue et strictement croissante : bijection de $I$ sur $J = \mathbb{R}$.

**b)** On cherche l'antécédent de $-1$ par $f$, puis on applique la formule $\left(f^{-1}\right)'(y_0) = \dfrac{1}{f'(x_0)}$ où $f(x_0) = y_0$ et $f'(x_0) \neq 0$.
$$f'(1) = \dfrac{g(1)}{1^2} = 3 \neq 0$$

Conclusion : $f(1) = 1 - 2 + 0 = -1$, donc $f^{-1}(-1) = 1$. $f'(1) = g(1) = 3$, donc $\left(f^{-1}\right)'(-1) = \dfrac{1}{f'(1)} = \dfrac{1}{3}$.

**c)** On utilise la symétrie par rapport à la droite $y = x$ : chaque point $(a;b)$ de $\Gamma$ donne le point $(b;a)$ de $(\Gamma')$, l'asymptote $x = 0$ devient $y = 0$, et $\Delta : y = x - 2$ devient $x = y - 2$, soit $y = x + 2$.

Conclusion : $(\Gamma')$ est la symétrique de $\Gamma$ par rapport à $y = x$ : elle passe par $(-1;1)$ et $(0;\beta)$, a l'asymptote horizontale $y = 0$ en $-\infty$ et l'asymptote oblique $y = x + 2$ en $+\infty$.
