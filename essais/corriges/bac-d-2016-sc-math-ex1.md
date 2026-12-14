| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | A | B | C | C | B | C |

**1)** Une suite de la forme $q^n$ est géométrique de raison $q$ ; si $0 < q < 1$, elle est décroissante et tend vers $0$. On compare donc $\dfrac{e}{4}$ à $1$, sachant que $e \approx 2{,}718$.

$q = \dfrac{e}{4} \approx \dfrac{2{,}718}{4} \approx 0{,}68$.

Conclusion : $\left(\dfrac{e}{4}\right)^n$ est une suite géométrique de premier terme $1$ et de raison $q = \dfrac{e}{4} \approx 0{,}68$, avec $0 < q < 1$ : elle est **décroissante** (et converge vers $0$, elle n'est donc pas divergente). **Réponse A.**

**2)** On encadre $\lvert u_n - 3 \rvert$ entre $0$ et une suite qui tend vers $0$, puis on applique le théorème des gendarmes : $u_n - 3 \to 0$ signifie $u_n \to 3$.

Conclusion : $\lim\limits_{n \to +\infty} \left(\dfrac{1}{2}\right)^n = 0$ car $0 < \dfrac{1}{2} < 1$. Comme $0 \le \lvert u_n - 3 \rvert \le \left(\dfrac{1}{2}\right)^n$, le théorème des gendarmes donne $\lim\limits_{n \to +\infty} \lvert u_n - 3 \rvert = 0$, donc $\lim\limits_{n \to +\infty} u_n = 3$. **Réponse B.**

**3)** La somme des termes d'une suite géométrique vaut premier terme $\times \dfrac{q^{\text{nombre de termes}} - 1}{q - 1}$. Les exposants vont de $0$ à $2015$ : il y a $2016$ termes.

Conclusion : somme de $2016$ termes d'une suite géométrique de premier terme $1$ et de raison $2$ : $s = \dfrac{2^{2016} - 1}{2 - 1} = 2^{2016} - 1$. **Réponse C.**

**4)** Pour une suite arithmétique, $v_p = v_q + (p - q)r$. On l'applique d'abord entre $v_3$ et $v_5$ pour trouver $r$, puis entre $v_0$ et $v_3$.

Conclusion : $v_5 = v_3 + 2r$, donc $-6 = 0 + 2r$ et $r = -3$. Puis $v_3 = v_0 + 3r$, donc $v_0 = v_3 - 3r = 0 + 9 = 9$. **Réponse C.**

**5)** C'est un théorème du cours sur les suites monotones.

Conclusion : théorème : toute suite croissante et majorée est **convergente**. **Réponse B.**

**6)** On calcule la limite de la borne supérieure par composition, puis on applique le théorème des gendarmes avec la borne inférieure $0$.

Conclusion : $\lim\limits_{n \to +\infty} \left(1 + \dfrac{2}{n}\right) = 1$ et $\ln 1 = 0$, donc $\lim\limits_{n \to +\infty} \ln\left(1 + \dfrac{2}{n}\right) = 0$. Par le théorème des gendarmes, $\lim\limits_{n \to +\infty} w_n = 0$. **Réponse C.**
