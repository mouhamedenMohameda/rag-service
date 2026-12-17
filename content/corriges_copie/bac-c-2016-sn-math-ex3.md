**1) a)** On étudie le comportement de l'exposant $\dfrac{1}{x}$ de chaque côté de $0$.

À gauche : quand $x \to 0^-$ : $\dfrac{1}{x} \to -\infty$, donc $e^{1/x} \to 0$. Le produit de $x \to 0$ par $e^{1/x} \to 0$ tend vers $0$, qui est la valeur $f(0)$.

À droite : on a une forme « $0 \times \infty$ ». On pose $X = \dfrac{1}{x}$, qui tend vers $+\infty$ quand $x \to 0^+$ ; alors $x = \dfrac{1}{X}$ et $f(x) = \dfrac{e^X}{X}$. Par croissance comparée, $\dfrac{e^X}{X} \to +\infty$.

Conclusion : quand $x \to 0^-$ : $\dfrac{1}{x} \to -\infty$, donc $e^{1/x} \to 0$ et $f(x) \to 0 = f(0)$ : $f$ est **continue à gauche en $0$**. Quand $x \to 0^+$ : avec $X = \dfrac{1}{x} \to +\infty$, $f(x) = \dfrac{e^X}{X} \to +\infty$ : la droite $x = 0$ est **asymptote verticale** (à droite).

**b)** Le quotient $\dfrac{f(x) - f(0)}{x - 0} = \dfrac{f(x)}{x}$ est le taux d'accroissement de $f$ en $0$. Pour $x < 0$, il vaut $e^{1/x}$, qui tend vers $0$ d'après a).

Conclusion (première limite) : $\lim\limits_{x \to 0^-} \dfrac{f(x)}{x} = \lim\limits_{x \to 0^-} e^{1/x} = 0$ : $f$ est dérivable à gauche en $0$ avec $f'_g(0) = 0$ ; $(C)$ admet en $O$ une **demi-tangente horizontale** (à gauche).

Pour les deux autres limites, on pose $u = \dfrac{1}{x}$, de sorte que $x = \dfrac{1}{u}$ ; on a $u \to 0$ quand $x \to \pm\infty$. On utilise la limite de référence $\lim\limits_{u \to 0}\dfrac{e^u - 1}{u} = 1$ (nombre dérivé de l'exponentielle en $0$) :
$$f(x) - (x + 1) = x\big(e^{1/x} - 1\big) - 1 = \dfrac{e^u - 1 - u}{u} \to 0,$$
car $\dfrac{e^u - 1 - u}{u} = \dfrac{e^u - 1}{u} - 1 \to 1 - 1 = 0$.

Conclusion : la droite $y = x + 1$ est **asymptote oblique** en $-\infty$ et en $+\infty$.

**c)** Pour $x \neq 0$, $f$ est dérivable comme produit. La dérivée de $e^{1/x}$ est $-\dfrac{1}{x^2}e^{1/x}$ (forme $e^u$ avec $u = \dfrac{1}{x}$) :
$$f'(x) = e^{1/x} + x \times \left(-\dfrac{1}{x^2}\right)e^{1/x} = e^{1/x}\,\dfrac{x - 1}{x}.$$

Comme $e^{1/x} > 0$, $f'(x)$ est du signe de $\dfrac{x - 1}{x}$ : positif sur $]-\infty;0[$ et $]1;+\infty[$, négatif sur $]0;1[$, nul en $1$. On calcule $f(1) = e$. Aux bornes, la présence de l'asymptote $y = x + 1$ donne $f(x) \to -\infty$ en $-\infty$ et $f(x) \to +\infty$ en $+\infty$. En $0$, on reporte $f(0) = 0$ et $f'_g(0) = 0$ à gauche, et la limite $+\infty$ à droite.

| $x$ | $-\infty$ | | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ ‖ | $-$ | $0$ | $+$ | |
| $f(x)$ | $-\infty$ | ↗ | $0$ ‖ $+\infty$ | ↘ | $e$ | ↗ | $+\infty$ |

Conclusion : pour $x \neq 0$, $f'(x) = e^{1/x}\,\dfrac{x - 1}{x}$ ; $f$ croît sur $]-\infty;0]$, décroît sur $]0;1]$, croît sur $[1;+\infty[$, avec un minimum local $f(1) = e$.

**d)** On rassemble les éléments obtenus aux questions précédentes.

Conclusion : on trace l'asymptote $y = x + 1$, l'asymptote verticale $x = 0$ (à droite), la demi-tangente horizontale en $O$ (à gauche) et le minimum local $(1;e)$ avec tangente horizontale. À gauche, la courbe arrive en $O$ en s'aplatissant ; à droite, elle descend depuis $+\infty$ jusqu'à $(1;e)$ puis remonte en se rapprochant de $y = x + 1$.

**2) a)** Soit $h_n$ l'homothétie de centre $O$ et de rapport $n$ : elle associe à $M(x;y)$ le point $M'(nx;ny)$.

On compare $f_n(nx)$ et $f(x)$. Pour $x \neq 0$, l'exposant $\dfrac{n}{nx}$ se simplifie en $\dfrac{1}{x}$ :
$$f_n(nx) = nx\,e^{\frac{n}{nx}} = n\,xe^{\frac{1}{x}} = nf(x),$$
et $f_n(0) = 0 = nf(0)$.

Donc $M(x;y) \in (C) \iff y = f(x) \iff ny = f_n(nx) \iff h_n(M) \in (C_n)$. Comme $h_n$ est une bijection du plan, cela montre que l'image de $(C)$ est exactement $(C_n)$.

Conclusion : $(C_n) = h_n\big((C)\big)$, **rapport $n$**.

**b)** Une homothétie conserve la direction des droites : la tangente à $(C_n)$ en $h_n(M)$ est horizontale si et seulement si la tangente à $(C)$ en $M$ l'est. Sur $(C)$, cela se produit au point $(1;e)$ (et en $O$ pour la demi-tangente à gauche). Donc $M_n = h_n(1;e) = (n;ne)$ (et $O$).

(Directement : $f_n'(x) = e^{n/x}\,\dfrac{x - n}{x}$ s'annule pour $x = n$, et $f_n(n) = ne$.)

On cherche une droite qui contient tous les points $(n;ne)$ : leur ordonnée vaut $e$ fois leur abscisse, et $O$ vérifie aussi cette relation.

Conclusion : tous ces points vérifient $y = ex$ : ils sont sur la droite $\Delta : y = ex$.

**c)** On utilise a) avec $n = 2$, sans étudier $f_2$. $(C_2) = h_2\big((C)\big)$, avec $h_2$ de rapport $2 > 0$ qui conserve l'ordre des abscisses et des ordonnées. Les variations de $f_2$ sont celles de $f$ avec les abscisses et les ordonnées multipliées par $2$ : le minimum local $(1;e)$ devient $(2;2e)$, et le point $O$ reste fixe.

| $x$ | $-\infty$ | | $0$ | | $2$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $f_2(x)$ | $-\infty$ | ↗ | $0$ ‖ $+\infty$ | ↘ | $2e$ | ↗ | $+\infty$ |

Les asymptotes de $(C_2)$ sont les images de celles de $(C)$. L'image de la droite $y = x + 1$ par $h_2$ s'obtient en remplaçant $(x;y)$ par $\left(\dfrac{x}{2};\dfrac{y}{2}\right)$ : $\dfrac{y}{2} = \dfrac{x}{2} + 1$, soit $y = x + 2$.

Conclusion : $(C_2)$ admet l'asymptote verticale $x = 0$ (image de $x = 0$) et l'asymptote oblique $y = x + 2$ (image de $y = x + 1$ par $h_2$). On la construit point par point : à chaque point $M$ de $(C)$, on associe $M'$ tel que $\overrightarrow{OM'} = 2\overrightarrow{OM}$.
