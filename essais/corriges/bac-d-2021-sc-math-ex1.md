| Question | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Réponse | C | A | B | A | A |

**1)** On applique la relation de récurrence deux fois : avec $n = 0$ pour obtenir $u_1$, puis avec $n = 1$ pour obtenir $u_2$.
$$n = 0 : \dfrac{0 + 2}{0 + 2} = 1 \text{ et } \dfrac{0}{2} = 0, \qquad n = 1 : \dfrac{1 + 2}{2 + 2} = \dfrac{3}{4} \text{ et } \dfrac{1}{4}$$

Conclusion : $u_1 = \dfrac{2}{2}u_0 + 0 = 2$, puis $u_2 = \dfrac{3}{4}u_1 + \dfrac{1}{4} = \dfrac{6}{4} + \dfrac{1}{4} = \dfrac{7}{4}$. **Réponse C.**

**2)** On raisonne par récurrence : initialisation au rang $0$, puis hérédité en regardant le signe de chaque terme de la relation.
$$n \geq 0 \Rightarrow \dfrac{n + 2}{2n + 2} > 0 \text{ et } \dfrac{n}{2n + 2} \geq 0$$

Conclusion : par récurrence : $u_0 = 2 > 0$ et, si $u_n > 0$, alors $u_{n+1} = \dfrac{n + 2}{2n + 2}u_n + \dfrac{n}{2n + 2} > 0$ (somme d'un terme strictement positif et d'un terme positif). La suite est **positive**. **Réponse A.**

**3)** On écrit $1 = \dfrac{2n + 2}{2n + 2}$ pour tout mettre au même dénominateur, puis on factorise le numérateur par $(n + 2)$.
$$n - (2n + 2) = -n - 2 = -(n + 2)$$

Conclusion : $u_{n+1} - 1 = \dfrac{(n + 2)u_n + n - (2n + 2)}{2n + 2} = \dfrac{(n + 2)u_n - (n + 2)}{2n + 2} = \dfrac{(n + 2)(u_n - 1)}{2n + 2}$. **Réponse B.**

**4)** On exprime $v_{n+1}$ en fonction de $v_n$ grâce au résultat de la question 3, en simplifiant par $(n + 2)$ et en écrivant $2n + 2 = 2(n + 1)$.
$$v_{n+1} = \dfrac{u_{n+1} - 1}{(n + 1) + 1}$$

Conclusion : $v_{n+1} = \dfrac{u_{n+1} - 1}{n + 2} = \dfrac{(n + 2)(u_n - 1)}{(2n + 2)(n + 2)} = \dfrac{u_n - 1}{2(n + 1)} = \dfrac{1}{2}v_n$. $(v_n)$ est **géométrique** de raison $\dfrac{1}{2}$. **Réponse A.**

**5)** Le terme général d'une suite géométrique est $v_n = v_0 \times q^n$ : on calcule $v_0$, puis on vérifie avec $u_2$ trouvé à la question 1.
$$\dfrac{7}{4} - 1 = \dfrac{3}{4}, \qquad \dfrac{3}{4} \div 3 = \dfrac{1}{4} = \left(\dfrac{1}{2}\right)^2$$

Conclusion : $v_0 = \dfrac{u_0 - 1}{1} = 1$, donc $v_n = \left(\dfrac{1}{2}\right)^n = \dfrac{1}{2^n}$ (vérification : $v_2 = \dfrac{7/4 - 1}{3} = \dfrac{1}{4}$). **Réponse A.**
