**1. a)** On écrit le terme $\dfrac{1 + \ln x}{x}$ comme un produit dont on connaît les limites en $0^+$ ; il n'y a pas de forme indéterminée.

$\dfrac{1 + \ln x}{x} = \dfrac{1}{x}(1 + \ln x)$ avec $\lim\limits_{x \to 0^+} \dfrac{1}{x} = +\infty$ et $\lim\limits_{x \to 0^+}(1 + \ln x) = -\infty$, donc ce produit tend vers $-\infty$ ; comme $x - 1 \to -1$, $\lim\limits_{x \to 0^+} f(x) = -\infty$.

Conclusion : la droite $x = 0$ est **asymptote verticale** à $(C)$.

**b)** On utilise la croissance comparée $\lim\limits_{x \to +\infty}\dfrac{\ln x}{x} = 0$. Une droite $y = ax + b$ est asymptote si $f(x) - (ax + b) \to 0$.

$\lim\limits_{x \to +\infty} \dfrac{1}{x} = 0$ et $\lim\limits_{x \to +\infty} \dfrac{\ln x}{x} = 0$, donc $\lim\limits_{x \to +\infty} f(x) = +\infty$ et
$$\lim\limits_{x \to +\infty} \big(f(x) - (x - 1)\big) = \lim\limits_{x \to +\infty} \dfrac{1 + \ln x}{x} = 0.$$

Conclusion : la droite $\Delta : y = x - 1$ est **asymptote oblique** à $(C)$ en $+\infty$.

**c)** La position relative est donnée par le signe de $f(x) - (x - 1)$.

$f(x) - (x - 1) = \dfrac{1 + \ln x}{x}$ a le signe de $1 + \ln x$ (car $x > 0$), qui s'annule pour $\ln x = -1$, soit $x = \dfrac{1}{e}$.

Conclusion :
- sur $\left]0;\dfrac{1}{e}\right[$, $(C)$ est **au-dessous** de $\Delta$ ;
- sur $\left]\dfrac{1}{e};+\infty\right[$, $(C)$ est **au-dessus** de $\Delta$ ;
- elles se coupent au point $\left(\dfrac{1}{e};\dfrac{1}{e} - 1\right)$.

**2. a)** On remplace $x$ par $\dfrac{1}{\sqrt{2}} = 2^{-1/2}$ et on utilise $\ln(a^r) = r\ln a$.

Conclusion : $g\left(\dfrac{1}{\sqrt{2}}\right) = \dfrac{1}{2} - \ln\left(2^{-1/2}\right) = \dfrac{1}{2} + \dfrac{\ln 2}{2} = \dfrac{1 + \ln 2}{2}$.

**b)** On dérive terme à terme : $(x^2)' = 2x$ et $(\ln x)' = \dfrac{1}{x}$, puis on réduit au même dénominateur.

Conclusion : $g'(x) = 2x - \dfrac{1}{x} = \dfrac{2x^2 - 1}{x}$.

**c)** On étudie le signe de $g'$, on dresse le tableau, puis on utilise le minimum : si le minimum est strictement positif, $g$ l'est partout. En $0^+$, $-\ln x \to +\infty$ ; en $+\infty$, $g(x) = x^2\left(1 - \dfrac{\ln x}{x^2}\right) \to +\infty$.

Sur $]0;+\infty[$, $g'(x)$ a le signe de $2x^2 - 1$ : négatif sur $\left]0;\dfrac{1}{\sqrt{2}}\right]$, positif sur $\left[\dfrac{1}{\sqrt{2}};+\infty\right[$.

| $x$ | $0$ | | $\frac{1}{\sqrt{2}}$ | | $+\infty$ |
|---|---|---|---|---|---|
| $g'(x)$ | ‖ | $-$ | $0$ | $+$ | |
| $g(x)$ | ‖ $+\infty$ | ↘ | $\frac{1 + \ln 2}{2}$ | ↗ | $+\infty$ |

Conclusion : le minimum de $g$ est $\dfrac{1 + \ln 2}{2} > 0$, donc $g(x) > 0$ pour tout $x > 0$.

**3. a)** On dérive $x - 1$ (dérivée $1$) et le quotient $\dfrac{1 + \ln x}{x}$ avec $\left(\dfrac{u}{v}\right)' = \dfrac{u'v - uv'}{v^2}$, puis on réduit au même dénominateur.

Conclusion : $f'(x) = 1 + \dfrac{\frac{1}{x} \cdot x - (1 + \ln x)}{x^2} = 1 - \dfrac{\ln x}{x^2} = \dfrac{x^2 - \ln x}{x^2} = \dfrac{g(x)}{x^2}$.

**b)** Le signe de $f'$ est celui de $g$, strictement positif d'après 2. c).

Conclusion : $f'(x) > 0$ : $f$ est strictement croissante sur $]0;+\infty[$, de $-\infty$ à $+\infty$.

| $x$ | $0$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | ‖ | $+$ | |
| $f(x)$ | ‖ $-\infty$ | ↗ | $+\infty$ |

**4. a)** Théorème de la bijection : une fonction continue et strictement monotone sur un intervalle réalise une bijection sur l'intervalle délimité par ses limites aux bornes.

Conclusion : $f$ est continue et strictement croissante sur $]0;+\infty[$ : elle réalise une bijection de $]0;+\infty[$ sur $J = \mathbb{R}$.

**b)** $0$ a un unique antécédent par la bijection ; pour l'encadrer, on vérifie que $f$ change de signe entre $\dfrac{1}{e}$ et $\dfrac{1}{2}$.

$0 \in J$, donc l'équation $f(x) = 0$ a une unique solution $\alpha$.

$f\left(\dfrac{1}{e}\right) = \dfrac{1}{e} - 1 + 0 \approx -0{,}63 < 0$ et $f\left(\dfrac{1}{2}\right) = -\dfrac{1}{2} + 2(1 - \ln 2) = \dfrac{3}{2} - 2\ln 2 \approx 0{,}11 > 0$.

Conclusion : $f$ étant croissante, donc $\dfrac{1}{e} < \alpha < \dfrac{1}{2}$ (en fait $\alpha \approx 0{,}472$).

**5. a)** Deux droites sont parallèles si elles ont le même coefficient directeur ; celui de la tangente au point d'abscisse $x$ est $f'(x)$.

La tangente est parallèle à $\Delta$ (coefficient directeur $1$) $\iff f'(x) = 1 \iff \dfrac{\ln x}{x^2} = 0 \iff \ln x = 0 \iff x = 1$.

Conclusion : $f(1) = 1$ : c'est le point $(1;1)$, et la tangente y a pour équation $(T) : y = 1 \times (x - 1) + 1$, soit $(T) : y = x$.

**b)** On utilise tous les éléments trouvés : asymptotes, intersections et tangente.

Conclusion : on trace $\Delta$, $(T)$, l'asymptote $x = 0$, le point $\left(\dfrac{1}{e};\dfrac{1}{e} - 1\right)$ commun à $(C)$ et $\Delta$, le point $(\alpha;0)$ et le point de contact $(1;1)$.

**c)** On transforme l'équation pour la lire comme l'intersection de $(C)$ avec une droite $D_m$ qui dépend de $m$, puis on compte les points communs.

Pour $x > 0$ :
$$(m + 1)x - 1 - \ln x = 0 \iff m + 1 = \dfrac{1 + \ln x}{x} \iff f(x) - (x - 1) = m + 1 \iff f(x) = x + m.$$

Les solutions sont les abscisses des points communs à $(C)$ et à la droite $D_m : y = x + m$, parallèle à $\Delta$.

La fonction $h(x) = \dfrac{1 + \ln x}{x}$ a pour dérivée $h'(x) = -\dfrac{\ln x}{x^2}$ : elle croît de $-\infty$ à $h(1) = 1$ sur $]0;1]$, puis décroît de $1$ vers $0$ (sans l'atteindre) sur $[1;+\infty[$. Donc :
- si $m > 0$ : **aucune solution** ($D_m$ est au-dessus de $(T)$) ;
- si $m = 0$ : **une solution**, $x = 1$ ($D_0 = (T)$ est tangente) ;
- si $-1 < m < 0$ : **deux solutions** ($D_m$ est entre $\Delta$ et $(T)$) ;
- si $m \le -1$ : **une solution**, dans $\left]0;\dfrac{1}{e}\right]$ ($D_m$ est $\Delta$ ou au-dessous).

Conclusion : le nombre de solutions est $0$, $1$, $2$ ou $1$ selon que $m > 0$, $m = 0$, $-1 < m < 0$ ou $m \le -1$.

**6. a)** L'aire entre deux courbes est l'intégrale de (courbe du dessus $-$ courbe du dessous). On reconnaît $u'u$ avec $u = \ln x$ pour le terme $\dfrac{\ln x}{x}$, de primitive $\dfrac{(\ln x)^2}{2}$.

Pour $x \ge 1$, $1 + \ln x > 0$, donc $(C)$ est au-dessus de $\Delta$ et
$$U_n = \int_n^{n+1} \dfrac{1 + \ln x}{x}\,dx = \left[\ln x + \dfrac{(\ln x)^2}{2}\right]_n^{n+1} = \ln\left(\dfrac{n + 1}{n}\right) + \dfrac{\big(\ln(n + 1)\big)^2 - (\ln n)^2}{2} \text{ cm}^2.$$

Conclusion : $U_n = \ln\left(\dfrac{n + 1}{n}\right) + \dfrac{\big(\ln(n + 1)\big)^2 - (\ln n)^2}{2}$ cm².

**b)** On factorise la différence de carrés $a^2 - b^2 = (a - b)(a + b)$ et on encadre, en utilisant $\ln(1 + u) \le u$.

$\ln\left(\dfrac{n + 1}{n}\right) = \ln\left(1 + \dfrac{1}{n}\right) \to 0$.

De plus $\big(\ln(n + 1)\big)^2 - (\ln n)^2 = \ln\left(1 + \dfrac{1}{n}\right)\big(\ln(n + 1) + \ln n\big)$, avec $0 < \ln\left(1 + \dfrac{1}{n}\right) \le \dfrac{1}{n}$. Ce produit est donc compris entre $0$ et $\dfrac{2\ln(n + 1)}{n}$, qui tend vers $0$.

Conclusion : donc $\lim\limits_{n \to +\infty} U_n = 0$ : l'aire entre $(C)$ et $\Delta$ sur une bande de largeur $1$ tend vers $0$, car $(C)$ se rapproche de son asymptote.
