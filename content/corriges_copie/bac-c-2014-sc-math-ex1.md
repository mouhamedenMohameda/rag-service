**1. a)** Pour vérifier qu'un couple est solution, on le remplace dans l'équation $(E) : 11x + 9y = 19$ :
$$11 \times (-4) + 9 \times 7 = -44 + 63 = 19.$$

Conclusion : $(-4 ; 7)$ est une solution particulière de $(E)$.

**b)** On cherche toutes les solutions entières de $(E)$ en se ramenant à la solution particulière.

Soit $(x, y)$ une solution de $(E)$. On a $11x + 9y = 19$ et $11 \times (-4) + 9 \times 7 = 19$. En soustrayant membre à membre :
$$11(x + 4) + 9(y - 7) = 0, \quad \text{donc} \quad 11(x + 4) = 9(7 - y).$$

Le nombre $9$ divise $11(x + 4)$. Comme $11$ et $9$ sont premiers entre eux ($\operatorname{pgcd}(11, 9) = 1$), le théorème de Gauss assure que $9$ divise $x + 4$. Il existe donc un entier relatif $k$ tel que $x + 4 = 9k$, soit $x = -4 + 9k$.

On reporte dans l'égalité : $11 \times 9k = 9(7 - y)$, donc $11k = 7 - y$, soit $y = 7 - 11k$.

Réciproque : pour tout entier $k$, $11(-4 + 9k) + 9(7 - 11k) = -44 + 99k + 63 - 99k = 19$. Ces couples sont donc bien solutions.

Conclusion :
$$\mathcal{S} = \{(-4 + 9k\ ;\ 7 - 11k),\ k \in \mathbb{Z}\}.$$

**2. a)** Les nombres $p_1$, $p_2$, $p_3$ définissent une loi de probabilité si et seulement si chacun est compris entre $0$ et $1$ et si leur somme vaut $1$.

Somme : on additionne les numérateurs :
$$p_1 + p_2 + p_3 = \dfrac{(x - 4) + (2x - y - 8) + (8x + 10y + 2)}{9} = \dfrac{11x + 9y - 10}{9}.$$
Cette somme vaut $1$ si et seulement si $11x + 9y - 10 = 9$, c'est-à-dire $11x + 9y = 19$ : le couple $(x, y)$ doit être solution de $(E)$. D'après 1. b), il existe un entier $k$ tel que $x = -4 + 9k$ et $y = 7 - 11k$.

Condition sur $p_1$ : $0 \leq \dfrac{x - 4}{9} \leq 1 \iff 0 \leq x - 4 \leq 9 \iff 4 \leq x \leq 13$. Avec $x = -4 + 9k$ :
$$4 \leq -4 + 9k \leq 13 \iff 8 \leq 9k \leq 17 \iff \dfrac{8}{9} \leq k \leq \dfrac{17}{9}.$$
Le seul entier dans cet intervalle est $k = 1$. On obtient $x = 5$ et $y = -4$.

Vérification des trois probabilités :
$$p_1 = \dfrac{5 - 4}{9} = \dfrac{1}{9}, \quad p_2 = \dfrac{10 + 4 - 8}{9} = \dfrac{6}{9} = \dfrac{2}{3}, \quad p_3 = \dfrac{40 - 40 + 2}{9} = \dfrac{2}{9}.$$
Elles sont toutes dans $[0 ; 1]$ et leur somme vaut $\dfrac{1 + 6 + 2}{9} = 1$.

Conclusion : le seul couple qui convient est **$(x, y) = (5, -4)$** ; la loi de $X$ est $P(X = -4) = \dfrac{1}{9}$, $P(X = 7) = \dfrac{2}{3}$, $P(X = 8) = \dfrac{2}{9}$.

**b)** L'espérance est la somme des valeurs pondérées par leurs probabilités : $E(X) = \displaystyle\sum x_i\,p_i$.
$$E(X) = -4 \times \dfrac{1}{9} + 7 \times \dfrac{6}{9} + 8 \times \dfrac{2}{9} = \dfrac{-4 + 42 + 16}{9} = \dfrac{54}{9} = 6.$$

Conclusion : $E(X) = 6$.

**c)** On utilise la formule de König-Huygens : $V(X) = E(X^2) - \left(E(X)\right)^2$.

On calcule d'abord $E(X^2)$ :
$$E(X^2) = 16 \times \dfrac{1}{9} + 49 \times \dfrac{6}{9} + 64 \times \dfrac{2}{9} = \dfrac{16 + 294 + 128}{9} = \dfrac{438}{9}.$$

Puis, avec $E(X) = 6$ :
$$V(X) = \dfrac{438}{9} - 36 = \dfrac{438 - 324}{9} = \dfrac{114}{9} = \dfrac{38}{3}.$$

Conclusion : $V(X) = \dfrac{38}{3}$ ($\approx 12{,}67$).
