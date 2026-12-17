**I. 1° a)** Continuité : on compare la limite de $f$ en $0^+$ à $f(0) = 0$. Quand $x \to 0^+$ : $-\dfrac{1}{x} \to -\infty$, donc $e^{-1/x} \to 0$ ; comme $x + 1 \to 1$, $f(x) \to 0 = f(0)$ : $f$ est **continue à droite en $0$**.

Dérivabilité : on étudie le taux d'accroissement en $0$ :
$$\dfrac{f(x) - f(0)}{x} = \dfrac{x + 1}{x}e^{-1/x} = \left(1 + \dfrac{1}{x}\right)e^{-1/x}.$$
On pose $X = \dfrac{1}{x} \to +\infty$ : $(1 + X)e^{-X} = e^{-X} + \dfrac{X}{e^X} \to 0$ par croissance comparée.

Conclusion : $f$ est **dérivable à droite en $0$** et $f'_d(0) = 0$ : demi-tangente horizontale en $O$.

**b)** Pour $x > 0$, on dérive le produit $(x + 1) \times e^{-1/x}$, sachant que $\left(-\dfrac{1}{x}\right)' = \dfrac{1}{x^2}$ :
$$f'(x) = e^{-1/x} + (x + 1)\dfrac{1}{x^2}e^{-1/x} = \dfrac{x^2 + x + 1}{x^2}e^{-1/x} > 0,$$
car $x^2 + x + 1 > 0$ (discriminant négatif) et l'exponentielle est positive. En $+\infty$, $e^{-1/x} \to 1$ et $x + 1 \to +\infty$, donc $f(x) \to +\infty$.

| $x$ | $0$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | $0$ | $+$ | |
| $f(x)$ | $0$ | ↗ | $+\infty$ |

Conclusion : $f$ est strictement croissante sur $[0;+\infty[$, de $0$ à $+\infty$.

**2° a)** On montre chaque inégalité en étudiant une fonction différence, nulle en $0$. Soit $\varphi(t) = e^{-t} + t - 1$ : $\varphi'(t) = 1 - e^{-t} \ge 0$ pour $t \ge 0$ (car $e^{-t} \le 1$) et $\varphi(0) = 0$. $\varphi$ est croissante sur $[0;+\infty[$, donc $\varphi(t) \ge \varphi(0) = 0$.

Soit $\psi(t) = \dfrac{t^2}{2} - \varphi(t)$ : $\psi'(t) = t - 1 + e^{-t} = \varphi(t) \ge 0$ et $\psi(0) = 0$, donc $\psi(t) \ge 0$.

Conclusion : pour tout $t \ge 0$, $0 \le e^{-t} + t - 1 \le \dfrac{t^2}{2}$.

**b)** On applique a) avec $t = \dfrac{1}{x}$ ($x > 0$), puis on isole $e^{-1/x}$ en retranchant $t - 1$ :
$$1 - \dfrac{1}{x} \le e^{-1/x} \le 1 - \dfrac{1}{x} + \dfrac{1}{2x^2}.$$

On multiplie par $x + 1 > 0$, ce qui conserve le sens des inégalités :
- $(x + 1)\left(1 - \dfrac{1}{x}\right) = x - \dfrac{1}{x}$ ;
- $(x + 1)\left(1 - \dfrac{1}{x} + \dfrac{1}{2x^2}\right) = x - \dfrac{1}{x} + \dfrac{1}{2x} + \dfrac{1}{2x^2} = x - \dfrac{1}{2x} + \dfrac{1}{2x^2}$.

Il reste à retrancher $x$ aux trois membres.

Conclusion : pour tout $x > 0$, $-\dfrac{1}{x} \le f(x) - x \le \dfrac{1}{2x^2} - \dfrac{1}{2x}$.

**c)** On passe à la limite dans l'encadrement de b). Les deux bornes tendent vers $0$ en $+\infty$ ; par le théorème des gendarmes,
$$\lim\limits_{x \to +\infty}\big(f(x) - x\big) = 0.$$

Position : pour $x > 1$, $\dfrac{1}{2x^2} - \dfrac{1}{2x} = \dfrac{1 - x}{2x^2} < 0$, donc $f(x) - x < 0$.

Conclusion : la droite $\Delta : y = x$ est **asymptote oblique** à $(C)$ en $+\infty$, et $(C)$ est au-dessous de $\Delta$ pour $x > 1$.

**3°** On place les éléments trouvés (unité 4 cm) : le point $O$ avec sa demi-tangente horizontale, le point $\left(1;\dfrac{2}{e}\right)$ (car $f(1) = 2e^{-1} \approx 0{,}74$), la droite $\Delta$.

Conclusion : $(C)$ part de $O$ avec une demi-tangente horizontale, est croissante, passe par $\left(1;\dfrac{2}{e}\right)$ et se rapproche de $\Delta$ par-dessous.

**4° a)** On applique le théorème de la bijection : $f$ est continue et strictement croissante sur $[0;+\infty[$, avec $f(0) = 0$ et $\lim\limits_{x \to +\infty} f(x) = +\infty$.

Conclusion : $f$ réalise une bijection de $[0;+\infty[$ sur $J = [0;+\infty[$.

**b)** Dans un repère orthonormé, les courbes d'une bijection et de sa réciproque sont symétriques par rapport à la première bissectrice. La symétrie échange les tangentes horizontales et verticales, et laisse $\Delta : y = x$ invariante.

Conclusion : $(C')$ est la symétrique de $(C)$ par rapport à la droite $y = x$ ; elle admet en $O$ une demi-tangente verticale et l'asymptote $y = x$.

**II. 1° a)** On reprend la méthode de I. 1° a). Quand $x \to 0^+$ : $e^{-1/x} \to 0$ et $x + \dfrac{1}{n} \to \dfrac{1}{n}$, donc $f_n(x) \to 0 = f_n(0)$. Le taux d'accroissement est
$$\dfrac{f_n(x)}{x} = \left(1 + \dfrac{1}{nx}\right)e^{-1/x} = e^{-X} + \dfrac{1}{n}\,\dfrac{X}{e^X} \to 0 \quad \left(X = \dfrac{1}{x} \to +\infty\right).$$

Conclusion : $f_n$ est continue et dérivable à droite en $0$, avec $f_n'(0) = 0$.

**b)** Pour $x > 0$, on dérive comme en I. 1° b) :
$$f_n'(x) = e^{-1/x}\left(1 + \dfrac{x + \frac{1}{n}}{x^2}\right) > 0.$$
$f_n$ est continue et strictement croissante sur $]0;+\infty[$, de $0$ (limite en $0^+$) à $+\infty$ (limite en $+\infty$). Elle réalise donc une bijection de $]0;+\infty[$ sur $]0;+\infty[$.

Conclusion : comme $\dfrac{1}{n} \in ]0;+\infty[$, l'équation $f_n(x) = \dfrac{1}{n}$ a une unique solution $\alpha_n > 0$.

**2° a)** On calcule la différence et on factorise par $\dfrac{1}{n} - \dfrac{1}{n + 1}$ :
$$g_{n+1}(x) - g_n(x) = \left(\dfrac{1}{n + 1} - \dfrac{1}{n}\right)e^{-1/x} - \dfrac{1}{n + 1} + \dfrac{1}{n} = \left(\dfrac{1}{n} - \dfrac{1}{n + 1}\right)\left(1 - e^{-1/x}\right) > 0$$
pour $x > 0$, car $\dfrac{1}{n} > \dfrac{1}{n + 1}$ et $e^{-1/x} < 1$.

On applique en $x = \alpha_n$ : $g_{n+1}(\alpha_n) > g_n(\alpha_n) = 0 = g_{n+1}(\alpha_{n+1})$. Comme $g_{n+1}$ est strictement croissante, elle conserve l'ordre : $\alpha_n > \alpha_{n+1}$.

Conclusion : $(\alpha_n)$ est **strictement décroissante** ; elle est minorée par $0$, donc **convergente**.

**b)** On traduit l'égalité $f_n(\alpha_n) = \dfrac{1}{n}$, en multipliant par $n\,e^{1/\alpha_n}$ :
$$\left(\alpha_n + \dfrac{1}{n}\right)e^{-1/\alpha_n} = \dfrac{1}{n} \iff n\alpha_n + 1 = e^{1/\alpha_n} \iff \alpha_n = \dfrac{1}{n}\left(e^{\frac{1}{\alpha_n}} - 1\right).$$

Limite, par l'absurde : soit $\ell \ge 0$ la limite de $(\alpha_n)$. Si $\ell > 0$, alors $e^{1/\alpha_n} - 1 \to e^{1/\ell} - 1$ (réel) et $\alpha_n = \dfrac{1}{n}\left(e^{1/\alpha_n} - 1\right) \to 0$, ce qui contredit $\ell > 0$.

Conclusion : $\lim\limits_{n \to +\infty}\alpha_n = 0$.
