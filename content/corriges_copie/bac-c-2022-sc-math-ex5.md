**1° a)** On calcule la limite de chaque facteur en $0^+$, puis on conclut par produit.

En $0^+$ : $(1 - x)^2 \to 1$ et $\ln x \to -\infty$, donc $f(x) \to -\infty$.

Conclusion : $\lim_{0^+}f=-\infty$ ; la droite $x = 0$ (axe des ordonnées) est **asymptote verticale**.

**b)** On étudie le taux d'accroissement en $1$, avec $f(1)=0\times\ln1=0$, et on simplifie par $x-1$ en utilisant $(1-x)^2=(x-1)^2$ :
$$\dfrac{f(x) - f(1)}{x - 1} = \dfrac{(1 - x)^2\ln x}{x - 1} = (x - 1)\ln x \to 0\times0=0 \quad (x \to 1^-).$$

Conclusion : $f$ est dérivable à gauche en $1$ avec $f'_g(1) = 0$ : $\Gamma$ admet au point $(1;0)$ une **demi-tangente horizontale**.

**c)** On dérive le produit $(1-x)^2\cdot\ln x$, avec $\big((1-x)^2\big)'=-2(1-x)$, puis on factorise par $(1-x)$ pour étudier le signe :
$$f'(x) = -2(1 - x)\ln x + \dfrac{(1 - x)^2}{x} = (1 - x)\left(-2\ln x + \dfrac{1 - x}{x}\right).$$

Pour $x \in ]0;1]$ : $1 - x \ge 0$, $-2\ln x \ge 0$ (car $\ln x\leq0$) et $\dfrac{1 - x}{x} \ge 0$, donc $f'(x) \ge 0$ (et $f'(x) > 0$ sur $]0;1[$, car $\dfrac{1-x}x>0$ et $1-x>0$).

| $x$ | $0$ | | $1$ |
|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ |
| $f(x)$ | ‖ $-\infty$ | ↗ | $0$ |

Conclusion : $f'(x)\geq0$ sur $I$ ; $f$ croît strictement de $-\infty$ à $0$.

**d)** On applique le théorème de la bijection (continuité et stricte monotonie sur un intervalle), l'image étant délimitée par la limite en $0^+$ et la valeur en $1$.

Conclusion : $f$ est continue et strictement croissante sur $]0;1]$ : bijection de $I$ sur $J = ]-\infty;0]$.

**e)** On trace $\Gamma$ avec ses éléments remarquables, puis $\Gamma'$ par symétrie d'axe $y=x$ : l'asymptote verticale devient horizontale et la demi-tangente horizontale devient verticale.

Conclusion : $\Gamma$ : asymptote $x = 0$, arrive en $(1;0)$ avec une demi-tangente horizontale. $\Gamma'$ est sa symétrique par rapport à $y = x$ : asymptote horizontale $y = 0$ en $-\infty$, arrive en $(0;1)$ avec une demi-tangente verticale.

**2° a)** On intègre par parties sur $[x;1]$ en dérivant le logarithme, avec $u(t) = \ln t$ et $v'(t) = (1 - t)^n$ ($u' = \dfrac{1}{t}$, $v = -\dfrac{(1 - t)^{n+1}}{n + 1}$) :
$$F_n(x) = \left[-\dfrac{(1 - t)^{n+1}\ln t}{n + 1}\right]_x^1 + \dfrac{1}{n + 1}\int_x^1\dfrac{(1 - t)^{n+1}}{t}\,dt.$$
Le crochet vaut $0$ en $t=1$ (car $\ln1=0$) et $-\dfrac{(1 - x)^{n+1}\ln x}{n + 1}$ en $t=x$ ; on retranche la valeur en $x$.

Conclusion :
$$F_n(x) = \dfrac{(1 - x)^{n+1}\ln x}{n + 1} + \dfrac{1}{n + 1}\int_x^1\dfrac{(1 - t)^{n+1}}{t}\,dt.$$

**b)** On reconnaît la somme de $n + 1$ termes d'une suite géométrique de premier terme $1$ et de raison $1 - t \neq 1$ (car $t \neq 0$), et on applique $\displaystyle\sum_{k=0}^{n}q^k=\dfrac{1-q^{n+1}}{1-q}$.

Conclusion : $\displaystyle\sum_{k=0}^{n}(1 - t)^k = \dfrac{1 - (1 - t)^{n+1}}{1 - (1 - t)} = \dfrac{1 - (1 - t)^{n+1}}{t}$.

**c)** On isole $\dfrac{(1-t)^{n+1}}{t}$ à partir de b), puis on intègre terme à terme. D'après b), $\dfrac{(1 - t)^{n+1}}{t} = \dfrac{1}{t} - \displaystyle\sum_{k=0}^{n}(1 - t)^k$.

En intégrant sur $[x;1]$, avec $\displaystyle\int_x^1\dfrac{dt}{t}=-\ln x$ et $\displaystyle\int_x^1(1 - t)^k\,dt = \left[-\dfrac{(1 - t)^{k+1}}{k + 1}\right]_x^1 = \dfrac{(1 - x)^{k+1}}{k + 1}$ :

Conclusion :
$$\int_x^1\dfrac{(1 - t)^{n+1}}{t}\,dt = -\ln x - \sum_{k=0}^{n}\dfrac{(1 - x)^{k+1}}{k + 1}.$$

**d)** On multiplie a) par $n + 1$ et on remplace l'intégrale par c), puis on change d'indice $j=k+1$ dans la somme (qui va alors de $1$ à $n+1$) :
$$(n + 1)F_n(x) = (1 - x)^{n+1}\ln x - \ln x - \sum_{k=0}^{n}\dfrac{(1 - x)^{k+1}}{k + 1}.$$

Conclusion :
$$(n + 1)F_n(x) = \big(-1 + (1 - x)^{n+1}\big)\ln x - \sum_{k=1}^{n+1}\dfrac{(1 - x)^k}{k}.$$
