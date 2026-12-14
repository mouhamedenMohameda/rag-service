**1. a)** On regarde la limite de chaque terme de la somme $x - 3 + \dfrac{1}{2}e^x$ : en $-\infty$, l'exponentielle tend vers $0$ ; en $+\infty$, les deux termes $x - 3$ et $\dfrac{1}{2}e^x$ tendent vers $+\infty$. Il n'y a de forme indéterminée dans aucun des deux cas.
$$\lim\limits_{x \to -\infty} (x - 3) = -\infty, \qquad \lim\limits_{x \to +\infty} (x - 3) = +\infty, \qquad \lim\limits_{x \to +\infty} e^x = +\infty$$

Conclusion : $\lim\limits_{x \to -\infty} e^x = 0$, donc $\lim\limits_{x \to -\infty} f(x) = -\infty$ ; et $\lim\limits_{x \to +\infty} f(x) = +\infty$.

**b)** On divise chaque terme par $x$ et on utilise la croissance comparée $\lim\limits_{x \to +\infty} \dfrac{e^x}{x} = +\infty$. Une limite infinie de $\dfrac{f(x)}{x}$ signifie une branche parabolique de direction $(Oy)$.
$$\dfrac{x - 3}{x} = 1 - \dfrac{3}{x} \xrightarrow[x \to +\infty]{} 1$$

Conclusion : $\dfrac{f(x)}{x} = 1 - \dfrac{3}{x} + \dfrac{1}{2} \times \dfrac{e^x}{x} \to +\infty$ : **branche parabolique de direction $(Oy)$** en $+\infty$.

**c)** Une droite $y = ax + b$ est asymptote en $-\infty$ quand $f(x) - (ax + b) \to 0$. Le signe de cette même différence donne la position relative : positif signifie que la courbe est au-dessus.
$$f(x) - (x - 3) = x - 3 + \dfrac{1}{2}e^x - x + 3 = \dfrac{1}{2}e^x$$

Conclusion : $f(x) - (x - 3) = \dfrac{1}{2}e^x \to 0$ en $-\infty$ : $D : y = x - 3$ est **asymptote oblique** en $-\infty$. Comme $\dfrac{1}{2}e^x > 0$, $\Gamma$ est toujours **au-dessus** de $D$.

**2)** On dérive terme à terme, avec $(e^x)' = e^x$ ; une exponentielle étant strictement positive, la dérivée est une somme de termes positifs. On reporte les limites du 1. a).
$$(x - 3)' = 1, \qquad \left(\dfrac{1}{2}e^x\right)' = \dfrac{1}{2}e^x$$

Conclusion : $f'(x) = 1 + \dfrac{1}{2}e^x > 0$ : $f$ est strictement croissante sur $\mathbb{R}$.

| $x$ | $-\infty$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | | $+$ | |
| $f(x)$ | $-\infty$ | ↗ | $+\infty$ |

**3. a)** On applique le théorème des valeurs intermédiaires dans sa version « bijection » : $f$ est continue et strictement croissante sur $\mathbb{R}$, et $0$ est compris entre ses limites. Pour l'encadrement, on calcule $f(1{,}2)$ et $f(1{,}3)$ et on vérifie qu'ils sont de signes contraires.
$$1{,}2 - 3 = -1{,}8, \quad e^{1{,}2} \approx 3{,}32 ; \qquad 1{,}3 - 3 = -1{,}7, \quad e^{1{,}3} \approx 3{,}67$$

Conclusion : $f$ est continue et strictement croissante de $-\infty$ à $+\infty$ : une unique solution $\alpha$.

$f(1{,}2) = -1{,}8 + \dfrac{1}{2}e^{1{,}2} \approx -0{,}14 < 0$ et $f(1{,}3) = -1{,}7 + \dfrac{1}{2}e^{1{,}3} \approx 0{,}13 > 0$, donc $1{,}2 < \alpha < 1{,}3$.

**b)** On s'appuie sur les éléments trouvés : l'asymptote $D$ en $-\infty$, la position au-dessus de $D$, l'intersection avec $(Oy)$ et avec $(Ox)$, la branche parabolique en $+\infty$.
$$f(0) = 0 - 3 + \dfrac{1}{2}e^0 = -3 + 0{,}5 = -2{,}5$$

Conclusion : on trace $D$, le point $(0;-2{,}5)$, le point $(\alpha;0)$, et la branche parabolique verticale en $+\infty$ ; $\Gamma$ est au-dessus de $D$ et s'en rapproche en $-\infty$.
