| Question n° | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | A | B | A | A | B | C |

**1)** Pour reconnaître une suite géométrique, on exprime $V_{n+1}$ en fonction de $V_n$ en utilisant la relation de récurrence de $(U_n)$, et on cherche un facteur constant.

$V_{n+1} = U_{n+1} - 1 = 3U_n - 2 - 1 = 3U_n - 3 = 3(U_n - 1) = 3V_n$.

Conclusion : $(V_n)$ est **géométrique** de raison $3$, avec $V_0 = U_0 - 1 = 1$, donc $V_n = 3^n$. **Réponse A.**

**2)** On utilise $\ln(a^n) = n\ln a$ ; une suite arithmétique a une différence $T_{n+1} - T_n$ constante.

$T_n = \ln(3^n) = n\ln 3$ : $T_{n+1} - T_n = (n + 1)\ln 3 - n\ln 3 = \ln 3$.

Conclusion : $(T_n)$ est une suite **arithmétique** de raison $\ln 3$. **Réponse B.**

**3)** On exprime $W_n$ à l'aide de la formule explicite de $U_n$ (question 4), puis on compare $W_{n+1}$ et $W_n$.

$U_n = 1 + 3^n$, donc $W_n = U_{n+1} - U_n = 3^{n+1} - 3^n = 3^n(3 - 1) = 2 \times 3^n$, et $W_{n+1} = 3W_n > W_n$.

Conclusion : $(W_n)$ est une suite **croissante**. **Réponse A.**

**4)** On revient à $U_n$ par $U_n = V_n + 1$ ; vérification : $U_0 = 1 + 1 = 2$.

Conclusion : $U_n = V_n + 1 = 1 + 3^n$. **Réponse A.**

**5)** On sépare la somme en une somme de $n + 1$ termes égaux à $1$ et une somme géométrique : $\displaystyle\sum_{k=0}^{n} 3^k = \dfrac{3^{n+1} - 1}{3 - 1}$.
$$S_n = \sum_{k=0}^{n}(1 + 3^k) = (n + 1) + \dfrac{3^{n+1} - 1}{2} = n + \dfrac{1}{2} + \dfrac{3^{n+1}}{2}.$$

Conclusion : $S_n = n + \dfrac{1}{2} + \dfrac{3^{n+1}}{2}$ (vérification : $S_0 = U_0 = 2$). **Réponse B.**

**6)** Une suite géométrique $q^n$ avec $q > 1$ tend vers $+\infty$.

Conclusion : $3 > 1$, donc $\lim\limits_{n \to +\infty} 3^n = +\infty$ et $\lim\limits_{n \to +\infty} U_n = +\infty$. **Réponse C.**
