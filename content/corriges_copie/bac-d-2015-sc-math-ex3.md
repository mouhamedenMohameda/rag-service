**1) a)** En $+\infty$, tous les facteurs tendent vers $+\infty$. En $-\infty$, la forme « $-\infty \times 0$ » est indéterminée : on développe pour faire apparaître la limite de référence $\lim\limits_{x \to -\infty} xe^x = 0$.

$(2x + 1)e^x = 2xe^x + e^x$.

Conclusion : $\lim\limits_{x \to +\infty} g(x) = +\infty$. En $-\infty$, $2xe^x \to 0$ et $e^x \to 0$, donc $\lim\limits_{x \to -\infty} g(x) = 1$.

**b)** On dérive le produit avec $(uv)' = u'v + uv'$, puis on factorise par $e^x > 0$ pour lire le signe.

$$g'(x) = 2e^x + (2x + 1)e^x = (2x + 3)e^x.$$

$g\left(-\dfrac{3}{2}\right) = (-3 + 1)e^{-3/2} + 1 = 1 - 2e^{-3/2}$.

Conclusion : $g'(x) = (2x + 3)e^x$, du signe de $2x + 3$. $g\left(-\dfrac{3}{2}\right) = 1 - 2e^{-3/2} \approx 0{,}55$.

| $x$ | $-\infty$ | | $-\frac{3}{2}$ | | $+\infty$ |
|---|---|---|---|---|---|
| $g'(x)$ | | $-$ | $0$ | $+$ | |
| $g(x)$ | $1$ | ↘ | $1 - 2e^{-3/2}$ | ↗ | $+\infty$ |

**c)** Une fonction dont le minimum est strictement positif est strictement positive partout. Ici $e^{3/2} \approx 4{,}48 > 2$, donc $2e^{-3/2} < 1$.

Conclusion : le minimum de $g$ est $1 - 2e^{-3/2} > 0$, donc $g(x) > 0$ pour tout réel $x$.

**2) a)** On étudie chaque terme ; en $-\infty$, $(2x - 1)e^x = 2xe^x - e^x \to 0$ comme en 1) a).

Conclusion : en $-\infty$ : $x + 2 \to -\infty$ et $(2x - 1)e^x \to 0$, donc $f(x) \to -\infty$. En $+\infty$ : $f(x) \to +\infty$.

**b)** On divise chaque terme par $x$ ; si $\dfrac{f(x)}{x} \to \pm\infty$, la courbe a une branche parabolique de direction $(Oy)$.

Quand $x \to +\infty$ : $2 - \dfrac{1}{x} \to 2$ et $e^x \to +\infty$.

Conclusion : $\dfrac{f(x)}{x} = 1 + \dfrac{2}{x} + \left(2 - \dfrac{1}{x}\right)e^x \to +\infty$ : **branche parabolique de direction $(Oy)$** en $+\infty$.

**c)** Une droite $y = ax + b$ est asymptote si $f(x) - (ax + b) \to 0$ ; comme $e^x > 0$, le signe de la différence est celui de $2x - 1$.

$f\left(\dfrac{1}{2}\right) = \dfrac{1}{2} + 2 + 0 = \dfrac{5}{2}$.

Conclusion : $f(x) - (x + 2) = (2x - 1)e^x \to 0$ en $-\infty$ : $D : y = x + 2$ est **asymptote oblique** en $-\infty$. Cette différence a le signe de $2x - 1$ : $(C)$ est au-dessous de $D$ sur $\left]-\infty;\dfrac{1}{2}\right[$, au-dessus sur $\left]\dfrac{1}{2};+\infty\right[$, et elles se coupent en $\left(\dfrac{1}{2};\dfrac{5}{2}\right)$.

**3)** On dérive avec la formule du produit, puis on compare avec l'expression de $g(x)$ ; son signe est connu grâce à 1) c).

$$f'(x) = 1 + 2e^x + (2x - 1)e^x.$$

Conclusion : $f'(x) = 1 + 2e^x + (2x - 1)e^x = 1 + (2x + 1)e^x = g(x) > 0$ : $f$ est strictement croissante sur $\mathbb{R}$, de $-\infty$ à $+\infty$.

| $x$ | $-\infty$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | | $+$ | |
| $f(x)$ | $-\infty$ | ↗ | $+\infty$ |

**4. a)** On applique le théorème de la bijection : continuité, stricte monotonie, et limites aux bornes pour l'intervalle image.

Conclusion : $f$ est continue et strictement croissante : bijection de $\mathbb{R}$ sur $J = \mathbb{R}$.

**b)** Comme $0 \in J$, il a un unique antécédent. Pour l'encadrement, on calcule $f$ aux bornes proposées et on cherche un changement de signe.

$0 \in J$ : l'équation $f(x) = 0$ a une unique solution $\alpha$.

**Attention, le sujet contient une erreur :** $f(-0{,}86) \approx -0{,}011$ et $f(-0{,}85) \approx -0{,}004$ sont **tous deux négatifs**, donc $\alpha$ n'est pas entre $-0{,}86$ et $-0{,}85$. En revanche $f(-0{,}84) \approx 0{,}003 > 0$, donc
$$-0{,}85 < \alpha < -0{,}84 \quad (\alpha \approx -0{,}844).$$

Conclusion : $\alpha$ est unique et $-0{,}85 < \alpha < -0{,}84$.

**5) a)** Deux droites sont parallèles si elles ont le même coefficient directeur : on résout $f'(x) = 1$, le coefficient de $D$.

La tangente est parallèle à $D$ $\iff f'(x) = 1 \iff (2x + 1)e^x = 0 \iff x = -\dfrac{1}{2}$ (car $e^x \neq 0$) : le point $A$ est unique.

$f\left(-\dfrac{1}{2}\right) = -\dfrac{1}{2} + 2 + (-2)e^{-1/2} = \dfrac{3}{2} - 2e^{-1/2} \approx 0{,}29$, donc $A\left(-\dfrac{1}{2};\dfrac{3}{2} - 2e^{-1/2}\right)$. La tangente est $y = 1 \times \left(x + \dfrac{1}{2}\right) + \dfrac{3}{2} - 2e^{-1/2}$.

Conclusion :
$$T : y = x + 2 - 2e^{-1/2}.$$

**b)** On rassemble les éléments trouvés pour le tracé ; $f(0) = 2 - 1 = 1$.

Conclusion : on trace $D$, $T$ (parallèle à $D$, en dessous), $A$, le point $\left(\dfrac{1}{2};\dfrac{5}{2}\right)$, le point $(0;1)$ et le point $(\alpha;0)$.

**c)** On transforme l'équation pour faire apparaître $f(x)$ d'un côté et une droite de pente $1$ de l'autre : les solutions sont les abscisses des points communs à $(C)$ et à cette droite.

$(2x - 1)e^x - m + 2 = 0 \iff (2x - 1)e^x = m - 2 \iff f(x) = x + m$ : on cherche les points communs à $(C)$ et à $D_m : y = x + m$.

$h(x) = (2x - 1)e^x$ a pour dérivée $(2x + 1)e^x$ : elle décroît de $0$ (en $-\infty$) jusqu'à $h\left(-\dfrac{1}{2}\right) = -2e^{-1/2}$, puis croît jusqu'à $+\infty$. L'équation $h(x) = m - 2$ a :
- **aucune solution** si $m < 2 - 2e^{-1/2}$ ;
- **une solution** ($x = -\frac{1}{2}$) si $m = 2 - 2e^{-1/2}$ ($D_m = T$) ;
- **deux solutions** si $2 - 2e^{-1/2} < m < 2$ ;
- **une solution** si $m \ge 2$.

Conclusion : le nombre de solutions dépend de la position de $D_m$ par rapport à $T$ et $D$, comme ci-dessus.
