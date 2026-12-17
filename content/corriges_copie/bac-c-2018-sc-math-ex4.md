**Partie A**

**1° a)** On dérive : $\left(\ln(1 + e^x)\right)' = \dfrac{e^x}{1 + e^x}$, puis on réduit au même dénominateur :
$$f'(x) = -1 + \dfrac{2e^x}{1 + e^x} = \dfrac{-1 - e^x + 2e^x}{1 + e^x} = \dfrac{e^x - 1}{e^x + 1}.$$
Le dénominateur est positif, et $e^x - 1$ est du signe de $x$. Donc $f'(x)$ est du signe de $x$, et $f(0) = 2\ln 2$.

Limites : en $+\infty$, on lève la forme « $-\infty + \infty$ » en factorisant $e^x$ dans le logarithme, $\ln(1 + e^x) = x + \ln(1 + e^{-x})$ :
$$f(x) = -x + 2\big(x + \ln(1 + e^{-x})\big) = x + 2\ln(1 + e^{-x}) \to +\infty.$$
En $-\infty$ : $\ln(1 + e^x) \to 0$ et $-x \to +\infty$, donc $f(x) \to +\infty$.

| $x$ | $-\infty$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $+\infty$ | ↘ | $2\ln 2$ | ↗ | $+\infty$ |

(On remarque que $f$ est paire : $f(-x) = x + 2\ln(1 + e^{-x}) = x + 2\ln(1 + e^x) - 2x = f(x)$.)

Conclusion : $f$ est décroissante sur $]-\infty;0]$, croissante sur $[0;+\infty[$, de minimum $2\ln 2$.

**b)** Une droite $y = mx + p$ est asymptote quand $f(x) - (mx + p) \to 0$ ; le signe de cette différence donne la position.

En $+\infty$ : $f(x) - x = 2\ln(1 + e^{-x}) \to 0$ : $D : y = x$ est asymptote, et comme $1 + e^{-x} > 1$, $2\ln(1 + e^{-x}) > 0$ : $(C)$ est **au-dessus** de $D$.

En $-\infty$ : $f(x) - (-x) = 2\ln(1 + e^x) \to 0$ : $D' : y = -x$ est asymptote, et $2\ln(1 + e^x) > 0$ : $(C)$ est **au-dessus** de $D'$.

Conclusion : $D : y = x$ (en $+\infty$) et $D' : y = -x$ (en $-\infty$) sont asymptotes, et $(C)$ est au-dessus de chacune.

**c)** On s'appuie sur la parité, le minimum et les asymptotes : on trace $D$ et $D'$, on place le point $(0;2\ln 2)$ avec sa tangente horizontale, puis la courbe se rapproche de ses asymptotes par-dessus.

Conclusion : $(C)$ est symétrique par rapport à $(Oy)$, de minimum $(0;2\ln 2)$ ($2\ln 2 \approx 1{,}39$), au-dessus de ses asymptotes $D$ et $D'$.

**2° a)** On applique le théorème de la bijection : $g$ est continue et strictement croissante sur $[0;+\infty[$, avec $g(0) = 2\ln 2$ et $\lim\limits_{x \to +\infty} g(x) = +\infty$.

Conclusion : $g$ est continue et strictement croissante sur $[0;+\infty[$, de $2\ln 2$ à $+\infty$ : bijection de $I$ sur $J = [2\ln 2;+\infty[$.

**b)** Les courbes de $g$ et $g^{-1}$ sont symétriques par rapport à la droite $y = x$. La tangente horizontale de $(C)$ en $(0;2\ln 2)$ devient verticale, et l'asymptote $D : y = x$ est invariante.

Conclusion : $(C')$ est la symétrique de la partie de $(C)$ d'abscisses positives par rapport à la droite $y = x$ : elle part de $(2\ln 2;0)$ avec une tangente verticale et admet l'asymptote $y = x$.

**Partie B**

**1°** $f'$ a pour primitive $f$, donc l'intégrale se calcule directement. On utilise $f(\ln 5) = -\ln 5 + 2\ln(1 + 5) = -\ln 5 + 2\ln 6$ et $f(0) = 2\ln 2$ :
$$u_1 = \int_0^{\ln 5} f'(t)\,dt = f(\ln 5) - f(0) = -\ln 5 + 2\ln 6 - 2\ln 2 = 2\ln 3 - \ln 5 = \ln\left(\dfrac{9}{5}\right).$$

Conclusion : $u_1 = \ln\left(\dfrac{9}{5}\right)$.

**2° a)** On étudie les variations de $f'$ par le signe de $f''$. En dérivant $f'(x) = 1 - \dfrac{2}{e^x + 1}$ :
$$f''(x) = \dfrac{2e^x}{(1 + e^x)^2} > 0.$$
$f'$ est donc croissante ; sur $[0;\ln 5]$, elle est comprise entre ses valeurs aux bornes : $f'(0) = 0$ et $f'(\ln 5) = \dfrac{5 - 1}{5 + 1} = \dfrac{4}{6} = \dfrac{2}{3}$.

Conclusion : pour tout $x \in [0;\ln 5]$, $0 \le f'(x) \le \dfrac{2}{3}$.

**b)** On élève l'encadrement de a) à la puissance $n$ (nombres positifs, la fonction puissance est croissante sur $[0;+\infty[$), puis on intègre sur $[0;\ln 5]$, de longueur $\ln 5$. Pour $n \ge 1$ : $0 \le \big(f'(t)\big)^n \le \left(\dfrac{2}{3}\right)^n$ sur $[0;\ln 5]$, d'où en intégrant $0 \le u_n \le \left(\dfrac{2}{3}\right)^n\ln 5$.

Pour $n = 0$ : $u_0 = \ln 5$ convient.

Conclusion : pour tout $n \in \mathbb{N}$, $0 \le u_n \le \left(\dfrac{2}{3}\right)^n \ln 5$.

**c)** On passe à la limite dans l'encadrement : $0 < \dfrac{2}{3} < 1$, donc $\left(\dfrac{2}{3}\right)^n \to 0$ ; par le théorème des gendarmes :

Conclusion : $\lim\limits_{n \to +\infty} u_n = 0$.

**3° a)** On réduit au même dénominateur, puis on utilise $(A - B)^2 - (A + B)^2 = -4AB$ avec $A = e^x$, $B = 1$ :
$$\big(f'(x)\big)^2 - 1 = \dfrac{(e^x - 1)^2 - (e^x + 1)^2}{(e^x + 1)^2} = \dfrac{-4e^x}{(e^x + 1)^2} = -2f''(x).$$

Conclusion : l'égalité est vraie pour tout réel $x$, en particulier sur $[0;+\infty[$.

**b)** Par linéarité, on regroupe les deux intégrales et on factorise par $\big(f'(t)\big)^n$, puis on utilise a). On reconnaît alors la forme $u^nu'$, de primitive $\dfrac{u^{n+1}}{n + 1}$, avec $u = f'$ :
$$u_{n+2} - u_n = \int_0^{\ln 5}\big(f'(t)\big)^n\Big(\big(f'(t)\big)^2 - 1\Big)\,dt = -2\int_0^{\ln 5}\big(f'(t)\big)^nf''(t)\,dt = -2\left[\dfrac{\big(f'(t)\big)^{n+1}}{n + 1}\right]_0^{\ln 5},$$
avec $f'(\ln 5) = \dfrac{2}{3}$ et $f'(0) = 0$, donc
$$u_{n+2} - u_n = \dfrac{-2}{n + 1}\left(\dfrac{2}{3}\right)^{n+1}.$$

(Pour $n = 0$, on utilise $u_0 = \ln 5 = \displaystyle\int_0^{\ln 5} 1\,dt$ : la formule reste vraie.)

Conclusion : pour tout $n \in \mathbb{N}$, $u_{n+2} - u_n = \dfrac{-2}{n + 1}\left(\dfrac{2}{3}\right)^{n+1}$.

**c)** On somme les relations de b) en sautant de deux en deux, pour que les termes se télescopent. En appliquant b) à $n = 2k - 2$ ($k \ge 1$) : $u_{2k} - u_{2k-2} = -\dfrac{2}{2k - 1}\left(\dfrac{2}{3}\right)^{2k-1}$. En sommant de $k = 1$ à $n$ :
$$u_{2n} = u_0 - \sum_{k=1}^{n}\dfrac{2}{2k - 1}\left(\dfrac{2}{3}\right)^{2k-1} = \ln 5 - \sum_{k=1}^{n}\dfrac{2}{2k - 1}\left(\dfrac{2}{3}\right)^{2k-1}.$$

En appliquant b) à $n = 2k - 1$ : $u_{2k+1} - u_{2k-1} = -\dfrac{2}{2k}\left(\dfrac{2}{3}\right)^{2k} = -\dfrac{1}{k}\left(\dfrac{2}{3}\right)^{2k}$. En sommant :
$$u_{2n+1} = u_1 - \sum_{k=1}^{n}\dfrac{1}{k}\left(\dfrac{2}{3}\right)^{2k} = \ln\left(\dfrac{9}{5}\right) - \sum_{k=1}^{n}\dfrac{1}{k}\left(\dfrac{2}{3}\right)^{2k}.$$

Conclusion : les deux formules demandées sont établies pour tout $n \in \mathbb{N}^*$.

**4°** On sépare dans $v_n$ les indices impairs $p = 2k - 1$ et pairs $p = 2k$ ($1 \le k \le n$), puis on reconnaît les sommes de c) :
$$v_n = \sum_{k=1}^{n}\dfrac{1}{2k - 1}\left(\dfrac{2}{3}\right)^{2k-1} + \sum_{k=1}^{n}\dfrac{1}{2k}\left(\dfrac{2}{3}\right)^{2k} = \dfrac{\ln 5 - u_{2n}}{2} + \dfrac{\ln\frac{9}{5} - u_{2n+1}}{2}.$$

Comme $\ln 5 + \ln\dfrac{9}{5} = \ln 9 = 2\ln 3$ : $v_n = \ln 3 - \dfrac{u_{2n} + u_{2n+1}}{2}$.

Les suites $(u_{2n})$ et $(u_{2n+1})$ tendent vers $0$, comme $(u_n)$ (question 2° c)).

Conclusion : puisque $u_n \to 0$ : $\lim\limits_{n \to +\infty} v_n = \ln 3$.
