| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | A | B | C | B | B | A |

Données : $P(G) = 0{,}08$, $P(S) = 0{,}1$ et $P_G(S) = 0{,}8$.

**1)** On traduit directement le premier pourcentage de l'énoncé : il porte sur l'ensemble des personnes consultées, c'est donc une probabilité simple.
$$8\,\% = \dfrac{8}{100} = 0{,}08$$

Conclusion : $8\,\%$ des personnes ont la grippe : $P(G) = 0{,}08$. **Réponse A.**

**2)** Le mot « parmi les personnes atteintes de la grippe » restreint l'univers à $G$ : c'est une probabilité conditionnelle sachant $G$, à ne pas confondre avec $P(S) = 0{,}1$.
$$80\,\% = \dfrac{80}{100} = 0{,}8$$

Conclusion : parmi les grippés, $80\,\%$ ont les symptômes : $P_G(S) = 0{,}8$. **Réponse B.**

**3)** On utilise la formule des probabilités composées $P(A \cap B) = P(A) \times P_A(B)$, avec les deux valeurs trouvées en 1) et 2).
$$P(G \cap S) = P(G) \times P_G(S)$$

Conclusion : $P(G \cap S) = P(G) \times P_G(S) = 0{,}08 \times 0{,}8 = 0{,}064$. **Réponse C.**

**4)** Les événements $G \cap S$ et $G \cap \overline{S}$ sont incompatibles et leur réunion est $G$ : leurs probabilités s'ajoutent pour donner $P(G)$.
$$P(G) = P(G \cap S) + P(G \cap \overline{S})$$

Conclusion : $P(G \cap \overline{S}) = P(G) - P(G \cap S) = 0{,}08 - 0{,}064 = 0{,}016$. **Réponse B.**

**5)** On applique la formule de la réunion $P(A \cup B) = P(A) + P(B) - P(A \cap B)$ : on retire l'intersection, comptée deux fois.
$$P(G \cup S) = P(G) + P(S) - P(G \cap S)$$

Conclusion : $P(G \cup S) = P(G) + P(S) - P(G \cap S) = 0{,}08 + 0{,}1 - 0{,}064 = 0{,}116$. **Réponse B.**

**6)** Sachant $G$, les événements $S$ et $\overline{S}$ sont contraires : $P_G(\overline{S}) = 1 - P_G(S)$. On peut vérifier avec la définition $P_G(\overline{S}) = \dfrac{P(G \cap \overline{S})}{P(G)}$.
$$\dfrac{0{,}016}{0{,}08} = \dfrac{16}{80} = 0{,}2$$

Conclusion : $P_G(\overline{S}) = 1 - P_G(S) = 1 - 0{,}8 = 0{,}2$ (ou $\dfrac{0{,}016}{0{,}08}$). **Réponse A.**
