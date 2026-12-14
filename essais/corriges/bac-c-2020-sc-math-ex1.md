**1.** On cherche une combinaison de $n$ et de $2n - 1$ égale à $1$ :

$$2 \times n + (-1) \times (2n - 1) = 2n - 2n + 1 = 1.$$

On rappelle le **théorème de Bézout** : deux entiers $a$ et $b$ sont premiers entre eux si et seulement s'il existe des entiers $u$ et $v$ tels que $au + bv = 1$. Ici $u = 2$ et $v = -1$ conviennent.

Conclusion : $n$ et $2n - 1$ sont premiers entre eux.

**2. a)** On calcule :

$$b - 2a = (2n - 1) - 2\,(n - 2) = 2n - 1 - 2n + 4 = 3.$$

Par définition, $d$ divise $a$ et $b$, donc il divise toute combinaison à coefficients entiers de $a$ et $b$, en particulier $b - 2a = 3$. Les diviseurs positifs de $3$ sont $1$ et $3$.

Conclusion : $d \in \{1\,;3\}$.

**b)** On raisonne modulo $3$.

*Sens direct.* Si $a$ et $b$ sont multiples de $3$, alors en particulier $a = n - 2 \equiv 0 \pmod 3$, donc $n \equiv 2 \pmod 3$ et $n + 1 \equiv 3 \equiv 0 \pmod 3$ : $n + 1$ est multiple de $3$.

*Réciproque.* Si $n + 1$ est multiple de $3$, alors $n \equiv -1 \equiv 2 \pmod 3$. Donc

$$a = n - 2 \equiv 2 - 2 = 0 \pmod 3 \qquad \text{et} \qquad b = 2n - 1 \equiv 4 - 1 = 3 \equiv 0 \pmod 3.$$

Conclusion : $a$ et $b$ sont multiples de $3$ si et seulement si $n + 1$ est multiple de $3$. Avec la question 2. a), on en déduit : $d = 3$ si $n + 1$ est multiple de $3$, et $d = 1$ sinon.

**c)** On factorise chacun des deux nombres.

- $p = n^3 + n^2 - 6n = n\,(n^2 + n - 6)$. Le trinôme $n^2 + n - 6$ a pour racines $2$ et $-3$ (leur somme vaut $-1$ et leur produit $-6$), donc $n^2 + n - 6 = (n - 2)(n + 3)$ et $p = n\,(n - 2)(n + 3)$.
- $q = 2n^2 + 5n - 3$. On vérifie que $(2n - 1)(n + 3) = 2n^2 + 6n - n - 3 = 2n^2 + 5n - 3$, donc $q = (2n - 1)(n + 3)$.

Conclusion : $p$ et $q$ s'écrivent tous les deux $(n + 3) \times k$ avec $k$ entier, donc ils sont divisibles par $n + 3$.

**3. a)** $d$ divise $a = n - 2$, donc il divise le multiple $n\,(n - 2)$. Par ailleurs $d$ divise $b = 2n - 1$. Ainsi $d$ est un diviseur commun de $n\,(n - 2)$ et de $2n - 1$.

Or tout diviseur commun de deux entiers divise leur PGCD.

Conclusion : $d$ divise $S$.

**b)** Soit $\delta$ un diviseur positif commun à $S$ et à $n$. Comme $S$ divise $2n - 1$, $\delta$ divise $2n - 1$. Donc $\delta$ est un diviseur commun de $n$ et de $2n - 1$, qui sont premiers entre eux (question 1) : $\delta = 1$.

Conclusion : $S$ et $n$ sont premiers entre eux.

**c)** $S$ divise $n\,(n - 2)$ et $S$ est premier avec $n$ (question 3. b)). D'après le **théorème de Gauss** (si $a$ divise $bc$ et si $a$ est premier avec $b$, alors $a$ divise $c$), $S$ divise $n - 2$.

Comme $S$ divise aussi $2n - 1$, $S$ est un diviseur commun de $a = n - 2$ et de $b = 2n - 1$, donc $S$ divise $\text{PGCD}(a\,;b) = d$.

D'après la question 3. a), $d$ divise $S$. Deux entiers naturels non nuls qui se divisent l'un l'autre sont égaux.

Conclusion : $S = d$.

**d)** D'après la question 2. c), $p = (n + 3) \times n\,(n - 2)$ et $q = (n + 3) \times (2n - 1)$, avec $n + 3 > 0$. On utilise la propriété $\text{PGCD}(ka\,;kb) = k\,\text{PGCD}(a\,;b)$ pour tout entier $k > 0$ :

$$\text{PGCD}(p\,;q) = (n + 3)\,\text{PGCD}\big(n(n - 2)\,;2n - 1\big) = (n + 3)\,S = (n + 3)\,d.$$

Avec la valeur de $d$ trouvée en 2. b) :

$$\text{PGCD}(p\,;q) = \begin{cases} 3\,(n + 3) & \text{si } n + 1 \text{ est multiple de } 3, \\ n + 3 & \text{sinon.} \end{cases}$$

**4.** Pour $n = 2020$, $n + 1 = 2021$. La somme des chiffres de $2021$ vaut $2 + 0 + 2 + 1 = 5$, qui n'est pas un multiple de $3$ ; donc $2021$ n'est pas multiple de $3$, et $d = 1$.

Conclusion : pour $n = 2020$, $\text{PGCD}(p\,;q) = 2020 + 3 = 2023$.
