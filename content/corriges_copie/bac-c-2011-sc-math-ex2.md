**1. a)** La fonction $g$ est un polynôme, donc dérivable sur $\mathbb{R}$, et

$$g'(x) = -3x^2 - 2x - 2.$$

*Signe de $g'$.* C'est un trinôme de discriminant $\Delta = (-2)^2 - 4 \times (-3) \times (-2) = 4 - 24 = -20 < 0$. Il garde donc le signe de son coefficient dominant $-3$ : $g'(x) < 0$ pour tout réel $x$.

*Limites.* Un polynôme a la même limite que son terme de plus haut degré $-x^3$ : $\lim\limits_{x \to -\infty} g(x) = +\infty$ et $\lim\limits_{x \to +\infty} g(x) = -\infty$.

| $x$ | $-\infty$ | | $+\infty$ |
|---|---|---|---|
| $g'(x)$ | | $-$ | |
| $g(x)$ | $+\infty$ | $\searrow$ | $-\infty$ |

Conclusion : $g$ est strictement décroissante sur $\mathbb{R}$.

**b)** D'après le **théorème de la bijection** (une fonction continue et strictement monotone sur un intervalle réalise une bijection de cet intervalle sur l'intervalle image), $g$, continue et strictement décroissante sur $\mathbb{R}$, réalise une bijection de $\mathbb{R}$ sur

$$\left]\lim\limits_{x \to +\infty} g(x) ; \lim\limits_{x \to -\infty} g(x)\right[ = ]-\infty ; +\infty[.$$

Conclusion : $g$ réalise une bijection de $\mathbb{R}$ sur $\mathbb{R}$.

**c)** Comme $0 \in \mathbb{R}$, il a un unique antécédent par $g$ : l'équation $g(x) = 0$ admet une unique solution $\alpha$.

*Encadrement* :

$$g(0{,}6) = -0{,}216 - 0{,}36 - 1{,}2 + 2 = 0{,}224 > 0, \qquad g(0{,}7) = -0{,}343 - 0{,}49 - 1{,}4 + 2 = -0{,}233 < 0.$$

$g$ est strictement décroissante et $g(0{,}6) > g(\alpha) = 0 > g(0{,}7)$, donc $0{,}6 < \alpha < 0{,}7$.

*Signe de $g$* (utile pour la suite) : $g(x) > 0$ pour $x < \alpha$ et $g(x) < 0$ pour $x > \alpha$.

Conclusion : $g(x) = 0$ a une unique solution $\alpha$ et $0{,}6 \leq \alpha \leq 0{,}7$ ($\alpha \approx 0{,}651$).

**2. a)** $f$ est dérivable sur $\mathbb{R}$ (quotient dont le dénominateur $x^2 + 2$ ne s'annule pas). On applique $\left(\dfrac{u}{v}\right)' = \dfrac{u'v - uv'}{v^2}$ avec

$$u(x) = 2xe^{-x}, \quad u'(x) = 2e^{-x} - 2xe^{-x} = 2(1 - x)e^{-x}, \quad v(x) = x^2 + 2, \quad v'(x) = 2x.$$

$$f'(x) = \dfrac{2(1 - x)e^{-x}(x^2 + 2) - 2xe^{-x} \cdot 2x}{(x^2 + 2)^2} = \dfrac{2e^{-x}\left[(1 - x)(x^2 + 2) - 2x^2\right]}{(x^2 + 2)^2}.$$

On développe le crochet :

$$(1 - x)(x^2 + 2) - 2x^2 = x^2 + 2 - x^3 - 2x - 2x^2 = -x^3 - x^2 - 2x + 2 = g(x).$$

Conclusion : $f'(x) = \dfrac{2g(x)e^{-x}}{(x^2 + 2)^2}$.

**b)** *Signe de $f'$.* $2e^{-x} > 0$ et $(x^2 + 2)^2 > 0$, donc $f'(x)$ a le signe de $g(x)$ : $f$ est croissante sur $]-\infty ; \alpha]$ et décroissante sur $[\alpha ; +\infty[$.

*Limite en $+\infty$.* On écrit $f(x) = \dfrac{2x}{x^2 + 2} \times e^{-x}$ ; $\dfrac{2x}{x^2 + 2} \to 0$ et $e^{-x} \to 0$, donc $\lim\limits_{x \to +\infty} f(x) = 0$.

*Limite en $-\infty$.* $f(x) = \dfrac{2x^2}{x^2 + 2} \times \dfrac{e^{-x}}{x}$ ; le premier facteur tend vers $2$, et $\dfrac{e^{-x}}{x} \to -\infty$ (car $e^{-x} \to +\infty$ plus vite que $x \to -\infty$). Donc $\lim\limits_{x \to -\infty} f(x) = -\infty$.

| $x$ | $-\infty$ | | $\alpha$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | |
| $f(x)$ | $-\infty$ | $\nearrow$ | $\approx 0{,}28$ | $\searrow$ | $0$ |

Conclusion : $f$ admet un maximum $f(\alpha) \approx 0{,}28$ en $\alpha$.

**c)** On utilise les éléments suivants :

- $f(0) = 0$ : la courbe passe par $O$ ;
- $f(x)$ a le signe de $x$ : la courbe est au-dessus de l'axe pour $x > 0$, en dessous pour $x < 0$ ;
- maximum $\approx 0{,}28$ en $x \approx 0{,}65$, soit environ $1{,}4$ cm de hauteur avec $\|\vec{\jmath}\| = 5$ cm ;
- $\lim\limits_{x \to +\infty} f(x) = 0$ : la droite $y = 0$ est asymptote en $+\infty$.

**3. a)** *Minoration.* Pour $t \geq 1$, $2t > 0$, $e^{-t} > 0$ et $t^2 + 2 > 0$, donc $f(t) \geq 0$. Par **positivité de l'intégrale** ($n < n + 1$) : $U_n \geq 0$.

*Majoration.* On compare $\dfrac{2t}{t^2 + 2}$ à $1$ :

$$\dfrac{2t}{t^2 + 2} \leq 1 \iff 2t \leq t^2 + 2 \iff t^2 - 2t + 2 \geq 0 \iff (t - 1)^2 + 1 \geq 0,$$

ce qui est toujours vrai. En multipliant par $e^{-t} > 0$ : $f(t) \leq e^{-t}$. Par **croissance de l'intégrale** :

$$U_n \leq \int_n^{n+1} e^{-t}\,dt = \Big[-e^{-t}\Big]_n^{n+1} = e^{-n} - e^{-n-1} = \left(1 - \dfrac{1}{e}\right)e^{-n}.$$

*Limite.* $e^{-n} \to 0$, donc d'après le **théorème des gendarmes** :

Conclusion : $0 \leq U_n \leq \left(1 - \dfrac{1}{e}\right)e^{-n}$ et $\lim\limits_{n \to +\infty} U_n = 0$.

**b)** D'après 3. a), il suffit que $\left(1 - \dfrac{1}{e}\right)e^{-n} \leq 10^{-5}$. La fonction $\ln$ étant croissante :

$$e^{-n} \leq \dfrac{10^{-5}}{1 - e^{-1}} \iff -n \leq \ln\left(\dfrac{10^{-5}}{1 - e^{-1}}\right) \iff n \geq \ln\left(\dfrac{1 - e^{-1}}{10^{-5}}\right) \approx 11{,}05.$$

Conclusion : on peut prendre **$n_0 = 12$** : pour tout $n \geq 12$, $0 \leq U_n \leq 10^{-5}$.
