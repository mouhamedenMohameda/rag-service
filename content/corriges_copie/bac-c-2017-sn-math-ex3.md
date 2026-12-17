**1)** On cherche une abscisse où la valeur de $f_n(x)$ ne dépend pas de $n$. Le facteur $e^{-nx}$ dépend de $n$, sauf si $x = 0$, où il vaut $e^0 = 1$.

Conclusion : pour tout $n$ : $f_n(0) = \dfrac{1}{1 + 1} = \dfrac{1}{2}$. Toutes les courbes passent par le point $\left(0;\dfrac{1}{2}\right)$.

**2) a)** Pour $n = 0$, $e^{-0 \cdot x} = 1$ : $f_0(x) = \dfrac{1}{1 + e^{-x}}$. C'est l'inverse de $u(x) = 1 + e^{-x} > 0$, avec $u'(x) = -e^{-x}$ ; on utilise $\left(\dfrac{1}{u}\right)' = -\dfrac{u'}{u^2}$ :
$$f_0'(x) = \dfrac{e^{-x}}{(1 + e^{-x})^2} > 0.$$

Limites : en $-\infty$, $e^{-x} \to +\infty$ et $f_0(x) \to 0$ ; en $+\infty$, $e^{-x} \to 0$ et $f_0(x) \to 1$.

| $x$ | $-\infty$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f_0'(x)$ | | $+$ | | $+$ | |
| $f_0(x)$ | $0$ | ↗ | $\frac{1}{2}$ | ↗ | $1$ |

Conclusion : $f_0$ est strictement croissante de $0$ à $1$. Asymptotes horizontales : $y = 0$ en $-\infty$, $y = 1$ en $+\infty$.

**b)** On calcule $f_0(-x)$ et on multiplie numérateur et dénominateur par $e^{-x}$ pour retrouver le même dénominateur que $f_0(x)$ :
$$f_0(-x) = \dfrac{1}{1 + e^{x}} = \dfrac{e^{-x}}{e^{-x} + 1}, \qquad f_0(x) + f_0(-x) = \dfrac{1 + e^{-x}}{1 + e^{-x}} = 1.$$

Les coordonnées du milieu sont les moyennes des coordonnées de $M(x;f_0(x))$ et $N(-x;f_0(-x))$ :
$$A\left(\dfrac{x + (-x)}{2};\dfrac{f_0(x) + f_0(-x)}{2}\right) = \left(0;\dfrac{1}{2}\right).$$

Conclusion : le milieu de $[MN]$ est $A\left(0;\dfrac{1}{2}\right)$, indépendant de $x$ : $A$ est **centre de symétrie** de $(C_0)$.

**3) a)** On compare $f_1(x)$ et $f_0(-x)$ en multipliant numérateur et dénominateur de $f_1(x)$ par $e^x$ :
$$f_1(x) = \dfrac{e^{-x}}{1 + e^{-x}} = \dfrac{1}{e^x + 1} = f_0(-x).$$

La symétrie d'axe $(Oy)$ envoie $(x;y)$ sur $(-x;y)$. Donc $M(x;y) \in (C_1) \iff y = f_0(-x) \iff M'(-x;y) \in (C_0)$.

Conclusion : les courbes $(C_0)$ et $(C_1)$ sont symétriques par rapport à l'axe des ordonnées.

**b)** La symétrie par rapport à $(Oy)$ inverse le sens de variation et échange les limites en $-\infty$ et en $+\infty$.

| $x$ | $-\infty$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f_1(x)$ | $1$ | ↘ | $\frac{1}{2}$ | ↘ | $0$ |

Conclusion : $f_1$ est strictement décroissante sur $\mathbb{R}$, de $1$ (en $-\infty$) à $0$ (en $+\infty$), avec $f_1(0) = \dfrac{1}{2}$.

**c)** On rassemble les éléments des questions précédentes.

Conclusion : $(C_0)$ et $(C_1)$ passent par $\left(0;\dfrac{1}{2}\right)$, ont pour asymptotes $y = 0$ et $y = 1$, et sont symétriques par rapport à $(Oy)$ ; $(C_0)$ monte de $0$ vers $1$, $(C_1)$ descend de $1$ vers $0$.

**4) a)** En $+\infty$ : $e^{-nx} \to 0$ (car $n > 0$) et $1 + e^{-x} \to 1$, donc $f_n(x) \to 0$ (asymptote $y = 0$).

En $-\infty$, on a une forme « $\dfrac{\infty}{\infty}$ ». On multiplie numérateur et dénominateur par $e^x$ : $f_n(x) = \dfrac{e^{-(n-1)x}}{e^x + 1}$ : $e^{-(n-1)x} \to +\infty$ (car $n - 1 > 0$) et $e^x + 1 \to 1$, donc $f_n(x) \to +\infty$.

Pour le quotient, on sépare : $\dfrac{f_n(x)}{x} = \dfrac{e^{-(n-1)x}}{x} \times \dfrac{1}{e^x + 1}$. Avec $X = -(n - 1)x \to +\infty$, on a $x = -\dfrac{X}{n - 1}$, et par croissance comparée : $\dfrac{e^{-(n-1)x}}{x} = -(n - 1)\dfrac{e^X}{X} \to -\infty$.

Conclusion : $\lim\limits_{x \to +\infty} f_n(x) = 0$, $\lim\limits_{x \to -\infty} f_n(x) = +\infty$ et $\lim\limits_{x \to -\infty} \dfrac{f_n(x)}{x} = -\infty$ : **branche parabolique de direction $(Oy)$** en $-\infty$.

**b)** On dérive le quotient avec $\left(\dfrac{u}{v}\right)' = \dfrac{u'v - uv'}{v^2}$, où $u = e^{-nx}$, $u' = -ne^{-nx}$, $v = 1 + e^{-x}$, $v' = -e^{-x}$ ; on factorise par $e^{-nx}$ :
$$f_n'(x) = \dfrac{-ne^{-nx}(1 + e^{-x}) + e^{-nx}e^{-x}}{(1 + e^{-x})^2} = -\dfrac{e^{-nx}\big(n + (n - 1)e^{-x}\big)}{(1 + e^{-x})^2} < 0.$$
La dérivée est strictement négative, car $n > 0$ et $n - 1 > 0$ rendent la parenthèse positive.

| $x$ | $-\infty$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f_n'(x)$ | | $-$ | | $-$ | |
| $f_n(x)$ | $+\infty$ | ↘ | $\frac{1}{2}$ | ↘ | $0$ |

Conclusion : $f_n$ est strictement décroissante sur $\mathbb{R}$, de $+\infty$ à $0$, avec $f_n(0) = \dfrac{1}{2}$.

**5) a)** Existence : $f_n$ est continue sur $[0;1]$ (quotient de fonctions continues, dénominateur non nul), donc $u_n$ existe pour tout $n$.

Calcul de $u_0$ : on multiplie numérateur et dénominateur par $e^x$ pour reconnaître la forme $\dfrac{v'}{v}$ avec $v(x) = e^x + 1 > 0$, de primitive $\ln v$ :
$$u_0 = \int_0^1 \dfrac{e^x}{e^x + 1}\,dx = \big[\ln(e^x + 1)\big]_0^1 = \ln(e + 1) - \ln 2 = \ln\left(\dfrac{1 + e}{2}\right).$$

Conclusion : $(u_n)$ est bien définie et $u_0 = \ln\left(\dfrac{1 + e}{2}\right)$.

**b)** Par linéarité, on additionne les intégrandes, qui ont le même dénominateur : $f_0(x) + f_1(x) = \dfrac{1 + e^{-x}}{1 + e^{-x}} = 1$, donc $u_0 + u_1 = \displaystyle\int_0^1 \dfrac{1 + e^{-x}}{1 + e^{-x}}\,dx = 1$.

De même, on factorise $e^{-nx}$ au numérateur : $f_{n+1}(x) + f_n(x) = \dfrac{e^{-nx}(e^{-x} + 1)}{1 + e^{-x}} = e^{-nx}$. Pour $n \ge 1$ : $u_{n+1} + u_n = \displaystyle\int_0^1 \dfrac{e^{-nx}(e^{-x} + 1)}{1 + e^{-x}}\,dx = \int_0^1 e^{-nx}\,dx = \left[-\dfrac{e^{-nx}}{n}\right]_0^1 = \dfrac{1 - e^{-n}}{n}$.

On en déduit $u_1$ avec la première relation, puis $u_2$ avec la seconde pour $n = 1$ ($u_2 + u_1 = 1 - e^{-1}$).

Conclusion : $u_1 = 1 - \ln\left(\dfrac{1 + e}{2}\right) \approx 0{,}380$ et $u_2 = (1 - e^{-1}) - u_1 = \ln\left(\dfrac{1 + e}{2}\right) - \dfrac{1}{e} \approx 0{,}252$.

**c)** Monotonie : pour $x \in [0;1]$, $f_{n+1}(x) = e^{-x}f_n(x)$ et $0 < e^{-x} \le 1$, donc $f_{n+1}(x) \le f_n(x)$. En intégrant, $u_{n+1} \le u_n$ : $(u_n)$ est décroissante. Elle est positive ($f_n > 0$) ; décroissante et minorée, elle est convergente.

Limite : on utilise la relation de b). Comme $u_{n+1} \ge 0$, $0 \le u_n \le u_{n+1} + u_n = \dfrac{1 - e^{-n}}{n} \le \dfrac{1}{n}$ pour $n \ge 1$. Le majorant tend vers $0$ ; par le théorème des gendarmes :

Conclusion : $(u_n)$ est décroissante et positive, donc **convergente**, et $\lim\limits_{n \to +\infty} u_n = 0$.
