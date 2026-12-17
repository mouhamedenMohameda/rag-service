| Question | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Réponse | A | B | A | C | A |

Les tirages sont simultanés : ce sont des combinaisons de 2 boules parmi 6, toutes équiprobables.

**1)** Un tirage simultané ne tient pas compte de l'ordre : on compte les combinaisons de 2 éléments parmi 6, $C_n^p = \dfrac{n!}{p!(n - p)!}$.

$$C_6^2 = \dfrac{6 \times 5}{2} = 15.$$

Conclusion : $C_6^2 = 15$ tirages possibles. **Réponse A.**

**2)** En situation d'équiprobabilité, $p(A) = \dfrac{\text{nombre de cas favorables}}{\text{nombre de cas possibles}}$. « Aucune noire » signifie 2 blanches parmi les 4.

$$C_4^2 = \dfrac{4 \times 3}{2} = 6.$$

Conclusion : $p(A_0) = \dfrac{C_4^2}{C_6^2} = \dfrac{6}{15}$. **Réponse B.**

**3)** « Une seule noire » signifie 1 noire parmi 2 et 1 blanche parmi 4 : on multiplie les deux nombres de choix.

$$C_4^1 \times C_2^1 = 4 \times 2 = 8.$$

Conclusion : $p(A_1) = \dfrac{C_4^1 \times C_2^1}{15} = \dfrac{8}{15}$. **Réponse A.**

**4)** « Deux noires » signifie les 2 noires parmi les 2, soit $C_2^2 = 1$ cas. On peut vérifier que les trois probabilités ont pour somme $1$ : $\dfrac{6 + 8 + 1}{15} = 1$.

Conclusion : $p(A_2) = \dfrac{C_2^2}{15} = \dfrac{1}{15}$. **Réponse C.**

**5)** L'espérance est la somme des valeurs prises par $X$ pondérées par leurs probabilités : $E(X) = \sum x_i\,p(X = x_i)$, avec $p(X = k) = p(A_k)$.

Conclusion : $E(X) = 0 \times \dfrac{6}{15} + 1 \times \dfrac{8}{15} + 2 \times \dfrac{1}{15} = \dfrac{10}{15} = \dfrac{2}{3}$. **Réponse A.**
