**1.** En $-\infty$, on développe $f(x) = xe^x + 2e^x$ pour utiliser la limite de référence $\lim\limits_{x \to -\infty} xe^x = 0$. En $+\infty$, pas de forme indéterminée. Si $\dfrac{f(x)}{x} \to +\infty$, la courbe a une branche parabolique de direction $(Oy)$.

$\lim\limits_{x \to -\infty} xe^x = 0$ et $\lim\limits_{x \to -\infty} e^x = 0$, donc $\lim\limits_{x \to -\infty} f(x) = 0$ : l'axe des abscisses ($y = 0$) est **asymptote** à $(C)$ en $-\infty$.

$\lim\limits_{x \to +\infty} f(x) = +\infty$ (produit de deux limites $+\infty$) et $\dfrac{f(x)}{x} = \dfrac{x + 2}{x}e^x$, où $\dfrac{x + 2}{x} \to 1$ et $e^x \to +\infty$.

Conclusion : $\lim\limits_{x \to +\infty} \dfrac{f(x)}{x} = +\infty$ : $(C)$ a une **branche parabolique de direction $(Oy)$** en $+\infty$.

**2.** On dérive le produit $u v$ avec $u = x + 2$, $v = e^x$ : $(uv)' = u'v + uv'$. Comme $e^x > 0$, le signe de $f'$ est celui de l'autre facteur.

$f'(x) = e^x + (x + 2)e^x = (x + 3)e^x$, du signe de $x + 3$. $f(-3) = (-3 + 2)e^{-3} = -e^{-3} \approx -0{,}05$.

Conclusion :

| $x$ | $-\infty$ | | $-3$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $0$ | ↘ | $-e^{-3}$ | ↗ | $+\infty$ |

**3.** Intersection avec l'axe des ordonnées : on calcule $f(0)$. Avec l'axe des abscisses : on résout $f(x) = 0$.

Avec l'axe des ordonnées : $f(0) = 2e^0 = 2$, point $(0;2)$.

Avec l'axe des abscisses : $f(x) = 0 \iff x + 2 = 0$ (car $e^x > 0$), point $(-2;0)$.

Conclusion : $(C)$ coupe les axes en $(0;2)$ et $(-2;0)$ ; on la trace avec l'asymptote $y = 0$ en $-\infty$, le minimum $(-3;-e^{-3})$ et la branche parabolique verticale en $+\infty$.

**4. a)** On vérifie l'égalité en calculant le membre de droite. Puis on isole $f$ : une primitive de $f'$ est $f$, une primitive de $e^x$ est $e^x$.

$f(x) + e^x = (x + 2)e^x + e^x = (x + 3)e^x = f'(x)$.

Conclusion : donc $f(x) = f'(x) - e^x$, et $F(x) = f(x) - e^x = (x + 1)e^x$ est une primitive de $f$ sur $\mathbb{R}$.

**b)** Le domaine est délimité par la courbe et les deux axes : il va de $x = -2$ (point d'intersection avec l'axe des abscisses) à $x = 0$. On vérifie le signe de $f$ puis on intègre.

Le domaine est compris entre $x = -2$ et $x = 0$, où $f(x) \ge 0$ (car $x + 2 \ge 0$) :
$$S = \int_{-2}^{0} f(x)\,dx = F(0) - F(-2) = 1 - (-e^{-2}) = 1 + e^{-2} \approx 1{,}14 \text{ cm}^2.$$

Conclusion : $S = 1 + e^{-2}$ cm².

**5. a)** On calcule $U_1 = f(1)$ et $U_2 = f\left(\dfrac12\right)$, avec $e^{1/2} = \sqrt{e}$. Pour le sens de variation, on compose : une fonction croissante conserve l'ordre.

$U_1 = f(1) = 3e$ et $U_2 = f\left(\dfrac{1}{2}\right) = \dfrac{5}{2}\sqrt{e}$.

La suite $\left(\dfrac{1}{n}\right)$ est décroissante et ses termes sont dans $]0;1]$, intervalle où $f$ est croissante (car $]0;1] \subset [-3;+\infty[$). Donc, pour $n \ge 1$ : $\dfrac{1}{n + 1} < \dfrac{1}{n} \Rightarrow f\left(\dfrac{1}{n + 1}\right) < f\left(\dfrac{1}{n}\right)$, soit $U_{n+1} < U_n$.

Conclusion : $U_1 = 3e$, $U_2 = \dfrac{5}{2}\sqrt{e}$ et $(U_n)$ est **décroissante**.

**b)** Si $a_n \to a$ et $f$ est continue en $a$, alors $f(a_n) \to f(a)$.

$\lim\limits_{n \to +\infty} \dfrac{1}{n} = 0$ et $f$ est continue en $0$.

Conclusion : $\lim\limits_{n \to +\infty} U_n = f(0) = 2$.
