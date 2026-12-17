| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | C | B | A | A | B | C |

**1)** Pour montrer qu'une suite n'est ni arithmétique ni géométrique, un contre-exemple suffit : on calcule les premiers termes et on compare les différences, puis les quotients.
$$u_0 = 1 + 0 - 1, \qquad u_1 = 3 + 1 - 1, \qquad u_2 = 9 + 2 - 1$$

Conclusion : $u_0 = 0$, $u_1 = 3$, $u_2 = 10$ : $u_1 - u_0 = 3 \neq u_2 - u_1 = 7$ (pas arithmétique) et $u_0 = 0$ alors que $u_1 \neq 0$ (pas géométrique). **Réponse C.**

**2)** On cherche la limite : $3^n$ est une suite géométrique de raison $3 > 1$, et $n - 1 \to +\infty$.

Conclusion : $\lim\limits_{n \to +\infty} 3^n = +\infty$ (car $3 > 1$), donc $\lim\limits_{n \to +\infty} u_n = +\infty$ : la suite est **divergente** (et non bornée). **Réponse B.**

**3)** On sépare la somme en une somme géométrique ($n + 1$ termes, raison $3$) et une somme arithmétique, puis on met $(n + 1)$ en facteur.
$$\dfrac{n(n + 1)}{2} - (n + 1) = \dfrac{(n + 1)(n - 2)}{2}$$

Conclusion : $S_n = \sum\limits_{k=0}^{n} 3^k + \sum\limits_{k=0}^{n} (k - 1) = \dfrac{3^{n+1} - 1}{3 - 1} + \dfrac{n(n + 1)}{2} - (n + 1)$.

Or $\dfrac{n(n + 1)}{2} - (n + 1) = \dfrac{(n + 1)(n - 2)}{2}$, donc $S_n = \dfrac{3^{n+1} - 1}{2} + \dfrac{(n + 1)(n - 2)}{2}$. **Réponse A.**

**4)** On écrit $u_{n+1}$ en remplaçant $n$ par $n + 1$, on soustrait $u_n$, puis on utilise $3^{n+1} = 3 \times 3^n$.

Conclusion : $v_n = 3^{n+1} + (n + 1) - 1 - 3^n - n + 1 = 3 \times 3^n - 3^n + 1 = 2 \times 3^n + 1$. **Réponse A.**

**5)** On isole $3^n$ dans l'inégalité, puis on compare avec les puissances successives de $3$ (la suite $3^n$ est croissante).
$$3^6 = 729, \qquad 3^7 = 3 \times 729 = 2187$$

Conclusion : $v_n \ge 2019 \iff 2 \times 3^n \ge 2018 \iff 3^n \ge 1009$. Or $3^6 = 729 < 1009$ et $3^7 = 2187 \ge 1009$ : le plus petit entier est $n = 7$. **Réponse B.**

**6)** On simplifie d'abord ce qui est dans le logarithme grâce à la question 4, puis on applique $\ln(3^n) = n\ln 3$ et la somme des premiers entiers.

Conclusion : $\dfrac{-1 + v_n}{2} = \dfrac{2 \times 3^n}{2} = 3^n$, donc $w_n = \ln 3^n = n\ln 3$. Alors $T_n = \ln 3\,(0 + 1 + \dots + n) = \dfrac{n(n + 1)}{2}\ln 3 = \dfrac{n^2 + n}{2}\ln 3$. **Réponse C.**
