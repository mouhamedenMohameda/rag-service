**1° a)** En $+\infty$, $e^{-x} = \dfrac{1}{e^x} \to 0$ et $2x - 2 \to +\infty$. Une droite est asymptote oblique quand l'écart $f(x) - (2x - 2)$ tend vers $0$ ; le signe de cet écart donne la position.
$$f(x) - (2x - 2) = e^{-x}$$

Conclusion : $\lim\limits_{x \to +\infty} e^{-x} = 0$, donc $\lim\limits_{x \to +\infty} f(x) = +\infty$ et $\lim\limits_{x \to +\infty}\big(f(x) - (2x - 2)\big) = 0$.

La droite $y = 2x - 2$ est **asymptote oblique** à $(C)$ en $+\infty$, et $(C)$ est au-dessus ($e^{-x} > 0$).

**b)** En $-\infty$, la forme « $+\infty - \infty$ » est indéterminée : on factorise par le terme dominant $e^{-x}$ et on utilise $\lim\limits_{x \to -\infty} xe^x = 0$. Pour la branche, on divise par $x$.
$$\dfrac{e^{-x}}{x} = \dfrac{1}{xe^{x}}, \qquad xe^x \to 0^- \text{ quand } x \to -\infty$$

Conclusion : en $-\infty$ : $e^{-x} \to +\infty$ l'emporte, et $f(x) = e^{-x}\left(1 + (2x - 2)e^x\right)$ avec $(2x - 2)e^x \to 0$, donc $\lim\limits_{x \to -\infty} f(x) = +\infty$.

$\dfrac{f(x)}{x} = \dfrac{e^{-x}}{x} + 2 - \dfrac{2}{x} \to -\infty$ (car $\dfrac{e^{-x}}{x} \to -\infty$) : **branche parabolique de direction $(Oy)$** en $-\infty$.

**2° a)** On dérive terme à terme ($e^{-x}$ a pour dérivée $-e^{-x}$), puis on utilise $e^{\ln 2} = 2$.
$$e^{-(-\ln 2)} = e^{\ln 2} = 2$$

Conclusion : $f'(x) = -e^{-x} + 2$, et $f'(-\ln 2) = -e^{\ln 2} + 2 = 0$.

**b)** On résout $f'(x) > 0$ en appliquant $\ln$, fonction strictement croissante. On calcule ensuite la valeur du minimum.
$$e^{-(-\ln 2)} = 2, \qquad 2 \times (-\ln 2) - 2 = -2\ln 2 - 2$$

Conclusion : $f'(x) > 0 \iff e^{-x} < 2 \iff -x < \ln 2 \iff x > -\ln 2$. $f(-\ln 2) = 2 - 2\ln 2 - 2 = -2\ln 2 \approx -1{,}39$.

| $x$ | $-\infty$ | | $-\ln 2$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $+\infty$ | ↘ | $-2\ln 2$ | ↗ | $+\infty$ |

**3° a)** Le minimum est négatif : on applique le théorème de la bijection sur chacun des deux intervalles de monotonie, puis on encadre chaque solution par un changement de signe.

Conclusion : sur $]-\infty;-\ln 2]$, $f$ est continue, strictement décroissante de $+\infty$ à $-2\ln 2 < 0$ : une seule solution $\alpha$. Sur $[-\ln 2;+\infty[$, elle est strictement croissante de $-2\ln 2$ à $+\infty$ : une seule solution $\beta$.

$f(-1{,}7) = e^{1{,}7} - 5{,}4 \approx 0{,}07 > 0$ et $f(-1{,}6) = e^{1{,}6} - 5{,}2 \approx -0{,}25 < 0$, donc $-1{,}7 < \alpha < -1{,}6$.

$f(0{,}7) = e^{-0{,}7} - 0{,}6 \approx -0{,}10 < 0$ et $f(0{,}8) = e^{-0{,}8} - 0{,}4 \approx 0{,}05 > 0$, donc $0{,}7 < \beta < 0{,}8$.

**b)** On place l'asymptote et les points remarquables, puis on trace $(C)$ en suivant le tableau de variation, au-dessus de l'asymptote en $+\infty$ ($f(0) = 1 - 2 = -1$).

Conclusion : on trace l'asymptote $y = 2x - 2$, le minimum $(-\ln 2;-2\ln 2) \approx (-0{,}69;-1{,}39)$, les points $(\alpha;0)$, $(\beta;0)$ et $(0;-1)$, et la branche parabolique verticale en $-\infty$.

**4° a)** Une suite à termes non nuls est géométrique quand le quotient de deux termes consécutifs est constant. Une suite géométrique à premier terme positif et de raison entre $0$ et $1$ est décroissante.
$$\dfrac{e^{-(n+1)}}{e^{-n}} = e^{-n-1+n} = e^{-1}$$

Conclusion : $\dfrac{u_{n+1}}{u_n} = e^{-1}$ : $(u_n)$ est géométrique de raison $e^{-1}$ et de premier terme $u_0 = 1 > 0$. Comme $0 < e^{-1} < 1$, elle est **décroissante**.

**b)** Une suite est arithmétique quand la différence de deux termes consécutifs est constante ; elle est croissante si cette raison est positive.
$$v_{n+1} - v_n = 2(n + 1) - 2 - (2n - 2) = 2$$

Conclusion : $v_{n+1} - v_n = 2$ : $(v_n)$ est arithmétique de raison $2 > 0$, donc **croissante**.

**c)** Deux suites sont adjacentes si l'une croît, l'autre décroît, et si leur différence tend vers $0$. On vérifie cette dernière condition avec les limites.

Conclusion : non : $\lim\limits_{n \to +\infty} u_n = 0$ et $\lim\limits_{n \to +\infty} v_n = +\infty$, donc $v_n - u_n$ ne tend pas vers $0$.

**5° a)** On remarque que $f(k) = u_k + v_k$ : on sépare $S_n$ en une somme géométrique ($n + 1$ termes, raison $e^{-1}$) et une somme arithmétique.
$$\sum_{k=0}^{n} q^k = \dfrac{1 - q^{n+1}}{1 - q}, \qquad \sum_{k=0}^{n}(2k - 2) = 2 \times \dfrac{n(n + 1)}{2} - 2(n + 1) = (n + 1)(n - 2)$$

Conclusion : $f(k) = u_k + v_k$, donc
$$S_n = \sum_{k=0}^{n} e^{-k} + \sum_{k=0}^{n}(2k - 2) = \dfrac{1 - e^{-(n+1)}}{1 - e^{-1}} + (n + 1)(n - 2).$$

**b)** On étudie séparément les deux termes de $S_n$ : $e^{-(n+1)} \to 0$, et le produit $(n + 1)(n - 2)$ tend vers $+\infty$. Pour le quotient par $n^2$, on écrit $\dfrac{(n + 1)(n - 2)}{n^2} = \left(1 + \dfrac{1}{n}\right)\left(1 - \dfrac{2}{n}\right)$.

Conclusion : le premier terme tend vers $\dfrac{1}{1 - e^{-1}} = \dfrac{e}{e - 1}$ et le second vers $+\infty$ : $\lim\limits_{n \to +\infty} S_n = +\infty$.

$\dfrac{(n + 1)(n - 2)}{n^2} \to 1$ et le premier terme divisé par $n^2$ tend vers $0$, donc $\lim\limits_{n \to +\infty} \dfrac{S_n}{n^2} = 1$.
