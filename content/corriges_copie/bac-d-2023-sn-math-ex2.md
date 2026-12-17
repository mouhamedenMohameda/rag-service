**1)** On traduit chaque pourcentage de l'énoncé en probabilité, en distinguant une proportion de toute la population ($P(A)$) et une proportion à l'intérieur d'un groupe (probabilité conditionnelle). Un arbre pondéré résume la situation : d'abord $A$ ou $\overline{A}$, puis $B$ ou $\overline{B}$.
$$48\,\% = 0{,}48, \qquad 23\,\% = 0{,}23, \qquad 1 - 0{,}48 = 0{,}52$$

Conclusion : $48\,\%$ de la population est urbaine : **$P(A) = 0{,}48$**. Parmi les urbains, $23\,\%$ possèdent une moustiquaire imprégnée : c'est la probabilité de $B$ sachant $A$, **$P_A(B) = 0{,}23$**.

De même $P(\overline{A}) = 0{,}52$ et $P_{\overline{A}}(B) = 0{,}41$.

**2)** On applique la formule des probabilités composées $P(A \cap B) = P(A) \times P_A(B)$, puis la formule des probabilités totales pour $P(B)$, et enfin la définition de $P_B(A) = \dfrac{P(A \cap B)}{P(B)}$.
$$0{,}48 \times 0{,}23 = 0{,}1104, \qquad 0{,}52 \times 0{,}41 = 0{,}2132, \qquad \dfrac{1104}{3236} = \dfrac{4 \times 276}{4 \times 809}$$

Conclusion : $P(A \cap B) = P(A) \times P_A(B) = 0{,}48 \times 0{,}23 = \mathbf{0{,}1104}$.

Formule des probabilités totales ($A$ et $\overline{A}$ forment une partition) :
$$P(B) = P(A \cap B) + P(\overline{A}) \times P_{\overline{A}}(B) = 0{,}1104 + 0{,}52 \times 0{,}41 = 0{,}1104 + 0{,}2132 = \mathbf{0{,}3236}.$$

$$P_B(A) = \dfrac{P(A \cap B)}{P(B)} = \dfrac{0{,}1104}{0{,}3236} = \dfrac{276}{809} \approx \mathbf{0{,}341}.$$

Environ $34\,\%$ des personnes qui possèdent une moustiquaire imprégnée vivent en milieu urbain.
