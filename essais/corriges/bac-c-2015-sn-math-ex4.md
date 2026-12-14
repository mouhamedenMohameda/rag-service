**1) a)** On cherche d'abord une racine évidente du numérateur $N(x) = 3x^3 - 12x^2 + 19x - 10$ : $N(1) = 3 - 12 + 19 - 10 = 0$, donc $1$ est racine du numérateur et $N(x)$ se factorise par $(x - 1)$.

On développe $(x - 1)(ax^2 + bx + c) = ax^3 + (b - a)x^2 + (c - b)x - c$ et on identifie avec $N(x)$ :
- coefficient de $x^3$ : $a = 3$ ;
- coefficient de $x^2$ : $b - a = -12$, donc $b = -9$ ;
- terme constant : $-c = -10$, donc $c = 10$ ;
- vérification sur le coefficient de $x$ : $c - b = 10 + 9 = 19$, ce qui convient.

Le dénominateur se factorise par $x$ : $x^3 - 4x^2 + 5x = x(x^2 - 4x + 5)$.

Conclusion : $a = 3$, $b = -9$, $c = 10$, et $g(x) = \dfrac{(x - 1)(3x^2 - 9x + 10)}{x(x^2 - 4x + 5)}$.

**b)** On étudie le signe de chaque facteur.
- $3x^2 - 9x + 10$ a pour discriminant $81 - 120 = -39 < 0$ : il garde le signe de son coefficient dominant $3$, il est toujours positif.
- $x^2 - 4x + 5 = (x - 2)^2 + 1 > 0$ pour tout réel $x$.

Ces deux facteurs ne changent pas le signe : $g(x)$ a le signe de $\dfrac{x - 1}{x}$, qui s'annule en $1$ et n'est pas défini en $0$.

| $x$ | $-\infty$ | | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $x - 1$ | | $-$ | | $-$ | $0$ | $+$ | |
| $x$ | | $-$ | $0$ | $+$ | | $+$ | |
| $g(x)$ | | $+$ | ‖ | $-$ | $0$ | $+$ | |

Conclusion :
- $g(x) > 0$ sur $]-\infty;0[ \cup ]1;+\infty[$ ;
- $g(x) < 0$ sur $]0;1[$ ; $g(1) = 0$.

**2) a)** Quand $x \to 0$, le numérateur $x^2 - 4x + 5$ tend vers $5$ et le dénominateur $x^2$ tend vers $0^+$. Donc $\dfrac{x^2 - 4x + 5}{x^2} \to +\infty$ et, par composition avec $\ln$, le logarithme tend vers $+\infty$. Le terme $3x - 3$ tend vers $-3$.

Conclusion : $\lim\limits_{x \to 0} f(x) = +\infty$ : la droite $x = 0$ est **asymptote verticale**.

**b)** En $\pm\infty$, on divise numérateur et dénominateur par $x^2$ : $\dfrac{x^2 - 4x + 5}{x^2} = 1 - \dfrac{4}{x} + \dfrac{5}{x^2} \to 1$, donc le logarithme tend vers $\ln 1 = 0$. La limite de $f$ est celle de $3x - 3$.

Conclusion : $\lim\limits_{x \to +\infty} f(x) = +\infty$ et $\lim\limits_{x \to -\infty} f(x) = -\infty$.

**c)** On étudie l'écart entre $f(x)$ et $3x - 3$ :
$$f(x) - (3x - 3) = \ln\left(\dfrac{x^2 - 4x + 5}{x^2}\right).$$
D'après b), cet écart tend vers $0$ en $+\infty$ et en $-\infty$. La droite $D : y = 3x - 3$ est donc **asymptote oblique** (en $+\infty$ et en $-\infty$). L'autre asymptote est $x = 0$ (question a).

Position relative : on étudie le signe de l'écart. Un logarithme est positif quand son argument dépasse $1$. Comme $x^2 > 0$ :
$$f(x) - (3x - 3) > 0 \iff \dfrac{x^2 - 4x + 5}{x^2} > 1 \iff x^2 - 4x + 5 > x^2 \iff x < \dfrac{5}{4}.$$
L'écart est nul pour $x = \dfrac{5}{4}$, et le point correspondant de $D$ a pour ordonnée $3 \times \dfrac{5}{4} - 3 = \dfrac{3}{4}$.

Conclusion : $(C)$ est au-dessus de $D$ sur $]-\infty;0[ \cup \left]0;\dfrac{5}{4}\right[$, au-dessous sur $\left]\dfrac{5}{4};+\infty\right[$, et elles se coupent en $\left(\dfrac{5}{4};\dfrac{3}{4}\right)$.

**3. a)** On sépare le logarithme du quotient, en notant que $x^2 - 4x + 5 > 0$ et $x^2 = |x|^2 > 0$ :
$$f(x) = 3x - 3 + \ln(x^2 - 4x + 5) - 2\ln|x|.$$

On dérive terme à terme, avec $(\ln u)' = \dfrac{u'}{u}$ et $(\ln|x|)' = \dfrac{1}{x}$, puis on réduit au même dénominateur $x(x^2 - 4x + 5)$ :
$$f'(x) = 3 + \dfrac{2x - 4}{x^2 - 4x + 5} - \dfrac{2}{x} = \dfrac{3x(x^2 - 4x + 5) + x(2x - 4) - 2(x^2 - 4x + 5)}{x(x^2 - 4x + 5)} = \dfrac{3x^3 - 12x^2 + 19x - 10}{x^3 - 4x^2 + 5x} = g(x).$$

Le signe de $f'$ est donc celui de $g$, étudié en 1) b). On calcule la valeur au point où la dérivée s'annule : $f(1) = 0 + \ln\dfrac{1 - 4 + 5}{1} = \ln 2$.

| $x$ | $-\infty$ | | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | ‖ | $-$ | $0$ | $+$ | |
| $f(x)$ | $-\infty$ | ↗ | $+\infty$ ‖ $+\infty$ | ↘ | $\ln 2$ | ↗ | $+\infty$ |

Conclusion : $f' = g$ ; $f$ est croissante sur $]-\infty;0[$, décroissante sur $]0;1]$, croissante sur $[1;+\infty[$, avec un minimum local $f(1) = \ln 2$.

**b)** On étudie l'équation sur chacun des deux intervalles.

Sur $]0;+\infty[$, le minimum de $f$ est $f(1) = \ln 2$, donc $f(x) \ge \ln 2 > 0$ : pas de solution.

Sur $]-\infty;0[$, $f$ est continue et strictement croissante de $-\infty$ à $+\infty$ ; elle réalise une bijection de $]-\infty;0[$ sur $\mathbb{R}$, qui contient $0$ : une unique solution $\alpha$.

On encadre $\alpha$ en évaluant $f$ :
$$f(-0{,}5) = -4{,}5 + \ln 29 \approx -1{,}13 < 0.$$
Avec $f(0^-) = +\infty$, on obtient $-0{,}5 < \alpha < 0$. Plus finement, $f(-0{,}4) \approx -0{,}46 < 0$ et $f(-0{,}3) \approx 0{,}35 > 0$.

Conclusion : l'équation $f(x) = 0$ a une unique solution $\alpha$, avec $-0{,}5 < \alpha < 0$ (amplitude $5 \times 10^{-1}$), et même $-0{,}4 < \alpha < -0{,}3$ ($\alpha \approx -0{,}34$).

**c)** On rassemble les éléments du tracé :
- l'asymptote verticale $x = 0$ et l'asymptote oblique $D : y = 3x - 3$ ;
- le point $\left(\dfrac{5}{4};\dfrac{3}{4}\right)$ commun à $(C)$ et $D$ ;
- le minimum $(1;\ln 2)$, avec tangente horizontale ;
- le point $(\alpha;0)$ où la courbe coupe l'axe des abscisses.

Conclusion : à gauche de l'axe des ordonnées, la courbe monte de $-\infty$ vers $+\infty$ au-dessus de $D$ ; à droite, elle descend depuis $+\infty$ jusqu'au minimum $(1;\ln 2)$, coupe $D$ en $\left(\frac{5}{4};\frac{3}{4}\right)$ puis remonte sous $D$ en s'en rapprochant.

**4) a)** On remarque que $1 + (x - 2)^2 = x^2 - 4x + 5$. On réduit le membre de droite au même dénominateur :
$$2\left(1 + \dfrac{2x - 4}{x^2 - 4x + 5} - \dfrac{1}{x^2 - 4x + 5}\right) = \dfrac{2(x^2 - 4x + 5) + 2(2x - 4) - 2}{x^2 - 4x + 5}.$$

On développe le numérateur : $2x^2 - 8x + 10 + 4x - 8 - 2 = 2x^2 - 4x$.

Conclusion : pour tout réel $x$,
$$2\left(1 + \dfrac{2x - 4}{x^2 - 4x + 5} - \dfrac{1}{x^2 - 4x + 5}\right) = \dfrac{2(x^2 - 4x + 5) + 4x - 10}{x^2 - 4x + 5} = \dfrac{2x^2 - 4x}{x^2 - 4x + 5}.$$

**b)** L'intégrande est de la forme $\dfrac{u'}{u}$ avec $u(x) = x^2 - 4x + 5 > 0$, de primitive $\ln u$.

On calcule $u$ aux bornes avec $u(x) = (x - 2)^2 + 1$ : $u(2 + \sqrt{3}) = (\sqrt{3})^2 + 1 = 4$ et $u(3) = 1 + 1 = 2$.

Conclusion : $A = \big[\ln(x^2 - 4x + 5)\big]_3^{2+\sqrt{3}} = \ln 4 - \ln 2 = \ln 2$ (car $(\sqrt{3})^2 + 1 = 4$ et $1 + 1 = 2$).

**c)** On fait le changement de variable $x = 2 + \tan t$, avec $t \in \left[0;\dfrac{\pi}{2}\right[$ où la tangente est dérivable et strictement croissante.
- Différentielle : $dx = (1 + \tan^2 t)\,dt$.
- Bornes : $x = 3 \iff \tan t = 1 \iff t = \dfrac{\pi}{4}$, et $x = 2 + \sqrt{3} \iff \tan t = \sqrt{3} \iff t = \dfrac{\pi}{3}$.
- Intégrande : $1 + (x - 2)^2 = 1 + \tan^2 t$.

Le quotient se simplifie :

Conclusion :
$$B = \int_{\pi/4}^{\pi/3} \dfrac{1 + \tan^2 t}{1 + \tan^2 t}\,dt = \dfrac{\pi}{3} - \dfrac{\pi}{4} = \dfrac{\pi}{12}.$$

**d)** Calcul de $J$. On intègre par parties, avec $u = \ln(x^2 - 4x + 5)$, $u' = \dfrac{2x - 4}{x^2 - 4x + 5}$, $v' = 1$ et $v = x$. Le produit $x \times u'$ donne $\dfrac{2x^2 - 4x}{x^2 - 4x + 5}$, que l'on décompose avec a) :
$$J = \big[x\ln(x^2 - 4x + 5)\big]_3^{2+\sqrt{3}} - \int_3^{2+\sqrt{3}} \dfrac{2x^2 - 4x}{x^2 - 4x + 5}\,dx = (2 + \sqrt{3})\ln 4 - 3\ln 2 - 2\big((\sqrt{3} - 1) + A - B\big).$$

Ici $\displaystyle\int_3^{2+\sqrt{3}} 1\,dx = \sqrt{3} - 1$. On remplace $A = \ln 2$, $B = \dfrac{\pi}{12}$ et $\ln 4 = 2\ln 2$, puis on regroupe les termes en $\ln 2$ ($4 + 2\sqrt{3} - 3 - 2 = 2\sqrt{3} - 1$) :
$$J = (2\sqrt{3} - 1)\ln 2 - 2\sqrt{3} + 2 + \dfrac{\pi}{6} \approx 0{,}77.$$

Calcul de $K$. Par parties ($u = \ln x$, $v' = 1$), une primitive de $\ln x$ est $x\ln x - x$ :
$$K = 2\big[x\ln x - x\big]_3^{2+\sqrt{3}} = 2(2 + \sqrt{3})\ln(2 + \sqrt{3}) - 6\ln 3 + 2 - 2\sqrt{3} \approx 1{,}77.$$

Calcul de $S$. Sur $[3;2 + \sqrt{3}]$, $x > \dfrac{5}{4}$ : $(C)$ est au-dessous de $D$ (question 2. c), et $f(x) - (3x - 3) = \ln(x^2 - 4x + 5) - 2\ln x$ (ici $x > 0$). L'aire entre $D$ et $(C)$ est donc :

Conclusion :
$$S = \int_3^{2+\sqrt{3}}\big((3x - 3) - f(x)\big)\,dx = K - J \approx 1{,}01 \text{ u.a.}$$

*Remarque :* le sujet écrit les bornes de $J$ et $K$ « de $2$ à $2 + \sqrt{3}$ ». C'est une coquille : pour obtenir $S$ (et pour utiliser $A$ et $B$), les bornes sont $3$ et $2 + \sqrt{3}$.
