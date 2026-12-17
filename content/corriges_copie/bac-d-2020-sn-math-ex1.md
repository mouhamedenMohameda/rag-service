| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | B | A | B | A | B | B |

Pour $n \ge 1$ : $u_n = \dfrac{n}{n(2n + 1)} = \dfrac{1}{2n + 1}$.

**1)** On simplifie d'abord $u_n$ en factorisant le dénominateur par $n$ (possible car $n \neq 0$), puis on prend l'inverse.
$$2n^2 + n = n(2n + 1), \qquad x_n = \dfrac{1}{u_n}, \qquad x_5 = 2 \times 5 + 1$$

Conclusion : $x_n = \dfrac{1}{u_n} = 2n + 1$, donc $x_5 = 11$. **Réponse B.**

**2)** Le dénominateur de $u_n = \dfrac{1}{2n + 1}$ tend vers l'infini, donc l'inverse tend vers $0$.

Conclusion : $\lim\limits_{n \to +\infty} (2n + 1) = +\infty$, donc $\lim\limits_{n \to +\infty} u_n = 0$. **Réponse A.**

**3)** On étudie le signe de $v_{n+1} - v_n$ en factorisant par $\left(\dfrac{1}{3}\right)^n$, qui est strictement positif.
$$v_{n+1} = \left(\dfrac{1}{3}\right)^n \times \dfrac{1}{3}, \qquad \dfrac{1}{3} - 1 = -\dfrac{2}{3} < 0$$

Conclusion : $(v_n)$ est géométrique de raison $\dfrac{1}{3}$, avec $0 < \dfrac{1}{3} < 1$ et des termes positifs : $v_{n+1} - v_n = \left(\dfrac{1}{3}\right)^n\left(\dfrac{1}{3} - 1\right) < 0$. Elle est **décroissante**. **Réponse B.**

**4)** On calcule la différence de deux termes consécutifs : si elle est constante, la suite est arithmétique.
$$x_{n+1} - x_n = \big(2(n + 1) + 1\big) - (2n + 1) = 2n + 3 - 2n - 1$$

Conclusion : $x_{n+1} - x_n = 2$ : $(x_n)$ est **arithmétique** de raison $2$ (elle tend vers $+\infty$, elle n'est pas convergente). **Réponse A.**

**5)** On utilise la propriété $\ln(a^n) = n\ln a$, puis $\ln\dfrac{1}{a} = -\ln a$.

Conclusion : $y_n = \ln\left(\dfrac{1}{3}\right)^n = n\ln\dfrac{1}{3} = -n\ln 3$. **Réponse B.**

**6)** On applique la formule de la somme de termes consécutifs d'une suite géométrique : premier terme $\times \dfrac{1 - q^{\text{nombre de termes}}}{1 - q}$. Ici il y a $n$ termes, de $v_1$ à $v_n$.
$$1 - \dfrac{1}{3} = \dfrac{2}{3}, \qquad \dfrac{1}{3} \div \dfrac{2}{3} = \dfrac{1}{2}$$

Conclusion : somme de $n$ termes d'une suite géométrique de premier terme $v_1 = \dfrac{1}{3}$ et de raison $\dfrac{1}{3}$ :
$$v_1 + \dots + v_n = \dfrac{1}{3} \times \dfrac{1 - \left(\frac{1}{3}\right)^n}{1 - \frac{1}{3}} = \dfrac{1}{2}\left(1 - \left(\dfrac{1}{3}\right)^n\right).$$
**Réponse B.**
