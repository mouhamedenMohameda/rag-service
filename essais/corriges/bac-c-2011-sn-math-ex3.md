**1. a)** *En $+\infty$.* On divise numérateur et dénominateur par $e^x > 0$ :

$$f(x) = \dfrac{1 - e^{-2x}}{1 + e^{-2x}}.$$

Quand $x \to +\infty$, $e^{-2x} \to 0$, donc $\lim\limits_{x \to +\infty} f(x) = 1$.

*En $-\infty$.* On divise par $e^{-x} > 0$ :

$$f(x) = \dfrac{e^{2x} - 1}{e^{2x} + 1}.$$

Quand $x \to -\infty$, $e^{2x} \to 0$, donc $\lim\limits_{x \to -\infty} f(x) = -1$.

Conclusion : les droites d'équations $y = 1$ (en $+\infty$) et $y = -1$ (en $-\infty$) sont **asymptotes horizontales** à $(C)$.

**b)** *Parité.* $\mathbb{R}$ est symétrique par rapport à $0$, et pour tout réel $x$ :

$$f(-x) = \dfrac{e^{-x} - e^{x}}{e^{-x} + e^{x}} = -\dfrac{e^x - e^{-x}}{e^x + e^{-x}} = -f(x).$$

Donc $f$ est impaire.

*Dérivée.* Avec $u = e^x - e^{-x}$, $u' = e^x + e^{-x}$, $v = e^x + e^{-x}$, $v' = e^x - e^{-x}$ :

$$f'(x) = \dfrac{(e^x + e^{-x})^2 - (e^x - e^{-x})^2}{(e^x + e^{-x})^2} = \dfrac{4}{(e^x + e^{-x})^2},$$

car $(A + B)^2 - (A - B)^2 = 4AB$ avec $AB = e^x e^{-x} = 1$. On remarque aussi que $f'(x) = 1 - f(x)^2$. Donc $f'(x) > 0$ et $f$ est strictement croissante ; $f(0) = 0$ et $f'(0) = 1$.

| $x$ | $-\infty$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $1$ | $+$ | |
| $f(x)$ | $-1$ | $\nearrow$ | $0$ | $\nearrow$ | $1$ |

**c)** On trace les asymptotes $y = 1$ et $y = -1$, puis la tangente en $O$ de pente $f'(0) = 1$ (la droite $y = x$). La courbe est symétrique par rapport à $O$ (fonction impaire), croissante, et reste strictement comprise entre les deux asymptotes.

**d)** Sur $[0 ; \ln 3]$, $f(x) \geq 0$, donc l'aire est $\mathcal{A} = \displaystyle\int_0^{\ln 3} f(x)\,dx$. On reconnaît $f = \dfrac{u'}{u}$ avec $u(x) = e^x + e^{-x} > 0$, dont une primitive est $\ln u$ :

$$\mathcal{A} = \Big[\ln\left(e^x + e^{-x}\right)\Big]_0^{\ln 3} = \ln\left(3 + \dfrac{1}{3}\right) - \ln 2 = \ln\dfrac{10}{3} - \ln 2 = \ln\dfrac{5}{3}.$$

Conclusion : $\mathcal{A} = \ln\dfrac{5}{3}$ unités d'aire, soit $\ln\dfrac{5}{3}$ cm² ($\approx 0{,}511$).

**2. a)** Par définition $U_1 = \displaystyle\int_0^{\ln 3} f(t)\,dt$, intégrale calculée en 1. d).

Conclusion : $U_1 = \ln\dfrac{5}{3}$.

**b)** *Valeur de $f(\ln 3)$.* Avec $e^{\ln 3} = 3$ et $e^{-\ln 3} = \dfrac{1}{3}$ :

$$f(\ln 3) = \dfrac{3 - \frac{1}{3}}{3 + \frac{1}{3}} = \dfrac{8/3}{10/3} = \dfrac{4}{5}.$$

*Encadrement.* $f$ est croissante sur $[0 ; \ln 3]$, avec $f(0) = 0$ : pour $t \in [0 ; \ln 3]$, $0 \leq f(t) \leq \dfrac{4}{5}$. La fonction $x \mapsto x^n$ étant croissante sur $[0 ; +\infty[$ :

$$0 \leq f(t)^n \leq \left(\dfrac{4}{5}\right)^n.$$

En intégrant sur $[0 ; \ln 3]$ (croissance de l'intégrale) :

$$0 \leq U_n \leq \left(\dfrac{4}{5}\right)^n\ln 3.$$

(Pour $n = 0$, $U_0 = \ln 3$ vérifie aussi l'encadrement.)

*Limite.* Comme $0 < \dfrac{4}{5} < 1$, $\left(\dfrac{4}{5}\right)^n \to 0$ ; par le **théorème des gendarmes** :

Conclusion : $\lim\limits_{n \to +\infty} U_n = 0$.

**c)** *Relation.* On a vu en 1. b) que $f' = 1 - f^2$, donc $1 - f'(x) = f(x)^2$.

*Relation de récurrence.* On écrit $f^{n+2} = f^n \times f^2 = f^n(1 - f')$ :

$$U_{n+2} = \int_0^{\ln 3} f^n(t)\big(1 - f'(t)\big)\,dt = U_n - \int_0^{\ln 3} f^n(t)f'(t)\,dt.$$

On reconnaît $f^n f' = \left(\dfrac{f^{n+1}}{n + 1}\right)'$ :

$$\int_0^{\ln 3} f^n f'\,dt = \Big[\dfrac{f^{n+1}}{n + 1}\Big]_0^{\ln 3} = \dfrac{1}{n + 1}\left(\dfrac{4}{5}\right)^{n+1} - 0.$$

Conclusion : $U_{n+2} - U_n = -\dfrac{1}{n + 1}\left(\dfrac{4}{5}\right)^{n+1}$.

**d)** *Termes pairs.* Pour $p \geq 1$, on applique 2. c) avec $n = 2p - 2$ :

$$U_{2p} - U_{2p-2} = -\dfrac{1}{2p - 1}\left(\dfrac{4}{5}\right)^{2p-1}.$$

En sommant de $p = 1$ à $n$, les termes se simplifient (somme télescopique) et il reste $U_{2n} - U_0$ :

$$U_{2n} = \ln 3 - \sum_{p=1}^{n}\dfrac{1}{2p - 1}\left(\dfrac{4}{5}\right)^{2p-1}.$$

*Termes impairs.* Avec $n = 2p - 1$ : $U_{2p+1} - U_{2p-1} = -\dfrac{1}{2p}\left(\dfrac{4}{5}\right)^{2p}$. En sommant de $p = 1$ à $n$, il reste $U_{2n+1} - U_1$ :

$$U_{2n+1} = \ln\dfrac{5}{3} - \sum_{p=1}^{n}\dfrac{1}{2p}\left(\dfrac{4}{5}\right)^{2p}.$$

**e)** On sépare dans $S_n$ les termes d'indice impair et ceux d'indice pair :

$$S_n = \sum_{p=1}^{n}\dfrac{1}{2p - 1}\left(\dfrac{4}{5}\right)^{2p-1} + \sum_{p=1}^{n}\dfrac{1}{2p}\left(\dfrac{4}{5}\right)^{2p}.$$

D'après 2. d), ces deux sommes valent $\ln 3 - U_{2n}$ et $\ln\dfrac{5}{3} - U_{2n+1}$ :

$$S_n = \left(\ln 3 - U_{2n}\right) + \left(\ln\dfrac{5}{3} - U_{2n+1}\right).$$

D'après 2. b), $U_{2n} \to 0$ et $U_{2n+1} \to 0$.

Conclusion : $\lim\limits_{n \to +\infty} S_n = \ln 3 + \ln\dfrac{5}{3} = \ln 5$.
