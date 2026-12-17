**1. a)** On recense les conditions d'existence : le logarithme impose $x > 0$, le quotient impose un dénominateur non nul, et $f$ est en plus définie en $0$ par une valeur donnée. $f$ est définie pour $x>0$ avec $1-\ln x\neq0$, c'est-à-dire $\ln x \ne 1$, soit $x\neq e$, et en $0$ par $f(0)=-1$.

Conclusion : $D_f=[0\,;e[\,\cup\,]e\,;+\infty[$.

**b)** On compare la limite de $f$ en $0^+$ à $f(0)$. Pour lever la forme « $\dfrac{\infty}{\infty}$ », on divise numérateur et dénominateur par $\ln x$ :
$$f(x)=\frac{\ln x}{1-\ln x}=\frac{1}{\frac1{\ln x}-1}\to\frac{1}{0-1}=-1$$
quand $x\to0^+$ (car $\ln x\to-\infty$).

Conclusion : $\lim_{x\to0^+}f(x)=-1=f(0)$ : $f$ est continue à droite de $0$.

**c)** On étudie le taux d'accroissement en $0$, en réduisant au même dénominateur. Pour $x>0$ :
$$\dfrac{f(x)-f(0)}{x}=\dfrac{1}{x}\left(\dfrac{\ln x}{1-\ln x}+1\right)=\dfrac{1}{x(1-\ln x)}.$$
Or $x(1-\ln x)=x-x\ln x\to0^+$ quand $x\to0^+$ (car $x\ln x \to 0$, et $1 - \ln x > 0$), donc ce rapport tend vers $+\infty$.

Conclusion : $f$ n'est pas dérivable à droite de $0$ et $\Gamma$ admet au point $(0\,;-1)$ une **demi-tangente verticale** (dirigée vers le haut).

**2. a)** On étudie la limite en chaque borne ouverte du domaine. En $0^+$ : $\lim_{x\to0^+}f=-1$ (question 1. b)).

En $e^-$ : $\ln x\to1^-$, $1-\ln x\to0^+$, et le numérateur tend vers $1$, donc $f(x)\to+\infty$. En $e^+$ : $1-\ln x\to0^-$ et le numérateur tend vers $1$, donc $f(x)\to-\infty$.

En $+\infty$ : avec la même écriture qu'en 1. b), $f(x)=\dfrac{1}{\frac1{\ln x}-1}\to-1$, car $\dfrac{1}{\ln x} \to 0$.

Conclusion : $f \to -1$ en $0^+$, $+\infty$ en $e^-$, $-\infty$ en $e^+$, $-1$ en $+\infty$.

**b)** Une limite infinie en un réel donne une asymptote verticale ; une limite finie en $+\infty$ donne une asymptote horizontale.

Conclusion : la droite $x=e$ est asymptote verticale ; la droite $y=-1$ est asymptote horizontale en $+\infty$.

**3. a)** On dérive le quotient avec $\left(\dfrac{u}{v}\right)' = \dfrac{u'v - uv'}{v^2}$, $u = \ln x$, $v = 1 - \ln x$, $v' = -\dfrac{1}{x}$ :
$$f'(x)=\dfrac{\frac1x(1-\ln x)+\ln x\cdot\frac1x}{(1-\ln x)^2}=\dfrac{1}{x(1-\ln x)^2}>0$$
sur chaque intervalle de $D_f\setminus\{0\}$.

| $x$ | $0$ | | $e$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $\|\|$ | $+$ | |
| $f(x)$ | $-1$ | $\nearrow$ | $+\infty\ \|\|\ -\infty$ | $\nearrow$ | $-1$ |

Conclusion : $f$ est strictement croissante sur $[0;e[$ et sur $]e;+\infty[$.

**b)** Un point d'inflexion est un point où $f''$ s'annule en changeant de signe. On vérifie d'abord que $A$ est sur la courbe : $\ln\dfrac{1}{e} = -1$, donc $f(1/e)=\dfrac{-1}{2}$ et $A\in\Gamma$.

En dérivant $f'(x)=x^{-1}(1-\ln x)^{-2}$ comme un produit :
$$f''(x)=-x^{-2}(1-\ln x)^{-2}+2x^{-2}(1-\ln x)^{-3}=\dfrac{-(1 - \ln x) + 2}{x^2(1 - \ln x)^3}=\dfrac{1+\ln x}{x^2(1-\ln x)^3}.$$
Sur $]0\,;e[$, $1-\ln x>0$ : $f''$ est du signe de $1 + \ln x$ ; elle s'annule en $x=\dfrac1e$ en changeant de signe (négative avant, positive après).

Conclusion : $A$ est un point d'inflexion.

**c)** La tangente en $A$ a pour équation $y = f'\!\left(\dfrac1e\right)\left(x - \dfrac1e\right) + f\!\left(\dfrac1e\right)$. On calcule le coefficient directeur, avec $(1 - \ln\frac1e)^2 = 4$ : $f'\!\left(\dfrac1e\right)=\dfrac{1}{\frac1e\times4}=\dfrac e4$, d'où $T:\ y=\dfrac e4\left(x-\dfrac1e\right)-\dfrac12 = \dfrac e4 x - \dfrac14 - \dfrac12$.

Conclusion : $\boxed{T:\ y=\dfrac e4\,x-\dfrac34}$.

**d)** On place les éléments trouvés : point de départ, inflexion, point où $f$ s'annule ($\ln x = 0 \iff x = 1$), asymptotes.

Conclusion : pour la construction : $\Gamma$ part du point $(0\,;-1)$ avec une demi-tangente verticale, passe par $(1/e\,;-1/2)$ (inflexion, tangente $T$) et par $(1\,;0)$, monte vers $+\infty$ le long de $x=e$ ; au-delà de $e$ elle vient de $-\infty$ et s'approche de $y=-1$ par le haut.

**4. a)** On simplifie $1 + f(x)$ en réduisant au même dénominateur :
$$1+f(x)=\dfrac{1-\ln x+\ln x}{1-\ln x}=\dfrac{1}{1-\ln x},$$
donc $e\,(1+f(x))^n=\dfrac{e}{(1-\ln x)^n}$.

Conclusion : $I_n=\displaystyle\int_{\frac1e}^{1}\dfrac{e}{(1-\ln x)^n}\,dx$.

**b)** On compare les intégrandes de $I_{n+1}$ et $I_n$. Pour $x\in\left[\frac1e\,;1\right]$, $\ln x\in[-1\,;0]$, donc $1-\ln x\in[1\,;2]$ et $u=\dfrac1{1-\ln x}\in\left[\dfrac12\,;1\right]$. Alors $u^{n+1}\leq u^n$ (on multiplie par un nombre de $]0;1]$) et $u^n>0$ : en intégrant (bornes dans l'ordre croissant), $I_{n+1}\leq I_n$ et $I_n>0$.

Une suite décroissante et minorée converge.

Conclusion : la suite $(I_n)$ est décroissante et minorée par $0$, donc **convergente**.

**c)** On intègre par parties en dérivant la puissance, avec $u(x)=(1-\ln x)^{-n}$ et $v'(x)=1$ ($u'(x)=\dfrac{n}{x}(1-\ln x)^{-n-1}$, $v(x)=x$) ; le facteur $x$ se simplifie :
$$\int_{1/e}^1\frac{dx}{(1-\ln x)^n}=\Big[x(1-\ln x)^{-n}\Big]_{1/e}^1-n\int_{1/e}^1\frac{dx}{(1-\ln x)^{n+1}}=1-\frac{1}{e\,2^n}-n\int_{1/e}^1\frac{dx}{(1-\ln x)^{n+1}}.$$

En multipliant par $e$ : $I_n=e-\dfrac1{2^n}-nI_{n+1}$.

Conclusion : pour tout $n\in\mathbb{N}^*$, $I_n+nI_{n+1}=e-\dfrac1{2^n}$.

**d)** On combine la relation de c) avec la décroissance de $(I_n)$, une fois au rang $n$ et une fois au rang $n - 1$.

Gauche : comme $(I_n)$ est décroissante, $I_{n+1}\leq I_n$, donc $e-\dfrac1{2^n}=I_n+nI_{n+1}\leq(n+1)I_n$ : c'est l'inégalité de gauche.

Droite : la relation du c) au rang $n-1\geq1$ donne $I_{n-1}+(n-1)I_n=e-\dfrac1{2^{n-1}}$ et $I_{n-1}\geq I_n$, donc $e-\dfrac1{2^{n-1}}\geq I_n + (n - 1)I_n = nI_n$, soit $e-\dfrac1{2^{n-1}}\geq nI_n$.

Conclusion : pour tout $n\ge2$, $\dfrac{1}{n+1}\left(e-\dfrac{1}{2^n}\right)\le I_n\le\dfrac1n\left(e-\dfrac{1}{2^{n-1}}\right)$.

**e)** On passe à la limite dans l'encadrement de d), puis dans celui obtenu en le multipliant par $n$. Les deux membres de l'encadrement de d) tendent vers $0$, donc $\lim I_n=0$ (théorème des gendarmes).

En multipliant par $n$ : $\dfrac{n}{n+1}\left(e-\dfrac1{2^n}\right)\leq nI_n\leq e-\dfrac1{2^{n-1}}$, et les deux bornes tendent vers $e$ (car $\dfrac{n}{n + 1} \to 1$ et $\dfrac{1}{2^n} \to 0$).

Conclusion : $\lim_{n\to+\infty} I_n = 0$ et $\lim_{n\to+\infty}nI_n=e$.
