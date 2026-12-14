**1. a)** On étudie le signe de $u'$ et les limites aux bornes.
$$u'(x) = 2x + \dfrac{3}{x} > 0 \quad \text{sur } ]0;+\infty[,$$
comme somme de deux termes strictement positifs. En $0^+$, $x^2-3\to-3$ et $3\ln x\to-\infty$, donc $u(x) \to -\infty$ ; en $+\infty$, $u(x) \to +\infty$ (somme de termes tendant vers $+\infty$).

| $x$ | $0$ | | $+\infty$ |
|---|---|---|---|
| $u'(x)$ | | $+$ | |
| $u(x)$ | $-\infty$ | ↗ | $+\infty$ |

Conclusion : $u$ est strictement croissante sur $]0;+\infty[$, de $-\infty$ à $+\infty$.

**b)** On applique le théorème de la bijection, puis celui des valeurs intermédiaires sur $[1{,}4;1{,}41]$.

$u$ est continue et strictement croissante de $-\infty$ à $+\infty$, et $0$ est atteint une seule fois : l'équation $u(x) = 0$ a une unique solution $\alpha$. Avec $\ln1{,}4\approx0{,}3365$ et $\ln1{,}41\approx0{,}3436$ :
$$u(1{,}4) \approx -0{,}031 < 0 \qquad\text{et}\qquad u(1{,}41) \approx 0{,}019 > 0.$$

Conclusion : $1{,}4 < \alpha < 1{,}41$.

**c)** $u$ étant strictement croissante et nulle en $\alpha$, elle est négative avant $\alpha$ et positive après.

Conclusion : $u(x) < 0$ sur $]0;\alpha[$, $u(\alpha) = 0$, $u(x) > 0$ sur $]\alpha;+\infty[$.

**2. a)** On calcule la limite de chaque terme.

En $0^+$ : $\ln x\to-\infty$ et $\dfrac1x\to+\infty$, donc $\dfrac{\ln x}{x} \to -\infty$, puis $-\dfrac{3\ln x}{x} \to +\infty$ et $f(x) \to +\infty$ (asymptote verticale $x = 0$).

En $+\infty$ : $\dfrac{\ln x}{x} \to 0$ (croissances comparées) et $x-3\to+\infty$, donc $f(x) \to +\infty$.

Conclusion : $\lim_{0^+}f=+\infty$ et $\lim_{+\infty}f=+\infty$.

**b)** La droite $y=x-3$ est asymptote si $f(x)-(x-3)\to0$ en $+\infty$ ; le signe de cette différence donne la position.
$$f(x) - (x - 3) = -\dfrac{3\ln x}{x} \to 0 \quad (x\to+\infty).$$

$D : y = x - 3$ est **asymptote oblique**. La différence est du signe de $-\ln x$ (car $x>0$) :
- Sur $]0;1[$ : $\ln x < 0$, donc $(C)$ est **au-dessus** de $D$ ;
- sur $]1;+\infty[$ : $(C)$ est **au-dessous** de $D$ ;
- ils se coupent en $(1;-2)$.

Conclusion : $D$ est asymptote oblique ; $(C)$ est au-dessus de $D$ sur $]0;1[$ et au-dessous sur $]1;+\infty[$.

**3. a)** On dérive $\dfrac{\ln x}{x}$ comme un quotient, $\left(\dfrac{\ln x}{x}\right)'=\dfrac{1-\ln x}{x^2}$, puis on réduit au même dénominateur :
$$f'(x) = 1 - 3\,\dfrac{\frac{1}{x} \times x - \ln x}{x^2} = \dfrac{x^2 - 3 + 3\ln x}{x^2} = \dfrac{u(x)}{x^2},$$
du signe de $u(x)$ car $x^2>0$.

Pour le minimum, on simplifie $f(\alpha)$ grâce à la relation $u(\alpha) = 0$ : $3\ln\alpha = 3 - \alpha^2$, donc
$$f(\alpha) = \alpha - 3 - \dfrac{3 - \alpha^2}{\alpha} = 2\alpha - 3 - \dfrac{3}{\alpha} \approx -2{,}32.$$

| $x$ | $0$ | | $\alpha$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | ‖ $+\infty$ | ↘ | $f(\alpha)$ | ↗ | $+\infty$ |

Conclusion : $f$ décroît sur $]0;\alpha]$, croît sur $[\alpha;+\infty[$, et son minimum vaut $f(\alpha) = 2\alpha - 3 - \dfrac{3}{\alpha}$.

**b)** On rassemble les éléments des questions précédentes.

Conclusion : on trace l'asymptote $x = 0$, l'asymptote $D$, le point $(1;-2)$ commun à $(C)$ et $D$, et le minimum $(\alpha;f(\alpha))$.

**4.** L'aire entre la courbe et l'axe des abscisses est l'intégrale de $|f|$ ; on détermine donc d'abord le signe de $f$ sur $[1;e]$, puis on cherche une primitive, sachant que $\dfrac{\ln x}{x}$ a pour primitive $\dfrac{(\ln x)^2}{2}$ (forme $u'u$).

Sur $[1;e]$ : $f$ est négative ($f(1) = -2$, $f(e) = e - 3 - \dfrac{3}{e} \approx -1{,}39$ et le minimum $f(\alpha)$ est négatif ; $f$ est monotone de part et d'autre de $\alpha$). Une primitive de $f$ est $x \mapsto \dfrac{x^2}{2} - 3x - \dfrac{3}{2}(\ln x)^2$. L'aire vaut
$$\mathcal{A} = -\int_1^e f(x)\,dx = -\left[\dfrac{x^2}{2} - 3x - \dfrac{3}{2}(\ln x)^2\right]_1^e = -\left(\dfrac{e^2}{2} - 3e - \dfrac{3}{2} - \dfrac{1}{2} + 3\right).$$

Conclusion : $\mathcal{A} = 3e - 1 - \dfrac{e^2}{2} \text{ u.a.} \approx 3{,}46 \text{ u.a.}$

**5. a)** On applique le théorème de la bijection à $\varphi$ sur $I$, en utilisant le tableau de la question 3.

Conclusion : $\varphi$ est continue et strictement décroissante sur $]0;\alpha]$, de $+\infty$ à $f(\alpha)$ : bijection de $I$ sur $J = [f(\alpha);+\infty[ = \left[2\alpha - 3 - \dfrac{3}{\alpha};+\infty\right[$.

**b)** La courbe d'une réciproque est la symétrique de celle de la fonction par rapport à $y=x$ : la tangente horizontale en $(\alpha;f(\alpha))$ devient verticale, et l'asymptote verticale $x=0$ devient horizontale.

Conclusion : $(C')$ est la symétrique de la partie de $(C)$ d'abscisses dans $]0;\alpha]$ par rapport à la droite $y = x$ : elle part du point $(f(\alpha);\alpha)$ avec une tangente verticale et admet l'asymptote horizontale $y = 0$ en $+\infty$.
