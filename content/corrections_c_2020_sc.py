"""Corrections — maths série C, session complémentaire 2020 (exercices 1 à 4).

Le sujet ne vient avec aucun corrigé officiel : ces corrections sont rédigées par nous et
contrôlées par calcul formel. Elles doivent rester marquées « non vérifié » (case
« Correction officielle » décochée) tant qu'un enseignant ne les a pas relues.
"""
from enonces_c_2020_sc import ENONCES as _E

CORRECTIONS: dict[str, dict] = {}
CHECKS: dict[str, list[str]] = {}
NV = "Correction rédigée par nous, sans corrigé officiel : non vérifié (contrôlée par calcul formel)."


def _add(eid, correction, note="", checks=None):
    CORRECTIONS[eid] = {"enonce": _E[eid]["enonce"], "correction": correction.strip() + "\n", "note": (note + " " + NV).strip()}
    CHECKS[eid] = list(checks or [])


_add("bac-c-2020-sc-math-ex1", r"""
**1.** On a $2\times n-1\times(2n-1)=1$, donc, d'après le théorème de Bézout, $n$ et $2n-1$ sont premiers entre eux.

**2. a)** $b-2a=(2n-1)-2(n-2)=3$. Le nombre $d$ divise $a$ et $b$, donc divise $b-2a=3$ : $d\in\{1\,;3\}$.

**b)** Si $a$ et $b$ sont multiples de 3, alors $n\equiv2\pmod 3$, donc $n+1\equiv0\pmod 3$. Réciproquement, si $n+1$ est multiple de 3, alors $n\equiv2\pmod 3$, donc $a=n-2\equiv0$ et $b=2n-1\equiv3\equiv0\pmod 3$. Ainsi $d=3$ si $n+1$ est multiple de 3, et $d=1$ sinon.

**c)** $p=n(n^2+n-6)=n(n-2)(n+3)$ et $q=(2n-1)(n+3)$ : les deux sont divisibles par $n+3$.

**3. a)** $d$ divise $n-2$, donc $n(n-2)$, et $d$ divise $2n-1$ : $d$ est un diviseur commun de $n(n-2)$ et $2n-1$, donc $d$ divise $S$.

**b)** $S$ divise $2n-1$, et $n$ est premier avec $2n-1$ (question 1) : tout diviseur commun de $S$ et $n$ divise $n$ et $2n-1$, donc vaut 1. Ainsi $S$ et $n$ sont premiers entre eux.

**c)** $S$ divise $n(n-2)$ et est premier avec $n$ : d'après le théorème de Gauss, $S$ divise $n-2$. Comme $S$ divise aussi $2n-1$, $S$ divise $\text{PGCD}(n-2\,;2n-1)=d$. Avec la question 3. a), $d$ divise $S$ : comme ce sont deux entiers positifs qui se divisent mutuellement, $S=d$.

**d)** $\text{PGCD}(p\,;q)=(n+3)\,\text{PGCD}\big(n(n-2)\,;2n-1\big)=(n+3)S=(n+3)d$. Donc
$$\text{PGCD}(p\,;q)=\begin{cases}3(n+3) & \text{si } n+1 \text{ est multiple de 3},\\ n+3 & \text{sinon.}\end{cases}$$

**4.** Pour $n=2020$, $n+1=2021$ n'est pas multiple de 3 (la somme de ses chiffres est $5$). Donc $\text{PGCD}(p\,;q)=2020+3=\mathbf{2023}$.
""", checks=[
    "all(close(gcd(k**3 + k**2 - 6*k, 2*k**2 + 5*k - 3), (k + 3)*(3 if k % 3 == 2 else 1)) for k in range(2, 80))",
    "close(gcd(2020**3 + 2020**2 - 6*2020, 2*2020**2 + 5*2020 - 3), 2023)",
    "all(close(gcd(k - 2, 2*k - 1), gcd(k*(k - 2), 2*k - 1)) for k in range(2, 80))",
    "all(close((2*k - 1) - 2*(k - 2), 3) for k in range(2, 20))",
])

_add("bac-c-2020-sc-math-ex2", r"""
**1. a)** $e^{-x^2}\to0$ quand $x\to+\infty$, donc $\displaystyle\lim_{x\to+\infty}f(x)=+\infty$ et $\displaystyle\lim_{x\to+\infty}\big(f(x)-2x\big)=\lim_{x\to+\infty}\big(-e^{-x^2}\big)=0$.

**b)** $f'(x)=2+2xe^{-x^2}$. Pour $x\geq0$, $2xe^{-x^2}\geq0$, donc $f'(x)\geq2>0$ : $f'$ est strictement positive sur $\mathbb{R}_+$.

**c)** $f$ est strictement croissante sur $\mathbb{R}_+$, avec $f(0)=-1$ et $\lim_{+\infty}f=+\infty$.

| $x$ | $0$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | | $+$ | |
| $f(x)$ | $-1$ | $\nearrow$ | $+\infty$ |

**2. a)** $f$ est continue et strictement croissante sur $\mathbb{R}_+$, donc réalise une bijection de $\mathbb{R}_+$ sur $J=f(\mathbb{R}_+)=[-1\,;+\infty[$.

**b)** $0\in J$, donc l'équation $f(x)=0$ admet une unique solution $\alpha\in\mathbb{R}_+$. Comme $f(0)=-1<0$ et $f(1)=2-e^{-1}>0$, et $f$ est strictement croissante, $0<\alpha<1$ (on trouve $\alpha\approx0{,}42$).

**c)** $f(x)<0$ pour $0\leq x<\alpha$, $f(\alpha)=0$ et $f(x)>0$ pour $x>\alpha$.

**3. a)** $\lim_{x\to+\infty}\big(f(x)-2x\big)=0$ : la droite $D$ d'équation $y=2x$ est asymptote oblique à $(C)$ en $+\infty$. De plus $f(x)-2x=-e^{-x^2}<0$ : $(C)$ est en dessous de $D$.

**b)** Une tangente parallèle à $D$ a pour coefficient directeur $2$ : $f'(x)=2\iff2xe^{-x^2}=0\iff x=0$. La tangente $T$ au point d'abscisse $0$ a pour équation $y=f'(0)\,x+f(0)$, soit $\boxed{T:\ y=2x-1}$.

**c)** Pour la construction : $D:y=2x$, $T:y=2x-1$, $(C)$ part du point $(0\,;-1)$, coupe l'axe des abscisses en $\alpha\approx0{,}42$ et se rapproche de $D$ par en dessous. $(C')$ est la symétrique de $(C)$ par rapport à la droite $y=x$ (elle passe par $(-1\,;0)$ et $(0\,;\alpha)$).

**4. a)** La fonction $t\mapsto e^{-t^2}$ est continue sur $\mathbb{R}_+$, donc $x\mapsto\displaystyle\int_0^xe^{-t^2}\,dt$ est dérivable (c'est la primitive nulle en $0$) de dérivée $e^{-x^2}$. Donc $g$ est dérivable et $g'(x)=2x-e^{-x^2}=f(x)$.

**b)** Sur $[0\,;\alpha]$, $f\leq0$ : l'aire du domaine délimité par $(C)$ et les axes est
$$S=-\int_0^\alpha f(x)\,dx=-\big[g(x)\big]_0^\alpha=-g(\alpha)\quad(\text{car }g(0)=0),$$
en unités d'aire.
""", checks=[
    "close(diff(2*x - exp(-x**2), x).subs(x, 1), 2 + 2*exp(-1))",
    "close(2 - exp(-1) > 0 and 1, 1)",
    "racine(2*x - exp(-x**2), 0, 1)",
    "same(diff(2*x - exp(-x**2), x), 2 + 2*x*exp(-x**2))",
    "close(diff(2*x - exp(-x**2), x).subs(x, 0), 2)",
    "close(-integrate(2*x - exp(-x**2), (x, 0, nsolve(2*x - exp(-x**2), x, 0.4))), -(nsolve(2*x - exp(-x**2), x, 0.4)**2 - integrate(exp(-x**2), (x, 0, nsolve(2*x - exp(-x**2), x, 0.4)))))",
    "close(nsolve(2*x - exp(-x**2), x, 0.4), 0.4194, 1e-3)",
])

_add("bac-c-2020-sc-math-ex3", r"""
**1. a)** $(2i)^2=-4$, $(2i)^3=-8i$ :
$P(2i)=-8i+4(3\sqrt{3}+7i)+(-8+12i\sqrt{3})(2i)+12\sqrt{3}-4i=-8i+12\sqrt{3}+28i-16i-24\sqrt{3}+12\sqrt{3}-4i=0.$

Donc $2i$ est racine : $P(z)=(z-2i)\big(z^2-(3\sqrt{3}+5i)z+2+6i\sqrt{3}\big)$ (la somme des racines vaut $3\sqrt{3}+7i$ et leur produit $-12\sqrt{3}+4i$). Le discriminant du second facteur est $\Delta=(3\sqrt{3}+5i)^2-4(2+6i\sqrt{3})=-6+6i\sqrt{3}=(\sqrt{3}+3i)^2$, d'où les racines
$$z=\frac{3\sqrt{3}+5i\pm(\sqrt{3}+3i)}{2}\ :\quad 2\sqrt{3}+4i\quad\text{et}\quad\sqrt{3}+i.$$
Les solutions sont $2i$, $\sqrt{3}+i$ et $2\sqrt{3}+4i$. Avec $\text{Im}(z_B)<\text{Im}(z_A)<\text{Im}(z_C)$ (parties imaginaires $1<2<4$) :
$$A(2i),\qquad B(\sqrt{3}+i),\qquad C(2\sqrt{3}+4i).$$

**b)** $\overrightarrow{AB}=\sqrt{3}-i$ donc $AB=2$ ; $\overrightarrow{BC}=\sqrt{3}+3i$ donc $BC=2\sqrt{3}$ ; $\overrightarrow{AC}=2\sqrt{3}+2i$ donc $AC=4$. Comme $AB^2+BC^2=4+12=16=AC^2$, le triangle $ABC$ est **rectangle en $B$** ; de plus $\cos\widehat{BAC}=\dfrac{AB}{AC}=\dfrac12$, donc $\widehat{BAC}=60^\circ$ et $\widehat{ACB}=30^\circ$.

**c)** $1\times z_A+2z_B-z_C=2i+2\sqrt{3}+2i-2\sqrt{3}-4i=0$, et la somme des coefficients vaut $1+2-1=2\neq0$ : $O$ est le barycentre de $\{(A;1);(B;2);(C;-1)\}$ ($z_O=\dfrac{z_A+2z_B-z_C}{2}=0$).

**d)** $OA=2$, $OB=|\sqrt{3}+i|=2$ et $AB=2$ : le triangle $OAB$ est **équilatéral**. De plus $\overrightarrow{AC}=2\sqrt{3}+2i=2\,\overrightarrow{OB}$ : les droites $(AC)$ et $(OB)$ sont parallèles et $AC=2\,OB$. Les quatre points $A$, $O$, $B$, $C$ forment donc un **trapèze** de bases $[OB]$ et $[AC]$ (dans l'ordre $A,O,B,C$ ; l'ordre « $AOCB$ » du sujet donnerait un quadrilatère croisé, car $[AC]$ et $[OB]$ sont les diagonales).

**2. a)** La somme des coefficients vaut $2$ et $O$ est le barycentre : $MA^2+2MB^2-MC^2=2MO^2+OA^2+2OB^2-OC^2=2MO^2+4+8-28=2MO^2-16$ (avec $OC^2=12+16=28$). L'égalité devient $MO^2=4$ : $\Gamma_1$ est le **cercle de centre $O$ et de rayon $2$** (il passe par $A$ et $B$).

**b)** Ici la somme des coefficients est nulle. Avec $M(x\,;y)$ : $MA^2-2MB^2+MC^2=\big(OA^2-2OB^2+OC^2\big)-2\,\overrightarrow{OM}\cdot\big(\overrightarrow{OA}-2\overrightarrow{OB}+\overrightarrow{OC}\big)$. Or $OA^2-2OB^2+OC^2=4-8+28=24$ et $z_A-2z_B+z_C=4i$, soit le vecteur $4\vec v$. Donc l'expression vaut $24-8y$, et elle est égale à $8$ si et seulement si $y=2$ : $\Gamma_2$ est la **droite d'équation $y=2$**, parallèle à l'axe des abscisses et passant par $A$.

**c)** $\overrightarrow{MA}+2\overrightarrow{MB}-\overrightarrow{MC}=2\overrightarrow{MO}$ et $\overrightarrow{MA}-2\overrightarrow{MB}+\overrightarrow{MC}=\overrightarrow{OA}-2\overrightarrow{OB}+\overrightarrow{OC}=4\vec v$ (vecteur constant). Le produit scalaire vaut $2\overrightarrow{MO}\cdot4\vec v=-8y$, égal à $-16$ si et seulement si $y=2$ : $\Gamma_3=\Gamma_2$, la droite d'équation $y=2$.

**3. a)** L'écriture complexe est $z'-z_A=k(z-z_A)$ avec $k=\dfrac{z_C-z_A}{z_B-z_A}=\dfrac{2\sqrt{3}+2i}{\sqrt{3}-i}=\dfrac{(2\sqrt{3}+2i)(\sqrt{3}+i)}{4}=1+i\sqrt{3}$. D'où $z'=(1+i\sqrt{3})(z-2i)+2i$, soit
$$\boxed{z'=(1+i\sqrt{3})\,z+2\sqrt{3}}.$$
Vérification : $S(B)=(1+i\sqrt{3})(\sqrt{3}+i)+2\sqrt{3}=4i+2\sqrt{3}=z_C$.

**b)** $1+i\sqrt{3}=2e^{i\pi/3}$ : le rapport de $S$ est $2$ et une mesure de son angle est $\dfrac{\pi}{3}$ (car $\cos\dfrac{\pi}{3}=\dfrac12$ et $\sin\dfrac{\pi}{3}=\dfrac{\sqrt{3}}{2}$).

**c)** $z_D=(1+i\sqrt{3})(2\sqrt{3}+4i)+2\sqrt{3}=2\sqrt{3}+4i+6i-4\sqrt{3}+2\sqrt{3}=10i$.

**d)** $S(E)=O\iff(1+i\sqrt{3})z_E+2\sqrt{3}=0\iff z_E=\dfrac{-2\sqrt{3}}{1+i\sqrt{3}}=\dfrac{-2\sqrt{3}(1-i\sqrt{3})}{4}$, soit $z_E=-\dfrac{\sqrt{3}}{2}+\dfrac32\,i$.
""", note="Le triangle ABC, le quadrilatère et les ensembles de points se construisent sur une figure (à ajouter).", checks=[
    "close(2*I**3 + 0, 2*I**3)",
    "close((2*I)**3 - (3*sqrt(3) + 7*I)*(2*I)**2 + (-8 + 12*I*sqrt(3))*(2*I) + 12*sqrt(3) - 4*I, 0)",
    "all(close((r)**3 - (3*sqrt(3) + 7*I)*r**2 + (-8 + 12*I*sqrt(3))*r + 12*sqrt(3) - 4*I, 0) for r in (2*I, sqrt(3) + I, 2*sqrt(3) + 4*I))",
    "close(abs(sqrt(3) - I)**2 + abs(sqrt(3) + 3*I)**2, abs(2*sqrt(3) + 2*I)**2)",
    "close(2*I + 2*(sqrt(3) + I) - (2*sqrt(3) + 4*I), 0)",
    "close(abs(2*I), 2) and close(abs(sqrt(3) + I), 2) and close(abs(2*I - sqrt(3) - I), 2)",
    "close(abs(2*sqrt(3) + 4*I)**2, 28)",
    "close((2*sqrt(3) + 2*I)/(sqrt(3) - I), 1 + I*sqrt(3))",
    "close((1 + I*sqrt(3))*(sqrt(3) + I) + 2*sqrt(3), 2*sqrt(3) + 4*I)",
    "close((1 + I*sqrt(3))*(2*sqrt(3) + 4*I) + 2*sqrt(3), 10*I)",
    "close((1 + I*sqrt(3))*(-sqrt(3)/2 + 3*I/2) + 2*sqrt(3), 0)",
    "all(close(abs(p - 2*I)**2 + 2*abs(p - (sqrt(3) + I))**2 - abs(p - (2*sqrt(3) + 4*I))**2, 2*abs(p)**2 - 16) for p in (1 + 2*I, -3 + I, 2 - 5*I))",
    "all(close(abs(p - 2*I)**2 - 2*abs(p - (sqrt(3) + I))**2 + abs(p - (2*sqrt(3) + 4*I))**2, 24 - 8*im(p)) for p in (1 + 2*I, -3 + I, 2 - 5*I))",
])

_add("bac-c-2020-sc-math-ex4", r"""
**1. a)** $f$ est définie pour $x>0$ avec $1-\ln x\neq0$, c'est-à-dire $x\neq e$, et en $0$ par $f(0)=-1$ : $D_f=[0\,;e[\,\cup\,]e\,;+\infty[$.

**b)** $\displaystyle f(x)=\frac{\ln x}{1-\ln x}=\frac{1}{\frac1{\ln x}-1}\to\frac{1}{0-1}=-1$ quand $x\to0^+$ (car $\ln x\to-\infty$). Donc $\lim_{x\to0^+}f(x)=-1=f(0)$ : $f$ est continue à droite de $0$.

**c)** Pour $x>0$ : $\dfrac{f(x)-f(0)}{x}=\dfrac{1}{x}\left(\dfrac{\ln x}{1-\ln x}+1\right)=\dfrac{1}{x(1-\ln x)}$. Or $x(1-\ln x)=x-x\ln x\to0^+$ quand $x\to0^+$, donc ce rapport tend vers $+\infty$ : $f$ n'est pas dérivable à droite de $0$ et $\Gamma$ admet au point $(0\,;-1)$ une **demi-tangente verticale** (dirigée vers le haut).

**2. a)** $\lim_{x\to0^+}f=-1$. En $e^-$ : $\ln x\to1^-$, $1-\ln x\to0^+$, donc $f(x)\to+\infty$. En $e^+$ : $1-\ln x\to0^-$ et le numérateur tend vers $1$, donc $f(x)\to-\infty$. En $+\infty$ : $f(x)=\dfrac{1}{\frac1{\ln x}-1}\to-1$.

**b)** La droite $x=e$ est asymptote verticale ; la droite $y=-1$ est asymptote horizontale en $+\infty$.

**3. a)** $f'(x)=\dfrac{\frac1x(1-\ln x)+\ln x\cdot\frac1x}{(1-\ln x)^2}=\dfrac{1}{x(1-\ln x)^2}>0$ sur chaque intervalle de $D_f\setminus\{0\}$.

| $x$ | $0$ | | $e$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $\|\|$ | $+$ | |
| $f(x)$ | $-1$ | $\nearrow$ | $+\infty\ \|\|\ -\infty$ | $\nearrow$ | $-1$ |

**b)** $f(1/e)=\dfrac{-1}{2}$ donc $A\in\Gamma$. En dérivant $f'(x)=x^{-1}(1-\ln x)^{-2}$ : $f''(x)=-x^{-2}(1-\ln x)^{-2}+2x^{-2}(1-\ln x)^{-3}=\dfrac{1+\ln x}{x^2(1-\ln x)^3}$. Sur $]0\,;e[$, $1-\ln x>0$ : $f''$ s'annule en $x=\dfrac1e$ en changeant de signe (négative avant, positive après). Donc $A$ est un point d'inflexion.

**c)** $f'\!\left(\dfrac1e\right)=\dfrac{1}{\frac1e\times4}=\dfrac e4$, d'où $T:\ y=\dfrac e4\left(x-\dfrac1e\right)-\dfrac12$, soit $\boxed{T:\ y=\dfrac e4\,x-\dfrac34}$.

**d)** Pour la construction : $\Gamma$ part du point $(0\,;-1)$ avec une demi-tangente verticale, passe par $(1/e\,;-1/2)$ (inflexion, tangente $T$) et par $(1\,;0)$, monte vers $+\infty$ le long de $x=e$ ; au-delà de $e$ elle vient de $-\infty$ et s'approche de $y=-1$ par le haut.

**4. a)** $1+f(x)=\dfrac{1-\ln x+\ln x}{1-\ln x}=\dfrac{1}{1-\ln x}$, donc $e\,(1+f(x))^n=\dfrac{e}{(1-\ln x)^n}$.

**b)** Pour $x\in\left[\frac1e\,;1\right]$, $\ln x\in[-1\,;0]$, donc $1-\ln x\in[1\,;2]$ et $u=\dfrac1{1-\ln x}\in\left[\dfrac12\,;1\right]$. Alors $u^{n+1}\leq u^n$ et $u^n>0$ : en intégrant (bornes dans l'ordre croissant), $I_{n+1}\leq I_n$ et $I_n>0$. La suite $(I_n)$ est décroissante et minorée par $0$, donc **convergente**.

**c)** Par parties avec $u(x)=(1-\ln x)^{-n}$ et $v'(x)=1$ ($u'(x)=\dfrac{n}{x}(1-\ln x)^{-n-1}$, $v(x)=x$) :
$$\int_{1/e}^1\frac{dx}{(1-\ln x)^n}=\Big[x(1-\ln x)^{-n}\Big]_{1/e}^1-n\int_{1/e}^1\frac{dx}{(1-\ln x)^{n+1}}=1-\frac{1}{e\,2^n}-n\int_{1/e}^1\frac{dx}{(1-\ln x)^{n+1}}.$$
En multipliant par $e$ : $I_n=e-\dfrac1{2^n}-nI_{n+1}$, soit $I_n+nI_{n+1}=e-\dfrac1{2^n}$.

**d)** Comme $(I_n)$ est décroissante, $I_{n+1}\leq I_n$, donc $e-\dfrac1{2^n}=I_n+nI_{n+1}\leq(n+1)I_n$ : c'est l'inégalité de gauche. Pour celle de droite, la relation du c) au rang $n-1\geq1$ donne $I_{n-1}+(n-1)I_n=e-\dfrac1{2^{n-1}}$ et $I_{n-1}\geq I_n$, donc $e-\dfrac1{2^{n-1}}\geq nI_n$.

**e)** Les deux membres de l'encadrement de d) tendent vers $0$, donc $\lim I_n=0$ (théorème des gendarmes). En multipliant par $n$ : $\dfrac{n}{n+1}\left(e-\dfrac1{2^n}\right)\leq nI_n\leq e-\dfrac1{2^{n-1}}$, et les deux bornes tendent vers $e$ : $\lim_{n\to+\infty}nI_n=e$.
""", note="Les bornes 1/e et 1 de I_n sont lues sur le scan (elles redonnent la relation du 4.c).", checks=[
    "lim(log(x)/(1 - log(x)), 0, -1, '+')",
    "lim(log(x)/(1 - log(x)), oo, -1)",
    "lim(1/(x*(1 - log(x))), 0, oo, '+')",
    "lim(log(x)/(1 - log(x)), E, oo, '-')",
    "lim(log(x)/(1 - log(x)), E, -oo, '+')",
    "same(diff(log(x)/(1 - log(x)), x), 1/(x*(1 - log(x))**2))",
    "same(diff(log(x)/(1 - log(x)), x, 2), (1 + log(x))/(x**2*(1 - log(x))**3))",
    "close((log(x)/(1 - log(x))).subs(x, exp(-1)), -Rational(1, 2))",
    "close(diff(log(x)/(1 - log(x)), x).subs(x, exp(-1)), E/4)",
    "same(1 + log(x)/(1 - log(x)), 1/(1 - log(x)))",
    "close(Integral(E/(1 - log(x))**2, (x, exp(-1), 1)).evalf(20) + 2*Integral(E/(1 - log(x))**3, (x, exp(-1), 1)).evalf(20), E - Rational(1, 4))",
    "close(Integral(E/(1 - log(x)), (x, exp(-1), 1)).evalf(20) + Integral(E/(1 - log(x))**2, (x, exp(-1), 1)).evalf(20), E - Rational(1, 2))",
])

# Corrigés rédigés « copie de bac » (content/corriges_copie/, voir _copie.py).
from _copie import appliquer as _copie  # noqa: E402

_copie(CORRECTIONS)
