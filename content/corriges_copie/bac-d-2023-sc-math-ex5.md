**1. a)** On regarde la limite de chaque facteur en $0^+$, avec $\lim\limits_{x \to 0^+} \ln x = -\infty$ : le produit de deux facteurs qui tendent vers $-\infty$ tend vers $+\infty$. Une limite infinie en $0$ donne une asymptote verticale.
$$(-\infty) \times (-\infty) = +\infty$$

Conclusion : quand $x \to 0^+$, $\ln x \to -\infty$ et $-1 + \ln x \to -\infty$ : le produit tend vers $+\infty$. **$\lim\limits_{x \to 0^+} f(x) = +\infty$** : la droite $x = 0$ est asymptote verticale à $(C)$.

**b)** On développe $f(x)$. En $+\infty$, la forme $+\infty - \infty$ se lève en écrivant $\ln x(\ln x - 1)$. Pour $\dfrac{f(x)}{x}$, on utilise les croissances comparées $\dfrac{(\ln x)^2}{x} \to 0$ et $\dfrac{\ln x}{x} \to 0$ ; une limite nulle donne une branche parabolique de direction $(Ox)$.
$$\ln x \to +\infty, \qquad \ln x - 1 \to +\infty$$

Conclusion : $f(x) = (\ln x)^2 - \ln x \to +\infty$ quand $x \to +\infty$. $\dfrac{f(x)}{x} = \dfrac{(\ln x)^2}{x} - \dfrac{\ln x}{x} \to 0$ (croissances comparées). Interprétation : $(C)$ admet en $+\infty$ une **branche parabolique de direction $(Ox)$**.

**2. a)** On dérive le produit $u \times v$ avec $u = \ln x$ et $v = -1 + \ln x$, qui ont la même dérivée $\dfrac{1}{x}$, puis on réduit.
$$(uv)' = u'v + uv', \qquad u' = v' = \dfrac{1}{x}$$

Conclusion : $f'(x) = \dfrac{1}{x}(-1 + \ln x) + \ln x \times \dfrac{1}{x} = \dfrac{-1 + 2\ln x}{x}$.

**b)** On utilise $\ln\sqrt{e} = \dfrac{1}{2}$. Comme $x > 0$, $f'$ a le signe de $-1 + 2\ln x$ ; on résout l'inéquation avec la croissance de l'exponentielle.
$$-1 + 2\ln x > 0 \iff \ln x > \dfrac{1}{2} \iff x > e^{\frac{1}{2}}$$

Conclusion : $f'(\sqrt{e}) = \dfrac{-1 + 2 \times \frac{1}{2}}{\sqrt{e}} = 0$. $f'(x) > 0 \iff \ln x > \dfrac{1}{2} \iff x > \sqrt{e}$. Et $f(\sqrt{e}) = \dfrac{1}{2}\left(\dfrac{1}{2} - 1\right) = -\dfrac{1}{4}$.

| $x$ | $0$ | | $\sqrt{e}$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $+\infty$ | $\searrow$ | $-\dfrac{1}{4}$ | $\nearrow$ | $+\infty$ |

**3. a)** La tangente au point d'abscisse $1$ a pour équation $y = f'(1)(x - 1) + f(1)$, avec $\ln 1 = 0$.
$$f(1) = 0 \times (-1), \qquad f'(1) = \dfrac{-1 + 0}{1}$$

Conclusion : $f(1) = 0$ et $f'(1) = -1$ : **$T : y = -x + 1$**.

**b)** Un produit est nul si l'un des facteurs est nul : on résout $\ln x = 0$ et $-1 + \ln x = 0$.
$$\ln x = 0 \iff x = e^0, \qquad \ln x = 1 \iff x = e^1$$

Conclusion : $f(x) = 0 \iff \ln x = 0$ ou $\ln x = 1 \iff x = 1$ ou $x = e$. $(C)$ coupe $(Ox)$ aux points **$(1\,;0)$ et $(e\,;0)$**.

**c)** On rassemble l'asymptote verticale, le tableau de variation, les points d'intersection avec l'axe des abscisses et la tangente $T$.
$$\sqrt{e} \approx 1{,}65$$

Conclusion : construction : $(C)$ descend depuis la droite $x = 0$ jusqu'au minimum $\left(\sqrt{e}\,;\,-\dfrac{1}{4}\right) \approx (1{,}65\,;\,-0{,}25)$, passe par $(1\,;0)$ et $(e\,;0)$ puis remonte ; $T$ est tangente en $(1\,;0)$.

**d)** On reconnaît $f(x)$ dans l'équation : les solutions sont les abscisses des points communs à $(C)$ et à une droite de coefficient directeur $-1$. On confirme en étudiant $h(x) = f(x) + x$.
$$h'(x) = f'(x) + 1 = \dfrac{-1 + 2\ln x + x}{x}, \qquad h(1) = 0 + 1$$

Conclusion : $(\ln x)^2 - \ln x + x = m \iff f(x) = m - x$ : on cherche les points communs de $(C)$ et de la droite $D_m : y = m - x$ (parallèle à $T$, qui est $D_1$). Posons $h(x) = f(x) + x$ : $h'(x) = \dfrac{x - 1 + 2\ln x}{x}$ s'annule en $x = 1$ seulement (le numérateur est strictement croissant et vaut $0$ en $1$), donc $h$ décroît sur $]0;1]$ de $+\infty$ à $h(1) = 1$ puis croît de $1$ à $+\infty$. Donc l'équation $h(x) = m$ a :

- **aucune solution** si $m < 1$ ;
- **une solution** ($x = 1$) si $m = 1$ ;
- **deux solutions** si $m > 1$.

**4. a)** On applique deux fois $\displaystyle\int_a^b uv' = [uv]_a^b - \int_a^b u'v$ avec $v' = 1$ ($v = x$). Pour la seconde, la dérivée de $(\ln x)^2$ fait réapparaître la première intégrale.
$$\big((\ln x)^2\big)' = \dfrac{2\ln x}{x}, \qquad u'v = \dfrac{2\ln x}{x} \times x = 2\ln x, \qquad \left[x(\ln x)^2\right]_1^e = e \times 1 - 0$$

Conclusion : par parties ($u = \ln x$, $v' = 1$) : $\displaystyle\int_1^e \ln x\,dx = \left[x\ln x\right]_1^e - \int_1^e 1\,dx = e - (e - 1) = 1$.

Par parties ($u = (\ln x)^2$, $v' = 1$) : $J = \displaystyle\int_1^e (\ln x)^2\,dx = \left[x(\ln x)^2\right]_1^e - 2\int_1^e \ln x\,dx = e - 2$.

**b)** On étudie le signe de $f$ sur $[1;e]$ : si $f \leq 0$, l'aire est $-\displaystyle\int_1^e f(x)\,dx$. On développe $f(x) = (\ln x)^2 - \ln x$ et on utilise les deux intégrales du 4. a).
$$-f(x) = \ln x - (\ln x)^2$$

Conclusion : sur $[1;e]$, $0 \le \ln x \le 1$, donc $f(x) = \ln x\,(\ln x - 1) \le 0$ : $(C)$ est sous l'axe. L'aire est
$$\mathcal{A} = -\int_1^e f(x)\,dx = \int_1^e \ln x\,dx - \int_1^e (\ln x)^2\,dx = 1 - (e - 2) = 3 - e \approx 0{,}28 \text{ unité d'aire}.$$
