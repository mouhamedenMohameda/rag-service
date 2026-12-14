**1° a)** $(E)$ est une équation différentielle linéaire du second ordre à coefficients constants. On cherche les racines de l'équation caractéristique associée. Équation caractéristique : $r^2 - 6r + 8 = 0$, de discriminant $36 - 32 = 4$, de racines $r = \dfrac{6 - 2}{2} = 2$ et $r = \dfrac{6 + 2}{2} = 4$.

Deux racines réelles distinctes donnent des solutions combinaisons de deux exponentielles.

Conclusion : les solutions de $(E)$ sont les fonctions $y(x) = ae^{2x} + be^{4x}$, $a$ et $b$ réels.

**b)** On traduit les deux conditions. Passer par $A(0;-1)$ donne $y(0) = -1$ ; une tangente horizontale en ce point donne $y'(0) = 0$. Avec $y'(x) = 2ae^{2x} + 4be^{4x}$ :
$$y(0) = a + b = -1, \qquad y'(0) = 2a + 4b = 0.$$
Donc $a = -2b$, puis $-2b + b = -b = -1$ : $b = 1$, $a = -2$.

Conclusion :
$$y_0(x) = e^{4x} - 2e^{2x}.$$

**2° a)** En $-\infty$ : $e^{4x} \to 0$ et $e^{2x} \to 0$, donc $f(x) \to 0$ : la droite $y = 0$ est **asymptote horizontale** en $-\infty$.

En $+\infty$, on a une forme « $\infty - \infty$ » ; on factorise par le terme dominant $e^{4x}$ : $f(x) = e^{4x}\left(1 - 2e^{-2x}\right) \to +\infty$, car la parenthèse tend vers $1$. De même, $\dfrac{f(x)}{x} = \dfrac{e^{4x}}{x}\left(1 - 2e^{-2x}\right) \to +\infty$, car $\dfrac{e^{4x}}{x} \to +\infty$ par croissance comparée.

Conclusion : asymptote $y = 0$ en $-\infty$ ; en $+\infty$, $f(x) \to +\infty$ et $\dfrac{f(x)}{x} \to +\infty$ : **branche parabolique de direction $(Oy)$**.

**b)** On dérive et on factorise pour étudier le signe :
$$f'(x) = 4e^{4x} - 4e^{2x} = 4e^{2x}(e^{2x} - 1).$$
$4e^{2x} > 0$, et $e^{2x} - 1 \ge 0 \iff 2x \ge 0 \iff x \ge 0$ : $f'(x)$ est du signe de $x$. $f(0) = 1 - 2 = -1$.

| $x$ | $-\infty$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $0$ | ↘ | $-1$ | ↗ | $+\infty$ |

Conclusion : $f$ décroît de $0$ à $-1$ sur $]-\infty;0]$, puis croît de $-1$ à $+\infty$.

**3° a)** On applique le théorème de la bijection sur $I = ]-\infty;0]$, en lisant le tableau de variations.

Conclusion : $g$ est continue et strictement décroissante sur $]-\infty;0]$, de $0$ (limite non atteinte) à $-1$ : bijection de $I$ sur $J = [-1;0[$.

**b)** On reconnaît un taux d'accroissement. $g^{-1}(-1) = 0$, donc $\dfrac{g^{-1}(x)}{x + 1} = \dfrac{g^{-1}(x) - g^{-1}(-1)}{x - (-1)}$ : c'est le taux d'accroissement de $g^{-1}$ en $-1$ (avec $x \to -1^+$, car $x \in J$).

Une réciproque n'est pas dérivable au point image d'un point où la dérivée s'annule. Comme $g'(0) = 0$, $g^{-1}$ n'est pas dérivable en $-1$ : pour $x \in ]-1;0[$, $g^{-1}(x) < 0$ et $x + 1 > 0$, et
$$\lim\limits_{x \to -1^+}\dfrac{g^{-1}(x)}{x + 1} = -\infty.$$

**Interprétation :** $(C')$ admet au point $(-1;0)$ une **demi-tangente verticale** (symétrique de la tangente horizontale de $(C)$ en $(0;-1)$).

**c)** On ramène les points communs à une équation. Un point $M(x;y)$ est commun à $(C)$ et $(C')$ si $x \in [-1;0[$, $y = g(x)$ et $x = g(y)$ ; donc $g(g(x)) = x$.

Unicité : sur $]-\infty;0]$, avec $u = e^{2x} \in ]0;1]$ : $|g'(x)| = 4u(1 - u) \le 1$ (car $(2u - 1)^2 \ge 0$), avec égalité seulement pour $u = \dfrac{1}{2}$. La fonction $k(x) = g(g(x)) - x$ a pour dérivée $g'(g(x))\,g'(x) - 1 \le 0$, nulle au plus en un point isolé : $k$ est strictement décroissante et s'annule au plus une fois.

Existence : on cherche un point commun sur la droite $y = x$. Sur la droite $y = x$ : $h(x) = e^{4x} - 2e^{2x} - x$ vérifie $h(-0{,}6) \approx 0{,}09 > 0$ et $h(-0{,}5) \approx -0{,}10 < 0$. $h$ étant continue, elle s'annule donc en un $\alpha \in ]-0{,}6;-0{,}5[$ ($\alpha \approx -0{,}553$), et $B(\alpha;\alpha)$ est commun à $(C)$ et $(C')$.

Conclusion : c'est le seul point commun ; $B$ a pour abscisse $\alpha$, avec $-0{,}6 < \alpha < -0{,}5$.

**d)** On trace $(C)$ à partir du tableau, puis $(C')$ par symétrie par rapport à la droite $y = x$.

Conclusion : $(C')$ est la symétrique de la partie de $(C)$ d'abscisses négatives par rapport à $y = x$ : elle va de $(-1;0)$ (demi-tangente verticale) vers $-\infty$ quand $x \to 0^-$ (asymptote $x = 0$) et passe par $B$.

**e)** On résout $g(y) = x$ en $y$, à l'aide d'un changement d'inconnue qui donne une équation du second degré. Pour $x \in [-1;0[$ : $y = g^{-1}(x) \iff x = e^{4y} - 2e^{2y}$ avec $y \le 0$. En posant $X = e^{2y} \in ]0;1]$ : $X^2 - 2X - x = 0$, de discriminant réduit $1 + x \ge 0$, d'où $X = 1 - \sqrt{1 + x}$ (la racine $1 + \sqrt{1 + x}$ est $\ge 1$, et vaut $1$ seulement si $x = -1$, cas déjà couvert). On revient à $y$ par $y = \dfrac{1}{2}\ln X$.

Conclusion : pour $x \in [-1;0[$,
$$g^{-1}(x) = \dfrac{1}{2}\ln\left(1 - \sqrt{1 + x}\right).$$

**4° a)** On décrit le domaine, puis on utilise sa symétrie. Le domaine est limité par l'axe $(Oy)$ (de $(0;-1)$ à $O$), l'axe $(Ox)$ (de $O$ à $(-1;0)$), $(C')$ de $(-1;0)$ à $B$ et $(C)$ de $B$ à $(0;-1)$. Il est symétrique par rapport à la droite $y = x$.

Sur $[\alpha;0]$, $f(x) \le x$ ; la moitié du domaine située sous la droite $y = x$ a pour aire $\displaystyle\int_\alpha^0\big(x - f(x)\big)\,dx$ (aire entre deux courbes : intégrale de la courbe du dessus moins celle du dessous).

Conclusion : $S = 2\displaystyle\int_\alpha^0\big(x - f(x)\big)\,dx$.

**b)** On intègre terme à terme, avec les primitives $\dfrac{x^2}{2}$, $\dfrac{e^{4x}}{4}$ et $\dfrac{e^{2x}}{2}$ :
$$\int_\alpha^0\big(x - f(x)\big)\,dx = \left[\dfrac{x^2}{2} - \dfrac{e^{4x}}{4} + e^{2x}\right]_\alpha^0 = \dfrac{3}{4} - \dfrac{\alpha^2}{2} + \dfrac{e^{4\alpha}}{4} - e^{2\alpha}.$$

On simplifie grâce à la définition de $\alpha$. Comme $f(\alpha) = \alpha$ : $e^{4\alpha} = \alpha + 2e^{2\alpha}$, donc $\dfrac{e^{4\alpha}}{4} - e^{2\alpha} = \dfrac{\alpha}{4} - \dfrac{e^{2\alpha}}{2}$. Ainsi
$$S = \dfrac{3}{2} - \alpha^2 + \dfrac{\alpha}{2} - e^{2\alpha} \text{ u.a.}$$

Avec $e^{2\alpha} = 1 - \sqrt{1 + \alpha}$ (car $g^{-1}(\alpha) = \alpha$) : $S = \dfrac{1}{2} - \alpha^2 + \dfrac{\alpha}{2} + \sqrt{1 + \alpha}$.

Conclusion : $S = \dfrac{1}{2} - \alpha^2 + \dfrac{\alpha}{2} + \sqrt{1 + \alpha} \approx 0{,}59$ u.a.
