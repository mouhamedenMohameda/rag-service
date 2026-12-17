**1. a)** En $+\infty$, on a une forme $\infty\times0$ ; on la lève en écrivant $f$ comme somme de quotients et en utilisant les croissances comparées ($\dfrac{x^2}{e^x}\to0$) :
$$f(x) = \dfrac{x^2}{e^x} + \dfrac{1}{e^x} \to 0 \quad (x\to+\infty).$$

Conclusion : $\lim_{+\infty}f=0$ ; la droite $y = 0$ est **asymptote horizontale** en $+\infty$.

**b)** En $-\infty$ : $x^2 + 1 \to +\infty$ et $e^{-x} \to +\infty$, donc par produit $f(x) \to +\infty$.

Pour la direction de la branche infinie, on étudie $\dfrac{f(x)}{x}$ :
$$\dfrac{f(x)}{x} = \left(x + \dfrac{1}{x}\right)e^{-x} \to (-\infty)\times(+\infty) = -\infty.$$

Conclusion : $\lim_{-\infty}f=+\infty$ et $\lim_{-\infty}\dfrac{f(x)}{x}=-\infty$ : **branche parabolique de direction $(Oy)$** en $-\infty$.

**2. a)** On dérive le produit $(x^2+1)\cdot e^{-x}$ avec $(e^{-x})'=-e^{-x}$, puis on factorise et on reconnaît une identité remarquable :
$$f'(x) = 2xe^{-x} - (x^2 + 1)e^{-x} = -(x^2 - 2x + 1)e^{-x} = -(x - 1)^2e^{-x} \le 0,$$
nulle seulement en $x = 1$. Valeur : $f(1) = \dfrac{2}{e}$.

| $x$ | $-\infty$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $-$ | |
| $f(x)$ | $+\infty$ | ↘ | $\frac{2}{e}$ | ↘ | $0$ |

Conclusion : $f$ est strictement décroissante sur $\mathbb{R}$.

**b)** On applique le théorème de la bijection : il faut la continuité et la stricte monotonie. $f$ est continue et strictement décroissante sur $\mathbb{R}$ (sa dérivée ne s'annule qu'en un point), de $+\infty$ à $0$ ; la limite $0$ n'est pas atteinte car $f(x)>0$.

Conclusion : $f$ est une bijection de $\mathbb{R}$ sur $]0;+\infty[$. Sa réciproque $f^{-1}$ est définie sur $]0;+\infty[$.

**c)** La réciproque d'une bijection strictement décroissante est strictement décroissante, et les rôles des valeurs s'échangent : $f(1)=\dfrac2e$ donne $f^{-1}\left(\dfrac2e\right)=1$. $f^{-1}$ a le même sens de variation que $f$ :

| $x$ | $0$ | | $\frac{2}{e}$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f^{-1}(x)$ | $+\infty$ | ↘ | $1$ | ↘ | $-\infty$ |

Conclusion : ($f^{-1}$ n'est pas dérivable en $\frac{2}{e}$, car $f'(1) = 0$ : tangente verticale en $\left(\frac{2}{e};1\right)$.)

**3. a)** On dérive $f'(x)=-(x-1)^2e^{-x}$ comme un produit, puis on factorise par $(x-1)e^{-x}$ :
$$f''(x) = -2(x - 1)e^{-x} + (x - 1)^2e^{-x} = (x-1)e^{-x}\big(-2+(x-1)\big) = (x - 1)(x - 3)e^{-x}.$$
Le trinôme $(x-1)(x-3)$ est positif à l'extérieur des racines et négatif entre elles : $f''$ s'annule en changeant de signe en $x = 1$ et en $x = 3$. Avec $f(3)=10e^{-3}$ :

Conclusion : $(C)$ a deux points d'inflexion : $\left(1;\dfrac{2}{e}\right)$ et $\left(3;\dfrac{10}{e^3}\right)$.

**b)** La tangente au point d'abscisse $0$ a pour équation $y=f'(0)(x-0)+f(0)$. On calcule $f(0) = 1$ et $f'(0) = -(0-1)^2e^0 = -1$.

Conclusion : $T : y = -x + 1$.

**c)** On place les éléments remarquables de $(C)$, puis on obtient $(C')$ par symétrie d'axe $y=x$ (la courbe d'une réciproque est la symétrique de celle de la fonction).

Conclusion : $(C)$ : asymptote $y = 0$ en $+\infty$, tangente horizontale au point d'inflexion $\left(1;\frac{2}{e}\right)$, passe par $(0;1)$ avec la tangente $T$. $(C')$ est la symétrique de $(C)$ par rapport à la droite $y = x$ (asymptote verticale $x = 0$, tangente verticale en $\left(\frac{2}{e};1\right)$).

**4. a)** On dérive $F$ et on identifie $F'$ à $f$ coefficient par coefficient (l'exponentielle ne s'annule pas) :
$$F'(x) = (2ax + b)e^{-x} - (ax^2 + bx + c)e^{-x} = \big(-ax^2 + (2a - b)x + b - c\big)e^{-x}.$$
$F' = f$ si et seulement si $-a = 1$, $2a - b = 0$ et $b - c = 1$, soit $a = -1$, $b = 2a = -2$, $c = b-1 = -3$.

Conclusion :
$$F(x) = -(x^2 + 2x + 3)e^{-x}.$$

**b)** Pour la monotonie, on étudie le signe de $u_{n+1}-u_n$ avec la relation de Chasles :
$$u_{n+1} - u_n = \displaystyle\int_n^{n+1} f(x)\,dx > 0$$
car $f > 0$ et $n<n+1$ : $(u_n)$ est **croissante**.

Pour le calcul, on utilise la primitive $F$ du a), avec $F(0)=-3$ :
$$u_n = F(n) - F(0) = 3 - (n^2 + 2n + 3)e^{-n}.$$

Conclusion : $(u_n)$ est croissante et $u_n = 3 - (n^2 + 2n + 3)e^{-n}$.
