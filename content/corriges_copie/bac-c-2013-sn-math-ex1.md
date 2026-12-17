**1. a)** On applique l'algorithme d'Euclide à $25$ et $9$ :

$$25 = 2 \times 9 + 7, \qquad 9 = 1 \times 7 + 2, \qquad 7 = 3 \times 2 + 1.$$

Le dernier reste non nul est $1$, donc $\mathrm{PGCD}(25 ; 9) = 1$ : les entiers $25$ et $9$ sont premiers entre eux. On remonte les divisions pour écrire $1$ à l'aide de $25$ et de $9$ :

$$\begin{aligned}
1 &= 7 - 3 \times 2 \\
&= 7 - 3\,(9 - 7) = 4 \times 7 - 3 \times 9 \\
&= 4\,(25 - 2 \times 9) - 3 \times 9 = 4 \times 25 - 11 \times 9.
\end{aligned}$$

Donc $u = 4$ et $v = -11$ conviennent : $25 \times 4 + 9 \times (-11) = 1$.

En multipliant cette égalité par $5$, on obtient $25 \times 20 + 9 \times (-55) = 5$, c'est-à-dire $25 \times 20 - 9 \times 55 = 5$.

Conclusion : le couple $(x_0 ; y_0) = (20 ; 55)$ est une solution particulière de $(E)$.

**b)** Soit $(x ; y)$ une solution de $(E)$. On a $25x - 9y = 5$ et $25 \times 20 - 9 \times 55 = 5$. Par différence membre à membre :

$$25\,(x - 20) - 9\,(y - 55) = 0, \quad \text{soit} \quad 25\,(x - 20) = 9\,(y - 55).$$

Ainsi $9$ divise $25\,(x - 20)$. Or $9$ et $25$ sont premiers entre eux (question 1. a)). D'après le **théorème de Gauss** (si $a$ divise $bc$ et si $a$ est premier avec $b$, alors $a$ divise $c$), $9$ divise $x - 20$ : il existe $k \in \mathbb{Z}$ tel que $x = 20 + 9k$.

En reportant dans l'égalité : $25 \times 9k = 9\,(y - 55)$, donc $y - 55 = 25k$, soit $y = 55 + 25k$.

Réciproquement, pour tout $k \in \mathbb{Z}$ :

$$25\,(20 + 9k) - 9\,(55 + 25k) = 500 + 225k - 495 - 225k = 5,$$

donc le couple $(20 + 9k ; 55 + 25k)$ est bien solution de $(E)$.

Conclusion : l'ensemble des solutions de $(E)$ est

$$\mathcal{S} = \{(20 + 9k\ ;\ 55 + 25k),\ k \in \mathbb{Z}\}.$$

**2. a)** Par définition, $d$ divise $x$ et $d$ divise $y$. Il divise donc toute combinaison à coefficients entiers de $x$ et $y$, en particulier $25x - 9y = 5$. Les diviseurs positifs de $5$ sont $1$ et $5$.

Les deux valeurs sont atteintes : pour $k = 0$, le couple $(20 ; 55)$ donne $d = 5$ ; pour $k = 1$, le couple $(29 ; 80)$ donne $d = 1$.

Conclusion : $d \in \{1 ; 5\}$.

**b)** D'après la question précédente, $x$ et $y$ sont premiers entre eux si et seulement si $d \neq 5$, c'est-à-dire si et seulement si $5$ ne divise pas à la fois $x$ et $y$.

Or $y = 55 + 25k = 5\,(11 + 5k)$ est toujours un multiple de $5$. Donc $d = 5$ si et seulement si $5$ divise $x = 20 + 9k$.

Comme $5$ divise $20$, $5$ divise $x$ si et seulement si $5$ divise $9k$. Puisque $5$ est premier avec $9$, le théorème de Gauss donne : $5$ divise $9k$ si et seulement si $5$ divise $k$.

Conclusion : $x$ et $y$ sont premiers entre eux si et seulement si $k$ n'est pas un multiple de $5$. Les solutions cherchées sont les couples $(20 + 9k ; 55 + 25k)$ avec $k \in \mathbb{Z}$ et $k \not\equiv 0 \pmod{5}$.

**c)** Raisonnons par l'absurde : supposons qu'il existe $(x ; y) \in \mathbb{Z}^2$ tel que $25x^2 - 9y^2 = 5$.

Alors $9y^2 = 25x^2 - 5 = 5\,(5x^2 - 1)$, donc $5$ divise $9y^2$. Comme $5$ est premier avec $9$, le théorème de Gauss donne que $5$ divise $y^2$ ; et comme $5$ est un nombre premier, $5$ divise $y$. On écrit $y = 5y'$ avec $y' \in \mathbb{Z}$.

L'équation devient $25x^2 - 225y'^2 = 5$, soit, après division par $5$ :

$$5x^2 - 45y'^2 = 1, \quad \text{c'est-à-dire} \quad 5\,(x^2 - 9y'^2) = 1.$$

Le membre de gauche est un multiple de $5$, alors que $1$ n'en est pas un : c'est impossible.

Conclusion : il n'existe aucun couple $(x ; y)$ d'entiers relatifs tel que $(x^2 ; y^2)$ soit solution de $(E)$.
