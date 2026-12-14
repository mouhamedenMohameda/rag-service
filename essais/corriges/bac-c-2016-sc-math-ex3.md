On remarque que $f(x) = \dfrac{e^x - e^{-x}}{6}$ : on divise chaque terme du numérateur par $e^x$, puisque $\dfrac{e^{2x}}{e^x} = e^x$ et $\dfrac{1}{e^x} = e^{-x}$.

**1. a)** Parité : $\mathbb{R}$ est symétrique par rapport à $0$, et pour tout réel $x$, en remplaçant $x$ par $-x$ dans l'écriture simplifiée :
$$f(-x) = \dfrac{e^{-x} - e^{x}}{6} = -f(x).$$

Limite en $-\infty$ : $e^x \to 0$ et $e^{-x} \to +\infty$, donc le numérateur $e^x - e^{-x}$ tend vers $-\infty$.

Limite en $+\infty$ : pour une fonction impaire, $\lim\limits_{x \to +\infty} f(x) = -\lim\limits_{x \to -\infty} f(x)$.

Conclusion : $f(-x) = \dfrac{e^{-x} - e^{x}}{6} = -f(x)$ pour tout réel $x$ : $f$ est **impaire**. En $-\infty$ : $e^x \to 0$ et $e^{-x} \to +\infty$, donc $f(x) \to -\infty$. Comme $f$ est impaire, $\lim\limits_{x \to +\infty} f(x) = +\infty$.

**b)** On sépare le quotient en deux termes. En $+\infty$, $\dfrac{e^x}{x} \to +\infty$ par croissance comparée, et $\dfrac{e^{-x}}{x} \to 0$ :
$$\dfrac{f(x)}{x} = \dfrac{e^x}{6x} - \dfrac{e^{-x}}{6x} \to +\infty.$$

Une fonction qui tend vers l'infini avec $\dfrac{f(x)}{x} \to \infty$ a une branche parabolique de direction $(Oy)$.

Conclusion : $\dfrac{f(x)}{x} \to +\infty$ en $+\infty$ : **branche parabolique de direction $(Oy)$** (de même en $-\infty$ par symétrie par rapport à $O$).

**c)** On dérive l'écriture simplifiée ; la dérivée de $e^{-x}$ est $-e^{-x}$ :
$$f'(x) = \dfrac{e^x + e^{-x}}{6} > 0.$$
La dérivée est une somme de deux exponentielles, toujours strictement positive.

| $x$ | $-\infty$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $\frac{1}{3}$ | $+$ | |
| $f(x)$ | $-\infty$ | ↗ | $0$ | ↗ | $+\infty$ |

Conclusion : $f$ est strictement croissante sur $\mathbb{R}$, de $-\infty$ à $+\infty$, avec $f(0) = 0$.

**d)** On étudie la différence $g(x) = f(x) - x$ ; $g$ est impaire (différence de deux fonctions impaires) et $g(0) = 0$. Il suffit donc d'étudier $g$ sur $[0;+\infty[$.

Dérivée : $g'(x) = \dfrac{e^x + e^{-x}}{6} - 1$ s'annule pour $e^x + e^{-x} = 6$. En posant $X = e^x$, on obtient $X^2 - 6X + 1 = 0$, de racines $3 \pm 2\sqrt 2$. Avec $x > 0$, $X > 1$ : $e^x = 3 + 2\sqrt{2}$, soit $x_0 = \ln(3 + 2\sqrt{2}) \approx 1{,}76$. La dérivée est négative sur $[0;x_0]$ et positive au-delà.

Sur $[0;x_0]$, $g$ décroît depuis $g(0) = 0$ : $g(x) < 0$ pour $0 < x \le x_0$. Sur $[x_0;+\infty[$, $g$ est continue, strictement croissante, de $g(x_0) < 0$ à $+\infty$ (car $\dfrac{g(x)}{x} = \dfrac{f(x)}{x} - 1 \to +\infty$). Par le théorème des valeurs intermédiaires, elle s'annule une seule fois, en $\alpha$.

On encadre $\alpha$ : $g(2{,}8) \approx -0{,}07 < 0$ et $g(2{,}9) \approx 0{,}12 > 0$, donc $2{,}8 < \alpha < 2{,}9$ ($\alpha \approx 2{,}838$).

Conclusion : comme $g$ est impaire, les solutions de $f(x) = x$ sont exactement $-\alpha$, $0$ et $\alpha$.

**2. a)** On applique le théorème de la bijection à une fonction continue et strictement monotone sur un intervalle.

Conclusion : $f$ est continue et strictement croissante sur $\mathbb{R}$, de limites $-\infty$ et $+\infty$ : elle réalise une bijection de $\mathbb{R}$ sur $\mathbb{R}$.

**b)** On met au même dénominateur $36$ et on utilise $a^2 - b^2 = (a - b)(a + b)$ avec $a = e^x - e^{-x}$ et $b = e^x + e^{-x}$, de sorte que $a - b = -2e^{-x}$ et $a + b = 2e^x$, de produit $-4$ :
$$\big(f(x)\big)^2 - \big(f'(x)\big)^2 = \dfrac{(e^x - e^{-x})^2 - (e^x + e^{-x})^2}{36} = \dfrac{-4}{36} = -\dfrac{1}{9}.$$

On en tire $f'(x)^2 = f(x)^2 + \dfrac{1}{9}$. Comme $f'(x) > 0$ : $f'(x) = \sqrt{f(x)^2 + \dfrac{1}{9}} = \dfrac{\sqrt{9f(x)^2 + 1}}{3}$.

On applique la formule de la dérivée d'une réciproque : $f'$ ne s'annule jamais, donc $f^{-1}$ est dérivable en tout réel $x$, et $f\big(f^{-1}(x)\big) = x$.

Conclusion : pour tout réel $x$, $f^{-1}$ est dérivable en $x$ et
$$(f^{-1})'(x) = \dfrac{1}{f'\big(f^{-1}(x)\big)} = \dfrac{3}{\sqrt{9x^2 + 1}}.$$

**c)** D'après b), $(f^{-1})'(t) = \dfrac{3}{\sqrt{9t^2 + 1}}$ : $f^{-1}$ est une primitive de l'intégrande sur $\mathbb{R}$. Par ailleurs $f(0) = 0$, donc $f^{-1}(0) = 0$.

Conclusion : $f^{-1}$ est une primitive de $t \mapsto \dfrac{3}{\sqrt{9t^2 + 1}}$ et $f^{-1}(0) = 0$ (car $f(0) = 0$), donc $I(x) = f^{-1}(x) - f^{-1}(0) = f^{-1}(x)$.

**3) a)** Une rotation de centre $O$ et d'angle $\theta$ s'écrit $z' = e^{i\theta}z$. Ici $\theta = \dfrac{\pi}{2}$ et $e^{i\pi/2} = i$.

Conclusion : $z' = e^{i\pi/2}z = iz$. Avec $z = x + iy$ : $iz = -y + ix$, donc $x' = -y$ et $y' = x$.

**b)** Un point $M'$ est sur $(C_1) = r\big((C)\big)$ si et seulement si son antécédent $r^{-1}(M')$ est sur $(C)$. D'après a), $x = y'$ et $y = -x'$ : $r^{-1}(M')$ a pour coordonnées $(y';-x')$. Donc
$$M' \in (C_1) \iff -x' = f(y') \iff y' = f^{-1}(-x').$$

Calcul de $f^{-1}$ : on résout $y = f(x)$ en posant $X = e^x > 0$ ; l'équation $e^{2x} - 1 = 6ye^x$ devient $X^2 - 6yX - 1 = 0$, de discriminant $36y^2 + 4 > 0$. Le produit des racines vaut $-1$, donc une seule est positive :
$$y = f(x) \iff e^{2x} - 6ye^x - 1 = 0 \iff e^x = 3y + \sqrt{9y^2 + 1}.$$
Donc $f^{-1}(x) = \ln\left(3x + \sqrt{9x^2 + 1}\right)$ et, en remplaçant $x$ par $-x'$ :
$$y' = \ln\left(-3x' + \sqrt{9x'^2 + 1}\right) = h(x').$$

Le logarithme est bien défini : $\sqrt{9x'^2 + 1} > \sqrt{9x'^2} = |3x'| \ge 3x'$.

Conclusion : $(C_1)$ est la courbe de $h$.

**c)** On remplace $x$ par $-x$ dans l'expression de $h$ ; comme $9(-x)^2 = 9x^2$ :

Conclusion : $h(-x) = \ln\left(3x + \sqrt{9x^2 + 1}\right) = f^{-1}(x)$.

**4. a)** Un point $(x;y)$ est commun aux deux courbes si $y = f(x)$ et $y = f^{-1}(x)$, c'est-à-dire $y = f(x)$ et $x = f(y)$.

On montre que $x = y$. $f$ étant strictement croissante, si $f(x) = y$ et $f(y) = x$ avec $x < y$, on aurait $f(x) < f(y)$, soit $y < x$ : impossible. De même $y < x$ est impossible. Les points communs à $(C)$ et $(C')$ sont donc sur la droite $y = x$, et vérifient $f(x) = x$.

Conclusion : d'après 1. d), ce sont $O$, $(\alpha;\alpha)$ et $(-\alpha;-\alpha)$ : deux points autres que l'origine.

**b)** $(C')$ est la symétrique de $(C)$ par rapport à la droite $y = x$. Sur $]0;\alpha[$, on a vu en 1. d) que $g(x) < 0$, donc $f(x) < x$ ; par symétrie, $x < f^{-1}(x)$. Ainsi, sur $[0;\alpha]$, $f(x) \le x \le f^{-1}(x)$ ; le domaine est symétrique par rapport à $O$ et par rapport à $y = x$.

On calcule l'aire de la partie située sur $[0;\alpha]$ et on double ; par symétrie par rapport à $y = x$, l'aire entre la droite et $(C')$ égale l'aire entre $(C)$ et la droite :
$$\mathcal{A} = 2\int_0^\alpha \big(f^{-1}(x) - f(x)\big)\,dx = 4\int_0^\alpha \big(x - f(x)\big)\,dx = 2\alpha^2 - 4\int_0^\alpha f(x)\,dx.$$

Une primitive de $f$ est $\dfrac{e^x + e^{-x}}{6} = f'(x)$. Donc $\displaystyle\int_0^\alpha f(x)\,dx = \left[\dfrac{e^x + e^{-x}}{6}\right]_0^\alpha = f'(\alpha) - \dfrac{1}{3}$, et d'après 2. b) avec $f(\alpha) = \alpha$ : $f'(\alpha) = \dfrac{\sqrt{9\alpha^2 + 1}}{3}$.

Conclusion : $(C)$ et $(C')$ se tracent symétriquement par rapport à $y = x$, en se croisant en $O$, $(\alpha;\alpha)$ et $(-\alpha;-\alpha)$, et
$$\mathcal{A} = 2\alpha^2 + \dfrac{4}{3} - \dfrac{4}{3}\sqrt{9\alpha^2 + 1} \text{ u.a.} \approx 6{,}02 \text{ u.a.}$$
