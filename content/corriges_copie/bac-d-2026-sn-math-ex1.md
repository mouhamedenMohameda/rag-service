| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | B | C | A | A | C | B |

**1)** On choisit un individu au hasard dans toute la population : la probabilité qu'il soit malade est la proportion de malades dans cette population.
$$21\,\% = \dfrac{21}{100} = 0{,}21$$

Conclusion : $21\,\%$ de la population est malade : $P(M) = 0{,}21$. **Réponse B.**

**2)** L'information « une personne malade » restreint l'univers à $M$ : il s'agit d'une probabilité conditionnelle sachant $M$, donnée par le fabricant.
$$P_M(T) = P(T \text{ sachant } M)$$

Conclusion : « Une personne malade a un test positif » : $P_M(T) = 0{,}96$. **Réponse C.**

**3)** Ici l'univers est restreint aux non malades, c'est-à-dire à l'événement contraire $\overline{M}$ : c'est la probabilité d'un « faux positif ».
$$P_{\overline{M}}(T) = P(T \text{ sachant } \overline{M})$$

Conclusion : « Une personne non malade a un test positif » : $P_{\overline{M}}(T) = 0{,}02$. **Réponse A.**

**4)** On applique la formule des probabilités composées $P(A \cap B) = P(A) \times P_A(B)$, avec les valeurs des questions 1) et 2).
$$0{,}21 \times 0{,}96 = 0{,}2016$$

Conclusion : $P(M \cap T) = P(M) \times P_M(T) = 0{,}21 \times 0{,}96 = 0{,}2016$. **Réponse A.**

**5)** On applique la formule des probabilités totales avec la partition $\{M, \overline{M}\}$ : $P(T) = P(M \cap T) + P(\overline{M} \cap T)$. Il faut d'abord $P(\overline{M}) = 1 - P(M)$.
$$P(\overline{M}) = 1 - 0{,}21 = 0{,}79$$

Conclusion : $P(\overline{M} \cap T) = P(\overline{M}) \times P_{\overline{M}}(T) = 0{,}79 \times 0{,}02 = 0{,}0158$. Probabilités totales : $P(T) = 0{,}2016 + 0{,}0158 = 0{,}2174$. **Réponse C.**

**6)** L'intervalle de confiance au niveau $95\,\%$ d'une proportion, à partir d'une fréquence observée $f$ sur un échantillon de taille $n$, est $\left[f - \dfrac{1}{\sqrt{n}}\,;\ f + \dfrac{1}{\sqrt{n}}\right]$. On calcule l'amplitude avec $\sqrt{1600} = 40$.
$$0{,}21 - 0{,}025 = 0{,}185, \qquad 0{,}21 + 0{,}025 = 0{,}235$$

Conclusion : la fréquence observée est $f = 0{,}21$ sur un échantillon de taille $n = 1600$ ; $\dfrac{1}{\sqrt{n}} = \dfrac{1}{40} = 0{,}025$. L'intervalle de confiance au niveau $95\,\%$ est
$$I = \left[f - \dfrac{1}{\sqrt{n}}\,;\ f + \dfrac{1}{\sqrt{n}}\right] = [0{,}185\,;\ 0{,}235].$$
**Réponse B.**
