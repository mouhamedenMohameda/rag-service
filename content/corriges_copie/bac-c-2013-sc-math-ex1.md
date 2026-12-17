**1. a)** $f_0$ est un polynôme, donc dérivable sur $\mathbb{R}$, et

$$f_0'(x) = 3x^2 + 4.$$

Comme $3x^2 \geq 0$, on a $f_0'(x) \geq 4 > 0$ : $f_0$ est strictement croissante sur $\mathbb{R}$.

*Limites.* Un polynôme a la limite de son terme de plus haut degré $x^3$ : $\lim\limits_{x \to -\infty} f_0(x) = -\infty$ et $\lim\limits_{x \to +\infty} f_0(x) = +\infty$.

| $x$ | $-\infty$ | | $+\infty$ |
|---|---|---|---|
| $f_0'(x)$ | | $+$ | |
| $f_0(x)$ | $-\infty$ | $\nearrow$ | $+\infty$ |

**b)** $f_0$ est continue et strictement croissante sur $\mathbb{R}$, de $-\infty$ à $+\infty$. D'après le **théorème de la bijection**, elle réalise une bijection de $\mathbb{R}$ sur $\mathbb{R}$ : le réel $0$ a un unique antécédent $U_0$.

*Encadrement* :

$$f_0(-1) = -1 - 4 + 1 = -4 < 0, \qquad f_0(0) = 1 > 0.$$

Comme $f_0$ est strictement croissante et $f_0(-1) < f_0(U_0) = 0 < f_0(0)$, on a $-1 < U_0 < 0$.

Conclusion : $f_0(x) = 0$ a une unique solution $U_0$, et $U_0 \in ]-1 ; 0[$.

**c)** $C_0$ est la courbe d'une fonction strictement croissante ; elle passe par le point $(0 ; 1)$ (où la tangente a pour pente $f_0'(0) = 4$) et coupe l'axe des abscisses en $U_0 \in ]-1 ; 0[$ ($U_0 \approx -0{,}246$).

**2. a)** On écrit $f_n(x) = x^3 + 4x + 1 + 2nx = f_0(x) + 2nx$. Un point commun à toutes les courbes doit vérifier $f_n(x) = f_0(x)$ pour tout $n$, c'est-à-dire $2nx = 0$ pour tout $n$, d'où $x = 0$. Réciproquement, $f_n(0) = 1$ pour tout $n$.

Conclusion : toutes les courbes $C_n$ passent par le point fixe **$A(0 ; 1)$**.

**b)** On étudie le signe de la différence :

$$f_{n+1}(x) - f_n(x) = 2(n + 3)x - 2(n + 2)x = 2x.$$

- pour $x > 0$ : $2x > 0$, donc $C_{n+1}$ est au-dessus de $C_n$ ;
- pour $x < 0$ : $2x < 0$, donc $C_{n+1}$ est en dessous de $C_n$ ;
- pour $x = 0$ : les courbes se coupent en $A$.

Conclusion : $C_{n+1}$ est au-dessus de $C_n$ sur $]0 ; +\infty[$, en dessous sur $]-\infty ; 0[$ ; leur seul point commun est $A$.

**3. a)** *Unicité.* $f_n'(x) = 3x^2 + 2(n + 2) > 0$, donc $f_n$ est strictement croissante et continue sur $\mathbb{R}$, de limites $-\infty$ en $-\infty$ et $+\infty$ en $+\infty$. D'après le théorème de la bijection, $f_n(x) = 0$ a une unique solution $U_n$.

*Encadrement* :

$$f_n(-1) = -1 - 2(n + 2) + 1 = -2(n + 2) < 0, \qquad f_n(0) = 1 > 0.$$

Conclusion : pour tout $n$, $f_n(x) = 0$ a une unique solution $U_n$, et $U_n \in ]-1 ; 0[$.

**b)** *Croissance.* On évalue $f_{n+1}$ en $U_n$, en utilisant $f_n(U_n) = 0$ et la relation de 2. b) :

$$f_{n+1}(U_n) = f_n(U_n) + 2U_n = 2U_n < 0 = f_{n+1}(U_{n+1}),$$

car $U_n < 0$. La fonction $f_{n+1}$ étant strictement croissante, $f_{n+1}(U_n) < f_{n+1}(U_{n+1})$ entraîne $U_n < U_{n+1}$.

*Convergence.* $(U_n)$ est croissante et majorée par $0$ (question 3. a) ; d'après le **théorème de la limite monotone**, elle converge.

Conclusion : **$(U_n)$ est croissante** et convergente.
