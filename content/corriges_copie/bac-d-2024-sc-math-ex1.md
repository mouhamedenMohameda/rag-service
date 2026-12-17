| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | A | B | A | B | C | A |

$U_n = \left(\dfrac{2}{3}\right)^n$ est géométrique de raison $\dfrac{2}{3}$ et de premier terme $1$.

**1)** Une puissance d'un nombre strictement positif est strictement positive. Pour une suite géométrique de raison $q \in ]0;1[$ et de premier terme positif, la suite décroît et tend vers $0$.
$$0 < \dfrac{2}{3} < 1 \Rightarrow \lim\limits_{n \to +\infty} \left(\dfrac{2}{3}\right)^n = 0$$

Conclusion : tous les termes sont strictement positifs : la suite est **positive** ; elle est décroissante (raison dans $]0;1[$) et converge vers $0$, donc elle n'est ni croissante ni divergente. **Réponse A.**

**2)** On utilise $\ln(a^n) = n\ln a$, puis $\ln\dfrac{a}{b} = \ln a - \ln b$.
$$U_2 = \left(\dfrac{2}{3}\right)^2 = \dfrac{4}{9}$$

Conclusion : $V_2 = \ln(U_2) = \ln\left[\left(\dfrac{2}{3}\right)^2\right] = 2\ln\dfrac{2}{3} = 2(\ln 2 - \ln 3)$. **Réponse B.**

**3)** On applique la définition $W_1 = U_2 - U_1$ et on réduit au même dénominateur $9$.
$$U_1 = \dfrac{2}{3} = \dfrac{6}{9}, \qquad U_2 = \dfrac{4}{9}$$

Conclusion : $W_1 = U_2 - U_1 = \dfrac{4}{9} - \dfrac{2}{3} = -\dfrac{2}{9}$. **Réponse A.**

**4)** On écrit $V_n$ avec $\ln(a^n) = n\ln a$, puis on calcule la différence de deux termes consécutifs : si elle est constante, la suite est arithmétique.
$$V_{n+1} - V_n = (n + 1)\ln\dfrac{2}{3} - n\ln\dfrac{2}{3}$$

Conclusion : $V_n = n\ln\dfrac{2}{3}$, donc $V_{n+1} - V_n = \ln\dfrac{2}{3}$ : $(V_n)$ est **arithmétique**. **Réponse B.**

**5)** On écrit $U_{n+1} = \dfrac{2}{3}U_n$, puis on factorise par $U_n$.
$$\dfrac{2}{3} - 1 = -\dfrac{1}{3}$$

Conclusion : $W_n = U_{n+1} - U_n = U_n\left(\dfrac{2}{3} - 1\right) = -\dfrac{1}{3}U_n$. **Réponse C.**

**6)** On factorise par $\ln\dfrac{2}{3}$ et on utilise la somme des premiers entiers $0 + 1 + \dots + n = \dfrac{n(n + 1)}{2}$.
$$V_k = k\ln\dfrac{2}{3}$$

Conclusion : $V_0 + V_1 + \dots + V_n = \ln\dfrac{2}{3} \times (0 + 1 + \dots + n) = \ln\left(\dfrac{2}{3}\right)\dfrac{n(n + 1)}{2}$. **Réponse A.**
