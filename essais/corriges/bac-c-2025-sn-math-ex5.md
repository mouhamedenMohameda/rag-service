**1. a)** On utilise $\lim\limits_{x \to -\infty} e^x = 0$ et $\lim\limits_{x \to +\infty} e^x = +\infty$, puis les opérations sur les limites (racine, inverse).

En $-\infty$ : $e^x \to 0$, donc $1 + e^x \to 1$ et $f(x) \to \dfrac{1}{\sqrt{1}} = 1$ : asymptote horizontale $y = 1$. En $+\infty$ : $\sqrt{1 + e^x} \to +\infty$, donc $f(x) \to 0$ : asymptote horizontale $y = 0$.

Conclusion : $\lim\limits_{x \to -\infty} f(x) = 1$ et $\lim\limits_{x \to +\infty} f(x) = 0$ ; $C$ admet les asymptotes horizontales $y = 1$ en $-\infty$ et $y = 0$ en $+\infty$.

**b)** On écrit $f(x) = (1 + e^x)^{-1/2}$ et on dérive avec $(u^r)' = r\,u'\,u^{r-1}$, où $u = 1 + e^x$, $u' = e^x$.
$$f'(x) = -\dfrac{1}{2}e^x(1 + e^x)^{-3/2} = -\dfrac{e^x}{2(1 + e^x)\sqrt{1 + e^x}} < 0.$$

$e^x > 0$ et le dénominateur est strictement positif, donc $f'(x) < 0$ sur $\mathbb{R}$. $f(0) = \dfrac{1}{\sqrt{2}}$.

Conclusion :

| $x$ | $-\infty$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | | $-$ | |
| $f(x)$ | $1$ | ↘ | $0$ |

**c)** Théorème de la bijection : une fonction continue et strictement monotone sur un intervalle réalise une bijection de cet intervalle sur l'intervalle image.

$f$ est continue (composée de fonctions continues) et strictement décroissante sur $\mathbb{R}$, de $1$ à $0$ (limites non atteintes).

Conclusion : $f$ réalise une bijection de $\mathbb{R}$ sur $J = ]0;1[$.

**2. a)** La réciproque d'une bijection strictement monotone a le même sens de variation, et les limites s'échangent : $g$ va de $J$ dans $\mathbb{R}$.

Quand $x \to 0^+$, $g(x) \to +\infty$ (car $f(t) \to 0$ quand $t \to +\infty$) ; quand $x \to 1^-$, $g(x) \to -\infty$.

Conclusion : $g$ est définie sur $]0;1[$ et a le même sens de variation que $f$ :

| $x$ | $0$ | | $1$ |
|---|---|---|---|
| $g(x)$ | $+\infty$ | ↘ | $-\infty$ |

**b)** On résout $y = f(x)$ en exprimant $x$ en fonction de $y$, puis on dérive l'expression obtenue.

Pour $y \in ]0;1[$ : $y = \dfrac{1}{\sqrt{1 + e^x}} \iff 1 + e^x = \dfrac{1}{y^2} \iff e^x = \dfrac{1 - y^2}{y^2} \iff x = \ln\left(\dfrac{1 - y^2}{y^2}\right)$ (avec $\dfrac{1 - y^2}{y^2} > 0$). Donc, pour $x \in J$ :
$$g(x) = \ln(1 - x^2) - 2\ln x.$$

On dérive terme à terme, avec $\big(\ln u\big)' = \dfrac{u'}{u}$ :
$$g'(x) = \dfrac{-2x}{1 - x^2} - \dfrac{2}{x} = \dfrac{-2x^2 - 2(1 - x^2)}{x(1 - x^2)} = \dfrac{-2}{x(1 - x^2)}.$$

Conclusion : $g(x) = \ln(1 - x^2) - 2\ln x$ et $g'(x) = \dfrac{-2}{x(1 - x^2)}$ sur $J$.

**3. a)** On met $\dfrac{1}{t}$ en facteur pour faire apparaître une somme géométrique de raison $t^2$, puis on reconnaît $g'$.

$S_n(t) = \dfrac{1}{t}\displaystyle\sum_{k=0}^{n-1}(t^2)^k = \dfrac{1}{t} \times \dfrac{1 - t^{2n}}{1 - t^2}$ (suite géométrique de raison $t^2 \neq 1$). Or $-\dfrac{1}{2}g'(t) = \dfrac{1}{t(1 - t^2)}$.

Conclusion : $S_n(t) = -\dfrac{1}{2}g'(t)\big(1 - t^{2n}\big)$.

**b)** On encadre le facteur $1 - t^{2n}$ sur $\left[\dfrac{1}{3};\dfrac{1}{2}\right]$, on multiplie par $-\dfrac{1}{2}g'(t) > 0$, puis on intègre (l'intégrale conserve l'ordre).

Pour $t \in \left[\dfrac{1}{3};\dfrac{1}{2}\right]$ : $\dfrac{1}{3^{2n}} \le t^{2n} \le \dfrac{1}{2^{2n}}$, donc $1 - \dfrac{1}{2^{2n}} \le 1 - t^{2n} \le 1 - \dfrac{1}{3^{2n}}$ ; et $-\dfrac{1}{2}g'(t) > 0$. En intégrant :
$$\left(1 - \dfrac{1}{2^{2n}}\right)K \le \int_{1/3}^{1/2}S_n(t)\,dt \le \left(1 - \dfrac{1}{3^{2n}}\right)K, \quad K = -\dfrac{1}{2}\int_{1/3}^{1/2}g'(t)\,dt = -\dfrac{1}{2}\left(g\left(\dfrac{1}{2}\right) - g\left(\dfrac{1}{3}\right)\right).$$

$g\left(\dfrac{1}{2}\right) = \ln\dfrac{3}{4} + 2\ln 2 = \ln 3$ et $g\left(\dfrac{1}{3}\right) = \ln\dfrac{8}{9} + 2\ln 3 = \ln 8$, donc $K = -\dfrac{1}{2}\ln\dfrac{3}{8}$.

Conclusion : $\left(1 - \dfrac{1}{2^{2n}}\right)K = \left(-\dfrac{1}{2} + \dfrac{1}{2 \times 2^{2n}}\right)\ln\dfrac{3}{8}$, et de même pour la borne de droite : c'est l'encadrement demandé.

**c)** On isole le terme $k = 0$ (qui vaut $t^{-1} = \dfrac{1}{t}$) et on intègre les autres termes un par un ; puis on passe à la limite dans l'encadrement de b).

$S_n(t) = \dfrac{1}{t} + \displaystyle\sum_{k=1}^{n-1}t^{2k-1}$, donc
$$\int_{1/3}^{1/2}S_n(t)\,dt = \ln\dfrac{3}{2} + \sum_{k=1}^{n-1}\left[\dfrac{t^{2k}}{2k}\right]_{1/3}^{1/2} = \ln\dfrac{3}{2} + \sum_{k=1}^{n-1}\dfrac{1}{2k}\left(\dfrac{1}{4^k} - \dfrac{1}{9^k}\right).$$

(En effet $\ln\dfrac{1}{2} - \ln\dfrac{1}{3} = \ln\dfrac{3}{2}$.) Comme $\dfrac{1}{2^{2n}} \to 0$ et $\dfrac{1}{3^{2n}} \to 0$, les deux bornes de b) tendent vers $-\dfrac{1}{2}\ln\dfrac{3}{8} = \dfrac{1}{2}\ln\dfrac{8}{3}$ ; par les gendarmes, l'intégrale tend vers cette valeur. Donc
$$\lim\limits_{n \to +\infty}\sum_{k=1}^{n-1}\dfrac{1}{2k}\left(\dfrac{1}{4^k} - \dfrac{1}{9^k}\right) = \dfrac{1}{2}\ln\dfrac{8}{3} - \ln\dfrac{3}{2} = \ln\left(\dfrac{2}{3}\sqrt{\dfrac{8}{3}}\right) = \ln\left(\dfrac{4}{3}\sqrt{\dfrac{2}{3}}\right),$$
car $\dfrac{2}{3}\sqrt{\dfrac{8}{3}} = \dfrac{2}{3} \times 2\sqrt{\dfrac{2}{3}}$.

Conclusion : la limite vaut $\ln\left(\dfrac{4}{3}\sqrt{\dfrac{2}{3}}\right)$.
