**1. a)** En $-\infty$, l'écriture $1 - x + xe^{-x}$ donne une forme indéterminée « $+\infty - \infty$ » : on factorise par $x$. En $+\infty$, on utilise la croissance comparée $xe^{-x} = \dfrac{x}{e^x} \to 0$.
$$1 - x + xe^{-x} = 1 + x\left(e^{-x} - 1\right), \qquad \lim\limits_{x \to -\infty} e^{-x} = +\infty$$

Conclusion : $f(x) = 1 + x\left(e^{-x} - 1\right)$. Quand $x \to -\infty$, $e^{-x} - 1 \to +\infty$ et $x \to -\infty$ : $f(x) \to -\infty$. Quand $x \to +\infty$, $xe^{-x} \to 0$ et $1 - x \to -\infty$ : $f(x) \to -\infty$.

**b)** On divise chaque terme de $f(x)$ par $x$ ; en $+\infty$, $\dfrac{1}{x} \to 0$ et $e^{-x} \to 0$. Une limite finie non nulle $a$ de $\dfrac{f(x)}{x}$ donne une direction asymptotique de pente $a$.
$$\dfrac{1 - x + xe^{-x}}{x} = \dfrac{1}{x} - 1 + e^{-x}$$

Conclusion : $\dfrac{f(x)}{x} = \dfrac{1}{x} - 1 + e^{-x} \to -1$ quand $x \to +\infty$ : $(C)$ admet en $+\infty$ une direction asymptotique de pente $-1$ (droite $y = -x$).

**c)** La droite $D$ est asymptote en $+\infty$ quand $f(x) - (-x + 1) \to 0$. Le signe de cette différence donne la position : comme $e^{-x} > 0$, il est celui de $x$.
$$f(x) - (-x + 1) = 1 - x + xe^{-x} + x - 1 = xe^{-x}$$

Conclusion : $f(x) + x - 1 = xe^{-x} \to 0$ : **$D : y = -x + 1$ est asymptote oblique** en $+\infty$. Le signe de $xe^{-x}$ est celui de $x$ : **$\Gamma$ est au-dessus de $D$ pour $x > 0$, au-dessous pour $x < 0$**, et la coupe en $(0\,;1)$.

**2. a)** On dérive $xe^{-x}$ comme un produit, $(uv)' = u'v + uv'$ avec $(e^{-x})' = -e^{-x}$, puis on met au même dénominateur $e^x$, en utilisant $e^{-x} = \dfrac{1}{e^x}$.
$$(xe^{-x})' = e^{-x} - xe^{-x}, \qquad -1 = \dfrac{-e^x}{e^x}$$

Conclusion : $f'(x) = -1 + e^{-x} - xe^{-x} = \dfrac{-e^x + 1 - x}{e^x} = \dfrac{1 - e^x - x}{e^x}$.

**b)** Le dénominateur $e^x$ est strictement positif : $f'(x)$ a le signe du numérateur $(1 - e^x) + (-x)$. On utilise la croissance de l'exponentielle et $e^0 = 1$ : $e^x < 1$ pour $x < 0$ et $e^x \ge 1$ pour $x \ge 0$. Une somme de deux termes de même signe a ce signe.
$$x < 0 : \ 1 - e^x > 0 \text{ et } -x > 0 ; \qquad x \ge 0 : \ 1 - e^x \le 0 \text{ et } -x \le 0$$

Conclusion : sur $]-\infty;0[$ : $e^x < 1$ donc $1 - e^x > 0$, et $-x > 0$ : le numérateur $(1 - e^x) + (-x)$ est strictement positif, donc $f'(x) > 0$. Sur $[0;+\infty[$ : $e^x \ge 1$ donc $1 - e^x \le 0$, et $-x \le 0$ : le numérateur est négatif, et nul seulement en $0$ ; donc $f'(x) < 0$ sur $]0;+\infty[$ et $f'(0) = 0$.

**c)** On reporte le signe de $f'$ du 2. b), les limites du 1. a) et la valeur du maximum en $0$.
$$f(0) = 1 - 0 + 0 \times e^0 = 1$$

Conclusion : $f(0) = 1$.

| $x$ | $-\infty$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | |
| $f(x)$ | $-\infty$ | $\nearrow$ | $1$ | $\searrow$ | $-\infty$ |

**3. a)** Deux droites sont parallèles quand elles ont le même coefficient directeur : la tangente au point d'abscisse $x$ a pour pente $f'(x)$, et $D$ a pour pente $-1$. Comme $e^{-x} \neq 0$, l'équation se ramène à $1 - x = 0$ ; on écrit ensuite $y = f'(1)(x - 1) + f(1)$.
$$f'(x) = -1 + e^{-x}(1 - x), \qquad f(1) = 1 - 1 + 1 \times e^{-1} = \dfrac{1}{e}$$

Conclusion : $T \parallel D \iff f'(x) = -1 \iff e^{-x}(1 - x) = 0 \iff x = 1$ : une seule tangente, au point $\left(1\,;\dfrac{1}{e}\right)$ (car $f(1) = e^{-1}$). **$T : y = -(x - 1) + \dfrac{1}{e} = -x + 1 + \dfrac{1}{e}$.**

**b)** On applique le théorème de la bijection sur chacun des deux intervalles où $f$ est strictement monotone : $0$ est compris entre les valeurs extrêmes à chaque fois. Pour les encadrements, on vérifie que $f$ change de signe entre les bornes proposées.
$$f(-0{,}9) = 1{,}9 - 0{,}9\,e^{0{,}9}, \qquad f(-0{,}8) = 1{,}8 - 0{,}8\,e^{0{,}8}, \qquad f(1{,}3) = -0{,}3 + 1{,}3\,e^{-1{,}3}, \qquad f(1{,}4) = -0{,}4 + 1{,}4\,e^{-1{,}4}$$

Conclusion : sur $]-\infty;0]$, $f$ est continue et strictement croissante de $-\infty$ à $1$ : une solution $\alpha$ de $f(x) = 0$. $f(-0{,}9) \approx -0{,}31 < 0 < f(-0{,}8) \approx 0{,}02$ : **$-0{,}9 < \alpha < -0{,}8$**. Sur $[0;+\infty[$, $f$ est continue et strictement décroissante de $1$ à $-\infty$ : une solution $\beta$. $f(1{,}3) \approx 0{,}054 > 0 > f(1{,}4) \approx -0{,}055$ : **$1{,}3 < \beta < 1{,}4$**.

**c)** On trace d'abord les deux droites parallèles $D$ et $T$, puis $\Gamma$ en s'appuyant sur le maximum, les deux points d'intersection avec $(Ox)$, la tangente $T$ en $\left(1\,;\dfrac{1}{e}\right)$ et l'asymptote $D$ en $+\infty$.
$$\dfrac{1}{e} \approx 0{,}37$$

Conclusion : construction : $D : y = -x + 1$, $T : y = -x + 1 + \dfrac{1}{e}$ (parallèle, au-dessus) et $\Gamma$ qui passe par $(0\,;1)$ (maximum), coupe $(Ox)$ en $\alpha \approx -0{,}85$ et $\beta \approx 1{,}35$.
