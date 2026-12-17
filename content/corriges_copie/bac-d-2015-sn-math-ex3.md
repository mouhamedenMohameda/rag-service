**1. a)** En $0^+$, la forme « $0 \times (-\infty)$ » de $x\ln x$ est indéterminée : on utilise la limite de référence $\lim\limits_{x \to 0^+} x\ln x = 0$. $f$ est continue à droite en $0$ si sa limite à droite est égale à $f(0)$.

$3x - 3 \to -3$ et $2x\ln x \to 0$.

Conclusion : $\lim\limits_{x \to 0^+} x\ln x = 0$, donc $\lim\limits_{x \to 0^+} f(x) = -3 = f(0)$ : $f$ est continue à droite en $0$.

**b)** On simplifie le taux d'accroissement par $x$, puis on calcule sa limite. Une limite infinie signifie que $f$ n'est pas dérivable et que la courbe a une demi-tangente verticale.

Pour $x > 0$ : $\dfrac{f(x) - f(0)}{x} = \dfrac{3x - 2x\ln x}{x} = 3 - 2\ln x$.

Comme $\lim\limits_{x \to 0^+} \ln x = -\infty$, on obtient $\lim\limits_{x \to 0^+} \dfrac{f(x) - f(0)}{x} = +\infty$ (et non $-\infty$ comme l'écrit le sujet).

Conclusion : $f$ n'est pas dérivable à droite en $0$ et $(C)$ admet au point $(0;-3)$ une **demi-tangente verticale**, dirigée vers le haut.

**c)** En $+\infty$, la forme « $+\infty - \infty$ » est indéterminée : on factorise par $x$.

$3 - 2\ln x \to -\infty$ et $x \to +\infty$, donc le produit tend vers $-\infty$.

Conclusion : $f(x) = x(3 - 2\ln x) - 3$ avec $3 - 2\ln x \to -\infty$, donc $\lim\limits_{x \to +\infty} f(x) = -\infty$.

**2. a)** On dérive $2x\ln x$ avec la formule du produit $(uv)' = u'v + uv'$. On utilise ensuite $\ln\sqrt{e} = \dfrac{1}{2}$.

Conclusion : $f'(x) = 3 - 2\ln x - 2x \times \dfrac{1}{x} = 1 - 2\ln x$, et $f'(\sqrt{e}) = 1 - 2 \times \dfrac{1}{2} = 0$.

**b)** On résout $f'(x) > 0$ en appliquant l'exponentielle, qui est croissante. On calcule le maximum avec $\ln\sqrt{e} = \dfrac{1}{2}$.

$f'(x) > 0 \iff \ln x < \dfrac{1}{2} \iff x < \sqrt{e}$. $f(\sqrt{e}) = 3\sqrt{e} - 3 - \sqrt{e} = 2\sqrt{e} - 3 \approx 0{,}30$.

Conclusion :

| $x$ | $0$ | | $\sqrt{e}$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | |
| $f(x)$ | $-3$ | ↗ | $2\sqrt{e} - 3$ | ↘ | $-\infty$ |

**3. a)** La tangente au point d'abscisse $1$ a pour équation $y = f'(1)(x - 1) + f(1)$.

$f(1) = 3 - 3 - 0 = 0$ et $f'(1) = 1 - 0 = 1$.

Conclusion : $f(1) = 0$ et $f'(1) = 1$ : $(T) : y = x - 1$.

**b)** On applique le théorème de la bijection sur chacun des deux intervalles de monotonie, puis on encadre par changement de signe.

Sur $[0;\sqrt{e}]$, $f$ s'annule seulement en $1$ ($f$ strictement croissante). Sur $[\sqrt{e};+\infty[$, $f$ est continue et strictement décroissante de $2\sqrt{e} - 3 > 0$ à $-\infty$ : elle s'annule une seule fois, en $\alpha$.

$f(2{,}3) = 3{,}9 - 4{,}6\ln 2{,}3 \approx 0{,}069$ et $f(2{,}4) = 4{,}2 - 4{,}8\ln 2{,}4 \approx -0{,}002$.

Conclusion : $f(2{,}3) \approx 0{,}069 > 0$ et $f(2{,}4) \approx -0{,}002 < 0$, donc $2{,}3 \le \alpha \le 2{,}4$ ($\alpha \approx 2{,}397$).

**c)** On lit le signe sur le tableau de variation : $f$ s'annule en $1$ et en $\alpha$, et change de signe à chaque fois.

Conclusion : $f(x) < 0$ sur $[0;1[$, $f(x) > 0$ sur $]1;\alpha[$, et $f(x) < 0$ sur $]\alpha;+\infty[$ ; $f(1) = f(\alpha) = 0$.

**4) a)** On dérive $g$ (avec la formule du produit pour $x^2\ln x$), puis on compare avec $f$.

$(x^2\ln x)' = 2x\ln x + x^2 \times \dfrac{1}{x} = 2x\ln x + x$.

Conclusion : $g'(x) = x - \left(2x\ln x + x^2 \times \dfrac{1}{x}\right) = -2x\ln x$, donc $3x - 3 + g'(x) = 3x - 3 - 2x\ln x = f(x)$.

**b)** Puisque $f = 3x - 3 + g'$, une primitive de $f$ est une primitive de $3x - 3$, soit $\dfrac{3x^2}{2} - 3x$, plus $g$.

$\dfrac{3x^2}{2} + \dfrac{x^2}{2} = 2x^2$.

Conclusion : $F(x) = \dfrac{3x^2}{2} - 3x + g(x) = 2x^2 - 3x - x^2\ln x$ est une primitive de $f$ sur $]0;+\infty[$.

**5) a)** On calcule $U_{n+1} - U_n$ avec la relation de Chasles, puis on utilise le signe de $f$ trouvé en 3) c) : l'intégrale d'une fonction négative sur un intervalle $[a;b]$ avec $a < b$ est négative.

$\dfrac{1}{n + 1} < \dfrac{1}{n}$, donc $\displaystyle\int_{\frac{1}{n+1}}^{1} f = \int_{\frac{1}{n+1}}^{\frac{1}{n}} f + \int_{\frac{1}{n}}^{1} f$.

Conclusion : $U_{n+1} - U_n = \displaystyle\int_{\frac{1}{n+1}}^{\frac{1}{n}} f(x)\,dx$. Sur $\left[\dfrac{1}{n + 1};\dfrac{1}{n}\right] \subset\, ]0;1]$, $f(x) \le 0$ (et $f < 0$ sauf peut-être en $1$), donc $U_{n+1} - U_n < 0$ : $(U_n)$ est **décroissante**.

**b)** On calcule l'intégrale avec la primitive $F$, en utilisant $\ln\dfrac{1}{n} = -\ln n$.

$F(1) = 2 - 3 - 0 = -1$ et $F\left(\dfrac{1}{n}\right) = \dfrac{2}{n^2} - \dfrac{3}{n} - \dfrac{1}{n^2}\ln\dfrac{1}{n}$.

Conclusion : $U_n = F(1) - F\left(\dfrac{1}{n}\right)$ avec $F(1) = -1$ et $F\left(\dfrac{1}{n}\right) = \dfrac{2}{n^2} - \dfrac{3}{n} + \dfrac{\ln n}{n^2}$ :
$$U_n = -1 + \dfrac{3}{n} - \dfrac{2}{n^2} - \dfrac{\ln n}{n^2}.$$

**c)** On utilise $\dfrac{\ln n}{n^2} = \dfrac{1}{n} \times \dfrac{\ln n}{n}$ et la limite de référence $\lim\limits_{n \to +\infty} \dfrac{\ln n}{n} = 0$ ; les autres termes tendent vers $0$.

Conclusion : $\lim\limits_{n \to +\infty} \dfrac{\ln n}{n^2} = 0$, donc $\lim\limits_{n \to +\infty} U_n = -1$.
