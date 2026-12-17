"""Corrections — maths série C, session normale 2012 (exercices 1 à 4).

Rédigées d'après le corrigé du recueil d'annales C, puis contrôlées par calcul formel.
"""
from enonces_c_2012_sn import EN_ATTENTE as _ATTENTE, ENONCES as _CHARGES

_E = {**_CHARGES, **_ATTENTE}

CORRECTIONS: dict[str, dict] = {}
CHECKS: dict[str, list[str]] = {}


def _add(eid, correction, note="", checks=None):
    CORRECTIONS[eid] = {"enonce": _E[eid]["enonce"], "correction": correction.strip() + "\n", "note": note}
    CHECKS[eid] = list(checks or [])


_add("bac-c-2012-sn-math-ex1", r"""
**1.** En $-\infty$ : $e^x \to 0$ et $\ln(e^x + 1) \to \ln 1 = 0$, donc $f(x) \to 0$ : l'axe des abscisses est asymptote à $(C)$ en $-\infty$. En $+\infty$ : $e^x \to +\infty$ et $\ln(e^x + 1) \to +\infty$, donc $f(x) \to +\infty$. Enfin $\dfrac{f(x)}{x} = \dfrac{e^x}{x}\ln(e^x + 1) \to +\infty$ (produit de deux limites infinies) : $(C)$ admet en $+\infty$ une **branche parabolique de direction l'axe $(Oy)$**.

**2. a)** $f'(x) = e^x\ln(e^x + 1) + e^x\cdot\dfrac{e^x}{e^x + 1} = e^x\ln(e^x + 1) + \dfrac{e^{2x}}{e^x + 1} > 0$ pour tout réel $x$ (somme de deux termes strictement positifs).

| $x$ | $-\infty$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | | $+$ | |
| $f(x)$ | $0$ | $\nearrow$ | $+\infty$ |

**b)** $f$ est continue et strictement croissante sur $\mathbb{R}$ : elle réalise une bijection de $\mathbb{R}$ sur $J = \left]\lim\limits_{-\infty} f ; \lim\limits_{+\infty} f\right[ = ]0 ; +\infty[$.

**c)** La courbe est croissante, tangente à l'axe $(Ox)$ à l'infini côté $-\infty$, passe par $\left(0 ; \ln 2\right)$ et monte avec une branche parabolique verticale.

**3. Méthode a.** On a $f'(x) - f(x) = \dfrac{e^{2x}}{e^x + 1}$. Or $\dfrac{e^{2x}}{e^x + 1} = e^x - \dfrac{e^x}{e^x + 1} = e^x - \dfrac{1}{1 + e^{-x}}$ et $\dfrac{1}{1 + e^{-x}} = 1 - \dfrac{e^{-x}}{1 + e^{-x}}$. Donc
$$f'(x) = f(x) + e^x - 1 + \dfrac{e^{-x}}{1 + e^{-x}}, \qquad a = 1,\ b = -1,\ c = 1.$$
Une primitive de $e^x - 1 + \dfrac{e^{-x}}{1 + e^{-x}}$ est $e^x - x - \ln(1 + e^{-x})$ (car $\dfrac{d}{dx}\left[-\ln(1 + e^{-x})\right] = \dfrac{e^{-x}}{1 + e^{-x}}$). Donc
$$I = \int_0^1 f = \Big[f(x)\Big]_0^1 - \Big[e^x - x - \ln(1 + e^{-x})\Big]_0^1 = \left(e\ln(e + 1) - \ln 2\right) - \left(e - 2 - \ln(1 + e^{-1}) + \ln 2\right).$$
Comme $\ln(1 + e^{-1}) = \ln(e + 1) - 1$ : $I = (e + 1)\ln(e + 1) - e + 1 - 2\ln 2$.

**Méthode b.** Avec $t = e^x + 1$, $dt = e^x\,dx$, et les bornes $x = 0 \to t = 2$, $x = 1 \to t = e + 1$ : $I = \displaystyle\int_2^{e+1} \ln t\,dt$. Par parties ($u = \ln t$, $v' = 1$) : $\displaystyle\int \ln t\,dt = t\ln t - t$, donc $I = \Big[t\ln t - t\Big]_2^{e+1} = (e + 1)\ln(e + 1) - (e + 1) - 2\ln 2 + 2$, soit
$$I = (e + 1)\ln(e + 1) - e + 1 - 2\ln 2 \approx 1{,}7785.$$
""", checks=[
    "all(close(diff(exp(x)*log(exp(x) + 1), x).subs(x, v), exp(v)*log(exp(v) + 1) + exp(v) - 1 + exp(-v)/(1 + exp(-v))) for v in [-2, 0, 1, 3])",
    "integ(exp(x)*log(exp(x) + 1), 0, 1, (E + 1)*log(E + 1) - E + 1 - 2*log(2))",
    "integ(log(x), 2, E + 1, (E + 1)*log(E + 1) - (E + 1) - 2*log(2) + 2)",
    "close(exp(0)*log(exp(0) + 1), log(2))",
])

_add("bac-c-2012-sn-math-ex2", r"""
**1. a)** $\overrightarrow{AB} = (1 ; 1 ; -2)$, $\overrightarrow{AC} = (2 ; 0 ; 1)$, $\overrightarrow{DE} = (1 ; -5 ; -2)$. $\overrightarrow{DE}\cdot\overrightarrow{AB} = 1 - 5 + 4 = 0$ et $\overrightarrow{DE}\cdot\overrightarrow{AC} = 2 + 0 - 2 = 0$. Comme $\overrightarrow{AB}$ et $\overrightarrow{AC}$ ne sont pas colinéaires, $\overrightarrow{DE}$ est orthogonal à deux vecteurs directeurs du plan : il est **normal** au plan $(ABC)$.

**b)** $(ABC) : x - 5y - 2z + d = 0$ ; avec $A(2 ; 1 ; 3)$ : $2 - 5 - 6 + d = 0$ donc $d = 9$ : **$x - 5y - 2z + 9 = 0$**. (Vérification : $B$ : $3 - 10 - 2 + 9 = 0$ ; $C$ : $4 - 5 - 8 + 9 = 0$.)

**c)** $(DE)$ passe par $D(5 ; 3 ; -2)$ de vecteur directeur $\overrightarrow{DE} = (1 ; -5 ; -2)$ : $\begin{cases} x = 5 + t \\ y = 3 - 5t \\ z = -2 - 2t \end{cases}$, $t \in \mathbb{R}$.

**d)** $(DE)$ est la perpendiculaire au plan $(ABC)$ passant par $D$ : $F = (DE) \cap (ABC)$. En remplaçant : $(5 + t) - 5(3 - 5t) - 2(-2 - 2t) + 9 = 30t + 3 = 0$, donc $t = -\dfrac{1}{10}$ et **$F\left(\dfrac{49}{10} ; \dfrac{7}{2} ; -\dfrac{9}{5}\right)$**. Pour $D$, $t = 0$ ; pour $E$, $t = 1$ ; pour $F$, $t = -\dfrac{1}{10}$. Donc $\overrightarrow{DF} = -\dfrac{1}{10}\overrightarrow{DE}$ et $\overrightarrow{EF} = -\dfrac{11}{10}\overrightarrow{DE}$, d'où $\overrightarrow{EF} = 11\,\overrightarrow{DF}$ : **$k = 11$**.

**2. a)** $\overrightarrow{AB} \wedge \overrightarrow{AC} = (1 ; -5 ; -2)$, de norme $\sqrt{30}$. L'aire de $ABC$ vaut $\dfrac{\sqrt{30}}{2}$ ; la hauteur est $DF = \dfrac{1}{10}\|\overrightarrow{DE}\| = \dfrac{\sqrt{30}}{10}$ (distance de $D$ au plan : $\dfrac{|5 - 15 + 4 + 9|}{\sqrt{30}} = \dfrac{3}{\sqrt{30}} = \dfrac{\sqrt{30}}{10}$). Donc $V = \dfrac{1}{3}\times\dfrac{\sqrt{30}}{2}\times\dfrac{3}{\sqrt{30}} = \dfrac{1}{2}$ unité de volume. (Contrôle : $V = \dfrac{1}{6}\left|\left(\overrightarrow{AB}\wedge\overrightarrow{AC}\right)\cdot\overrightarrow{AD}\right| = \dfrac{|3 - 10 + 10|}{6} = \dfrac{1}{2}$.)

**b)** *$\Gamma_1$* : la somme des coefficients $11 - 1 = 10 \neq 0$, le barycentre de $\{(D, 11) ; (E, -1)\}$ est $\dfrac{11D - E}{10} = F$ (d'après $\overrightarrow{EF} = 11\overrightarrow{DF}$). Donc $11MD^2 - ME^2 = 10MF^2 + 11FD^2 - FE^2$, avec $FD^2 = \dfrac{30}{100} = \dfrac{3}{10}$ et $FE^2 = \dfrac{121 \times 30}{100} = \dfrac{363}{10}$ : $11FD^2 - FE^2 = \dfrac{33 - 363}{10} = -33$. L'équation devient $10MF^2 - 33 = -30$, soit $MF^2 = \dfrac{3}{10}$ : **$\Gamma_1$ est la sphère de centre $F$ et de rayon $\sqrt{\dfrac{3}{10}} = FD$** (elle passe par $D$).

*$\Gamma_2$* : avec $M(x ; y ; z)$, $MD^2 - ME^2 = 2x - 10y - 4z + (25 + 9 + 4) - (36 + 4 + 16) = 2(x - 5y - 2z) - 18$. Donc $MD^2 - ME^2 = -36 \iff 2(x - 5y - 2z) = -18 \iff x - 5y - 2z + 9 = 0$ : **$\Gamma_2$ est le plan $(ABC)$** (plan orthogonal à $(DE)$ contenant $F$).
""", checks=[
    "close(1*1 + 1*(-5) + (-2)*(-2), 0) and close(2*1 + 0*(-5) + 1*(-2), 0)",
    "all(close(a - 5*b - 2*c + 9, 0) for a, b, c in [(2, 1, 3), (3, 2, 1), (4, 1, 4)])",
    "close((5 + Rational(-1, 10)) - 5*(3 - 5*Rational(-1, 10)) - 2*(-2 - 2*Rational(-1, 10)) + 9, 0)",
    "close(5 + Rational(-1, 10), Rational(49, 10)) and close(3 - 5*Rational(-1, 10), Rational(7, 2)) and close(-2 - 2*Rational(-1, 10), -Rational(9, 5))",
    "close((11*5 - 6)/10, Rational(49, 10)) and close((11*3 + 2)/10, Rational(7, 2)) and close((11*(-2) + 4)/10, -Rational(9, 5))",
    "close(Matrix([[3, 2, -5], [1, 1, -2], [2, 0, 1]]).det()/6, Rational(1, 2))",
    "all(close(11*((a - 5)**2 + (b - 3)**2 + (c + 2)**2) - ((a - 6)**2 + (b + 2)**2 + (c + 4)**2), 10*((a - Rational(49, 10))**2 + (b - Rational(7, 2))**2 + (c + Rational(9, 5))**2) - 33) for a in [0, 1] for b in [0, 2] for c in [0, 3])",
    "all(close(((a - 5)**2 + (b - 3)**2 + (c + 2)**2) - ((a - 6)**2 + (b + 2)**2 + (c + 4)**2), 2*(a - 5*b - 2*c) - 18) for a in [0, 1] for b in [0, 2] for c in [0, 3])",
])

_add("bac-c-2012-sn-math-ex3", r"""
**1. a)** $\Delta = 36\cos^2\theta - 4\left(4 + 5\cos^2\theta\right) = 16\cos^2\theta - 16 = -16\sin^2\theta = (4i\sin\theta)^2$. Les solutions sont $z = \dfrac{6\cos\theta \pm 4i\sin\theta}{2}$, soit
$$z_1 = 3\cos\theta + 2i\sin\theta, \qquad z_2 = 3\cos\theta - 2i\sin\theta.$$
(Pour $\theta \in [0 ; \pi[$, $\sin\theta \geq 0$ donc $\operatorname{Im}(z_1) \geq 0$.)

**b)** *Solution double* : $\Delta = 0 \iff \sin\theta = 0 \iff \theta = 0$ ou $\theta = \pi$. Pour $\theta = 0$ la solution double est $3$, pour $\theta = \pi$ c'est $-3$. La condition $\operatorname{Re}(z_1) \geq 0$ retient $\theta = 0$ : $z_1 = z_2 = 3$ et $A_1 = A_2 = A(3)$.

*Deux solutions imaginaires pures* : $\operatorname{Re} z = 3\cos\theta = 0 \iff \theta = \dfrac{\pi}{2}$ ou $\theta = \dfrac{3\pi}{2}$, et alors $z = \pm 2i$ ($\sin\theta = \pm 1$). Avec $\operatorname{Im}(z_1) \geq 0$ : $B_1(2i)$ et $B_2(-2i)$.

**2. a)** $M_1$ et $M_2$ ont pour coordonnées $(x ; y) = (3\cos\theta ; \pm 2\sin\theta)$. Donc $\dfrac{x^2}{9} + \dfrac{y^2}{4} = \cos^2\theta + \sin^2\theta = 1$. Réciproquement tout point de cette courbe est atteint pour une valeur de $\theta$. Le lieu est $\Gamma : \dfrac{x^2}{9} + \dfrac{y^2}{4} = 1$.

**b)** $\Gamma$ est une **ellipse** de centre $O$, de demi-grand axe $a = 3$ (sur $(Ox)$) et de demi-petit axe $b = 2$. $c = \sqrt{9 - 4} = \sqrt{5}$ : foyers $F(\sqrt{5} ; 0)$ et $F'(-\sqrt{5} ; 0)$, sommets $(\pm 3 ; 0)$ et $(0 ; \pm 2)$, excentricité $e = \dfrac{\sqrt{5}}{3}$.

**3. a)** La somme des coefficients vaut $-4 + 2 + 3 = 1$, donc $z' = -4z_{A_1} + 2z_{B_1} + 3z = -12 + 4i + 3z$. Donc $z' = 3z - 12 + 4i$ : $f$ est l'**homothétie de rapport $3$**. Son centre $\omega$ vérifie $\omega = 3\omega - 12 + 4i$, soit $\omega = 6 - 2i$.

**b)** L'image d'une ellipse par une homothétie de rapport $3$ est une ellipse : centre $f(O)$ d'affixe $-12 + 4i$, demi-axes $3a = 9$ et $3b = 6$. Une équation est
$$\Gamma' : \dfrac{(x + 12)^2}{81} + \dfrac{(y - 4)^2}{36} = 1.$$
Éléments : centre $\Omega'(-12 ; 4)$ ; sommets $(-3 ; 4)$, $(-21 ; 4)$, $(-12 ; 10)$, $(-12 ; -2)$ ; $c' = 3\sqrt{5}$, foyers $\left(-12 \pm 3\sqrt{5} ; 4\right)$ ; excentricité $\dfrac{\sqrt{5}}{3}$ (inchangée).
""", checks=[
    "all(close(w**2 - 6*cos(t)*w + 4 + 5*cos(t)**2, 0) for t in [0.3, 1.1, 2.5] for w in [3*cos(t) + 2*I*sin(t), 3*cos(t) - 2*I*sin(t)])",
    "all(close((3*cos(t))**2/9 + (2*sin(t))**2/4, 1) for t in [0.3, 1.1, 2.5])",
    "close(-4*3 + 2*2*I + 3*0, -12 + 4*I)",
    "close(6 - 2*I - (3*(6 - 2*I) - 12 + 4*I), 0)",
    "all(close(((3*3*cos(t) - 12 + 12) )**2/81 + (3*2*sin(t))**2/36, 1) for t in [0.4, 1.7])",
    "close(sqrt(9 - 4), sqrt(5)) and close(sqrt(81 - 36), 3*sqrt(5))",
])

_add("bac-c-2012-sn-math-ex4", r"""
**1.** $f'(x) = 1 - \dfrac{1}{x} = \dfrac{x - 1}{x}$. $f$ est décroissante sur $]0 ; 1]$ et croissante sur $[1 ; +\infty[$, avec $f(1) = 1$. $\lim\limits_{x \to 0^+} f(x) = +\infty$ (car $-\ln x \to +\infty$) et $\lim\limits_{x \to +\infty} f(x) = +\infty$ (car $x - \ln x = x\left(1 - \dfrac{\ln x}{x}\right)$).

| $x$ | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $+\infty$ | $\searrow$ | $1$ | $\nearrow$ | $+\infty$ |

**2. a)** Par parties ($u = \ln x$, $v' = 1$) : $\displaystyle\int_\lambda^1 \ln x\,dx = \Big[x\ln x - x\Big]_\lambda^1 = -1 - \lambda\ln\lambda + \lambda$.

**b)** $I(\lambda) = \displaystyle\int_\lambda^1 x\,dx - \int_\lambda^1 \ln x\,dx = \dfrac{1 - \lambda^2}{2} + 1 + \lambda\ln\lambda - \lambda$. Comme $\lambda\ln\lambda \to 0$ quand $\lambda \to 0^+$ : $\lim\limits_{\lambda \to 0^+} I(\lambda) = \dfrac{1}{2} + 1 = \dfrac{3}{2}$.

**3. a)** Sur $\left[\dfrac{k}{n} ; \dfrac{k+1}{n}\right] \subset ]0 ; 1]$, $f$ est décroissante, donc $f\left(\dfrac{k+1}{n}\right) \leq f(t) \leq f\left(\dfrac{k}{n}\right)$. En intégrant sur un intervalle de longueur $\dfrac{1}{n}$ : $\dfrac{1}{n}f\left(\dfrac{k+1}{n}\right) \leq \displaystyle\int_{k/n}^{(k+1)/n} f(t)\,dt \leq \dfrac{1}{n}f\left(\dfrac{k}{n}\right)$.

**b)** On somme pour $k = 1, \ldots, n - 1$ : $\displaystyle\sum_{k=1}^{n-1}\dfrac{1}{n}f\left(\dfrac{k+1}{n}\right) \leq \int_{1/n}^{1} f(t)\,dt \leq \sum_{k=1}^{n-1}\dfrac{1}{n}f\left(\dfrac{k}{n}\right)$. Le membre de gauche est $S_n - \dfrac{1}{n}f\left(\dfrac{1}{n}\right)$ et celui de droite est $S_n - \dfrac{1}{n}f(1) \leq S_n$. Donc $S_n - \dfrac{1}{n}f\left(\dfrac{1}{n}\right) \leq I\left(\dfrac{1}{n}\right) \leq S_n$, d'où $I\left(\dfrac{1}{n}\right) \leq S_n \leq I\left(\dfrac{1}{n}\right) + \dfrac{1}{n}f\left(\dfrac{1}{n}\right)$.

**c)** $\dfrac{1}{n}f\left(\dfrac{1}{n}\right) = \dfrac{1}{n}\left(\dfrac{1}{n} + \ln n\right) \to 0$ et $I\left(\dfrac{1}{n}\right) \to \dfrac{3}{2}$ (2.b). Par le théorème des gendarmes, $\lim\limits_{n \to +\infty} S_n = \dfrac{3}{2}$.

**4. a)** $\displaystyle\sum_{k=1}^{n}\ln\dfrac{k}{n} = \ln\prod_{k=1}^{n}\dfrac{k}{n} = \ln\dfrac{n!}{n^n}$ et $\displaystyle\sum_{k=1}^{n} k = \dfrac{n(n+1)}{2}$.

**b)** $S_n = \dfrac{1}{n}\displaystyle\sum_{k=1}^{n}\left(\dfrac{k}{n} - \ln\dfrac{k}{n}\right) = \dfrac{1}{n^2}\cdot\dfrac{n(n+1)}{2} - \dfrac{1}{n}\ln\dfrac{n!}{n^n}$. Or $\ln U_n = \dfrac{1}{n}\ln\dfrac{n!}{n^n}$ (car $U_n = \dfrac{(n!)^{1/n}}{n}$). Donc $S_n = \dfrac{n^2 + n}{2n^2} - \ln U_n$.

**c)** $\ln U_n = \dfrac{n^2 + n}{2n^2} - S_n \to \dfrac{1}{2} - \dfrac{3}{2} = -1$. Par continuité de l'exponentielle, $\lim\limits_{n \to +\infty} U_n = e^{-1} = \dfrac{1}{e}$.
""", checks=[
    "all(close(integrate(x - log(x), (x, l, 1)), (1 - l**2)/2 + 1 + l*log(l) - l) for l in [Rational(1, 2), Rational(1, 10)])",
    "lim(x*log(x), 0, 0, '+')",
    "all(close(sum(Rational(k, n)*Rational(1, n) for k in range(1, n + 1)), Rational(n**2 + n, 2*n**2)) for n in [2, 5, 9])",
    "all(close(sum(log(Rational(k, n)) for k in range(1, n + 1)), log(factorial(n)/Rational(n)**n)) for n in [2, 5, 9])",
    "all(close(sum((Rational(k, n) - log(Rational(k, n)))/n for k in range(1, n + 1)), Rational(n**2 + n, 2*n**2) - log(factorial(n)**(Rational(1, n))/n)) for n in [2, 5, 9])",
    "close(log(factorial(2000)**(Rational(1, 2000))/2000), -1, 5e-3)",
])

# Exercice 2 : son énoncé n'est pas chargé (voir EN_ATTENTE dans enonces_c_2012_sn),
# sa correction vérifiée attend donc avec lui. Ses CHECKS restent contrôlés.
EN_ATTENTE: dict[str, dict] = {eid: CORRECTIONS.pop(eid) for eid in _ATTENTE}

# Corrigés rédigés « copie de bac » (content/corriges_copie/, voir _copie.py).
from _copie import appliquer as _copie  # noqa: E402

_copie(CORRECTIONS)
_copie(EN_ATTENTE)
