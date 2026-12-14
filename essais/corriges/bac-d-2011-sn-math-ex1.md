| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | A | C | B | B | A | B (voir ci-dessous) |

À chaque cours, le tirage se fait parmi 7 jetons équiprobables, et les 6 cours sont indépendants (le jeton est remis dans l'enveloppe). $X$ suit donc la **loi binomiale** de paramètres $n = 6$ et $p = \dfrac{4}{7}$.

**1)** Les 7 jetons sont équiprobables : probabilité $= \dfrac{\text{nombre de cas favorables}}{\text{nombre de cas possibles}}$, avec 3 garçons sur 7 élèves.

Conclusion : $p(\text{garçon}) = \dfrac{3}{7}$. **Réponse A.**

**2)** De même avec les 4 filles ; on vérifie que $\dfrac{3}{7} + \dfrac{4}{7} = 1$.

Conclusion : $p(\text{fille}) = \dfrac{4}{7}$. **Réponse C.**

**3)** $X$ compte les succès (« une fille est interrogée ») sur 6 épreuves : elle prend toutes les valeurs entières de $0$ à $6$.

Conclusion : sur 6 cours, le nombre de filles interrogées va de $0$ à $6$ : $X(\Omega) = \{0,1,\dots,6\}$. **Réponse B.**

**4)** Pour une loi binomiale, $p(X = k) = C_n^k\,p^k(1 - p)^{n - k}$. Cinq garçons sur six cours, c'est $X = 1$.

« Exactement cinq garçons » sur 6 cours, c'est « exactement une fille » : $p(X = 1) = C_6^1\left(\dfrac{4}{7}\right)\left(\dfrac{3}{7}\right)^5$, et $C_6^1 = C_6^5 = 6$.

Conclusion : $p(A) = C_6^5\left(\dfrac{3}{7}\right)^5\left(\dfrac{4}{7}\right)$. **Réponse B.**

**5)** « Au moins une » se calcule par l'événement contraire : $p(B) = 1 - p(\overline{B})$.

L'événement contraire de $B$ est « aucune fille », c'est-à-dire 6 garçons, de probabilité $\left(\dfrac{3}{7}\right)^6$.

Conclusion : $p(B) = 1 - \left(\dfrac{3}{7}\right)^6$. **Réponse A.**

**6)** Le nombre moyen « que l'on peut espérer » est l'espérance ; pour une loi binomiale, $E(X) = np$.

$E(X) = np = 6 \times \dfrac{4}{7} = \dfrac{24}{7} \approx 3{,}43$.

Conclusion : cette valeur n'est pas proposée. Le corrigé officiel retient **B** ($3$), l'entier le plus proche du nombre moyen de filles interrogées. Retiens que l'espérance exacte est $\dfrac{24}{7}$.
