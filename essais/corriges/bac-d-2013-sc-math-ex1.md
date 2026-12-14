| Question n° | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | B | C | C | A | B | A |

**1)** Le terme général d'une suite arithmétique de premier terme $U_0$ et de raison $r$ est $U_n = U_0 + nr$.

$$U_n = 15 + 3n.$$

Conclusion : $U_n = U_0 + nr = 15 + 3n$. **Réponse B.**

**2)** On remplace $n$ par $10$ dans le terme général.

$$U_{10} = 15 + 3 \times 10 = 15 + 30 = 45.$$

Conclusion : $U_{10} = 15 + 30 = 45$. **Réponse C.**

**3)** La somme de termes consécutifs d'une suite arithmétique vaut (nombre de termes) $\times$ $\dfrac{\text{premier} + \text{dernier}}{2}$. Ici il y a $n + 1$ termes, de $U_0 = 15$ à $U_n = 15 + 3n$.

$U_0 + \dots + U_n = (n + 1)\dfrac{U_0 + U_n}{2} = (n + 1)\dfrac{30 + 3n}{2}$.

On teste les réponses proposées. Pour $n = 7$ : $8 \times \dfrac{51}{2} = 204$. (Pour $n = 30$ la somme vaut $31 \times 60 = 1860$, et pour $n = 204$ elle est encore plus grande.)

Conclusion : $n = 7$. **Réponse C.**

**4)** On cherche la limite de $V_n$ et on vérifie les autres propriétés : une suite géométrique a un quotient $\dfrac{V_{n+1}}{V_n}$ constant.

$V_n = \dfrac{1}{15 + 3n} \to 0$ : $(V_n)$ est convergente. Elle est décroissante (dénominateur croissant et positif), donc pas croissante. Et $\dfrac{V_1}{V_0} = \dfrac{15}{18} \neq \dfrac{V_2}{V_1} = \dfrac{18}{21}$, donc elle n'est pas géométrique.

Conclusion : $(V_n)$ est convergente (elle est décroissante, et $\dfrac{V_1}{V_0} = \dfrac{15}{18} \neq \dfrac{V_2}{V_1} = \dfrac{18}{21}$, donc elle n'est pas géométrique). **Réponse A.**

**5)** On calcule le quotient de deux termes consécutifs avec $e^a \div e^b = e^{a - b}$.

$$\dfrac{T_{n+1}}{T_n} = \dfrac{e^{U_{n+1}}}{e^{U_n}} = e^{U_{n+1} - U_n} = e^3.$$

Ce quotient est constant ; de plus $T_n = e^{15 + 3n} \to +\infty$, donc $(T_n)$ n'est pas majorée.

Conclusion : $(T_n)$ est géométrique de raison $e^3$. **Réponse B.**

**6)** L'encadrement $V_n \le W_n \le U_n$ donne une borne inférieure ; on regarde ce que l'on peut en déduire, et on cherche un contre-exemple pour les autres réponses.

$W_n \ge V_n > 0$ pour tout $n$, donc $(W_n)$ est minorée par $0$.

Rien n'impose qu'elle soit décroissante ou divergente : par exemple $W_n = V_n$ convient et converge vers $0$ ; $W_n = U_n$ convient et est croissante.

Conclusion : $W_n \ge V_n > 0$ : $(W_n)$ est minorée par $0$. Rien n'impose qu'elle soit décroissante ou divergente (par exemple $W_n = V_n$ converge). **Réponse A.**
