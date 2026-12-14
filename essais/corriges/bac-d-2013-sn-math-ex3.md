**1. a)** On applique la relation de récurrence $U_{n+1} = 3U_n + 10n - 13$ en remplaçant $n$ successivement par $0$, $1$ et $2$.

Pour $n = 0$ : $U_1 = 3U_0 + 10 \times 0 - 13$. Pour $n = 1$ : $U_2 = 3U_1 + 10 \times 1 - 13$. Pour $n = 2$ : $U_3 = 3U_2 + 10 \times 2 - 13$.

Conclusion : $U_1 = 3 \times 6 + 0 - 13 = 5$, $U_2 = 3 \times 5 + 10 - 13 = 12$, $U_3 = 3 \times 12 + 20 - 13 = 43$.

**b)** Une suite arithmétique a des différences $U_{n+1} - U_n$ constantes ; une suite géométrique a des quotients $\dfrac{U_{n+1}}{U_n}$ constants. Il suffit de trouver deux valeurs différentes.

Conclusion : $U_1 - U_0 = -1$ et $U_2 - U_1 = 7$ : la suite n'est pas arithmétique. $\dfrac{U_1}{U_0} = \dfrac{5}{6}$ et $\dfrac{U_2}{U_1} = \dfrac{12}{5}$ : elle n'est pas géométrique.

**2) a)** Pour montrer que $(V_n)$ est géométrique, on exprime $V_{n+1}$ à l'aide de $U_{n+1}$, on remplace $U_{n+1}$ par la relation de récurrence, puis on fait apparaître $V_n$ en facteur.

$$V_{n+1} = U_{n+1} + 5(n + 1) - 4 = 3U_n + 10n - 13 + 5n + 1 = 3U_n + 15n - 12 = 3(U_n + 5n - 4) = 3V_n.$$

$V_0 = U_0 + 0 - 4 = 6 - 4 = 2$.

Conclusion : $(V_n)$ est géométrique de raison $3$ et de premier terme $V_0 = U_0 - 4 = 2$. Donc $V_n = 2 \times 3^n$.

**b)** On résout l'inéquation $2 \times 3^n \ge 2013$ en comparant avec les puissances de $3$ ; comme $(V_n)$ est croissante (raison $3 > 1$ et $V_0 > 0$), une fois le seuil atteint il reste dépassé.

$V_n \ge 2013 \iff 3^n \ge 1006{,}5$. Or $3^6 = 729$ et $3^7 = 2187$, et $(V_n)$ est croissante.

$V_6 = 2 \times 729 = 1458 < 2013$ et $V_7 = 2 \times 2187 = 4374 \ge 2013$.

Conclusion : c'est donc **à partir du terme $V_7$** ($V_7 = 4374$).

**c)** On isole $U_n$ dans la définition $V_n = U_n + 5n - 4$, puis on remplace $V_n$ par son expression.

Conclusion : $U_n = V_n - 5n + 4 = 2 \times 3^n - 5n + 4$.

**3)** On sépare la somme en trois sommes connues : une somme géométrique $\sum_{k=0}^{n} 3^k = \dfrac{3^{n+1} - 1}{3 - 1}$, la somme des entiers $\sum_{k=0}^{n} k = \dfrac{n(n + 1)}{2}$, et une somme de $n + 1$ constantes.

$$S_n = 2\sum_{k=0}^{n} 3^k - 5\sum_{k=0}^{n} k + 4(n + 1) = 2 \times \dfrac{3^{n+1} - 1}{2} - \dfrac{5n(n + 1)}{2} + 4(n + 1).$$

On regroupe : $-\dfrac{5n^2 + 5n}{2} + 4n + 4 - 1 = 3 + \dfrac{8n - 5n^2 - 5n}{2} = 3 + \dfrac{3n - 5n^2}{2}$.

Conclusion : $S_n = 3^{n+1} - 1 - \dfrac{5n(n + 1)}{2} + 4(n + 1) = 3^{n+1} + 3 + \dfrac{3n - 5n^2}{2}$.

(Vérification : $S_1 = 6 + 5 = 11 = 9 + 3 - 1$.)
