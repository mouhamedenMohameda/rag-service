**1° a)** En $0^+$, on utilise la limite de référence $\lim\limits_{x \to 0^+} x\ln x = 0$. En $+\infty$, on factorise par $x$ pour lever la forme indéterminée $+\infty - \infty$.
$$g(x) = x - 2 - 2(x\ln x) \xrightarrow[x \to 0^+]{} 0 - 2 - 0, \qquad 1 - 2\ln x \xrightarrow[x \to +\infty]{} -\infty$$

Conclusion : $\lim\limits_{x \to 0^+} x\ln x = 0$, donc $\lim\limits_{x \to 0^+} g(x) = -2$. $g(x) = x(1 - 2\ln x) - 2$, donc $\lim\limits_{x \to +\infty} g(x) = -\infty$.

**b)** On dérive $2x\ln x$ comme un produit : $(2x\ln x)' = 2\ln x + 2x \times \dfrac{1}{x}$. Puis on remplace $x$ par $\dfrac{1}{\sqrt{e}} = e^{-\frac{1}{2}}$.
$$(2x\ln x)' = 2\ln x + 2, \qquad \ln\left(\dfrac{1}{\sqrt{e}}\right) = -\dfrac{1}{2}$$

Conclusion : $g'(x) = 1 - 2\ln x - 2 = -1 - 2\ln x$, et $g'\left(\dfrac{1}{\sqrt{e}}\right) = -1 - 2 \times \left(-\dfrac{1}{2}\right) = 0$.

**c)** On remplace $x$ par $\dfrac{1}{\sqrt{e}}$ dans $g$, puis on étudie le signe de $g'$ en résolvant une inéquation avec $\ln$, la fonction exponentielle étant croissante.
$$-1 - 2\ln x > 0 \iff \ln x < -\dfrac{1}{2} \iff x < e^{-\frac{1}{2}}$$

Conclusion : $g\left(\dfrac{1}{\sqrt{e}}\right) = \dfrac{1}{\sqrt{e}} - 2 - \dfrac{2}{\sqrt{e}} \times \left(-\dfrac{1}{2}\right) = \dfrac{2}{\sqrt{e}} - 2 \approx -0{,}79$.

$g'(x) > 0 \iff \ln x < -\dfrac{1}{2} \iff x < \dfrac{1}{\sqrt{e}}$.

| $x$ | $0$ | | $\frac{1}{\sqrt{e}}$ | | $+\infty$ |
|---|---|---|---|---|---|
| $g'(x)$ | | $+$ | $0$ | $-$ | |
| $g(x)$ | $-2$ | ↗ | $\frac{2}{\sqrt{e}} - 2$ | ↘ | $-\infty$ |

**d)** D'après le tableau, $g$ admet un maximum en $\dfrac{1}{\sqrt{e}}$ ; il suffit de montrer que ce maximum est strictement négatif.
$$\sqrt{e} > 1 \Rightarrow \dfrac{2}{\sqrt{e}} < 2$$

Conclusion : le maximum de $g$ est $\dfrac{2}{\sqrt{e}} - 2 < 0$ (car $\sqrt{e} > 1$), donc $g(x) < 0$ pour tout $x > 0$.

**2° a)** $D_f = ]0;2[ \cup ]2;+\infty[$ : on étudie les limites en $0^+$, en $2^-$, en $2^+$ et en $+\infty$, en regardant séparément le numérateur et le dénominateur. En $+\infty$, on fait apparaître la limite de référence $\dfrac{\ln x}{x} \to 0$.
$$\dfrac{x}{(x - 2)^2} = \dfrac{x}{x^2 - 4x + 4} \xrightarrow[x \to +\infty]{} 0$$

Conclusion :
- En $0^+$ : $\ln x \to -\infty$ et $(x - 2)^2 \to 4$, donc $f(x) \to -\infty$ ;
- en $2$ (à gauche et à droite) : $\ln x \to \ln 2 > 0$ et $(x - 2)^2 \to 0^+$, donc $f(x) \to +\infty$ ;
- en $+\infty$ : $f(x) = \dfrac{\ln x}{x} \times \dfrac{x}{(x - 2)^2} \to 0 \times 0 = 0$.

**b)** Une limite infinie en un réel $a$ donne une asymptote verticale $x = a$ ; une limite finie $\ell$ en $+\infty$ donne une asymptote horizontale $y = \ell$.

Conclusion : les trois asymptotes sont les droites $x = 0$ et $x = 2$ (verticales) et $y = 0$ (horizontale, en $+\infty$).

**3° a)** On dérive le quotient $\dfrac{u}{v}$ avec $u = \ln x$ et $v = (x - 2)^2$, puis on simplifie par $(x - 2)$ et on multiplie numérateur et dénominateur par $x$.
$$u' = \dfrac{1}{x}, \qquad v' = 2(x - 2), \qquad f' = \dfrac{u'v - uv'}{v^2}$$

Conclusion :
$$f'(x) = \dfrac{\frac{1}{x}(x - 2)^2 - 2(x - 2)\ln x}{(x - 2)^4} = \dfrac{\frac{x - 2}{x} - 2\ln x}{(x - 2)^3} = \dfrac{x - 2 - 2x\ln x}{x(x - 2)^3} = \dfrac{g(x)}{x(x - 2)^3}.$$

**b)** On fait un tableau de signes : $g(x) < 0$ (question 1° d)), $x > 0$, et le signe de $(x - 2)^3$ est celui de $x - 2$.

Conclusion : $g(x) < 0$ et $x > 0$. Sur $]0;2[$, $(x - 2)^3 < 0$, donc $f'(x) > 0$. Sur $]2;+\infty[$, $(x - 2)^3 > 0$, donc $f'(x) < 0$.

| $x$ | $0$ | | $2$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | ‖ | $+$ | ‖ | $-$ | |
| $f(x)$ | ‖ $-\infty$ | ↗ | $+\infty$ ‖ $+\infty$ | ↘ | $0$ |

**4° a)** La tangente en $A$ a pour équation $y = f'(1)(x - 1) + f(1)$ ; on calcule $f(1)$ et $f'(1)$ avec la formule du 3° a).
$$\ln 1 = 0, \qquad g(1) = 1 - 2 - 0 = -1$$

Conclusion : $f(1) = 0$ et $f'(1) = \dfrac{g(1)}{1 \times (-1)^3} = \dfrac{-1}{-1} = 1$ : $T : y = x - 1$.

**b)** On s'appuie sur les tableaux et les asymptotes. On remarque aussi que $f$ est du signe de $\ln x$ : la courbe est sous l'axe des abscisses sur $]0;1[$ et au-dessus sur $]1;2[ \cup ]2;+\infty[$.

Conclusion : on trace les trois asymptotes, le point $A(1;0)$ et la tangente $T$. La branche de droite est au-dessus de l'axe des abscisses et s'en rapproche en $+\infty$.

**5° a)** L'aire entre la courbe et l'axe des abscisses est l'intégrale de $f$ lorsque $f$ est positive : on vérifie le signe de $f$ sur $[3;4]$.
$$x \geq 3 > 1 \Rightarrow \ln x > 0, \qquad (x - 2)^2 > 0$$

Conclusion : sur $[3;4]$, $\ln x > 0$, donc $f(x) > 0$ et $S = \displaystyle\int_3^4 f(x)\,dx$.

**b)** On applique la formule d'intégration par parties $\displaystyle\int_a^b uv' = [uv]_a^b - \int_a^b u'v$, en dérivant $\ln x$ et en primitivant $\dfrac{1}{(x - 2)^2}$.
$$-\int_3^4 \dfrac{1}{x} \times \left(-\dfrac{1}{x - 2}\right)dx = \int_3^4 \dfrac{1}{x(x - 2)}\,dx$$

Conclusion : par parties, avec $u = \ln x$ et $v' = \dfrac{1}{(x - 2)^2}$ ($u' = \dfrac{1}{x}$, $v = -\dfrac{1}{x - 2}$) :
$$S = \left[\dfrac{-\ln x}{x - 2}\right]_3^4 + \int_3^4 \dfrac{1}{x(x - 2)}\,dx.$$

**c)** On réduit au même dénominateur le membre de droite. Puis on intègre terme à terme : sur $[3;4]$, $x - 2 > 0$ et $x > 0$, donc les primitives sont $\ln(x - 2)$ et $\ln x$.
$$\ln 2 - \ln 4 + \ln 3 = \ln\dfrac{2 \times 3}{4}$$

Conclusion : $\dfrac{1}{2}\left(\dfrac{1}{x - 2} - \dfrac{1}{x}\right) = \dfrac{1}{2} \times \dfrac{x - (x - 2)}{x(x - 2)} = \dfrac{1}{x(x - 2)}$. Donc
$$\int_3^4 \dfrac{dx}{x(x - 2)} = \dfrac{1}{2}\big[\ln(x - 2) - \ln x\big]_3^4 = \dfrac{1}{2}\big(\ln 2 - \ln 4 + \ln 3\big) = \dfrac{1}{2}\ln\dfrac{3}{2}.$$

**d)** On calcule le crochet du 5° b) en utilisant $\ln 4 = 2\ln 2$, puis on ajoute le résultat du 5° c).
$$x = 4 : -\dfrac{\ln 4}{2} = -\ln 2, \qquad x = 3 : -\dfrac{\ln 3}{1} = -\ln 3$$

Conclusion : $\left[\dfrac{-\ln x}{x - 2}\right]_3^4 = -\dfrac{\ln 4}{2} + \ln 3 = \ln 3 - \ln 2 = \ln\dfrac{3}{2}$, donc
$$S = \ln\dfrac{3}{2} + \dfrac{1}{2}\ln\dfrac{3}{2} = \dfrac{3}{2}\ln\dfrac{3}{2} \text{ u.a.} \approx 0{,}61 \text{ u.a.}$$
