| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | C | A | B | A | B | C |

**1)** On remplace $n$ par $2$ dans l'exposant $\dfrac{n}{2} + 1$.
$$\dfrac{2}{2} + 1 = 2$$

Conclusion : $u_2 = e^{\frac{2}{2} + 1} = e^2$. **Réponse C.**

**2)** Les termes sont strictement positifs : on calcule le quotient de deux termes consécutifs avec $\dfrac{e^a}{e^b} = e^{a - b}$. S'il est constant, la suite est géométrique.
$$\dfrac{n + 1}{2} - \dfrac{n}{2} = \dfrac{1}{2}, \qquad e^{\frac{1}{2}} = \sqrt{e}$$

Conclusion : $\dfrac{u_{n+1}}{u_n} = e^{\frac{n+1}{2} + 1 - \frac{n}{2} - 1} = e^{\frac{1}{2}}$ : $(u_n)$ est **géométrique** de raison $\sqrt{e}$ (et, comme $\sqrt{e} > 1$, elle tend vers $+\infty$ : elle n'est pas convergente). **Réponse A.**

**3)** On utilise $(e^a)^2 = e^{2a}$, puis $\ln(e^b) = b$.
$$(u_n)^2 = e^{2\left(\frac{n}{2} + 1\right)} = e^{n + 2}$$

Conclusion : $v_n = \ln\left(e^{n + 2}\right) = n + 2$. **Réponse B.**

**4)** Une suite géométrique à termes strictement positifs est croissante lorsque sa raison est supérieure à $1$ : $u_{n+1} = \sqrt{e}\,u_n > u_n$.
$$e > 1 \Rightarrow \sqrt{e} > 1$$

Conclusion : raison $\sqrt{e} > 1$ et termes strictement positifs : $(u_n)$ est **croissante**. **Réponse A.**

**5)** $v_{n+1} - v_n = 1$ : la suite est arithmétique. La somme de termes consécutifs d'une suite arithmétique vaut nombre de termes $\times \dfrac{\text{premier} + \text{dernier}}{2}$ ; de $v_0$ à $v_n$, il y a $n + 1$ termes.
$$v_0 = 2, \qquad v_n = n + 2, \qquad v_0 + v_n = n + 4$$

Conclusion : $(v_n)$ est arithmétique de raison $1$ et de premier terme $2$ : $v_0 + \dots + v_n = (n + 1) \times \dfrac{v_0 + v_n}{2} = \dfrac{(n + 1)(n + 4)}{2}$. **Réponse B.**

**6)** On utilise $e^a \times e^b \times e^c = e^{a + b + c}$ : on additionne les trois exposants $\dfrac{n}{2} + 1$, ce qui donne trois fois $1$.
$$2021 + 2022 + 2023 = 6066, \qquad \dfrac{6066}{2} = 3033$$

Conclusion : $u_{2021} \times u_{2022} \times u_{2023} = e^{\frac{2021 + 2022 + 2023}{2} + 3} = e^{\frac{6066}{2} + 3} = e^{3033 + 3} = e^{3036}$. **Réponse C.**
