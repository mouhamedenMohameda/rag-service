| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | C | A | A | B | A | C |

**1)** On remplace $u_n$ par son expression dans $v_n$, on sépare la fraction en deux, puis on simplifie par $2$.
$$\dfrac{2^n - 2n}{2n} = \dfrac{2^n}{2n} - \dfrac{2n}{2n} = \dfrac{2^n}{2n} - 1$$

Conclusion : $v_n = 1 + \dfrac{2^n - 2n}{2n} = 1 + \dfrac{2^n}{2n} - 1 = \dfrac{2^n}{2n} = \dfrac{2^{n-1}}{n}$. **Réponse C.**

**2)** Pour le sens de variation, on étudie le signe de $u_{n+1} - u_n$, en utilisant $2^{n+1} = 2 \times 2^n$.
$$2^{n+1} - 2^n = 2^n(2 - 1) = 2^n, \qquad -2(n + 1) + 2n = -2$$

Pour $n \ge 1$, $2^n \ge 2$, donc $2^n - 2 \ge 0$.

Conclusion : $u_{n+1} - u_n = 2^{n+1} - 2(n + 1) - 2^n + 2n = 2^n - 2 \ge 0$ pour $n \ge 1$ (nul seulement pour $n = 1$ : $u_1 = u_2 = 0$, puis $u_3 = 2$, $u_4 = 8$). La suite est **croissante**. **Réponse A.**

**3)** On sépare la somme en deux sommes connues : une somme géométrique de raison $2$ (premier terme $2$, $n$ termes) et la somme des $n$ premiers entiers.
$$1 + q + \dots + q^{n-1} = \dfrac{q^n - 1}{q - 1}, \qquad 1 + 2 + \dots + n = \dfrac{n(n + 1)}{2}$$

Conclusion : $S_n = (2 + 2^2 + \dots + 2^n) - 2(1 + 2 + \dots + n) = 2 \times \dfrac{2^n - 1}{2 - 1} - 2 \times \dfrac{n(n + 1)}{2} = 2^{n+1} - 2 - n^2 - n$.

Donc $S_n = 2^{n+1} - n^2 - n - 2$ (vérification : $S_1 = u_1 = 0$ et $2^2 - 1 - 1 - 2 = 0$). **Réponse A.**

**4)** On écrit $v_n$ pour faire apparaître le quotient $\dfrac{2^n}{n}$ et on utilise les croissances comparées : l'exponentielle l'emporte sur $n$.
$$2^{n-1} = \dfrac{2^n}{2}, \qquad 2^n = e^{n\ln 2} \text{ avec } \ln 2 > 0$$

Conclusion : $v_n = \dfrac{2^{n-1}}{n} = \dfrac{1}{2} \times \dfrac{2^n}{n}$ et, par croissances comparées, $\lim\limits_{n \to +\infty} \dfrac{2^n}{n} = +\infty$ (car $\dfrac{2^n}{n} = \dfrac{e^{n\ln 2}}{n}$). La suite $(v_n)$ est **divergente**. **Réponse B.**

**5)** On simplifie $n v_n$ grâce à la question 1, on applique $\ln a^k = k\ln a$, puis on calcule la différence de deux termes consécutifs.
$$n v_n = n \times \dfrac{2^{n-1}}{n} = 2^{n-1}, \qquad w_{n+1} - w_n = n\ln 2 - (n - 1)\ln 2$$

Conclusion : $n v_n = 2^{n-1}$, donc $w_n = \ln 2^{n-1} = (n - 1)\ln 2$ et $w_{n+1} - w_n = \ln 2$ : $(w_n)$ est **arithmétique** de raison $\ln 2$ (elle tend vers $+\infty$, elle n'est pas convergente). **Réponse A.**

**6)** On regroupe la somme de logarithmes en un seul logarithme ($\ln a + \ln b = \ln(ab)$), puis on utilise $e^{\ln X} = X$.
$$1 \times 2 \times 3 \times 4 \times 5 = 120$$

Conclusion : $\ln 1 + \ln 2 + \dots + \ln n = \ln(1 \times 2 \times \dots \times n) = \ln(n!)$, donc $e^{\ln(n!)} = n! = 120$. Or $5! = 120$ : $n = 5$. **Réponse C.**
