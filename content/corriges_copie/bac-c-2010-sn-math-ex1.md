**1. a)** On étudie les variations de $f$ sur $\mathbb{R}$. La fonction $f$ est dérivable sur $\mathbb{R}$ comme somme de fonctions dérivables, et

$$f'(x) = e^x - 1.$$

*Signe de $f'$.* La fonction exponentielle est strictement croissante et $e^0 = 1$, donc $e^x - 1 < 0$ pour $x < 0$, $e^x - 1 = 0$ pour $x = 0$, et $e^x - 1 > 0$ pour $x > 0$.

*Limites.* En $-\infty$ : $e^x \to 0$ et $-x - 1 \to +\infty$, donc $\lim\limits_{x \to -\infty} f(x) = +\infty$. En $+\infty$, on écrit $f(x) = x\left(\dfrac{e^x}{x} - 1 - \dfrac{1}{x}\right)$ ; par croissance comparée $\dfrac{e^x}{x} \to +\infty$, donc $\lim\limits_{x \to +\infty} f(x) = +\infty$. Enfin $f(0) = 1 - 0 - 1 = 0$.

| $x$ | $-\infty$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $+\infty$ | $\searrow$ | $0$ | $\nearrow$ | $+\infty$ |

Conclusion : $f$ est décroissante sur $]-\infty ; 0]$, croissante sur $[0 ; +\infty[$, et admet en $0$ un minimum égal à $0$.

**b)** D'après le tableau, le minimum de $f$ sur $\mathbb{R}$ est $f(0) = 0$. Donc pour tout réel $x$ :

$$f(x) \geq 0 \iff e^x - x - 1 \geq 0 \iff e^x \geq x + 1.$$

Conclusion : pour tout réel $x$, $e^x \geq x + 1$.

**2. a)** Soit $x > -1$. Alors $1 + x > 0$ et le nombre $X = \ln(1 + x)$ est bien défini. On applique l'inégalité de 1. b) au réel $X$ :

$$e^X \geq X + 1.$$

Or $e^X = e^{\ln(1 + x)} = 1 + x$. L'inégalité devient

$$1 + x \geq \ln(1 + x) + 1, \quad \text{soit} \quad \ln(1 + x) \leq x.$$

Conclusion : pour tout réel $x > -1$, $\ln(1 + x) \leq x$.

**b)** Soit $x < 1$. Alors $-x > -1$, donc on peut appliquer 2. a) au réel $-x$ :

$$\ln\big(1 + (-x)\big) \leq -x.$$

Conclusion : pour tout réel $x < 1$, $\ln(1 - x) \leq -x$.

**3. a)** Soit $k \geq 1$ un entier. Le réel $x = \dfrac{1}{k}$ vérifie $x > -1$, donc d'après 2. a) :

$$\ln\left(1 + \dfrac{1}{k}\right) \leq \dfrac{1}{k}, \quad \text{c'est-à-dire} \quad \ln\left(\dfrac{k + 1}{k}\right) = \ln(k + 1) - \ln k \leq \dfrac{1}{k}.$$

On écrit cette inégalité pour $k = 1, 2, \ldots, n$ et on additionne membre à membre. À gauche, les termes se simplifient deux à deux (somme télescopique) :

$$\sum_{k=1}^{n}\big(\ln(k + 1) - \ln k\big) = \ln(n + 1) - \ln 1 = \ln(n + 1).$$

À droite, on obtient $\displaystyle\sum_{k=1}^{n}\dfrac{1}{k} = S_n$.

Conclusion : pour tout $n \geq 1$, $S_n \geq \ln(n + 1)$.

**b)** On a $\lim\limits_{n \to +\infty} \ln(n + 1) = +\infty$. D'après 3. a), $S_n \geq \ln(n + 1)$ ; par **comparaison** (si $u_n \geq v_n$ et $v_n \to +\infty$, alors $u_n \to +\infty$) :

Conclusion : $\lim\limits_{n \to +\infty} S_n = +\infty$.

**4. a)** Soit $n > 1$. Par définition, $S_n - S_{n-1} = \dfrac{1}{n}$. Donc

$$U_n - U_{n-1} = S_n - S_{n-1} - \ln n + \ln(n - 1) = \dfrac{1}{n} + \ln\dfrac{n - 1}{n} = \dfrac{1}{n} + \ln\left(1 - \dfrac{1}{n}\right).$$

*Signe.* Le réel $x = \dfrac{1}{n}$ vérifie $x < 1$ (car $n > 1$), donc d'après 2. b) :

$$\ln\left(1 - \dfrac{1}{n}\right) \leq -\dfrac{1}{n}, \quad \text{d'où} \quad U_n - U_{n-1} \leq 0.$$

Conclusion : $U_n - U_{n-1} = \dfrac{1}{n} + \ln\left(1 - \dfrac{1}{n}\right)$ et **$(U_n)$ est décroissante**.

**b)** *La suite est minorée.* On écrit $\ln n$ comme une somme télescopique : $\ln n = \displaystyle\sum_{k=1}^{n-1}\ln\dfrac{k + 1}{k}$. Alors

$$U_n = S_n - \ln n = \sum_{k=1}^{n-1}\left[\dfrac{1}{k} - \ln\left(1 + \dfrac{1}{k}\right)\right] + \dfrac{1}{n}.$$

D'après 2. a), chaque crochet est $\geq 0$ ; celui pour $k = 1$ vaut $1 - \ln 2$, et $\dfrac{1}{n} > 0$. Donc pour $n \geq 2$ :

$$U_n \geq 1 - \ln 2 > 0.$$

*Convergence.* $(U_n)$ est décroissante et minorée ; d'après le **théorème de la limite monotone** (toute suite décroissante et minorée converge), elle converge vers un réel $\gamma$, et par passage à la limite $\gamma \geq 1 - \ln 2 > 0$.

*Majoration.* $U_2 = 1 + \dfrac{1}{2} - \ln 2 = \dfrac{3}{2} - \ln 2 \approx 0{,}81$. La suite étant décroissante, $U_n \leq U_2$ pour $n \geq 2$, donc $\gamma \leq U_2 < 1$.

Conclusion : $(U_n)$ converge vers $\gamma$ et $0 < \gamma < 1$ ($\gamma \approx 0{,}577$).
