| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | C | C | B | A | A | A |

**1)** On applique la relation de récurrence avec $n = 0$ (pour $u_2$), puis avec $n = 1$ (pour $u_3$).
$$\dfrac{2}{9}u_0 = 0, \qquad \dfrac{2}{9}u_1 = \dfrac{4}{9}, \qquad 2 = \dfrac{18}{9}$$

Conclusion : $u_2 = u_1 - \dfrac{2}{9}u_0 = 2$, puis $u_3 = u_2 - \dfrac{2}{9}u_1 = 2 - \dfrac{4}{9} = \dfrac{14}{9}$. **Réponse C.**

**2)** Pour montrer qu'une suite n'est pas monotone, il suffit de trouver une hausse et une baisse entre des termes consécutifs : on compare les premiers termes calculés.
$$u_1 - u_0 = 2 > 0, \qquad u_3 - u_2 = -\dfrac{4}{9} < 0$$

Conclusion : $u_0 = 0 < u_1 = 2$, puis $u_2 = 2$ et $u_3 = \dfrac{14}{9} < u_2$ : la suite monte puis descend, elle est **non monotone**. **Réponse C.**

**3)** On écrit $v_{n+1}$ avec la définition, on remplace $u_{n+2}$ par la relation de récurrence, puis on factorise par $\dfrac{2}{3}$ pour retrouver $v_n$.
$$1 - \dfrac{1}{3} = \dfrac{2}{3}, \qquad \dfrac{2}{3} \times \dfrac{1}{3} = \dfrac{2}{9}$$

Conclusion : $v_{n+1} = u_{n+2} - \dfrac{1}{3}u_{n+1} = u_{n+1} - \dfrac{2}{9}u_n - \dfrac{1}{3}u_{n+1} = \dfrac{2}{3}u_{n+1} - \dfrac{2}{9}u_n = \dfrac{2}{3}\left(u_{n+1} - \dfrac{1}{3}u_n\right) = \dfrac{2}{3}v_n$.

$(v_n)$ est **géométrique** de raison $\dfrac{2}{3}$. **Réponse B.**

**4)** Le terme général d'une suite géométrique est $v_n = v_0 \times q^n$ ; on calcule $v_0$ avec la définition.
$$v_0 = 2 - \dfrac{1}{3} \times 0$$

Conclusion : $v_0 = u_1 - \dfrac{1}{3}u_0 = 2$, donc $v_n = 2 \times \left(\dfrac{2}{3}\right)^n$. **Réponse A.**

**5)** On applique la formule de la somme des termes d'une suite géométrique ; de $v_0$ à $v_n$, il y a $n + 1$ termes. Puis on écrit $\left(\dfrac{2}{3}\right)^{n+1} = \dfrac{2}{3}\left(\dfrac{2}{3}\right)^n$.
$$1 - \dfrac{2}{3} = \dfrac{1}{3}, \qquad 2 \div \dfrac{1}{3} = 6, \qquad 6 \times \dfrac{2}{3} = 4$$

Conclusion : $S_n = v_0 \times \dfrac{1 - \left(\frac{2}{3}\right)^{n+1}}{1 - \frac{2}{3}} = 6\left(1 - \left(\dfrac{2}{3}\right)^{n+1}\right) = 6 - 6 \times \dfrac{2}{3}\left(\dfrac{2}{3}\right)^n = 6 - 4 \times \left(\dfrac{2}{3}\right)^n$. **Réponse A.**

**6)** On utilise la limite de $q^n$ quand $-1 < q < 1$, qui vaut $0$.

Conclusion : $0 < \dfrac{2}{3} < 1$, donc $\lim\limits_{n \to +\infty} \left(\dfrac{2}{3}\right)^n = 0$ et $(v_n)$ **converge vers $0$**. **Réponse A.**
