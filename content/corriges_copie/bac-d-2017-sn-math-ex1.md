| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | A | C | A | C | A | A |

Le choix se fait au hasard parmi $1000$ personnes : chaque probabilité est un effectif divisé par $1000$.

**1)** On lit dans le tableau l'effectif total de la colonne « Vaccinée » et on le divise par l'effectif du groupe.

Conclusion : $p(V) = \dfrac{700}{1000} = 0{,}7$. **Réponse A.**

**2)** On lit l'effectif total de la ligne « Malade » et on le divise par $1000$.

Conclusion : $p(M) = \dfrac{250}{1000} = 0{,}25$. **Réponse C.**

**3)** $V \cap M$ correspond aux personnes à la fois vaccinées et malades : c'est la case au croisement de la ligne « Malade » et de la colonne « Vaccinée ».

Conclusion : $p(V \cap M) = \dfrac{100}{1000} = 0{,}1$. **Réponse A.**

**4)** On utilise la définition de la probabilité conditionnelle ; cela revient à ne regarder que les $700$ personnes vaccinées.
$$\dfrac{0{,}1}{0{,}7} = \dfrac{100}{700}$$

Conclusion : $p_V(M) = \dfrac{p(V \cap M)}{p(V)} = \dfrac{100}{700} = \dfrac{1}{7}$. **Réponse C.**

**5)** On reconnaît un schéma de Bernoulli : $10$ épreuves identiques et indépendantes à deux issues. « Au moins une » se calcule par l'évènement contraire « aucune ».
$$p(X = 0) = (1 - p)^{10}, \qquad p(E) = 1 - p(X = 0)$$

Conclusion : chaque jour, la probabilité de choisir une personne malade et vaccinée est $p = 0{,}1$, et les $10$ choix sont indépendants : $X$ suit la **loi binomiale** de paramètres $n = 10$ et $p = 0{,}1$. L'évènement contraire de $E$ est « aucune personne malade et vaccinée », de probabilité $(1 - 0{,}1)^{10} = 0{,}9^{10}$. Donc $p(E) = 1 - (0{,}9)^{10} \approx 0{,}65$. **Réponse A.**

**6)** Pour une loi binomiale de paramètres $n$ et $p$, l'espérance vaut $np$ : en moyenne, on choisit une personne malade et vaccinée sur les $10$ jours.

Conclusion : $E(X) = np = 10 \times 0{,}1 = 1$. **Réponse A.**
