**1.** $f$ est dérivable sur $]0 ; +\infty[$ et

$$f'(x) = 1 - \dfrac{1}{x} = \dfrac{x - 1}{x}.$$

*Signe.* Pour $x > 0$, $f'(x)$ a le signe de $x - 1$ : négatif sur $]0 ; 1[$, nul en $1$, positif sur $]1 ; +\infty[$.

*Limites.* En $0^+$ : $x \to 0$ et $-\ln x \to +\infty$, donc $\lim\limits_{x \to 0^+} f(x) = +\infty$. En $+\infty$ : on factorise, $f(x) = x\left(1 - \dfrac{\ln x}{x}\right)$, avec $\dfrac{\ln x}{x} \to 0$ (croissance comparée), donc $\lim\limits_{x \to +\infty} f(x) = +\infty$. Enfin $f(1) = 1 - 0 = 1$.

| $x$ | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $+\infty$ | $\searrow$ | $1$ | $\nearrow$ | $+\infty$ |

**2. a)** On intègre par parties (pour $\lambda > 0$), avec $u = \ln x$, $u' = \dfrac{1}{x}$, $v' = 1$, $v = x$ :

$$\int_\lambda^1 \ln x\,dx = \Big[x\ln x\Big]_\lambda^1 - \int_\lambda^1 x \times \dfrac{1}{x}\,dx = \Big[x\ln x - x\Big]_\lambda^1.$$

Conclusion : $\displaystyle\int_\lambda^1 \ln x\,dx = (0 - 1) - (\lambda\ln\lambda - \lambda) = -1 - \lambda\ln\lambda + \lambda$.

**b)** *Calcul de $I(\lambda)$.* Par linéarité :

$$I(\lambda) = \int_\lambda^1 x\,dx - \int_\lambda^1 \ln x\,dx = \Big[\dfrac{x^2}{2}\Big]_\lambda^1 + 1 + \lambda\ln\lambda - \lambda = \dfrac{1 - \lambda^2}{2} + 1 + \lambda\ln\lambda - \lambda.$$

*Limite.* Quand $\lambda \to 0^+$ : $\lambda^2 \to 0$, $\lambda \to 0$, et $\lambda\ln\lambda \to 0$ (limite de référence).

Conclusion : $I(\lambda) = \dfrac{1 - \lambda^2}{2} + 1 + \lambda\ln\lambda - \lambda$ et $\lim\limits_{\lambda \to 0^+} I(\lambda) = \dfrac{1}{2} + 1 = \dfrac{3}{2}$.

**3. a)** Pour $1 \leq k \leq n - 1$, l'intervalle $\left[\dfrac{k}{n} ; \dfrac{k+1}{n}\right]$ est inclus dans $]0 ; 1]$, où $f$ est décroissante (question 1). Donc, pour $t$ dans cet intervalle :

$$f\left(\dfrac{k+1}{n}\right) \leq f(t) \leq f\left(\dfrac{k}{n}\right).$$

On intègre sur cet intervalle, de longueur $\dfrac{1}{n}$ (croissance de l'intégrale ; l'intégrale d'une constante $C$ vaut $\dfrac{C}{n}$).

Conclusion : $\dfrac{1}{n}f\left(\dfrac{k+1}{n}\right) \leq \displaystyle\int_{k/n}^{(k+1)/n} f(t)\,dt \leq \dfrac{1}{n}f\left(\dfrac{k}{n}\right)$.

**b)** On additionne ces inégalités pour $k = 1, \ldots, n - 1$. Par la relation de Chasles, les intégrales s'enchaînent en $\displaystyle\int_{1/n}^{1} f(t)\,dt = I\left(\dfrac{1}{n}\right)$ :

$$\sum_{k=1}^{n-1}\dfrac{1}{n}f\left(\dfrac{k+1}{n}\right) \leq I\left(\dfrac{1}{n}\right) \leq \sum_{k=1}^{n-1}\dfrac{1}{n}f\left(\dfrac{k}{n}\right).$$

*Membre de gauche* : en posant $j = k + 1$, c'est $\dfrac{1}{n}\displaystyle\sum_{j=2}^{n} f\left(\dfrac{j}{n}\right) = S_n - \dfrac{1}{n}f\left(\dfrac{1}{n}\right)$.

*Membre de droite* : c'est $S_n - \dfrac{1}{n}f(1) = S_n - \dfrac{1}{n} \leq S_n$.

Donc $S_n - \dfrac{1}{n}f\left(\dfrac{1}{n}\right) \leq I\left(\dfrac{1}{n}\right) \leq S_n$. En réarrangeant l'inégalité de gauche :

Conclusion : $I\left(\dfrac{1}{n}\right) \leq S_n \leq I\left(\dfrac{1}{n}\right) + \dfrac{1}{n}f\left(\dfrac{1}{n}\right)$.

**c)** *Terme correctif.* Avec $\ln\dfrac{1}{n} = -\ln n$ :

$$\dfrac{1}{n}f\left(\dfrac{1}{n}\right) = \dfrac{1}{n}\left(\dfrac{1}{n} + \ln n\right) = \dfrac{1}{n^2} + \dfrac{\ln n}{n} \xrightarrow[n \to +\infty]{} 0,$$

car $\dfrac{\ln n}{n} \to 0$ (croissance comparée).

*Encadrement.* D'après 2. b), $I\left(\dfrac{1}{n}\right) \to \dfrac{3}{2}$ (car $\dfrac{1}{n} \to 0^+$). Les deux bornes de 3. b) tendent vers $\dfrac{3}{2}$ ; d'après le **théorème des gendarmes** :

Conclusion : $\lim\limits_{n \to +\infty} S_n = \dfrac{3}{2}$.

**4. a)** *Somme de logarithmes.* Le logarithme transforme un produit en somme :

$$\sum_{k=1}^{n}\ln\dfrac{k}{n} = \ln\prod_{k=1}^{n}\dfrac{k}{n} = \ln\dfrac{1 \times 2 \times \cdots \times n}{n^n} = \ln\dfrac{n!}{n^n}.$$

*Somme des entiers.* $\displaystyle\sum_{k=1}^{n} k$ est la somme des termes d'une suite arithmétique de premier terme $1$, de dernier terme $n$, avec $n$ termes : elle vaut $n \times \dfrac{1 + n}{2}$.

Conclusion : $\displaystyle\sum_{k=1}^{n}\ln\dfrac{k}{n} = \ln\dfrac{n!}{n^n}$ et $\displaystyle\sum_{k=1}^{n} k = \dfrac{n(n+1)}{2}$.

**b)** On remplace $f\left(\dfrac{k}{n}\right) = \dfrac{k}{n} - \ln\dfrac{k}{n}$ et on utilise 4. a) :

$$S_n = \dfrac{1}{n}\sum_{k=1}^{n}\left(\dfrac{k}{n} - \ln\dfrac{k}{n}\right) = \dfrac{1}{n^2} \cdot \dfrac{n(n+1)}{2} - \dfrac{1}{n}\ln\dfrac{n!}{n^n}.$$

D'autre part, $U_n = \dfrac{(n!)^{1/n}}{n} = \left(\dfrac{n!}{n^n}\right)^{1/n}$, donc $\ln U_n = \dfrac{1}{n}\ln\dfrac{n!}{n^n}$.

Conclusion : $S_n = \dfrac{n^2 + n}{2n^2} - \ln U_n$.

**c)** D'après 4. b), $\ln U_n = \dfrac{n^2 + n}{2n^2} - S_n$. Quand $n \to +\infty$, $\dfrac{n^2 + n}{2n^2} = \dfrac{1}{2} + \dfrac{1}{2n} \to \dfrac{1}{2}$ et $S_n \to \dfrac{3}{2}$ (3. c). Donc $\ln U_n \to \dfrac{1}{2} - \dfrac{3}{2} = -1$.

Par continuité de la fonction exponentielle, $U_n = e^{\ln U_n} \to e^{-1}$.

Conclusion : $\lim\limits_{n \to +\infty} U_n = e^{-1} = \dfrac{1}{e}$.
