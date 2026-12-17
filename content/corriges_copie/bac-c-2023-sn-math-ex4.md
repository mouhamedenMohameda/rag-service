On pose $w = 2x + 2 > 0$ : $f(x) = \dfrac{1 + \ln w}{w}$. Quand on dérive par rapport à $x$, on multiplie la dérivée par rapport à $w$ par $\dfrac{dw}{dx} = 2$.

**1.** On étudie le numérateur et le dénominateur aux bornes ; en $+\infty$, on sépare en deux quotients pour utiliser les croissances comparées.

En $-1^+$ : $w \to 0^+$, $1 + \ln w \to -\infty$ et $\dfrac1w\to+\infty$, donc $f(x) \to -\infty$ (asymptote verticale $x = -1$).

En $+\infty$ : $w\to+\infty$ et $f(x) = \dfrac{1}{w} + \dfrac{\ln w}{w} \to 0$ (asymptote horizontale $y = 0$).

Conclusion : $\lim_{-1^+}f=-\infty$ et $\lim_{+\infty}f=0$.

**2.** On dérive le quotient par rapport à $w$, avec $\left(\dfrac uv\right)'=\dfrac{u'v-uv'}{v^2}$, puis on multiplie par $2$ :
$$f'(x) = 2 \times \dfrac{\frac{1}{w} \times w - (1 + \ln w)}{w^2} = \dfrac{-2\ln w}{w^2} = \dfrac{-\ln(2x + 2)}{2(x + 1)^2}.$$

Le dénominateur est positif, donc $f'(x)$ est du signe de $-\ln(2x+2)$ : $f'(x) > 0 \iff \ln(2x+2)<0 \iff 2x + 2 < 1 \iff x < -\dfrac{1}{2}$. Valeur du maximum : $f\left(-\dfrac{1}{2}\right) = \dfrac{1 + \ln 1}{1} = 1$.

| $x$ | $-1$ | | $-\frac{1}{2}$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | |
| $f(x)$ | ‖ $-\infty$ | ↗ | $1$ | ↘ | $0$ |

Conclusion : $f$ croît sur $\left]-1;-\frac12\right]$, décroît sur $\left[-\frac12;+\infty\right[$, de maximum $1$.

**3. a)** Un point d'inflexion correspond à une annulation de $f''$ avec changement de signe. On dérive $\dfrac{-2\ln w}{w^2}$ par rapport à $w$ (quotient), puis on multiplie par $2$ :
$$f''(x) = 2 \times \dfrac{d}{dw}\left(\dfrac{-2\ln w}{w^2}\right) = -4\,\dfrac{w - 2w\ln w}{w^4} = \dfrac{-4(1 - 2\ln w)}{w^3}.$$

Comme $w^3>0$, $f''$ est du signe de $2\ln w - 1$ : $f''$ s'annule en changeant de signe pour $\ln w = \dfrac{1}{2}$, soit $w = \sqrt{e}$, c'est-à-dire $x_A = \dfrac{\sqrt{e}}{2} - 1$. Alors $f(x_A) = \dfrac{1 + \frac{1}{2}}{\sqrt{e}} = \dfrac{3}{2\sqrt{e}}$.

Conclusion : point d'inflexion : $A\left(\dfrac{\sqrt{e}}{2} - 1;\dfrac{3}{2\sqrt{e}}\right)$.

**b)** La tangente en $A$ a pour équation $y = f'(x_A)(x - x_A) + f(x_A)$ ; on calcule la pente avec $w=\sqrt e$, $\ln w=\dfrac12$, $w^2=e$ : $f'(x_A) = \dfrac{-2 \times \frac{1}{2}}{e} = -\dfrac{1}{e}$. Donc
$$T : y = -\dfrac{1}{e}\left(x - \dfrac{\sqrt{e}}{2} + 1\right) + \dfrac{3}{2\sqrt{e}} = -\dfrac{1}{e}x - \dfrac{1}{e} + \dfrac{1}{2\sqrt{e}} + \dfrac{3}{2\sqrt{e}} = -\dfrac{1}{e}x - \dfrac{1}{e} + \dfrac{2}{\sqrt{e}}$$
(car $\dfrac{\sqrt{e}}{2e} = \dfrac{1}{2\sqrt{e}}$).

Conclusion : $T : y = -\dfrac{1}{e}x - \dfrac{1}{e} + \dfrac{2}{\sqrt{e}}$.

**4.** On calcule $f(0)$ pour l'axe des ordonnées, et on résout $f(x)=0$ pour l'axe des abscisses (le dénominateur étant non nul, il suffit d'annuler le numérateur).

Avec l'axe des ordonnées : $f(0) = \dfrac{1 + \ln 2}{2}$, point $\left(0;\dfrac{1 + \ln 2}{2}\right)$.

Avec l'axe des abscisses : $f(x) = 0 \iff \ln(2x + 2) = -1 \iff 2x + 2 = e^{-1} \iff x = \dfrac{1}{2e} - 1$, point $\left(\dfrac{1}{2e} - 1;0\right)$.

Conclusion : $(C)$ coupe $(Oy)$ en $\left(0;\dfrac{1 + \ln 2}{2}\right)$ et $(Ox)$ en $\left(\dfrac{1}{2e} - 1;0\right)$.

**5.** On applique le théorème de la bijection à $g$ sur $I$, à l'aide du tableau de la question 2.

Conclusion : $g$ est continue et strictement décroissante sur $\left[-\dfrac{1}{2};+\infty\right[$, de $1$ à $0$ (limite non atteinte, car $f>0$ pour $x>\frac1{2e}-1$) : bijection de $I$ sur $J = ]0;1]$.

**6.** On place d'abord les éléments remarquables de $(C)$ ; $(C')$ s'obtient par symétrie d'axe $y=x$ (la tangente horizontale au maximum devient verticale, l'asymptote horizontale devient verticale).

Conclusion : $(C)$ : asymptotes $x = -1$ et $y = 0$, maximum $\left(-\frac{1}{2};1\right)$, point d'inflexion $A$ avec la tangente $T$. $(C')$ est la symétrique de la partie de $(C)$ d'abscisses $\ge -\frac{1}{2}$ par rapport à $y = x$ : elle part de $\left(1;-\frac{1}{2}\right)$ avec une tangente verticale et admet l'asymptote verticale $x = 0$.

**7. a)** On étudie $h(x) = f(x) - x$ sur $I$ : $f$ décroissante et $-x$ décroissante, donc $h$ est strictement décroissante ; on applique le théorème de la bijection, puis on encadre par changement de signe.

Sur $I$, $h(x) = f(x) - x$ est continue et strictement décroissante, de $h\left(-\frac{1}{2}\right) = 1+\dfrac12 = \dfrac{3}{2}$ à $-\infty$ : une unique solution $\alpha$. Ensuite, avec $\ln3{,}2\approx1{,}163$ et $\ln3{,}4\approx1{,}224$ :
$$f(0{,}6) = \dfrac{1 + \ln 3{,}2}{3{,}2} \approx 0{,}676 > 0{,}6 \qquad\text{et}\qquad f(0{,}7) = \dfrac{1 + \ln 3{,}4}{3{,}4} \approx 0{,}654 < 0{,}7.$$

Conclusion : $0{,}6 < \alpha < 0{,}7$ ($\alpha \approx 0{,}662$).

**b)** Le domaine $D$ est limité par l'axe $(Oy)$, $(C)$ de $\left(0;f(0)\right)$ à $(\alpha;\alpha)$, $(C')$ de $(\alpha;\alpha)$ à $\left(f(0);0\right)$ et l'axe $(Ox)$ ; il est symétrique par rapport à $y = x$. On calcule donc deux fois l'aire de la partie située entre $(C)$ et la droite $y=x$, au-dessus de $[0;\alpha]$. Sur $[0;\alpha]$, $f(x) \ge x$ ($h$ décroissante et $h(\alpha)=0$), donc
$$\mathcal{A} = 2\int_0^\alpha\big(f(x) - x\big)\,dx.$$

$f$ est de la forme $u'u$ à un facteur près : avec $u = 1 + \ln(2x+2)$, $u' = \dfrac{1}{x+1}$, donc $f = \dfrac12u'u$. Une primitive de $f$ est $x \mapsto \dfrac{\big(1 + \ln(2x + 2)\big)^2}{4}$. Comme $f(\alpha) = \alpha$ : $1 + \ln(2\alpha + 2) = 2\alpha(\alpha + 1)$, d'où
$$\int_0^\alpha f(x)\,dx = \alpha^2(\alpha + 1)^2 - \dfrac{(1 + \ln 2)^2}{4}.$$

Avec $\displaystyle\int_0^\alpha x\,dx = \dfrac{\alpha^2}{2}$ :
$$\mathcal{A} = 2\alpha^2(\alpha + 1)^2 - \alpha^2 - \dfrac{(1 + \ln 2)^2}{2} \text{ u.a.} \approx 0{,}551 \text{ u.a.}$$

Conclusion : l'unité d'aire vaut $2 \times 2 = 4\ \text{cm}^2$ : $\mathcal{A} = 8\alpha^2(\alpha + 1)^2 - 4\alpha^2 - 2(1 + \ln 2)^2\ \text{cm}^2 \approx 2{,}20\ \text{cm}^2$.
