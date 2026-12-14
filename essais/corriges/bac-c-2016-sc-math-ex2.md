**1. a)** En $-\infty$ : le facteur $1 + x$ tend vers $-\infty$ et $e^{-x}$ tend vers $+\infty$ (car $-x \to +\infty$). Le produit tend vers $-\infty$.

Pour le quotient, on divise $1 + x$ par $x$ (avec $x \neq 0$) :
$$\dfrac{f(x)}{x} = \left(\dfrac{1}{x} + 1\right)e^{-x}.$$
Le premier facteur tend vers $1$ et le second vers $+\infty$ : le quotient tend vers $+\infty$.

En $+\infty$ : on a une forme « $\infty \times 0$ ». On l'écrit avec $e^x$ au dénominateur, $f(x) = \dfrac{1}{e^x} + \dfrac{x}{e^x}$, et on utilise la croissance comparée $\lim\limits_{x \to +\infty} \dfrac{x}{e^x} = 0$.

Conclusion : en $-\infty$ : $1 + x \to -\infty$ et $e^{-x} \to +\infty$, donc $f(x) \to -\infty$ ; $\dfrac{f(x)}{x} = \left(\dfrac{1}{x} + 1\right)e^{-x} \to +\infty$. En $+\infty$ : $f(x) = \dfrac{1}{e^x} + \dfrac{x}{e^x} \to 0$.

**b)** On applique les règles d'interprétation des branches infinies :
- si $f(x) \to \pm\infty$ et $\dfrac{f(x)}{x} \to \pm\infty$, la courbe a une branche parabolique de direction $(Oy)$ ;
- si $f(x) \to \ell$ fini, la droite $y = \ell$ est asymptote horizontale.

Conclusion : en $-\infty$, $(C)$ admet une **branche parabolique de direction $(Oy)$** ; en $+\infty$, la droite $y = 0$ (axe des abscisses) est **asymptote horizontale**.

**2. a)** $f$ est dérivable sur $\mathbb{R}$ comme produit de fonctions dérivables. Avec $(uv)' = u'v + uv'$, où $u(x) = 1 + x$ et $v(x) = e^{-x}$, $v'(x) = -e^{-x}$ :
$$f'(x) = e^{-x} - (1 + x)e^{-x} = -xe^{-x}.$$
Comme $e^{-x} > 0$, $f'(x)$ est du signe de $-x$ : positive sur $]-\infty;0]$, négative sur $[0;+\infty[$. Le maximum vaut $f(0) = 1$.

| $x$ | $-\infty$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | |
| $f(x)$ | $-\infty$ | ↗ | $1$ | ↘ | $0$ |

Pour le tracé : $f(x) = 0 \iff x = -1$, puisque $e^{-x}$ ne s'annule pas.

Conclusion : $f'(x) = -xe^{-x}$ ; $f$ croît jusqu'à $f(0) = 1$ puis décroît vers $0$. $(C)$ coupe l'axe des abscisses en $(-1;0)$, passe par son maximum $(0;1)$ avec une tangente horizontale.

**b)** Sur $[-1;0]$, $1 + x \ge 0$ et $e^{-x} > 0$, donc $f(x) \ge 0$ : l'aire est l'intégrale de $f$ sur $[-1;0]$.

On cherche une primitive de la forme $F(x) = (ax + b)e^{-x}$ ; on vérifie que $F(x) = -(x + 2)e^{-x}$ convient : en effet $F'(x) = -e^{-x} + (x + 2)e^{-x} = (x + 1)e^{-x}$.

On calcule $F(0) = -2$ et $F(-1) = -(1)e^{1} = -e$.

Conclusion :
$$A = \int_{-1}^{0} f(x)\,dx = F(0) - F(-1) = -2 + e = e - 2 \text{ u.a.}$$

**3)** On encadre séparément les deux facteurs pour $x \in [-1;0]$.
- $0 \le 1 + x \le 1$ ; la fonction $t \mapsto t^n$ est croissante sur $[0;+\infty[$, donc $0 \le (1 + x)^n \le 1$.
- $0 \le -x \le 1$ ; la fonction exponentielle est croissante, donc $0 < e^{-x} \le e^1 = e$.

On multiplie ces encadrements de nombres positifs, puis on divise par $n! > 0$.

Conclusion : pour tout $x \in [-1;0]$, $0 \le f_n(x) \le \dfrac{e}{n!}$.

**4) a)** Pour $n = 1$ : $f_1(x) = \dfrac{(1 + x)e^{-x}}{1!} = f(x)$. Donc $I_1 = \displaystyle\int_{-1}^{0} f(x)\,dx$ représente l'aire du domaine de la question 2. b).

Conclusion : $f_1 = f$, donc $I_1$ est l'aire calculée en 2. b) : $I_1 = e - 2$.

**b)** On intègre par parties, avec $u(x) = \dfrac{(1 + x)^{n+1}}{(n + 1)!}$ et $v'(x) = e^{-x}$ ($u'(x) = \dfrac{(1 + x)^n}{n!}$, $v(x) = -e^{-x}$). On a bien $u'(x) = \dfrac{(n + 1)(1 + x)^n}{(n + 1)!} = \dfrac{(1 + x)^n}{n!}$ :
$$I_{n+1} = \left[-\dfrac{(1 + x)^{n+1}e^{-x}}{(n + 1)!}\right]_{-1}^{0} + \int_{-1}^{0}\dfrac{(1 + x)^ne^{-x}}{n!}\,dx.$$

Le crochet vaut $-\dfrac{1}{(n + 1)!}$ en $0$ et $0$ en $-1$ (car $1 + x = 0$). L'intégrale restante est $I_n$.

Conclusion : $I_{n+1} = -\dfrac{1}{(n + 1)!} + I_n$, c'est-à-dire $I_{n+1} = I_n - \dfrac{1}{(n + 1)!}$.

**5) a)** On raisonne par récurrence sur $n \ge 1$.

Initialisation, pour $n = 1$ : $U_1 = \dfrac{1}{0!} + \dfrac{1}{1!} = 2$, donc $e - U_1 = e - (1 + 1) = e - 2 = I_1$.

Hérédité : on suppose $I_n = e - U_n$ pour un entier $n \ge 1$. D'après 4) b), et puisque $U_{n+1} = U_n + \dfrac{1}{(n + 1)!}$ :
$$I_{n+1} = I_n - \dfrac{1}{(n + 1)!} = e - U_n - \dfrac{1}{(n + 1)!} = e - U_{n+1}.$$

Conclusion : pour tout $n \in \mathbb{N}^*$, $I_n = e - U_n$.

**b)** D'après 3), en intégrant sur $[-1;0]$ (longueur $1$) l'encadrement $0 \le f_n(x) \le \dfrac{e}{n!}$, on obtient $0 \le I_n \le \dfrac{e}{n!}$.

Comme $n! \ge n$, on a $0 \le \dfrac{e}{n!} \le \dfrac{e}{n}$, donc $\dfrac{e}{n!} \to 0$.

Conclusion : $0 \le I_n \le \dfrac{e}{n!}$ et, par le théorème des gendarmes, $\lim\limits_{n \to +\infty} I_n = 0$.

**c)** D'après a), $U_n = e - I_n$, et d'après b), $I_n \to 0$.

Conclusion : $U_n = e - I_n$, donc $\lim\limits_{n \to +\infty} U_n = e$.
