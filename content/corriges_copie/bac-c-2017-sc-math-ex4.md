**1. a)** On compose la limite de $\ln x$ avec la fonction puissance $X \mapsto X^n$.

En $+\infty$ : $\ln x \to +\infty$, donc $f_n(x) \to +\infty$.

En $0^+$ : $\ln x \to -\infty$. Or $X^n \to +\infty$ quand $X \to -\infty$ si $n$ est pair, et $X^n \to -\infty$ si $n$ est impair. Donc :
- si $n$ est **pair**, $\lim\limits_{x \to 0^+} f_n(x) = +\infty$ ;
- si $n$ est **impair**, $\lim\limits_{x \to 0^+} f_n(x) = -\infty$.

Conclusion : dans les deux cas, la droite $x = 0$ est asymptote verticale. En $+\infty$, $\dfrac{f_n(x)}{x} \to 0$ (croissance comparée : $\dfrac{(\ln x)^n}{x} \to 0$) : branche parabolique de direction $(Ox)$.

**b)** $f_n$ est de la forme $u^n$ avec $u(x) = \ln x$ et $u'(x) = \dfrac{1}{x}$ ; on utilise $(u^n)' = nu'u^{n-1}$ :
$$f_n'(x) = \dfrac{n(\ln x)^{n-1}}{x}, \qquad f_n(1) = (\ln 1)^n = 0.$$
Comme $\dfrac{n}{x} > 0$ sur $]0;+\infty[$, $f_n'(x)$ a le signe de $(\ln x)^{n-1}$, qui dépend de la parité de $n - 1$.

**$n$ pair** ($n - 1$ impair) : $f_n'(x)$ a le signe de $\ln x$, négatif sur $]0;1[$ et positif sur $]1;+\infty[$.

| $x$ | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f_n'(x)$ | | $-$ | $0$ | $+$ | |
| $f_n(x)$ | ‖ $+\infty$ | ↘ | $0$ | ↗ | $+\infty$ |

**$n$ impair** ($n - 1$ pair) : $f_n'(x) \ge 0$, nulle seulement en $x = 1$ ; $f_n$ est strictement croissante.

| $x$ | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f_n'(x)$ | | $+$ | $0$ | $+$ | |
| $f_n(x)$ | ‖ $-\infty$ | ↗ | $0$ | ↗ | $+\infty$ |

Conclusion : pour $n$ pair, $f_n$ a un minimum $0$ en $1$ ; pour $n$ impair, $f_n$ est croissante (pour $n$ impair, le point $(1;0)$ est un point d'inflexion à tangente horizontale).

**2. a)** On étudie le signe de la différence, en factorisant par $(\ln x)^2$ :
$$f_3(x) - f_2(x) = (\ln x)^3 - (\ln x)^2 = (\ln x)^2(\ln x - 1).$$
Le facteur $(\ln x)^2$ est positif et ne s'annule qu'en $x = 1$ ; la différence a donc le signe de $\ln x - 1$, négatif pour $x < e$ et positif pour $x > e$.

Conclusion :
- sur $]0;1[ \cup ]1;e[$ : $(C_3)$ est **au-dessous** de $(C_2)$ ;
- sur $]e;+\infty[$ : $(C_3)$ est **au-dessus** de $(C_2)$ ;
- elles se coupent en $(1;0)$ et $(e;1)$.

**b)** On rassemble les éléments des questions 1 et 2. a).

Conclusion : $(C_2)$ : minimum $(1;0)$, asymptote $x = 0$ (vers $+\infty$). $(C_3)$ : point d'inflexion à tangente horizontale $(1;0)$, asymptote $x = 0$ (vers $-\infty$). Points communs $(1;0)$ et $(e;1)$ ; entre $1$ et $e$, $(C_3)$ passe sous $(C_2)$, puis au-dessus après $e$.

**3. a)** On intègre par parties avec $u = (\ln x)^2$, $u' = \dfrac{2\ln x}{x}$, $v' = 1$ et $v = x$ ; le produit $u'v$ vaut $2\ln x$. On utilise ensuite la primitive $x\ln x - x$ de $\ln x$ :
$$\int_1^e (\ln x)^2\,dx = \big[x(\ln x)^2\big]_1^e - 2\int_1^e \ln x\,dx = e - 2\big[x\ln x - x\big]_1^e = e - 2.$$
En effet $\big[x\ln x - x\big]_1^e = (e - e) - (0 - 1) = 1$.

Conclusion : $I_2 = \dfrac{(-1)^2}{2!}(e - 2) = \dfrac{e - 2}{2}$.

**b)** Même méthode, avec $u = (\ln x)^{n+1}$, $u' = \dfrac{(n + 1)(\ln x)^n}{x}$, $v' = 1$ et $v = x$. Le crochet vaut $e \times 1 - 1 \times 0 = e$ :
$$\int_1^e (\ln x)^{n+1}\,dx = \big[x(\ln x)^{n+1}\big]_1^e - (n + 1)\int_1^e (\ln x)^n\,dx = e - (n + 1)\int_1^e (\ln x)^n\,dx.$$

On multiplie par $\dfrac{(-1)^{n+1}}{(n + 1)!}$ ; on simplifie $\dfrac{n + 1}{(n + 1)!} = \dfrac{1}{n!}$ et $-(-1)^{n+1} = (-1)^n$ :
$$I_{n+1} = \dfrac{(-1)^{n+1}}{(n + 1)!}e - \dfrac{(-1)^{n+1}}{n!}\int_1^e (\ln x)^n\,dx = \dfrac{(-1)^{n+1}}{(n + 1)!}e + I_n.$$

Conclusion : $I_{n+1} = \dfrac{(-1)^{n+1}}{(n + 1)!}e + I_n$ pour tout $n \ge 2$.

**c)** On calcule $u_2 = \dfrac{1}{0!} - \dfrac{1}{1!} + \dfrac{1}{2!}$.

Conclusion : $u_2 = 1 - 1 + \dfrac{1}{2} = \dfrac{1}{2}$, donc $-1 + e\,u_2 = \dfrac{e}{2} - 1 = \dfrac{e - 2}{2} = I_2$.

**d)** On raisonne par récurrence sur $n \ge 2$. L'initialisation est la question c).

Hérédité : on suppose $I_n = -1 + e\,u_n$. D'après b), et puisque $u_{n+1} = u_n + \dfrac{(-1)^{n+1}}{(n + 1)!}$ :
$$I_{n+1} = -1 + e\left(u_n + \dfrac{(-1)^{n+1}}{(n + 1)!}\right) = -1 + e\,u_{n+1}.$$

Conclusion : pour tout $n \ge 2$, $I_n = -1 + e\,u_n$.

**4. a)** On encadre $\ln x$ sur $[1;e]$ : la fonction $\ln$ est croissante, $\ln 1 = 0$ et $\ln e = 1$. Pour $x \in [1;e]$ : $0 \le \ln x \le 1$, donc $0 \le (\ln x)^n \le 1$ (puissance d'un nombre de $[0;1]$).

On intègre sur $[1;e]$, intervalle de longueur $e - 1$ : $0 \le \displaystyle\int_1^e f_n(x)\,dx \le e - 1$. Comme $|(-1)^n| = 1$ :

Conclusion :
$$|I_n| = \dfrac{1}{n!}\int_1^e f_n(x)\,dx \le \dfrac{e - 1}{n!}.$$

**b)** Comme $n! \ge n$, on a $0 \le |I_n| \le \dfrac{e - 1}{n!} \le \dfrac{e - 1}{n}$, et ce majorant tend vers $0$. Par le théorème des gendarmes, $I_n \to 0$.

On isole $u_n$ dans la relation de 3. d) : $u_n = \dfrac{1 + I_n}{e}$.

Conclusion : $\dfrac{e - 1}{n!} \to 0$, donc $\lim\limits_{n \to +\infty} I_n = 0$, et
$$\lim\limits_{n \to +\infty} u_n = \dfrac{1}{e}.$$
