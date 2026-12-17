| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | B | A | B | C | C | (voir ci-dessous) |

**1)** Pour une suite arithmétique de raison $r$, on passe d'un terme à un autre par $U_p = U_q + (p - q)r$.
$$U_{10} = U_5 + 5r = 17 + 5 \times 3 = 17 + 15 = 32.$$

Conclusion : $U_{10} = 32$. **Réponse B.**

**2)** La somme de termes consécutifs d'une suite arithmétique vaut (nombre de termes) $\times \dfrac{\text{premier} + \text{dernier}}{2}$, avec $U_n = U_0 + nr = \dfrac{11}{2} + 10n$.
$$U_0 + \dots + U_n = (n + 1)\dfrac{U_0 + U_n}{2} = (n + 1)\dfrac{11 + 10n}{2}.$$

Pour $n = 19$ : $20 \times \dfrac{11 + 190}{2} = 20 \times \dfrac{201}{2} = 2010$. Comme la somme augmente avec $n$ (tous les termes sont positifs), c'est la seule valeur.

Conclusion : $n = 19$. **Réponse A.**

**3)** $S_n$ est la somme des $n + 1$ premiers termes de la suite géométrique de premier terme $1$ et de raison $q = 2 \neq 1$ : $S_n = \dfrac{1 - q^{n+1}}{1 - q}$.

Somme de termes d'une suite géométrique de raison $2$ : $S_n = \dfrac{2^{n+1} - 1}{2 - 1} = 2^{n+1} - 1$. (Vérification pour $n = 1$ : $1 + 2 = 3 = 2^2 - 1$.)

Conclusion : $S_n = 2^{n+1} - 1$. **Réponse B.**

**4)** On majore $|U_n|$ par une suite qui tend vers $0$ (théorème des gendarmes). Le numérateur vaut $\pm 1$ et le dénominateur est au moins $n^2 - 1$.

Pour $n \ge 2$, $(-1)^n + n^2 \ge n^2 - 1 > 0$, donc
$$|U_n| = \dfrac{1}{|(-1)^n + n^2|} \le \dfrac{1}{n^2 - 1} \xrightarrow[n \to +\infty]{} 0.$$

Conclusion : $(U_n)$ converge vers $0$. **Réponse C.**

**5)** Les termes sont strictement positifs : on compare $\dfrac{U_{n+1}}{U_n}$ à $1$, en utilisant $(n + 1)! = (n + 1) \times n!$.
$$\dfrac{U_{n+1}}{U_n} = \dfrac{10^{n+1}}{(n + 1)!} \times \dfrac{n!}{10^n} = \dfrac{10}{n + 1}.$$

Ce quotient est $> 1$ pour $n < 9$, égal à $1$ pour $n = 9$ et $< 1$ pour $n > 9$. La suite croît jusqu'au rang 9, puis décroît.

Conclusion : elle est **non monotone**. **Réponse C.**

**6)** On cherche ce que l'on peut déduire de $U_n \le V_n$ et de la croissance de $(U_n)$, et on teste chaque réponse sur des exemples.

Telle qu'elle est imprimée, aucune des trois réponses n'est vraie en général. Avec $U_n \le V_n$ et $(U_n)$ croissante, on sait seulement que $V_n \ge U_n \ge U_0$ : $(V_n)$ est **minorée**.
- A est fausse : $U_n = n$, $V_n = n + 1$ (alors $(U_n)$ n'est pas bornée).
- B est fausse : même exemple.
- C est fausse : $U_n = 0$, $V_n = 1$ ($(V_n)$ converge).

Conclusion : le corrigé officiel retient **A** : c'est juste seulement si, en plus, $(V_n)$ est décroissante. On a alors $U_0 \le U_n \le V_n \le V_0$, donc $(U_n)$ est bornée (et $(V_n)$ aussi).
