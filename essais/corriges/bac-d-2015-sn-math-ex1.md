| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | B | A | B | A | C | B |

Aucune justification n'est demandée le jour de l'examen ; on la donne ici pour comprendre chaque réponse.

Données de l'énoncé : $p(A) = 0{,}06$, $p(B) = 0{,}05$ et $p(A \cap B) = 0{,}02$.

**1)** « $6\,\%$ des montres présentent le défaut **a** » se traduit par $p(A) = \dfrac{6}{100} = 0{,}06$. Une probabilité est toujours comprise entre $0$ et $1$, ce qui exclut aussi $6$.

Conclusion : $p(A) = 0{,}06$. **Réponse B.**

**2)** Une montre n'a aucun des deux défauts lorsqu'elle n'a ni le défaut **a**, ni le défaut **b** : $C = \overline{A \cup B}$.

On rappelle la formule $p(A \cup B) = p(A) + p(B) - p(A \cap B)$ :

$$p(A \cup B) = 0{,}06 + 0{,}05 - 0{,}02 = 0{,}09.$$

Par passage à l'évènement contraire :

$$p(C) = 1 - p(A \cup B) = 1 - 0{,}09 = 0{,}91.$$

Conclusion : $p(C) = 0{,}91$. **Réponse A.**

**3)** Une montre qui a au moins un défaut en a soit un seul, soit les deux. Les évènements $D$ et $A \cap B$ sont incompatibles et leur réunion est $A \cup B$, donc $p(A \cup B) = p(D) + p(A \cap B)$, d'où :

$$p(D) = p(A \cup B) - p(A \cap B) = 0{,}09 - 0{,}02 = 0{,}07.$$

Conclusion : $p(D) = 0{,}07$. **Réponse B.**

**4)** Par définition de la probabilité conditionnelle, avec $p(B) \neq 0$ :

$$p_B(A) = \dfrac{p(A \cap B)}{p(B)} = \dfrac{0{,}02}{0{,}05} = 0{,}4.$$

Conclusion : $p_B(A) = 0{,}4$. **Réponse A.**

**5)** On a $p_{\overline{A}}(B) = \dfrac{p(\overline{A} \cap B)}{p(\overline{A})}$.

- Les évènements $A \cap B$ et $\overline{A} \cap B$ sont incompatibles et ont pour réunion $B$, donc $p(\overline{A} \cap B) = p(B) - p(A \cap B) = 0{,}05 - 0{,}02 = 0{,}03$.
- Par l'évènement contraire, $p(\overline{A}) = 1 - 0{,}06 = 0{,}94$.

Donc

$$p_{\overline{A}}(B) = \dfrac{0{,}03}{0{,}94} = \dfrac{3}{94}.$$

Conclusion : $p_{\overline{A}}(B) = \dfrac{3}{94}$. **Réponse C.**

**6)** On a $p_D(A) = \dfrac{p(A \cap D)}{p(D)}$. Une montre réalise $A \cap D$ lorsqu'elle a le défaut **a** et un seul défaut, c'est-à-dire le défaut **a** mais pas le défaut **b** : $A \cap D = A \cap \overline{B}$. Comme pour la question 5 :

$$p(A \cap D) = p(A) - p(A \cap B) = 0{,}06 - 0{,}02 = 0{,}04.$$

D'où, avec $p(D) = 0{,}07$ (question 3) :

$$p_D(A) = \dfrac{0{,}04}{0{,}07} = \dfrac{4}{7}.$$

Conclusion : $p_D(A) = \dfrac{4}{7}$. **Réponse B.**
