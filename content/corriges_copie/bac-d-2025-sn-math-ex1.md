| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | A | C | B | A | B | A |

Il y a $120$ fleurs : $25\,\%$ de $120$ donne $30$ fleurs parfumées, dont $40\,\%$, soit $12$, sont rouges ; $55\,\%$ de $120$ donne $66$ fleurs blanches. Une fleur est soit rouge, soit blanche : $R = \overline{B}$.

| | Parfumées ($S$) | Non parfumées ($\overline{S}$) | Total |
|---|---|---|---|
| Rouges | $12$ | $42$ | $54$ |
| Blanches | $18$ | $48$ | $66$ |
| Total | $30$ | $90$ | $120$ |

**1)** Les fleurs sont équiprobables : on divise le nombre de fleurs parfumées par le nombre total de fleurs (c'est aussi le pourcentage de l'énoncé).
$$25\,\% \times 120 = 0{,}25 \times 120 = 30$$

Conclusion : $P(S) = \dfrac{30}{120} = 0{,}25$. **Réponse A.**

**2)** L'expression « parmi les fleurs parfumées » restreint l'univers à $S$ : il s'agit d'une probabilité conditionnelle sachant $S$, lue directement dans l'énoncé.
$$P_S(R) = \dfrac{12}{30} = 0{,}4$$

Conclusion : « $40\,\%$ des fleurs parfumées sont rouges » : $P_S(R) = 0{,}4$. **Réponse C.**

**3)** Le pourcentage de fleurs blanches porte sur l'ensemble du carton : c'est une probabilité simple.
$$\dfrac{66}{120} = 0{,}55$$

Conclusion : $P(B) = 0{,}55$. **Réponse B.**

**4)** Sachant $S$, une fleur est rouge ou blanche, donc $B$ et $R$ sont contraires : $P_S(B) = 1 - P_S(R)$. On applique ensuite la formule des probabilités composées $P(B \cap S) = P(S) \times P_S(B)$.
$$P_S(B) = 1 - 0{,}4 = 0{,}6$$

Conclusion : $P_S(B) = 1 - P_S(R) = 0{,}6$, donc $P(B \cap S) = P(S) \times P_S(B) = 0{,}25 \times 0{,}6 = 0{,}15$ $\left(= \dfrac{18}{120}\right)$. **Réponse A.**

**5)** Les événements $B \cap S$ et $B \cap \overline{S}$ sont incompatibles et leur réunion est $B$ : leurs probabilités s'ajoutent pour donner $P(B)$.
$$P(B) = P(B \cap S) + P(B \cap \overline{S})$$

Conclusion : $B$ est réunion disjointe de $B \cap S$ et $B \cap \overline{S}$ : $P(B \cap \overline{S}) = P(B) - P(B \cap S) = 0{,}55 - 0{,}15 = 0{,}4$ $\left(= \dfrac{48}{120}\right)$. **Réponse B.**

**6)** On applique la formule des probabilités composées avec les valeurs des questions 1) et 2), et on vérifie avec le tableau.
$$P(S \cap R) = P(S) \times P_S(R)$$

Conclusion : $P(S \cap R) = P(S) \times P_S(R) = 0{,}25 \times 0{,}4 = 0{,}1$ $\left(= \dfrac{12}{120}\right)$. **Réponse A.**
