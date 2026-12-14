| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | B | A | C | A | B | A |

$u_0 = 1$ et $u_{n+1} = \dfrac{1}{e}\sqrt{u_n}$, donc tous les $u_n$ sont strictement positifs (le logarithme est défini).

**1)** On applique deux fois la relation de récurrence, en écrivant $\dfrac{1}{e} = e^{-1}$ et $\sqrt{e^{-1}} = e^{-\frac{1}{2}}$, puis on utilise $e^a \times e^b = e^{a + b}$.
$$-1 - \dfrac{1}{2} = -\dfrac{3}{2}, \qquad e^{-\frac{3}{2}} = \left(e^{-1}\right)^{\frac{3}{2}}$$

Conclusion : $u_1 = \dfrac{1}{e}\sqrt{1} = e^{-1}$, puis $u_2 = \dfrac{1}{e}\sqrt{e^{-1}} = e^{-1}e^{-1/2} = e^{-3/2} = \left(\dfrac{1}{e}\right)^{3/2}$. **Réponse B.**

**2)** On applique la définition $v_n = \ln(u_n)$ avec la valeur $u_1 = e^{-1}$ trouvée à la question 1, et $\ln(e^a) = a$.

Conclusion : $v_1 = \ln(u_1) = \ln e^{-1} = -1$. **Réponse A.**

**3)** On utilise $\ln(ab) = \ln a + \ln b$, puis $\ln\sqrt{u} = \dfrac{1}{2}\ln u$ et $\ln\dfrac{1}{e} = -1$.
$$\ln\sqrt{u_n} = \ln\left(u_n^{\frac{1}{2}}\right) = \dfrac{1}{2}v_n$$

Conclusion : $v_{n+1} = \ln\left(\dfrac{1}{e}\sqrt{u_n}\right) = \ln\dfrac{1}{e} + \dfrac{1}{2}\ln u_n = \dfrac{1}{2}v_n - 1$. **Réponse C.**

**4)** On exprime $w_{n+1}$ avec la relation de la question 3, puis on factorise par $\dfrac{1}{2}$ pour retrouver $w_n$.
$$-1 + 2 = 1, \qquad \dfrac{1}{2} \times 2 = 1$$

Conclusion : $w_{n+1} = v_{n+1} + 2 = \dfrac{1}{2}v_n + 1 = \dfrac{1}{2}(v_n + 2) = \dfrac{1}{2}w_n$ : $(w_n)$ est **géométrique** de raison $\dfrac{1}{2}$. **Réponse A.**

**5)** Le terme général est $w_n = w_0 \times q^n$. On calcule $w_0$, puis on écrit $2 = \left(\dfrac{1}{2}\right)^{-1}$ pour regrouper les puissances.
$$2 \times \left(\dfrac{1}{2}\right)^n = \left(\dfrac{1}{2}\right)^{-1} \times \left(\dfrac{1}{2}\right)^n = \left(\dfrac{1}{2}\right)^{n - 1}$$

Conclusion : $w_0 = v_0 + 2 = \ln 1 + 2 = 2$, donc $w_n = 2\left(\dfrac{1}{2}\right)^n = \left(\dfrac{1}{2}\right)^{n-1}$. **Réponse B.**

**6)** On remonte de $w_n$ à $v_n$, puis de $v_n = \ln(u_n)$ à $u_n = e^{v_n}$, en utilisant $e^{a + b} = e^a \times e^b$.
$$e^{-2} = \dfrac{1}{e^2}$$

Conclusion : $v_n = w_n - 2 = \left(\dfrac{1}{2}\right)^{n-1} - 2$, donc $u_n = e^{v_n} = e^{-2}\,e^{\left(\frac{1}{2}\right)^{n-1}} = \dfrac{1}{e^2}\,e^{\left(\frac{1}{2}\right)^{n-1}}$. **Réponse A** (seule réponse lisible dans le recueil, conforme à ce calcul).
