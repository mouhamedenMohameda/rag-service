**1° a)** On calcule chaque limite en séparant les facteurs, et on utilise les croissances comparées en $+\infty$.

En $-\infty$ : $x + 2 \to -\infty$ et $e^{-x} \to +\infty$, donc par produit $f(x) \to -\infty$.

Pour la direction de la branche infinie, on étudie $\dfrac{f(x)}{x}$ :
$$\dfrac{f(x)}{x} = \left(1 + \dfrac{2}{x}\right)e^{-x} \to 1\times(+\infty)=+\infty \quad (x\to-\infty).$$

Conclusion : en $-\infty$, $(C)$ admet une **branche parabolique de direction $(Oy)$**.

En $+\infty$ : la forme $\infty\times0$ se lève en écrivant $f(x) = \dfrac{x}{e^x} + \dfrac{2}{e^x}$, avec $\dfrac{x}{e^x}\to0$ (croissances comparées) et $\dfrac2{e^x}\to0$, donc $f(x) \to 0$.

Conclusion : la droite $y = 0$ est **asymptote horizontale** en $+\infty$.

**b)** On dérive le produit $(x+2)\cdot e^{-x}$ avec $(e^{-x})'=-e^{-x}$, et on factorise par l'exponentielle, qui est strictement positive :
$$f'(x) = e^{-x} - (x + 2)e^{-x} = -(x + 1)e^{-x}.$$
$f'(x)$ est du signe de $-(x + 1)$ : positive sur $]-\infty;-1]$, négative sur $[-1;+\infty[$. Le maximum vaut $f(-1) = (1)e^{1}=e$.

| $x$ | $-\infty$ | | $-1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | |
| $f(x)$ | $-\infty$ | ↗ | $e$ | ↘ | $0$ |

Points utiles : $f(x)=0\iff x=-2$, et $f(0)=2$.

Conclusion : $(C)$ coupe $(Ox)$ en $(-2;0)$ et $(Oy)$ en $(0;2)$ ; elle a un maximum $e$ en $x=-1$.

**2° a)** On applique le théorème de la bijection : $g$ doit être continue et strictement monotone sur $I$. D'après le tableau, $g$ est continue et strictement décroissante sur $[-1;+\infty[$, avec $g(-1)=e$ et $\lim_{+\infty}g=0$ (limite non atteinte car $g(x)>0$ pour $x>-2$).

Conclusion : $g$ réalise une bijection de $I$ sur $J = ]0;e]$.

**b)** La courbe d'une réciproque est la symétrique de la courbe de la fonction par rapport à la droite $y=x$. On transporte donc les éléments remarquables : le point $(-1;e)$ à tangente horizontale devient $(e;-1)$ à tangente verticale ; $(0;2)$ devient $(2;0)$ ; l'asymptote $y=0$ devient $x=0$.

Conclusion : $(C')$ est la symétrique de la partie de $(C)$ d'abscisses $\ge -1$ par rapport à $y = x$ : elle part de $(e;-1)$ avec une tangente verticale, passe par $(2;0)$ et admet l'asymptote verticale $x = 0$ (vers $+\infty$).

**3° a)** On encadre séparément chaque facteur positif, puis on multiplie les encadrements (tous les termes sont positifs). Pour $x \in [-2;0]$ : $0 \le x + 2 \le 2$, donc $0 \le (x + 2)^n \le 2^n$ ; et $-x \le 2$, donc, l'exponentielle étant croissante, $0 < e^{-x} \le e^2$.

Conclusion : en multipliant et en divisant par $n!>0$, $0 \le \dfrac{(x + 2)^n}{n!}e^{-x} \le \dfrac{2^n}{n!}e^2$.

**b)** On intègre par parties en dérivant le polynôme, avec $u = x + 2$ ($u'=1$) et $v' = e^{-x}$ ($v=-e^{-x}$) :
$$I_1 = \big[-(x + 2)e^{-x}\big]_{-2}^{0} + \int_{-2}^{0}e^{-x}\,dx = (-2-0) + \big[-e^{-x}\big]_{-2}^{0} = -2 - 1 + e^2 = e^2 - 3.$$

Conclusion : $I_1 = e^2 - 3$.

**c)** On intègre $I_{n+1}$ par parties, avec $u = \dfrac{(x + 2)^{n+1}}{(n + 1)!}$, donc $u'=\dfrac{(n+1)(x+2)^n}{(n+1)!}=\dfrac{(x+2)^n}{n!}$, et $v' = e^{-x}$, $v=-e^{-x}$ :
$$I_{n+1} = \left[-\dfrac{(x + 2)^{n+1}e^{-x}}{(n + 1)!}\right]_{-2}^{0} + \int_{-2}^{0}\dfrac{(x + 2)^ne^{-x}}{n!}\,dx = -\dfrac{2^{n+1}}{(n + 1)!} + I_n.$$
(Le crochet vaut $-\dfrac{2^{n+1}}{(n+1)!}$ en $0$ et $0$ en $-2$.)

On démontre ensuite $I_n = e^2 - U_n$ par récurrence.

Initialisation : $U_1=\dfrac{2^0}{0!}+\dfrac{2^1}{1!}=3$, donc $I_1 = e^2 - 3 = e^2 - (1 + 2) = e^2 - U_1$.

Hérédité : si $I_n = e^2 - U_n$, alors $I_{n+1} = e^2 - U_n - \dfrac{2^{n+1}}{(n + 1)!} = e^2 - U_{n+1}$, car $U_{n+1}=U_n+\dfrac{2^{n+1}}{(n+1)!}$.

Conclusion : $I_{n+1} = I_n - \dfrac{2^{n+1}}{(n + 1)!}$ et, pour tout $n \in \mathbb{N}^*$, $I_n = e^2 - U_n$.

**4°** On exprime $v_{n+1}$ en fonction de $v_n$, puis on itère l'inégalité par récurrence. Comme $(n+1)!=(n+1)\,n!$ :
$$v_{n+1} = \dfrac{2^{n+1}}{(n+1)!}=\dfrac{2}{n + 1}v_n,$$
et pour $n \ge 2$, $n+1\geq3$ donc $\dfrac{2}{n + 1} \le \dfrac{2}{3}$ ; avec $v_n>0$, $v_{n+1} \le \dfrac{2}{3}v_n$.

Récurrence : $v_2 = \dfrac{4}{2}=2 = 2\left(\dfrac23\right)^0$ ; si $v_n \le 2\left(\dfrac{2}{3}\right)^{n-2}$, alors $v_{n+1}\leq\dfrac23v_n\leq2\left(\dfrac{2}{3}\right)^{n-1}$. Donc $v_n \le 2\left(\dfrac{2}{3}\right)^{n-2}$ pour tout $n\geq2$.

Comme $0<v_n$ et $\left(\dfrac{2}{3}\right)^{n-2} \to 0$ (car $0<\dfrac23<1$), le théorème des gendarmes s'applique.

Conclusion : $\lim\limits_{n \to +\infty} v_n = 0$.

**5°** On intègre l'encadrement de 3° a) sur $[-2;0]$, intervalle de longueur $2$ (bornes dans l'ordre croissant) :
$$0 \le I_n \le 2 \times \dfrac{2^n}{n!}e^2 = 2e^2v_n.$$
Comme $v_n\to0$, le théorème des gendarmes donne la limite de $I_n$, puis celle de $U_n=e^2-I_n$.

Conclusion : $\lim\limits_{n \to +\infty} I_n = 0$ et, puisque $U_n = e^2 - I_n$, $\lim\limits_{n \to +\infty} U_n = e^2$.
