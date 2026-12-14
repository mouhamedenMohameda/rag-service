**1.** *En $-\infty$.* $e^x \to 0$ et $e^x + 1 \to 1$, donc $\ln(e^x + 1) \to \ln 1 = 0$. Par produit, $\lim\limits_{x \to -\infty} f(x) = 0 \times 0 = 0$ : l'axe des abscisses est asymptote à $(C)$ en $-\infty$.

*En $+\infty$.* $e^x \to +\infty$ et $\ln(e^x + 1) \to +\infty$, donc par produit $\lim\limits_{x \to +\infty} f(x) = +\infty$.

*Quotient.* Pour $x \neq 0$ :

$$\dfrac{f(x)}{x} = \dfrac{e^x}{x} \times \ln(e^x + 1).$$

Par croissance comparée $\dfrac{e^x}{x} \to +\infty$, et $\ln(e^x + 1) \to +\infty$ : le produit tend vers $+\infty$.

Conclusion : asymptote $y = 0$ en $-\infty$ ; en $+\infty$, $(C)$ admet une **branche parabolique de direction l'axe $(Oy)$**.

**2. a)** $f$ est dérivable sur $\mathbb{R}$. On dérive le produit $e^x \times \ln(e^x + 1)$, avec $\big(\ln(e^x + 1)\big)' = \dfrac{e^x}{e^x + 1}$ :

$$f'(x) = e^x\ln(e^x + 1) + e^x \cdot \dfrac{e^x}{e^x + 1} = e^x\ln(e^x + 1) + \dfrac{e^{2x}}{e^x + 1}.$$

*Signe.* $e^x > 0$ et $e^x + 1 > 1$ donne $\ln(e^x + 1) > 0$ : les deux termes sont strictement positifs, donc $f'(x) > 0$ pour tout réel $x$.

| $x$ | $-\infty$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | | $+$ | |
| $f(x)$ | $0$ | $\nearrow$ | $+\infty$ |

**b)** D'après le **théorème de la bijection** (une fonction continue et strictement monotone sur un intervalle réalise une bijection de cet intervalle sur l'intervalle image), $f$, continue et strictement croissante sur $\mathbb{R}$, réalise une bijection de $\mathbb{R}$ sur

$$J = \left]\lim\limits_{x \to -\infty} f(x) ; \lim\limits_{x \to +\infty} f(x)\right[ = ]0 ; +\infty[.$$

Conclusion : $J = ]0 ; +\infty[$.

**c)** La courbe est au-dessus de l'axe des abscisses, s'en rapproche en $-\infty$ (asymptote), passe par le point $(0 ; \ln 2)$ car $f(0) = \ln 2 \approx 0{,}69$, est croissante, et monte en $+\infty$ avec une branche parabolique verticale.

**3. Méthode a.** *Recherche de $a$, $b$, $c$.* D'après 2. a), $f'(x) - f(x) = \dfrac{e^{2x}}{e^x + 1}$. On transforme cette fraction en écrivant $e^{2x} = e^x(e^x + 1) - e^x$ :

$$\dfrac{e^{2x}}{e^x + 1} = e^x - \dfrac{e^x}{e^x + 1} = e^x - \dfrac{1}{1 + e^{-x}}.$$

Puis, en écrivant $1 = (1 + e^{-x}) - e^{-x}$ : $\dfrac{1}{1 + e^{-x}} = 1 - \dfrac{e^{-x}}{1 + e^{-x}}$. Donc

$$f'(x) = f(x) + e^x - 1 + \dfrac{e^{-x}}{1 + e^{-x}}, \qquad a = 1,\ b = -1,\ c = 1.$$

*Calcul de $I$.* On isole $f$ et on intègre sur $[0 ; 1]$ :

$$f(x) = f'(x) - \left(e^x - 1 + \dfrac{e^{-x}}{1 + e^{-x}}\right).$$

Une primitive de $e^x - 1 + \dfrac{e^{-x}}{1 + e^{-x}}$ est $e^x - x - \ln(1 + e^{-x})$, car $\big[-\ln(1 + e^{-x})\big]' = -\dfrac{-e^{-x}}{1 + e^{-x}} = \dfrac{e^{-x}}{1 + e^{-x}}$. Donc

$$I = \Big[f(x)\Big]_0^1 - \Big[e^x - x - \ln(1 + e^{-x})\Big]_0^1 = \left(e\ln(e + 1) - \ln 2\right) - \left(e - 2 - \ln(1 + e^{-1}) + \ln 2\right).$$

Comme $\ln(1 + e^{-1}) = \ln\dfrac{e + 1}{e} = \ln(e + 1) - 1$ :

$$I = e\ln(e + 1) - \ln 2 - e + 2 + \ln(e + 1) - 1 - \ln 2.$$

Conclusion : $I = (e + 1)\ln(e + 1) - e + 1 - 2\ln 2$.

**Méthode b.** *Changement de variable.* On pose $t = e^x + 1$, donc $dt = e^x\,dx$ ; quand $x = 0$, $t = 2$, et quand $x = 1$, $t = e + 1$. Comme $f(x)\,dx = \ln(e^x + 1)\,e^x\,dx = \ln t\,dt$ :

$$I = \int_2^{e+1} \ln t\,dt.$$

*Intégration par parties*, avec $u = \ln t$, $u' = \dfrac{1}{t}$, $v' = 1$, $v = t$ :

$$\int \ln t\,dt = t\ln t - \int t \times \dfrac{1}{t}\,dt = t\ln t - t.$$

Donc

$$I = \Big[t\ln t - t\Big]_2^{e+1} = (e + 1)\ln(e + 1) - (e + 1) - 2\ln 2 + 2.$$

Conclusion : on retrouve

$$I = (e + 1)\ln(e + 1) - e + 1 - 2\ln 2 \approx 1{,}7785.$$
