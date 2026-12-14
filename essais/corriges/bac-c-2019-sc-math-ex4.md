$f$ n'est définie que pour $x > 0$ (à cause de $\ln x$), donc sur $]0;+\infty[$ (le sujet écrit « sur $]-1;+\infty[$ »).

**1. a)** On étudie chaque morceau de $u(x) = 1 + x^3 - 3x^3\ln x$.

En $0^+$ : $x^3\ln x \to 0$ (croissance comparée) et $x^3 \to 0$, donc $u(x) \to 1$.

En $+\infty$ : on garde la forme factorisée, $1 - 3\ln x \to -\infty$ et $x^3 \to +\infty$, donc $x^3(1 - 3\ln x) \to -\infty$ et $u(x) \to -\infty$.

Conclusion : $\lim\limits_{x \to 0^+} u(x) = 1$ et $\lim\limits_{x \to +\infty} u(x) = -\infty$.

**b)** On dérive le produit $x^3(1 - 3\ln x)$ :
$$u'(x) = 3x^2(1 - 3\ln x) + x^3 \times \left(-\dfrac{3}{x}\right) = 3x^2 - 9x^2\ln x - 3x^2 = -9x^2\ln x.$$
Comme $9x^2 > 0$, $u'(x)$ est du signe de $-\ln x$ : positif sur $]0;1[$, négatif sur $]1;+\infty[$. $u(1) = 1 + 1 \times (1 - 0) = 2$.

| $x$ | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $u'(x)$ | | $+$ | $0$ | $-$ | |
| $u(x)$ | $1$ | ↗ | $2$ | ↘ | $-\infty$ |

Conclusion : $u$ croît de $1$ à $2$ sur $]0;1]$, puis décroît de $2$ à $-\infty$ sur $[1;+\infty[$.

**c)** On sépare les deux intervalles du tableau. Sur $]0;1]$, $u$ est croissante à partir de la limite $1$, donc $u(x) > 1 > 0$ : pas de solution.

Sur $[1;+\infty[$, on applique le théorème de la bijection : $u$ est continue et strictement décroissante de $2$ à $-\infty$ : elle s'annule une seule fois, en $\alpha$. Pour l'encadrer, on calcule : $u(1{,}5) \approx 0{,}27 > 0$ et $u(1{,}6) \approx -0{,}68 < 0$, donc $1{,}5 \le \alpha \le 1{,}6$ ($\alpha \approx 1{,}53$).

Conclusion : $u(x) > 0$ sur $]0;\alpha[$, $u(\alpha) = 0$, $u(x) < 0$ sur $]\alpha;+\infty[$.

**2. a)** En $0^+$ : $3\ln x \to -\infty$ et $1 + x^3 \to 1$, donc $f(x) \to -\infty$ : la droite $x = 0$ est **asymptote verticale**.

En $+\infty$, on a une forme « $\dfrac{\infty}{\infty}$ » ; on fait apparaître $\dfrac{\ln x}{x^3}$, qui tend vers $0$ par croissance comparée : $f(x) = \dfrac{3\ln x}{x^3} \times \dfrac{x^3}{1 + x^3} \to 0 \times 1 = 0$ : la droite $y = 0$ est **asymptote horizontale**.

Conclusion : asymptote verticale $x = 0$ et asymptote horizontale $y = 0$ en $+\infty$.

**b)** On dérive le quotient avec $\left(\dfrac{u}{v}\right)' = \dfrac{u'v - uv'}{v^2}$, puis on met $\dfrac{3}{x}$ en facteur au numérateur :
$$f'(x) = \dfrac{\frac{3}{x}(1 + x^3) - 3\ln x \times 3x^2}{(1 + x^3)^2} = \dfrac{3(1 + x^3 - 3x^3\ln x)}{x(1 + x^3)^2} = \dfrac{3u(x)}{x(1 + x^3)^2}.$$
Comme $x(1 + x^3)^2 > 0$, $f'(x)$ est du signe de $u(x)$ (question 1. c).

| $x$ | $0$ | | $\alpha$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | |
| $f(x)$ | ‖ $-\infty$ | ↗ | $\frac{1}{\alpha^3}$ | ↘ | $0$ |

Conclusion : $f$ est croissante sur $]0;\alpha]$ et décroissante sur $[\alpha;+\infty[$.

**c)** On utilise l'égalité $u(\alpha) = 0$ pour remplacer $3\ln\alpha$ :
$$u(\alpha) = 0 \iff 1 + \alpha^3 = 3\alpha^3\ln\alpha \iff 3\ln\alpha = \dfrac{1 + \alpha^3}{\alpha^3},$$
donc $f(\alpha) = \dfrac{3\ln\alpha}{1 + \alpha^3} = \dfrac{1}{\alpha^3}$ ($\approx 0{,}28$).

Pour le tracé : $f(x) = 0 \iff \ln x = 0 \iff x = 1$.

Conclusion : $f(\alpha) = \dfrac{1}{\alpha^3}$ ; $(C)$ coupe l'axe des abscisses en $(1;0)$, a pour maximum $\left(\alpha;\dfrac{1}{\alpha^3}\right)$ et les asymptotes $x = 0$ et $y = 0$.

**3. a)** On compare les intégrandes de $v_{n+1}$ et $v_n$. Pour $t \in [1;e]$ : $0 \le \ln t \le 1$, donc $0 \le (\ln t)^{n+1} \le (\ln t)^n$ (multiplier par un nombre de $[0;1]$ fait diminuer) et, en divisant par $1 + t^3 > 0$ puis en intégrant ($1 \le e$), $0 \le v_{n+1} \le v_n$.

Une suite décroissante et minorée converge.

Conclusion : $(v_n)$ est **décroissante** et **minorée par $0$**, donc **convergente**.

**b)** On encadre le facteur $\dfrac{1}{1 + t^3}$. Pour $t \in [1;e]$ : $2 \le 1 + t^3 \le 1 + e^3$, donc $\dfrac{1}{1 + e^3} \le \dfrac{1}{1 + t^3} \le \dfrac{1}{2} \le 1$. En multipliant par $(\ln t)^n \ge 0$ et en intégrant :
$$\dfrac{1}{1 + e^3}\int_1^e (\ln t)^n\,dt \le v_n \le \dfrac{1}{2}\int_1^e (\ln t)^n\,dt \le \int_1^e (\ln t)^n\,dt.$$

Conclusion : $\dfrac{1}{1 + e^3}\displaystyle\int_1^e (\ln t)^n\,dt \le v_n \le \int_1^e (\ln t)^n\,dt$.

**4. a)** On reprend la comparaison des intégrandes de 3. a), sans le facteur $\dfrac{1}{1 + t^3}$. Comme en 3. a) : $0 \le (\ln t)^{n+1} \le (\ln t)^n$ sur $[1;e]$, donc $w_{n+1} \le w_n$.

Conclusion : $(w_n)$ est décroissante.

**b)** On intègre par parties en dérivant la puissance du logarithme, avec $u = (\ln t)^{n+1}$, $u' = \dfrac{(n + 1)(\ln t)^n}{t}$ et $v' = 1$, $v = t$ ; le $t$ se simplifie dans l'intégrale restante :
$$w_{n+1} = \big[t(\ln t)^{n+1}\big]_1^e - (n + 1)\int_1^e (\ln t)^n\,dt = e - (n + 1)w_n,$$
car $e(\ln e)^{n+1} = e$ et $1 \times (\ln 1)^{n+1} = 0$.

Conclusion : pour tout $n \ge 1$, $w_{n+1} = e - (n + 1)w_n$.

**c)** On combine la relation de b) avec deux propriétés de $(w_n)$ : décroissante, et positive.

Minorant : $w_{n+1} \le w_n$ donne $e - (n + 1)w_n \le w_n$, soit $e \le (n + 2)w_n$, et $w_n \ge \dfrac{e}{n + 2}$.

Majorant : $w_{n+1} \ge 0$ donne $(n + 1)w_n \le e$, soit $w_n \le \dfrac{e}{n + 1}$.

Les deux bornes tendent vers $0$. Par le théorème des gendarmes, $\lim\limits_{n \to +\infty} w_n = 0$.

Conclusion : $\dfrac{e}{n + 2} \le w_n \le \dfrac{e}{n + 1}$ et $\lim\limits_{n \to +\infty} w_n = 0$.

**d)** On reconnaît $w_n$ dans l'encadrement de 3. b). C'est l'encadrement intermédiaire obtenu en 3. b) : $\dfrac{w_n}{1 + e^3} \le v_n \le \dfrac{w_n}{2}$. Les deux bornes tendent vers $0$, puisque $w_n$ tend vers $0$ ; par le théorème des gendarmes :

Conclusion : comme $w_n \to 0$, $\lim\limits_{n \to +\infty} v_n = 0$.
