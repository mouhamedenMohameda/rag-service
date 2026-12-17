**I. 1° a)** On compare la limite de $f$ en $0^+$ à $f(0)$, puis on étudie le taux d'accroissement. Pour $x > 0$, $\ln\left(\dfrac{x+1}{x}\right)=\ln(x+1)-\ln x$, donc $f(x) = x\ln(x + 1) - x\ln x$.

Quand $x \to 0^+$ : $x\ln(x + 1) \to 0\times\ln1 = 0$ et $x\ln x \to 0$ (limite de référence), donc $f(x) \to 0 = f(0)$.

Conclusion : $f$ est **continue à droite en $0$**.

Pour la dérivabilité, on simplifie le taux par $x$ :
$$\dfrac{f(x) - f(0)}{x} = \ln\left(\dfrac{x + 1}{x}\right) = \ln\left(1 + \dfrac{1}{x}\right) \to +\infty \quad (x\to0^+),$$
car $1+\dfrac1x\to+\infty$.

Conclusion : $f$ **n'est pas dérivable à droite en $0$** ; $(C)$ admet en $O$ une **demi-tangente verticale**.

**b)** On dérive $f(x)=x\ln(x+1)-x\ln x$ comme une différence de produits $(uv)'=u'v+uv'$ :
$$f'(x) = \ln(x+1)+\dfrac{x}{x+1} - \ln x - 1 = \ln\left(\dfrac{x + 1}{x}\right) + x\left(\dfrac{1}{x + 1} - \dfrac{1}{x}\right) = \ln\left(\dfrac{x + 1}{x}\right) - \dfrac{1}{x + 1}.$$

On dérive à nouveau, avec $\left(\ln(x+1)-\ln x\right)'=\dfrac1{x+1}-\dfrac1x$ et $\left(-\dfrac1{x+1}\right)'=\dfrac1{(x+1)^2}$, puis on réduit au dénominateur $x(x+1)^2$ :
$$f''(x) = \dfrac{1}{x + 1} - \dfrac{1}{x} + \dfrac{1}{(x + 1)^2} = \dfrac{x(x + 1) - (x + 1)^2 + x}{x(x + 1)^2} = \dfrac{-1}{x(x + 1)^2}.$$

Conclusion : $f'(x)=\ln\left(\dfrac{x + 1}{x}\right) - \dfrac{1}{x + 1}$ et $f''(x)=\dfrac{-1}{x(x + 1)^2}$.

**c)** Le signe de $f''$ donne les variations de $f'$ ; la limite de $f'$ en $+\infty$ permet ensuite de conclure sur son signe. Pour $x>0$, $x(x+1)^2>0$ donc $f''(x) < 0$ : $f'$ est strictement décroissante sur $]0;+\infty[$.

En $+\infty$ : $\ln\left(1 + \dfrac{1}{x}\right) \to \ln 1 = 0$ et $\dfrac{1}{x + 1} \to 0$, donc $f'(x) \to 0$.

Une fonction strictement décroissante de limite $0$ en $+\infty$ prend des valeurs strictement supérieures à $0$ : pour $x>0$ et $t>x$, $f'(x)>f'(t)$, et en faisant tendre $t$ vers $+\infty$, $f'(x)\geq0$ ; l'inégalité est stricte car $f'(x)>f'(x+1)\geq0$.

Conclusion : $\forall x > 0$, $f'(x) > 0$.

**2° a)** On se ramène à une limite de référence en posant $u = \dfrac{1}{x}$, qui tend vers $0^+$ quand $x\to+\infty$. Alors $x=\dfrac1u$ et $\dfrac{x+1}{x}=1+u$ :
$$f(x) = \dfrac{\ln(1 + u)}{u} \to 1 \quad (u\to0^+).$$

Conclusion : $\lim\limits_{x \to +\infty} f(x) = 1$ ; la droite $y = 1$ est **asymptote horizontale** en $+\infty$.

**b)** On rassemble les résultats : $f'>0$ sur $]0;+\infty[$, $f(0)=0$, limite $1$ en $+\infty$. $f$ est strictement croissante de $0$ à $1$ :

| $x$ | $0$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | ‖ | $+$ | |
| $f(x)$ | $0$ | ↗ | $1$ |

Point utile : $f(1)=\ln 2\approx0{,}69$.

Conclusion : $(C)$ part de $O$ avec une demi-tangente verticale, passe par $(1;\ln 2)$ et reste sous l'asymptote $y = 1$ (car $f$ croît vers $1$).

**II.** On vérifie que les deux écritures de $g$ sont égales en développant :
$$-\dfrac{1}{x}\big(f(x) - 1\big) = -\dfrac1x\cdot x\ln\left(\dfrac{x + 1}{x}\right)+\dfrac1x = \dfrac{1}{x} - \ln\left(\dfrac{x + 1}{x}\right).$$

Conclusion : les deux écritures de $g$ coïncident.

**1° a)** On calcule l'intégrale avec une primitive de $\dfrac1x$ sur $[n;n+1]\subset]0;+\infty[$ :
$$\displaystyle\int_n^{n+1}\dfrac{dx}{x} = \ln(n + 1) - \ln n = \ln\left(\dfrac{n + 1}{n}\right).$$

Conclusion : $g(n) = \dfrac{1}{n} - \ln\left(\dfrac{n + 1}{n}\right) = \dfrac{1}{n} - \displaystyle\int_n^{n+1}\dfrac{dx}{x}$.

**b)** On encadre l'intégrande puis on intègre (bornes dans l'ordre croissant). Pour $x \in [n;n + 1]$, la fonction inverse étant décroissante : $\dfrac{1}{n + 1} \le \dfrac{1}{x} \le \dfrac{1}{n}$. En intégrant sur cet intervalle de longueur $1$ :
$$\dfrac{1}{n + 1} \le \displaystyle\int_n^{n+1} \dfrac{dx}{x} \le \dfrac{1}{n}.$$

On reporte dans l'expression de $g(n)$ du a) (le signe moins inverse l'encadrement) :
$$0 = \dfrac{1}{n} - \dfrac{1}{n} \le g(n) \le \dfrac{1}{n} - \dfrac{1}{n + 1} = \dfrac{1}{n(n + 1)}.$$

Conclusion : $0 \le g(n) \le \dfrac{1}{n(n + 1)}$.

**2° a)** On écrit l'encadrement de 1° b) au rang $k$, puis on additionne membre à membre. Pour chaque $k = n, n + 1, \dots, 2n$ : $0\leq g(k)\leq\dfrac{1}{k(k+1)}$. En sommant :
$$0 \le g(n) + g(n + 1) + \dots + g(2n) \le \sum_{k=n}^{2n}\dfrac{1}{k(k + 1)} = U_n.$$

Conclusion : $\forall n \ge 1$, $0 \le g(n) + \dots + g(2n) \le U_n$.

**b)** On réduit au même dénominateur, puis on reconnaît une somme télescopique (les termes intermédiaires s'annulent deux à deux) :
$$\dfrac{1}{k} - \dfrac{1}{k + 1} = \dfrac{(k + 1) - k}{k(k + 1)} = \dfrac{1}{k(k + 1)}.$$
$$U_n = \sum_{k=n}^{2n}\left(\dfrac{1}{k} - \dfrac{1}{k + 1}\right) = \dfrac{1}{n} - \dfrac{1}{2n + 1} = \dfrac{2n+1-n}{n(2n+1)}.$$

Conclusion : $U_n = \dfrac{n + 1}{n(2n + 1)}$.

**c)** On calcule la limite de $U_n$ (rapport des termes de plus haut degré), puis on applique le théorème des gendarmes à l'encadrement du a). $U_n = \dfrac{n + 1}{2n^2 + n} \sim \dfrac{n}{2n^2}=\dfrac{1}{2n}\to 0$.

Comme $0 \le g(n) + \dots + g(2n) \le U_n$ et $U_n\to0$ :

Conclusion : $\lim\limits_{n \to +\infty} U_n=0$ et $\lim\limits_{n \to +\infty}\big[g(n) + g(n + 1) + \dots + g(2n)\big] = 0$.
