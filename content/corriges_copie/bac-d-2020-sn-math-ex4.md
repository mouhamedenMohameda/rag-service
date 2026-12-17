**1° a)** On écrit $f(x) = x - x\ln x$ et on utilise la limite de référence $\lim\limits_{x \to 0^+} x\ln x = 0$. Puis on compare la limite à la valeur $f(0)$.
$$\lim\limits_{x \to 0^+} x = 0$$

Conclusion : $\lim\limits_{x \to 0^+} x\ln x = 0$, donc $\lim\limits_{x \to 0^+} f(x) = 0 = f(0)$ : $f$ est continue à droite en $0$.

**b)** On simplifie le taux d'accroissement par $x$ ($x > 0$), puis on utilise $\lim\limits_{x \to 0^+} \ln x = -\infty$. Une limite infinie du taux d'accroissement donne une demi-tangente verticale.
$$\dfrac{x - x\ln x - 0}{x} = \dfrac{x(1 - \ln x)}{x}$$

Conclusion : $\dfrac{f(x) - f(0)}{x - 0} = 1 - \ln x \to +\infty$ quand $x \to 0^+$ : $f$ n'est pas dérivable à droite en $0$ ; $(\Gamma)$ a en $O$ une **demi-tangente verticale**.

**c)** En $+\infty$, on factorise par $x$ pour lever la forme indéterminée $+\infty - \infty$. Une limite infinie de $\dfrac{f(x)}{x}$ donne une branche parabolique de direction $(Oy)$.
$$\lim\limits_{x \to +\infty} \ln x = +\infty \Rightarrow \lim\limits_{x \to +\infty} (1 - \ln x) = -\infty$$

Conclusion : $f(x) = x(1 - \ln x)$ avec $1 - \ln x \to -\infty$, donc $\lim\limits_{x \to +\infty} f(x) = -\infty$, et $\dfrac{f(x)}{x} = 1 - \ln x \to -\infty$ : **branche parabolique de direction $(Oy)$** en $+\infty$.

**2°** Pour $x > 0$, on dérive $x\ln x$ comme un produit : $(x\ln x)' = \ln x + x \times \dfrac{1}{x}$. Le signe de $-\ln x$ se lit à partir de $\ln 1 = 0$.
$$(x\ln x)' = \ln x + 1, \qquad f(1) = 1 - 1 \times 0$$

Conclusion : $f'(x) = 1 - \ln x - 1 = -\ln x$ : positive sur $]0;1[$, négative sur $]1;+\infty[$. $f(1) = 1$.

| $x$ | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | |
| $f(x)$ | $0$ | ↗ | $1$ | ↘ | $-\infty$ |

**3° a)** On résout $f(x) = 0$ : pour $x > 0$, on factorise $f(x) = x(1 - \ln x)$ et on utilise qu'un produit est nul si l'un des facteurs est nul ; on n'oublie pas $f(0) = 0$.
$$1 - \ln x = 0 \iff \ln x = 1 \iff x = e$$

Conclusion : $f(x) = 0 \iff x = 0$ ou $\ln x = 1 \iff x = 0$ ou $x = e$ : points $O(0;0)$ et $(e;0)$.

**b)** La tangente au point d'abscisse $e$ a pour équation $y = f'(e)(x - e) + f(e)$.
$$f(e) = e - e \times 1 = 0, \qquad f'(e) = -\ln e = -1$$

Conclusion : $f(e) = 0$ et $f'(e) = -1$ : $(T) : y = -(x - e)$, soit $(T) : y = -x + e$.

**4° a)** Une fonction continue et strictement monotone sur un intervalle réalise une bijection de cet intervalle sur l'intervalle image ; on lit cet intervalle dans le tableau de variation.
$$g(1) = 1, \qquad \lim\limits_{x \to +\infty} g(x) = -\infty$$

Conclusion : sur $I = [1;+\infty[$, $g$ est continue et strictement décroissante, de $1$ à $-\infty$ : bijection de $I$ sur $J = ]-\infty;1]$.

**b)** On utilise la formule $\left(g^{-1}\right)'(y_0) = \dfrac{1}{g'(x_0)}$ où $g(x_0) = y_0$ et $g'(x_0) \neq 0$. Ici on cherche l'antécédent de $0$ : d'après le 3° a), c'est $e$.
$$g(e) = 0, \qquad g'(e) = -1 \neq 0$$

Conclusion : $g(e) = 0$ et $g'(e) = -1$, donc $\left(g^{-1}\right)'(0) = \dfrac{1}{g'(e)} = -1$.

**c)** On utilise le tableau de variation, les points remarquables et les tangentes. $(\Gamma')$ s'obtient par symétrie par rapport à la droite $y = x$ ; une tangente horizontale de $(\Gamma)$ devient verticale pour $(\Gamma')$.
$$f'(1) = 0, \qquad (e;0) \longmapsto (0;e)$$

Conclusion : $(\Gamma)$ part de $O$ avec une demi-tangente verticale, monte jusqu'à $(1;1)$, redescend en coupant l'axe en $(e;0)$ où la tangente est $(T)$. $(\Gamma')$ est la symétrique de la partie sur $[1;+\infty[$ par rapport à $y = x$ : elle finit en $(1;1)$ avec une tangente verticale et passe par $(0;e)$.

**d)** On transforme l'équation pour faire apparaître $f(x)$ : les solutions sont les abscisses des points communs à $(\Gamma)$ et à une droite de coefficient directeur $-1$, parallèle à $(T)$. On peut confirmer avec la fonction $k(x) = 2x - x\ln x$.
$$k'(x) = 2 - (\ln x + 1) = 1 - \ln x, \qquad k(e) = 2e - e$$

Conclusion : $2x - x\ln x = m \iff f(x) + x = m \iff f(x) = -x + m$ (pour $x > 0$).

On cherche les points communs à $(\Gamma)$ (privée de $O$) et à la droite $D_m : y = -x + m$, parallèle à $(T)$.

$k(x) = 2x - x\ln x$ a pour dérivée $1 - \ln x$ : elle croît de $0$ (en $0^+$, sans l'atteindre) jusqu'à $k(e) = e$, puis décroît jusqu'à $-\infty$. L'équation $k(x) = m$ a :
- **aucune solution** si $m > e$ ;
- **une solution** ($x = e$) si $m = e$ ($D_m = (T)$) ;
- **deux solutions** si $0 < m < e$ ;
- **une solution** si $m \le 0$.

**5° a)** On applique $\displaystyle\int_a^b uv' = [uv]_a^b - \int_a^b u'v$ en dérivant $\ln x$ (qui se simplifie) et en primitivant $x$.
$$u' = \dfrac{1}{x}, \qquad u'v = \dfrac{1}{x} \times \dfrac{x^2}{2} = \dfrac{x}{2}, \qquad \ln e = 1, \qquad \ln 1 = 0$$

Conclusion : par parties, avec $u = \ln x$ et $v' = x$ ($v = \dfrac{x^2}{2}$) :
$$A = \left[\dfrac{x^2}{2}\ln x\right]_1^e - \int_1^e \dfrac{x}{2}\,dx = \dfrac{e^2}{2} - \left[\dfrac{x^2}{4}\right]_1^e = \dfrac{e^2}{2} - \dfrac{e^2 - 1}{4} = \dfrac{e^2 + 1}{4}.$$

**b)** On vérifie que $f$ est positive sur $[1;e]$ ; l'aire est alors $\displaystyle\int_1^e f(x)\,dx$, qu'on découpe par linéarité.
$$\int_1^e f(x)\,dx = \int_1^e x\,dx - \int_1^e x\ln x\,dx, \qquad \int_1^e x\,dx = \left[\dfrac{x^2}{2}\right]_1^e$$

Conclusion : sur $[1;e]$, $f(x) = x(1 - \ln x) \ge 0$. L'aire vaut
$$\int_1^e x\,dx - A = \dfrac{e^2 - 1}{2} - \dfrac{e^2 + 1}{4} = \dfrac{e^2 - 3}{4} \text{ u.a.} \approx 1{,}10 \text{ u.a.}$$
