**1°** Domaine : $f$ est définie sur $\mathbb{R}$ ($1 + e^x > 0$). On écrit $f(x) = (1 + e^x)^{-1/2}$ pour dériver avec $(u^n)' = nu'u^{n-1}$ :
$$f'(x) = -\dfrac{1}{2}e^x(1 + e^x)^{-3/2} = -\dfrac{e^x}{2(1 + e^x)^{3/2}} < 0.$$
$f$ est donc strictement décroissante.

Limites : en $-\infty$, $e^x \to 0$ et $f(x) \to 1$ ; en $+\infty$, $e^x \to +\infty$ et $f(x) \to 0$ ; $f(0) = \dfrac{1}{\sqrt{2}}$.

| $x$ | $-\infty$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | | $-$ | |
| $f(x)$ | $1$ | ↘ | $0$ |

Conclusion : $f$ est strictement décroissante de $1$ à $0$ ; $\Gamma$ admet les asymptotes horizontales $y = 1$ (en $-\infty$) et $y = 0$ (en $+\infty$).

**2°** On étudie la différence $h(x) = f(x) - x$. Comme $f$ est décroissante et $x \mapsto -x$ aussi, $h$ est continue et strictement décroissante sur $\mathbb{R}$, de $+\infty$ (en $-\infty$) à $-\infty$ (en $+\infty$) : par le théorème de la bijection, l'équation $f(x) = x$ a une unique solution $\alpha$.

Encadrement : $h(0{,}5) \approx 0{,}614 - 0{,}5 > 0$ et $h(0{,}6) \approx 0{,}595 - 0{,}6 < 0$, donc $0{,}5 < \alpha < 0{,}6$ ($\alpha \approx 0{,}596$).

**Le sujet demande de montrer $0{,}7 < \alpha < 0{,}8$ : c'est faux**, car $f(0{,}7) \approx 0{,}576 < 0{,}7$, donc $h(0{,}7) < 0$ et $\alpha < 0{,}7$.

Conclusion : l'équation a une unique solution $\alpha$, avec $0{,}5 < \alpha < 0{,}6$.

**3° a)** L'aire entre une courbe et l'axe $(Ox)$ est l'intégrale de la fonction lorsqu'elle est positive, les bornes étant dans l'ordre croissant. $f > 0$ et $\alpha < \ln 3$ ($\ln 3 \approx 1{,}10$).

Conclusion : $A = \displaystyle\int_\alpha^{\ln 3} f(x)\,dx = \int_\alpha^{\ln 3}\dfrac{dx}{\sqrt{1 + e^x}}$.

**b)** On fait un changement de variable : on exprime $x$ en fonction de $t$, puis $dx$ et les nouvelles bornes.
$$t = \dfrac{1}{\sqrt{1 + e^x}} \iff 1 + e^x = \dfrac{1}{t^2} \iff e^x = \dfrac{1 - t^2}{t^2} \iff x = \ln(1 - t^2) - 2\ln t,$$
avec $t \in ]0;1[$. Alors $dx = \left(\dfrac{-2t}{1 - t^2} - \dfrac{2}{t}\right)dt = \dfrac{-2t^2 - 2(1 - t^2)}{t(1 - t^2)}\,dt = \dfrac{-2}{t(1 - t^2)}\,dt$.

Bornes : pour $x = \alpha$ : $t = f(\alpha) = \alpha$ ; pour $x = \ln 3$ : $t = \dfrac{1}{\sqrt{4}} = \dfrac{1}{2}$. Donc
$$A = \int_\alpha^{1/2} t \times \dfrac{-2}{t(1 - t^2)}\,dt = \int_\alpha^{1/2}\dfrac{2\,dt}{t^2 - 1}.$$

Conclusion : $A = \displaystyle\int_\alpha^{\frac{1}{2}} \dfrac{2\,dt}{t^2 - 1}$.

**c)** On réduit au même dénominateur $\dfrac{a}{t - 1} + \dfrac{b}{t + 1} = \dfrac{(a + b)t + a - b}{t^2 - 1}$ et on identifie : $a + b = 0$, $a - b = 2$. Vérification : $\dfrac{1}{t - 1} - \dfrac{1}{t + 1} = \dfrac{2}{t^2 - 1}$ : $a = 1$, $b = -1$.

Une primitive de $\dfrac{1}{t - 1} - \dfrac{1}{t + 1}$ est $\ln|t - 1| - \ln|t + 1|$. Pour $t \in ]0;1[$ :
$$A = \left[\ln\dfrac{1 - t}{1 + t}\right]_\alpha^{1/2} = \ln\dfrac{1}{3} - \ln\dfrac{1 - \alpha}{1 + \alpha} = \ln\left(\dfrac{1 + \alpha}{3(1 - \alpha)}\right) \text{ u.a.} \approx 0{,}28 \text{ u.a.}$$

Conclusion : $a = 1$, $b = -1$ et $A = \ln\left(\dfrac{1 + \alpha}{3(1 - \alpha)}\right) \approx 0{,}28$ u.a.

**4° a)** On encadre $f$ sur l'intervalle d'intégration grâce à sa décroissance. Sur $[\alpha;\ln 3]$, $f$ décroît de $f(\alpha) = \alpha$ à $f(\ln 3) = \dfrac{1}{2}$ : $\dfrac{1}{2} \le f(t) \le \alpha$, donc (nombres positifs, puissance $2n$ croissante) $\dfrac{1}{2^{2n}} \le f(t)^{2n} \le \alpha^{2n}$. En intégrant sur un intervalle de longueur $\ln 3 - \alpha$ :
$$\dfrac{\ln 3 - \alpha}{2^{2n}} \le I_n \le (\ln 3 - \alpha)\alpha^{2n}.$$

Les deux bornes tendent vers $0$ : comme $0 < \alpha < 1$, $\alpha^{2n} \to 0$, et $\dfrac{1}{2^{2n}} \to 0$. Par le théorème des gendarmes :

Conclusion : $\lim\limits_{n \to +\infty} I_n = 0$.

**b)** On calcule le membre de droite en mettant en facteur la plus petite puissance $(1 + e^x)^{-3/2}$, puis on compare avec $f'$ trouvée en 1° :
$$f(x)^3 - f(x) = (1 + e^x)^{-3/2} - (1 + e^x)^{-1/2} = (1 + e^x)^{-3/2}\big(1 - (1 + e^x)\big) = -\dfrac{e^x}{(1 + e^x)^{3/2}} = 2f'(x).$$

Conclusion : pour tout réel $x$, $2f'(x) = \big(f(x)\big)^3 - f(x)$.

**c)** En divisant $(1)$ par $f(x) > 0$ : $f(x)^2 - 1 = \dfrac{2f'(x)}{f(x)}$, d'où $f(x)^2 = 1 + 2\dfrac{f'(x)}{f(x)}$.

Pour $I_1$, on intègre cette égalité : $\dfrac{f'}{f}$ a pour primitive $\ln f$ (car $f > 0$). Avec $f(\ln 3) = \dfrac{1}{2}$ et $f(\alpha) = \alpha$ :
$$I_1 = \int_\alpha^{\ln 3}\left(1 + 2\dfrac{f'(t)}{f(t)}\right)dt = \ln 3 - \alpha + 2\big[\ln f(t)\big]_\alpha^{\ln 3} = \ln 3 - \alpha + 2\ln\dfrac{1}{2} - 2\ln\alpha = \ln\left(\dfrac{3e^{-\alpha}}{4\alpha^2}\right).$$

Conclusion : $I_1 = \ln\left(\dfrac{3e^{-\alpha}}{4\alpha^2}\right)$.

**5° a)** On factorise la différence par $f^{2n-1}$, on utilise $(1)$, puis on reconnaît la forme $2f'f^{2n-1}$, de primitive $\dfrac{f^{2n}}{n}$ :
$$I_{n+1} - I_n = \int_\alpha^{\ln 3} f^{2n-1}(t)\big(f^3(t) - f(t)\big)\,dt = \int_\alpha^{\ln 3} 2f^{2n-1}(t)f'(t)\,dt = \left[\dfrac{f^{2n}(t)}{n}\right]_\alpha^{\ln 3} = \dfrac{1}{n}\left(\dfrac{1}{2^{2n}} - \alpha^{2n}\right).$$

Conclusion : $I_{n+1} - I_n = \dfrac{1}{n}\left(\dfrac{1}{2^{2n}} - \alpha^{2n}\right)$.

**b)** On écrit $I_{n+1}$ comme $I_1$ plus la somme télescopique des différences, puis on utilise a) et 4° c) :
$$I_{n+1} = I_1 + \sum_{k=1}^{n}(I_{k+1} - I_k) = \ln\left(\dfrac{3e^{-\alpha}}{4\alpha^2}\right) + \sum_{k=1}^{n}\dfrac{1}{k}\left(\dfrac{1}{2^{2k}} - \alpha^{2k}\right).$$

Conclusion : la formule demandée est établie.

**c)** On isole la somme dans b) et on passe à la limite. Comme $I_{n+1} \to 0$ (question 4° a)) : $\displaystyle\sum_{k=1}^{n}\dfrac{1}{k}\left(\alpha^{2k} - \dfrac{1}{2^{2k}}\right) \to \ln\left(\dfrac{3e^{-\alpha}}{4\alpha^2}\right)$.

On simplifie grâce à la définition de $\alpha$. Or $f(\alpha) = \alpha$ donne $1 + e^\alpha = \dfrac{1}{\alpha^2}$, soit $e^\alpha = \dfrac{1 - \alpha^2}{\alpha^2}$ et $\dfrac{e^{-\alpha}}{\alpha^2} = \dfrac{1}{1 - \alpha^2}$.

Conclusion : la limite vaut $\ln\left(\dfrac{3}{4(1 - \alpha^2)}\right)$.
