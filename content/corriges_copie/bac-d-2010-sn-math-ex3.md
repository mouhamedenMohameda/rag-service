**1. a)** On remplace $n$ par $1$, $2$ et $3$ dans $U_n = \dfrac{n^2 + n + 1}{n(n + 1)}$ :

$$U_1 = \dfrac{1 + 1 + 1}{1 \times 2} = \dfrac{3}{2}, \qquad U_2 = \dfrac{4 + 2 + 1}{2 \times 3} = \dfrac{7}{6}, \qquad U_3 = \dfrac{9 + 3 + 1}{3 \times 4} = \dfrac{13}{12}.$$

**b)** *La suite n'est pas arithmétique.* Si elle l'était, la différence entre deux termes consécutifs serait constante. Or

$$U_2 - U_1 = \dfrac{7}{6} - \dfrac{9}{6} = -\dfrac{1}{3} \qquad \text{et} \qquad U_3 - U_2 = \dfrac{13}{12} - \dfrac{14}{12} = -\dfrac{1}{12}.$$

Ces deux différences sont distinctes, donc $(U_n)$ n'est pas arithmétique.

*La suite n'est pas géométrique.* Si elle l'était, le quotient de deux termes consécutifs (tous non nuls ici) serait constant. Or

$$\dfrac{U_2}{U_1} = \dfrac{7}{6} \times \dfrac{2}{3} = \dfrac{7}{9} \qquad \text{et} \qquad \dfrac{U_3}{U_2} = \dfrac{13}{12} \times \dfrac{6}{7} = \dfrac{13}{14}.$$

Ces deux quotients sont distincts, donc $(U_n)$ n'est pas géométrique.

*La suite est convergente.* On écrit le numérateur à l'aide du dénominateur : $n^2 + n + 1 = n(n + 1) + 1$, donc pour tout $n \geq 1$,

$$U_n = \dfrac{n(n + 1) + 1}{n(n + 1)} = 1 + \dfrac{1}{n(n + 1)}.$$

Comme $\lim\limits_{n \to +\infty} n(n + 1) = +\infty$, on a $\lim\limits_{n \to +\infty} \dfrac{1}{n(n + 1)} = 0$, donc $\lim\limits_{n \to +\infty} U_n = 1$.

Conclusion : $(U_n)$ n'est ni arithmétique ni géométrique, et elle converge vers $1$.

**2°) a)** Pour tout $n \geq 1$, $V_n = \dfrac{n^2 - 1}{n} = n - \dfrac{1}{n}$. Donc $V_{n+1} = (n + 1) - \dfrac{1}{n + 1}$ et

$$\begin{aligned}
V_{n+1} - V_n &= (n + 1) - \dfrac{1}{n + 1} - n + \dfrac{1}{n} \\
&= 1 + \dfrac{1}{n} - \dfrac{1}{n + 1} \\
&= 1 + \dfrac{(n + 1) - n}{n(n + 1)} = 1 + \dfrac{1}{n(n + 1)}.
\end{aligned}$$

D'après la question 1. b), $1 + \dfrac{1}{n(n + 1)} = U_n$.

Conclusion : pour tout $n \geq 1$, $U_n = V_{n+1} - V_n$.

**b)** D'après la question 2° a), chaque terme $U_k$ s'écrit $V_{k+1} - V_k$ :

$$S_n = U_1 + U_2 + \dots + U_n = (V_2 - V_1) + (V_3 - V_2) + \dots + (V_{n+1} - V_n).$$

Chaque $V_k$ pour $2 \leq k \leq n$ apparaît une fois avec le signe $+$ et une fois avec le signe $-$ : ces termes s'éliminent (somme télescopique). Il reste

$$S_n = V_{n+1} - V_1.$$

Or $V_1 = \dfrac{1 - 1}{1} = 0$, donc

$$S_n = V_{n+1} = \dfrac{(n + 1)^2 - 1}{n + 1} = \dfrac{n^2 + 2n}{n + 1} = \dfrac{n(n + 2)}{n + 1}.$$

Conclusion : pour tout $n \geq 1$, $S_n = \dfrac{n(n + 2)}{n + 1}$.

**3)** *$W_n$ est bien défini.* Pour $n \geq 2$, $V_n = \dfrac{n^2 - 1}{n} = \dfrac{(n - 1)(n + 1)}{n}$, quotient de nombres strictement positifs : $V_n > 0$, donc $W_n = \ln V_n$ existe.

*Calcul de $S'_n$.* On utilise la propriété $\ln a + \ln b = \ln(ab)$ pour $a > 0$ et $b > 0$, étendue à une somme de plusieurs termes :

$$S'_n = \ln V_2 + \ln V_3 + \dots + \ln V_n = \ln\left(\prod_{k=2}^{n} \dfrac{(k - 1)(k + 1)}{k}\right).$$

On calcule séparément les trois produits :

$$\prod_{k=2}^{n}(k - 1) = 1 \times 2 \times \dots \times (n - 1) = (n - 1)!,$$

$$\prod_{k=2}^{n}(k + 1) = 3 \times 4 \times \dots \times (n + 1) = \dfrac{(n + 1)!}{2},$$

$$\prod_{k=2}^{n} k = 2 \times 3 \times \dots \times n = n!.$$

Donc

$$S'_n = \ln\left[\dfrac{(n - 1)! \times (n + 1)!}{2 \times n!}\right].$$

Comme $n! = n \times (n - 1)!$, on a $\dfrac{(n - 1)!}{n!} = \dfrac{1}{n}$.

Conclusion : pour tout $n \geq 2$, $S'_n = \ln\left[\dfrac{(n + 1)!}{2n}\right]$.
