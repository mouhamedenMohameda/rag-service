**1. a)** On cherche les limites du dénominateur $1 + e^x$, puis celles de son inverse.

En $-\infty$ : $\lim\limits_{x \to -\infty} e^x = 0$, donc $1 + e^x \to 1$ et $\lim\limits_{x \to -\infty} f(x) = 1$.

En $+\infty$ : $\lim\limits_{x \to +\infty} e^x = +\infty$, donc $1 + e^x \to +\infty$ et son inverse tend vers $0$ : $\lim\limits_{x \to +\infty} f(x) = 0$.

Une limite finie $\ell$ en l'infini se traduit par une asymptote horizontale $y = \ell$.

Conclusion : les droites $y = 1$ (en $-\infty$) et $y = 0$ (en $+\infty$) sont **asymptotes horizontales**.

**b)** $f$ est dérivable sur $\mathbb{R}$, de la forme $\dfrac{1}{u}$ avec $u(x) = 1 + e^x > 0$ et $u'(x) = e^x$. Avec $\left(\dfrac{1}{u}\right)' = -\dfrac{u'}{u^2}$ :
$$f'(x) = -\dfrac{e^x}{(1 + e^x)^2} < 0.$$

La dérivée est strictement négative car $e^x > 0$ et le carré est positif.

| $x$ | $-\infty$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $-\frac{1}{4}$ | $-$ | |
| $f(x)$ | $1$ | ↘ | $\frac{1}{2}$ | ↘ | $0$ |

Conclusion : $f$ est strictement décroissante, de $1$ à $0$. $f(0) = \dfrac{1}{2}$.

**c)** On applique le théorème de la bijection : $f$ est continue et strictement décroissante sur $\mathbb{R}$, donc elle réalise une bijection de $\mathbb{R}$ sur l'intervalle des valeurs limites, $J = \left]\lim\limits_{+\infty} f ; \lim\limits_{-\infty} f\right[ = ]0;1[$.

On cherche la réciproque en résolvant $y = f(x)$ pour $y \in ]0;1[$ :
$$y = \dfrac{1}{1 + e^x} \iff 1 + e^x = \dfrac{1}{y} \iff e^x = \dfrac{1 - y}{y} \iff x = \ln\dfrac{1 - y}{y}.$$
Le logarithme est bien défini car $\dfrac{1 - y}{y} > 0$ pour $0 < y < 1$.

Conclusion : $f$ est une bijection de $\mathbb{R}$ sur $J = ]0;1[$ et
$$f^{-1}(x) = \ln\left(\dfrac{1 - x}{x}\right), \quad x \in ]0;1[.$$

**2. a)** On utilise le critère : $\Omega(a;b)$ est centre de symétrie de $(C)$ si, pour tout $x$ tel que $a + x$ et $a - x$ sont dans l'ensemble de définition, $f(a - x) + f(a + x) = 2b$. Ici $a = 0$, $b = \dfrac{1}{2}$ et $\mathbb{R}$ est symétrique par rapport à $0$.

Pour tout réel $x$, on multiplie le numérateur et le dénominateur de $f(-x)$ par $e^x$ :
$$f(-x) + f(x) = \dfrac{1}{1 + e^{-x}} + \dfrac{1}{1 + e^x} = \dfrac{e^x}{e^x + 1} + \dfrac{1}{1 + e^x} = \dfrac{e^x + 1}{e^x + 1} = 1 = 2 \times \dfrac{1}{2}.$$

Conclusion : $\Omega\left(0;\dfrac{1}{2}\right)$ est centre de symétrie de $(C)$.

**b)** Un point $M(x;y)$ est sur les deux courbes si et seulement si $y = f(x)$ et $y = f^{-1}(x)$, c'est-à-dire $y = f(x)$ et $x = f(y)$, avec $x \in ]0;1[$. Alors $x = f(f(x))$.

On montre que l'équation $f(f(x)) = x$ a au plus une solution. Pour tout réel $t$, $(1 + e^t)^2 - 4e^t = (1 - e^t)^2 \ge 0$, donc $(1 + e^t)^2 \ge 4e^t$ et
$$|f'(t)| = \dfrac{e^t}{(1 + e^t)^2} \le \dfrac{1}{4}.$$
La fonction $k(x) = f(f(x)) - x$ a pour dérivée $k'(x) = f'(f(x))f'(x) - 1 \le \dfrac{1}{16} - 1 < 0$ : $k$ est strictement décroissante et s'annule au plus une fois.

On cherche un point commun sur la droite $y = x$. Si $f(x) = x$, alors $f(f(x)) = f(x) = x$. Or
$$f(x) = x \iff x(1 + e^x) = 1.$$
La fonction $h : x \mapsto x(1 + e^x)$ est continue et strictement croissante sur $[0;+\infty[$ (produit de deux fonctions positives croissantes). On évalue aux bornes : $0{,}4(1 + e^{0{,}4}) \approx 0{,}997 < 1$ et $0{,}5(1 + e^{0{,}5}) \approx 1{,}32 > 1$. Par le théorème des valeurs intermédiaires, elle prend donc la valeur $1$ une seule fois, en $\alpha \in ]0{,}4;0{,}5[$ ($\alpha \approx 0{,}401$).

Ainsi $\alpha$ est une solution de $f(f(x)) = x$ ; comme cette équation en a au plus une, toute intersection a pour abscisse $\alpha$ et pour ordonnée $f(\alpha) = \alpha$.

Conclusion : ce point $(\alpha;\alpha)$ est commun à $(C)$ et $(C')$, et c'est le seul, avec $0{,}4 < \alpha < 0{,}5$.

**c)** On rassemble les éléments de tracé.
- $(C)$ : asymptotes $y = 1$ et $y = 0$, centre de symétrie $\Omega$, passage par $(0;\frac{1}{2})$ et par $(\alpha;\alpha)$.
- $(C')$ : symétrique de $(C)$ par rapport à la droite $y = x$, donc asymptotes verticales $x = 0$ et $x = 1$, centre de symétrie $\left(\dfrac{1}{2};0\right)$ (image de $\Omega$), passage par $(\frac{1}{2};0)$ et par $(\alpha;\alpha)$.

Conclusion : les deux courbes, décroissantes, se croisent en $(\alpha;\alpha)$ sur la première bissectrice et sont symétriques l'une de l'autre par rapport à elle.

**d)** Le domaine est symétrique par rapport à la droite $y = x$ ; il est limité par l'axe $(Oy)$, $(C)$ de $(0;\frac{1}{2})$ à $(\alpha;\alpha)$, $(C')$ de $(\alpha;\alpha)$ à $(\frac{1}{2};0)$ et l'axe $(Ox)$.

Sur $[0;\alpha]$, la fonction $h$ de b) vérifie $h(x) \le 1$, donc $f(x) \ge x$ : $(C)$ est au-dessus de la droite $y = x$. La moitié du domaine située au-dessus de $y = x$ a pour aire $\displaystyle\int_0^\alpha \big(f(x) - x\big)\,dx$, donc
$$A = 2\int_0^\alpha f(x)\,dx - \alpha^2.$$

Pour intégrer $f$, on utilise l'indication $f(x) = \dfrac{e^{-x}}{e^{-x} + 1}$, de la forme $-\dfrac{u'}{u}$ avec $u(x) = 1 + e^{-x} > 0$. Une primitive de $\dfrac{e^{-x}}{e^{-x} + 1}$ est $-\ln(1 + e^{-x})$, donc
$$\int_0^\alpha f(x)\,dx = \Big[-\ln(1 + e^{-x})\Big]_0^\alpha = \ln 2 - \ln(1 + e^{-\alpha}).$$

On simplifie grâce à la relation qui définit $\alpha$. Comme $\alpha(1 + e^\alpha) = 1$ : $e^\alpha = \dfrac{1 - \alpha}{\alpha}$, $e^{-\alpha} = \dfrac{\alpha}{1 - \alpha}$ et $1 + e^{-\alpha} = \dfrac{1}{1 - \alpha}$. Ainsi $\displaystyle\int_0^\alpha f(x)\,dx = \ln 2 + \ln(1 - \alpha) = \ln\big(2(1 - \alpha)\big)$.

Conclusion :
$$A = 2\ln\big(2(1 - \alpha)\big) - \alpha^2 \text{ u.a.} \approx 0{,}20 \text{ u.a.}$$

**3) a)** Par définition, $I_1 = \displaystyle\int_0^\alpha f(t)\,dt$, intégrale calculée en 2. d) : $I_1 = \ln\big(2(1 - \alpha)\big)$.

On transforme l'expression proposée avec les propriétés du logarithme ($\alpha = \ln e^\alpha$) et la relation $e^\alpha = \dfrac{1 - \alpha}{\alpha}$ :
$$\ln(2\alpha) + \alpha = \ln(2\alpha e^\alpha) = \ln\left(2\alpha \times \dfrac{1 - \alpha}{\alpha}\right) = \ln\big(2(1 - \alpha)\big).$$

Conclusion : $I_1 = \alpha + \ln(2\alpha)$.

**b)** On factorise par $f(x)$ et on calcule $f(x) - 1$ au même dénominateur, $f(x) - 1 = \dfrac{1 - 1 - e^x}{1 + e^x} = \dfrac{-e^x}{1 + e^x}$ :
$$f^2(x) - f(x) = f(x)\big(f(x) - 1\big) = \dfrac{1}{1 + e^x} \times \dfrac{-e^x}{1 + e^x} = -\dfrac{e^x}{(1 + e^x)^2}.$$

Conclusion : on retrouve l'expression de 1. b) : $f^2(x) - f(x) = f'(x)$ pour tout réel $x$.

**c)** Par linéarité, puis en factorisant par $f^{n-1}(t)$ et en utilisant b) :
$$I_{n+1} - I_n = \int_0^\alpha \big(f^{n+1}(t) - f^n(t)\big)\,dt = \int_0^\alpha f^{n-1}(t)\big(f^2(t) - f(t)\big)\,dt = \int_0^\alpha f^{n-1}(t)f'(t)\,dt.$$

On reconnaît la forme $u^{n-1}u'$, de primitive $\dfrac{u^n}{n}$ :
$$I_{n+1} - I_n = \left[\dfrac{f^n(t)}{n}\right]_0^\alpha = \dfrac{f^n(\alpha) - f^n(0)}{n}.$$

Comme $f(\alpha) = \alpha$ et $f(0) = \dfrac{1}{2}$ :

Conclusion : $I_{n+1} - I_n = \dfrac{1}{n}\left(\alpha^n - \dfrac{1}{2^n}\right)$.

**d)** On étudie le signe de $I_{n+1} - I_n$. On sait que $0 < \alpha < \dfrac{1}{2}$ ; la fonction $x \mapsto x^n$ est strictement croissante sur $[0;+\infty[$, donc $\alpha^n < \dfrac{1}{2^n}$ et $I_{n+1} - I_n < 0$.

Pour le signe de $I_n$ : $f(t) > 0$ pour tout $t$, donc $f^n(t) > 0$ et, comme $\alpha > 0$, l'intégrale est strictement positive : $I_n > 0$.

On applique le théorème de la limite monotone.

Conclusion : $(I_n)$ est **décroissante**, elle est **positive** ; décroissante et minorée par $0$, elle est **convergente**.

**4. a)** On encadre l'intégrande. Sur $[0;\alpha]$, $f$ est décroissante, de $f(0) = \dfrac{1}{2}$ à $f(\alpha) = \alpha$ : $\alpha \le f(t) \le \dfrac{1}{2}$. Tous ces nombres sont positifs, donc en élevant à la puissance $n$ : $\alpha^n \le f^n(t) \le \dfrac{1}{2^n}$.

On intègre sur $[0;\alpha]$, intervalle de longueur $\alpha$ :
$$\alpha^{n+1} \le I_n \le \dfrac{\alpha}{2^n}.$$

Les deux bornes tendent vers $0$, car $0 < \alpha < 1$ et $0 < \dfrac{1}{2} < 1$.

Conclusion : $\alpha^{n+1} \le I_n \le \dfrac{\alpha}{2^n}$ et, par le théorème des gendarmes, $\lim\limits_{n \to +\infty} I_n = 0$.

**b)** On écrit $I_n$ comme $I_1$ plus une somme télescopique, puis on remplace chaque écart par la formule de 3. c) et $I_1$ par 3. a) :
$$I_n = I_1 + \sum_{k=1}^{n-1}(I_{k+1} - I_k) = \alpha + \ln(2\alpha) + \sum_{k=1}^{n-1}\dfrac{1}{k}\left(\alpha^k - \dfrac{1}{2^k}\right).$$

On isole la somme : $\displaystyle\sum_{k=1}^{n-1}\dfrac{1}{k}\left(\alpha^k - \dfrac{1}{2^k}\right) = I_n - \alpha - \ln(2\alpha)$. Comme $I_n \to 0$ d'après a) :

Conclusion :
$$\lim\limits_{n \to +\infty}\sum_{k=1}^{n-1}\dfrac{1}{k}\left(\alpha^k - \dfrac{1}{2^k}\right) = -\alpha - \ln(2\alpha) = -\ln\big(2(1 - \alpha)\big).$$
