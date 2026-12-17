| Question n° | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | A | B | B | A | B | C |

**1)** On traduit la phrase en opération sur les événements : « les deux » correspond à l'intersection.

Conclusion : « Les deux lampes sont défaillantes » $= F \cap G$ : $p(F \cap G) = 0{,}1$. **Réponse A.**

**2)** « Au moins une » correspond à la réunion ; on utilise la formule $p(F \cup G) = p(F) + p(G) - p(F \cap G)$.

Conclusion : « Au moins une est défaillante » $= F \cup G$ : $p(F \cup G) = p(F) + p(G) - p(F \cap G) = 0{,}2 + 0{,}3 - 0{,}1 = 0{,}4$. **Réponse B.**

**3)** « Les deux fonctionnent » signifie « aucune n'est défaillante » : c'est le contraire de « au moins une est défaillante ».

Conclusion : « Les deux fonctionnent » est l'événement contraire de $F \cup G$ : $1 - 0{,}4 = 0{,}6$. **Réponse B.**

**4)** « Exactement une » : au moins une, mais pas les deux. On retire donc l'intersection de la réunion.

Conclusion : « Exactement une est défaillante » $= (F \cup G)$ privé de $(F \cap G)$ : $0{,}4 - 0{,}1 = 0{,}3$. **Réponse A.**

**5)** C'est une probabilité conditionnelle : $p_G(\overline{F}) = \dfrac{p(\overline{F} \cap G)}{p(G)}$, avec $p(\overline{F} \cap G) = p(G) - p(F \cap G)$.

Conclusion : $p_G(\overline{F}) = \dfrac{p(\overline{F} \cap G)}{p(G)} = \dfrac{p(G) - p(F \cap G)}{p(G)} = \dfrac{0{,}3 - 0{,}1}{0{,}3} = \dfrac{2}{3}$. **Réponse B.**

**6)** On donne la loi de $X$ à partir des questions 1, 3 et 4, puis on calcule $E(X) = \sum x_i\,p(X = x_i)$. Vérification : $0{,}6 + 0{,}3 + 0{,}1 = 1$.

$X \in \{0;1;2\}$ avec $p(X = 0) = 0{,}6$, $p(X = 1) = 0{,}3$ et $p(X = 2) = 0{,}1$ :
$$E(X) = 0 \times 0{,}6 + 1 \times 0{,}3 + 2 \times 0{,}1 = 0{,}5.$$

Conclusion : $E(X) = 0{,}5$ (on retrouve aussi $p(F) + p(G) = 0{,}5$). **Réponse C.**

*Attention :* le corrigé officiel donne B à la question 4 et A à la question 5. Les calculs ci-dessus montrent que les bonnes réponses sont **A** ($0{,}3$) et **B** ($\dfrac{2}{3}$).
