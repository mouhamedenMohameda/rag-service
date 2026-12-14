**1. a)** En $-\infty$ on a une forme indéterminée « $\dfrac{+\infty}{+\infty}$ » : on se ramène à la croissance comparée $\lim\limits_{X \to +\infty}\dfrac{e^X}{X^n} = +\infty$.

En $-\infty$, posons $X = 2 - x \to +\infty$ : $-x = X - 2$, donc $e^{-x} = e^{X - 2}$ et
$$f_n(x) = e^{-2}\,\dfrac{e^X}{X^n} \xrightarrow[X \to +\infty]{} +\infty \quad \text{(croissance comparée)}.$$

En $2^-$ : $e^{-x} \to e^{-2} > 0$ et $(2 - x)^n \to 0^+$ (car $2 - x > 0$), donc $f_n(x) \to +\infty$.

Conclusion : $\lim\limits_{x \to -\infty} f_n(x) = +\infty$, $\lim\limits_{x \to 2^-} f_n(x) = +\infty$ et la droite $x = 2$ est **asymptote verticale** à $(C_n)$.

**b)** On écrit $f_n(x) = e^{-x}(2 - x)^{-n}$ et on dérive le produit ; la dérivée de $(2 - x)^{-n}$ est $-n(2 - x)^{-n-1} \times (-1) = n(2 - x)^{-n-1}$.
$$f_n'(x) = -e^{-x}(2 - x)^{-n} + ne^{-x}(2 - x)^{-n-1} = \dfrac{e^{-x}\big(-(2 - x) + n\big)}{(2 - x)^{n+1}} = \dfrac{e^{-x}(x - 2 + n)}{(2 - x)^{n+1}}.$$

Pour $x < 2$, $e^{-x} > 0$ et $(2 - x)^{n+1} > 0$, donc $f_n'(x)$ a le signe de $x - (2 - n)$ : négatif avant $2 - n$, positif après. Le minimum vaut $f_n(2 - n) = \dfrac{e^{n-2}}{n^n}$.

Conclusion :

| $x$ | $-\infty$ | | $2 - n$ | | $2$ |
|---|---|---|---|---|---|
| $f_n'(x)$ | | $-$ | $0$ | $+$ | |
| $f_n(x)$ | $+\infty$ | ↘ | $\frac{e^{n-2}}{n^n}$ | ↗ | $+\infty$ ‖ |

**c)** On étudie le signe de la différence $f_{n+1}(x) - f_n(x)$, en mettant $\dfrac{e^{-x}}{(2 - x)^{n+1}}$ en facteur :
$$f_{n+1}(x) - f_n(x) = \dfrac{e^{-x}}{(2 - x)^{n+1}}\big(1 - (2 - x)\big) = \dfrac{e^{-x}(x - 1)}{(2 - x)^{n+1}}.$$

Le facteur $\dfrac{e^{-x}}{(2 - x)^{n+1}}$ est strictement positif, donc la différence est du signe de $x - 1$. En $x = 1$ : $f_n(1) = \dfrac{e^{-1}}{1^n} = \dfrac{1}{e}$ pour tout $n$.

Conclusion :
- sur $]-\infty;1[$, $(C_{n+1})$ est **au-dessous** de $(C_n)$ ;
- sur $]1;2[$, $(C_{n+1})$ est **au-dessus** de $(C_n)$ ;
- elles se coupent au point $\left(1;\dfrac{1}{e}\right)$.

**2. a)** On encadre $f_n$ sur $[-1;1]$, puis on intègre l'encadrement (positivité de l'intégrale) et on applique le théorème des gendarmes.

Pour $x \in [-1;1]$ : $-x \le 1$ donc $0 < e^{-x} \le e$, et $2 - x \in [1;3]$, donc $0 \le f_n(x) \le \dfrac{e}{(2 - x)^n}$. Pour $n \ge 2$, une primitive de $(2 - x)^{-n}$ est $\dfrac{(2 - x)^{1-n}}{n - 1}$ :
$$0 \le I_n \le e\int_{-1}^{1}(2 - x)^{-n}\,dx = e\left[\dfrac{(2 - x)^{1-n}}{n - 1}\right]_{-1}^{1} = \dfrac{e}{n - 1}\left(1 - \dfrac{1}{3^{n-1}}\right) \le \dfrac{e}{n - 1}.$$

Conclusion : $\dfrac{e}{n - 1} \to 0$, donc par le théorème des gendarmes, $\lim\limits_{n \to +\infty} I_n = 0$.

**b)** On repart de l'expression de 1. b) et on sépare la fraction en deux, en écrivant $x - 2 + n = -(2 - x) + n$.

D'après 1. b) :
$$f_n'(x) = \dfrac{-e^{-x}(2 - x)}{(2 - x)^{n+1}} + \dfrac{ne^{-x}}{(2 - x)^{n+1}} = -\dfrac{e^{-x}}{(2 - x)^n} + n\,\dfrac{e^{-x}}{(2 - x)^{n+1}}.$$

Conclusion : $f_n'(x) = -f_n(x) + nf_{n+1}(x)$ pour tout $x < 2$.

**c)** On intègre l'égalité b) sur $[-1;1]$ ; l'intégrale de $f_n'$ est $f_n(1) - f_n(-1)$.
$$\int_{-1}^{1} f_n'(x)\,dx = f_n(1) - f_n(-1) = -I_n + nI_{n+1}.$$

Avec $f_n(1) = \dfrac{e^{-1}}{1} = \dfrac{1}{e}$ et $f_n(-1) = \dfrac{e^{1}}{3^n} = \dfrac{e}{3^n}$.

Conclusion : $nI_{n+1} - I_n = \dfrac{1}{e} - \dfrac{e}{3^n}$ pour tout $n \in \mathbb{N}^*$.

**d)** On somme l'égalité c) pour $k = 1, \dots, n$, on reconnaît $S_n$ à gauche (par décalage d'indice), puis on élimine $nI_{n+1}$ grâce à c).

À droite, la somme géométrique de raison $\dfrac13$ donne :
$$\sum_{k=1}^{n}(kI_{k+1} - I_k) = \dfrac{n}{e} - e\sum_{k=1}^{n}\dfrac{1}{3^k} = \dfrac{n}{e} - \dfrac{e}{2}\left(1 - \dfrac{1}{3^n}\right).$$

Le membre de gauche vaut $\displaystyle\sum_{j=2}^{n+1}(j - 1)I_j - \sum_{j=1}^{n}I_j = \sum_{j=2}^{n}(j - 2)I_j + nI_{n+1} - I_1 = S_n + nI_{n+1}$ (car le terme $j = 1$ de $S_n$ vaut $-I_1$).

Donc $S_n = \dfrac{n}{e} - \dfrac{e}{2} + \dfrac{e}{2 \times 3^n} - nI_{n+1}$, et avec $nI_{n+1} = I_n + \dfrac{1}{e} - \dfrac{e}{3^n}$ :
$$S_n = -I_n + \dfrac{n - 1}{e} - \dfrac{e}{2} + \dfrac{3e}{2 \times 3^n} = -I_n + \dfrac{n - 1}{e} + \dfrac{e}{2}\left(\dfrac{1}{3^{n-1}} - 1\right).$$

Pour les limites : $I_n \to 0$, $\dfrac{1}{3^{n-1}} \to 0$ et $\dfrac{n - 1}{e} \to +\infty$ ; en divisant par $n$, $\dfrac{n - 1}{ne} \to \dfrac{1}{e}$ et les autres termes, bornés, divisés par $n$ tendent vers $0$.

Conclusion : $\lim\limits_{n \to +\infty} S_n = +\infty$ et $\lim\limits_{n \to +\infty}\dfrac{S_n}{n} = \dfrac{1}{e}$.
