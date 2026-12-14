**1. a)** On justifie chaque limite, puis on donne sa traduction graphique.

En $-\infty$ : on développe $f(x) = 3e^x - xe^x$. On sait que $\displaystyle\lim_{x \to -\infty} e^x = 0$ et, par croissances comparées, $\displaystyle\lim_{x \to -\infty} xe^x = 0$. Donc
$$\lim_{x \to -\infty} (3 - x)e^x = 0.$$
Graphiquement, l'axe des abscisses (droite $y = 0$) est asymptote horizontale à $(C)$ en $-\infty$.

En $+\infty$ : $\displaystyle\lim_{x \to +\infty} (3 - x) = -\infty$ et $\displaystyle\lim_{x \to +\infty} e^x = +\infty$. Par produit,
$$\lim_{x \to +\infty} (3 - x)e^x = -\infty.$$

Pour la direction de la branche infinie, on étudie $\dfrac{f(x)}{x}$. Pour $x \neq 0$ :
$$\dfrac{f(x)}{x} = \dfrac{3 - x}{x}\,e^x = \left(\dfrac{3}{x} - 1\right)e^x.$$
Quand $x \to +\infty$, $\dfrac{3}{x} - 1 \to -1$ et $e^x \to +\infty$, donc $\dfrac{f(x)}{x} \to -\infty$.

Conclusion : l'axe des abscisses est asymptote à $(C)$ en $-\infty$ ; en $+\infty$, $f(x) \to -\infty$ et $\dfrac{f(x)}{x} \to -\infty$, donc $(C)$ admet une **branche parabolique de direction l'axe $(Oy)$**.

**b)** Pour dresser le tableau de variation, on calcule la dérivée. La fonction $f$ est dérivable sur $\mathbb{R}$ comme produit de fonctions dérivables. Avec la formule $(uv)' = u'v + uv'$, où $u(x) = 3 - x$ et $v(x) = e^x$ :
$$f'(x) = -e^x + (3 - x)e^x = (2 - x)e^x.$$

Comme $e^x > 0$, $f'(x)$ est du signe de $2 - x$ : positif pour $x < 2$, nul en $2$, négatif pour $x > 2$. La fonction $f$ est donc croissante sur $]-\infty ; 2]$ et décroissante sur $[2 ; +\infty[$. Son maximum vaut $f(2) = (3 - 2)e^2 = e^2$.

| $x$ | $-\infty$ | | $2$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | |
| $f(x)$ | $0$ | $\nearrow$ | $e^2$ | $\searrow$ | $-\infty$ |

Conclusion : $f'(x) = (2 - x)e^x$ ; $f$ admet un maximum $f(2) = e^2$.

**c)** On rassemble les points et les éléments utiles au tracé.

- Intersection avec l'axe des abscisses : comme $e^x > 0$, $f(x) = 0 \iff 3 - x = 0 \iff x = 3$. La courbe coupe $(Ox)$ au point $(3 ; 0)$.
- Intersection avec l'axe des ordonnées : $f(0) = 3$, donc $(C)$ passe par $(0 ; 3)$.
- Maximum au point $(2 ; e^2)$, avec $e^2 \approx 7{,}39$, où la tangente est horizontale.
- Asymptote $y = 0$ en $-\infty$ ; branche parabolique de direction $(Oy)$ en $+\infty$.

Conclusion : la courbe $(C)$ part de l'axe des abscisses en $-\infty$, monte jusqu'au maximum $(2 ; e^2)$, coupe $(Ox)$ en $x = 3$ puis descend vers $-\infty$.

**d)** On vérifie d'abord que $f$ est solution de l'équation différentielle $y' - y = -e^x$, en utilisant $f'$ trouvée en 1. b) :
$$f'(x) - f(x) = (2 - x)e^x - (3 - x)e^x = (2 - x - 3 + x)e^x = -e^x.$$
Donc $f$ est solution de $y' - y = -e^x$.

On calcule ensuite l'aire demandée. Sur $[0 ; 3]$, on a $3 - x \geq 0$ et $e^x > 0$, donc $f(x) \geq 0$. L'aire, en unités d'aire, est
$$\mathcal{A} = \int_0^3 (3 - x)e^x\,dx.$$

On cherche une primitive de la forme $F(x) = (\alpha x + \beta)e^x$. On a $F'(x) = (\alpha x + \alpha + \beta)e^x$, et l'on veut $F' = f$ : $\alpha = -1$ et $\alpha + \beta = 3$, donc $\beta = 4$. On vérifie : si $F(x) = (4 - x)e^x$, alors $F'(x) = -e^x + (4 - x)e^x = (3 - x)e^x$. Ainsi
$$\mathcal{A} = \Big[(4 - x)e^x\Big]_0^3 = (4 - 3)e^3 - (4 - 0)e^0 = e^3 - 4.$$

Conclusion : $f$ est solution de $y' - y = -e^x$ et l'aire du domaine vaut $e^3 - 4$ **unités d'aire** ($\approx 16{,}09$).

**2. a)** On étudie le quotient de deux termes consécutifs. Tous les termes $U_n$ sont strictement positifs, donc le quotient est bien défini et positif. En utilisant $(n + 1)! = (n + 1) \times n!$ :
$$\dfrac{U_{n+1}}{U_n} = \dfrac{3^{n+1}}{(n+1)!} \times \dfrac{n!}{3^n} = \dfrac{3 \times 3^n \times n!}{(n + 1) \times n! \times 3^n} = \dfrac{3}{n + 1}.$$

Pour $n \geq 3$, on a $n + 1 \geq 4$, donc $0 < \dfrac{3}{n + 1} \leq \dfrac{3}{4}$.

Conclusion : pour tout entier $n \geq 3$, $0 \leq \dfrac{U_{n+1}}{U_n} \leq \dfrac{3}{4}$.

**b)** On démontre l'encadrement par récurrence sur $n \geq 3$, puis on en déduit la limite.

On calcule d'abord $U_3 = \dfrac{3^3}{3!} = \dfrac{27}{6} = \dfrac{9}{2}$.

*Initialisation* ($n = 3$) : $\dfrac{9}{2}\left(\dfrac{3}{4}\right)^0 = \dfrac{9}{2} = U_3$, donc $0 \leq U_3 \leq \dfrac{9}{2}\left(\dfrac{3}{4}\right)^{0}$ est vraie.

*Hérédité* : supposons $0 \leq U_n \leq \dfrac{9}{2}\left(\dfrac{3}{4}\right)^{n-3}$ pour un entier $n \geq 3$. D'après 2. a), $0 \leq U_{n+1} \leq \dfrac{3}{4}U_n$. Donc
$$0 \leq U_{n+1} \leq \dfrac{3}{4} \times \dfrac{9}{2}\left(\dfrac{3}{4}\right)^{n-3} = \dfrac{9}{2}\left(\dfrac{3}{4}\right)^{n-2},$$
ce qui est la propriété au rang $n + 1$.

La propriété est donc vraie pour tout entier $n \geq 3$.

Limite : comme $0 < \dfrac{3}{4} < 1$, la suite géométrique $\left(\dfrac{3}{4}\right)^{n-3}$ tend vers $0$, donc le majorant tend vers $0$. D'après le théorème des gendarmes, $(U_n)$ tend vers $0$.

Conclusion : pour tout $n \geq 3$, $0 \leq U_n \leq \dfrac{9}{2}\left(\dfrac{3}{4}\right)^{n-3}$, et $\lim\limits_{n \to +\infty} U_n = 0$.

**3. a)** Pour $n = 1$, on a $1! = 1$, donc
$$I_1 = \int_0^3 (3 - x)e^x\,dx.$$
C'est exactement l'intégrale calculée en 1. d).

Conclusion : $I_1 = e^3 - 4$.

**b)** On encadre l'intégrande, puis on intègre (positivité et croissance de l'intégrale, avec $0 < 3$).

Pour $x \in [0 ; 3]$, on a $0 \leq 3 - x \leq 3$. La fonction $t \mapsto t^n$ étant croissante sur $[0 ; +\infty[$, on obtient $0 \leq (3 - x)^n \leq 3^n$. En multipliant par $e^x > 0$ :
$$0 \leq (3 - x)^n e^x \leq 3^n e^x.$$

On intègre de $0$ à $3$ :
$$0 \leq \int_0^3 (3 - x)^n e^x\,dx \leq 3^n \int_0^3 e^x\,dx = 3^n\left(e^3 - 1\right).$$

On divise par $n! > 0$ :
$$0 \leq I_n \leq (e^3 - 1)\dfrac{3^n}{n!} = (e^3 - 1)U_n.$$

Comme $U_n \to 0$ (question 2. b), le majorant tend vers $0$, et par le théorème des gendarmes, $I_n \to 0$.

Conclusion : $0 \leq I_n \leq (e^3 - 1)U_n$ et $\lim\limits_{n \to +\infty} I_n = 0$.

**c)** On intègre par parties $J_{n+1} = \displaystyle\int_0^3 (3 - x)^{n+1}e^x\,dx$, de sorte que $I_{n+1} = \dfrac{J_{n+1}}{(n + 1)!}$.

On pose $u(x) = (3 - x)^{n+1}$, donc $u'(x) = -(n + 1)(3 - x)^n$, et $v'(x) = e^x$, donc $v(x) = e^x$. Les fonctions $u$ et $v$ sont dérivables à dérivées continues sur $[0 ; 3]$. La formule $\displaystyle\int_0^3 uv' = \big[uv\big]_0^3 - \int_0^3 u'v$ donne :
$$J_{n+1} = \Big[(3 - x)^{n+1}e^x\Big]_0^3 + (n + 1)\int_0^3 (3 - x)^n e^x\,dx.$$

Le crochet vaut $0 \times e^3 - 3^{n+1} \times 1 = -3^{n+1}$, et l'intégrale restante vaut $n!\,I_n$. Donc
$$J_{n+1} = -3^{n+1} + (n + 1)\,n!\,I_n = -3^{n+1} + (n + 1)!\,I_n.$$

On divise par $(n + 1)!$ :
$$I_{n+1} = -\dfrac{3^{n+1}}{(n+1)!} + I_n = I_n - U_{n+1}.$$

Conclusion : pour tout entier $n \geq 1$, $I_{n+1} = I_n - U_{n+1}$.

**d)** On note $P(n)$ la propriété : « $e^3 = S_n + I_n$ », où $S_n = 1 + 3 + \dfrac{3^2}{2!} + \cdots + \dfrac{3^n}{n!}$. On la démontre par récurrence pour $n \geq 1$.

*Initialisation* ($n = 1$) : $S_1 = 1 + 3 = 4$ et $I_1 = e^3 - 4$ (question 3. a), donc $S_1 + I_1 = 4 + e^3 - 4 = e^3$ ✓.

*Hérédité* : supposons $e^3 = S_n + I_n$ pour un entier $n \geq 1$. D'après 3. c), $I_n = I_{n+1} + U_{n+1}$. Donc
$$e^3 = S_n + U_{n+1} + I_{n+1}.$$
Or $S_n + U_{n+1} = S_n + \dfrac{3^{n+1}}{(n+1)!} = S_{n+1}$. Ainsi $e^3 = S_{n+1} + I_{n+1}$ : $P(n + 1)$ est vraie.

La propriété est donc vraie pour tout entier $n \geq 1$.

Limite : on a $S_n = e^3 - I_n$ et, d'après 3. b), $I_n \to 0$. Donc $S_n \to e^3$.

Conclusion : pour tout $n \geq 1$, $e^3 = 1 + 3 + \dfrac{3^2}{2!} + \cdots + \dfrac{3^n}{n!} + I_n$, et $\lim\limits_{n \to +\infty} S_n = e^3$.
