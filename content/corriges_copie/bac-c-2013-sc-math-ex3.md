*Ensemble de définition.* Le dénominateur $x^2 - \ln x$ est strictement positif pour tout $x > 0$ : pour $x \geq 1$, on a $\ln x < x \leq x^2$ ; pour $0 < x < 1$, $-\ln x > 0$ et $x^2 > 0$. Donc $f$ est bien définie sur $]0 ; +\infty[$.

**1. a)** Pour $0 < x < 1$, $\ln x \neq 0$ et on peut diviser numérateur et dénominateur par $\ln x$ :

$$f(x) = \dfrac{2}{\frac{x^2}{\ln x} - 1}.$$

Quand $x \to 0^+$, $x^2 \to 0$ et $\ln x \to -\infty$, donc $\dfrac{x^2}{\ln x} \to 0$. Ainsi

$$\lim\limits_{x \to 0^+} f(x) = \dfrac{2}{0 - 1} = -2 = f(0).$$

Conclusion : $f$ est continue à droite de $0$.

**b)** On calcule le taux d'accroissement en $0$ :

$$\dfrac{f(x) - f(0)}{x - 0} = \dfrac{1}{x}\left(\dfrac{2\ln x}{x^2 - \ln x} + 2\right) = \dfrac{1}{x} \cdot \dfrac{2\ln x + 2x^2 - 2\ln x}{x^2 - \ln x} = \dfrac{2x}{x^2 - \ln x}.$$

Quand $x \to 0^+$, le numérateur tend vers $0$ et le dénominateur vers $+\infty$ (car $-\ln x \to +\infty$) : le taux tend vers $0$.

Conclusion : $f$ est dérivable à droite en $0$ avec $f'(0) = 0$ ; la courbe a une **demi-tangente horizontale** au point $(0 ; -2)$.

**c)** Pour $x > 1$, on factorise par $x^2$ au dénominateur :

$$f(x) = \dfrac{2\ln x}{x^2} \cdot \dfrac{1}{1 - \frac{\ln x}{x^2}}.$$

Par croissance comparée, $\dfrac{\ln x}{x^2} \to 0$ en $+\infty$ ; donc le premier facteur tend vers $0$ et le second vers $1$.

Conclusion : $\lim\limits_{x \to +\infty} f(x) = 0$ ; l'axe des abscisses est asymptote horizontale à $C$ en $+\infty$.

**2. a)** Pour $x > 0$, on applique $\left(\dfrac{u}{v}\right)' = \dfrac{u'v - uv'}{v^2}$ avec $u = 2\ln x$, $u' = \dfrac{2}{x}$, $v = x^2 - \ln x$, $v' = 2x - \dfrac{1}{x}$ :

$$f'(x) = \dfrac{\frac{2}{x}(x^2 - \ln x) - 2\ln x\left(2x - \frac{1}{x}\right)}{(x^2 - \ln x)^2} = \dfrac{2x - \frac{2\ln x}{x} - 4x\ln x + \frac{2\ln x}{x}}{(x^2 - \ln x)^2} = \dfrac{2x(1 - 2\ln x)}{(x^2 - \ln x)^2}.$$

*Signe.* $2x > 0$ et le dénominateur est positif, donc $f'(x)$ a le signe de $1 - 2\ln x$ :

$$f'(x) > 0 \iff \ln x < \dfrac{1}{2} \iff x < \sqrt{e}.$$

*Maximum.* Avec $\ln\sqrt{e} = \dfrac{1}{2}$ et $(\sqrt{e})^2 = e$ :

$$f(\sqrt{e}) = \dfrac{1}{e - \frac{1}{2}} = \dfrac{2}{2e - 1} \approx 0{,}45.$$

| $x$ | $0$ | | $\sqrt{e}$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | $0$ | $+$ | $0$ | $-$ | |
| $f(x)$ | $-2$ | $\nearrow$ | $\dfrac{2}{2e - 1}$ | $\searrow$ | $0$ |

**b)** La tangente au point d'abscisse $1$ a pour équation $y = f'(1)(x - 1) + f(1)$. On calcule :

$$f(1) = \dfrac{0}{1 - 0} = 0, \qquad f'(1) = \dfrac{2 \times 1 \times (1 - 0)}{(1 - 0)^2} = 2.$$

Conclusion : la tangente a pour équation $y = 2(x - 1)$, soit $y = 2x - 2$.

**c)** La courbe part de $(0 ; -2)$ avec une tangente horizontale, croise l'axe des abscisses en $(1 ; 0)$ avec la pente $2$, atteint son maximum $\dfrac{2}{2e - 1} \approx 0{,}45$ en $\sqrt{e} \approx 1{,}65$, puis décroît vers $0$ (asymptote $y = 0$).

**3. a)** *Dérivabilité.* $g(t) = tf(t)$ est continue sur $[1 ; +\infty[$ (produit de fonctions continues). D'après le théorème fondamental, $F$, qui est la primitive de $g$ s'annulant en $1$, est dérivable sur $[1 ; +\infty[$ et

$$F'(x) = g(x) = xf(x) = \dfrac{2x\ln x}{x^2 - \ln x}.$$

*Signe.* Pour $x \geq 1$ : $2x > 0$, $\ln x \geq 0$ et $x^2 - \ln x > 0$, donc $F'(x) \geq 0$.

Conclusion : **$F$ est croissante** sur $[1 ; +\infty[$.

**b)** *Inégalité.* Pour $t \geq 1$, on met au même dénominateur :

$$g(t) - \dfrac{2\ln t}{t} = 2\ln t\left(\dfrac{t}{t^2 - \ln t} - \dfrac{1}{t}\right) = 2\ln t \cdot \dfrac{t^2 - (t^2 - \ln t)}{t(t^2 - \ln t)} = \dfrac{2(\ln t)^2}{t(t^2 - \ln t)} \geq 0.$$

Donc $g(t) \geq \dfrac{2\ln t}{t}$ pour $t \geq 1$.

*Limite.* Par croissance de l'intégrale (pour $x \geq 1$), et en reconnaissant $\dfrac{2\ln t}{t} = 2u'u$ avec $u = \ln t$ :

$$F(x) \geq \int_1^x \dfrac{2\ln t}{t}\,dt = \Big[(\ln t)^2\Big]_1^x = (\ln x)^2.$$

Comme $(\ln x)^2 \to +\infty$, par comparaison :

Conclusion : $\lim\limits_{x \to +\infty} F(x) = +\infty$.

**c)** On rassemble : $F(1) = \displaystyle\int_1^1 g = 0$, $F'(1) = 0$, $F$ est croissante, de limite $+\infty$.

| $x$ | $1$ | | $+\infty$ |
|---|---|---|---|
| $F'(x)$ | $0$ | $+$ | |
| $F(x)$ | $0$ | $\nearrow$ | $+\infty$ |
