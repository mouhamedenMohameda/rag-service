**1) a)** On écrit $f(x) = (x + 1)e^{-x}$ et on étudie le signe de sa dérivée.

La fonction $f$ est dérivable sur $\mathbb{R}$ comme produit de fonctions dérivables. Avec $(uv)' = u'v + uv'$, où $u(x) = x + 1$ et $v(x) = e^{-x}$, $v'(x) = -e^{-x}$ :
$$f'(x) = e^{-x} - (x + 1)e^{-x} = -xe^{-x}.$$
Comme $e^{-x} > 0$, $f'(x)$ est du signe de $-x$ : positif sur $]-\infty ; 0]$, négatif sur $[0 ; +\infty[$. Le maximum vaut $f(0) = \dfrac{1}{1} = 1$.

Limites :
- en $-\infty$ : $x + 1 \to -\infty$ et $e^{-x} \to +\infty$, donc par produit $f(x) \to -\infty$ ;
- en $+\infty$ : on écrit $f(x) = \dfrac{x}{e^x} + \dfrac{1}{e^x}$ ; par croissances comparées $\dfrac{x}{e^x} \to 0$, et $\dfrac{1}{e^x} \to 0$, donc $f(x) \to 0$.

| $x$ | $-\infty$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | |
| $f(x)$ | $-\infty$ | ↗ | $1$ | ↘ | $0$ |

Conclusion : $f'(x) = -xe^{-x}$ ; $f$ croît de $-\infty$ à $1$ sur $]-\infty ; 0]$, puis décroît vers $0$.

**b)** On rassemble les éléments utiles au tracé.

- Intersection avec l'axe des abscisses : $f(x) = 0 \iff x + 1 = 0 \iff x = -1$. La courbe passe par $(-1 ; 0)$.
- Maximum au point $(0 ; 1)$, où la tangente est horizontale.
- En $+\infty$ : la droite $y = 0$ est asymptote horizontale ; pour $x > -1$, $f(x) > 0$, donc la courbe est au-dessus de l'axe.
- En $-\infty$ : $\dfrac{f(x)}{x} = \left(1 + \dfrac{1}{x}\right)e^{-x} \to +\infty$, car $1 + \dfrac{1}{x} \to 1$ et $e^{-x} \to +\infty$ : branche parabolique de direction $(Oy)$.

Conclusion : $(C)$ monte depuis $-\infty$ (branche parabolique verticale), coupe l'axe des abscisses en $(-1;0)$, atteint son maximum $(0;1)$, puis redescend vers l'asymptote $y = 0$.

**2)** On intègre par parties $F_{n+1}(x) = \displaystyle\int_{-1}^{x}(1 + t)^{n+1}e^{-t}\,dt$ sur $[-1;x]$ (ou $[x ; -1]$). On pose $u(t) = (1 + t)^{n+1}$ et $v'(t) = e^{-t}$, d'où $u'(t) = (n + 1)(1 + t)^n$ et $v(t) = -e^{-t}$. Ces fonctions sont dérivables à dérivées continues sur $\mathbb{R}$.

$$F_{n+1}(x) = \big[-(1 + t)^{n+1}e^{-t}\big]_{-1}^{x} - \int_{-1}^{x}(n + 1)(1 + t)^n\left(-e^{-t}\right)dt.$$

Le crochet vaut $-(1 + x)^{n+1}e^{-x} - \left(-(1 - 1)^{n+1}e^{1}\right) = -f_{n+1}(x) - 0$, car le crochet est nul en $t = -1$. L'intégrale restante vaut $(n + 1)\displaystyle\int_{-1}^{x}(1 + t)^ne^{-t}\,dt = (n + 1)F_n(x)$. Donc
$$F_{n+1}(x) = -f_{n+1}(x) + (n + 1)F_n(x).$$

Conclusion : pour tout $n \in \mathbb{N}^*$ et tout réel $x$, $F_{n+1}(x) = (n + 1)F_n(x) - f_{n+1}(x)$.

**3) a)** On applique la relation de la question 2) en $x = 0$. On a $F_n(0) = I_n$, $F_{n+1}(0) = I_{n+1}$ et $f_{n+1}(0) = \dfrac{(1 + 0)^{n+1}}{e^0} = 1$. Donc
$$I_{n+1} = (n + 1)I_n - f_{n+1}(0) = (n + 1)I_n - 1.$$

Conclusion : pour tout $n \in \mathbb{N}^*$, $I_{n+1} = (n + 1)I_n - 1$.

**b)** On compare les intégrandes $f_{n+1}$ et $f_n$ sur $[-1;0]$.

Pour $t \in [-1;0]$, on a $0 \le 1 + t \le 1$. En multipliant $1 + t \le 1$ par $(1 + t)^n \ge 0$, on obtient $(1 + t)^{n+1} \le (1 + t)^n$. Donc
$$0 \le (1 + t)^{n+1} \le (1 + t)^n,$$
et, en multipliant par $e^{-t} > 0$, $0 \le f_{n+1}(t) \le f_n(t)$.

On intègre sur $[-1;0]$, les bornes étant dans l'ordre croissant (positivité et croissance de l'intégrale) : $0 \le I_{n+1} \le I_n$.

Conclusion : $(I_n)$ est **décroissante** et **positive**.

**c)** On combine la relation de récurrence de 3) a) avec les inégalités de 3) b).

Majoration : $I_{n+1} \le I_n$ et $I_{n+1} = (n + 1)I_n - 1$ donnent
$$(n + 1)I_n - 1 \le I_n \iff nI_n \le 1 \iff I_n \le \dfrac{1}{n}.$$

Minoration : $I_{n+1} \ge 0$ donne
$$(n + 1)I_n - 1 \ge 0 \iff (n + 1)I_n \ge 1 \iff I_n \ge \dfrac{1}{n + 1}.$$

Les deux bornes $\dfrac{1}{n + 1}$ et $\dfrac{1}{n}$ tendent vers $0$. D'après le théorème des gendarmes, $(I_n)$ tend vers $0$.

Conclusion : $\dfrac{1}{n + 1} \le I_n \le \dfrac{1}{n}$ et $\lim\limits_{n \to +\infty} I_n = 0$.

**4) a)** On divise la relation de 3) a) par $(n + 1)!$, en utilisant $(n + 1)! = (n + 1) \times n!$ :
$$U_{n+1} = \dfrac{I_{n+1}}{(n + 1)!} = \dfrac{(n + 1)I_n - 1}{(n + 1)!} = \dfrac{(n + 1)I_n}{(n + 1)\,n!} - \dfrac{1}{(n + 1)!} = \dfrac{I_n}{n!} - \dfrac{1}{(n + 1)!} = U_n - \dfrac{1}{(n + 1)!}.$$

On démontre ensuite par récurrence la propriété $U_n = e - \displaystyle\sum_{k=0}^{n}\dfrac{1}{k!}$ pour $n \geq 1$.

*Initialisation* : $U_1 = I_1 = \displaystyle\int_{-1}^{0}(1 + t)e^{-t}\,dt$. Une primitive de $(1 + t)e^{-t}$ est $-(t + 2)e^{-t}$ (sa dérivée vaut $-e^{-t} + (t + 2)e^{-t} = (t + 1)e^{-t}$). Donc
$$U_1 = \big[-(t + 2)e^{-t}\big]_{-1}^{0} = -2 - (-e) = -2 + e,$$
donc $U_1 = e - \left(\dfrac{1}{0!} + \dfrac{1}{1!}\right)$, puisque $\dfrac{1}{0!} + \dfrac{1}{1!} = 2$.

*Hérédité* : si $U_n = e - \displaystyle\sum_{k=0}^{n}\dfrac{1}{k!}$, alors, d'après la relation démontrée,
$$U_{n+1} = e - \sum_{k=0}^{n}\dfrac{1}{k!} - \dfrac{1}{(n + 1)!} = e - \sum_{k=0}^{n+1}\dfrac{1}{k!}.$$

Conclusion : $U_{n+1} = U_n - \dfrac{1}{(n + 1)!}$ et, pour tout $n \in \mathbb{N}^*$, $U_n = e - \displaystyle\sum_{k=0}^{n}\dfrac{1}{k!}$.

**b)** On encadre $U_n$ grâce à 3) c). Comme $0 \le I_n \le \dfrac{1}{n}$ et $n! > 0$ :
$$0 \le U_n = \dfrac{I_n}{n!} \le \dfrac{1}{n \cdot n!}.$$
Le majorant tend vers $0$, donc, par le théorème des gendarmes, $U_n \to 0$.

D'après 4) a), $\displaystyle\sum_{k=0}^{n}\dfrac{1}{k!} = e - U_n$, qui tend donc vers $e$.

Conclusion :
$$\lim\limits_{n \to +\infty} \sum_{k=0}^{n} \dfrac{1}{k!} = e.$$
