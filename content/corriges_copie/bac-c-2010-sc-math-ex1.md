**1. a)** *Existence.* Pour tout entier naturel $n$, la fonction $x \mapsto x^ne^x$ est continue sur $\mathbb{R}$ comme produit de fonctions continues. Une fonction continue sur un intervalle y est intégrable, donc $G_n(t)$ existe pour tout réel $t$ (l'intégrale est prise sur $[0 ; t]$ ou sur $[t ; 0]$).

*Calcul de $G_0(t)$.* Une primitive de $e^x$ est $e^x$, donc

$$G_0(t) = \Big[e^x\Big]_0^t = e^t - 1.$$

*Calcul de $G_1(t)$.* On intègre par parties, avec la formule $\displaystyle\int_0^t u\,v' = \Big[u\,v\Big]_0^t - \int_0^t u'\,v$, en posant $u(x) = x$, $u'(x) = 1$, $v'(x) = e^x$, $v(x) = e^x$ ; ces fonctions sont dérivables à dérivées continues :

$$G_1(t) = \Big[xe^x\Big]_0^t - \int_0^t e^x\,dx = te^t - (e^t - 1) = te^t - e^t + 1.$$

Conclusion : $G_0(t) = e^t - 1$ et $G_1(t) = te^t - e^t + 1$.

**b)** Soit $t \geq 0$ et $x \in [0 ; t]$. La fonction exponentielle est croissante, donc $e^0 \leq e^x \leq e^t$, soit $1 \leq e^x \leq e^t$. En multipliant par $x \geq 0$ (ce qui conserve le sens des inégalités) :

$$x \leq xe^x \leq xe^t.$$

Les bornes vérifient $0 \leq t$, donc on peut intégrer ces inégalités sur $[0 ; t]$ (positivité de l'intégrale) :

$$\int_0^t x\,dx \leq \int_0^t xe^x\,dx \leq e^t\int_0^t x\,dx, \quad \text{avec} \quad \int_0^t x\,dx = \dfrac{t^2}{2}.$$

Conclusion : pour tout $t \geq 0$, $\dfrac{t^2}{2} \leq G_1(t) \leq \dfrac{t^2}{2}e^t$.

**c)** Soit $t \leq 0$. On remet les bornes dans l'ordre croissant :

$$G_1(t) = \int_0^t xe^x\,dx = -\int_t^0 xe^x\,dx = \int_t^0 (-x)e^x\,dx.$$

Pour $x \in [t ; 0]$ : $-x \geq 0$ et, par croissance de l'exponentielle, $e^t \leq e^x \leq 1$. En multipliant par $-x \geq 0$ :

$$(-x)e^t \leq (-x)e^x \leq -x.$$

On intègre sur $[t ; 0]$, avec $\displaystyle\int_t^0 (-x)\,dx = \Big[-\dfrac{x^2}{2}\Big]_t^0 = \dfrac{t^2}{2}$ :

$$e^t\,\dfrac{t^2}{2} \leq G_1(t) \leq \dfrac{t^2}{2}.$$

Conclusion : pour tout $t \leq 0$, $\dfrac{1}{2}t^2e^t \leq G_1(t) \leq \dfrac{1}{2}t^2$.

**d)** Pour $t \neq 0$, on reconnaît $G_1(t)$ au numérateur et on fait apparaître deux facteurs dont on connaît la limite :

$$\dfrac{te^t - e^t + 1}{t(e^t - 1)} = \dfrac{G_1(t)}{t^2} \times \dfrac{t}{e^t - 1}.$$

*Premier facteur.* En divisant les encadrements de b) et c) par $t^2 > 0$ : pour $t > 0$, $\dfrac{1}{2} \leq \dfrac{G_1(t)}{t^2} \leq \dfrac{1}{2}e^t$ ; pour $t < 0$, $\dfrac{1}{2}e^t \leq \dfrac{G_1(t)}{t^2} \leq \dfrac{1}{2}$. Dans les deux cas, les bornes tendent vers $\dfrac{1}{2}$ quand $t \to 0$, donc, d'après le **théorème des gendarmes**, $\lim\limits_{t \to 0} \dfrac{G_1(t)}{t^2} = \dfrac{1}{2}$.

*Second facteur.* $\dfrac{e^t - 1}{t}$ est le taux d'accroissement de l'exponentielle en $0$, donc $\lim\limits_{t \to 0} \dfrac{e^t - 1}{t} = \exp'(0) = 1$, et $\lim\limits_{t \to 0} \dfrac{t}{e^t - 1} = 1$.

Conclusion : par produit, $\displaystyle\lim_{t \to 0} \dfrac{te^t - e^t + 1}{t(e^t - 1)} = \dfrac{1}{2}$.

**2. a)** Pour $n \geq 1$, on intègre par parties avec $u(x) = x^n$, $u'(x) = nx^{n-1}$, $v'(x) = e^x$, $v(x) = e^x$ :

$$G_n(t) = \Big[x^ne^x\Big]_0^t - \int_0^t nx^{n-1}e^x\,dx = t^ne^t - n\,G_{n-1}(t).$$

En prenant $t = 1$ :

$$I_n = G_n(1) = e - n\,I_{n-1}, \quad \text{avec} \quad I_0 = G_0(1) = e - 1.$$

Conclusion : pour tout $n \geq 1$, $G_n(t) = t^ne^t - nG_{n-1}(t)$ et $I_n = e - nI_{n-1}$.

**b)** *Positivité.* Sur $[0 ; 1]$, $x^n \geq 0$ et $e^x > 0$, donc $x^ne^x \geq 0$ ; par positivité de l'intégrale ($0 \leq 1$), $I_n \geq 0$.

*Décroissance.* Pour $x \in [0 ; 1]$, $x^{n+1} = x \cdot x^n \leq x^n$, donc $x^{n+1}e^x \leq x^ne^x$. En intégrant sur $[0 ; 1]$ :

$$I_{n+1} - I_n = \int_0^1 (x^{n+1} - x^n)e^x\,dx \leq 0.$$

La suite $(I_n)$ est décroissante et minorée par $0$. D'après le théorème de la limite monotone (toute suite décroissante et minorée converge), elle converge.

Conclusion : $(I_n)$ est positive et décroissante, donc convergente.

**c)** Pour $x \in [0 ; 1]$, $1 \leq e^x \leq e$, donc, en multipliant par $x^n \geq 0$ :

$$x^n \leq x^ne^x \leq e\,x^n.$$

On intègre sur $[0 ; 1]$, avec $\displaystyle\int_0^1 x^n\,dx = \dfrac{1}{n + 1}$ :

$$\dfrac{1}{n + 1} \leq I_n \leq \dfrac{e}{n + 1}.$$

Les deux bornes tendent vers $0$ quand $n \to +\infty$. D'après le théorème des gendarmes :

Conclusion : $\lim\limits_{n \to +\infty} I_n = 0$.
