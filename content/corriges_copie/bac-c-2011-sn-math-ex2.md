**1. a)** *Continuité à droite en $0$.* Pour $x > 0$, $f(x) = x - x\ln x$. On utilise la limite de référence $\lim\limits_{x \to 0^+} x\ln x = 0$ :

$$\lim\limits_{x \to 0^+} f(x) = 0 - 0 = 0 = f(0).$$

Donc $f$ est continue à droite de $0$.

*Dérivabilité à droite en $0$.* On étudie le taux d'accroissement :

$$\dfrac{f(x) - f(0)}{x - 0} = \dfrac{x(1 - \ln x)}{x} = 1 - \ln x.$$

Quand $x \to 0^+$, $\ln x \to -\infty$, donc ce taux tend vers $+\infty$.

Conclusion : $f$ est continue mais **non dérivable** à droite en $0$ ; la courbe $(C)$ admet à l'origine une **demi-tangente verticale**.

**b)** $f$ est dérivable sur $]0 ; +\infty[$ et, avec la dérivée d'un produit :

$$f'(x) = 1 \times (1 - \ln x) + x \times \left(-\dfrac{1}{x}\right) = 1 - \ln x - 1 = -\ln x.$$

*Signe.* $-\ln x > 0$ pour $0 < x < 1$, $-\ln x < 0$ pour $x > 1$.

*Valeurs et limite.* $f(1) = 1$, $f(e) = e(1 - 1) = 0$, et quand $x \to +\infty$, $x \to +\infty$ et $1 - \ln x \to -\infty$, donc $\lim\limits_{x \to +\infty} f(x) = -\infty$.

| $x$ | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | |
| $f(x)$ | $0$ | $\nearrow$ | $1$ | $\searrow$ | $-\infty$ |

Conclusion : $f$ est croissante sur $]0 ; 1]$, décroissante sur $[1 ; +\infty[$, de maximum $f(1) = 1$.

**c)** Pour $x > 0$ :

$$\dfrac{f(x)}{x} = 1 - \ln x \xrightarrow[x \to +\infty]{} -\infty.$$

Conclusion : $\lim\limits_{x \to +\infty} \dfrac{f(x)}{x} = -\infty$ ; $(C)$ admet en $+\infty$ une **branche parabolique de direction $(Oy)$**.

*Tracé.* La courbe part de $O$ avec une demi-tangente verticale, monte jusqu'au point $(1 ; 1)$ où la tangente est horizontale, coupe l'axe des abscisses en $(e ; 0)$, puis descend vers $-\infty$.

**2. a)** Pour $n \geq 2$ et $x > 0$, le taux d'accroissement en $0$ est

$$\dfrac{f_n(x) - f_n(0)}{x} = x^{n-1}(1 - \ln x) = x^{n-1} - x^{n-1}\ln x.$$

Comme $n - 1 \geq 1$ : $x^{n-1} \to 0$ et, par croissance comparée, $x^{n-1}\ln x \to 0$ quand $x \to 0^+$. Le taux tend donc vers $0$.

Conclusion : $f_n$ est dérivable à droite en $0$ avec $f_n'(0) = 0$ ; $(C_n)$ admet à l'origine une **tangente horizontale**.

**b)** Pour $x > 0$, avec la dérivée d'un produit :

$$f_n'(x) = nx^{n-1}(1 - \ln x) + x^n \times \left(-\dfrac{1}{x}\right) = x^{n-1}\left(n - 1 - n\ln x\right).$$

*Signe.* $x^{n-1} > 0$, donc $f_n'(x)$ a le signe de $n - 1 - n\ln x$, qui s'annule pour $\ln x = \dfrac{n - 1}{n}$, soit $x_n = e^{(n-1)/n}$ ; il est positif avant $x_n$ et négatif après.

*Maximum.* Avec $\ln x_n = \dfrac{n - 1}{n}$ et $x_n^n = e^{n-1}$ :

$$f_n(x_n) = e^{n-1}\left(1 - \dfrac{n - 1}{n}\right) = \dfrac{e^{n-1}}{n}.$$

*Limite.* $x^n \to +\infty$ et $1 - \ln x \to -\infty$, donc $\lim\limits_{x \to +\infty} f_n(x) = -\infty$.

| $x$ | $0$ | | $e^{(n-1)/n}$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f_n'(x)$ | | $+$ | $0$ | $-$ | |
| $f_n(x)$ | $0$ | $\nearrow$ | $\dfrac{e^{n-1}}{n}$ | $\searrow$ | $-\infty$ |

**3. a)** On cherche des points dont les coordonnées ne dépendent pas de $n$ :

- $f_n(0) = 0$ par définition : point $O(0 ; 0)$ ;
- $f_n(1) = 1^n(1 - \ln 1) = 1$ : point $A(1 ; 1)$ ;
- $f_n(e) = e^n(1 - 1) = 0$ : point $B(e ; 0)$.

Conclusion : toutes les courbes $(C_n)$ passent par **$O(0 ; 0)$, $A(1 ; 1)$ et $B(e ; 0)$**.

**b)** On étudie le signe de la différence : pour $x > 0$,

$$f_{n+1}(x) - f_n(x) = x^{n+1}(1 - \ln x) - x^n(1 - \ln x) = x^n(1 - \ln x)(x - 1).$$

Le facteur $x^n$ est positif ; on fait un tableau de signes des deux autres :

- sur $]0 ; 1[$ : $1 - \ln x > 0$ et $x - 1 < 0$, la différence est négative ;
- sur $]1 ; e[$ : $1 - \ln x > 0$ et $x - 1 > 0$, la différence est positive ;
- sur $]e ; +\infty[$ : $1 - \ln x < 0$ et $x - 1 > 0$, la différence est négative.

Conclusion : $(C_{n+1})$ est **en dessous** de $(C_n)$ sur $]0 ; 1[$ et sur $]e ; +\infty[$, et **au-dessus** sur $]1 ; e[$ ; les courbes se coupent en $O$, $A$ et $B$.

**4. a)** Sur $\left[\dfrac{1}{e} ; 1\right]$, $\ln x \leq 0$, donc $1 - \ln x > 0$ et $f_n(x) \geq 0$.

Conclusion : $U_n$ est l'**aire** (en unités d'aire) du domaine limité par $(C_n)$, l'axe des abscisses et les droites d'équations $x = \dfrac{1}{e}$ et $x = 1$.

**b)** *Positivité.* $f_n \geq 0$ sur $\left[\dfrac{1}{e} ; 1\right]$ et $\dfrac{1}{e} < 1$, donc par positivité de l'intégrale $U_n \geq 0$.

*Décroissance.* D'après 3. b), $f_{n+1}(x) \leq f_n(x)$ sur $]0 ; 1[$, donc sur $\left[\dfrac{1}{e} ; 1\right]$. Par croissance de l'intégrale, $U_{n+1} \leq U_n$.

Conclusion : $(U_n)$ est positive et décroissante.

**c)** On écrit $U_n = \displaystyle\int_{1/e}^1 x^n\,dx - \int_{1/e}^1 x^n\ln x\,dx$.

*Première intégrale.*

$$\int_{1/e}^1 x^n\,dx = \left[\dfrac{x^{n+1}}{n + 1}\right]_{1/e}^1 = \dfrac{1 - e^{-(n+1)}}{n + 1}.$$

*Deuxième intégrale.* Par parties, avec $u = \ln x$, $u' = \dfrac{1}{x}$, $v' = x^n$, $v = \dfrac{x^{n+1}}{n + 1}$ :

$$\int_{1/e}^1 x^n\ln x\,dx = \Big[\dfrac{x^{n+1}\ln x}{n + 1}\Big]_{1/e}^1 - \dfrac{1}{n + 1}\int_{1/e}^1 x^n\,dx = \dfrac{e^{-(n+1)}}{n + 1} - \dfrac{1 - e^{-(n+1)}}{(n + 1)^2},$$

car en $\dfrac{1}{e}$, $x^{n+1}\ln x = -e^{-(n+1)}$.

*Résultat.* En soustrayant :

$$U_n = \dfrac{1 - e^{-(n+1)}}{n + 1} - \dfrac{e^{-(n+1)}}{n + 1} + \dfrac{1 - e^{-(n+1)}}{(n + 1)^2} = \dfrac{1 - 2e^{-(n+1)}}{n + 1} + \dfrac{1 - e^{-(n+1)}}{(n + 1)^2}.$$

*Limite.* Quand $n \to +\infty$, $e^{-(n+1)} \to 0$, $\dfrac{1}{n + 1} \to 0$ et $\dfrac{1}{(n + 1)^2} \to 0$.

Conclusion : $U_n = \dfrac{1 - 2e^{-(n+1)}}{n + 1} + \dfrac{1 - e^{-(n+1)}}{(n + 1)^2}$ et $\lim\limits_{n \to +\infty} U_n = 0$.
