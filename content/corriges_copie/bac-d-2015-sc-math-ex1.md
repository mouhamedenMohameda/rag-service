| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | B | C | A | B | B | A |

**1)** On écrit $U_n$ comme une puissance unique, $\dfrac{a^n}{b^n} = \left(\dfrac{a}{b}\right)^n$, puis on cherche une relation $U_{n+1} = qU_n$ (géométrique) ou $U_{n+1} = U_n + r$ (arithmétique).

$U_1 - U_0 = \dfrac{3}{2}$ et $U_2 - U_1 = \dfrac{25}{4} - \dfrac{5}{2} = \dfrac{15}{4}$ : la suite n'est pas arithmétique.

Conclusion : $U_n = \left(\dfrac{5}{2}\right)^n$, donc $U_{n+1} = \dfrac{5}{2}U_n$ : $(U_n)$ est **géométrique** de raison $q = \dfrac{5}{2}$ et de premier terme $U_0 = 1$. **Réponse B.**

**2)** Pour une suite géométrique $U_0q^n$ avec $U_0 > 0$ : si $q > 1$, elle tend vers $+\infty$ ; si $0 < q < 1$, elle tend vers $0$.

Conclusion : $q = \dfrac{5}{2} > 1$ et $U_0 > 0$, donc $\lim\limits_{n \to +\infty} U_n = +\infty$ : la suite est **divergente**. **Réponse C.**

**3)** On étudie le signe de $U_{n+1} - U_n$ en factorisant par $\left(\dfrac{5}{2}\right)^n > 0$.

Conclusion : $U_{n+1} - U_n = \left(\dfrac{5}{2}\right)^n\left(\dfrac{5}{2} - 1\right) = \dfrac{3}{2}\left(\dfrac{5}{2}\right)^n > 0$ : la suite est **croissante**. **Réponse A.**

**4)** La somme des $n + 1$ premiers termes d'une suite géométrique de raison $q \neq 1$ est $U_0\dfrac{q^{n+1} - 1}{q - 1}$ ; ici $q - 1 = \dfrac{3}{2}$, et diviser par $\dfrac{3}{2}$ revient à multiplier par $\dfrac{2}{3}$.

Conclusion : $S_n$ est la somme des $n + 1$ premiers termes d'une suite géométrique de raison $\dfrac{5}{2} \neq 1$ :
$$S_n = U_0 \times \dfrac{q^{n+1} - 1}{q - 1} = \dfrac{\left(\frac{5}{2}\right)^{n+1} - 1}{\frac{3}{2}} = \dfrac{2}{3}\left(\left(\dfrac{5}{2}\right)^{n+1} - 1\right).$$
**Réponse B.**

**5)** On applique $\ln$, fonction croissante, aux deux membres ; comme $\ln\dfrac{5}{2} > 0$, on peut diviser sans changer le sens de l'inégalité. On vérifie ensuite par le calcul.

$\ln 2015 \approx 7{,}608$ et $\ln 2{,}5 \approx 0{,}916$.

Conclusion : $U_n \ge 2015 \iff n\ln\dfrac{5}{2} \ge \ln 2015 \iff n \ge \dfrac{\ln 2015}{\ln 2{,}5} \approx 8{,}30$. Vérification : $2{,}5^8 \approx 1525{,}9 < 2015$ et $2{,}5^9 \approx 3814{,}7 \ge 2015$. Le plus petit entier est $n = 9$. **Réponse B.**

**6)** On utilise $\ln(a^n) = n\ln a$, puis on calcule la différence de deux termes consécutifs.

Conclusion : $V_n = \ln\left(\dfrac{5}{2}\right)^n = n\ln\dfrac{5}{2}$, donc $V_{n+1} - V_n = \ln\dfrac{5}{2}$ : $(V_n)$ est **arithmétique** de raison $\ln\dfrac{5}{2}$. **Réponse A.**
