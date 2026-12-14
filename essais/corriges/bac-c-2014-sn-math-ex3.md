**1. a)** Pour étudier la continuité en $0$, on compare la limite à droite de $f$ en $0$ avec $f(0) = 0$.

Pour $x > 0$, $1 + \dfrac{1}{x} = \dfrac{x + 1}{x}$, donc $\ln\left(1 + \dfrac{1}{x}\right) = \ln(x + 1) - \ln x$ et
$$f(x) = x\ln(x + 1) - x\ln x.$$

Quand $x \to 0^+$ : $\ln(x + 1) \to \ln 1 = 0$, donc $x\ln(x + 1) \to 0$ ; et, par croissances comparées, $x\ln x \to 0$. Donc
$$\lim_{x \to 0^+} f(x) = 0 - 0 = 0 = f(0).$$

Conclusion : $f$ est continue à droite de $0$.

**b)** On étudie la limite du taux d'accroissement en $0$. Pour $x > 0$ :
$$\dfrac{f(x) - f(0)}{x - 0} = \dfrac{x\ln\left(1 + \frac{1}{x}\right)}{x} = \ln\left(1 + \dfrac{1}{x}\right).$$
Quand $x \to 0^+$, $\dfrac{1}{x} \to +\infty$, donc $1 + \dfrac{1}{x} \to +\infty$ et $\ln\left(1 + \dfrac{1}{x}\right) \to +\infty$.

Le taux d'accroissement n'a pas de limite finie : $f$ n'est pas dérivable à droite de $0$.

Interprétation : la limite est $+\infty$, donc la courbe admet à l'origine une **demi-tangente verticale**, dirigée vers le haut.

Conclusion : $f$ n'est pas dérivable à droite de $0$ et sa courbe a une demi-tangente verticale à l'origine.

**c)** On fait le changement de variable $t = \dfrac{1}{x}$. Quand $x \to +\infty$, $t \to 0^+$, et $x = \dfrac{1}{t}$, donc
$$f(x) = \dfrac{1}{t}\ln(1 + t) = \dfrac{\ln(1 + t)}{t}.$$

On utilise la limite usuelle $\displaystyle\lim_{t \to 0} \dfrac{\ln(1 + t)}{t} = 1$ (c'est le nombre dérivé de $t \mapsto \ln(1 + t)$ en $0$). Donc
$$\lim_{x \to +\infty} f(x) = 1.$$

Interprétation : la droite d'équation $y = 1$ est asymptote horizontale à la courbe en $+\infty$.

Conclusion : $\displaystyle\lim_{x \to +\infty} f(x) = 1$ et la droite $y = 1$ est asymptote horizontale en $+\infty$.

**2. a)** On calcule d'abord $f'$, puis $f''$, sur $]0 ; +\infty[$ où $f$ est deux fois dérivable.

On dérive $f(x) = x\ln\left(1 + \dfrac{1}{x}\right)$ avec $(uv)' = u'v + uv'$. La dérivée de $\ln\left(1 + \dfrac{1}{x}\right)$ est $\dfrac{-\frac{1}{x^2}}{1 + \frac{1}{x}} = \dfrac{-1}{x^2 + x} = \dfrac{-1}{x(x + 1)}$. Donc
$$f'(x) = \ln\left(1 + \dfrac{1}{x}\right) + x \times \dfrac{-1}{x(x + 1)} = \ln\left(1 + \dfrac{1}{x}\right) - \dfrac{1}{x + 1}.$$

On dérive à nouveau ; la dérivée de $-\dfrac{1}{x + 1}$ est $\dfrac{1}{(x + 1)^2}$ :
$$f''(x) = \dfrac{-1}{x(x + 1)} + \dfrac{1}{(x + 1)^2} = \dfrac{-(x + 1) + x}{x(x + 1)^2} = \dfrac{-1}{x(x + 1)^2}.$$

Signe de $f'$ : pour $x > 0$, $f''(x) < 0$, donc $f'$ est strictement décroissante sur $]0 ; +\infty[$. Sa limite en $+\infty$ vaut
$$\lim_{x \to +\infty} f'(x) = \ln 1 - 0 = 0 - 0 = 0.$$
Une fonction strictement décroissante qui tend vers $0$ en $+\infty$ reste strictement au-dessus de $0$ : pour tout $x > 0$, $f'(x) > \displaystyle\lim_{+\infty} f' = 0$.

Conclusion : $f''(x) = \dfrac{-1}{x(x + 1)^2} < 0$ et $f'(x) > 0$ pour tout $x > 0$.

**b)** D'après 2. a), $f'(x) > 0$ sur $]0 ; +\infty[$, et $f$ est continue en $0$ : $f$ est strictement croissante sur $[0 ; +\infty[$. Elle part de $f(0) = 0$ et tend vers $1$ en $+\infty$ (question 1. c). En $0^+$, $f'(x) \to +\infty$, ce qui correspond à la demi-tangente verticale.

| $x$ | $0$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | $+\infty$ | $+$ | $0$ |
| $f(x)$ | $0$ | $\nearrow$ | $1$ |

Conclusion : $f$ est strictement croissante de $0$ à $1$ sur $[0 ; +\infty[$, donc $0 \leq f(x) < 1$.

**c)** On rassemble les éléments obtenus :
- la courbe part de l'origine avec une demi-tangente verticale (question 1. b) ;
- elle est croissante (question 2. b) et concave, car $f'' < 0$ ;
- la droite $y = 1$ est asymptote en $+\infty$, et la courbe reste sous cette asymptote puisque $f(x) < 1$.

Conclusion : la courbe monte depuis l'origine, d'abord verticalement, puis s'aplatit en se rapprochant de la droite $y = 1$ par-dessous.

**3. a)** On justifie que l'intégrale $A_n$ existe pour tout $n \geq 1$.

Pour $x > 0$, $f_n(x) = x^{n-1} \times x\ln\left(1 + \dfrac{1}{x}\right) = x^{n-1}f(x)$, et en $0$, $f_n(0) = 0 = 0^{n-1}f(0)$ (pour $n = 1$, $f_1 = f$). Donc $f_n(x) = x^{n-1}f(x)$ sur $[0 ; 1]$. C'est le produit de la fonction continue $x \mapsto x^{n-1}$ et de $f$, continue sur $[0 ; 1]$ (dérivable sur $]0 ; 1]$ et continue en $0$ d'après 1. a). La fonction $f_n$ est donc continue sur $[0 ; 1]$, et son intégrale $A_n$ existe.

Conclusion : pour tout $n \geq 1$, $A_n$ est bien défini, donc $(A_n)$ est une suite numérique.

**b)** D'après 2. b), $f$ est croissante sur $[0 ; +\infty[$ avec $f(0) = 0$ et $f(x) < 1$. Donc, pour tout $x \in [0 ; 1]$, $0 \leq f(x) \leq 1$.

En multipliant par $x^{n-1} \geq 0$, on conserve le sens des inégalités.

Conclusion : pour tout $x \in [0 ; 1]$, $0 \leq x^{n-1}f(x) \leq x^{n-1}$.

**c)** On a vu en 3. a) que $f_n(x) = x^{n-1}f(x)$. On intègre l'encadrement de 3. b) sur $[0 ; 1]$ (positivité et croissance de l'intégrale) :
$$0 \leq A_n \leq \int_0^1 x^{n-1}\,dx = \Big[\dfrac{x^n}{n}\Big]_0^1 = \dfrac{1}{n}.$$

Comme $\dfrac{1}{n} \to 0$, le théorème des gendarmes donne $A_n \to 0$.

Conclusion : $0 \leq A_n \leq \dfrac{1}{n}$ et $\lim\limits_{n \to +\infty} A_n = 0$.

**4. a)** On intègre par parties sur $[\alpha ; 1]$, avec $0 < \alpha < 1$. On pose $u(x) = \ln x$, $u'(x) = \dfrac{1}{x}$, $v'(x) = x^n$ et $v(x) = \dfrac{x^{n+1}}{n+1}$ ; ces fonctions sont dérivables à dérivées continues sur $[\alpha ; 1]$ :
$$I_n(\alpha) = \Big[\dfrac{x^{n+1}}{n+1}\ln x\Big]_\alpha^1 - \int_\alpha^1 \dfrac{x^{n+1}}{n+1} \times \dfrac{1}{x}\,dx = -\dfrac{\alpha^{n+1}\ln\alpha}{n+1} - \int_\alpha^1 \dfrac{x^n}{n+1}\,dx,$$
car $\ln 1 = 0$. Ensuite
$$\int_\alpha^1 \dfrac{x^n}{n+1}\,dx = \dfrac{1}{n+1}\Big[\dfrac{x^{n+1}}{n+1}\Big]_\alpha^1 = \dfrac{1 - \alpha^{n+1}}{(n+1)^2}.$$

Conclusion :
$$I_n(\alpha) = -\dfrac{\alpha^{n+1}\ln\alpha}{n+1} - \dfrac{1 - \alpha^{n+1}}{(n+1)^2}.$$

**b)** On fait tendre $\alpha$ vers $0^+$ dans l'expression de 4. a).

- Par croissances comparées, $\alpha^{n+1}\ln\alpha \to 0$ (car $n + 1 \geq 1$).
- $\alpha^{n+1} \to 0$, donc $\dfrac{1 - \alpha^{n+1}}{(n+1)^2} \to \dfrac{1}{(n+1)^2}$.

Conclusion : $\displaystyle\lim_{\alpha \to 0^+} I_n(\alpha) = -\dfrac{1}{(n+1)^2}$, c'est-à-dire $I_n = \dfrac{-1}{(n+1)^2}$.

**c)** On intègre $J_{n+1}$ par parties, puis on relie l'intégrale obtenue à $J_n$ par une seconde intégration par parties.

Première étape : avec $u(x) = \ln(x + 1)$, $u'(x) = \dfrac{1}{x + 1}$, $v'(x) = x^{n+1}$ et $v(x) = \dfrac{x^{n+2}}{n+2}$ :
$$J_{n+1} = \Big[\dfrac{x^{n+2}}{n+2}\ln(x + 1)\Big]_0^1 - \dfrac{1}{n+2}\int_0^1 \dfrac{x^{n+2}}{x + 1}\,dx = \dfrac{\ln 2}{n+2} - \dfrac{K_{n+2}}{n+2},$$
en notant $K_m = \displaystyle\int_0^1 \dfrac{x^m}{x + 1}\,dx$.

Relation entre les $K_m$ : pour $m \geq 1$, $\dfrac{x^m + x^{m-1}}{x + 1} = \dfrac{x^{m-1}(x + 1)}{x + 1} = x^{m-1}$. Par linéarité,
$$K_m + K_{m-1} = \int_0^1 x^{m-1}\,dx = \dfrac{1}{m}.$$

Lien avec $J_n$ : la même intégration par parties, au rang $n$, donne $J_n = \dfrac{\ln 2}{n+1} - \dfrac{K_{n+1}}{n+1}$, d'où $K_{n+1} = \ln 2 - (n + 1)J_n$.

On en déduit, avec $m = n + 2$ :
$$K_{n+2} = \dfrac{1}{n+2} - K_{n+1} = \dfrac{1}{n+2} - \ln 2 + (n + 1)J_n.$$

On reporte dans l'expression de $J_{n+1}$ :
$$J_{n+1} = \dfrac{\ln 2}{n+2} - \dfrac{1}{(n+2)^2} + \dfrac{\ln 2}{n+2} - \dfrac{n+1}{n+2}J_n = \dfrac{2\ln 2}{n+2} - \dfrac{1}{(n+2)^2} - \dfrac{n+1}{n+2}J_n.$$

Conclusion : pour tout $n \geq 1$, $J_{n+1} = \dfrac{2\ln 2}{n + 2} - \dfrac{1}{(n+2)^2} - \dfrac{n+1}{n+2}\,J_n$.
