| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | A | C | A | B | A | C |

On a $u_0 = 2$ et $u_{n+1} = 3u_n + 4^n$ : $u_1 = 3 \times 2 + 1 = 7$, $u_2 = 3 \times 7 + 4 = 25$.

**1)** On applique la définition $v_n = 4u_n - u_{n+1}$ avec $n = 1$, en utilisant les termes $u_1$ et $u_2$ calculés ci-dessus.
$$4u_1 = 4 \times 7 = 28$$

Conclusion : $v_1 = 4u_1 - u_2 = 28 - 25 = 3$. **Réponse A.**

**2)** On remplace $u_{n+1}$ par son expression $3u_n + 4^n$ dans la définition de $v_n$, puis on réduit.
$$v_n = 4u_n - (3u_n + 4^n)$$

Conclusion : $v_n = 4u_n - u_{n+1} = 4u_n - 3u_n - 4^n = u_n - 4^n$. **Réponse C.**

**3)** On exprime $v_{n+1}$ à l'aide du 2), puis on remplace $u_{n+1}$ par $3u_n + 4^n$ et on factorise par $3$ pour faire apparaître $v_n$. Une suite géométrique de raison $q$ et de premier terme $v_0$ a pour terme général $v_n = v_0 \times q^n$.
$$4^{n+1} = 4 \times 4^n, \qquad 4^n - 4 \times 4^n = -3 \times 4^n, \qquad v_0 = u_0 - 4^0 = 2 - 1$$

Conclusion : $v_{n+1} = u_{n+1} - 4^{n+1} = 3u_n + 4^n - 4 \times 4^n = 3u_n - 3 \times 4^n = 3(u_n - 4^n) = 3v_n$. $(v_n)$ est géométrique de raison $3$ et $v_0 = u_0 - 1 = 1$, donc $v_n = 3^n$. **Réponse A.**

**4)** D'après le 2), $u_n = v_n + 4^n$ ; on remplace $v_n$ par son expression du 3). On peut vérifier avec $u_1 = 7$.
$$3^1 + 4^1 = 7 = u_1$$

Conclusion : $u_n = v_n + 4^n = 3^n + 4^n$. **Réponse B.**

**5)** On étudie le signe de $u_{n+1} - u_n$, en écrivant $3^{n+1} = 3 \times 3^n$ et $4^{n+1} = 4 \times 4^n$.
$$3 \times 3^n - 3^n = 2 \times 3^n, \qquad 4 \times 4^n - 4^n = 3 \times 4^n$$

Conclusion : $u_{n+1} - u_n = 3^{n+1} + 4^{n+1} - 3^n - 4^n = 2 \times 3^n + 3 \times 4^n > 0$ : la suite est **croissante**. **Réponse A.**

**6)** On sépare la somme en deux sommes géométriques de premier terme $1$, avec la formule $\sum\limits_{k=0}^{n} q^k = \dfrac{q^{n+1} - 1}{q - 1}$, puis on réduit au même dénominateur $6$.
$$3(3^{n+1} - 1) + 2(4^{n+1} - 1) = 3^{n+2} - 3 + 2 \times 4^{n+1} - 2$$

Conclusion : $S_n = \sum\limits_{k=0}^{n} 3^k + \sum\limits_{k=0}^{n} 4^k = \dfrac{3^{n+1} - 1}{2} + \dfrac{4^{n+1} - 1}{3} = \dfrac{3(3^{n+1} - 1) + 2(4^{n+1} - 1)}{6} = \dfrac{2 \times 4^{n+1} + 3^{n+2} - 5}{6}$. **Réponse C.**
