**1) a)** En $+\infty$, tous les facteurs tendent vers $+\infty$. En $-\infty$, la forme « $-\infty \times 0$ » est indéterminée : on développe pour faire apparaître la limite de référence $\lim\limits_{x \to -\infty} xe^x = 0$.

En $+\infty$ : $2x + 3 \to +\infty$ et $e^{x+1} \to +\infty$, donc $\lim\limits_{x \to +\infty} g(x) = +\infty$.

En $-\infty$ : $(2x + 3)e^{x+1} = 2e\,xe^x + 3e^{x+1} \to 2e \times 0 + 0 = 0$.

Conclusion : $\lim\limits_{x \to +\infty} g(x) = +\infty$ et $\lim\limits_{x \to -\infty} g(x) = 1$.

**b)** On dérive le produit avec $(uv)' = u'v + uv'$ et $(e^{x+1})' = e^{x+1}$, puis on factorise par $e^{x+1} > 0$ pour lire le signe.

$$g'(x) = 2e^{x+1} + (2x + 3)e^{x+1} = (2x + 5)e^{x+1}.$$

$g'(x)$ est du signe de $2x + 5$ : il s'annule en $-\dfrac{5}{2}$.

$g\left(-\dfrac{5}{2}\right) = (-5 + 3)e^{-3/2} + 1 = -2e^{-3/2} + 1 \approx 0{,}55$.

Conclusion :

| $x$ | $-\infty$ | | $-\frac{5}{2}$ | | $+\infty$ |
|---|---|---|---|---|---|
| $g'(x)$ | | $-$ | $0$ | $+$ | |
| $g(x)$ | $1$ | ↘ | $1 - 2e^{-3/2}$ | ↗ | $+\infty$ |

**c)** Une fonction dont le minimum est strictement positif est strictement positive partout.

D'après le tableau, $g$ admet un minimum en $-\dfrac{5}{2}$, égal à $1 - 2e^{-3/2}$. Or $e^{3/2} \approx 4{,}48 > 2$, donc $2e^{-3/2} < 1$.

Conclusion : le minimum de $g$ est $1 - 2e^{-3/2} > 0$ (car $e^{3/2} > 2$), donc $g(x) > 0$ pour tout réel $x$.

**2) a)** On étudie chaque terme ; en $-\infty$, $(2x + 1)e^{x+1} \to 0$ par la même méthode qu'en 1) a).

En $-\infty$ : $x - 3 \to -\infty$ et $(2x + 1)e^{x+1} = 2e\,xe^x + e^{x+1} \to 0$.

En $+\infty$ : $x - 3 \to +\infty$ et $(2x + 1)e^{x+1} \to +\infty$.

Conclusion : $\lim\limits_{x \to -\infty} f(x) = -\infty$ et $\lim\limits_{x \to +\infty} f(x) = +\infty$.

**b)** On divise chaque terme par $x$ ; si $\dfrac{f(x)}{x} \to \pm\infty$, la courbe a une branche parabolique de direction $(Oy)$.

$$\dfrac{f(x)}{x} = 1 - \dfrac{3}{x} + \left(2 + \dfrac{1}{x}\right)e^{x+1}.$$

Quand $x \to +\infty$ : $2 + \dfrac{1}{x} \to 2$ et $e^{x+1} \to +\infty$.

Conclusion : $\dfrac{f(x)}{x} \to +\infty$ : **branche parabolique de direction $(Oy)$** en $+\infty$.

**c)** Une droite $y = ax + b$ est asymptote si $f(x) - (ax + b) \to 0$ ; le signe de cette différence donne la position relative.

$f(x) - (x - 3) = (2x + 1)e^{x+1} \to 0$ en $-\infty$ : la droite $D : y = x - 3$ est **asymptote oblique** en $-\infty$.

Comme $e^{x+1} > 0$, cette différence a le signe de $2x + 1$.

Conclusion : $(C)$ est au-dessous de $D$ sur $\left]-\infty;-\dfrac{1}{2}\right[$ et au-dessus sur $\left]-\dfrac{1}{2};+\infty\right[$. Elles se coupent en $\left(-\dfrac{1}{2};-\dfrac{7}{2}\right)$.

**3. a)** On dérive avec la formule du produit, puis on compare avec l'expression de $g(x)$.

$$f'(x) = 1 + 2e^{x+1} + (2x + 1)e^{x+1}.$$

Conclusion : $f'(x) = 1 + 2e^{x+1} + (2x + 1)e^{x+1} = 1 + (2x + 3)e^{x+1} = g(x)$.

**b)** Le signe de $f'$ est celui de $g$, connu grâce à 1) c).

Conclusion : $f'(x) = g(x) > 0$ : $f$ est strictement croissante sur $\mathbb{R}$, de $-\infty$ à $+\infty$.

| $x$ | $-\infty$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | | $+$ | |
| $f(x)$ | $-\infty$ | ↗ | $+\infty$ |

**4. a)** On applique le théorème de la bijection : continuité, stricte monotonie, et limites aux bornes pour l'intervalle image.

Conclusion : $f$ est continue et strictement croissante : elle réalise une bijection de $\mathbb{R}$ sur $J = \mathbb{R}$.

**b)** Comme $0 \in J$, il a un unique antécédent ; pour l'encadrement, on vérifie un changement de signe.

$f(0) = -3 + e \approx -0{,}28 < 0$ et $f(0{,}1) = -2{,}9 + 1{,}2e^{1{,}1} \approx 0{,}70 > 0$.

Conclusion : $0 \in J$ : une unique solution $\alpha$, et $0 < \alpha < 0{,}1$ ($\alpha \approx 0{,}03$).

**c)** On isole l'exponentielle dans $f(\alpha) = 0$, puis on applique $\ln$, ce qui est possible car les deux membres sont strictement positifs.

$f(\alpha) = 0 \iff (2\alpha + 1)e^{\alpha+1} = 3 - \alpha \iff e^{\alpha+1} = \dfrac{3 - \alpha}{2\alpha + 1}$ (car $2\alpha + 1 > 0$ et $3 - \alpha > 0$).

En prenant le logarithme : $\alpha + 1 = \ln\left(\dfrac{3 - \alpha}{2\alpha + 1}\right)$.

Conclusion : $\ln\left(\dfrac{3 - \alpha}{2\alpha + 1}\right) - \alpha = 1$.

**5. a)** Deux droites sont parallèles si elles ont le même coefficient directeur. Le coefficient directeur de la tangente au point d'abscisse $x$ est $f'(x)$, celui de $D$ est $1$.

La tangente est parallèle à $D$ $\iff f'(x) = 1 \iff (2x + 3)e^{x+1} = 0 \iff x = -\dfrac{3}{2}$ (car $e^{x+1} \neq 0$) : le point $A$ est unique.

$f\left(-\dfrac{3}{2}\right) = -\dfrac{3}{2} - 3 - 2e^{-1/2} = -\dfrac{9}{2} - 2e^{-1/2}$, donc
$$T : y = \left(x + \dfrac{3}{2}\right) - \dfrac{9}{2} - 2e^{-1/2} = x - 3 - 2e^{-1/2}.$$

Conclusion : $A$ a pour abscisse $-\dfrac{3}{2}$ et $T : y = x - 3 - 2e^{-1/2}$.

**b)** On rassemble les éléments trouvés pour le tracé.

Conclusion : on trace $D$, $T$ (parallèle à $D$, en dessous), le point $A\left(-\dfrac{3}{2};f\left(-\dfrac{3}{2}\right)\right) \approx (-1{,}5;-5{,}71)$, le point $\left(-\dfrac{1}{2};-\dfrac{7}{2}\right)$ et le point $(\alpha;0)$.

**c)** On transforme l'équation pour faire apparaître $f(x)$ d'un côté et une droite de pente $1$ de l'autre : les solutions sont alors les abscisses des points communs à $(C)$ et à cette droite.

$(2x + 1)e^{x+1} - m - 3 = 0 \iff x - 3 + (2x + 1)e^{x+1} = x + m \iff f(x) = x + m$.

On cherche les points communs à $(C)$ et à la droite $D_m : y = x + m$, parallèle à $D$ et à $T$.

La fonction $h(x) = (2x + 1)e^{x+1}$ a pour dérivée $(2x + 3)e^{x+1}$ : elle décroît de $0$ (en $-\infty$) jusqu'à $h\left(-\dfrac{3}{2}\right) = -2e^{-1/2}$, puis croît jusqu'à $+\infty$. Avec $h(x) = m + 3$ :
- si $m < -3 - 2e^{-1/2}$ ($D_m$ sous $T$) : **aucune solution** ;
- si $m = -3 - 2e^{-1/2}$ ($D_m = T$) : **une solution**, $x = -\dfrac{3}{2}$ ;
- si $-3 - 2e^{-1/2} < m < -3$ ($D_m$ entre $T$ et $D$) : **deux solutions** ;
- si $m \ge -3$ ($D_m$ est $D$ ou au-dessus) : **une solution**.

Conclusion : le nombre de solutions est $0$, $1$, $2$ ou $1$ selon la position de $D_m$ par rapport à $T$ et $D$, comme ci-dessus.
