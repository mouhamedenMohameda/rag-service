| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | C | B | A | B | C | B |

$u_n = 2 - n$, $w_n = e^{u_n} = e^{2 - n} = e^2\left(\dfrac{1}{e}\right)^n$, $v_n = \dfrac{3^n}{e}$ et $x_n = \ln v_n$.

**1)** On calcule d'abord $u_2$ en remplaçant $n$ par $2$, puis on applique l'exponentielle, avec $e^0 = 1$.
$$u_2 = 2 - 2 = 0$$

Conclusion : $u_2 = 0$, donc $w_2 = e^0 = 1$. **Réponse C.**

**2)** On calcule $v_2$, puis on utilise les propriétés du logarithme : $\ln\dfrac{a}{b} = \ln a - \ln b$, $\ln 9 = \ln 3^2 = 2\ln 3$ et $\ln e = 1$.
$$v_2 = \dfrac{1}{e} \times 3^2 = \dfrac{9}{e}$$

Conclusion : $v_2 = \dfrac{9}{e}$, donc $x_2 = \ln 9 - \ln e = 2\ln 3 - 1$. **Réponse B.**

**3)** Pour montrer qu'une suite à termes non nuls est géométrique, on calcule le quotient $\dfrac{w_{n+1}}{w_n}$ et on vérifie qu'il est constant, avec $\dfrac{e^a}{e^b} = e^{a - b}$.
$$u_{n+1} - u_n = \big(2 - (n + 1)\big) - (2 - n) = -1$$

Conclusion : $\dfrac{w_{n+1}}{w_n} = e^{u_{n+1} - u_n} = e^{-1} = \dfrac{1}{e}$ : $(w_n)$ est géométrique de raison $\dfrac{1}{e}$. **Réponse A.**

**4)** Le logarithme transforme le produit $\dfrac{1}{e} \times 3^n$ en somme, avec $\ln\dfrac{1}{e} = -1$ et $\ln 3^n = n\ln 3$.
$$\ln(ab) = \ln a + \ln b$$

Conclusion : $x_n = \ln\dfrac{1}{e} + \ln 3^n = n\ln 3 - 1$. **Réponse B.**

**5)** On exprime $u_{n+1}$ en fonction de $u_n$ : d'après le calcul du 3), $u_{n+1} = u_n - 1$. On remplace ensuite dans $w_{n+1} = e^{u_{n+1}}$.
$$u_{n+1} - u_n = -1$$

Conclusion : $u_{n+1} = 2 - (n + 1) = 1 - n = -1 + (2 - n) = -1 + u_n$, donc $w_{n+1} = e^{u_{n+1}} = e^{-1 + u_n}$. **Réponse C.**

**6)** On applique la formule de la somme de termes consécutifs d'une suite géométrique : premier terme $\times \dfrac{1 - q^{\text{nombre de termes}}}{1 - q}$. Comme $0 < q < 1$, $q^n \to 0$.
$$w_1 = e^{2 - 1} = e, \qquad \dfrac{e}{1 - \frac{1}{e}} = \dfrac{e}{\frac{e - 1}{e}} = \dfrac{e^2}{e - 1}$$

Conclusion : $S_n = w_1 + \dots + w_n$ est la somme des $n$ premiers termes d'une suite géométrique de premier terme $w_1 = e$ et de raison $\dfrac{1}{e} \in\, ]0;1[$ :
$$S_n = e \times \dfrac{1 - \left(\frac{1}{e}\right)^n}{1 - \frac{1}{e}} \xrightarrow[n \to +\infty]{} \dfrac{e}{1 - \frac{1}{e}} = \dfrac{e^2}{e - 1}.$$
**Réponse B.**
