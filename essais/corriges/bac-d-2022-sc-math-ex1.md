| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | B | B | A | A | B | B |

**1)** On utilise la probabilité de l'évènement contraire : $p(\overline{A}) = 1 - p(A)$.

Conclusion : $p(\overline{L_1}) = 1 - p(L_1) = 1 - 0{,}4 = 0{,}6$. **Réponse B.**

**2)** On connaît $p(L_2)$ et la probabilité de $L_1$ sachant $L_2$ : on applique la formule des probabilités composées $p(A \cap B) = p(B) \times p_B(A)$.
$$p(L_2) = 0{,}2, \qquad p_{L_2}(L_1) = 0{,}8$$

Conclusion : $p(L_1 \cap L_2) = p(L_2) \times p_{L_2}(L_1) = 0{,}2 \times 0{,}8 = 0{,}16$. **Réponse B.**

**3)** On applique la définition d'une probabilité conditionnelle $p_A(B) = \dfrac{p(A \cap B)}{p(A)}$, avec l'intersection trouvée à la question 2.
$$\dfrac{0{,}16}{0{,}4} = \dfrac{16}{40} = \dfrac{2}{5}$$

Conclusion : $p_{L_1}(L_2) = \dfrac{p(L_1 \cap L_2)}{p(L_1)} = \dfrac{0{,}16}{0{,}4} = 0{,}4$. **Réponse A.**

Pour la loi uniforme sur $]0 ; 60]$, la probabilité d'un intervalle inclus dans $]0 ; 60]$ est sa longueur divisée par $60$.

**4)** L'évènement $T \ge 25$ correspond à l'intervalle $[25 ; 60]$, de longueur $60 - 25 = 35$.
$$\dfrac{35}{60} = \dfrac{5 \times 7}{5 \times 12}$$

Conclusion : $p(T \ge 25) = \dfrac{60 - 25}{60} = \dfrac{35}{60} = \dfrac{7}{12}$. **Réponse A.**

**5)** L'évènement $T < 10$ correspond à l'intervalle $]0 ; 10[$, de longueur $10$.

Conclusion : $p(T < 10) = \dfrac{10}{60} = \dfrac{1}{6}$. **Réponse B.**

**6)** On applique la définition de la probabilité conditionnelle. L'intersection de $T \ge 10$ et $T \le 25$ est $10 \le T \le 25$, intervalle de longueur $15$ ; l'évènement $T \ge 10$ correspond à $[10 ; 60]$, de longueur $50$.
$$\dfrac{15}{50} = \dfrac{5 \times 3}{5 \times 10}$$

Conclusion : $p_{T \ge 10}(T \le 25) = \dfrac{p(10 \le T \le 25)}{p(T \ge 10)} = \dfrac{15/60}{50/60} = \dfrac{15}{50} = \dfrac{3}{10}$. **Réponse B.**
