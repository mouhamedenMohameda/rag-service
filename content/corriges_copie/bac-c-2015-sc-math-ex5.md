Ensemble de définition : $f(x)$ existe si et seulement si $x + 1 > 0$, c'est-à-dire $x > -1$. La fonction $f$ est donc définie sur $]-1;+\infty[$ (le sujet écrit « sur $\mathbb{R}$ »).

**1. a)** On étudie chaque facteur du produit $x\ln(x + 1)$ aux bornes de l'ensemble de définition.

En $-1^+$ : $x \to -1$ et $x + 1 \to 0^+$, donc $\ln(x + 1) \to -\infty$. Le produit d'un nombre qui tend vers $-1$ par un nombre qui tend vers $-\infty$ tend vers $+\infty$ :
$$\lim_{x \to -1^+} f(x) = +\infty.$$
Graphiquement, la droite $x = -1$ est **asymptote verticale** à $(C)$.

En $+\infty$ : $x \to +\infty$ et $\ln(x + 1) \to +\infty$, donc $f(x) \to +\infty$. Pour préciser la branche infinie, on étudie $\dfrac{f(x)}{x} = \ln(x + 1)$, qui tend vers $+\infty$ : la courbe admet une **branche parabolique de direction $(Oy)$**.

Conclusion : $\lim\limits_{x \to -1^+} f(x) = +\infty$ (asymptote verticale $x = -1$) et $\lim\limits_{x \to +\infty} f(x) = +\infty$ (branche parabolique de direction $(Oy)$).

**b)** La fonction $f$ est dérivable sur $]-1;+\infty[$ comme produit de fonctions dérivables. Avec $(uv)' = u'v + uv'$, où $u(x) = x$ et $v(x) = \ln(x + 1)$, $v'(x) = \dfrac{1}{x + 1}$ :
$$f'(x) = \ln(x + 1) + \dfrac{x}{x + 1}.$$

On étudie le signe de chacun des deux termes, sachant que $x + 1 > 0$.
- Si $-1 < x \le 0$ : $0 < x + 1 \le 1$, donc $\ln(x + 1) \le 0$ ; et $x \le 0$, donc $\dfrac{x}{x + 1} \le 0$. La somme est négative : $f'(x) \le 0$.
- Si $x \ge 0$ : $x + 1 \ge 1$, donc $\ln(x + 1) \ge 0$ ; et $\dfrac{x}{x + 1} \ge 0$. La somme est positive : $f'(x) \ge 0$.

Conclusion : $f'(x) = \ln(x + 1) + \dfrac{x}{x + 1}$, négative sur $]-1;0]$ et positive sur $[0;+\infty[$.

**c)** D'après b), $f$ est décroissante sur $]-1;0]$ et croissante sur $[0;+\infty[$. Son minimum vaut $f(0) = 0 \times \ln 1 = 0$.

| $x$ | $-1$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | ‖ $+\infty$ | ↘ | $0$ | ↗ | $+\infty$ |

Conclusion : $f$ admet un minimum $f(0) = 0$ ; donc $f(x) \ge 0$ pour tout $x > -1$.

**2. a)** On rassemble les éléments utiles au tracé : l'asymptote verticale $x = -1$ ; le minimum $O(0;0)$, avec tangente horizontale puisque $f'(0) = 0$ ; le point $(1 ; \ln 2) \approx (1 ; 0{,}69)$, puisque $f(1) = \ln 2$ ; la branche parabolique de direction $(Oy)$ en $+\infty$.

Conclusion : la courbe descend depuis l'asymptote $x = -1$ jusqu'à l'origine, où elle est tangente à l'axe des abscisses, puis remonte de plus en plus vite.

**b)** On vérifie d'abord l'égalité proposée en réduisant au même dénominateur :
$$x - 1 + \dfrac{1}{1 + x} = \dfrac{(x - 1)(x + 1) + 1}{1 + x} = \dfrac{x^2 - 1 + 1}{1 + x} = \dfrac{x^2}{1 + x}.$$

Une primitive de $x - 1 + \dfrac{1}{1 + x}$ sur $[0;1]$ est $\dfrac{x^2}{2} - x + \ln(1 + x)$. Donc
$$\int_0^1 \dfrac{x^2}{1 + x}\,dx = \left[\dfrac{x^2}{2} - x + \ln(1 + x)\right]_0^1 = \dfrac{1}{2} - 1 + \ln 2 = \ln 2 - \dfrac{1}{2}.$$

Conclusion : $\displaystyle\int_0^1 \dfrac{x^2}{1 + x}\,dx = \ln 2 - \dfrac{1}{2}$.

**c)** Sur $[0;1]$, $f(x) \ge 0$, donc l'aire est $A = \displaystyle\int_0^1 x\ln(1 + x)\,dx$ (en unités d'aire).

On intègre par parties avec $u(x) = \ln(1 + x)$, $u'(x) = \dfrac{1}{1 + x}$, $v'(x) = x$ et $v(x) = \dfrac{x^2}{2}$ :
$$A = \left[\dfrac{x^2}{2}\ln(1 + x)\right]_0^1 - \dfrac{1}{2}\int_0^1 \dfrac{x^2}{1 + x}\,dx.$$

Le crochet vaut $\dfrac{\ln 2}{2}$, et l'intégrale a été calculée en b) :
$$A = \dfrac{\ln 2}{2} - \dfrac{1}{2}\left(\ln 2 - \dfrac{1}{2}\right) = \dfrac{1}{4} \text{ u.a.}$$

Conclusion : l'aire du domaine vaut $A = \dfrac{1}{4}$ unité d'aire.

**3) a)** Pour tout $n \ge 1$, la fonction $x \mapsto x^n\ln(1 + x)$ est continue sur $[0;1]$, comme produit de fonctions continues (le logarithme est défini car $1 + x \ge 1 > 0$). Son intégrale sur $[0;1]$ existe donc : $U_n$ est un réel bien défini pour tout $n$, et $(U_n)$ est une suite numérique.

Pour $n = 1$ : $U_1 = \displaystyle\int_0^1 x\ln(1 + x)\,dx$, qui est exactement l'aire $A$ calculée en 2. c).

Conclusion : $(U_n)$ est bien définie et $U_1 = A = \dfrac{1}{4}$.

**b)** On encadre l'intégrande. Sur $[0;1]$, la fonction $\ln$ est croissante et $1 \le 1 + x \le 2$, donc $0 \le \ln(1 + x) \le \ln 2$. En multipliant par $x^n \ge 0$ :
$$0 \le x^n\ln(1 + x) \le x^n\ln 2.$$

On intègre sur $[0;1]$ :
$$0 \le U_n \le \ln 2 \int_0^1 x^n\,dx = \dfrac{\ln 2}{n + 1}.$$

Le majorant tend vers $0$. Par le théorème des gendarmes, $(U_n)$ tend vers $0$.

Conclusion : $0 \le U_n \le \dfrac{\ln 2}{n + 1}$ et $\lim\limits_{n \to +\infty} U_n = 0$.

**4) a)** $S_n(x) = \displaystyle\sum_{k=0}^{n}(-x)^k$ est la somme des $n + 1$ premiers termes d'une suite géométrique de premier terme $1$ et de raison $-x$. Pour $x \in [0;1]$, $-x \neq 1$, donc
$$S_n(x) = \dfrac{1 - (-x)^{n+1}}{1 - (-x)} = \dfrac{1 - (-1)^{n+1}x^{n+1}}{1 + x}.$$

On sépare les deux termes du numérateur :
$$S_n(x) = \dfrac{1 - (-x)^{n+1}}{1 + x} = \dfrac{1}{1 + x} - (-1)^{n+1}\dfrac{x^{n+1}}{1 + x}.$$

Conclusion : $S_n(x) = \dfrac{1}{1 + x} - (-1)^{n+1}\dfrac{x^{n+1}}{1 + x}$.

**b)** On calcule $\displaystyle\int_0^1 S_n(x)\,dx$ de deux façons.

À partir de la somme, par linéarité :
$$\int_0^1 S_n(x)\,dx = \sum_{k=0}^{n} (-1)^k\int_0^1 x^k\,dx = \sum_{k=0}^{n}\dfrac{(-1)^k}{k + 1}.$$

À partir de l'expression de a) :
$$\int_0^1 S_n(x)\,dx = \big[\ln(1 + x)\big]_0^1 - (-1)^{n+1}\int_0^1 \dfrac{x^{n+1}}{1 + x}\,dx = \ln 2 - (-1)^{n+1}\int_0^1 \dfrac{x^{n+1}}{1 + x}\,dx.$$

Conclusion : $\displaystyle\sum_{k=0}^{n} \dfrac{(-1)^k}{k + 1} = \ln 2 - (-1)^{n+1}\int_0^1 \dfrac{x^{n+1}}{1 + x}\,dx$.

**c)** On intègre $U_n$ par parties avec $u(x) = \ln(1 + x)$, $u'(x) = \dfrac{1}{1 + x}$, $v'(x) = x^n$ et $v(x) = \dfrac{x^{n+1}}{n + 1}$ :
$$U_n = \left[\dfrac{x^{n+1}}{n + 1}\ln(1 + x)\right]_0^1 - \dfrac{1}{n + 1}\int_0^1 \dfrac{x^{n+1}}{1 + x}\,dx = \dfrac{\ln 2}{n + 1} - \dfrac{1}{n + 1}\int_0^1 \dfrac{x^{n+1}}{1 + x}\,dx.$$

On exprime l'intégrale grâce à b). L'égalité de b) donne $(-1)^{n+1}\displaystyle\int_0^1 \dfrac{x^{n+1}}{1 + x}\,dx = \ln 2 - \sum_{k=0}^{n}\dfrac{(-1)^k}{k + 1}$. On multiplie par $(-1)^{n+1}$, en utilisant $(-1)^{2(n+1)} = 1$ :
$$\int_0^1 \dfrac{x^{n+1}}{1 + x}\,dx = (-1)^{n+1}\left(\ln 2 - \sum_{k=0}^{n}\dfrac{(-1)^k}{k + 1}\right).$$

On reporte dans l'expression de $U_n$.

Conclusion :
$$U_n = \dfrac{\ln 2}{n + 1} - \dfrac{(-1)^{n+1}}{n + 1}\left(\ln 2 - \sum_{k=0}^{n} \dfrac{(-1)^k}{k + 1}\right).$$

**5) a)** On encadre le dénominateur. Sur $[0;1]$, $1 \le 1 + x \le 2$, donc $\dfrac{1}{2} \le \dfrac{1}{1 + x} \le 1$. En multipliant par $x^{n+1} \ge 0$ :
$$\dfrac{x^{n+1}}{2} \le \dfrac{x^{n+1}}{1 + x} \le x^{n+1}.$$

On intègre sur $[0;1]$, avec $\displaystyle\int_0^1 x^{n+1}\,dx = \dfrac{1}{n + 2}$.

Conclusion :
$$\dfrac{1}{2(n + 2)} \le \int_0^1 \dfrac{x^{n+1}}{1 + x}\,dx \le \dfrac{1}{n + 2}.$$

**b)** On remarque que $V_n = 1 - \dfrac{1}{2} + \cdots + \dfrac{(-1)^n}{n + 1} = \displaystyle\sum_{k=0}^{n}\dfrac{(-1)^k}{k + 1}$. D'après 4) b), $V_n - \ln 2 = -(-1)^{n+1}\displaystyle\int_0^1 \dfrac{x^{n+1}}{1 + x}\,dx$, donc, avec 5) a) :
$$|V_n - \ln 2| = \int_0^1 \dfrac{x^{n+1}}{1 + x}\,dx \le \dfrac{1}{n + 2}.$$

Le majorant tend vers $0$, donc $|V_n - \ln 2| \to 0$.

Conclusion : $\lim\limits_{n \to +\infty} V_n = \ln 2$.

**c)** On multiplie la formule de 4) c) par $n + 1$ et on remplace la somme par $V_n$ :
$$(n + 1)U_n = \ln 2 - (-1)^{n+1}(\ln 2 - V_n).$$

D'après b), $\ln 2 - V_n \to 0$ ; comme $(-1)^{n+1}$ est borné (il vaut $\pm 1$), le produit $(-1)^{n+1}(\ln 2 - V_n)$ tend vers $0$.

Conclusion :
$$\lim\limits_{n \to +\infty}(n + 1)U_n = \ln 2.$$
