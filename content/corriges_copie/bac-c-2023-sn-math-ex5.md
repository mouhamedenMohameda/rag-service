**1. a)** On utilise les limites de l'exponentielle aux bornes, puis on interprète une limite finie en l'infini comme une asymptote horizontale.

En $-\infty$ : $e^x \to 0$, donc $f(x) \to \dfrac{1}{1+0} = 1$ : asymptote horizontale $y = 1$.

En $+\infty$ : $e^x \to +\infty$, donc $1+e^x\to+\infty$ et $f(x) \to 0$ : asymptote horizontale $y = 0$.

Conclusion : $\lim_{-\infty}f=1$ et $\lim_{+\infty}f=0$ ; $\Gamma$ admet les asymptotes $y=1$ en $-\infty$ et $y=0$ en $+\infty$.

**b)** On dérive $f = \dfrac1v$ avec $v = 1+e^x$, en utilisant $\left(\dfrac1v\right)' = -\dfrac{v'}{v^2}$ :
$$f'(x) = -\dfrac{e^x}{(1 + e^x)^2} < 0,$$
car $e^x>0$.

| $x$ | $-\infty$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $-\frac14$ | $-$ | |
| $f(x)$ | $1$ | ↘ | $\frac12$ | ↘ | $0$ |

Conclusion : $f$ est strictement décroissante sur $\mathbb{R}$, de $1$ à $0$, avec $f(0) = \dfrac{1}{2}$.

**2. a)** Le point $I(a;b)$ est centre de symétrie si $f(a+x)+f(a-x)=2b$ pour tout $x$ ; ici $a=0$ et $b=\dfrac12$. On transforme $f(-x)$ en multipliant numérateur et dénominateur par $e^x$ :
$$f(-x) = \dfrac{1}{1 + e^{-x}} = \dfrac{e^x}{e^x + 1},\qquad f(x) + f(-x) = \dfrac{1 + e^x}{1 + e^x} = 1 = 2 \times \dfrac{1}{2}.$$

Conclusion : $I\left(0;\dfrac{1}{2}\right)$ est centre de symétrie de $\Gamma$.

**b)** On dérive $f'$ comme un quotient, puis on factorise par $e^x(1+e^x)$ :
$$f''(x) = -\dfrac{e^x(1 + e^x)^2 - e^x \times 2e^x(1 + e^x)}{(1 + e^x)^4} = -\dfrac{e^x(1+e^x)\big(1+e^x-2e^x\big)}{(1+e^x)^4} = \dfrac{e^x(e^x - 1)}{(1 + e^x)^3}.$$

$e^x>0$ et $(1+e^x)^3>0$, donc $f''$ est du signe de $e^x-1$, c'est-à-dire du signe de $x$ : elle s'annule en changeant de signe en $0$, donc $I$ est un **point d'inflexion**.

La tangente en $I$ a pour équation $y=f'(0)\,x+f(0)$, avec $f'(0) = -\dfrac{1}{(1+1)^2} = -\dfrac{1}{4}$.

Conclusion : $T : y = -\dfrac{1}{4}x + \dfrac{1}{2}$.

**c)** On trace les deux asymptotes, le point $I$ et la tangente $T$, puis la courbe décroissante, en utilisant la symétrie de centre $I$.

Conclusion : $\Gamma$ : asymptotes $y = 1$ et $y = 0$, symétrique par rapport à $I$, traverse sa tangente $T$ en $I$.

**3. a)** Pour $I_0$, on fait apparaître une forme $\dfrac{u'}{u}$ en multipliant numérateur et dénominateur par $e^{-x}$ : avec $u = 1+e^{-x}$, $u' = -e^{-x}$.
$$I_0 = \displaystyle\int_0^1\dfrac{e^{-x}}{e^{-x} + 1}\,dx = \big[-\ln(1 + e^{-x})\big]_0^1 = \ln 2 - \ln\left(1 + \dfrac{1}{e}\right) = \ln\left(\dfrac{2e}{e + 1}\right).$$

Pour la monotonie, on compare les intégrandes. Pour $x \in [0;1]$ : $-(n+1)x\leq-nx$, donc $e^{-(n+1)x} \le e^{-nx}$ ; en divisant par $1+e^x>0$ et en intégrant (bornes dans l'ordre croissant), $I_{n+1} \le I_n$ ($I_1 \le I_0$ aussi, car $I_0 = \displaystyle\int_0^1 \dfrac{e^{-0x}}{1 + e^x}\,dx$).

Conclusion : $I_0 = \ln\left(\dfrac{2e}{e + 1}\right)$ ; $(I_n)$ est **décroissante** ; elle est positive (intégrande positive), donc minorée par $0$, donc **convergente**.

**b)** On additionne les deux intégrales (linéarité) et on simplifie grâce à $1 + e^{-x} = e^{-x}(e^x + 1)$ :
$$I_n + I_{n+1} = \displaystyle\int_0^1\dfrac{e^{-nx}(1 + e^{-x})}{1 + e^x}\,dx = \int_0^1 e^{-nx}e^{-x}\,dx = \left[-\dfrac{e^{-(n+1)x}}{n + 1}\right]_0^1.$$

Conclusion : $I_n + I_{n+1} = \dfrac{1 - e^{-(n+1)}}{n + 1}$.

**c)** On combine la décroissance de $(I_n)$ avec la relation de b), une fois au rang $n$ et une fois au rang $n-1$. $(I_n)$ décroissante : $2I_{n+1} \le I_n + I_{n+1} \le 2I_n$.
- $2I_n \ge I_n + I_{n+1} = \dfrac{1 - e^{-n-1}}{n + 1}$, d'où $I_n \ge \dfrac{1 - e^{-n-1}}{2(n + 1)}$ ;
- avec b) au rang $n - 1$ : $2I_n \le I_{n-1} + I_n = \dfrac{1 - e^{-n}}{n}$, d'où $I_n \le \dfrac{1 - e^{-n}}{2n}$.

Pour les limites, on applique le théorème des gendarmes. Les deux bornes tendent vers $0$ (car $e^{-n}\to0$ et $\dfrac1n\to0$) : $\lim\limits_{n \to +\infty} I_n = 0$. En multipliant par $n$ :
$$\dfrac{n(1 - e^{-n-1})}{2(n + 1)} \le nI_n \le \dfrac{1 - e^{-n}}{2},$$
et les deux bornes tendent vers $\dfrac{1}{2}$ (car $\dfrac{n}{n+1}\to1$).

Conclusion : $\lim\limits_{n \to +\infty} I_n = 0$ et $\lim\limits_{n \to +\infty} nI_n = \dfrac{1}{2}$.
