**Partie A**

**1.** On étudie séparément les deux termes de $f(x)$.

En $-1^+$ : $x \to -1$ et $x + 1 \to 0^+$, donc $\dfrac{x}{x + 1} \to -\infty$ (numérateur négatif, dénominateur qui tend vers $0$ par valeurs positives) ; et $(x + 1)\ln(x + 1) \to 0$ (car $u\ln u \to 0$ en $0^+$, avec $u = x + 1$). Donc $\lim\limits_{x \to -1^+} f(x) = -\infty$.

En $+\infty$ : $\dfrac{x}{x + 1} \to 1$ et $(x + 1)\ln(x + 1) \to +\infty$, donc $f(x) \to -\infty$.

Pour la branche infinie, on divise chaque terme par $x$ :
$$\dfrac{f(x)}{x} = \dfrac{1}{x + 1} - \dfrac{x + 1}{x}\ln(x + 1) \to -\infty,$$
car $\dfrac{1}{x + 1} \to 0$, $\dfrac{x + 1}{x} \to 1$ et $\ln(x + 1) \to +\infty$.

**Interprétation :** la droite $x = -1$ est **asymptote verticale** ; en $+\infty$, **branche parabolique de direction $(Oy)$**.

**2. a)** On dérive chaque terme : $\left(\dfrac{x}{x + 1}\right)' = \dfrac{(x + 1) - x}{(x + 1)^2} = \dfrac{1}{(x + 1)^2}$ et, pour le produit, $\big((x + 1)\ln(x + 1)\big)' = \ln(x + 1) + 1$ :
$$f'(x) = \dfrac{1}{(x + 1)^2} - \ln(x + 1) - 1.$$
On dérive encore :
$$f''(x) = -\dfrac{2}{(x + 1)^3} - \dfrac{1}{x + 1} < 0$$
sur $]-1;+\infty[$, car $x + 1 > 0$ rend les deux termes négatifs.

Conclusion : $f'$ est **strictement décroissante** sur $]-1;+\infty[$.

**b)** On calcule $f'(0) = 1 - 0 - 1 = 0$. Une fonction strictement décroissante qui s'annule en $0$ est positive avant $0$ et négative après.

Conclusion : $f'(0) = 0$ ; comme $f'$ est strictement décroissante : $f'(x) > 0$ sur $]-1;0[$ et $f'(x) < 0$ sur $]0;+\infty[$.

**3. a)** On rassemble le signe de $f'$ (2. b)) et les limites (1.). La valeur au maximum est $f(0) = 0 - 1 \times \ln 1 = 0$.

| $x$ | $-1$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | |
| $f(x)$ | ‖ $-\infty$ | ↗ | $0$ | ↘ | $-\infty$ |

Conclusion : $f$ croît sur $]-1;0]$, décroît sur $[0;+\infty[$, et son maximum est $f(0) = 0$.

**b)** Le maximum vaut $0$, donc $f(x) \le 0$ pour tout $x$, avec égalité seulement en $0$.

Conclusion : $(C)$ admet l'asymptote $x = -1$, le maximum $O(0;0)$ avec tangente horizontale (l'axe des abscisses), et une branche parabolique verticale vers le bas ; $(C)$ est entièrement sous l'axe des abscisses, sauf en $O$.

**4. a)** Pour la première intégrale, on décompose la fraction : $\dfrac{t}{t + 1} = \dfrac{(t + 1) - 1}{t + 1} = 1 - \dfrac{1}{t + 1}$, d'où
$$\int_0^x \dfrac{t}{t + 1}\,dt = \int_0^x\left(1 - \dfrac{1}{t + 1}\right)dt = x - \ln(x + 1).$$

Pour la seconde, on intègre par parties en dérivant le logarithme, avec $u = \ln(1 + t)$, $u' = \dfrac{1}{1 + t}$ et $v' = t + 1$, $v = \dfrac{(t + 1)^2}{2}$ :
$$\int_0^x (t + 1)\ln(1 + t)\,dt = \left[\dfrac{(t + 1)^2}{2}\ln(1 + t)\right]_0^x - \int_0^x \dfrac{t + 1}{2}\,dt = \dfrac{(x + 1)^2}{2}\ln(x + 1) - \dfrac{(x + 1)^2 - 1}{4}.$$

Conclusion : $\displaystyle\int_0^x \dfrac{t}{t + 1}\,dt = x - \ln(x + 1)$ et $\displaystyle\int_0^x (t + 1)\ln(1 + t)\,dt = \dfrac{(x + 1)^2}{2}\ln(x + 1) - \dfrac{(x + 1)^2 - 1}{4}$.

**b)** La primitive de $f$ qui s'annule en $0$ est $x \mapsto \displaystyle\int_0^x f(t)\,dt$ ($f$ est continue). Par linéarité, on retranche les deux intégrales de a), avec $(x + 1)^2 - 1 = x^2 + 2x$.

Conclusion : $F(x) = \displaystyle\int_0^x f(t)\,dt = x - \ln(x + 1) - \dfrac{(x + 1)^2}{2}\ln(x + 1) + \dfrac{x^2 + 2x}{4}$.

**c)** L'aire entre la courbe et l'axe des abscisses est l'intégrale de $|f|$. Sur $[0;n]$, $f(x) \le 0$ (question 3), donc l'aire est l'opposé de l'intégrale :
$$A_n = -\int_0^n f(x)\,dx = -F(n) = \left(\dfrac{(n + 1)^2}{2} + 1\right)\ln(n + 1) - n - \dfrac{n^2 + 2n}{4} \text{ u.a.}$$

Conclusion : $A_n = \left(\dfrac{(n + 1)^2}{2} + 1\right)\ln(n + 1) - n - \dfrac{n^2 + 2n}{4}$ unités d'aire.

**Partie B**

**1° a)** On remplace $f(n)$ par son expression, puis on décompose la fraction obtenue :
$$V_n = \dfrac{1}{n + 1}\left(\dfrac{n}{n + 1} - (n + 1)\ln(n + 1)\right) = \dfrac{n}{(n + 1)^2} - \ln(n + 1),$$
et $\dfrac{n}{(n + 1)^2} = \dfrac{(n + 1) - 1}{(n + 1)^2} = \dfrac{1}{n + 1} - \dfrac{1}{(n + 1)^2}$.

Conclusion : $V_n = \dfrac{1}{n + 1} - \dfrac{1}{(n + 1)^2} - \ln(n + 1)$.

**b)** $U_n$ est la somme des $V_k$ pour $k$ de $1$ à $n - 1$ ; on sépare les trois sommes :
$$U_n = \sum_{k=1}^{n-1} V_k = \sum_{k=1}^{n-1}\dfrac{1}{k + 1} - \sum_{k=1}^{n-1}\dfrac{1}{(k + 1)^2} - \sum_{k=1}^{n-1}\ln(k + 1).$$

On décale l'indice avec $j = k + 1$ (de $2$ à $n$), en ajoutant puis retranchant le terme $j = 1$ ; la somme des logarithmes est le logarithme du produit :
$$U_n = \left(\sum_{j=1}^{n}\dfrac{1}{j} - 1\right) - \left(\sum_{j=1}^{n}\dfrac{1}{j^2} - 1\right) - \ln(2 \times 3 \times \dots \times n) = \sum_{k=1}^{n}\dfrac{1}{k} - \sum_{k=1}^{n}\dfrac{1}{k^2} - \ln(n!).$$

Conclusion : $U_n = \displaystyle\sum_{k=1}^{n} \dfrac{1}{k} - \sum_{k=1}^{n} \dfrac{1}{k^2} - \ln(n!)$.

**2° a)** On encadre la fonction, puis on intègre. Pour $t \in [k;k + 1]$, la fonction inverse étant décroissante : $\dfrac{1}{k + 1} \le \dfrac{1}{t} \le \dfrac{1}{k}$ ; en intégrant sur un intervalle de longueur $1$, on obtient l'encadrement.

On somme ensuite de $k = 1$ à $n - 1$ ; par Chasles, les intégrales se recollent :
$$S_n - 1 \le \int_1^n \dfrac{dt}{t} = \ln n \le S_n - \dfrac{1}{n}.$$

Conclusion : $\dfrac{1}{n} + \ln n \le S_n \le 1 + \ln n$ (pour $n = 1$ : $1 \le 1 \le 1$).

**b)** Même méthode avec la fonction $t \mapsto \dfrac{1}{t^2}$, décroissante sur $[1;+\infty[$, de primitive $-\dfrac{1}{t}$. De même avec $\dfrac{1}{t^2}$ : en sommant de $k = 1$ à $n - 1$,
$$S'_n - 1 \le \int_1^n \dfrac{dt}{t^2} = 1 - \dfrac{1}{n} \le S'_n - \dfrac{1}{n^2}.$$

Conclusion : $1 - \dfrac{1}{n} + \dfrac{1}{n^2} \le S'_n \le 2 - \dfrac{1}{n}$.

**c)** On exprime d'abord la quantité à encadrer avec $S_n$ et $S'_n$, en utilisant $\ln(n!) - \ln\big((n - 1)!\big) = \ln n$ :
$$U_n + \ln\big((n - 1)!\big) = S_n - S'_n - \ln(n!) + \ln\big((n - 1)!\big) = S_n - \ln n - S'_n.$$

On combine a) et b), en prenant le minorant de $S_n$ avec le majorant de $S'_n$, et inversement. D'après a) et b) :
- $S_n - \ln n - S'_n \ge \dfrac{1}{n} - 2 + \dfrac{1}{n} = \dfrac{2}{n} - 2$ ;
- $S_n - \ln n - S'_n \le 1 - 1 + \dfrac{1}{n} - \dfrac{1}{n^2} = \dfrac{1}{n} - \dfrac{1}{n^2}$.

Conclusion : pour tout $n \ge 1$, $\dfrac{2}{n} - 2 \le U_n + \ln\big((n - 1)!\big) \le \dfrac{1}{n} - \dfrac{1}{n^2}$.
