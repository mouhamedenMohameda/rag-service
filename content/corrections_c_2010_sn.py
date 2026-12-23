"""Corrections — maths série C, session normale 2010 (exercices 1 à 4).

Rédigées d'après le corrigé du recueil d'annales C, puis contrôlées par calcul formel.
"""
from enonces_c_2010_sn import ENONCES as _E

CORRECTIONS: dict[str, dict] = {}
CHECKS: dict[str, list[str]] = {}


def _add(eid, correction, note="", checks=None):
    CORRECTIONS[eid] = {"enonce": _E[eid]["enonce"], "correction": correction.strip() + "\n", "note": note}
    CHECKS[eid] = list(checks or [])


_add("bac-c-2010-sn-math-ex1", r"""
**1. a)** $f'(x) = e^x - 1$, qui s'annule en $0$. $f$ est décroissante sur $]-\infty ; 0]$ et croissante sur $[0 ; +\infty[$, avec $f(0) = 0$ (minimum). $\lim\limits_{x \to -\infty} f(x) = +\infty$ (car $e^x \to 0$ et $-x - 1 \to +\infty$) et $\lim\limits_{x \to +\infty} f(x) = +\infty$.

| $x$ | $-\infty$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $+\infty$ | $\searrow$ | $0$ | $\nearrow$ | $+\infty$ |

**b)** Le minimum de $f$ est $0$, donc $f(x) \geq 0$ : $e^x \geq x + 1$ pour tout réel $x$.

**2. a)** Pour $x > -1$, $1 + x > 0$. Posons $X = \ln(1 + x)$ ; l'inégalité de 1.b) appliquée à $X$ donne $e^X \geq X + 1$, c'est-à-dire $1 + x \geq \ln(1 + x) + 1$, soit $\ln(1 + x) \leq x$.

**b)** Pour $x < 1$, $-x > -1$ : on applique 2.a) à $-x$ : $\ln(1 - x) \leq -x$.

**3. a)** Pour $k \geq 1$, 2.a) avec $x = \dfrac{1}{k}$ donne $\ln\left(1 + \dfrac{1}{k}\right) \leq \dfrac{1}{k}$, soit $\ln(k + 1) - \ln k \leq \dfrac{1}{k}$. En sommant de $k = 1$ à $n$ (télescopage) : $\ln(n + 1) - \ln 1 \leq S_n$, donc $S_n \geq \ln(n + 1)$.

**b)** $\ln(n + 1) \to +\infty$, donc $\lim\limits_{n \to +\infty} S_n = +\infty$.

**4. a)** $U_n - U_{n-1} = S_n - S_{n-1} - \ln n + \ln(n - 1) = \dfrac{1}{n} + \ln\dfrac{n - 1}{n} = \dfrac{1}{n} + \ln\left(1 - \dfrac{1}{n}\right)$. D'après 2.b) avec $x = \dfrac{1}{n} < 1$ : $\ln\left(1 - \dfrac{1}{n}\right) \leq -\dfrac{1}{n}$, donc $U_n - U_{n-1} \leq 0$ : **$(U_n)$ est décroissante**.

**b)** $U_n = S_n - \ln n = \displaystyle\sum_{k=1}^{n-1}\left[\dfrac{1}{k} - \ln\left(1 + \dfrac{1}{k}\right)\right] + \dfrac{1}{n}$ (car $\ln n = \displaystyle\sum_{k=1}^{n-1}\ln\dfrac{k + 1}{k}$). Chaque terme entre crochets est $\geq 0$ d'après 2.a), et le premier ($k = 1$) vaut $1 - \ln 2 > 0$. Donc $U_n \geq 1 - \ln 2 > 0$ : $(U_n)$ est décroissante et minorée, donc **convergente** vers $\gamma \geq 1 - \ln 2 > 0$. Enfin $U_2 = \dfrac{3}{2} - \ln 2 \approx 0{,}81 < 1$ et $(U_n)$ décroît, donc $\gamma \leq U_2 < 1$. Ainsi $0 < \gamma < 1$ ($\gamma \approx 0{,}577$).
""", checks=[
    "all(close(diff(exp(x) - x - 1, x).subs(x, v), exp(v) - 1) for v in [-1, 0, 2])",
    "close(exp(0) - 0 - 1, 0)",
    "close(1 - log(2), 0.3068528194, 1e-9)",
    "close(Rational(3, 2) - log(2), 0.8068528194, 1e-9)",
    "all(close(sum(Rational(1, j) for j in range(1, n + 1)) - log(n) - (sum(Rational(1, j) for j in range(1, n)) - log(n - 1)), Rational(1, n) + log(1 - Rational(1, n))) for n in [2, 3, 10])",
    "close(sum(Rational(1, j) for j in range(1, 5001)) - log(5000), 0.5772, 1e-3)",
])

_add("bac-c-2010-sn-math-ex2", r"""
**1. a)** $P(i) = i^3 - (6\cos\theta + i)i^2 + \left(4 + 5\cos^2\theta + 6i\cos\theta\right)i - \left(4 + 5\cos^2\theta\right)i = -i + 6\cos\theta + i + \left(4 + 5\cos^2\theta\right)i - 6\cos\theta - \left(4 + 5\cos^2\theta\right)i = 0$. Donc $z_0 = i$ est solution.

En développant $(z - i)(z^2 + az + b) = z^3 + (a - i)z^2 + (b - ia)z - ib$ et en identifiant : $a - i = -(6\cos\theta + i)$ donc $a = -6\cos\theta$ ; $-ib = -(4 + 5\cos^2\theta)i$ donc $b = 4 + 5\cos^2\theta$ ; et $b - ia = 4 + 5\cos^2\theta + 6i\cos\theta$ ✓. 
$$P(z) = (z - i)\left(z^2 - 6\cos\theta\,z + 4 + 5\cos^2\theta\right).$$

**b)** Pour $z^2 - 6\cos\theta\,z + 4 + 5\cos^2\theta = 0$ : $\Delta = 36\cos^2\theta - 16 - 20\cos^2\theta = -16\sin^2\theta = (4i\sin\theta)^2$. Donc $z = 3\cos\theta \pm 2i\sin\theta$ : $z_1 = 3\cos\theta + 2i\sin\theta$ et $z_2 = 3\cos\theta - 2i\sin\theta$ (avec $\operatorname{Im} z_1 \geq 0$ quand $\sin\theta \geq 0$).

**2. a)** $z_G = \dfrac{z_0 + z_1 + z_2}{3} = \dfrac{i + 6\cos\theta}{3} = 2\cos\theta + \dfrac{1}{3}i$.

**b)** $G$ a pour coordonnées $\left(2\cos\theta ; \dfrac{1}{3}\right)$ : son ordonnée est constante et son abscisse décrit $[-2 ; 2]$. **$\Gamma$ est le segment** d'extrémités $\left(-2 ; \dfrac{1}{3}\right)$ et $\left(2 ; \dfrac{1}{3}\right)$, porté par la droite $y = \dfrac{1}{3}$.

**3. a)** $M_1$ et $M_2$ ont pour coordonnées $(3\cos\theta ; \pm 2\sin\theta)$ : $\dfrac{x^2}{9} + \dfrac{y^2}{4} = \cos^2\theta + \sin^2\theta = 1$. Réciproquement tout point de cette courbe est atteint. **$\Gamma'$ est l'ellipse d'équation $\dfrac{x^2}{9} + \dfrac{y^2}{4} = 1$.**

**b)** Centre $O$ ; demi-grand axe $a = 3$ (sur $(Ox)$), demi-petit axe $b = 2$ ; sommets $(\pm 3 ; 0)$ et $(0 ; \pm 2)$. $c = \sqrt{9 - 4} = \sqrt{5}$ (foyers $(\pm\sqrt{5} ; 0)$) et l'excentricité est $e = \dfrac{\sqrt{5}}{3}$.
""", checks=[
    "all(close(I**3 - (6*cos(t) + I)*I**2 + (4 + 5*cos(t)**2 + 6*I*cos(t))*I - (4 + 5*cos(t)**2)*I, 0) for t in [0.4, 1.9, 4])",
    "all(close(w**3 - (6*cos(t) + I)*w**2 + (4 + 5*cos(t)**2 + 6*I*cos(t))*w - (4 + 5*cos(t)**2)*I, 0) for t in [0.4, 1.9, 4] for w in [I, 3*cos(t) + 2*I*sin(t), 3*cos(t) - 2*I*sin(t)])",
    "all(close((I + 3*cos(t) + 2*I*sin(t) + 3*cos(t) - 2*I*sin(t))/3, 2*cos(t) + I/3) for t in [0.4, 1.9])",
    "all(close((3*cos(t))**2/9 + (2*sin(t))**2/4, 1) for t in [0.4, 1.9])",
])

_add("bac-c-2010-sn-math-ex3", r"""
**1. a)** $u'(x) = 1 + \dfrac{1}{x} > 0$ : $u$ est strictement croissante sur $]0 ; +\infty[$, avec $\lim\limits_{x \to 0^+} u(x) = -\infty$ et $\lim\limits_{x \to +\infty} u(x) = +\infty$.

| $x$ | $0$ | | $+\infty$ |
|---|---|---|---|
| $u'(x)$ | | $+$ | |
| $u(x)$ | $-\infty$ | $\nearrow$ | $+\infty$ |

**b)** $u$ est continue et strictement croissante sur $]0 ; +\infty[$ : elle réalise une bijection de $]0 ; +\infty[$ sur $\mathbb{R}$.

**c)** $0 \in \mathbb{R}$ admet donc un unique antécédent $\alpha$. $u(1) = -1 < 0$ et $u(2) = \ln 2 > 0$, donc $1 \leq \alpha \leq 2$ ($\alpha \approx 1{,}557$).

**d)** $u(x) < 0$ sur $]0 ; \alpha[$, $u(\alpha) = 0$, $u(x) > 0$ sur $]\alpha ; +\infty[$.

**2. a)** $x^2\ln x \to 0$ quand $x \to 0^+$, donc $f(x) \to 0 = f(0)$ : $f$ est continue à droite en $0$.

**b)** $\dfrac{f(x) - f(0)}{x} = -\dfrac{3}{4}x + 1 - \dfrac{1}{2}x\ln x \to 1$ quand $x \to 0^+$. $f$ est dérivable à droite en $0$ et $f_d'(0) = 1$ : la courbe admet à l'origine une **demi-tangente de pente $1$** (la droite $y = x$).

**c)** $f'(x) = -\dfrac{3}{2}x + 1 - x\ln x - \dfrac{1}{2}x = 1 - 2x - x\ln x$. Or $x\,u\!\left(\dfrac{1}{x}\right) = x\left(\dfrac{1}{x} - 2 + \ln\dfrac{1}{x}\right) = 1 - 2x - x\ln x$ ✓. Comme $x > 0$, $f'(x)$ a le signe de $u\!\left(\dfrac{1}{x}\right)$ : $f'(x) > 0 \iff \dfrac{1}{x} > \alpha \iff x < \dfrac{1}{\alpha}$.

**d)** $f$ est croissante sur $\left]0 ; \dfrac{1}{\alpha}\right]$ et décroissante sur $\left[\dfrac{1}{\alpha} ; +\infty\right[$. $\lim\limits_{x \to +\infty} f(x) = -\infty$ (le terme $-\dfrac{1}{2}x^2\ln x$ domine). On a $f(1) = \dfrac{1}{4} > 0$ et $f(2) = -3 + 2 - 2\ln 2 = -1 - 2\ln 2 < 0$. Sur $\left[\dfrac{1}{\alpha} ; +\infty\right[$ ($\dfrac{1}{\alpha} < 1$), $f$ est continue, strictement décroissante, de maximum $f\left(\dfrac{1}{\alpha}\right) > f(1) > 0$ vers $-\infty$ : elle s'annule une seule fois en $\beta$, et comme $f(1) > 0 > f(2)$, $1 \leq \beta \leq 2$ ($\beta \approx 1{,}193$). Sur $]0 ; \dfrac{1}{\alpha}]$, $f > 0$ (car $f(0) = 0$ et $f$ est croissante), donc il n'y a pas d'autre solution.

| $x$ | $0$ | | $\dfrac{1}{\alpha}$ | | $\beta$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | | $-$ | |
| $f(x)$ | $0$ | $\nearrow$ | max | $\searrow$ | $0$ | $\searrow$ | $-\infty$ |

**e)** La courbe part de $O$ avec la demi-tangente $y = x$, monte jusqu'à son maximum (en $x = \dfrac{1}{\alpha} \approx 0{,}64$, avec $f \approx 0{,}33$), puis décroît, coupe l'axe en $\beta \approx 1{,}19$ et tend vers $-\infty$.

**3. a)** Une primitive de $f$ est $F(x) = \dfrac{x^2}{2} - \dfrac{7}{36}x^3 - \dfrac{x^3\ln x}{6}$. En effet, par parties, $\displaystyle\int x^2\ln x\,dx = \dfrac{x^3\ln x}{3} - \dfrac{x^3}{9}$, donc $\displaystyle\int\left(-\dfrac{1}{2}x^2\ln x\right)dx = -\dfrac{x^3\ln x}{6} + \dfrac{x^3}{18}$, et $\displaystyle\int\left(-\dfrac{3}{4}x^2 + x\right)dx = -\dfrac{x^3}{4} + \dfrac{x^2}{2}$ ; la somme donne $F$ (car $-\dfrac{1}{4} + \dfrac{1}{18} = -\dfrac{7}{36}$). Ainsi
$$I_n = F(\beta) - F\left(\dfrac{1}{n}\right) = F(\beta) - \dfrac{1}{2n^2} + \dfrac{7}{36n^3} - \dfrac{\ln n}{6n^3}.$$
Avec $f(\beta) = 0$, on a $\ln\beta = \dfrac{2}{\beta} - \dfrac{3}{2}$ et donc $F(\beta) = \dfrac{\beta^2}{6} + \dfrac{\beta^3}{18}$.

**b)** Quand $n \to +\infty$, $\dfrac{1}{2n^2} \to 0$, $\dfrac{7}{36n^3} \to 0$ et $\dfrac{\ln n}{6n^3} \to 0$ : $\lim\limits_{n \to +\infty} I_n = F(\beta) = \dfrac{\beta^2}{6} + \dfrac{\beta^3}{18} \approx 0{,}33$. C'est l'**aire** (en cm²) du domaine limité par $(C)$, l'axe des abscisses et la droite $x = \beta$ (la fonction $f$ est positive sur $[0 ; \beta]$).
""", checks=[
    "close(1 - 2 + log(1), -1) and close(2 - 2 + log(2), log(2))",
    "all(close(diff(-Rational(3, 4)*x**2 + x - x**2*log(x)/2, x).subs(x, v), v*(1/v - 2 + log(1/v))) for v in [0.3, 1, 2])",
    "close(nsolve(x - 2 + log(x), x, 1.5), 1.5571, 1e-3)",
    "close(-Rational(3, 4) + 1, Rational(1, 4)) and close(-3 + 2 - 2*log(2), -1 - 2*log(2))",
    "all(close(diff(x**2/2 - Rational(7, 36)*x**3 - x**3*log(x)/6, x).subs(x, v), -Rational(3, 4)*v**2 + v - v**2*log(v)/2) for v in [0.5, 1, 2])",
    "close(nsolve(-Rational(3, 4)*x**2 + x - x**2*log(x)/2, x, 1.5), 1.19299, 1e-4)",
    "close(integrate(-Rational(3, 4)*x**2 + x - x**2*log(x)/2, (x, 0, nsolve(-Rational(3, 4)*x**2 + x - x**2*log(x)/2, x, 1.5))), nsolve(-Rational(3, 4)*x**2 + x - x**2*log(x)/2, x, 1.5)**2/6 + nsolve(-Rational(3, 4)*x**2 + x - x**2*log(x)/2, x, 1.5)**3/18, 1e-6)",
])

_add("bac-c-2010-sn-math-ex4", r"""
**1.** Figure : le carré $ABCD$, les milieux $I$, $J$, $K$, $L$, le point $E$ (symétrique de $C$ par rapport à $D$) et le point $F$ (symétrique de $B$ par rapport à $A$) ; $EFBC$ est un rectangle de longueur $2a$ et de largeur $a$.

**2. a)** $DC = FE = a$ et $\overrightarrow{DC} \neq \overrightarrow{FE}$, donc il existe une unique rotation $r$ telle que $r(D) = F$ et $r(C) = E$.

- Angle de $r$ : $(\overrightarrow{DC}, \overrightarrow{FE}) = (\overrightarrow{FA}, \overrightarrow{FE}) = \dfrac{\pi}{2}$.
- Centre de $r$ : il est sur la médiatrice de $[DF]$ et sur celle de $[CE]$. Or $AD = AF = a$ et $(\overrightarrow{AD}, \overrightarrow{AF}) = \dfrac{\pi}{2}$, donc $r(D) = F$ pour la rotation de centre $A$ ; de même $AC = AE = a\sqrt{2}$ et $(\overrightarrow{AC}, \overrightarrow{AE}) = \dfrac{\pi}{2}$.

D'où $r = r\left(A ; \dfrac{\pi}{2}\right)$.

**b)** $r$ a pour centre $A$ et pour angle $\dfrac{\pi}{2}$ ; une rotation d'angle $\dfrac{\pi}{2}$ est la composée de deux réflexions d'axes passant par $A$ et faisant un angle de $\dfrac{\pi}{4}$.

- $(\overrightarrow{AC}, \overrightarrow{AD}) = \dfrac{\pi}{4}$, donc $r = S_{(AD)} \circ S_{(AC)}$ : $\Delta_1 = (AD)$.
- $AFED$ est un carré (de côté $a$) dont $(AE)$ est une diagonale, donc l'angle des droites $(AE)$ et $(AB)$ vaut $\dfrac{\pi}{4}\ [\pi]$, et $r = S_{(AB)} \circ S_{(AE)}$ : $\Delta_2 = (AE)$.

**c)** $\sigma = S_{(AB)} \circ S_{(AD)} \circ S_{(AC)} = S_{(AB)} \circ r = S_{(AB)} \circ S_{(AB)} \circ S_{(AE)} = S_{(AE)}$.

$\sigma$ est la réflexion d'axe $(AE)$.

**3. a)** $D \neq C$ et $L \neq D$, donc il existe une unique similitude directe $s_1$ telle que $s_1(D) = L$ et $s_1(C) = D$.

- Angle : $(\overrightarrow{DC}, \overrightarrow{LD}) = (\overrightarrow{DC}, \overrightarrow{DL}) + \pi = -\dfrac{\pi}{2} + \pi = \dfrac{\pi}{2}$.
- Rapport : $\dfrac{LD}{DC} = \dfrac{a/2}{a} = \dfrac{1}{2}$.

Donc $s_1$ a pour angle $\dfrac{\pi}{2}$ et pour rapport $\dfrac{1}{2}$.

**b)** $s_1(D) = L$, $s_1(C) = D$ et $s_1(R) = R$, d'où :

$(\overrightarrow{RD}, \overrightarrow{RL}) = \dfrac{\pi}{2} \Rightarrow R$ appartient au cercle de diamètre $[DL]$ ;

$(\overrightarrow{RC}, \overrightarrow{RD}) = \dfrac{\pi}{2} \Rightarrow R$ appartient au cercle de diamètre $[CD]$.

$R$ est donc le point d'intersection, autre que $D$, de ces deux cercles. D'autre part $(\overrightarrow{RC}, \overrightarrow{RD}) + (\overrightarrow{RD}, \overrightarrow{RL}) = \dfrac{\pi}{2} + \dfrac{\pi}{2} = \pi$, donc $R$, $C$ et $L$ sont alignés : $R \in (CL)$.

L'image de la droite $(CL)$ par $s_1$ (d'angle $\dfrac{\pi}{2}$) est la droite passant par $s_1(C) = D$ et perpendiculaire à $(CL)$. Or $(DI) \perp (CL)$ : la rotation $r\left(O ; \dfrac{\pi}{2}\right)$ envoie $C$ sur $D$ et $L$ sur $I$. Donc $s_1\big((CL)\big) = (DI)$, et puisque $s_1(R) = R$ avec $R \in (CL)$, on a $R \in (DI)$.

D'où $\{R\} = (CL) \cap (DI)$, et les droites $(CL)$ et $(DI)$ sont perpendiculaires.

**c)** $h = h\left(C ; \dfrac{1}{2}\right)$ et $f = h \circ r$. $f$ est la composée d'une homothétie de rapport $\dfrac{1}{2}$ et d'une rotation d'angle $\dfrac{\pi}{2}$ : c'est une similitude directe de rapport $\dfrac{1}{2}$ et d'angle $\dfrac{\pi}{2}$. Elle vérifie :

$f(D) = h\big(r(D)\big) = h(F) = L$ ; $\quad f(C) = h\big(r(C)\big) = h(E) = D$.

Donc $f = s_1$, car $f$ et $s_1$ coïncident en deux points distincts.

**d)** $s_1$ a pour centre $R$, pour rapport $\dfrac{1}{2}$ et pour angle $\dfrac{\pi}{2}$ : sa forme réduite est $s_1 = h_1 \circ r_1 = r_1 \circ h_1$ avec $h_1 = h\left(R ; \dfrac{1}{2}\right)$ et $r_1 = r\left(R ; \dfrac{\pi}{2}\right)$.

**4. a)** $s_2(F) = B$ et $s_2(B) = C$ ; l'angle de $s_2$ est $(\overrightarrow{FB}, \overrightarrow{BC}) = (\overrightarrow{BF}, \overrightarrow{BC}) + \pi = -\dfrac{\pi}{2} + \pi = \dfrac{\pi}{2}$.

Le rapport de $s_2$ est $\dfrac{BC}{FB} = \dfrac{a}{2a} = \dfrac{1}{2}$. Donc $s_2 = S\left(Q ; \dfrac{1}{2} ; \dfrac{\pi}{2}\right)$.

**b)** $Q$ est le centre de $s_2$ :
$(\overrightarrow{QF}, \overrightarrow{QB}) = \dfrac{\pi}{2}$ et $(\overrightarrow{QB}, \overrightarrow{QC}) = \dfrac{\pi}{2}$ $\Rightarrow (\overrightarrow{QF}, \overrightarrow{QB}) + (\overrightarrow{QB}, \overrightarrow{QC}) = \pi \Rightarrow Q \in (FC)$.

Or $L$ est le centre du rectangle $EFBC$, donc le milieu de $[FC]$ : $(FC) = (CL)$ et $Q \in (CL)$.

D'autre part, $s_2(B) = C$ et $s_2(C)$ est le point $M$ tel que $CM = \dfrac{1}{2}BC$ et $(\overrightarrow{BC}, \overrightarrow{CM}) = \dfrac{\pi}{2}$ : c'est $K$. Donc $s_2\big((FC)\big) = (BK)$ et, comme $s_2(Q) = Q$ : $Q \in (CL) \cap (BK)$.

**5. a)** Soit $H = \operatorname{bar}\{(A ; -1) ; (B ; 2) ; (C ; 1) ; (D ; 3)\}$. Par associativité du barycentre : comme $\overrightarrow{AD} = \overrightarrow{BC}$, le système $\{(A ; -1) ; (D ; 1)\}$ se remplace par $\{(B ; -1) ; (C ; 1)\}$, d'où $H = \operatorname{bar}\{(B ; 1) ; (C ; 2) ; (D ; 2)\} = \operatorname{bar}\{(B ; 1) ; (K ; 4)\}$, donc $H \in (BK)$.

De même, comme $\overrightarrow{AB} = \overrightarrow{DC}$, $\{(A ; -2) ; (B ; 2)\}$ se remplace par $\{(D ; -2) ; (C ; 2)\}$, d'où $H = \operatorname{bar}\{(A ; 1) ; (C ; 3) ; (D ; 1)\} = \operatorname{bar}\{(L ; 2) ; (C ; 3)\}$, donc $H \in (LC)$.

Donc $H$ coïncide avec le point $Q$, intersection de $(BK)$ et $(LC)$ : $Q = \operatorname{bar}\{(A ; -1) ; (B ; 2) ; (C ; 1) ; (D ; 3)\}$.

**b)** Étant donné que $P$ est l'intersection de $(AJ)$ et $(BK)$, $R$ celle de $(DI)$ et $(CL)$, $S$ celle de $(AJ)$ et $(DI)$, par analogie avec la question a) (permutation circulaire des sommets) :

- $P = \operatorname{bar}\{(D ; -1) ; (A ; 2) ; (B ; 1) ; (C ; 3)\}$ ;
- $R = \operatorname{bar}\{(B ; -1) ; (C ; 2) ; (D ; 1) ; (A ; 3)\}$ ;
- $S = \operatorname{bar}\{(C ; -1) ; (D ; 2) ; (A ; 1) ; (B ; 3)\}$.

**c)** La rotation $r\left(O ; \dfrac{\pi}{2}\right)$ envoie $A \mapsto B \mapsto C \mapsto D \mapsto A$, donc elle envoie $S \mapsto P \mapsto Q \mapsto R \mapsto S$ (mêmes coefficients) : $PQRS$ est un carré de centre $O$.

On a $KB = AJ = \sqrt{a^2 + \dfrac{a^2}{4}} = \dfrac{a\sqrt{5}}{2}$. D'après 5.a), $Q = \operatorname{bar}\{(B ; 1) ; (K ; 4)\}$, donc $BQ = \dfrac{4}{5}BK = \dfrac{2a\sqrt{5}}{5}$. La rotation $r\left(O ; \dfrac{\pi}{2}\right)$ envoie $(AJ)$ sur $(BK)$, donc $(AJ) \perp (BK)$ et $P$ est le pied de la hauteur issue de $B$ dans le triangle $ABJ$ rectangle en $B$ : $BP = \dfrac{AB \times BJ}{AJ} = \dfrac{a \times \frac{a}{2}}{\frac{a\sqrt{5}}{2}} = \dfrac{a\sqrt{5}}{5}$. Donc $PQ = BQ - BP = \dfrac{a\sqrt{5}}{5}$.

D'où $PQ = QR = RS = SP = \dfrac{2}{5} \times \dfrac{a\sqrt{5}}{2} = \dfrac{a\sqrt{5}}{5}$ et

$$\mathcal{A}_{PQRS} = \left(\dfrac{a\sqrt{5}}{5}\right)^2 = \dfrac{5a^2}{25} = \dfrac{a^2}{5} = \dfrac{1}{5}\mathcal{A}_{ABCD}.$$

**6. a)** Une similitude directe de centre $O$ qui transforme le carré $ABCD$ en $PQRS$ transforme un côté en un côté, donc son rapport est

$$k = \dfrac{\text{côté de } PQRS}{\text{côté de } ABCD} = \dfrac{a\sqrt{5}}{5} \times \dfrac{1}{a} = \dfrac{\sqrt{5}}{5}.$$

Toutes ces similitudes ont le même rapport $\dfrac{\sqrt{5}}{5}$.

**b)** La similitude $g$ d'angle $\theta \in \left]0 ; \dfrac{\pi}{2}\right[$ est $g : A \mapsto S$, $B \mapsto P$ ; donc $\theta = (\overrightarrow{AB}, \overrightarrow{SP}) = (\overrightarrow{AB}, \overrightarrow{AJ})$ (car $S$ et $P$ sont sur $(AJ)$). Dans le triangle $ABJ$ rectangle en $B$, $AJ = \dfrac{a\sqrt{5}}{2}$ :

$$\sin\theta = \dfrac{BJ}{AJ} = \dfrac{\frac{a}{2}}{\frac{a\sqrt{5}}{2}} = \dfrac{1}{\sqrt{5}} = \dfrac{\sqrt{5}}{5} \ ; \quad \cos\theta = \dfrac{AB}{AJ} = \dfrac{a}{\frac{a\sqrt{5}}{2}} = \dfrac{2}{\sqrt{5}} = \dfrac{2\sqrt{5}}{5}.$$

**c)** Les autres similitudes de l'ensemble $\Gamma$ envoient $A$ sur $P$, $Q$ ou $R$ ; leurs angles sont :

$$\theta + \dfrac{\pi}{2}\ [2\pi], \quad \theta + \pi\ [2\pi], \quad \theta + \dfrac{3\pi}{2}\ [2\pi].$$
""", note=("D'après le corrigé officiel IPN (recueil 2012-2013, p. 91-93). Coquilles du corrigé corrigées : en 3.b) il écrit « {A} = (CL)∩(DI) » pour {R} ; en 3.d) "
           "« r₁ = r(R ; 1/2) » pour r(R ; π/2) ; en 5.c) l'aire est écrite « (a√5/2)² » pour (a√5/5)²."),
   checks=[
    "close((I - I/2)/(1 + I - I), I/2)",
    "close((I/2 + Rational(1, 2))/(1 - I/2), Rational(1, 5) + Rational(3, 5)*I)",
    "close((1 + I/2)/(1 - I/2), Rational(3, 5) + Rational(4, 5)*I)",
    "close((I/2)*(1 + I) + 1 + I/2, Rational(1, 2) + I)",
    "close((-1*0 + 2*1 + 1*(1 + I) + 3*I)/5, Rational(3, 5) + Rational(4, 5)*I)",
    "close((-1*I + 2*0 + 1*1 + 3*(1 + I))/5, Rational(4, 5) + Rational(2, 5)*I)",
    "close((-1*1 + 2*(1 + I) + 1*I + 3*0)/5, Rational(1, 5) + Rational(3, 5)*I)",
    "close((-1*(1 + I) + 2*I + 1*0 + 3*1)/5, Rational(2, 5) + Rational(1, 5)*I)",
    "close(Abs((Rational(3, 5) + Rational(4, 5)*I) - (Rational(4, 5) + Rational(2, 5)*I))**2, Rational(1, 5))",
    "close(((Rational(2, 5) + Rational(1, 5)*I) - (Rational(1, 2) + I/2))/(0 - (Rational(1, 2) + I/2)), (2 + I)/5)",
])

# Corrigés rédigés « copie de bac » (content/corriges_copie/, voir _copie.py).
from _copie import appliquer as _copie  # noqa: E402

_copie(CORRECTIONS)
