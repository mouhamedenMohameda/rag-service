**1)** On traduit l'énoncé minute par minute : retirer $20\,\%$ revient à multiplier par $1 - 0{,}2 = 0{,}8$, puis on ajoute le millilitre injecté. On part de la dose initiale.
$$0{,}8 \times 10 = 8, \qquad 0{,}8 \times 9 = 7{,}2$$

Conclusion : $u_0 = 10$. En une minute, $20\,\%$ du médicament est éliminé (il en reste $80\,\%$) puis la machine en injecte $1$ ml :

$u_1 = 0{,}8 \times 10 + 1 = 9$ et $u_2 = 0{,}8 \times 9 + 1 = 8{,}2$.

**Au bout de 2 minutes, il y a $8{,}2$ ml de médicament dans le sang.**

**2)** On généralise le raisonnement de la question 1 entre deux minutes consécutives : une diminution de $20\,\%$ correspond au coefficient multiplicateur $0{,}8$.
$$u_n - 0{,}2u_n = 0{,}8u_n$$

Conclusion : entre la minute $n$ et la minute $n + 1$, il reste $80\,\%$ de la quantité $u_n$, soit $0{,}8u_n$, auxquels s'ajoute $1$ ml injecté : $u_{n+1} = 0{,}8u_n + 1$.

**3. a)** On exprime $v_{n+1}$ en fonction de $u_n$ avec la relation du 2), puis on factorise par $0{,}8$ pour retrouver $v_n$.
$$1 - 5 = -4, \qquad 0{,}8 \times 5 = 4$$

Conclusion : $v_{n+1} = u_{n+1} - 5 = 0{,}8u_n + 1 - 5 = 0{,}8u_n - 4 = 0{,}8(u_n - 5) = 0{,}8v_n$.

**$(v_n)$ est géométrique de raison $0{,}8$ et de premier terme $v_0 = u_0 - 5 = 5$.**

**b)** Le terme général d'une suite géométrique est $v_n = v_0 \times q^n$ ; on revient ensuite à $u_n$ avec $u_n = v_n + 5$.
$$0{,}8^2 = 0{,}64$$

Conclusion : $v_n = 5 \times 0{,}8^n$, donc $u_n = v_n + 5 = 5 + 5 \times 0{,}8^n$.

(Vérification : $u_2 = 5 + 5 \times 0{,}64 = 8{,}2$.)

**c)** On utilise la limite de $q^n$ quand $0 < q < 1$, qui vaut $0$. Comme $5 \times 0{,}8^n > 0$ et diminue, $u_n$ reste au-dessus de $5$ en décroissant.
$$\lim\limits_{n \to +\infty} 5 \times 0{,}8^n = 0$$

Conclusion : $0 < 0{,}8 < 1$, donc $\lim\limits_{n \to +\infty} 0{,}8^n = 0$ et $\lim\limits_{n \to +\infty} u_n = 5$.

**Interprétation :** à long terme, la quantité de médicament dans le sang se stabilise autour de $5$ ml (en restant au-dessus de $5$ ml, en décroissant).
