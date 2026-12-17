**1° a)** En $+\infty$, la forme « $+\infty - \infty$ » est indéterminée : on factorise par $x$ et on utilise la croissance comparée $\lim\limits_{x \to +\infty} \dfrac{e^x}{x} = +\infty$. Le quotient $\dfrac{f(x)}{x}$ est le facteur entre parenthèses.
$$1 + \dfrac{2}{x} - \dfrac{e^x}{x} \to 1 + 0 - \infty = -\infty$$

Conclusion : $f(x) = x\left(1 + \dfrac{2}{x} - \dfrac{e^x}{x}\right)$ avec $\dfrac{e^x}{x} \to +\infty$, donc $\lim\limits_{x \to +\infty} f(x) = -\infty$ et $\lim\limits_{x \to +\infty} \dfrac{f(x)}{x} = -\infty$ : **branche parabolique de direction $(Oy)$** en $+\infty$.

**b)** En $-\infty$, $e^x \to 0$ et $x + 2 \to -\infty$. Une droite est asymptote oblique quand l'écart $f(x) - (x + 2)$ tend vers $0$.

Conclusion : $\lim\limits_{x \to -\infty} f(x) = -\infty$ et $f(x) - (x + 2) = -e^x \to 0$ : la droite $D : y = x + 2$ est **asymptote oblique** à $\Gamma$ en $-\infty$.

**c)** La position relative se lit sur le signe de l'écart $f(x) - (x + 2)$ ; une exponentielle est toujours strictement positive.

Conclusion : $f(x) - (x + 2) = -e^x < 0$ : $\Gamma$ est toujours **au-dessous** de $D$.

**2° a)** On dérive terme à terme, puis on compare $e^x$ à $1 = e^0$ (la fonction exponentielle est strictement croissante).
$$1 - e^x > 0 \iff e^x < 1 \iff x < 0, \qquad f(0) = 0 + 2 - 1$$

Conclusion : $f'(x) = 1 - e^x$, positive pour $x < 0$ et négative pour $x > 0$. $f(0) = 1$.

| $x$ | $-\infty$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | |
| $f(x)$ | $-\infty$ | ↗ | $1$ | ↘ | $-\infty$ |

**b)** Le maximum $1$ est positif : on applique le théorème de la bijection sur chacun des deux intervalles de monotonie, puis on encadre chaque solution par un changement de signe.
$$f(-1{,}9) = 0{,}1 - e^{-1{,}9}, \qquad f(-1{,}8) = 0{,}2 - e^{-1{,}8}, \qquad f(1{,}1) = 3{,}1 - e^{1{,}1}, \qquad f(1{,}2) = 3{,}2 - e^{1{,}2}$$

Conclusion : sur $]-\infty;0]$, $f$ croît strictement de $-\infty$ à $1$ : une seule solution $\alpha$. Sur $[0;+\infty[$, elle décroît strictement de $1$ à $-\infty$ : une seule solution $\beta$.

$f(-1{,}9) \approx -0{,}05 < 0$ et $f(-1{,}8) \approx 0{,}03 > 0$, donc $-1{,}9 < \alpha < -1{,}8$. $f(1{,}1) \approx 0{,}10 > 0$ et $f(1{,}2) \approx -0{,}12 < 0$, donc $1{,}1 < \beta < 1{,}2$.

**c)** On ne connaît pas $\alpha$ et $\beta$ exactement : on utilise la seule information qu'on a, $f(x) = 0$, qui permet de remplacer $e^x$ dans $f'(x)$.
$$x + 2 - e^x = 0 \iff e^x = x + 2$$

Conclusion : si $f(x) = 0$, alors $e^x = x + 2$ et $x + f'(x) = x + 1 - e^x = x + 1 - (x + 2) = -1$.

Donc $\alpha + f'(\alpha) = -1 = \beta + f'(\beta)$.

**3° a)** Une fonction continue et strictement monotone sur un intervalle réalise une bijection de cet intervalle sur son image ; elle admet donc une réciproque. L'image se lit dans le tableau de variation.

Conclusion : sur $I = ]-\infty;0]$, $h$ est continue et strictement croissante : c'est une bijection de $I$ sur $]-\infty;1]$, qui admet une réciproque $h^{-1}$.

**b)** La réciproque a le même sens de variation que $h$ ; on échange les ensembles de départ et d'arrivée, ainsi que les valeurs aux bornes.

Conclusion : $h^{-1}$ est définie sur $]-\infty;1]$, strictement croissante, à valeurs dans $]-\infty;0]$ :

| $x$ | $-\infty$ | | $1$ |
|---|---|---|---|
| $h^{-1}(x)$ | $-\infty$ | ↗ | $0$ |

**c)** On utilise $\left(h^{-1}\right)'(y_0) = \dfrac{1}{h'(x_0)}$ avec $h(x_0) = y_0$ et $h'(x_0) \neq 0$. Ici $y_0 = 0$, donc $x_0 = \alpha$ ; on remplace $e^\alpha$ par $\alpha + 2$ comme en 2° c).

Conclusion : $h(\alpha) = 0$ et $h'(\alpha) = 1 - e^\alpha = 1 - (\alpha + 2) = -(1 + \alpha) \neq 0$, donc
$$\left(h^{-1}\right)'(0) = \dfrac{1}{h'(\alpha)} = \dfrac{-1}{1 + \alpha}.$$

**4° a)** Dans un repère orthonormé, deux droites sont perpendiculaires quand le produit de leurs coefficients directeurs vaut $-1$. On résout donc $f'(x) = -1$, puis on écrit $y = f'(x_0)(x - x_0) + f(x_0)$.
$$1 - e^x = -1 \iff e^x = 2, \qquad e^{\ln 2} = 2$$

Conclusion : $D$ a pour coefficient directeur $1$. Une tangente perpendiculaire à $D$ a pour coefficient directeur $-1$ : $f'(x) = -1 \iff e^x = 2 \iff x = \ln 2$.

$f(\ln 2) = \ln 2 + 2 - 2 = \ln 2$, donc $A(\ln 2;\ln 2)$ et $T : y = -(x - \ln 2) + \ln 2$, soit $T : y = -x + 2\ln 2$.

**b)** On trace d'abord les droites et les points remarquables de $\Gamma$. La courbe de la réciproque est la symétrique par rapport à la droite $y = x$ : la tangente horizontale en $(0;1)$ devient verticale en $(1;0)$, et l'asymptote $y = x + 2$ devient $y = x - 2$.

Conclusion : $\Gamma$ : asymptote $D$ en $-\infty$, maximum $(0;1)$, points $(\alpha;0)$ et $(\beta;0)$, tangente $T$ en $A \approx (0{,}69;0{,}69)$. $\Gamma'$ est la symétrique de la partie de $\Gamma$ sur $]-\infty;0]$ par rapport à $y = x$ : elle passe par $(0;\alpha)$, finit en $(1;0)$ avec une tangente verticale, et a l'asymptote $y = x - 2$ en $-\infty$.
