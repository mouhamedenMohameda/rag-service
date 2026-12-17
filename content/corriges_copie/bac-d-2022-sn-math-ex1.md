| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | C | B | A | B | C | A |

**1)** L'élève est choisi au hasard : on est en situation d'équiprobabilité, donc $P(G) = \dfrac{\text{nombre de garçons}}{\text{nombre total}}$. On lit le total de la ligne « Garçons ».

Conclusion : $P(G) = \dfrac{580}{1000} = 0{,}58$. **Réponse C.**

**2)** $\overline{S}$ est l'évènement « l'élève n'est pas scientifique », c'est-à-dire « l'élève est littéraire » : on lit le total de la colonne « Littéraires ».
$$P(\overline{S}) = 1 - P(S) = 1 - \dfrac{600}{1000}$$

Conclusion : $P(\overline{S}) = \dfrac{400}{1000} = 0{,}4$ (élèves littéraires). **Réponse B.**

**3)** Sachant que l'élève est un garçon, on se restreint à la ligne « Garçons » ($580$ élèves), parmi lesquels on compte les scientifiques. On simplifie par $20$.
$$340 = 20 \times 17, \qquad 580 = 20 \times 29$$

Conclusion : $P_G(S) = \dfrac{340}{580} = \dfrac{17}{29}$. **Réponse A.**

**4)** On applique la formule de la réunion $P(A \cup B) = P(A) + P(B) - P(A \cap B)$ ; $G \cap S$ correspond aux garçons scientifiques.
$$P(S) = \dfrac{600}{1000} = 0{,}6, \qquad P(G \cap S) = \dfrac{340}{1000} = 0{,}34$$

Conclusion : $P(G \cup S) = P(G) + P(S) - P(G \cap S) = 0{,}58 + 0{,}6 - 0{,}34 = 0{,}84$. **Réponse B.**

**5)** On utilise la formule de la fonction de répartition d'une loi exponentielle, avec $\lambda = 0{,}1$ et $t = 30$.
$$\lambda t = 0{,}1 \times 30 = 3$$

Conclusion : pour une loi exponentielle de paramètre $\lambda$ : $P(T \le t) = 1 - e^{-\lambda t}$. Ici $P(T \le 30) = 1 - e^{-0{,}1 \times 30} = 1 - e^{-3}$. **Réponse C.**

**6)** On applique la définition d'une probabilité conditionnelle. Comme l'évènement $T \ge 30$ est inclus dans $T > 10$, l'intersection est $T \ge 30$. On utilise $\dfrac{e^a}{e^b} = e^{a - b}$.
$$P(T \ge 30) = e^{-0{,}1 \times 30} = e^{-3}, \qquad P(T > 10) = e^{-0{,}1 \times 10} = e^{-1}$$

Conclusion : $P(T > t) = e^{-\lambda t}$, donc
$$P_{T > 10}(T \ge 30) = \dfrac{P(T \ge 30)}{P(T > 10)} = \dfrac{e^{-3}}{e^{-1}} = e^{-2}$$
(la loi exponentielle est « sans mémoire » : c'est $P(T \ge 20)$). **Réponse A.**
