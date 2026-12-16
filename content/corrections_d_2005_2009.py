"""Corrections des exercices de maths série D 2005-2009.

Les énoncés sont ceux de ``enonces_d_2005_2009`` (retranscrits depuis le recueil
« ANNALE Mathématiques BAC D 2005-2014 », sigmaths.net). Les corrections sont
rédigées ici (le corrigé du recueil n'est pas recopié) et contrôlées :
  - calculs refaits par calcul formel (sympy) — voir CHECKS en fin de fichier ;
  - réponses comparées au corrigé du recueil ; quand il se trompe, la
    correction donne la vraie réponse et le signale.

Chargé par ``scripts/load_corrections.py corrections_d_2005_2009`` :
un exercice validé par l'admin n'est jamais modifié.
"""
from enonces_d_2005_2009 import ENONCES as _E

CORRECTIONS: dict[str, dict] = {}


def _add(eid: str, correction: str, note: str = "") -> None:
    CORRECTIONS[eid] = {"enonce": _E[eid]["enonce"], "correction": correction.strip() + "\n", "note": note}


# ═════════════════════════════ 2005 — session normale ═════════════════════════

_add("bac-d-2005-sn-math-ex1", r"""
**1°) a)** Sur les 30 cases : 2 portent le chiffre 2, 4 portent le chiffre 1, 6 portent le chiffre 0 et 18 sont vides. Les valeurs de $X$ sont donc $2700$, $900$, $0$ et $-n$.

| $x_i$ | $-n$ | $0$ | $900$ | $2700$ |
|---|---|---|---|---|
| $P(X = x_i)$ | $\dfrac{18}{30} = \dfrac{3}{5}$ | $\dfrac{6}{30} = \dfrac{1}{5}$ | $\dfrac{4}{30} = \dfrac{2}{15}$ | $\dfrac{2}{30} = \dfrac{1}{15}$ |

(La somme des probabilités vaut bien $1$.)

**b)** $E(X) = -\dfrac{18n}{30} + 0 + \dfrac{4 \times 900}{30} + \dfrac{2 \times 2700}{30} = \dfrac{9000 - 18n}{30}$.

$E(X) = 0 \iff 18n = 9000 \iff n = 500$. Le jeu est équitable si une case vide fait perdre **500 UM**.

**2°) a)** Le joueur gagne s'il atteint une case portant 1 ou 2 : $p = \dfrac{4 + 2}{30} = \dfrac{6}{30} = 0{,}2$.

**b)** Les 10 parties sont indépendantes et ont chacune la probabilité $0{,}2$ d'être gagnées : le nombre de parties gagnées suit la loi binomiale de paramètres $n = 10$ et $p = 0{,}2$.

$$P(A) = C_{10}^2 (0{,}2)^2 (0{,}8)^8 = 45 \times 0{,}04 \times 0{,}8^8 \approx 0{,}302.$$

$B$ est le contraire de « le joueur ne gagne aucune fois » :

$$P(B) = 1 - (0{,}8)^{10} \approx 1 - 0{,}107 = 0{,}893.$$
""")

_add("bac-d-2005-sn-math-ex2", r"""
**1) a)** $P(-1) = -1 - 1 - 2 + 4 = 0$.

**b)** $(z + 1)(z^2 + az + b) = z^3 + (a + 1)z^2 + (a + b)z + b$. Par identification : $a + 1 = -1$, $a + b = 2$, $b = 4$, d'où $a = -2$ et $b = 4$ (on vérifie $-2 + 4 = 2$).

$$P(z) = (z + 1)(z^2 - 2z + 4).$$

**c)** $z^2 - 2z + 4 = 0$ : $\Delta = 4 - 16 = -12 = (2i\sqrt{3})^2$, d'où $z = 1 \pm i\sqrt{3}$.

$$S = \{-1 ;\ 1 + i\sqrt{3} ;\ 1 - i\sqrt{3}\}.$$

**2) a)** $|z_1| = 1$ et $\arg z_1 = \pi$ ; $|z_2| = \sqrt{1 + 3} = 2$ et $\arg z_2 = \dfrac{\pi}{3}$ (car $\cos\theta = \frac{1}{2}$, $\sin\theta = \frac{\sqrt{3}}{2}$) ; $z_3 = \overline{z_2}$ donc $|z_3| = 2$ et $\arg z_3 = -\dfrac{\pi}{3}$.

**b)** $A(-1;0)$, $B(1;\sqrt{3})$, $C(1;-\sqrt{3})$ : $B$ et $C$ sont symétriques par rapport à l'axe des abscisses.

**3) a)** $\dfrac{z_3 + 1}{z_2 + 1} = \dfrac{2 - i\sqrt{3}}{2 + i\sqrt{3}}$ : le numérateur est le conjugué du dénominateur, donc ils ont le même module et $\left|\dfrac{z_3 + 1}{z_2 + 1}\right| = 1$.

**b)** $\dfrac{|z_3 - z_1|}{|z_2 - z_1|} = \dfrac{AC}{AB} = 1$ : $AB = AC = \sqrt{7}$, et $BC = |z_3 - z_2| = 2\sqrt{3} \neq \sqrt{7}$. Le triangle $ABC$ est **isocèle en $A$**.

**c)** $ABCD$ est un parallélogramme $\iff \overrightarrow{AD} = \overrightarrow{BC} \iff z_4 - z_1 = z_3 - z_2$, d'où

$$z_4 = z_1 + z_3 - z_2 = -1 + (1 - i\sqrt{3}) - (1 + i\sqrt{3}) = -1 - 2i\sqrt{3}.$$

**d)** Pour $z \neq -1$ : $\left|\dfrac{z - z_2}{z - z_1}\right| = 1 \iff |z - z_2| = |z - z_1| \iff MB = MA$.

$\Gamma$ est la **médiatrice du segment $[AB]$** : la droite perpendiculaire à $(AB)$ passant par le milieu $\left(0;\dfrac{\sqrt{3}}{2}\right)$ de $[AB]$.
""")

_add("bac-d-2005-sn-math-ex3", r"""
**Partie A**

**1)** $\lim\limits_{x \to -1^+} \ln(x + 1) = -\infty$, donc $\lim\limits_{x \to -1^+} g(x) = -\infty$ ; $\lim\limits_{x \to +\infty} g(x) = +\infty$ (somme de deux termes qui tendent vers $+\infty$).

**2)** $g'(x) = 2 + \dfrac{1}{x + 1} > 0$ sur $]-1;+\infty[$ : $g$ est strictement croissante.

| $x$ | $-1$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $g'(x)$ | ‖ | $+$ | | $+$ | |
| $g(x)$ | ‖ $-\infty$ | ↗ | $0$ | ↗ | $+\infty$ |

**3)** $g(0) = 0 + \ln 1 = 0$. Comme $g$ est strictement croissante : $g(x) < 0$ sur $]-1;0[$, $g(0) = 0$ et $g(x) > 0$ sur $]0;+\infty[$.

**4) a)** $u'(x) = \ln(x + 1) + (x + 1) \times \dfrac{1}{x + 1} = \ln(x + 1) + 1$. Donc $u'(x) + 2x - 1 = \ln(x + 1) + 2x = g(x)$.

**b)** Une primitive de $g$ est $u(x) + x^2 - x$, donc $G(x) = (x + 1)\ln(x + 1) + x^2 - x + k$. $G(0) = k = -1$ :

$$G(x) = x^2 - x - 1 + (x + 1)\ln(x + 1).$$

**Partie B**

**1) a)** Posons $X = x + 1 \to 0^+$ : $X\ln X \to 0$, donc $\lim\limits_{x \to -1^+} f(x) = 1 + 1 - 1 + 0 = 1 = f(-1)$. $f$ est continue à droite en $-1$.

**b)** $f(x) - f(-1) = x^2 - x - 2 + (x + 1)\ln(x + 1) = (x + 1)(x - 2) + (x + 1)\ln(x + 1)$, donc

$$\frac{f(x) - f(-1)}{x + 1} = x - 2 + \ln(x + 1) \xrightarrow[x \to -1^+]{} -\infty.$$

$f$ n'est pas dérivable à droite en $-1$ : la courbe $(C)$ admet au point $(-1;1)$ une demi-tangente verticale (dirigée vers le haut).

**2)** $\lim\limits_{x \to +\infty} f(x) = +\infty$ et $\dfrac{f(x)}{x} = x - 1 - \dfrac{1}{x} + \left(1 + \dfrac{1}{x}\right)\ln(x + 1) \to +\infty$ : $(C)$ admet une branche parabolique de direction l'axe des ordonnées.

**3) a)** $f'(x) = 2x - 1 + \ln(x + 1) + (x + 1) \times \dfrac{1}{x + 1} = 2x + \ln(x + 1) = g(x)$.

**b)** Le signe de $f'$ est celui de $g$ (A.3) :

| $x$ | $-1$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $1$ | ↘ | $-1$ | ↗ | $+\infty$ |

**4) a)** Sur $[-1;0]$, $f$ est continue et strictement décroissante de $1$ à $-1$ : l'équation $f(x) = 0$ y a une unique solution $\alpha$. Sur $[0;+\infty[$, $f$ est continue et strictement croissante de $-1$ à $+\infty$ : une unique solution $\beta$. Il y a donc exactement deux solutions.

**b)** $f(-1) = 1 > 0$, $f(0) = -1 < 0$ et $f(1) = 2\ln 2 - 1 \approx 0{,}39 > 0$, donc $-1 < \alpha < 0 < \beta < 1$.

$f(-0{,}5) = -0{,}25 + 0{,}5\ln 0{,}5 \approx -0{,}60 < 0$, donc $-1 < \alpha < -0{,}5$ ; $f(0{,}5) = -1{,}25 + 1{,}5\ln 1{,}5 \approx -0{,}64 < 0$, donc $0{,}5 < \beta < 1$. (On trouve $\alpha \approx -0{,}76$ et $\beta \approx 0{,}85$.)

**c)** $f(\beta) = 0$ donne $(\beta + 1)\ln(\beta + 1) = -\beta^2 + \beta + 1$, soit $\ln(\beta + 1) = \dfrac{-\beta^2 + \beta + 1}{\beta + 1}$. Alors

$$f'(\beta) = 2\beta + \frac{-\beta^2 + \beta + 1}{\beta + 1} = \frac{2\beta^2 + 2\beta - \beta^2 + \beta + 1}{\beta + 1} = \frac{\beta^2 + 3\beta + 1}{\beta + 1}.$$

**5) a)** $f(e - 1) = (e - 1)^2 - (e - 1) - 1 + e = e^2 - 2e + 1 = (e - 1)^2$ et $f'(e - 1) = 2(e - 1) + 1 = 2e - 1$.

$$(T) : y = (2e - 1)(x - e + 1) + (e - 1)^2, \quad\text{soit}\quad y = (2e - 1)x - e^2 + e.$$

**b)** Avec l'axe des ordonnées : $f(0) = -1$, point $(0;-1)$. Avec l'axe des abscisses : les points $(\alpha;0)$ et $(\beta;0)$.

**c)** Tracé : demi-tangente verticale en $(-1;1)$, minimum $(0;-1)$, passages par $(\alpha;0)$ et $(\beta;0)$, tangente $(T)$ au point $(e - 1;(e - 1)^2) \approx (1{,}72;2{,}95)$ de pente $2e - 1 \approx 4{,}44$.

**Partie C**

**1) a)** Sur $I = [\beta;+\infty[ \subset [0;+\infty[$, $h$ est continue et strictement croissante, donc bijective de $I$ sur $J = [h(\beta);\lim\limits_{+\infty} h[ = [0;+\infty[$.

**b)** $h^{-1}$ a le même sens de variation que $h$ :

| $x$ | $0$ | | $+\infty$ |
|---|---|---|---|
| $h^{-1}(x)$ | $\beta$ | ↗ | $+\infty$ |

**c)** $h(e - 1) = (e - 1)^2$ avec $e - 1 \in I$, donc $h^{-1}\big((e - 1)^2\big) = e - 1$. Comme $h'(e - 1) = 2e - 1 \neq 0$ :

$$(h^{-1})'\big((e - 1)^2\big) = \frac{1}{h'(e - 1)} = \frac{1}{2e - 1}.$$

**d)** Posons $y = h^{-1}(x)$ : quand $x \to +\infty$, $y \to +\infty$ et $\dfrac{h^{-1}(x)}{x} = \dfrac{y}{f(y)}$. D'après B.2, $\dfrac{f(y)}{y} \to +\infty$, donc $\lim\limits_{x \to +\infty} \dfrac{h^{-1}(x)}{x} = 0$ : branche parabolique de direction l'axe des abscisses.

**e)** $(C')$ est la symétrique de la partie de $(C)$ située sur $[\beta;+\infty[$ par rapport à la droite d'équation $y = x$ ; elle part de $(0;\beta)$ avec une tangente de pente $\dfrac{1}{f'(\beta)}$.

**2) a)** On pose $u = \ln(x + 1)$, $v' = x + 1$, donc $u' = \dfrac{1}{x + 1}$ et $v = \dfrac{(x + 1)^2}{2}$ :

$$\int_1^{e-1} (x + 1)\ln(x + 1)\,dx = \left[\frac{(x + 1)^2}{2}\ln(x + 1)\right]_1^{e-1} - \int_1^{e-1} \frac{x + 1}{2}\,dx = \frac{e^2}{2} - 2\ln 2 - \left[\frac{(x + 1)^2}{4}\right]_1^{e-1} = \frac{e^2}{4} + 1 - 2\ln 2.$$

**b)** Sur $[1;e - 1]$ on a $x \geq 1 > \beta$, donc $f(x) > 0$ et l'aire vaut $\displaystyle\int_1^{e-1} f(x)\,dx$.

$$\int_1^{e-1} (x^2 - x - 1)\,dx = \left[\frac{x^3}{3} - \frac{x^2}{2} - x\right]_1^{e-1} = \frac{(e - 1)^3}{3} - \frac{(e - 1)^2}{2} - (e - 1) + \frac{7}{6}.$$

En ajoutant le résultat du a) et en développant :

$$\mathcal{A} = \frac{e^3}{3} - \frac{5e^2}{4} + e + \frac{7}{3} - 2\ln 2 \approx 1{,}12 \text{ unité d'aire}.$$

L'unité graphique n'est pas indiquée dans le recueil : si l'unité est $u$ cm, l'aire vaut $\mathcal{A} \times u^2$ cm² (avec 1 cm, environ $1{,}12$ cm²).
""")


# ═════════════════════════════ 2005 — session complémentaire ══════════════════

_add("bac-d-2005-sc-math-ex1", r"""
**1.** $Z_1 = \dfrac{(-1 + 5i)(3 + 2i)}{(3 - 2i)(3 + 2i)} = \dfrac{-3 - 2i + 15i - 10}{13} = \dfrac{-13 + 13i}{13} = -1 + i$.

$Z_2 = \dfrac{4i\sqrt{3}(\sqrt{3} - i)}{(\sqrt{3} + i)(\sqrt{3} - i)} = \dfrac{12i + 4\sqrt{3}}{4} = \sqrt{3} + 3i$.

**2.** $|Z_1| = \sqrt{2}$, $\cos\theta_1 = -\dfrac{\sqrt{2}}{2}$, $\sin\theta_1 = \dfrac{\sqrt{2}}{2}$ : $Z_1 = \sqrt{2}\left(\cos\dfrac{3\pi}{4} + i\sin\dfrac{3\pi}{4}\right)$.

$|Z_2| = \sqrt{3 + 9} = 2\sqrt{3}$, $\cos\theta_2 = \dfrac{\sqrt{3}}{2\sqrt{3}} = \dfrac{1}{2}$, $\sin\theta_2 = \dfrac{3}{2\sqrt{3}} = \dfrac{\sqrt{3}}{2}$ : $Z_2 = 2\sqrt{3}\left(\cos\dfrac{\pi}{3} + i\sin\dfrac{\pi}{3}\right)$.

**3. a)** $Z_3 = \dfrac{-1 + i}{\sqrt{3} + 3i} = \dfrac{(-1 + i)(\sqrt{3} - 3i)}{3 + 9} = \dfrac{-\sqrt{3} + 3i + i\sqrt{3} + 3}{12}$, soit

$$Z_3 = \frac{3 - \sqrt{3}}{12} + i\,\frac{3 + \sqrt{3}}{12}.$$

**b)** $|Z_3| = \dfrac{\sqrt{2}}{2\sqrt{3}} = \dfrac{\sqrt{6}}{6}$ et $\arg Z_3 = \dfrac{3\pi}{4} - \dfrac{\pi}{3} = \dfrac{5\pi}{12}$ :

$$Z_3 = \frac{\sqrt{6}}{6}\left(\cos\frac{5\pi}{12} + i\sin\frac{5\pi}{12}\right).$$

**c)** En identifiant les parties réelles et imaginaires des deux écritures :

$\cos\dfrac{5\pi}{12} = \dfrac{3 - \sqrt{3}}{12} \times \dfrac{6}{\sqrt{6}} = \dfrac{3 - \sqrt{3}}{2\sqrt{6}} = \dfrac{\sqrt{6} - \sqrt{2}}{4}$ et $\sin\dfrac{5\pi}{12} = \dfrac{3 + \sqrt{3}}{2\sqrt{6}} = \dfrac{\sqrt{6} + \sqrt{2}}{4}$.
""")

_add("bac-d-2005-sc-math-ex2", r"""
**1.** $f(x) = \ln\left(1 + \dfrac{1}{x}\right)$. Quand $x \to +\infty$, $1 + \dfrac{1}{x} \to 1$, donc $\lim\limits_{x \to +\infty} f(x) = 0$ : la droite $y = 0$ est asymptote horizontale. Quand $x \to 0^+$, $1 + \dfrac{1}{x} \to +\infty$, donc $\lim\limits_{x \to 0^+} f(x) = +\infty$ : la droite $x = 0$ est asymptote verticale.

**2.** $f(x) = \ln(x + 1) - \ln x$, donc $f'(x) = \dfrac{1}{x + 1} - \dfrac{1}{x} = \dfrac{-1}{x(x + 1)} < 0$ sur $]0;+\infty[$ : $f$ est strictement décroissante.

| $x$ | $0$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | ‖ | $-$ | |
| $f(x)$ | ‖ $+\infty$ | ↘ | $0$ |

**3.** Tracé : courbe décroissante, au-dessus de l'axe des abscisses, asymptotes $x = 0$ et $y = 0$ ; par exemple $f(1) = \ln 2 \approx 0{,}69$, $f(0{,}5) = \ln 3 \approx 1{,}10$, $f(2) = \ln 1{,}5 \approx 0{,}41$.

**4. a)** $u_1 = f(1) = \ln 2$ et $u_2 = f(2) = \ln\dfrac{3}{2}$. On les lit sur l'axe des ordonnées, aux points de $(C)$ d'abscisses 1 et 2.

**b)** $f$ est décroissante et $n < n + 1$, donc $u_{n+1} = f(n + 1) \leq f(n) = u_n$ : la suite est décroissante. $\dfrac{n + 1}{n} > 1$, donc $u_n > 0$. Enfin $\lim u_n = \lim\limits_{x \to +\infty} f(x) = 0$.

**c)** $u_k = \ln(k + 1) - \ln k$, donc la somme se télescope :

$$s_n = (\ln 2 - \ln 1) + (\ln 3 - \ln 2) + \cdots + (\ln(n + 1) - \ln n) = \ln(n + 1),$$

et $\lim s_n = +\infty$.
""")

_add("bac-d-2005-sc-math-ex3", r"""
**Partie A**

**1. a)** $u(x) = 0 \iff x^2 + 3x + 2 = 0$ : $\Delta = 9 - 8 = 1$, d'où $x = -1$ ou $x = -2$.

**b)** $u(x) = (x + 1)(x + 2)$ : $u(x) > 0$ sur $]-\infty;-2[ \cup ]-1;+\infty[$ et $u(x) < 0$ sur $]-2;-1[$.

**2. a)** $\lim\limits_{x \to +\infty} f(x) = +\infty$ et $\dfrac{f(x)}{x} = \left(x + 1 + \dfrac{1}{x}\right)e^{x-1} - \dfrac{1}{x} \to +\infty$ : branche parabolique de direction l'axe des ordonnées.

**b)** $f(x) = \dfrac{1}{e}\left(x^2e^x + xe^x + e^x\right) - 1$ ; quand $x \to -\infty$, $x^2e^x$, $xe^x$ et $e^x$ tendent vers $0$, donc $\lim\limits_{x \to -\infty} f(x) = -1$ : la droite $y = -1$ est asymptote en $-\infty$.

$f(x) + 1 = (x^2 + x + 1)e^{x-1} > 0$ car $x^2 + x + 1$ a un discriminant $-3 < 0$ et $e^{x-1} > 0$ : $(C)$ est toujours au-dessus de cette asymptote.

**3. a)** $f'(x) = (2x + 1)e^{x-1} + (x^2 + x + 1)e^{x-1} = (x^2 + 3x + 2)e^{x-1} = u(x)e^{x-1}$.

**b)** $f(-1) = e^{-2} - 1 \approx -0{,}86$ et $f(-2) = 3e^{-3} - 1 \approx -0{,}85$.

**c)** Le signe de $f'$ est celui de $u$ :

| $x$ | $-\infty$ | | $-2$ | | $-1$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | $0$ | $+$ | |
| $f(x)$ | $-1$ | ↗ | $3e^{-3} - 1$ | ↘ | $e^{-2} - 1$ | ↗ | $+\infty$ |

**4. a)** Sur $I = [-1;+\infty[$, $g$ est continue et strictement croissante : c'est une bijection de $I$ sur $J = [e^{-2} - 1;+\infty[$.

**b)** $0 \in J$, donc $g(x) = 0$ a une unique solution $\alpha$ dans $I$. $g(0) = e^{-1} - 1 < 0$ et $g(1) = 3 - 1 = 2 > 0$, donc $0 < \alpha < 1$. Puis $g(0{,}4) = 1{,}56\,e^{-0{,}6} - 1 \approx -0{,}14 < 0$ et $g(0{,}5) = 1{,}75\,e^{-0{,}5} - 1 \approx 0{,}06 > 0$ : $0{,}4 < \alpha < 0{,}5$.

**c)** $g^{-1}$ est strictement croissante de $J$ sur $I$ :

| $x$ | $e^{-2} - 1$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $g^{-1}(x)$ | $-1$ | ↗ | $\alpha$ | ↗ | $+\infty$ |

**5.** Sur $]-\infty;-1]$, $f(x) \leq f(-2) = 3e^{-3} - 1 < 0$. Sur $[-1;+\infty[$, $f$ croît et s'annule en $\alpha$. Donc $f(x) < 0$ sur $]-\infty;\alpha[$, $f(\alpha) = 0$ et $f(x) > 0$ sur $]\alpha;+\infty[$ : $\alpha$ est la seule solution de $f(x) = 0$ dans $\mathbb{R}$.

**6. a)** $f(0) = e^{-1} - 1$ : $A(0;e^{-1} - 1)$.

**b)** $f'(0) = 2e^{-1}$, d'où $(T) : y = \dfrac{2}{e}x + \dfrac{1}{e} - 1$.

**c)** $g(0) = e^{-1} - 1$ et $g'(0) = \dfrac{2}{e} \neq 0$, donc $(g^{-1})'(e^{-1} - 1) = \dfrac{1}{g'(0)} = \dfrac{e}{2}$.

**7.** Tracé : asymptote $y = -1$ en $-\infty$ (courbe au-dessus), maximum local $(-2;-0{,}85)$, minimum local $(-1;-0{,}86)$, passage par $A(0;-0{,}63)$ avec la tangente $(T)$, puis par $(\alpha;0)$ avec $\alpha \approx 0{,}47$, et $f(1) = 2$.

**Partie B**

**1.** $F'(x) = (2ax + b)e^{x-1} + (ax^2 + bx + c)e^{x-1} - 1 = \big(ax^2 + (2a + b)x + b + c\big)e^{x-1} - 1$.

$F' = f$ pour tout $x$ $\iff a = 1$, $2a + b = 1$, $b + c = 1$ $\iff a = 1$, $b = -1$, $c = 2$ :

$$F(x) = (x^2 - x + 2)e^{x-1} - x.$$

**2.** $f(\alpha) = 0$ donne $e^{\alpha - 1} = \dfrac{1}{\alpha^2 + \alpha + 1}$, donc

$$F(\alpha) = \frac{\alpha^2 - \alpha + 2}{\alpha^2 + \alpha + 1} - \alpha = \frac{\alpha^2 - \alpha + 2 - \alpha^3 - \alpha^2 - \alpha}{\alpha^2 + \alpha + 1} = \frac{-\alpha^3 - 2\alpha + 2}{\alpha^2 + \alpha + 1}.$$

**3.** Sur $[\alpha;1]$, $f(x) \geq 0$, donc l'aire vaut, en unités d'aire :

$$\int_\alpha^1 f(x)\,dx = F(1) - F(\alpha) = 1 - \frac{-\alpha^3 - 2\alpha + 2}{\alpha^2 + \alpha + 1} = \frac{\alpha^3 + \alpha^2 + 3\alpha - 1}{\alpha^2 + \alpha + 1}.$$

L'unité d'aire vaut $2 \times 2 = 4$ cm², d'où $\mathcal{A} = \dfrac{4(\alpha^3 + \alpha^2 + 3\alpha - 1)}{\alpha^2 + \alpha + 1}$ cm² $\approx 1{,}76$ cm².
""")


# ═════════════════════════════ 2006 — session normale ═════════════════════════

_add("bac-d-2006-sn-math-ex1", r"""
**1°)**

| $Z$ | $1+i$ | $2$ | $1-i$ | $i\sqrt{2}$ | $1+i\sqrt{3}$ | $1-i\sqrt{3}$ | $\sqrt{2}$ | $-\sqrt{2}$ | $\sqrt{3}+i$ | $2i$ | $-3$ | $-1+i$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $\lvert Z\rvert$ | $\sqrt{2}$ | $2$ | $\sqrt{2}$ | $\sqrt{2}$ | $2$ | $2$ | $\sqrt{2}$ | $\sqrt{2}$ | $2$ | $2$ | $3$ | $\sqrt{2}$ |
| $\arg Z$ | $\frac{\pi}{4}$ | $0$ | $-\frac{\pi}{4}$ | $\frac{\pi}{2}$ | $\frac{\pi}{3}$ | $-\frac{\pi}{3}$ | $0$ | $\pi$ | $\frac{\pi}{6}$ | $\frac{\pi}{2}$ | $\pi$ | $\frac{3\pi}{4}$ |

**2°)** Il y a 12 cartons équiprobables.

**a)** Les réels sont $2$, $\sqrt{2}$, $-\sqrt{2}$ et $-3$ : $p = \dfrac{4}{12} = \dfrac{1}{3}$.

**b)** Module $\sqrt{2}$ : $1+i$, $1-i$, $i\sqrt{2}$, $\sqrt{2}$, $-\sqrt{2}$ et $-1+i$ : $p = \dfrac{6}{12} = \dfrac{1}{2}$.

**c)** Argument entre $0$ et $\dfrac{\pi}{2}$ : $1+i$, $2$, $i\sqrt{2}$, $1+i\sqrt{3}$, $\sqrt{2}$, $\sqrt{3}+i$ et $2i$ : $p = \dfrac{7}{12}$.

**3°) a)** Un seul carton ($-3$) a pour module 3 et cinq cartons ($2$, $1+i\sqrt{3}$, $1-i\sqrt{3}$, $\sqrt{3}+i$, $2i$) ont pour module 2. Les tirages sont indépendants (remise) :

- $X = 10000$ : module 3 au premier tirage, $p = \dfrac{1}{12} = \dfrac{12}{144}$ ;
- $X = 8000$ : pas de module 3, puis module 3, $p = \dfrac{11}{12} \times \dfrac{1}{12} = \dfrac{11}{144}$ ;
- $X = 5000$ : pas de module 3, puis module 2, $p = \dfrac{11}{12} \times \dfrac{5}{12} = \dfrac{55}{144}$ ;
- $X = 0$ : pas de module 3, puis un module $\sqrt{2}$, $p = \dfrac{11}{12} \times \dfrac{6}{12} = \dfrac{66}{144}$.

| $x_i$ | $0$ | $5000$ | $8000$ | $10000$ |
|---|---|---|---|---|
| $P(X = x_i)$ | $\dfrac{66}{144}$ | $\dfrac{55}{144}$ | $\dfrac{11}{144}$ | $\dfrac{12}{144}$ |

**b)** $E(X) = \dfrac{5000 \times 55 + 8000 \times 11 + 10000 \times 12}{144} = \dfrac{483000}{144} \approx 3354{,}17$ UM.
""")

_add("bac-d-2006-sn-math-ex2", r"""
**1)** $U_1 = 1 - \ln 1 = 1$ ; $U_2 = \dfrac{3}{2} - \ln 2 \approx 0{,}807$ ; $U_3 = \dfrac{11}{6} - \ln 3 \approx 0{,}735$ ; $U_4 = \dfrac{25}{12} - \ln 4 \approx 0{,}697$.

**2) a)** $S_{n+1} = S_n + \dfrac{1}{n + 1}$, donc

$$U_{n+1} - U_n = \frac{1}{n + 1} - \ln(n + 1) + \ln n = \frac{1}{n + 1} + \ln\frac{n}{n + 1} = \frac{1}{n + 1} + \ln\left(1 - \frac{1}{n + 1}\right).$$

**b)** Avec $x = -\dfrac{1}{n + 1}$, on a bien $x > -1$, et $[1]$ donne $-\dfrac{1}{n + 1} - \ln\left(1 - \dfrac{1}{n + 1}\right) \geq 0$, c'est-à-dire $U_{n+1} - U_n \leq 0$. La suite $(U_n)$ est décroissante.

**3) a)** $V_{n+1} - V_n = (U_{n+1} - U_n) - \dfrac{1}{n + 1} + \dfrac{1}{n} = \ln\dfrac{n}{n + 1} + \dfrac{1}{n} = \dfrac{1}{n} - \ln\left(1 + \dfrac{1}{n}\right)$.

**b)** Avec $x = \dfrac{1}{n} > -1$, $[1]$ donne $\dfrac{1}{n} - \ln\left(1 + \dfrac{1}{n}\right) \geq 0$ : la suite $(V_n)$ est **croissante**. (Le recueil imprime « décroissante », ce qui est faux.)

**4) a)** $V_n - U_n = -\dfrac{1}{n} < 0$, donc $V_n < U_n$. Alors $U_n > V_n \geq V_1 = 0$ ($(V_n)$ croissante) : $(U_n)$ est minorée par $0$. Et $V_n < U_n \leq U_1 = 1$ ($(U_n)$ décroissante) : $(V_n)$ est majorée par $1$.

**b)** $(U_n)$ est décroissante et minorée, donc convergente ; $(V_n)$ est croissante et majorée, donc convergente. Comme $\lim (U_n - V_n) = \lim \dfrac{1}{n} = 0$, elles ont la même limite $\ell$.

**5)** Pour tout $n$, $V_n \leq \ell \leq U_n$ et l'amplitude de cet encadrement est $U_n - V_n = \dfrac{1}{n}$. $\dfrac{1}{n} \leq 10^{-3} \iff n \geq 1000$ : le plus petit entier est $n = 1000$.
""")


# ═════════════════════════════ 2006 — session complémentaire ══════════════════

_add("bac-d-2006-sc-math-ex1", r"""
**1°)** $a = -1 + i = \sqrt{2}\left(\cos\dfrac{3\pi}{4} + i\sin\dfrac{3\pi}{4}\right)$ ; $b = 2 = 2(\cos 0 + i\sin 0)$ ; $c = 3 + 3i = 3\sqrt{2}\left(\cos\dfrac{\pi}{4} + i\sin\dfrac{\pi}{4}\right)$.

**2°) a)** $A(-1;1)$, $B(2;0)$, $C(3;3)$.

**b)** $\dfrac{a - b}{c - b} = \dfrac{-3 + i}{1 + 3i} = \dfrac{(-3 + i)(1 - 3i)}{10} = \dfrac{-3 + 9i + i + 3}{10} = i$.

Donc $BA = BC$ (module 1) et $\left(\overrightarrow{BC},\overrightarrow{BA}\right) = \dfrac{\pi}{2}$ : le triangle $ABC$ est rectangle et isocèle en $B$.

**3°) a)** $a' = 2i(-1 + i) + 1 - 2i = -1 - 4i$ ; $b' = 4i + 1 - 2i = 1 + 2i$ ; $c' = 2i(3 + 3i) + 1 - 2i = -5 + 4i$.

**b)** $w = \dfrac{c' - b'}{c - b} = \dfrac{-6 + 2i}{1 + 3i} = \dfrac{(-6 + 2i)(1 - 3i)}{10} = \dfrac{20i}{10} = 2i$, soit $w = 2\left(\cos\dfrac{\pi}{2} + i\sin\dfrac{\pi}{2}\right)$.

(On pouvait aussi remarquer que $c' - b' = 2i(c - b)$ directement.)

**c)** $\dfrac{B'C'}{BC} = |w| = 2$ et $\left(\overrightarrow{BC},\overrightarrow{B'C'}\right) = \arg w = \dfrac{\pi}{2}$ (à $2\pi$ près).

**d)** L'angle entre les vecteurs $\overrightarrow{BC}$ et $\overrightarrow{B'C'}$ est droit : les droites $(BC)$ et $(B'C')$ sont perpendiculaires.
""")

_add("bac-d-2006-sc-math-ex2", r"""
L'urne contient 10 boules ; un tirage de deux boules est une combinaison : $C_{10}^2 = 45$ tirages équiprobables.

**1°) a)** $P(BB) = \dfrac{C_3^2}{45} = \dfrac{3}{45} = \dfrac{1}{15}$.

**b)** $P(VV) = \dfrac{C_2^2}{45} = \dfrac{1}{45}$.

**c)** $P(RR) = \dfrac{C_5^2}{45} = \dfrac{10}{45} = \dfrac{2}{9}$.

**2°)** C'est l'événement contraire de « deux boules de même couleur » : $P = 1 - \dfrac{3 + 1 + 10}{45} = \dfrac{31}{45}$.

**3°) a)**

| $x_i$ | $p$ | $12$ | $25$ | $100$ |
|---|---|---|---|---|
| $P(X = x_i)$ | $\dfrac{31}{45}$ | $\dfrac{10}{45}$ | $\dfrac{3}{45}$ | $\dfrac{1}{45}$ |

(Si $p$ est égal à l'une des autres valeurs, on regroupe les probabilités correspondantes.)

**b)** $E(X) = \dfrac{31p + 120 + 75 + 100}{45} = \dfrac{31p + 295}{45}$.

**c)** $E(X) = 10 \iff 31p + 295 = 450 \iff p = 5$.
""")

_add("bac-d-2006-sc-math-ex3", r"""
**Partie A**

**1) a)** $\lim\limits_{x \to 0^+} x\ln x = 0$, donc $\lim\limits_{x \to 0^+} f(x) = 1 = f(0)$ : $f$ est continue à droite en $0$.

$\dfrac{f(x) - f(0)}{x} = -\ln x \xrightarrow[x \to 0^+]{} +\infty$ : $f$ n'est pas dérivable à droite en $0$ ; $(C_1)$ admet au point $(0;1)$ une demi-tangente verticale.

**b)** Sur $]0;+\infty[$, $f'(x) = -\ln x - 1$. $f'(x) > 0 \iff \ln x < -1 \iff x < \dfrac{1}{e}$. De plus $f\left(\dfrac{1}{e}\right) = 1 + \dfrac{1}{e}$ et $\lim\limits_{x \to +\infty} f(x) = -\infty$.

| $x$ | $0$ | | $\frac{1}{e}$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | |
| $f(x)$ | $1$ | ↗ | $1 + \frac{1}{e}$ | ↘ | $-\infty$ |

**c)** Tracé : départ en $(0;1)$ avec une demi-tangente verticale, maximum $\left(\frac{1}{e};1 + \frac{1}{e}\right) \approx (0{,}37;1{,}37)$, $f(1) = 1$, $f(e) = 1 - e \approx -1{,}72$.

**2) a)** $g'(x) = -\dfrac{1}{x} + e^{1-x} = \dfrac{xe^{1-x} - 1}{x}$. Posons $\varphi(x) = xe^{1-x}$ : $\varphi'(x) = (1 - x)e^{1-x}$, donc $\varphi$ a pour maximum $\varphi(1) = 1$. Ainsi $xe^{1-x} - 1 \leq 0$ et $g'(x) \leq 0$ (nul seulement en $1$) : $g$ est strictement décroissante sur $]0;+\infty[$.

$\lim\limits_{x \to 0^+} g(x) = +\infty$ (car $-\ln x \to +\infty$ et $e^{1-x} \to e$) et $\lim\limits_{x \to +\infty} g(x) = -\infty$.

| $x$ | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $g'(x)$ | | $-$ | $0$ | $-$ | |
| $g(x)$ | $+\infty$ | ↘ | $0$ | ↘ | $-\infty$ |

**b)** $g(1) = 1 - 0 - 1 = 0$. Comme $g$ est strictement décroissante : $g(x) > 0$ sur $]0;1[$ et $g(x) < 0$ sur $]1;+\infty[$.

**Partie B**

**1) a)** $\lim\limits_{x \to 0^+} h(x) = 1 - 0 - e = 1 - e = h(0)$ : $h$ est continue à droite en $0$.

**b)** $\dfrac{h(x) - h(0)}{x} = -\ln x + e \times \dfrac{1 - e^{-x}}{x}$. Or $\dfrac{1 - e^{-x}}{x} \to 1$ et $-\ln x \to +\infty$, donc le quotient tend vers $+\infty$ : $h$ n'est pas dérivable à droite en $0$.

**c)** $(C_2)$ part du point $(0;1 - e)$ avec une demi-tangente verticale.

**2)** $-x\ln x \to -\infty$ et $e^{1-x} \to 0$ quand $x \to +\infty$, donc $\lim\limits_{x \to +\infty} h(x) = -\infty$.

**3) a)** $h'(x) = -\ln x - 1 + e^{1-x} = -\big(1 + \ln x - e^{1-x}\big)$.

**b)** Posons $k(x) = 1 + \ln x - e^{1-x}$ : $k'(x) = \dfrac{1}{x} + e^{1-x} > 0$, donc $k$ est strictement croissante, et $k(1) = 0$. Ainsi $h'(x) = -k(x) > 0$ sur $]0;1[$ et $h'(x) < 0$ sur $]1;+\infty[$. (Avec la fonction $g$ telle qu'elle est imprimée, le renvoi à A.2 b ne s'applique pas directement : on étudie $k$ de la même façon.) $h(1) = 1 - 0 - 1 = 0$.

| $x$ | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $h'(x)$ | | $+$ | $0$ | $-$ | |
| $h(x)$ | $1 - e$ | ↗ | $0$ | ↘ | $-\infty$ |

**4) a)** Pour $x > 0$ : $f(x) - h(x) = e^{1-x} > 0$, et en $0$ : $f(0) - h(0) = 1 - (1 - e) = e > 0$. Donc $f(x) - h(x) > 0$ sur $\mathbb{R}_+$.

**b)** $(C_1)$ est strictement au-dessus de $(C_2)$.

**c)** $\lim\limits_{x \to +\infty} \big(f(x) - h(x)\big) = \lim\limits_{x \to +\infty} e^{1-x} = 0$ : les courbes $(C_1)$ et $(C_2)$ sont asymptotes l'une à l'autre en $+\infty$.

**d)** Tracé : $(C_2)$ part de $(0;1 - e) \approx (0;-1{,}72)$ verticalement, monte jusqu'à $(1;0)$ où elle touche l'axe des abscisses (maximum), puis redescend en se rapprochant de $(C_1)$.

**Partie C**

**1)** $f - h > 0$, donc $U_n$ est l'aire (en unités d'aire) du domaine compris entre $(C_1)$, $(C_2)$ et les droites $x = n$ et $x = n + 1$.

**2) a)** $U_n = \displaystyle\int_n^{n+1} e^{1-x}\,dx = \left[-e^{1-x}\right]_n^{n+1} = e^{1-n} - e^{-n} = (e - 1)e^{-n}$.

**b)** $\dfrac{U_{n+1}}{U_n} = \dfrac{e^{-n-1}}{e^{-n}} = \dfrac{1}{e}$ : $(U_n)$ est géométrique de raison $q = \dfrac{1}{e}$ et de premier terme $U_0 = e - 1$. Comme $0 < q < 1$, elle converge vers $0$.

**3) a)** $S_n = U_0 \times \dfrac{1 - q^{n+1}}{1 - q} = (e - 1) \times \dfrac{1 - e^{-(n+1)}}{1 - \frac{1}{e}} = e\left(1 - e^{-(n+1)}\right)$.

**b)** $e^{-(n+1)} \to 0$, donc $\lim S_n = e$. (C'est l'aire totale comprise entre les deux courbes sur $[0;+\infty[$.)
""")


# ═════════════════════════════ 2007 — session normale ═════════════════════════

_add("bac-d-2007-sn-math-ex1", r"""
**1) a)** $\lim\limits_{x \to -\infty} xe^x = 0$ (limite de référence) ; $\lim\limits_{x \to +\infty} xe^x = +\infty$ ; $\dfrac{g(x)}{x} = e^x \to +\infty$.

Donc $y = 0$ est asymptote à $(C)$ en $-\infty$, et $(C)$ admet en $+\infty$ une branche parabolique de direction l'axe des ordonnées.

**b)** $g'(x) = e^x + xe^x = (x + 1)e^x$, du signe de $x + 1$. $g(-1) = -\dfrac{1}{e}$.

| $x$ | $-\infty$ | | $-1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $g'(x)$ | | $-$ | $0$ | $+$ | |
| $g(x)$ | $0$ | ↘ | $-\frac{1}{e}$ | ↗ | $+\infty$ |

**c)** Tracé : courbe sous l'axe des abscisses pour $x < 0$, minimum $\left(-1;-\frac{1}{e}\right) \approx (-1;-0{,}37)$, passage par l'origine (tangente $y = x$), puis croissance rapide ($g(1) = e \approx 2{,}72$).

**2) a)** $g'(x) - e^x = (x + 1)e^x - e^x = xe^x = g(x)$. Une primitive de $g$ est donc $G(x) = g(x) - e^x = (x - 1)e^x$.

**b)** Pour $\alpha < 0$, sur $[\alpha;0]$ on a $g(x) \leq 0$, donc

$$A(\alpha) = -\int_\alpha^0 g(x)\,dx = -\big(G(0) - G(\alpha)\big) = -\big(-1 - (\alpha - 1)e^\alpha\big) = 1 + (\alpha - 1)e^\alpha \text{ (u.a.)}.$$

L'unité vaut 1 cm, donc l'unité d'aire vaut 1 cm².

**c)** $(\alpha - 1)e^\alpha = \alpha e^\alpha - e^\alpha \to 0 - 0 = 0$ quand $\alpha \to -\infty$, donc $\lim\limits_{\alpha \to -\infty} A(\alpha) = 1$.
""")

_add("bac-d-2007-sn-math-ex2", r"""
**1) a)** $\dfrac{a}{x - 1} + \dfrac{b}{x} + \dfrac{c}{x + 1} = \dfrac{ax(x + 1) + b(x^2 - 1) + cx(x - 1)}{x(x^2 - 1)} = \dfrac{(a + b + c)x^2 + (a - c)x - b}{x(x^2 - 1)}$.

Par identification : $a + b + c = 0$, $a - c = 0$, $-b = 2$, d'où $b = -2$, $a = c = 1$ :

$$f(x) = \frac{1}{x - 1} - \frac{2}{x} + \frac{1}{x + 1}.$$

**b)** Sur $]1;+\infty[$ : $F(x) = \ln(x - 1) - 2\ln x + \ln(x + 1) = \ln\dfrac{x^2 - 1}{x^2}$.

**c)** $I = F(3) - F(2) = \ln\dfrac{8}{9} - \ln\dfrac{3}{4} = \ln\left(\dfrac{8}{9} \times \dfrac{4}{3}\right) = \ln\dfrac{32}{27}$.

**2) a)** $U_n = f(n) = \dfrac{1}{n - 1} - \dfrac{2}{n} + \dfrac{1}{n + 1} = \dfrac{1}{n - 1} - \dfrac{1}{n} + \dfrac{1}{n + 1} - \dfrac{1}{n}$.

Or $\dfrac{1}{n - 1} - \dfrac{1}{n} = \dfrac{1}{(n - 1)n}$ et $\dfrac{1}{n + 1} - \dfrac{1}{n} = -\dfrac{1}{n(n + 1)}$, donc $U_n = \dfrac{1}{(n - 1)n} - \dfrac{1}{n(n + 1)}$.

**b)** En posant $w_n = \dfrac{1}{n(n + 1)}$, on a $U_n = w_{n-1} - w_n$ et la somme se télescope :

$$s_n = (w_1 - w_2) + (w_2 - w_3) + \cdots + (w_{n-1} - w_n) = w_1 - w_n = \frac{1}{2} - \frac{1}{n(n + 1)}.$$

Donc $\lim s_n = \dfrac{1}{2}$.

**c)** $\dfrac{2}{(n - 1)n(n + 1)} = U_n$ : la somme proposée est $U_2 + U_3 + \cdots + U_{2007} = s_{2007}$, soit

$$\frac{1}{2} - \frac{1}{2007 \times 2008} = \frac{1}{2} - \frac{1}{4030056} = \frac{2015027}{4030056}.$$
""")

_add("bac-d-2007-sn-math-ex3", r"""
**1) a)** $z_1 = \dfrac{(10 + 4i)(3 - 7i)}{9 + 49} = \dfrac{30 - 70i + 12i + 28}{58} = \dfrac{58 - 58i}{58} = 1 - i$ ;

$z_2 = 1 - i^2 = 2$ ;

$z_3 = \dfrac{(7 + 3i)(5 + 2i)}{25 + 4} = \dfrac{35 + 14i + 15i - 6}{29} = 1 + i$.

**b)** $z_1 = \sqrt{2}\left(\cos\left(-\dfrac{\pi}{4}\right) + i\sin\left(-\dfrac{\pi}{4}\right)\right)$ ; $z_2 = 2(\cos 0 + i\sin 0)$ ; $z_3 = \sqrt{2}\left(\cos\dfrac{\pi}{4} + i\sin\dfrac{\pi}{4}\right)$.

**2) a)** $A(1;-1)$, $B(2;0)$, $C(1;1)$ : ce sont les images de $z_1$, $z_2$ et $z_3$.

**b)** $\dfrac{z_C - z_B}{z_A - z_B} = \dfrac{-1 + i}{-1 - i} = \dfrac{(-1 + i)(-1 + i)}{2} = \dfrac{-2i}{2} = -i$.

Donc $BC = BA$ et $\left(\overrightarrow{BA},\overrightarrow{BC}\right) = -\dfrac{\pi}{2}$ : $ABC$ est rectangle et isocèle en $B$.

De plus $z_A + z_C = 2 = z_O + z_B$ : les diagonales $[AC]$ et $[OB]$ ont le même milieu $(1;0)$, et $OA = AB = BC = CO = \sqrt{2}$ avec un angle droit en $B$. $OABC$ est un **carré**.

**c)** Pour $z \neq 2$ : $\left|\dfrac{z}{z - 2}\right| = 1 \iff |z| = |z - 2| \iff OM = BM$. $\Delta$ est la médiatrice de $[OB]$, c'est-à-dire la droite d'équation $x = 1$ (elle passe par $A$ et $C$).

**3) a)** $z' = z \iff -2 = z(z - 2) \iff z^2 - 2z + 2 = 0$ : $\Delta = 4 - 8 = -4 = (2i)^2$, d'où $z = 1 + i$ ou $z = 1 - i$. Les points invariants sont $C$ et $A$.

**b)** $z' - 1 = \dfrac{-2 - (z - 2)}{z - 2} = \dfrac{-z}{z - 2}$, donc $|z' - 1| = \dfrac{|z|}{|z - 2|}$.

$I$ a pour affixe $1$, donc $IM' = |z' - 1|$, $OM = |z|$ et $BM = |z - 2|$ : $IM' = \dfrac{OM}{BM}$.

**c)** Si $M \in \Delta$, alors $OM = BM$, donc $IM' = 1$ : $M'$ décrit le cercle $\Gamma$ de centre $I(1;0)$ et de rayon $1$. (Le point $O$ de ce cercle n'est pas atteint, car $z' \neq 0$.)
""")

_add("bac-d-2007-sn-math-ex4", r"""
**1) a)** Quand $x \to 0^+$ : $x^2 - x - 1 \to -1$ et $(x - 2)\ln x \to (-2)(-\infty) = +\infty$. Donc $\lim\limits_{x \to 0^+} f(x) = +\infty$ : la droite $x = 0$ est asymptote verticale.

**b)** $\lim\limits_{x \to +\infty} f(x) = +\infty$ et $\dfrac{f(x)}{x} = x - 1 - \dfrac{1}{x} + \left(1 - \dfrac{2}{x}\right)\ln x \to +\infty$ : branche parabolique de direction l'axe des ordonnées.

**2) a)** $f'(x) = 2x - 1 + \ln x + \dfrac{x - 2}{x} = 2x - 1 + \ln x + 1 - \dfrac{2}{x} = 2x + \ln x - \dfrac{2}{x}$.

**b)** $f''(x) = 2 + \dfrac{1}{x} + \dfrac{2}{x^2} > 0$ sur $]0;+\infty[$ : $f'$ est strictement croissante.

**c)** $f'(1) = 2 + 0 - 2 = 0$. Comme $f'$ est strictement croissante : $f'(x) < 0$ sur $]0;1[$ et $f'(x) > 0$ sur $]1;+\infty[$.

**3)** $f(1) = 1 - 1 - 1 + 0 = -1$.

| $x$ | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $+\infty$ | ↘ | $-1$ | ↗ | $+\infty$ |

**4) a)** Sur $]0;1]$, $f$ est continue et strictement décroissante de $+\infty$ à $-1$ : une unique solution $\alpha$. Sur $[1;+\infty[$, $f$ est continue et strictement croissante de $-1$ à $+\infty$ : une unique solution $\beta$. Donc exactement deux solutions, avec $\alpha < 1 < \beta$.

**b)** $f(0{,}4) \approx 0{,}23 > 0$ et $f(0{,}5) \approx -0{,}21 < 0$, donc $0{,}4 < \alpha < 0{,}5$ ; $f(1{,}6) \approx -0{,}23 < 0$ et $f(1{,}7) \approx 0{,}03 > 0$, donc $1{,}6 < \beta < 1{,}7$.

**c)** $\alpha$ et $\beta$ sont les abscisses des points d'intersection de $\Gamma$ avec l'axe des abscisses.

**5)** Tracé : asymptote verticale $x = 0$, passage par $(\alpha;0)$, minimum $(1;-1)$ avec tangente horizontale, passage par $(\beta;0)$, puis branche parabolique vers le haut.

**6) a)** On pose $u = \ln t$ et $v' = t - 2$, donc $u' = \dfrac{1}{t}$ et $v = \dfrac{t^2}{2} - 2t$ :

$$H(x) = \left[\left(\frac{t^2}{2} - 2t\right)\ln t\right]_1^x - \int_1^x \left(\frac{t}{2} - 2\right)dt = \left(\frac{x^2}{2} - 2x\right)\ln x - \frac{x^2}{4} + 2x - \frac{7}{4}.$$

**b)** Les primitives de $f$ sont $F(x) = \dfrac{x^3}{3} - \dfrac{x^2}{2} - x + H(x) + k$, soit

$$F(x) = \frac{x^3}{3} - \frac{3x^2}{4} + x + \left(\frac{x^2}{2} - 2x\right)\ln x - \frac{7}{4} + k.$$

Comme $x^2\ln x \to 0$ et $x\ln x \to 0$ en $0^+$, $\lim\limits_{x \to 0^+} F(x) = -\dfrac{7}{4} + k = 0$, d'où $k = \dfrac{7}{4}$ et

$$F(x) = \frac{x^3}{3} - \frac{3x^2}{4} + x + \left(\frac{x^2}{2} - 2x\right)\ln x.$$

**7) a)** $1 > \alpha$ et $f \leq 0$ sur $[\alpha;1]$ : $U_1 = -\displaystyle\int_\alpha^1 f(x)\,dx$. De même $\dfrac{1}{2} > \alpha$ et $f \leq 0$ sur $\left[\alpha;\dfrac{1}{2}\right]$ : $U_2 = -\displaystyle\int_\alpha^{1/2} f(x)\,dx$.

**b)** Pour $n \geq 3$, $\dfrac{1}{n} \leq \dfrac{1}{3} < 0{,}4 < \alpha$ et $f(x) \geq 0$ sur $]0;\alpha]$, donc $U_n = \displaystyle\int_{1/n}^{\alpha} f(x)\,dx$.

**c)** $U_n = F(\alpha) - F\left(\dfrac{1}{n}\right)$ et $\dfrac{1}{n} \to 0^+$, donc $F\left(\dfrac{1}{n}\right) \to 0$ et $\lim U_n = F(\alpha)$ ($\approx 0{,}97$). C'est l'aire, en unités d'aire, du domaine non borné compris entre $\Gamma$, l'axe des abscisses, l'axe des ordonnées et la droite $x = \alpha$.
""")


# ═════════════════════════════ 2007 — session complémentaire ══════════════════

_add("bac-d-2007-sc-math-ex1", r"""
**1°)** $U_0 = 1 + 0 - 1 = 0$, $V_0 = 1 + 1 = 2$, $U_1 = \dfrac{1}{2} + 2 = \dfrac{5}{2}$, $V_1 = \dfrac{1}{2} - 1 = -\dfrac{1}{2}$.

$a_0 = 0 + 6 - 1 = 5$ ; $a_1 = 5 - \dfrac{3}{2} - 1 = \dfrac{5}{2}$ ; $b_0 = 0 - 2 = -2$ ; $b_1 = \dfrac{5}{2} + \dfrac{1}{2} = 3$.

**2°) a)** $a_n = 2\left(\frac{1}{2}\right)^n + 6n - 2 + 3\left(\frac{1}{2}\right)^n - 6n + 3 - 1 = 5\left(\dfrac{1}{2}\right)^n$.

$(a_n)$ est géométrique de raison $\dfrac{1}{2}$ et de premier terme $a_0 = 5$.

**b)** $b_n = \left(\frac{1}{2}\right)^n + 3n - 1 - \left(\frac{1}{2}\right)^n + 2n - 1 = 5n - 2$.

$(b_n)$ est arithmétique de raison $5$ et de premier terme $b_0 = -2$.

**3°)** $s_n = 5 \times \dfrac{1 - \left(\frac{1}{2}\right)^{n+1}}{1 - \frac{1}{2}} = 10\left(1 - \left(\dfrac{1}{2}\right)^{n+1}\right)$ ;

$s'_n = (n + 1) \times \dfrac{b_0 + b_n}{2} = \dfrac{(n + 1)(5n - 4)}{2}$.

**4°) a)** Avec $\displaystyle\sum_{k=0}^{n} \left(\frac{1}{2}\right)^k = 2\left(1 - \left(\frac{1}{2}\right)^{n+1}\right)$ et $\displaystyle\sum_{k=0}^{n} k = \frac{n(n + 1)}{2}$ :

$$X_n = 2\left(1 - \left(\frac{1}{2}\right)^{n+1}\right) + \frac{3n(n + 1)}{2} - (n + 1), \qquad Y_n = 2\left(1 - \left(\frac{1}{2}\right)^{n+1}\right) - n(n + 1) + (n + 1).$$

**b)** Le premier terme est borné et $\dfrac{n + 1}{n^2} \to 0$, tandis que $\dfrac{n(n + 1)}{n^2} \to 1$. Donc $\lim \dfrac{X_n}{n^2} = \dfrac{3}{2}$ et $\lim \dfrac{Y_n}{n^2} = -1$.
""")

_add("bac-d-2007-sc-math-ex2", r"""
**1°)** $z_0 = f(1) = \dfrac{1 - i}{-i} = \dfrac{(1 - i)i}{-i \times i} = i + 1$, soit $z_0 = 1 + i = \sqrt{2}\left(\cos\dfrac{\pi}{4} + i\sin\dfrac{\pi}{4}\right)$.

**2°)** Pour $z \neq 1 + i$ : $f(z) = iz \iff z - i = iz(z - 1 - i) = iz^2 - iz + z \iff iz^2 - iz + i = 0 \iff z^2 - z + 1 = 0$.

$\Delta = 1 - 4 = -3 = (i\sqrt{3})^2$ : $z_1 = \dfrac{1 - i\sqrt{3}}{2}$ et $z_2 = \dfrac{1 + i\sqrt{3}}{2}$ (aucune n'est égale à $1 + i$).

**a)** $|z_1| = |z_2| = \sqrt{\frac{1}{4} + \frac{3}{4}} = 1$ ; $\arg z_1 = -\dfrac{\pi}{3}$ et $\arg z_2 = \dfrac{\pi}{3}$.

**b)** $z_1 + z_2 = \dfrac{1}{2} + \dfrac{1}{2} = 1$ et $z_1 z_2 = \dfrac{1 - (i\sqrt{3})^2}{4} = \dfrac{1 + 3}{4} = 1$ (somme et produit des racines de $z^2 - z + 1$).

**3°)** Notons $A$ et $B$ les points d'affixes $i$ et $1 + i$.

**a)** $|f(z)| = 1 \iff |z - i| = |z - 1 - i| \iff MA = MB$ : $\Gamma_1$ est la médiatrice de $[AB]$, la droite d'équation $x = \dfrac{1}{2}$.

**b)** Posons $z = x + iy$ avec $z \neq 1 + i$ :

$$f(z) = \frac{x + i(y - 1)}{(x - 1) + i(y - 1)} = \frac{\big(x + i(y - 1)\big)\big((x - 1) - i(y - 1)\big)}{(x - 1)^2 + (y - 1)^2}.$$

Sa partie réelle est $\dfrac{x(x - 1) + (y - 1)^2}{(x - 1)^2 + (y - 1)^2}$. $f(z)$ est imaginaire pur $\iff x^2 - x + (y - 1)^2 = 0 \iff \left(x - \dfrac{1}{2}\right)^2 + (y - 1)^2 = \dfrac{1}{4}$.

$\Gamma_2$ est le cercle de centre $\left(\dfrac{1}{2};1\right)$ et de rayon $\dfrac{1}{2}$ (cercle de diamètre $[AB]$), privé du point $B$.

**c)** Tracé : la droite $x = \dfrac{1}{2}$ passe par le centre du cercle $\Gamma_2$ ; elle coupe $\Gamma_2$ aux points $\left(\dfrac{1}{2};\dfrac{1}{2}\right)$ et $\left(\dfrac{1}{2};\dfrac{3}{2}\right)$.
""")

_add("bac-d-2007-sc-math-ex3", r"""
**1) a)** $\lim\limits_{x \to +\infty} \dfrac{e}{2x} = 0$ et $\lim\limits_{t \to +\infty} \dfrac{t}{e^t} = 0$ (croissances comparées).

**b)** Pour $x > 0$ : $\dfrac{e}{2x} \times \dfrac{2x^2}{e^{2x^2}} = \dfrac{ex}{e^{2x^2}} = xe^{1 - 2x^2} = f(x)$.

**c)** Posons $t = 2x^2 \to +\infty$ : $\dfrac{2x^2}{e^{2x^2}} \to 0$ et $\dfrac{e}{2x} \to 0$, donc $\lim\limits_{x \to +\infty} f(x) = 0$ : l'axe des abscisses est asymptote à $(C)$ en $+\infty$.

**2) a)** $f'(x) = e^{-2x^2 + 1} + x \times (-4x)e^{-2x^2 + 1} = (1 - 4x^2)e^{-2x^2 + 1} = (1 - 2x)(1 + 2x)e^{-2x^2 + 1}$.

**b)** Sur $[0;+\infty[$, $1 + 2x > 0$ et l'exponentielle est positive : $f'(x)$ a le signe de $1 - 2x$, positif sur $\left[0;\dfrac{1}{2}\right[$, nul en $\dfrac{1}{2}$, négatif ensuite.

**3) a)** $f(0) = 0$ et $f\left(\dfrac{1}{2}\right) = \dfrac{1}{2}e^{1/2} = \dfrac{\sqrt{e}}{2} \approx 0{,}82$.

| $x$ | $0$ | | $\frac{1}{2}$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | |
| $f(x)$ | $0$ | ↗ | $\frac{\sqrt{e}}{2}$ | ↘ | $0$ |

**b)** Tracé : départ de l'origine avec la tangente $y = ex$, maximum $\left(\frac{1}{2};0{,}82\right)$, puis décroissance vers l'axe des abscisses ($f(1) = e^{-1} \approx 0{,}37$, $f(2) = 2e^{-7} \approx 0{,}002$).

**4) a)** $f \geq 0$, donc $U_n$ est l'aire, en unités d'aire, du domaine limité par $(C)$, l'axe des abscisses et les droites $x = n$ et $x = n + 1$.

**b)** Pour $n \geq 1$, $[n;n + 1] \subset \left[\frac{1}{2};+\infty\right[$ où $f$ est décroissante : pour $t \in [n;n + 1]$, $f(n + 1) \leq f(t) \leq f(n)$. En intégrant sur un intervalle de longueur 1 : $f(n + 1) \leq U_n \leq f(n)$.

**c)** D'après b) au rang $n + 1$ : $U_{n+1} \leq f(n + 1) \leq U_n$. La suite $(U_n)$ est décroissante.

**d)** $(U_n)$ est décroissante et minorée par $0$, donc convergente. De plus $f(n + 1) \to 0$ et $f(n) \to 0$, donc par encadrement $\lim U_n = 0$.
""")

_add("bac-d-2007-sc-math-ex4", r"""
**1. a)** $\lim\limits_{x \to 0^+} u(x) = -\infty$ (car $-\dfrac{1}{x} \to -\infty$ et $\ln x \to -\infty$) ; $\lim\limits_{x \to +\infty} u(x) = +\infty$.

**b)** $u'(x) = \dfrac{1}{x^2} + \dfrac{1}{x} > 0$ : $u$ est strictement croissante sur $]0;+\infty[$, de $-\infty$ à $+\infty$.

**c)** $u$ est continue et strictement croissante : c'est une bijection de $]0;+\infty[$ sur $J = \mathbb{R}$.

**d)** $0 \in J$ : l'équation $u(x) = 0$ a une unique solution $\alpha$. $u(0{,}64) \approx -0{,}009 < 0$ et $u(0{,}65) \approx 0{,}031 > 0$, donc $0{,}64 < \alpha < 0{,}65$. Ainsi $u(x) < 0$ sur $]0;\alpha[$ et $u(x) > 0$ sur $]\alpha;+\infty[$.

**2. a)** En $0^+$ : $(x - 1)\ln x \to (-1)(-\infty) = +\infty$, donc $\lim\limits_{x \to 0^+} f(x) = +\infty$ (asymptote verticale $x = 0$). $\lim\limits_{x \to +\infty} f(x) = +\infty$ et $\dfrac{f(x)}{x} = 1 + \left(1 - \dfrac{1}{x}\right)\ln x \to +\infty$ : branche parabolique de direction l'axe des ordonnées.

**b)** $f'(x) = 1 + \ln x + \dfrac{x - 1}{x} = 2 + \ln x - \dfrac{1}{x} = u(x)$.

**c)**

| $x$ | $0$ | | $\alpha$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $+\infty$ | ↘ | $f(\alpha)$ | ↗ | $+\infty$ |

**3. a)** $u(\alpha) = 0$ donne $\ln\alpha = \dfrac{1}{\alpha} - 2$, donc

$$f(\alpha) = \alpha + (\alpha - 1)\left(\frac{1}{\alpha} - 2\right) = \alpha + 1 - 2\alpha - \frac{1}{\alpha} + 2 = \frac{-\alpha^2 + 3\alpha - 1}{\alpha}.$$

**b)** $f'(\alpha) = 0$ : la tangente $\Delta$ est horizontale, d'équation $y = \dfrac{-\alpha^2 + 3\alpha - 1}{\alpha}$ ($\approx 0{,}80$).

**4.** $f(1) = 1$ et $f'(1) = u(1) = 1$ : la tangente au point d'abscisse 1 a pour équation $y = 1 \times (x - 1) + 1 = x$. C'est la droite $D$.

**5. a)** Tracé : asymptote $x = 0$, minimum $(\alpha;f(\alpha)) \approx (0{,}6;0{,}8)$ avec la tangente horizontale $\Delta$, contact avec $D$ en $(1;1)$. Comme $f(x) - x = (x - 1)\ln x \geq 0$, $\Gamma$ est au-dessus de $D$.

**b)** $(x - 1)\ln x = m \iff f(x) = x + m$ : les solutions sont les abscisses des points communs à $\Gamma$ et à la droite $D_m : y = x + m$, parallèle à $D$.

Comme $\Gamma$ est au-dessus de $D$ et ne la touche qu'en $(1;1)$, et que $(x - 1)\ln x$ décroît sur $]0;1]$ de $+\infty$ à $0$ puis croît sur $[1;+\infty[$ de $0$ à $+\infty$ :

- si $m < 0$ : aucune solution ;
- si $m = 0$ : une solution, $x = 1$ ;
- si $m > 0$ : deux solutions (une dans $]0;1[$, une dans $]1;+\infty[$).
""")


# ═════════════════════════════ 2008 — session normale ═════════════════════════

_add("bac-d-2008-sn-math-ex1", r"""
**1) a)** $ax + b + \dfrac{c}{x - 1} = \dfrac{ax^2 + (b - a)x + c - b}{x - 1}$. Par identification avec $2x^2 - x + 1$ : $a = 2$, $b - a = -1$, $c - b = 1$, d'où $a = 2$, $b = 1$, $c = 2$ :

$$f(x) = 2x + 1 + \frac{2}{x - 1}.$$

**b)** $\lim\limits_{x \to 1} \dfrac{2}{x - 1} = \pm\infty$ : la droite $x = 1$ est asymptote verticale. $f(x) - (2x + 1) = \dfrac{2}{x - 1} \to 0$ en $\pm\infty$ : la droite $y = 2x + 1$ est asymptote oblique.

Le centre de symétrie est le point d'intersection des asymptotes : $x = 1$, $y = 3$, soit $\Omega(1;3)$. (Vérification : $f(2 - x) + f(x) = 2(2 - x) + 1 + \dfrac{2}{1 - x} + 2x + 1 + \dfrac{2}{x - 1} = 6$.)

**2) a)** Sur $[2;+\infty[$, $x - 1 > 0$ : $F(x) = x^2 + x + 2\ln(x - 1)$.

**b)** Pour $x > 1$, $f(x) - (2x + 1) = \dfrac{2}{x - 1} > 0$ : $(C)$ est au-dessus de l'asymptote oblique. Donc

$$U_n = \int_n^{n+1} \frac{2}{x - 1}\,dx = \big[2\ln(x - 1)\big]_n^{n+1} = 2\ln n - 2\ln(n - 1) = 2\ln\frac{n}{n - 1}.$$

$\dfrac{n}{n - 1} > 1$, donc $U_n > 0$. $\dfrac{n}{n - 1} = 1 + \dfrac{1}{n - 1}$ diminue quand $n$ augmente, et $\ln$ est croissante, donc $(U_n)$ est décroissante. Décroissante et minorée par $0$, la suite $(U_n)$ est convergente.

**c)** $\dfrac{n}{n - 1} \to 1$, donc $\lim U_n = 2\ln 1 = 0$.

**3) a)** $S_2 = U_2 = 2\ln 2$ ; $S_3 = 2\ln 2 + 2\ln\dfrac{3}{2} = 2\ln 3$.

**b)** $U_k = 2\ln k - 2\ln(k - 1)$ : la somme se télescope et $S_n = 2\ln n - 2\ln 1 = 2\ln n$. Donc $\lim S_n = +\infty$.

**c)** $S_n \geq 20 \iff \ln n \geq 10 \iff n \geq e^{10} \approx 22026{,}47$. Comme $(S_n)$ est croissante, $n_0 = 22027$.
""")

_add("bac-d-2008-sn-math-ex2", r"""
**1°)** $Z_1 = f(1) = \dfrac{-4 + 2i - 5}{1 + 2i} = \dfrac{(-9 + 2i)(1 - 2i)}{5} = \dfrac{-9 + 18i + 2i + 4}{5} = \dfrac{-5 + 20i}{5} = -1 + 4i$.

**2°)** Pour $z \neq -2i$ : $f(z) = z \iff (-4 + 2i)z - 5 = z^2 + 2iz \iff z^2 + 4z + 5 = 0$.

$\Delta = 16 - 20 = -4 = (2i)^2$, d'où $z = -2 + i$ ou $z = -2 - i$ (tous deux différents de $-2i$).

**3°) a)** $A(0;-2)$ et $B\left(-1;-\dfrac{1}{2}\right)$.

**b)** $f(z) + 4 - 2i = \dfrac{(-4 + 2i)z - 5 + (4 - 2i)(z + 2i)}{z + 2i} = \dfrac{-5 + 8i + 4}{z + 2i} = \dfrac{-1 + 8i}{z + 2i}$.

Donc $|f(z) + 4 - 2i| = \dfrac{\sqrt{65}}{|z + 2i|}$, et $|f(z) + 4 - 2i| = \sqrt{65} \iff |z + 2i| = 1 \iff AM = 1$. $\Gamma_1$ est le cercle de centre $A$ et de rayon $1$.

**c)** $(-4 + 2i)\left(1 + \dfrac{1}{2}i\right) = -4 - 2i + 2i + i^2 = -5$, donc $(-4 + 2i)\left(z + 1 + \dfrac{1}{2}i\right) = (-4 + 2i)z - 5$ : l'égalité est vraie.

$|-4 + 2i| = \sqrt{20}$, donc $|f(z)| = \sqrt{20} \times \dfrac{|z - z_B|}{|z - z_A|} = \sqrt{20} \times \dfrac{BM}{AM}$. Ainsi $|f(z)| = \sqrt{20} \iff BM = AM$ : $\Gamma_2$ est la médiatrice du segment $[AB]$.

**d)** Tracé : cercle de centre $A(0;-2)$ et de rayon 1 ; médiatrice de $[AB]$, perpendiculaire à $(AB)$ en son milieu $\left(-\dfrac{1}{2};-\dfrac{5}{4}\right)$. Comme $AB = \sqrt{1 + \frac{9}{4}} = \dfrac{\sqrt{13}}{2} \approx 1{,}8 < 2$, la médiatrice (à la distance $\frac{\sqrt{13}}{4} < 1$ de $A$) coupe le cercle en deux points.
""")

_add("bac-d-2008-sn-math-ex3", r"""
**1) a)** $\lim\limits_{x \to -\infty} e^x = 0$, donc $\lim\limits_{x \to -\infty} f(x) = \dfrac{0}{1} = 0$. Pour $x \to +\infty$ : $f(x) = \dfrac{1}{1 + e^{-x}} \to 1$.

Les droites $y = 0$ (en $-\infty$) et $y = 1$ (en $+\infty$) sont asymptotes horizontales à $(C)$.

**b)** $f(-x) = \dfrac{e^{-x}}{e^{-x} + 1} = \dfrac{1}{1 + e^x}$, donc $f(-x) + f(x) = \dfrac{1 + e^x}{1 + e^x} = 1 = 2 \times \dfrac{1}{2}$ : $\Omega\left(0;\dfrac{1}{2}\right)$ est centre de symétrie de $(C)$.

**2) a)** $f'(x) = \dfrac{e^x(e^x + 1) - e^x \times e^x}{(e^x + 1)^2} = \dfrac{e^x}{(e^x + 1)^2} > 0$ : $f$ est strictement croissante.

**b)**

| $x$ | $-\infty$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $\frac{1}{4}$ | $+$ | |
| $f(x)$ | $0$ | ↗ | $\frac{1}{2}$ | ↗ | $1$ |

**3) a)** $f(0) = \dfrac{1}{2}$ et $f'(0) = \dfrac{1}{4}$ : $(T) : y = \dfrac{1}{4}x + \dfrac{1}{2}$.

**b)** Tracé : courbe en « S » entre les asymptotes $y = 0$ et $y = 1$, symétrique par rapport à $\Omega$, tangente $(T)$ en $\Omega$ ($f(2) \approx 0{,}88$, $f(-2) \approx 0{,}12$).

**4) a)** $f$ est continue et strictement croissante sur $\mathbb{R}$ : c'est une bijection de $\mathbb{R}$ sur $J = ]0;1[$.

**b)** Pour $y \in ]0;1[$ : $y = \dfrac{e^x}{e^x + 1} \iff ye^x + y = e^x \iff e^x(1 - y) = y \iff x = \ln\dfrac{y}{1 - y}$. Donc

$$f^{-1}(x) = \ln\frac{x}{1 - x} \quad \text{pour } x \in ]0;1[.$$

**c)** Première manière : $f\left(0\right) = \dfrac{1}{2}$ et $f'(0) = \dfrac{1}{4} \neq 0$, donc $(f^{-1})'\left(\dfrac{1}{2}\right) = \dfrac{1}{f'(0)} = 4$.

Deuxième manière : $f^{-1}(x) = \ln x - \ln(1 - x)$, donc $(f^{-1})'(x) = \dfrac{1}{x} + \dfrac{1}{1 - x} = \dfrac{1}{x(1 - x)}$ et $(f^{-1})'\left(\dfrac{1}{2}\right) = \dfrac{1}{\frac{1}{2} \times \frac{1}{2}} = 4$.
""")

_add("bac-d-2008-sn-math-ex4", r"""
**1. a)** $\dfrac{\ln x}{x} \to -\infty$ en $0^+$ (car $\ln x \to -\infty$ et $\dfrac{1}{x} \to +\infty$), donc $f(x) \to -3 + \infty = +\infty$ : la droite $x = 0$ est asymptote verticale.

**b)** $\dfrac{\ln x}{x} \to 0$ en $+\infty$, donc $f(x) \to +\infty$.

**c)** $f(x) - (x - 3) = -\dfrac{\ln x}{x} \to 0$ : la droite $y = x - 3$ est asymptote oblique en $+\infty$.

**2. a)** $\left(\dfrac{\ln x}{x}\right)' = \dfrac{1 - \ln x}{x^2}$, donc $f'(x) = 1 - \dfrac{1 - \ln x}{x^2} = \dfrac{x^2 - 1 + \ln x}{x^2}$.

**b)** Si $x \geq 1$ : $x^2 - 1 \geq 0$ et $\ln x \geq 0$, donc $f'(x) \geq 0$. Si $0 < x \leq 1$ : $x^2 - 1 \leq 0$ et $\ln x \leq 0$, donc $f'(x) \leq 0$.

**c)** $f(1) = -2$.

| $x$ | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $+\infty$ | ↘ | $-2$ | ↗ | $+\infty$ |

**3. a)** Sur $]0;1]$, $f$ est continue, strictement décroissante, de $+\infty$ à $-2$ : une unique solution $\alpha$. Sur $[1;+\infty[$, continue, strictement croissante de $-2$ à $+\infty$ : une unique solution $\beta$.

$f(0{,}37) \approx 0{,}057 > 0$ et $f(0{,}38) \approx -0{,}074 < 0$, donc $0{,}37 < \alpha < 0{,}38$ ; $f(3{,}36) \approx -0{,}0007 < 0$ et $f(3{,}37) \approx 0{,}0095 > 0$, donc $3{,}36 < \beta < 3{,}37$.

**b)** La tangente est parallèle à $y = x$ quand $f'(x) = 1 \iff \dfrac{1 - \ln x}{x^2} = 0 \iff x = e$. $f(e) = e - 3 - \dfrac{1}{e}$ ; la tangente au point $\left(e;e - 3 - \frac{1}{e}\right)$ a pour équation $y = (x - e) + e - 3 - \dfrac{1}{e}$, soit

$$y = x - 3 - \frac{1}{e}.$$

**c)** Tracé : asymptote $x = 0$, passage par $(\alpha;0)$, minimum $(1;-2)$, passage par $(\beta;0)$, courbe sous l'asymptote $y = x - 3$ pour $x > 1$ (car $-\frac{\ln x}{x} < 0$) et au-dessus pour $0 < x < 1$.

**d)** Pour $x > 0$ : $\ln x = mx \iff \dfrac{\ln x}{x} = m \iff f(x) = x - 3 - m$. Les solutions sont les abscisses des points communs à $(C)$ et à la droite $y = x - 3 - m$, parallèle à l'asymptote. La tangente du b) correspond à $m = \dfrac{1}{e}$ ; l'asymptote $y = x - 3$ à $m = 0$.

- si $m > \dfrac{1}{e}$ : aucune solution ;
- si $m = \dfrac{1}{e}$ : une solution ($x = e$) ;
- si $0 < m < \dfrac{1}{e}$ : deux solutions ;
- si $m \leq 0$ : une solution (dans $]0;1]$).
""")


# ═════════════════════════════ 2008 — session complémentaire ══════════════════

_add("bac-d-2008-sc-math-ex1", r"""
**1.** $U_2 = \dfrac{4}{e^2} \approx 0{,}54$ et $U_3 = \dfrac{9}{e^3} \approx 0{,}45$.

**2.** $\dfrac{U_{n+1}}{U_n} = \dfrac{(n + 1)^2}{e^{n+1}} \times \dfrac{e^n}{n^2} = \left(\dfrac{n + 1}{n}\right)^2 \times \dfrac{1}{e} = \left(1 + \dfrac{1}{n}\right)^2 \times \dfrac{1}{e}$.

**3.** Pour $n \geq 2$ : $0 < \dfrac{1}{n} \leq \dfrac{1}{2}$, donc $\left(1 + \dfrac{1}{n}\right)^2 \leq \left(\dfrac{3}{2}\right)^2 = \dfrac{9}{4}$ et $\dfrac{U_{n+1}}{U_n} \leq \dfrac{9}{4e}$.

Or $4e \approx 10{,}9 > 9$, donc $\dfrac{9}{4e} < 1$ ; comme $U_n > 0$, on obtient $U_{n+1} < U_n$ : $(U_n)$ est décroissante.

**4.** $U_{n+1} > 0$ et, d'après 3, $U_{n+1} \leq \dfrac{9}{4e}U_n$. Par récurrence : $U_2 = \dfrac{4}{e^2}$ et si $0 \leq U_n \leq \left(\dfrac{9}{4e}\right)^{n-2}\dfrac{4}{e^2}$, alors $0 \leq U_{n+1} \leq \dfrac{9}{4e}U_n \leq \left(\dfrac{9}{4e}\right)^{n-1}\dfrac{4}{e^2}$. Donc pour tout $n \geq 2$ :

$$0 \leq U_n \leq \left(\frac{9}{4e}\right)^{n-2} \times \frac{4}{e^2}.$$

**5.** $0 < \dfrac{9}{4e} < 1$, donc $\left(\dfrac{9}{4e}\right)^{n-2} \to 0$ ; par encadrement, $\lim U_n = 0$.
""")

_add("bac-d-2008-sc-math-ex2", r"""
**1. a)** $P(-2) = -8 + 4 + 4 = 0$.

**b)** $(z + 2)(z^2 + az + b) = z^3 + (a + 2)z^2 + (2a + b)z + 2b$. Par identification : $a + 2 = 0$, $2a + b = -2$, $2b = 4$, d'où $a = -2$ et $b = 2$.

$$P(z) = (z + 2)(z^2 - 2z + 2).$$

**c)** $z^2 - 2z + 2 = 0$ : $\Delta = -4 = (2i)^2$, d'où $z = 1 \pm i$. $S = \{-2 ;\ 1 + i ;\ 1 - i\}$.

**2. a)** $|z_A| = 2$, $\arg z_A = \pi$ ; $|z_B| = \sqrt{2}$, $\arg z_B = \dfrac{\pi}{4}$ ; $|z_C| = \sqrt{2}$, $\arg z_C = -\dfrac{\pi}{4}$.

**b)** $A(-2;0)$, $B(1;1)$, $C(1;-1)$.

**3. a)** $\dfrac{z_C + 2}{z_B + 2} = \dfrac{3 - i}{3 + i}$ : le numérateur est le conjugué du dénominateur, donc ce quotient a pour module $1$. Ainsi $AC = AB$ ($= \sqrt{10}$), alors que $BC = 2$ : le triangle $ABC$ est isocèle en $A$.

**b)** $ABCD$ est un parallélogramme $\iff \overrightarrow{AD} = \overrightarrow{BC} \iff z_D = z_A + z_C - z_B = -2 + (1 - i) - (1 + i) = -2 - 2i$.

**4. a)** $z_J = \dfrac{z_B + z_C}{2} = 1$.

**b)** $|z - 1| = 1 \iff JM = 1$ : $\Gamma$ est le cercle de centre $J(1;0)$ et de rayon $1$. Comme $JB = JC = 1$, c'est le cercle de diamètre $[BC]$ ; il passe aussi par $O$.
""")

_add("bac-d-2008-sc-math-ex3", r"""
**1.** En $0^+$ : $1 + \dfrac{1}{x} \to +\infty$, donc $\ln\left(1 + \dfrac{1}{x}\right) \to +\infty$, et $\dfrac{1}{x + 1} \to 1$ : $\lim\limits_{x \to 0^+} f(x) = +\infty$ (asymptote verticale $x = 0$).

En $+\infty$ : $\ln\left(1 + \dfrac{1}{x}\right) \to 0$ et $\dfrac{1}{x + 1} \to 0$, donc $\lim\limits_{x \to +\infty} f(x) = 0$ (asymptote horizontale $y = 0$).

**2.** $f(x) = \ln(x + 1) - \ln x - \dfrac{1}{x + 1}$, donc

$$f'(x) = \frac{1}{x + 1} - \frac{1}{x} + \frac{1}{(x + 1)^2} = \frac{x(x + 1) - (x + 1)^2 + x}{x(x + 1)^2} = \frac{-1}{x(x + 1)^2} < 0.$$

$f$ est strictement décroissante sur $]0;+\infty[$.

**3.**

| $x$ | $0$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | ‖ | $-$ | |
| $f(x)$ | ‖ $+\infty$ | ↘ | $0$ |

En particulier $f(x) > 0$ sur $]0;+\infty[$.

**4.** $f(1) = \ln 2 - \dfrac{1}{2}$ et $f'(1) = -\dfrac{1}{4}$ :

$$T : y = -\frac{1}{4}(x - 1) + \ln 2 - \frac{1}{2}, \quad\text{soit}\quad y = -\frac{1}{4}x + \ln 2 - \frac{1}{4}.$$

**5. a)** $f$ est continue et strictement décroissante : c'est une bijection de $]0;+\infty[$ sur $]0;+\infty[$.

**b)** $\dfrac{-1 + \ln 4}{2} = \ln 2 - \dfrac{1}{2} = f(1)$ et $f'(1) = -\dfrac{1}{4} \neq 0$, donc

$$(f^{-1})'\left(\frac{-1 + \ln 4}{2}\right) = \frac{1}{f'(1)} = -4.$$

**c)** Tracé (unité 5 cm) : asymptote $x = 0$, courbe décroissante au-dessus de l'axe des abscisses, $f(1) \approx 0{,}19$ avec la tangente $T$, $f(0{,}5) = \ln 3 - \frac{2}{3} \approx 0{,}43$, $f(2) \approx 0{,}07$.
""")

_add("bac-d-2008-sc-math-ex4", r"""
**1. a)** En $-\infty$ : $xe^x \to 0$ et $e^x \to 0$, donc $\lim\limits_{x \to -\infty} g(x) = -1$. En $+\infty$ : $g(x) = (x - 1)e^x - 1 \to +\infty$.

**b)** $g'(x) = e^x + xe^x - e^x = xe^x$.

**c)** $g'(x)$ a le signe de $x$ ; $g(0) = -2$.

| $x$ | $-\infty$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $g'(x)$ | | $-$ | $0$ | $+$ | |
| $g(x)$ | $-1$ | ↘ | $-2$ | ↗ | $+\infty$ |

**d)** Sur $]-\infty;0]$, $g(x) \leq -1 < 0$ : pas de solution. Sur $[0;+\infty[$, $g$ est continue, strictement croissante de $-2$ à $+\infty$ : une unique solution $\alpha$. $g(1{,}2) \approx -0{,}34 < 0$ et $g(1{,}3) \approx 0{,}10 > 0$, donc $1{,}2 \leq \alpha \leq 1{,}3$.

**e)** $g(x) < 0$ sur $]-\infty;\alpha[$, $g(\alpha) = 0$ et $g(x) > 0$ sur $]\alpha;+\infty[$.

**2. a)** $\dfrac{f(x)}{x} = \left(1 - \dfrac{2}{x}\right)(e^x - 1) \to +\infty$ en $+\infty$ : branche parabolique de direction l'axe des ordonnées.

$f(x) - (-x + 2) = (x - 2)e^x - x + 2 + x - 2 = (x - 2)e^x = xe^x - 2e^x \to 0$ en $-\infty$ : la droite $y = -x + 2$ est asymptote oblique en $-\infty$.

**b)** $f'(x) = (e^x - 1) + (x - 2)e^x = xe^x - e^x - 1 = g(x)$. Donc $f$ est décroissante sur $]-\infty;\alpha]$ et croissante sur $[\alpha;+\infty[$, avec $\lim\limits_{-\infty} f = +\infty$ et $\lim\limits_{+\infty} f = +\infty$.

**c)** $g(\alpha) = 0$ donne $(\alpha - 1)e^\alpha = 1$, soit $e^\alpha = \dfrac{1}{\alpha - 1}$. Alors

$$f(\alpha) = (\alpha - 2)\left(\frac{1}{\alpha - 1} - 1\right) = (\alpha - 2) \times \frac{2 - \alpha}{\alpha - 1} = \frac{(2 - \alpha)^2}{1 - \alpha}.$$

Avec $\alpha \approx 1{,}278$ : $f(\alpha) \approx -1{,}87$.

**d)** Axe des ordonnées : $f(0) = 0$, c'est l'origine $O$. Axe des abscisses : $f(x) = 0 \iff x = 2$ ou $e^x = 1 \iff x = 2$ ou $x = 0$ : les points $O(0;0)$ et $(2;0)$.

**e)** Tracé : asymptote $y = -x + 2$ en $-\infty$, passage par $O$, minimum $(\alpha;f(\alpha)) \approx (1{,}28;-1{,}87)$, passage par $(2;0)$, puis croissance rapide.

**f)** Sur $[0;2]$ : $x - 2 \leq 0$ et $e^x - 1 \geq 0$, donc $f(x) \leq 0$ et l'aire vaut $-\displaystyle\int_0^2 f(x)\,dx$.

Par parties, avec $u = x - 2$ et $v' = e^x - 1$ ($u' = 1$, $v = e^x - x$) :

$$\int_0^2 f(x)\,dx = \big[(x - 2)(e^x - x)\big]_0^2 - \int_0^2 (e^x - x)\,dx = (0 - (-2)) - \left[e^x - \frac{x^2}{2}\right]_0^2 = 2 - (e^2 - 2 - 1) = 5 - e^2.$$

L'aire vaut $e^2 - 5 \approx 2{,}39$ unités d'aire. L'unité est 2 cm, donc l'unité d'aire vaut 4 cm² :

$$\mathcal{A} = 4(e^2 - 5) \text{ cm}^2 \approx 9{,}56 \text{ cm}^2.$$

(Le corrigé du recueil écrit « $e^2 - 5$ cm² » : il oublie le facteur 4.)
""")


# ═════════════════════════════ 2009 — session normale ═════════════════════════

_add("bac-d-2009-sn-math-ex1", r"""
| Question N° | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Réponse | A | B | A | C | A |

**1)** On tire 3 boules simultanément parmi 6 : il y a $C_6^3 = 20$ tirages. **Réponse A.**

**2)** Unicolore : seulement les 3 rouges, 1 tirage. $p = \dfrac{1}{20}$. **Réponse B.**

**3)** Tricolore : une rouge, une verte, une jaune : $3 \times 2 \times 1 = 6$ tirages. $p = \dfrac{6}{20} = 0{,}3$. **Réponse A.**

**4)** Bicolore : $p = 1 - \dfrac{1}{20} - \dfrac{6}{20} = \dfrac{13}{20}$. **Réponse C.**

**5)** $X$ prend les valeurs 1, 2 et 3 : $E(X) = 1 \times \dfrac{1}{20} + 2 \times \dfrac{13}{20} + 3 \times \dfrac{6}{20} = \dfrac{45}{20} = \dfrac{9}{4}$. **Réponse A.**
""")

_add("bac-d-2009-sn-math-ex2", r"""
**1.** $(E_1)$ : $\Delta = 16 - 52 = -36 = (6i)^2$, d'où $z = 2 + 3i$ ou $z = 2 - 3i$.

$(E_2)$ : $\Delta = 36 - 52 = -16 = (4i)^2$, d'où $z = 3 + 2i$ ou $z = 3 - 2i$.

**2.** $\alpha = f(7 + 4i) = \dfrac{5 + i}{4 + 6i} = \dfrac{(5 + i)(4 - 6i)}{16 + 36} = \dfrac{20 - 30i + 4i + 6}{52} = \dfrac{26 - 26i}{52} = \dfrac{1}{2} - \dfrac{1}{2}i$.

$|\alpha| = \dfrac{\sqrt{2}}{2}$ et $\arg\alpha = -\dfrac{\pi}{4}$ : $\alpha = \dfrac{\sqrt{2}}{2}\left(\cos\left(-\dfrac{\pi}{4}\right) + i\sin\left(-\dfrac{\pi}{4}\right)\right)$.

**3. a)** $A(2;3)$, $B(3;-2)$, $C(5;1)$.

**b)** $f(Z_C) = \dfrac{3 - 2i}{2 + 3i} = \dfrac{(3 - 2i)(2 - 3i)}{4 + 9} = \dfrac{6 - 9i - 4i - 6}{13} = -i = \cos\left(-\dfrac{\pi}{2}\right) + i\sin\left(-\dfrac{\pi}{2}\right)$.

Or $f(Z_C) = \dfrac{Z_C - Z_A}{Z_C - Z_B}$ : $\dfrac{CA}{CB} = 1$ et $\left(\overrightarrow{BC},\overrightarrow{AC}\right) = -\dfrac{\pi}{2}$. Le triangle $ABC$ est rectangle et isocèle en $C$.

**c)** Pour $z \neq Z_B$ : $|f(z)| = 1 \iff |z - Z_A| = |z - Z_B| \iff MA = MB$. $\Gamma_1$ est la médiatrice du segment $[AB]$ ; elle passe par $C$ (car $CA = CB$) et par le milieu $\left(\dfrac{5}{2};\dfrac{1}{2}\right)$ de $[AB]$.

**d)** $f(z)$ est imaginaire pur $\iff M = A$ ou $\left(\overrightarrow{MB},\overrightarrow{MA}\right) = \pm\dfrac{\pi}{2}$, c'est-à-dire $M$ sur le cercle de diamètre $[AB]$, avec $M \neq B$. $\Gamma_2$ est le cercle de centre $\left(\dfrac{5}{2};\dfrac{1}{2}\right)$ et de rayon $\dfrac{AB}{2} = \dfrac{\sqrt{26}}{2}$, privé du point $B$. Il passe par $C$, ce qui confirme l'angle droit en $C$.
""")

_add("bac-d-2009-sn-math-ex3", r"""
**1) a)** $\lim\limits_{x \to +\infty} xe^{-x} = \lim\limits_{x \to +\infty} \dfrac{x}{e^x} = 0$ : l'axe des abscisses est asymptote en $+\infty$.

$\lim\limits_{x \to -\infty} xe^{-x} = -\infty$ (car $x \to -\infty$ et $e^{-x} \to +\infty$) et $\dfrac{f(x)}{x} = e^{-x} \to +\infty$ : branche parabolique de direction l'axe des ordonnées en $-\infty$.

**b)** $f'(x) = e^{-x} - xe^{-x} = (1 - x)e^{-x}$. Pour $x \geq 1$, $1 - x \leq 0$ : $f$ est **décroissante** sur $[1;+\infty[$. (Le recueil imprime « croissante », ce qui est faux.)

**c)** $f'(x) > 0$ sur $]-\infty;1[$ et $f(1) = \dfrac{1}{e}$.

| $x$ | $-\infty$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | |
| $f(x)$ | $-\infty$ | ↗ | $\frac{1}{e}$ | ↘ | $0$ |

Tracé (unité 4 cm) : passage par l'origine avec la tangente $y = x$, maximum $\left(1;\frac{1}{e}\right) \approx (1;0{,}37)$, puis rapprochement de l'axe des abscisses.

**2) a)** $U_1 = \dfrac{1}{e} \approx 0{,}37$ et $U_2 = \dfrac{2}{e^2} \approx 0{,}27$.

**b)** $f$ est décroissante sur $[1;+\infty[$, donc $U_{n+1} = f(n + 1) \leq f(n) = U_n$ : $(U_n)$ est décroissante. $U_n = \dfrac{n}{e^n} > 0$. Et $\lim U_n = \lim\limits_{x \to +\infty} f(x) = 0$.

**c)** $U_{n+1} = \dfrac{n + 1}{e^{n+1}} = \dfrac{1}{e} \times \dfrac{n}{e^n} + \dfrac{1}{e^{n+1}} = \dfrac{1}{e}U_n + \dfrac{1}{e^{n+1}}$.

**3) a)** En écrivant $(*)$ pour $k = 1, \dots, n - 1$ et en additionnant :

$$U_2 + \cdots + U_n = \frac{1}{e}(U_1 + \cdots + U_{n-1}) + \left(\frac{1}{e^2} + \cdots + \frac{1}{e^n}\right),$$

soit $S_n - U_1 = \dfrac{1}{e}(S_n - U_n) + \dfrac{1}{e^2} + \cdots + \dfrac{1}{e^n}$. Comme $U_1 = \dfrac{1}{e}$ :

$$S_n\left(1 - \frac{1}{e}\right) = -\frac{1}{e}U_n + \sum_{k=1}^{n} \frac{1}{e^k} = -\frac{1}{e}U_n + \frac{1}{e} \times \frac{1 - \frac{1}{e^n}}{1 - \frac{1}{e}} = -\frac{1}{e}U_n + \frac{1}{e - 1}\left(1 - \frac{1}{e^n}\right).$$

En multipliant par $\dfrac{e}{e - 1}$ :

$$S_n = -\frac{1}{e - 1}U_n + \frac{e}{(e - 1)^2}\left(1 - \frac{1}{e^n}\right).$$

**b)** $U_n \to 0$ et $\dfrac{1}{e^n} \to 0$, donc $\lim S_n = \dfrac{e}{(e - 1)^2} \approx 0{,}92$.
""")

_add("bac-d-2009-sn-math-ex4", r"""
**1.** En $0^+$ : $x^2 - 2 \to -2$ et $(x - 3)\ln x \to (-3)(-\infty) = +\infty$, donc $\lim\limits_{x \to 0^+} f(x) = +\infty$ : asymptote verticale $x = 0$.

$\lim\limits_{x \to +\infty} f(x) = +\infty$ et $\dfrac{f(x)}{x} = x - \dfrac{2}{x} + \left(1 - \dfrac{3}{x}\right)\ln x \to +\infty$ : branche parabolique de direction l'axe des ordonnées.

**2. a)** $f'(x) = 2x + \ln x + \dfrac{x - 3}{x} = 2x + 1 + \ln x - \dfrac{3}{x}$.

$f'(1) = 2 + 1 + 0 - 3 = 0$ et $f(1) = -1$ : la tangente au point d'abscisse 1 est horizontale, d'équation $y = -1$.

**b)** $f''(x) = 2 + \dfrac{1}{x} + \dfrac{3}{x^2} > 0$ : $f'$ est strictement croissante. Comme $f'(1) = 0$ : $f'(x) < 0$ sur $]0;1[$ et $f'(x) > 0$ sur $]1;+\infty[$.

**c)**

| $x$ | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $+\infty$ | ↘ | $-1$ | ↗ | $+\infty$ |

**3. a)** Sur $]0;1]$, $f$ est continue et strictement décroissante de $+\infty$ à $-1$ : une unique solution $\alpha$ ; sur $[1;+\infty[$, continue et strictement croissante de $-1$ à $+\infty$ : une unique solution $\beta$.

$f(0{,}4) \approx 0{,}54 > 0$ et $f(0{,}5) \approx -0{,}017 < 0$, donc $0{,}4 < \alpha < 0{,}5$ ; $f(1{,}6) \approx -0{,}10 < 0$ et $f(1{,}7) \approx 0{,}20 > 0$, donc $1{,}6 < \beta < 1{,}7$.

**b)** Tracé : asymptote $x = 0$, passage par $(\alpha;0)$, minimum $(1;-1)$ avec tangente horizontale, passage par $(\beta;0)$, branche parabolique.

**4. a)** $g$ est continue et strictement décroissante sur $I = ]0;1]$ : c'est une bijection de $I$ sur $J = [-1;+\infty[$.

**b)** $g^{-1}$ est strictement décroissante de $J$ sur $I$ :

| $x$ | $-1$ | | $+\infty$ |
|---|---|---|---|
| $g^{-1}(x)$ | $1$ | ↘ | $0$ |

$g'(1) = 0$ : $g^{-1}$ n'est pas dérivable en $-1$. Plus précisément, pour $x > -1$, posons $y = g^{-1}(x) \in ]0;1[$, qui tend vers $1^-$ quand $x \to -1^+$ :

$$\frac{g^{-1}(x) - g^{-1}(-1)}{x + 1} = \frac{y - 1}{g(y) - g(1)} = \frac{1}{\dfrac{g(y) - g(1)}{y - 1}}.$$

Le dénominateur tend vers $g'(1) = 0$ en restant négatif ($g$ décroissante), donc le quotient tend vers $-\infty$. La courbe $(C')$ a une demi-tangente verticale au point $(-1;1)$.

**c)** $(C')$ est la symétrique, par rapport à la droite $y = x$, de la partie de $(C)$ située sur $]0;1]$ ; elle a pour asymptote l'axe des abscisses en $+\infty$.

**5. a)** Pour $n \geq 3$, $\dfrac{1}{n} \leq \dfrac{1}{3} < 0{,}4 < \alpha$ et $f > 0$ sur $]0;\alpha[$, donc $A_n > 0$. De plus $A_{n+1} - A_n = \displaystyle\int_{1/(n+1)}^{1/n} f(t)\,dt \geq 0$ : $(A_n)$ est croissante.

**b)** On pose $u = \ln t$ et $v' = t - 3$ ($u' = \dfrac{1}{t}$, $v = \dfrac{t^2}{2} - 3t$) :

$$G(x) = \left(\frac{x^2}{2} - 3x\right)\ln x - \int_1^x \left(\frac{t}{2} - 3\right)dt = \left(\frac{x^2}{2} - 3x\right)\ln x - \frac{x^2}{4} + 3x - \frac{11}{4}.$$

Les primitives de $f$ sont $\dfrac{x^3}{3} - 2x + G(x) + k = \dfrac{x^3}{3} - \dfrac{x^2}{4} + x + \left(\dfrac{x^2}{2} - 3x\right)\ln x - \dfrac{11}{4} + k$. En $x = 1$ : $\dfrac{1}{3} - \dfrac{1}{4} + 1 - \dfrac{11}{4} + k = \dfrac{13}{12}$, d'où $k = \dfrac{11}{4}$ et

$$F(x) = \frac{x^3}{3} - \frac{x^2}{4} + x + \left(\frac{x^2}{2} - 3x\right)\ln x.$$

**c)** $A_n = F(\alpha) - F\left(\dfrac{1}{n}\right) = F(\alpha) - \dfrac{1}{3n^3} + \dfrac{1}{4n^2} - \dfrac{1}{n} + \left(\dfrac{1}{2n^2} - \dfrac{3}{n}\right)\ln n$.

Quand $n \to +\infty$ : $\dfrac{\ln n}{n} \to 0$ et $\dfrac{\ln n}{n^2} \to 0$, donc $F\left(\dfrac{1}{n}\right) \to 0$ et $\lim A_n = F(\alpha) \approx 1{,}43$.

**d)** $F(\alpha)$ est l'aire, en unités d'aire, du domaine non borné limité par $(C)$, l'axe des abscisses, l'axe des ordonnées et la droite $x = \alpha$ (soit environ $4 \times 1{,}432 \approx 5{,}73$ cm²).
""")


# ═════════════════════════════ 2009 — session complémentaire ══════════════════

_add("bac-d-2009-sc-math-ex1", r"""
| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | A | B | C | A | C | C |

**1)** Le conjugué de $2 - 3i$ est $2 + 3i$. **Réponse A.**

**2)** $3 - 3i = 3\sqrt{2}\left(\cos\left(-\frac{\pi}{4}\right) + i\sin\left(-\frac{\pi}{4}\right)\right)$. **Réponse B.**

**3)** $|3 + 4i| = \sqrt{9 + 16} = 5$. **Réponse C.**

**4)** $\Delta = 4 - 16 = -12 = (2i\sqrt{3})^2$, d'où $z_1 = -1 - i\sqrt{3}$ et $z_2 = -1 + i\sqrt{3}$. **Réponse A.**

**5)** $|z - (1 - i)| = |z - (1 + i)| \iff MB = MA$ : médiatrice de $[AB]$. **Réponse C.**

**6)** $\left|-\dfrac{1}{2} - i\dfrac{\sqrt{3}}{2}\right| = 1$, donc $PR = PQ$ ; son argument est $-\dfrac{2\pi}{3}$, donc l'angle en $P$ mesure $120°$ : le triangle est isocèle en $P$, ni équilatéral ni rectangle. **Réponse C.**
""")

_add("bac-d-2009-sc-math-ex2", r"""
**1) a)** $a_n = U_n - V_n = 6n - 9$ et $b_n = U_n + 2V_n = 3 \times 2^{2n+1} = 6 \times 4^n$ (les termes en $n$ s'éliminent).

$a_0 = -9$, $a_1 = -3$, $b_0 = 6$, $b_1 = 24$.

**b)** $a_{n+1} - a_n = 6$ : $(a_n)$ est arithmétique de raison $6$ et de premier terme $a_0 = -9$.

**c)** $\dfrac{b_{n+1}}{b_n} = \dfrac{6 \times 4^{n+1}}{6 \times 4^n} = 4$ : $(b_n)$ est géométrique de raison $4$ et de premier terme $b_0 = 6$.

**2) a)** $c_n = \ln(6 \times 4^n) = \ln 6 + n\ln 4$ : $(c_n)$ est arithmétique de raison $\ln 4$ et de premier terme $c_0 = \ln 6$.

**b)** $S_n = (n + 1) \times \dfrac{c_0 + c_n}{2} = (n + 1)\left(\ln 6 + \dfrac{n\ln 4}{2}\right) = (n + 1)(\ln 6 + n\ln 2)$.

En développant : $S_n = n^2\ln 2 + n(\ln 2 + \ln 6) + \ln 6$, soit $\alpha = \ln 2$, $\beta = \ln 12$ et $\gamma = \ln 6$.
""")

_add("bac-d-2009-sc-math-ex3", r"""
**1) a)** $f(x) = x^2e^x - 2xe^x + e^x$ et chaque terme tend vers $0$ en $-\infty$ : $\lim\limits_{x \to -\infty} f(x) = 0$. L'axe des abscisses est asymptote à $(C)$ en $-\infty$.

**b)** $\lim\limits_{x \to +\infty} f(x) = +\infty$ et $\dfrac{f(x)}{x} = \dfrac{(x - 1)^2}{x}e^x \to +\infty$ : branche parabolique de direction l'axe des ordonnées.

**2)** $f'(x) = (2x - 2)e^x + (x^2 - 2x + 1)e^x = (x^2 - 1)e^x$.

$f'(x) = 0 \iff x = -1$ ou $x = 1$. $f(-1) = \dfrac{4}{e}$ et $f(1) = 0$ : $(C)$ admet deux tangentes horizontales, $y = \dfrac{4}{e}$ au point $\left(-1;\frac{4}{e}\right)$ et $y = 0$ au point $(1;0)$.

**3)** $f'(x)$ a le signe de $x^2 - 1$ :

| $x$ | $-\infty$ | | $-1$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | $0$ | $+$ | |
| $f(x)$ | $0$ | ↗ | $\frac{4}{e}$ | ↘ | $0$ | ↗ | $+\infty$ |

**4)** $f(0) = 1$ : point $(0;1)$ sur l'axe des ordonnées. $f(x) = (x - 1)^2e^x = 0 \iff x = 1$ : point $(1;0)$, où $(C)$ touche l'axe des abscisses. Tracé : asymptote $y = 0$ en $-\infty$, maximum $\left(-1;\frac{4}{e}\right) \approx (-1;1{,}47)$, passage par $(0;1)$, minimum $(1;0)$, puis croissance rapide.

**5) a)** $F'(x) = \big(ax^2 + (2a + b)x + b + c\big)e^x$. $F' = f$ $\iff a = 1$, $2a + b = -2$, $b + c = 1$ $\iff a = 1$, $b = -4$, $c = 5$ :

$$F(x) = (x^2 - 4x + 5)e^x.$$

**b)** $f \geq 0$, donc l'aire vaut $\displaystyle\int_0^1 f(x)\,dx = F(1) - F(0) = 2e - 5 \approx 0{,}44$ unité d'aire, soit $(2e - 5)$ cm² (unité 1 cm).
""")

_add("bac-d-2009-sc-math-ex4", r"""
**1) a)** $f(x) = \dfrac{3}{x^2} - 2 \times \dfrac{\ln x}{x} \times \dfrac{1}{x} \to 0$ en $+\infty$ : l'axe des abscisses est asymptote horizontale.

**b)** En $0^+$ : $3 - 2\ln x \to +\infty$ et $x^2 \to 0^+$, donc $\lim\limits_{x \to 0^+} f(x) = +\infty$ : la droite $x = 0$ est asymptote verticale.

**c)** $f'(x) = \dfrac{-\frac{2}{x} \times x^2 - (3 - 2\ln x) \times 2x}{x^4} = \dfrac{-2x - 6x + 4x\ln x}{x^4} = \dfrac{4\ln x - 8}{x^3}$.

**2) a)** $f'(x) > 0 \iff \ln x > 2 \iff x > e^2$. $f(e^2) = \dfrac{3 - 4}{e^4} = -\dfrac{1}{e^4}$.

| $x$ | $0$ | | $e^2$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $+\infty$ | ↘ | $-\frac{1}{e^4}$ | ↗ | $0$ |

**b)** Tracé : asymptote $x = 0$, $f(1) = 3$, passage par $\left(e^{3/2};0\right) \approx (4{,}48;0)$, minimum $\left(e^2;-\frac{1}{e^4}\right) \approx (7{,}39;-0{,}02)$ très proche de l'axe, puis remontée vers l'asymptote $y = 0$ par-dessous.

**3) a)** $]0;2[ \subset ]0;e^2[$, où $f$ est continue et strictement décroissante : $g$ est une bijection de $]0;2[$ sur $\left]g(2);+\infty\right[$, avec $g(2) = \dfrac{3 - 2\ln 2}{4} \approx 0{,}40$.

**b)**

| $x$ | $0$ | | $2$ |
|---|---|---|---|
| $g(x)$ | $+\infty$ | ↘ | $\frac{3 - 2\ln 2}{4}$ |

**c)** $3 \in \left]\frac{3 - 2\ln 2}{4};+\infty\right[$ : l'équation $g(x) = 3$ a une unique solution dans $]0;2[$. Comme $g\left(\frac{1}{2}\right) = 12 + 8\ln 2 \approx 17{,}5 > 3$ et $g\left(\frac{3}{2}\right) = \dfrac{4}{9}\left(3 - 2\ln\frac{3}{2}\right) \approx 0{,}97 < 3$, elle est dans $\left[\frac{1}{2};\frac{3}{2}\right]$. C'est en fait $x = 1$, car $g(1) = 3$.

**4) a)** $f(1) = 3$ et $f'(1) = -8$ : la tangente a pour équation $y = -8(x - 1) + 3$, soit $y = -8x + 11$.

**b)** $g(1) = 3$ et $g'(1) = -8 \neq 0$, donc $(g^{-1})'(3) = \dfrac{1}{g'(1)} = -\dfrac{1}{8}$.
""")


# ═══════════════════════════════════ contrôles ════════════════════════════════
# Rejoués par content_check (symboles : x réel, z complexe, n entier > 0).

CHECKS: dict[str, list[str]] = {
    "bac-d-2005-sn-math-ex1": [
        "Rational(9000 - 18*500, 30) == 0",
        "close(binomial(10, 2)*Rational(1, 5)**2*Rational(4, 5)**8, 0.30199, 1e-5) and close(1 - Rational(4, 5)**10, 0.89263, 1e-5)",
    ],
    "bac-d-2005-sn-math-ex2": [
        "expand((z + 1)*(z**2 - 2*z + 4)) == z**3 - z**2 + 2*z + 4",
        "set(solve(z**2 - 2*z + 4, z)) == {1 + sqrt(3)*I, 1 - sqrt(3)*I}",
        "close(Abs((2 - sqrt(3)*I)/(2 + sqrt(3)*I)), 1) and close(Abs(2 + sqrt(3)*I), sqrt(7)) and close(Abs(-2*sqrt(3)*I), 2*sqrt(3))",
        "expand(-1 + (1 - sqrt(3)*I) - (1 + sqrt(3)*I)) == -1 - 2*sqrt(3)*I",
    ],
    "bac-d-2005-sn-math-ex3": [
        "same(D((x + 1)*log(x + 1) + x**2 - x - 1), 2*x + log(x + 1))",
        "lim(x - 2 + log(x + 1), -1, -oo, '+')",
        "racine(x**2 - x - 1 + (x + 1)*log(x + 1), -0.99, Rational(-1, 2)) and racine(x**2 - x - 1 + (x + 1)*log(x + 1), Rational(1, 2), 1)",
        "en_racine(x**2 - x - 1 + (x + 1)*log(x + 1), Rational(1, 2), 1, 2*x + log(x + 1), (x**2 + 3*x + 1)/(x + 1))",
        "close((x**2 - x - 1 + (x + 1)*log(x + 1)).subs(x, E - 1), (E - 1)**2)",
        "integ((x + 1)*log(x + 1), 1, E - 1, E**2/4 + 1 - 2*log(2))",
        "integ(x**2 - x - 1 + (x + 1)*log(x + 1), 1, E - 1, E**3/3 - 5*E**2/4 + E + Rational(7, 3) - 2*log(2))",
    ],
    "bac-d-2005-sc-math-ex1": [
        "simplify((-1 + 5*I)/(3 - 2*I)) == -1 + I and simplify(4*I*sqrt(3)/(sqrt(3) + I) - (sqrt(3) + 3*I)) == 0",
        "close((-1 + I)/(sqrt(3) + 3*I), (3 - sqrt(3))/12 + I*(3 + sqrt(3))/12)",
        "close(cos(5*pi/12), (sqrt(6) - sqrt(2))/4) and close(sin(5*pi/12), (sqrt(6) + sqrt(2))/4)",
    ],
    "bac-d-2005-sc-math-ex2": [
        "same(D(log((x + 1)/x)), -1/(x*(x + 1)), points=(0.3, 1.1, 2.5, 4.0))",
        "all(close(sum(log(Rational(k + 1, k)) for k in range(1, m + 1)), log(m + 1)) for m in range(1, 8))",
    ],
    "bac-d-2005-sc-math-ex3": [
        "same(D((x**2 + x + 1)*exp(x - 1) - 1), (x**2 + 3*x + 2)*exp(x - 1))",
        "lim((x**2 + x + 1)*exp(x - 1) - 1, -oo, -1)",
        "racine((x**2 + x + 1)*exp(x - 1) - 1, 0.4, 0.5)",
        "same(D((x**2 - x + 2)*exp(x - 1) - x), (x**2 + x + 1)*exp(x - 1) - 1)",
        "en_racine((x**2 + x + 1)*exp(x - 1) - 1, 0.4, 0.5, (x**2 - x + 2)*exp(x - 1) - x, (-x**3 - 2*x + 2)/(x**2 + x + 1))",
        "en_racine((x**2 + x + 1)*exp(x - 1) - 1, 0.4, 0.5, 1 - ((x**2 - x + 2)*exp(x - 1) - x), (x**3 + x**2 + 3*x - 1)/(x**2 + x + 1))",
    ],
    "bac-d-2006-sn-math-ex1": [
        "Rational(5000*55 + 8000*11 + 10000*12, 144) == Rational(483000, 144)",
        "66 + 55 + 11 + 12 == 144",
    ],
    "bac-d-2006-sn-math-ex2": [
        "close(Rational(3, 2) - log(2), 0.80685, 1e-5) and close(Rational(11, 6) - log(3), 0.73472, 1e-5)",
        "all(1/Rational(k) - log(1 + Rational(1, k)) > 0 for k in range(1, 30))",
    ],
    "bac-d-2006-sc-math-ex1": [
        "simplify((-3 + I)/(1 + 3*I)) == I",
        "expand(2*I*(-1 + I) + 1 - 2*I) == -1 - 4*I and expand(2*I*(3 + 3*I) + 1 - 2*I) == -5 + 4*I",
        "simplify((-6 + 2*I)/(1 + 3*I)) == 2*I",
    ],
    "bac-d-2006-sc-math-ex2": [
        "binomial(10, 2) == 45 and binomial(5, 2) == 10",
        "solve(Rational(31, 45)*x + Rational(295, 45) - 10, x) == [5]",
    ],
    "bac-d-2006-sc-math-ex3": [
        "same(D(1 - x*log(x) - exp(1 - x)), -(1 + log(x) - exp(1 - x)), points=(0.3, 0.7, 1.4, 2.5))",
        "close((1 - log(x) - exp(1 - x)).subs(x, 1), 0) and close((1 - x*log(x) - exp(1 - x)).subs(x, 1), 0)",
        "integ(exp(1 - x), 3, 4, (E - 1)*exp(-3))",
        "all(close(sum((E - 1)*exp(-k) for k in range(m + 1)), E*(1 - exp(-(m + 1)))) for m in range(5))",
    ],
    "bac-d-2007-sn-math-ex1": [
        "same(D((x - 1)*exp(x)), x*exp(x))",
        "integ(-x*exp(x), -3, 0, 1 + (-3 - 1)*exp(-3))",
        "lim(1 + (x - 1)*exp(x), -oo, 1)",
    ],
    "bac-d-2007-sn-math-ex2": [
        "same(1/(x - 1) - 2/x + 1/(x + 1), 2/(x*(x**2 - 1)))",
        "integ(2/(x*(x**2 - 1)), 2, 3, log(Rational(32, 27)))",
        "sum(Rational(2, k*(k**2 - 1)) for k in range(2, 2008)) == Rational(1, 2) - Rational(1, 2007*2008)",
    ],
    "bac-d-2007-sn-math-ex3": [
        "simplify((10 + 4*I)/(3 + 7*I)) == 1 - I and simplify((7 + 3*I)/(5 - 2*I)) == 1 + I",
        "simplify((-1 + I)/(-1 - I)) == -I",
        "set(solve(z**2 - 2*z + 2, z)) == {1 + I, 1 - I}",
        "simplify(-2/(z - 2) - 1 + z/(z - 2)) == 0",
    ],
    "bac-d-2007-sn-math-ex4": [
        "same(D(x**2 - x - 1 + (x - 2)*log(x)), 2*x + log(x) - 2/x, points=(0.3, 0.7, 1.4, 2.5))",
        "racine(x**2 - x - 1 + (x - 2)*log(x), 0.4, 0.5) and racine(x**2 - x - 1 + (x - 2)*log(x), 1.6, 1.7)",
        "same(D(x**3/3 - 3*x**2/4 + x + (x**2/2 - 2*x)*log(x)), x**2 - x - 1 + (x - 2)*log(x), points=(0.3, 0.7, 1.4, 2.5))",
        "integ((x - 2)*log(x), 1, 3, (Rational(9, 2) - 6)*log(3) - Rational(9, 4) + 6 - Rational(7, 4))",
        "lim(x**3/3 - 3*x**2/4 + x + (x**2/2 - 2*x)*log(x), 0, 0, '+')",
    ],
    "bac-d-2007-sc-math-ex1": [
        "all(2*(Rational(1, 2)**k + 3*k - 1) + 3*(Rational(1, 2)**k - 2*k + 1) - 1 == 5*Rational(1, 2)**k for k in range(6))",
        "all(sum(5*k - 2 for k in range(m + 1)) == Rational((m + 1)*(5*m - 4), 2) for m in range(8))",
        "all(sum(Rational(1, 2)**k + 3*k - 1 for k in range(m + 1)) == 2*(1 - Rational(1, 2)**(m + 1)) + Rational(3*m*(m + 1), 2) - (m + 1) for m in range(8))",
    ],
    "bac-d-2007-sc-math-ex2": [
        "simplify((1 - I)/(1 - 1 - I)) == 1 + I",
        "set(solve(z**2 - z + 1, z)) == {Rational(1, 2) + sqrt(3)*I/2, Rational(1, 2) - sqrt(3)*I/2}",
        "all(simplify((r - I)/(r - 1 - I) - I*r) == 0 for r in solve(z**2 - z + 1, z))",
    ],
    "bac-d-2007-sc-math-ex3": [
        "same(D(x*exp(-2*x**2 + 1)), (1 - 2*x)*(1 + 2*x)*exp(-2*x**2 + 1))",
        "close((x*exp(-2*x**2 + 1)).subs(x, Rational(1, 2)), sqrt(E)/2)",
    ],
    "bac-d-2007-sc-math-ex4": [
        "same(D(x + (x - 1)*log(x)), 2 - 1/x + log(x), points=(0.3, 0.7, 1.4, 2.5))",
        "racine(2 - 1/x + log(x), 0.64, 0.65)",
        "en_racine(2 - 1/x + log(x), 0.64, 0.65, x + (x - 1)*log(x), (-x**2 + 3*x - 1)/x)",
    ],
    "bac-d-2008-sn-math-ex1": [
        "same(2*x + 1 + 2/(x - 1), (2*x**2 - x + 1)/(x - 1))",
        "integ(2/(x - 1), 5, 6, 2*log(Rational(5, 4)))",
        "exp(10) < 22027 and exp(10) > 22026",
    ],
    "bac-d-2008-sn-math-ex2": [
        "simplify((-4 + 2*I - 5)/(1 + 2*I)) == -1 + 4*I",
        "set(solve(z**2 + 4*z + 5, z)) == {-2 + I, -2 - I}",
        "simplify(((-4 + 2*I)*z - 5)/(z + 2*I) + 4 - 2*I - (-1 + 8*I)/(z + 2*I)) == 0 and close(Abs(-1 + 8*I), sqrt(65))",
        "expand((-4 + 2*I)*(z + 1 + I/2)) == expand((-4 + 2*I)*z - 5)",
    ],
    "bac-d-2008-sn-math-ex3": [
        "same(D(exp(x)/(exp(x) + 1)), exp(x)/(exp(x) + 1)**2)",
        "same(exp(-x)/(exp(-x) + 1) + exp(x)/(exp(x) + 1), 1 + 0*x)",
        "close(D(log(x/(1 - x))).subs(x, Rational(1, 2)), 4)",
    ],
    "bac-d-2008-sn-math-ex4": [
        "same(D(x - 3 - log(x)/x), (x**2 - 1 + log(x))/x**2, points=(0.3, 0.7, 1.4, 2.5))",
        "racine(x - 3 - log(x)/x, 0.37, 0.38) and racine(x - 3 - log(x)/x, 3.36, 3.37)",
        "close(D(x - 3 - log(x)/x).subs(x, E), 1)",
    ],
    "bac-d-2008-sc-math-ex1": [
        "close(4*exp(-2), 0.54, 0.005) and close(9*exp(-3), 0.45, 0.005)",
        "9/(4*E) < 1",
    ],
    "bac-d-2008-sc-math-ex2": [
        "expand((z + 2)*(z**2 - 2*z + 2)) == z**3 - 2*z + 4",
        "close(Abs((3 - I)/(3 + I)), 1)",
    ],
    "bac-d-2008-sc-math-ex3": [
        "same(D(log(1 + 1/x) - 1/(x + 1)), -1/(x*(x + 1)**2), points=(0.3, 0.7, 1.4, 2.5))",
        "close((log(1 + 1/x) - 1/(x + 1)).subs(x, 1), (-1 + log(4))/2)",
    ],
    "bac-d-2008-sc-math-ex4": [
        "same(D((x - 2)*(exp(x) - 1)), x*exp(x) - exp(x) - 1)",
        "racine(x*exp(x) - exp(x) - 1, 1.2, 1.3)",
        "en_racine(x*exp(x) - exp(x) - 1, 1.2, 1.3, (x - 2)*(exp(x) - 1), (2 - x)**2/(1 - x))",
        "integ((x - 2)*(exp(x) - 1), 0, 2, 5 - E**2)",
    ],
    "bac-d-2009-sn-math-ex1": [
        "une_seule(binomial(6, 3), [binomial(6, 3), 120, 216], 'A')",
        "une_seule(Rational(1, 20), [Rational(1, 3), Rational(1, 20), Rational(1, 2)], 'B')",
        "une_seule(Rational(6, 20), [Rational(3, 10), Rational(11, 40), Rational(7, 6)], 'A')",
        "une_seule(Rational(13, 20), [Rational(29, 40), Rational(6, 20), Rational(13, 20)], 'C')",
        "une_seule(Rational(1 + 26 + 18, 20), [Rational(9, 4), Rational(-7, 20), 4], 'A')",
    ],
    "bac-d-2009-sn-math-ex2": [
        "set(solve(z**2 - 4*z + 13, z)) == {2 + 3*I, 2 - 3*I} and set(solve(z**2 - 6*z + 13, z)) == {3 + 2*I, 3 - 2*I}",
        "simplify((5 + I)/(4 + 6*I)) == Rational(1, 2) - I/2",
        "simplify((3 - 2*I)/(2 + 3*I)) == -I",
    ],
    "bac-d-2009-sn-math-ex3": [
        "same(D(x*exp(-x)), (1 - x)*exp(-x))",
        "all(close(sum(k*exp(-k) for k in range(1, m + 1)), -m*exp(-m)/(E - 1) + E/(E - 1)**2*(1 - exp(-m))) for m in range(1, 8))",
    ],
    "bac-d-2009-sn-math-ex4": [
        "same(D(x**2 - 2 + (x - 3)*log(x)), 2*x + 1 + log(x) - 3/x, points=(0.3, 0.7, 1.4, 2.5))",
        "racine(x**2 - 2 + (x - 3)*log(x), 0.4, 0.5) and racine(x**2 - 2 + (x - 3)*log(x), 1.6, 1.7)",
        "same(D(x**3/3 - x**2/4 + x + (x**2/2 - 3*x)*log(x)), x**2 - 2 + (x - 3)*log(x), points=(0.3, 0.7, 1.4, 2.5))",
        "close((x**3/3 - x**2/4 + x + (x**2/2 - 3*x)*log(x)).subs(x, 1), Rational(13, 12))",
        "lim(x**3/3 - x**2/4 + x + (x**2/2 - 3*x)*log(x), 0, 0, '+')",
    ],
    "bac-d-2009-sc-math-ex1": [
        "set(solve(z**2 + 2*z + 4, z)) == {-1 + sqrt(3)*I, -1 - sqrt(3)*I}",
        "close(Abs(-Rational(1, 2) - sqrt(3)*I/2), 1) and close(arg(-Rational(1, 2) - sqrt(3)*I/2), -2*pi/3)",
    ],
    "bac-d-2009-sc-math-ex2": [
        "all((2**(2*k + 1) + 4*k - 6) - (2**(2*k + 1) - 2*k + 3) == 6*k - 9 for k in range(6))",
        "all((2**(2*k + 1) + 4*k - 6) + 2*(2**(2*k + 1) - 2*k + 3) == 6*4**k for k in range(6))",
        "all(close(sum(log(6*4**k) for k in range(m + 1)), log(2)*m**2 + log(12)*m + log(6)) for m in range(6))",
    ],
    "bac-d-2009-sc-math-ex3": [
        "same(D((x**2 - 4*x + 5)*exp(x)), (x - 1)**2*exp(x))",
        "same(D((x - 1)**2*exp(x)), (x**2 - 1)*exp(x))",
        "integ((x - 1)**2*exp(x), 0, 1, 2*E - 5)",
    ],
    "bac-d-2009-sc-math-ex4": [
        "same(D((3 - 2*log(x))/x**2), (4*log(x) - 8)/x**3, points=(0.3, 0.7, 1.4, 2.5))",
        "close(((3 - 2*log(x))/x**2).subs(x, 1), 3) and close(D((3 - 2*log(x))/x**2).subs(x, 1), -8)",
    ],
}
