**Partie A**

**1. a)** On dérive terme à terme ($\ln$ a pour dérivée $\dfrac{1}{x}$), puis on étudie le signe de $g'$ sur $]0;+\infty[$ : les deux termes sont positifs.
$$3x^2 > 0 \quad \text{et} \quad \dfrac{4}{x} > 0 \quad \text{pour } x > 0$$

Conclusion : $g'(x) = 3x^2 + \dfrac{4}{x} > 0$ sur $]0;+\infty[$ : $g$ est strictement croissante.

**b)** On calcule les limites aux bornes : en $0^+$, $x^3 - 2 \to -2$ et $4\ln x \to -\infty$ ; en $+\infty$, tous les termes variables tendent vers $+\infty$.

Conclusion : $\lim\limits_{x \to 0^+} g(x) = -\infty$ et $\lim\limits_{x \to +\infty} g(x) = +\infty$.

| $x$ | $0$ | | $+\infty$ |
|---|---|---|---|
| $g'(x)$ | ‖ | $+$ | |
| $g(x)$ | ‖ $-\infty$ | ↗ | $+\infty$ |

**2. a)** On applique le théorème de la bijection : une fonction continue et strictement monotone sur un intervalle réalise une bijection sur l'intervalle formé par ses limites aux bornes.

$g$ est continue sur $]0;+\infty[$ (somme de fonctions continues), strictement croissante d'après 1. a), avec les limites de 1. b).

Conclusion : $g$ est continue et strictement croissante : bijection de $]0;+\infty[$ sur $J = \mathbb{R}$.

**b)** Puisque $0$ appartient à $J$, il a un unique antécédent. Pour l'encadrement, on cherche un changement de signe.
$$g(1{,}1) = 1{,}331 - 2 + 4\ln 1{,}1, \qquad g(1{,}2) = 1{,}728 - 2 + 4\ln 1{,}2$$

Conclusion : $0 \in J$ : une unique solution $\alpha$. $g(1{,}1) \approx -0{,}29 < 0$ et $g(1{,}2) \approx 0{,}46 > 0$, donc $1{,}1 < \alpha < 1{,}2$.

**c)** $g$ est strictement croissante et s'annule en $\alpha$ : elle est négative avant $\alpha$ et positive après.

Conclusion : $g(x) < 0$ sur $]0;\alpha[$, $g(\alpha) = 0$, et $g(x) > 0$ sur $]\alpha;+\infty[$.

**Partie B**

**1. a)** En $0^+$, il n'y a pas de forme indéterminée dans $\dfrac{\ln x}{x^2}$ : le numérateur tend vers $-\infty$ et le quotient par $x^2 \to 0^+$ reste vers $-\infty$. Une limite infinie en $0$ donne une asymptote verticale.

$x - 1 \to -1$ en $0^+$.

Conclusion : en $0^+$ : $\ln x \to -\infty$ et $\dfrac{1}{x^2} \to +\infty$, donc $-\dfrac{2\ln x}{x^2} \to +\infty$ et $\lim\limits_{x \to 0^+} f(x) = +\infty$. La droite $x = 0$ est **asymptote verticale**.

**b)** En $+\infty$, on décompose $\dfrac{\ln x}{x^2}$ pour faire apparaître la limite de référence $\lim\limits_{x \to +\infty} \dfrac{\ln x}{x} = 0$. Une droite est asymptote oblique quand l'écart tend vers $0$.

$\dfrac{1}{x} \to 0$ et $\dfrac{\ln x}{x} \to 0$, et $x - 1 \to +\infty$.

Conclusion : $\dfrac{\ln x}{x^2} = \dfrac{1}{x} \times \dfrac{\ln x}{x} \to 0$ en $+\infty$. Donc $\lim\limits_{x \to +\infty} f(x) = +\infty$ et $\lim\limits_{x \to +\infty}\big(f(x) - (x - 1)\big) = 0$.

$\Delta : y = x - 1$ est **asymptote oblique** en $+\infty$.

**c)** On étudie le signe de l'écart $f(x) - (x - 1)$. Comme $\dfrac{2}{x^2} > 0$, il a le signe de $-\ln x$, positif sur $]0;1[$ et négatif sur $]1;+\infty[$.

Conclusion : $f(x) - (x - 1) = -\dfrac{2\ln x}{x^2}$ a le signe de $-\ln x$ : $(C)$ est au-dessus de $\Delta$ sur $]0;1[$, au-dessous sur $]1;+\infty[$, et elles se coupent en $(1;0)$.

**2. a)** On dérive $\dfrac{\ln x}{x^2}$ comme un quotient $\dfrac{u}{v}$ avec $u = \ln x$ ($u' = \dfrac{1}{x}$) et $v = x^2$ ($v' = 2x$), puis on simplifie par $x$ et on réduit au dénominateur $x^3$.
$$\left(\dfrac{\ln x}{x^2}\right)' = \dfrac{\frac{1}{x} \cdot x^2 - 2x\ln x}{x^4} = \dfrac{x - 2x\ln x}{x^4} = \dfrac{1 - 2\ln x}{x^3}$$

Conclusion : $f'(x) = 1 - 2\,\dfrac{\frac{1}{x} \cdot x^2 - 2x\ln x}{x^4} = 1 - \dfrac{2(1 - 2\ln x)}{x^3} = \dfrac{x^3 - 2 + 4\ln x}{x^3} = \dfrac{g(x)}{x^3}$.

**b)** On ne connaît pas $\alpha$ exactement : on exprime $\ln\alpha$ grâce à $g(\alpha) = 0$, on remplace dans $f(\alpha)$ et on réduit au même dénominateur $2\alpha^2$.
$$\alpha^3 - 2 + 4\ln\alpha = 0 \iff \ln\alpha = \dfrac{2 - \alpha^3}{4}, \qquad \dfrac{2\ln\alpha}{\alpha^2} = \dfrac{2 - \alpha^3}{2\alpha^2}$$

Conclusion : $g(\alpha) = 0$ donne $\ln\alpha = \dfrac{2 - \alpha^3}{4}$, donc
$$f(\alpha) = \alpha - 1 - \dfrac{2 - \alpha^3}{2\alpha^2} = \dfrac{2\alpha^3 - 2\alpha^2 - 2 + \alpha^3}{2\alpha^2} = \dfrac{3\alpha^3 - 2\alpha^2 - 2}{2\alpha^2}.$$

(Numériquement, $f(\alpha) \approx -0{,}06$.)

**c)** Comme $x^3 > 0$ sur $]0;+\infty[$, le signe de $f'$ est celui de $g$, donné en Partie A 2. c). Les limites viennent de 1. a) et 1. b).

Conclusion : $f'(x)$ a le signe de $g(x)$ :

| $x$ | $0$ | | $\alpha$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | ‖ | $-$ | $0$ | $+$ | |
| $f(x)$ | ‖ $+\infty$ | ↘ | $f(\alpha)$ | ↗ | $+\infty$ |

**3. a)** La tangente au point d'abscisse $1$ a pour équation $y = f'(1)(x - 1) + f(1)$. Deux droites d'un repère orthonormé sont perpendiculaires quand le produit de leurs coefficients directeurs vaut $-1$.
$$f(1) = 1 - 1 - \dfrac{2\ln 1}{1} = 0, \qquad g(1) = 1 - 2 + 0 = -1, \qquad f'(1) = \dfrac{g(1)}{1^3}$$

Conclusion : $f(1) = 0$ et $f'(1) = g(1) = -1$ : $T : y = -(x - 1)$, soit $y = -x + 1$.

Les coefficients directeurs de $T$ et de $\Delta$ sont $-1$ et $1$, de produit $-1$ : dans un repère orthonormé, $T$ est **perpendiculaire** à $\Delta$.

**b)** On cherche les zéros de $f$ sur chaque intervalle de monotonie. Sur $]0;\alpha]$, $f$ décroît et s'annule déjà en $1$ ; sur $[\alpha;+\infty[$, on applique le théorème de la bijection, puis on encadre par changement de signe.

Conclusion : $f(1) = 0$ avec $1 < \alpha$, et $f$ décroissante sur $]0;\alpha]$, donc $f(\alpha) < 0$. Sur $[\alpha;+\infty[$, $f$ est continue et strictement croissante de $f(\alpha) < 0$ à $+\infty$ : elle s'annule une seule fois, en $\beta$.

$f(1{,}3) \approx -0{,}010 < 0$ et $f(1{,}4) \approx 0{,}057 > 0$, donc $1{,}3 < \beta < 1{,}4$ ($\beta \approx 1{,}318$).

**c)** On place d'abord les droites, puis les points remarquables, et on trace $(C)$ en suivant le tableau de variation et la position par rapport à $\Delta$ (au-dessus avant $1$, au-dessous après).

Conclusion : on trace l'asymptote $x = 0$, l'asymptote $\Delta$, la tangente $T$ en $A(1;0)$, le minimum $(\alpha;f(\alpha))$ et le point $B(\beta;0)$.

**d)** On transforme l'équation pour faire apparaître $f(x)$ : on divise par $x^2 > 0$, puis on isole $f(x)$. Les solutions sont alors les abscisses des points communs à $(C)$ et à une droite qui dépend de $m$.

Conclusion : pour $x > 0$, en divisant par $x^2$ :
$$2x^3 - (m + 1)x^2 - 2\ln x = 0 \iff 2x - m - 1 - \dfrac{2\ln x}{x^2} = 0 \iff f(x) = -x + m.$$

On cherche les points communs à $(C)$ et à la droite $D_m : y = -x + m$, parallèle à $T$.

Posons $k(x) = f(x) + x = 2x - 1 - \dfrac{2\ln x}{x^2}$ : $k'(x) = \dfrac{2x^3 - 2 + 4\ln x}{x^3}$. Le numérateur est strictement croissant et s'annule en $1$. Donc $k$ décroît sur $]0;1]$, croît sur $[1;+\infty[$, avec $k(1) = 1$ et $k \to +\infty$ aux deux bornes. Ainsi :
- si $m < 1$ : **aucune solution** ;
- si $m = 1$ : **une solution**, $x = 1$ ($D_1 = T$) ;
- si $m > 1$ : **deux solutions**.

**4) a)** L'aire entre la courbe et l'axe des abscisses vaut l'intégrale de $|f|$ ; sur un intervalle où $f$ est négative, c'est l'opposé de l'intégrale de $f$.

D'après le tableau de variation, $f$ décroît de $f(1) = 0$ à $f(\alpha) < 0$, puis croît jusqu'à $f(\beta) = 0$.

Conclusion : sur $[1;\beta]$, $f(x) \le 0$ ($f(1) = f(\beta) = 0$ et $f$ négative entre les deux), donc $S = -\displaystyle\int_1^\beta f(x)\,dx$.

**b)** On intègre par parties : $\displaystyle\int_a^b uv' = [uv]_a^b - \int_a^b u'v$. Pour $S$, on intègre $x - 1$ directement et on utilise $I$ ; enfin $f(\beta) = 0$ permet de remplacer $\ln\beta$.
$$u'v = \dfrac{1}{x} \times \left(-\dfrac{1}{x}\right) = -\dfrac{1}{x^2}, \qquad \int_1^\beta \dfrac{dx}{x^2} = \left[-\dfrac{1}{x}\right]_1^\beta = 1 - \dfrac{1}{\beta}$$

Conclusion : par parties, avec $u = \ln x$ et $v' = \dfrac{1}{x^2}$ ($u' = \dfrac{1}{x}$, $v = -\dfrac{1}{x}$) :
$$I = \left[-\dfrac{\ln x}{x}\right]_1^\beta + \int_1^\beta \dfrac{dx}{x^2} = -\dfrac{\ln\beta}{\beta} - \dfrac{1}{\beta} + 1.$$

$$S = -\left[\dfrac{x^2}{2} - x\right]_1^\beta + 2I = -\dfrac{\beta^2}{2} + \beta - \dfrac{1}{2} + 2 - \dfrac{2}{\beta} - \dfrac{2\ln\beta}{\beta}.$$

Comme $f(\beta) = 0$, $\dfrac{2\ln\beta}{\beta} = \beta(\beta - 1)$, d'où
$$S = -\dfrac{3}{2}\beta^2 + 2\beta + \dfrac{3}{2} - \dfrac{2}{\beta} \text{ u.a.} \approx 0{,}013 \text{ u.a.}$$
