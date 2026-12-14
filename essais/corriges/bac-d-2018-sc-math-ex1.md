| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | B | C | B | C | A | A |

**1)** On exprime $v_{n+1}$ à l'aide de la définition de $u_{n+1}$, puis on cherche à faire apparaître $v_n = u_n - 2n$ : si $v_{n+1} = q\,v_n$, la suite est géométrique.
$$-2(n + 1) = -2n - 2, \qquad \dfrac{1}{2}u_n - n = \dfrac{1}{2}(u_n - 2n)$$

Conclusion : $v_{n+1} = u_{n+1} - 2(n + 1) = \dfrac{1}{2}u_n + n + 2 - 2n - 2 = \dfrac{1}{2}u_n - n = \dfrac{1}{2}(u_n - 2n) = \dfrac{1}{2}v_n$.

$(v_n)$ est **géométrique** de raison $\dfrac{1}{2}$, de premier terme $v_0 = u_0 - 0 = 1$. **Réponse B.**

**2)** Pour une suite géométrique de raison $q$, on a $v_n = v_0 \times q^n$ ; on utilise $v_0 = 1$ et $q = \dfrac{1}{2}$.

Conclusion : $v_n = v_0 \times \left(\dfrac{1}{2}\right)^n = \left(\dfrac{1}{2}\right)^n$. **Réponse C.**

**3)** On applique les propriétés du logarithme : $\ln(a^n) = n\ln a$ et $\ln\dfrac{1}{2} = -\ln 2$.

Conclusion : $w_n = \ln\left(\dfrac{1}{2}\right)^n = n\ln\dfrac{1}{2} = -n\ln 2$. **Réponse B.**

**4)** $w_{n+1} - w_n = -\ln 2$ est constant : la suite est arithmétique. Le signe de la raison donne sa limite.
$$\ln 2 \approx 0{,}69 > 0, \qquad -n\ln 2 \to -\infty$$

Conclusion : $(w_n)$ est arithmétique de raison $-\ln 2 < 0$ : $\lim\limits_{n \to +\infty} w_n = -\infty$. Elle n'est ni bornée ni convergente : elle est **divergente**. **Réponse C.**

**5)** On met $-\ln 2$ en facteur et on utilise la somme des premiers entiers.
$$0 + 1 + 2 + \dots + n = \dfrac{n(n + 1)}{2}$$

Conclusion : $S_n = -\ln 2\,(0 + 1 + 2 + \dots + n) = -\ln 2 \times \dfrac{n(n + 1)}{2} = \dfrac{-(n^2 + n)\ln 2}{2}$. **Réponse A.**

**6)** On écrit chaque $v_k$ comme une exponentielle ($v_k > 0$, donc $v_k = e^{\ln v_k} = e^{w_k}$), puis on utilise $e^a \times e^b = e^{a + b}$ pour transformer le produit en somme.

Conclusion : tous les $v_k$ sont strictement positifs et $v_k = e^{w_k}$, donc $P_n = e^{w_0} \times e^{w_1} \times \dots \times e^{w_n} = e^{w_0 + w_1 + \dots + w_n} = e^{S_n} = e^{\frac{-(n^2 + n)\ln 2}{2}}$. **Réponse A.**
