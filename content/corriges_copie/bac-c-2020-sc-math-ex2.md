**1. a)** On étudie chaque terme de $f(x) = 2x - e^{-x^2}$ en $+\infty$. Quand $x \to +\infty$, $-x^2 \to -\infty$, donc $e^{-x^2} \to 0$ ; et $2x \to +\infty$.

Pour la seconde limite, le terme $2x$ disparaît : $f(x) - 2x = -e^{-x^2}$.

Conclusion : $e^{-x^2}\to0$ quand $x\to+\infty$, donc $\displaystyle\lim_{x\to+\infty}f(x)=+\infty$ et $\displaystyle\lim_{x\to+\infty}\big(f(x)-2x\big)=\lim_{x\to+\infty}\big(-e^{-x^2}\big)=0$.

**b)** On dérive $e^{-x^2}$ avec $(e^u)' = u'e^u$ et $u = -x^2$, $u' = -2x$ :
$$f'(x)=2-(-2x)e^{-x^2}=2+2xe^{-x^2}.$$
Pour $x\geq0$, $2x \ge 0$ et $e^{-x^2} > 0$, donc $2xe^{-x^2}\geq0$ et $f'(x)\geq2>0$.

Conclusion : $f'$ est strictement positive sur $\mathbb{R}_+$.

**c)** On rassemble le signe de $f'$, la valeur en $0$ et la limite en $+\infty$ : $f(0) = 0 - e^0 = -1$.

| $x$ | $0$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | | $+$ | |
| $f(x)$ | $-1$ | $\nearrow$ | $+\infty$ |

Conclusion : $f$ est strictement croissante sur $\mathbb{R}_+$, avec $f(0)=-1$ et $\lim_{+\infty}f=+\infty$.

**2. a)** On applique le théorème de la bijection : il faut une fonction continue et strictement monotone sur un intervalle.

Conclusion : $f$ est continue et strictement croissante sur $\mathbb{R}_+$, donc réalise une bijection de $\mathbb{R}_+$ sur $J=f(\mathbb{R}_+)=[-1\,;+\infty[$.

**b)** Comme $f$ est une bijection de $\mathbb{R}_+$ sur $J$, toute valeur de $J$ a un unique antécédent. $0\in J$, donc l'équation $f(x)=0$ admet une unique solution $\alpha\in\mathbb{R}_+$.

Pour l'encadrer, on regarde le signe aux bornes de $[0;1]$ : $f(0)=-1<0$ et $f(1)=2-e^{-1}\approx 1{,}63>0$. Comme $f$ est strictement croissante, la valeur $0$ est atteinte entre $0$ et $1$.

Conclusion : l'équation a une unique solution $\alpha$ et $0<\alpha<1$ (on trouve $\alpha\approx0{,}42$).

**c)** $f$ est strictement croissante et s'annule en $\alpha$ : elle est négative avant $\alpha$ et positive après.

Conclusion : $f(x)<0$ pour $0\leq x<\alpha$, $f(\alpha)=0$ et $f(x)>0$ pour $x>\alpha$.

**3. a)** Une droite $y = ax + b$ est asymptote en $+\infty$ quand $f(x) - (ax + b) \to 0$ ; c'est ce qu'on a montré en 1. a) avec $a = 2$, $b = 0$. On a $\lim_{x\to+\infty}\big(f(x)-2x\big)=0$ : la droite $D$ d'équation $y=2x$ est asymptote oblique à $(C)$ en $+\infty$.

Position : $f(x)-2x=-e^{-x^2}<0$.

Conclusion : $D : y = 2x$ est asymptote oblique, et $(C)$ est en dessous de $D$.

**b)** Deux droites sont parallèles quand elles ont le même coefficient directeur. Une tangente parallèle à $D$ a pour coefficient directeur $2$ : on résout $f'(x)=2\iff2xe^{-x^2}=0\iff x=0$ (car $e^{-x^2} \ne 0$).

La tangente au point d'abscisse $0$ a pour équation $y=f'(0)\,x+f(0) = 2x - 1$.

Conclusion : la tangente $T$ au point d'abscisse $0$ est parallèle à $D$, et $\boxed{T:\ y=2x-1}$.

**c)** On trace d'abord les deux droites, puis $(C)$ à partir du tableau, enfin $(C')$ par symétrie : les courbes d'une bijection et de sa réciproque sont symétriques par rapport à la droite $y = x$.

Conclusion : pour la construction : $D:y=2x$, $T:y=2x-1$, $(C)$ part du point $(0\,;-1)$, coupe l'axe des abscisses en $\alpha\approx0{,}42$ et se rapproche de $D$ par en dessous. $(C')$ est la symétrique de $(C)$ par rapport à la droite $y=x$ (elle passe par $(-1\,;0)$ et $(0\,;\alpha)$).

**4. a)** On utilise le théorème fondamental : si $h$ est continue sur un intervalle contenant $0$, la fonction $x \mapsto \displaystyle\int_0^x h(t)\,dt$ est la primitive de $h$ qui s'annule en $0$. La fonction $t\mapsto e^{-t^2}$ est continue sur $\mathbb{R}_+$, donc $x\mapsto\displaystyle\int_0^xe^{-t^2}\,dt$ est dérivable de dérivée $e^{-x^2}$. $x \mapsto x^2$ est dérivable de dérivée $2x$.

Conclusion : $g$ est dérivable sur $\mathbb{R}_+$ et $g'(x)=2x-e^{-x^2}=f(x)$.

**b)** Le domaine est limité par $(C)$, l'axe des ordonnées ($x = 0$) et l'axe des abscisses, que $(C)$ coupe en $x = \alpha$. Sur $[0\,;\alpha]$, $f\leq0$ (question 2. c)) : l'aire est l'opposé de l'intégrale. D'après a), $g$ est une primitive de $f$ :
$$S=-\int_0^\alpha f(x)\,dx=-\big[g(x)\big]_0^\alpha=-g(\alpha)\quad(\text{car }g(0)=0),$$
en unités d'aire.

Conclusion : $S = -g(\alpha)$ unités d'aire.
