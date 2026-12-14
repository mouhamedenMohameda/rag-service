**1. a)** On étudie la continuité de $g$ à droite de $0$, puis sa limite en $+\infty$.

Continuité en $0^+$ : pour $x > 0$, $g(x) = 1 + x^3 - 3x^3\ln x$. On sait que $\displaystyle\lim_{x \to 0^+} x^3 = 0$ et, par croissances comparées, $\displaystyle\lim_{x \to 0^+} x^3\ln x = 0$. Donc
$$\lim_{x \to 0^+} g(x) = 1 + 0 - 0 = 1 = g(0).$$
La fonction $g$ est donc continue à droite de $0$.

Limite en $+\infty$ : on factorise par $x^3$ :
$$g(x) = 1 + x^3(1 - 3\ln x).$$
Quand $x \to +\infty$, $x^3 \to +\infty$ et $1 - 3\ln x \to -\infty$ ; par produit, $x^3(1 - 3\ln x) \to -\infty$.

Conclusion : $g$ est continue en $0^+$ et $\displaystyle\lim_{x \to +\infty} g(x) = -\infty$.

**b)** On calcule la dérivée de $g$ sur $]0 ; +\infty[$. Le terme $x^3\ln x$ se dérive avec $(uv)' = u'v + uv'$ : $(x^3\ln x)' = 3x^2\ln x + x^3 \times \dfrac{1}{x} = 3x^2\ln x + x^2$. Donc
$$g'(x) = 3x^2 - 3\left(3x^2\ln x + x^2\right) = 3x^2 - 9x^2\ln x - 3x^2 = -9x^2\ln x.$$

Comme $x^2 > 0$, $g'(x)$ est du signe de $-\ln x$ : $g'(x) > 0$ sur $]0 ; 1[$, $g'(1) = 0$ et $g'(x) < 0$ sur $]1 ; +\infty[$. On calcule $g(1) = 1 + 1 - 0 = 2$.

| $x$ | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $g'(x)$ | | $+$ | $0$ | $-$ | |
| $g(x)$ | $1$ | $\nearrow$ | $2$ | $\searrow$ | $-\infty$ |

Conclusion : $g'(x) = -9x^2\ln x$ ; $g$ est croissante sur $[0 ; 1]$, décroissante sur $[1 ; +\infty[$, avec un maximum $g(1) = 2$.

**c)** On étudie l'équation $g(x) = 0$ sur chacun des deux intervalles de monotonie.

Sur $]0 ; 1]$ : $g$ est croissante et $g(0) = 1$, donc $g(x) \geq 1 > 0$. L'équation n'a pas de solution dans cet intervalle.

Sur $[1 ; +\infty[$ : $g$ est continue et strictement décroissante, $g(1) = 2 > 0$ et $\displaystyle\lim_{x \to +\infty} g(x) = -\infty$. D'après le théorème des valeurs intermédiaires (corollaire pour une fonction strictement monotone), l'équation $g(x) = 0$ admet une unique solution $\alpha$ dans $[1 ; +\infty[$.

Encadrement : $g(1) = 2 > 0$ et $g(2) = 1 + 8 - 24\ln 2 = 9 - 24\ln 2 \approx -7{,}6 < 0$. Comme $g$ change de signe entre $1$ et $2$, on a $1 < \alpha < 2$.

Signe de $g$ : sur $[0 ; 1]$, $g > 0$ ; sur $[1 ; \alpha[$, $g$ décroît de $2$ à $0$, donc $g > 0$ ; sur $]\alpha ; +\infty[$, $g < 0$.

Conclusion : l'équation $g(x) = 0$ a une unique solution $\alpha$ dans $]0 ; +\infty[$, avec $1 < \alpha < 2$ ; $g(x) > 0$ sur $[0 ; \alpha[$, $g(\alpha) = 0$ et $g(x) < 0$ sur $]\alpha ; +\infty[$.

**2. a)** On cherche les limites de $f(x) = \dfrac{\ln x}{1 + x^3}$ aux bornes de $]0 ; +\infty[$.

En $0^+$ : $\displaystyle\lim_{x \to 0^+} \ln x = -\infty$ et $\displaystyle\lim_{x \to 0^+} (1 + x^3) = 1$. Par quotient,
$$\lim_{x \to 0^+} f(x) = -\infty.$$

En $+\infty$ : la forme est indéterminée ($\frac{\infty}{\infty}$). On factorise le dénominateur par $x^3$ :
$$f(x) = \dfrac{\ln x}{x^3} \times \dfrac{1}{1 + \frac{1}{x^3}}.$$
Par croissances comparées, $\dfrac{\ln x}{x^3} \to 0$, et $\dfrac{1}{1 + \frac{1}{x^3}} \to 1$. Donc $\dfrac{\ln x}{x^3}\cdot\dfrac{1}{1 + \frac{1}{x^3}} \to 0$.

Conclusion : $\displaystyle\lim_{x \to 0^+} f(x) = -\infty$ et $\displaystyle\lim_{x \to +\infty} f(x) = 0$.

**b)** La fonction $f$ est dérivable sur $]0 ; +\infty[$ comme quotient de fonctions dérivables dont le dénominateur ne s'annule pas. Avec $\left(\dfrac{u}{v}\right)' = \dfrac{u'v - uv'}{v^2}$, où $u = \ln x$ et $v = 1 + x^3$ :
$$f'(x) = \dfrac{\frac{1}{x}(1 + x^3) - 3x^2\ln x}{(1 + x^3)^2}.$$

On multiplie numérateur et dénominateur par $x > 0$ :
$$f'(x) = \dfrac{1 + x^3 - 3x^3\ln x}{x(1 + x^3)^2} = \dfrac{g(x)}{x(1 + x^3)^2}.$$

Comme $x(1 + x^3)^2 > 0$ sur $]0 ; +\infty[$, $f'(x)$ a le signe de $g(x)$, étudié en 1. c) : $f$ est croissante sur $]0 ; \alpha]$ et décroissante sur $[\alpha ; +\infty[$.

| $x$ | $0$ | | $\alpha$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | |
| $f(x)$ | $-\infty$ | $\nearrow$ | $f(\alpha)$ | $\searrow$ | $0$ |

Conclusion : $f'(x) = \dfrac{g(x)}{x(1 + x^3)^2}$ ; $f$ admet un maximum $f(\alpha)$ en $x = \alpha$.

**3. a)** La fonction $f$ est continue sur $[1 ; +\infty[$. D'après le théorème fondamental, la fonction $F : x \mapsto \displaystyle\int_1^x f(t)\,dt$ est la primitive de $f$ sur $[1 ; +\infty[$ qui s'annule en $1$. Elle est donc dérivable et
$$F'(x) = f(x) = \dfrac{\ln x}{1 + x^3}.$$

Pour $x \geq 1$, on a $\ln x \geq 0$ et $1 + x^3 > 0$, donc $F'(x) \geq 0$ (et $F'(x) > 0$ pour $x > 1$).

Conclusion : $F$ est dérivable sur $[1 ; +\infty[$, $F'(x) = \dfrac{\ln x}{1 + x^3}$, et **$F$ est croissante** sur $[1 ; +\infty[$.

**b)** On compare les dénominateurs, puis on utilise que $\ln t \geq 0$ pour $t \geq 1$.

Pour $t \geq 1$ : d'une part $t^3 \leq 1 + t^3$ ; d'autre part, en développant, $(1 + t)^3 = 1 + 3t + 3t^2 + t^3 \geq 1 + t^3$, car $3t + 3t^2 \geq 0$. Donc
$$0 < t^3 \leq 1 + t^3 \leq (1 + t)^3.$$

La fonction inverse étant décroissante sur $]0 ; +\infty[$ :
$$\dfrac{1}{(1 + t)^3} \leq \dfrac{1}{1 + t^3} \leq \dfrac{1}{t^3}.$$

On multiplie par $\ln t \geq 0$, ce qui conserve le sens des inégalités.

Conclusion : pour tout $t \geq 1$, $\dfrac{\ln t}{(1 + t)^3} \leq \dfrac{\ln t}{1 + t^3} \leq \dfrac{\ln t}{t^3}$, c'est-à-dire $\dfrac{\ln t}{(1 + t)^3} \leq f(t) \leq \dfrac{\ln t}{t^3}$.

**c)** On intègre par parties sur $[1 ; x]$. On pose $u(t) = \ln t$, donc $u'(t) = \dfrac{1}{t}$, et $v'(t) = t^{-3}$, donc $v(t) = -\dfrac{1}{2t^2}$. Ces fonctions sont dérivables à dérivées continues sur $[1 ; x]$.

$$\int_1^x \dfrac{\ln t}{t^3}\,dt = \Big[-\dfrac{\ln t}{2t^2}\Big]_1^x - \int_1^x \dfrac{1}{t}\times\left(-\dfrac{1}{2t^2}\right)dt = -\dfrac{\ln x}{2x^2} + \dfrac{1}{2}\int_1^x t^{-3}\,dt,$$
car $\ln 1 = 0$. Ensuite
$$\dfrac{1}{2}\int_1^x t^{-3}\,dt = \dfrac{1}{2}\Big[-\dfrac{1}{2t^2}\Big]_1^x = \dfrac{1}{2}\left(-\dfrac{1}{2x^2} + \dfrac{1}{2}\right) = \dfrac{1}{4} - \dfrac{1}{4x^2}.$$

Conclusion : pour tout $x > 1$,
$$\int_1^x \dfrac{\ln t}{t^3}\,dt = \dfrac{1}{4} - \dfrac{1}{4x^2} - \dfrac{\ln x}{2x^2}.$$

**d)** On réduit le membre de droite au même dénominateur $t(1 + t)^2$ et on identifie les numérateurs :
$$\dfrac{a}{t} + \dfrac{b}{1 + t} + \dfrac{c}{(1 + t)^2} = \dfrac{a(1 + t)^2 + bt(1 + t) + ct}{t(1 + t)^2}.$$
Le numérateur s'écrit $(a + b)t^2 + (2a + b + c)t + a$. Il doit être égal à $1$ pour tout $t > 0$, d'où le système
$$a = 1, \qquad a + b = 0, \qquad 2a + b + c = 0.$$
On obtient $a = 1$, $b = -1$ et $c = -2 + 1 = -1$.

Vérification : $(1 + t)^2 - t(1 + t) - t = 1 + 2t + t^2 - t - t^2 - t = 1$ ✓.

Conclusion : $a = 1$, $b = -1$, $c = -1$, c'est-à-dire $\dfrac{1}{t(1 + t)^2} = \dfrac{1}{t} - \dfrac{1}{1 + t} - \dfrac{1}{(1 + t)^2}$.

**4. a)** On intègre l'encadrement de 3. b) sur $[1 ; x]$ (avec $1 < x$), ce qui conserve les inégalités :
$$\int_1^x \dfrac{\ln t}{(1 + t)^3}\,dt \leq F(x) \leq \int_1^x \dfrac{\ln t}{t^3}\,dt.$$

*Majoration* : d'après 3. c), $F(x) \leq \dfrac{1}{4} - \dfrac{1}{4x^2} - \dfrac{\ln x}{2x^2}$.

*Minoration* : on calcule $K(x) = \displaystyle\int_1^x \dfrac{\ln t}{(1 + t)^3}\,dt$ par parties, avec $u(t) = \ln t$, $u'(t) = \dfrac{1}{t}$, $v'(t) = (1 + t)^{-3}$ et $v(t) = -\dfrac{1}{2(1 + t)^2}$ :
$$K(x) = \Big[-\dfrac{\ln t}{2(1 + t)^2}\Big]_1^x + \dfrac{1}{2}\int_1^x \dfrac{dt}{t(1 + t)^2} = -\dfrac{\ln x}{2(1 + x)^2} + \dfrac{1}{2}\int_1^x \dfrac{dt}{t(1 + t)^2}.$$

D'après 3. d), une primitive de $\dfrac{1}{t(1 + t)^2}$ sur $[1 ; x]$ est $\ln t - \ln(1 + t) + \dfrac{1}{1 + t}$. Donc
$$\int_1^x \dfrac{dt}{t(1 + t)^2} = \ln\dfrac{x}{x + 1} + \dfrac{1}{x + 1} - \left(0 - \ln 2 + \dfrac{1}{2}\right) = -\ln\dfrac{x + 1}{x} + \dfrac{1}{x + 1} + \ln 2 - \dfrac{1}{2}.$$

En reportant dans $K(x)$ :
$$K(x) = -\dfrac{\ln x}{2(1 + x)^2} - \dfrac{1}{2}\ln\dfrac{x + 1}{x} + \dfrac{1}{2(x + 1)} + \dfrac{\ln 2}{2} - \dfrac{1}{4}.$$
Enfin $\dfrac{\ln 2}{2} - \dfrac{1}{4} = \dfrac{2\ln 2 - 1}{4} = -\dfrac{1 - 2\ln 2}{4}$.

Conclusion : pour tout $x > 1$,
$$-\dfrac{\ln x}{2(1 + x)^2} - \dfrac{1}{2}\ln\left(\dfrac{x + 1}{x}\right) + \dfrac{1}{2(x + 1)} - \dfrac{1 - 2\ln 2}{4} \leq F(x) \leq \dfrac{1}{4} - \dfrac{1}{4x^2} - \dfrac{\ln x}{2x^2}.$$

**b)** On fait tendre $x$ vers $+\infty$ dans chaque membre de l'encadrement de 4. a).

Minorant :
- $\dfrac{\ln x}{2(1 + x)^2} = \dfrac{\ln x}{x^2} \times \dfrac{x^2}{2(1 + x)^2} \to 0 \times \dfrac{1}{2} = 0$ (croissances comparées) ;
- $\dfrac{x + 1}{x} = 1 + \dfrac{1}{x} \to 1$, donc $\ln\dfrac{x + 1}{x} \to 0$ ;
- $\dfrac{1}{2(x + 1)} \to 0$.

Le minorant tend donc vers $-\dfrac{1 - 2\ln 2}{4} = -\dfrac{1}{4} + \dfrac{1}{2}\ln 2$.

Majorant : $\dfrac{1}{4x^2} \to 0$ et $\dfrac{\ln x}{2x^2} \to 0$, donc le majorant tend vers $\dfrac{1}{4}$.

Les inégalités larges se conservent par passage à la limite. Puisque $F(x) \to \ell$ :
$$-\dfrac{1}{4} + \dfrac{1}{2}\ln 2 \leq \ell \leq \dfrac{1}{4}.$$

Conclusion : $-\dfrac{1}{4} + \dfrac{1}{2}\ln 2 \leq \ell \leq \dfrac{1}{4}$ (soit environ $0{,}097 \leq \ell \leq 0{,}25$).

**c)** On rassemble les informations obtenues sur $F$.

- $F(1) = \displaystyle\int_1^1 f(t)\,dt = 0$ : la courbe part du point $(1 ; 0)$.
- $F'(1) = f(1) = \dfrac{\ln 1}{2} = 0$ : la tangente en ce point est horizontale.
- $F$ est croissante sur $[1 ; +\infty[$ et $\displaystyle\lim_{x \to +\infty} F(x) = \ell$ : la droite $y = \ell$ est asymptote horizontale en $+\infty$.

Conclusion : la courbe de $F$ part de $(1 ; 0)$ avec une tangente horizontale, monte, puis se rapproche de la droite horizontale $y = \ell$ (asymptote) sans la dépasser, avec $\ell$ compris entre environ $0{,}097$ et $0{,}25$.
