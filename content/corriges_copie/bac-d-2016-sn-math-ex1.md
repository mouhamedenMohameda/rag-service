| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | C | A | B | A | B | C |

Données : $p(M) = 0{,}1$, $p_M(R) = 0{,}8$, $p_{\overline{M}}(R) = 0{,}3$.

**1)** On traduit directement l'énoncé : la proportion d'étudiants qui possèdent un ordinateur est la probabilité de $M$.

$10\,\% = \dfrac{10}{100} = 0{,}1$.

Conclusion : $10\,\%$ des étudiants ont un ordinateur : $p(M) = 0{,}1$. **Réponse C.**

**2)** « Réussir quand on possède un ordinateur » est une probabilité conditionnelle : on sait que $M$ est réalisé et on regarde $R$.

L'énoncé donne cette valeur : $0{,}8$.

Conclusion : c'est la probabilité de réussir sachant qu'on possède un ordinateur : $p_M(R) = 0{,}8$. **Réponse A.**

**3)** Pour une intersection, on suit la branche $M$ puis $R$ de l'arbre : on multiplie la probabilité de $M$ par la probabilité conditionnelle de $R$ sachant $M$.
$$p(M \cap R) = p(M) \times p_M(R)$$

Conclusion : $p(M \cap R) = p(M) \times p_M(R) = 0{,}1 \times 0{,}8 = 0{,}08$. **Réponse B.**

**4)** Même méthode sur la branche $\overline{M}$ puis $R$ : on commence par l'évènement contraire.
$$p(\overline{M}) = 1 - p(M) = 1 - 0{,}1 = 0{,}9$$

Conclusion : $p(\overline{M} \cap R) = p(\overline{M}) \times p_{\overline{M}}(R) = 0{,}9 \times 0{,}3 = 0{,}27$. **Réponse A.**

**5)** $M$ et $\overline{M}$ forment une partition de l'univers : on additionne les deux chemins qui mènent à $R$ (questions 3 et 4).

Conclusion : formule des probabilités totales : $p(R) = p(M \cap R) + p(\overline{M} \cap R) = 0{,}08 + 0{,}27 = 0{,}35$. **Réponse B.**

**6)** On « remonte » l'arbre : on utilise la définition de la probabilité conditionnelle, puis on simplifie la fraction.
$$\dfrac{0{,}08}{0{,}35} = \dfrac{8}{35}$$

Conclusion : $p_R(M) = \dfrac{p(M \cap R)}{p(R)} = \dfrac{0{,}08}{0{,}35} = \dfrac{8}{35}$. **Réponse C.**
