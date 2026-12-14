| Question n° | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | A | B | B | C | A | C |

Les 8 questions sont indépendantes et, à chacune, la probabilité de bien répondre au hasard est $\dfrac{1}{4}$. $X$ suit donc la **loi binomiale** de paramètres $n = 8$ et $p = \dfrac{1}{4}$.

**1)** $X$ compte les bonnes réponses parmi 8 : il peut valoir de $0$ (aucune bonne) à $8$ (toutes bonnes).

Conclusion : $X(\Omega) = \{0,1,\dots,8\}$. **Réponse A.**

**2)** Pour une loi binomiale, $p(X = k) = C_n^k\,p^k(1 - p)^{n-k}$. « Toutes les réponses correctes » correspond à $k = 8$, avec $C_8^8 = 1$.

$$p(X = 8) = 1 \times \left(\dfrac{1}{4}\right)^8 \times \left(\dfrac{3}{4}\right)^0.$$

Conclusion : $p(A) = p(X = 8) = \left(\dfrac{1}{4}\right)^8$. **Réponse B.**

**3)** « Aucune réponse correcte » correspond à $k = 0$ : chacune des 8 réponses est fausse, avec la probabilité $\dfrac{3}{4}$.

Conclusion : $p(B) = p(X = 0) = \left(\dfrac{3}{4}\right)^8$. **Réponse B.**

**4)** « Au moins une » est le contraire de « aucune » : on utilise $p(\overline{B}) = 1 - p(B)$.

Conclusion : $C$ est l'événement contraire de $B$ : $p(C) = 1 - \left(\dfrac{3}{4}\right)^8$. **Réponse C.**

**5)** « Exactement deux » correspond à $k = 2$ : on choisit les 2 questions réussies parmi 8 ($C_8^2$ façons), les 6 autres sont ratées.

Conclusion : $p(D) = p(X = 2) = C_8^2\left(\dfrac{1}{4}\right)^2\left(\dfrac{3}{4}\right)^6$. **Réponse A.**

**6)** Le nombre de réponses correctes que l'on peut espérer est l'espérance ; pour une loi binomiale, $E(X) = np$.

Conclusion : $E(X) = np = 8 \times \dfrac{1}{4} = 2$. **Réponse C.**
