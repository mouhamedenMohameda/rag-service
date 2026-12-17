**1. a)** On remplace $n$ par $2$, $3$, $4$, $5$ dans $U_n = \dfrac{n^2}{2^n}$.

Conclusion : $U_2 = \dfrac{4}{4} = 1$, $U_3 = \dfrac{9}{8}$, $U_4 = \dfrac{16}{16} = 1$, $U_5 = \dfrac{25}{32}$.

**b)** Pour montrer qu'une propriété est fausse, un contre-exemple suffit : on utilise les termes calculés au a). Une suite arithmétique a des différences constantes, une suite géométrique des quotients constants.

$n^2 > 0$ et $2^n > 0$, donc $U_n > 0$.

$U_2 < U_3$ et $U_3 > U_4$ : la suite n'est ni croissante ni décroissante, elle est **non monotone**.

$U_3 - U_2 = \dfrac{1}{8}$ et $U_4 - U_3 = -\dfrac{1}{8}$ : elle n'est pas arithmétique.

$\dfrac{U_3}{U_2} = \dfrac{9}{8}$ et $\dfrac{U_4}{U_3} = \dfrac{8}{9}$ : elle n'est pas géométrique.

Conclusion : $(U_n)$ est positive, non monotone, ni arithmétique ni géométrique.

**2. a)** On divise $U_{n+1}$ par $U_n$ en utilisant $\dfrac{2^n}{2^{n+1}} = \dfrac{1}{2}$.

Conclusion : $\dfrac{U_{n+1}}{U_n} = \dfrac{(n + 1)^2}{2^{n+1}} \times \dfrac{2^n}{n^2} = \dfrac{1}{2}\left(\dfrac{n + 1}{n}\right)^2$.

**b)** On encadre $\dfrac{n + 1}{n} = 1 + \dfrac{1}{n}$ pour $n \ge 5$, puis on élève au carré (nombres positifs) et on multiplie par $\dfrac{1}{2}$.

Pour $n \ge 5$ : $0 < \dfrac{1}{n} \le \dfrac{1}{5}$, donc $1 < \dfrac{n + 1}{n} = 1 + \dfrac{1}{n} \le \dfrac{6}{5}$. En élevant au carré :
$$0 < \dfrac{U_{n+1}}{U_n} \le \dfrac{1}{2} \times \dfrac{36}{25} = \dfrac{18}{25} \le \dfrac{3}{4}.$$

Conclusion : comme $\dfrac{18}{25} = 0{,}72 \le 0{,}75$, on a $0 < \dfrac{U_{n+1}}{U_n} \le \dfrac{3}{4}$ pour tout $n \ge 5$.

**3. a)** Pour une suite à termes strictement positifs, $\dfrac{U_{n+1}}{U_n} < 1$ équivaut à $U_{n+1} < U_n$.

Conclusion : pour $n \ge 5$, $U_n > 0$ et $\dfrac{U_{n+1}}{U_n} \le \dfrac{3}{4} < 1$, donc $U_{n+1} < U_n$ : $(U_n)$ est **décroissante à partir du rang 5**.

**b)** Théorème : une suite décroissante (à partir d'un certain rang) et minorée converge.

Conclusion : elle est décroissante à partir du rang 5 et minorée par $0$ : elle est **convergente**.

**4. a)** On procède par récurrence : on vérifie le rang $5$, puis on passe du rang $n$ au rang $n + 1$ avec $U_{n+1} \le \dfrac{3}{4}U_n$ (question 2. b).

Par récurrence sur $n \ge 5$, montrons que $0 < U_n \le \dfrac{25}{32}\left(\dfrac{3}{4}\right)^{n-5}$.
- Pour $n = 5$ : $U_5 = \dfrac{25}{32}$, il y a égalité.
- Si c'est vrai au rang $n$, alors $0 < U_{n+1} \le \dfrac{3}{4}U_n \le \dfrac{25}{32}\left(\dfrac{3}{4}\right)^{n+1-5}$ (d'après 2. b).

Pour $n \ge 6$, l'inégalité est stricte, car $\dfrac{U_{n+1}}{U_n} \le \dfrac{18}{25} < \dfrac{3}{4}$.

Conclusion : l'encadrement est vrai pour tout $n \ge 5$ avec « $\le$ », et avec « $<$ » pour $n \ge 6$.

*Remarque :* le sujet écrit l'inégalité stricte « $<$ » dès $n = 5$. Elle est fausse pour $n = 5$, où il y a égalité. Elle est vraie pour $n \ge 6$.

**b)** Une suite géométrique de raison $q$ avec $0 < q < 1$ tend vers $0$ ; on conclut par le théorème des gendarmes.

$0 < \dfrac{3}{4} < 1$, donc $\lim\limits_{n \to +\infty}\left(\dfrac{3}{4}\right)^{n-5} = 0$.

Conclusion : d'après le théorème des gendarmes : $\lim\limits_{n \to +\infty} U_n = 0$.
