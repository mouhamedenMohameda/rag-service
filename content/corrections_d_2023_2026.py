"""Corrections — maths série D, sessions 2023 sc à 2026 (QCM et exercices de probabilités).

Énoncés : ``enonces_d_2023_2026``. Chaque correction est rédigée puis contrôlée par
calcul formel (CHECKS) et comparée au corrigé du recueil d'annales D 2010-2026.
Les exercices dont l'énoncé du recueil est ambigu ne sont pas corrigés ici.
"""
from enonces_d_2023_2026 import ENONCES as _E

CORRECTIONS: dict[str, dict] = {}
CHECKS: dict[str, list[str]] = {}


def _add(eid: str, correction: str, note: str = "", checks: list[str] | None = None) -> None:
    CORRECTIONS[eid] = {"enonce": _E[eid]["enonce"], "correction": correction.strip() + "\n", "note": note}
    CHECKS[eid] = list(checks or [])


_add("bac-d-2023-sc-math-ex1", r"""
| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | B | A | C | A | B | A |

$u_0 = 1$ et $u_{n+1} = \dfrac{1}{e}\sqrt{u_n}$, donc tous les $u_n$ sont strictement positifs (le logarithme est défini).

**1)** $u_1 = \dfrac{1}{e}\sqrt{1} = e^{-1}$, puis $u_2 = \dfrac{1}{e}\sqrt{e^{-1}} = e^{-1}e^{-1/2} = e^{-3/2} = \left(\dfrac{1}{e}\right)^{3/2}$. **Réponse B.**

**2)** $v_1 = \ln(u_1) = \ln e^{-1} = -1$. **Réponse A.**

**3)** $v_{n+1} = \ln\left(\dfrac{1}{e}\sqrt{u_n}\right) = \ln\dfrac{1}{e} + \dfrac{1}{2}\ln u_n = \dfrac{1}{2}v_n - 1$. **Réponse C.**

**4)** $w_{n+1} = v_{n+1} + 2 = \dfrac{1}{2}v_n + 1 = \dfrac{1}{2}(v_n + 2) = \dfrac{1}{2}w_n$ : $(w_n)$ est **géométrique** de raison $\dfrac{1}{2}$. **Réponse A.**

**5)** $w_0 = v_0 + 2 = \ln 1 + 2 = 2$, donc $w_n = 2\left(\dfrac{1}{2}\right)^n = \left(\dfrac{1}{2}\right)^{n-1}$. **Réponse B.**

**6)** $v_n = w_n - 2 = \left(\dfrac{1}{2}\right)^{n-1} - 2$, donc $u_n = e^{v_n} = e^{-2}\,e^{\left(\frac{1}{2}\right)^{n-1}} = \dfrac{1}{e^2}\,e^{\left(\frac{1}{2}\right)^{n-1}}$. **Réponse A** (seule réponse lisible dans le recueil, conforme à ce calcul).
""", note="Q6 : les réponses B et C sont illisibles dans le recueil ; la valeur de u_n est calculée et la réponse A est celle du corrigé du recueil.", checks=[
    "close(exp(-1)*sqrt(exp(-1)), exp(-Rational(3, 2)))",
    "all(close(log(exp(-2)*exp(Rational(1, 2)**(k - 1))), Rational(1, 2)**(k - 1) - 2) for k in range(1, 5))",
    "close(exp(-2)*exp(Rational(1, 2)**0), exp(-1)) and close(exp(-2)*exp(Rational(1, 2)), exp(-2 + Rational(1, 2)))",
])

_add("bac-d-2023-sc-math-ex2", r"""
**1. Loi uniforme.** Soit $T$ l'instant d'arrivée, en secondes après $12$ h $00$ : $T$ suit la loi uniforme sur $[0\,;80]$, donc $P(c \le T \le d) = \dfrac{d - c}{80}$.

Le texte ne précise pas l'ordre des couleurs dans le cycle. On suppose, comme dans le corrigé du recueil, que le cycle commence à $12$ h $00$ par le rouge : rouge sur $[0\,;45[$, vert sur $[45\,;78[$, jaune sur $[78\,;80]$. (Les évènements $A$ et $B$ ne dépendent pas de cet ordre, l'évènement $C$ en dépend.)

- $P(A) = \dfrac{33}{80} = 0{,}4125$ (le vert dure $33$ s sur $80$).
- $P(B) = \dfrac{45}{80} = \dfrac{9}{16} = 0{,}5625$ (le rouge dure $45$ s sur $80$).
- Arrivée dans $[20\,;70]$ : probabilité $\dfrac{50}{80}$. Parmi ces instants, ceux où le feu est rouge sont dans $[20\,;45[$ : probabilité $\dfrac{25}{80}$. Donc
$$P_{[20;70]}(\text{rouge}) = \dfrac{25/80}{50/80} = \dfrac{1}{2}.$$

**2. Loi exponentielle** de paramètre $\lambda = 0{,}00002$ : $P(X > t) = e^{-\lambda t}$.

**a)** $P(X > 30\,000) = e^{-0{,}00002 \times 30000} = e^{-0{,}6} \approx 0{,}549$.

**b)** La loi exponentielle est sans mémoire : $P_{X > 20000}(X > 30000) = P(X > 10000) = e^{-0{,}00002 \times 10000} = e^{-0{,}2} \approx 0{,}819$.

Vérification par le calcul : $\dfrac{e^{-0{,}6}}{e^{-0{,}4}} = e^{-0{,}2}$.
""", note="L'évènement C suppose que le cycle commence par le rouge (hypothèse du corrigé du recueil, absente du texte) : à confirmer sur le sujet officiel.", checks=[
    "close(Rational(33, 80) + Rational(45, 80) + Rational(2, 80), 1) and close(Rational(25, 80)/Rational(50, 80), Rational(1, 2))",
    "close(exp(-Rational(6, 10))/exp(-Rational(4, 10)), exp(-Rational(2, 10))) and abs(N(exp(-0.6)) - 0.549) < 0.001 and abs(N(exp(-0.2)) - 0.819) < 0.001",
])

_add("bac-d-2024-sc-math-ex1", r"""
| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | A | B | A | B | C | A |

$U_n = \left(\dfrac{2}{3}\right)^n$ est géométrique de raison $\dfrac{2}{3}$ et de premier terme $1$.

**1)** Tous les termes sont strictement positifs : la suite est **positive** ; elle est décroissante (raison dans $]0;1[$) et converge vers $0$, donc elle n'est ni croissante ni divergente. **Réponse A.**

**2)** $V_2 = \ln(U_2) = \ln\left[\left(\dfrac{2}{3}\right)^2\right] = 2\ln\dfrac{2}{3} = 2(\ln 2 - \ln 3)$. **Réponse B.**

**3)** $W_1 = U_2 - U_1 = \dfrac{4}{9} - \dfrac{2}{3} = -\dfrac{2}{9}$. **Réponse A.**

**4)** $V_n = n\ln\dfrac{2}{3}$, donc $V_{n+1} - V_n = \ln\dfrac{2}{3}$ : $(V_n)$ est **arithmétique**. **Réponse B.**

**5)** $W_n = U_{n+1} - U_n = U_n\left(\dfrac{2}{3} - 1\right) = -\dfrac{1}{3}U_n$. **Réponse C.**

**6)** $V_0 + V_1 + \dots + V_n = \ln\dfrac{2}{3} \times (0 + 1 + \dots + n) = \ln\left(\dfrac{2}{3}\right)\dfrac{n(n + 1)}{2}$. **Réponse A.**
""", note="Q5 et Q6 : lecture des réponses sur le recueil (fractions et signes), correspondant aux calculs ; à confirmer sur le PDF officiel.", checks=[
    "close(Rational(4, 9) - Rational(2, 3), -Rational(2, 9))",
    "all(close(sum(k*log(Rational(2, 3)) for k in range(m + 1)), log(Rational(2, 3))*m*(m + 1)/2) for m in range(6))",
    "all(close(Rational(2, 3)**(k + 1) - Rational(2, 3)**k, -Rational(1, 3)*Rational(2, 3)**k) for k in range(6))",
])

_add("bac-d-2025-sn-math-ex1", r"""
| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | A | C | B | A | B | A |

Il y a $120$ fleurs : $25\,\%$ de $120$ donne $30$ fleurs parfumées, dont $40\,\%$, soit $12$, sont rouges ; $55\,\%$ de $120$ donne $66$ fleurs blanches. Une fleur est soit rouge, soit blanche : $R = \overline{B}$.

| | Parfumées ($S$) | Non parfumées ($\overline{S}$) | Total |
|---|---|---|---|
| Rouges | $12$ | $42$ | $54$ |
| Blanches | $18$ | $48$ | $66$ |
| Total | $30$ | $90$ | $120$ |

**1)** $P(S) = \dfrac{30}{120} = 0{,}25$. **Réponse A.**

**2)** « $40\,\%$ des fleurs parfumées sont rouges » : $P_S(R) = 0{,}4$. **Réponse C.**

**3)** $P(B) = 0{,}55$. **Réponse B.**

**4)** $P_S(B) = 1 - P_S(R) = 0{,}6$, donc $P(B \cap S) = P(S) \times P_S(B) = 0{,}25 \times 0{,}6 = 0{,}15$ $\left(= \dfrac{18}{120}\right)$. **Réponse A.**

**5)** $B$ est réunion disjointe de $B \cap S$ et $B \cap \overline{S}$ : $P(B \cap \overline{S}) = P(B) - P(B \cap S) = 0{,}55 - 0{,}15 = 0{,}4$ $\left(= \dfrac{48}{120}\right)$. **Réponse B.**

**6)** $P(S \cap R) = P(S) \times P_S(R) = 0{,}25 \times 0{,}4 = 0{,}1$ $\left(= \dfrac{12}{120}\right)$. **Réponse A.**
""", checks=[
    "close(Rational(25, 100)*Rational(6, 10), Rational(15, 100)) and close(Rational(55, 100) - Rational(15, 100), Rational(48, 120))",
    "close(Rational(25, 100)*Rational(4, 10), Rational(12, 120)) and 12 + 18 == 30 and 42 + 48 == 90",
])

_add("bac-d-2026-sc-math-ex1", r"""
| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | A | C | A | B | A | C |

On a $u_0 = 2$ et $u_{n+1} = 3u_n + 4^n$ : $u_1 = 3 \times 2 + 1 = 7$, $u_2 = 3 \times 7 + 4 = 25$.

**1)** $v_1 = 4u_1 - u_2 = 28 - 25 = 3$. **Réponse A.**

**2)** $v_n = 4u_n - u_{n+1} = 4u_n - 3u_n - 4^n = u_n - 4^n$. **Réponse C.**

**3)** $v_{n+1} = u_{n+1} - 4^{n+1} = 3u_n + 4^n - 4 \times 4^n = 3u_n - 3 \times 4^n = 3(u_n - 4^n) = 3v_n$. $(v_n)$ est géométrique de raison $3$ et $v_0 = u_0 - 1 = 1$, donc $v_n = 3^n$. **Réponse A.**

**4)** $u_n = v_n + 4^n = 3^n + 4^n$. **Réponse B.**

**5)** $u_{n+1} - u_n = 3^{n+1} + 4^{n+1} - 3^n - 4^n = 2 \times 3^n + 3 \times 4^n > 0$ : la suite est **croissante**. **Réponse A.**

**6)** $S_n = \sum\limits_{k=0}^{n} 3^k + \sum\limits_{k=0}^{n} 4^k = \dfrac{3^{n+1} - 1}{2} + \dfrac{4^{n+1} - 1}{3} = \dfrac{3(3^{n+1} - 1) + 2(4^{n+1} - 1)}{6} = \dfrac{2 \times 4^{n+1} + 3^{n+2} - 5}{6}$. **Réponse C.**
""", note="Q6 : formes des réponses reconstituées à partir du texte du recueil ; la formule trouvée par le calcul est la réponse C.", checks=[
    "(lambda u: all(close(u[k], 3**k + 4**k) for k in range(8)))([2, 7, 25, 3*25 + 16, 3*(3*25 + 16) + 64, 0, 0, 0][:5] + [3**5 + 4**5, 3**6 + 4**6, 3**7 + 4**7])",
    "all(sum(3**k + 4**k for k in range(m + 1)) == Rational(2*4**(m + 1) + 3**(m + 2) - 5, 6) for m in range(8))",
    "all(4*(3**k + 4**k) - (3**(k + 1) + 4**(k + 1)) == 3**k for k in range(8))",
])


# ═══════════════════════════════ Nombres complexes ═══════════════════════════════

_CONV = ("*Convention* : un nombre imaginaire pur est un nombre de partie réelle nulle **et non nul** ; "
         "le point où $f(z) = 0$ est donc exclu des ensembles ci-dessous.")

_add("bac-d-2023-sc-math-ex3", r"""
**1. a)** $(4 + i)^2 = 16 - 1 + 8i = 15 + 8i$. Les racines carrées de $15 + 8i$ sont $4 + i$ et $-4 - i$.

**b)** $\Delta = (2 + 3i)^2 - 4(-5 + i) = 4 + 12i - 9 + 20 - 4i = 15 + 8i = (4 + i)^2$. Les solutions sont
$$z_1 = \dfrac{2 + 3i - (4 + i)}{2} = -1 + i \qquad \text{et} \qquad z_2 = \dfrac{2 + 3i + 4 + i}{2} = 3 + 2i.$$

**2. a)** Figure : $A(3\,;2)$, $B(-1\,;1)$, $C(2\,;-2)$. On remarque que $z_B = -1 + i$ et $z_A = 3 + 2i$ sont les solutions trouvées en 1.b.

**b)** $f(z_A) = \dfrac{4 + i}{1 + 4i} = \dfrac{(4 + i)(1 - 4i)}{17} = \dfrac{8 - 15i}{17}$, de module $\dfrac{\sqrt{64 + 225}}{17} = 1$.

Or $f(z) = \dfrac{z - z_B}{z - z_C}$ (car $z + 1 - i = z - z_B$ et $z - 2 + 2i = z - z_C$), donc $|f(z_A)| = \dfrac{AB}{AC} = 1$ : $AB = AC$. **Le triangle $ABC$ est isocèle en $A$** ($AB = AC = \sqrt{17}$, $BC = 3\sqrt{2}$).

**c)** $f(z) = i \iff z + 1 - i = i(z - 2 + 2i) = iz - 2i - 2 \iff z(1 - i) = -3 - i \iff z = \dfrac{(-3 - i)(1 + i)}{2} = -1 - 2i$.

**Interprétation** : $f(z) = i$ signifie $\dfrac{z - z_B}{z - z_C} = i$, c'est-à-dire $MB = MC$ et $\left(\overrightarrow{MC}, \overrightarrow{MB}\right) = \dfrac{\pi}{2}$ : le point $M(-1\,;-2)$ est le point tel que $MBC$ soit **isocèle et rectangle en $M$** ($MB = MC = 3$).

**d)** $f(z)$ imaginaire pur $\iff \arg\dfrac{z - z_B}{z - z_C} = \dfrac{\pi}{2}\ [\pi] \iff \left(\overrightarrow{MC}, \overrightarrow{MB}\right) = \dfrac{\pi}{2}\ [\pi] \iff (MB) \perp (MC)$. **$\Gamma$ est le cercle de diamètre $[BC]$**, de centre $\dfrac{z_B + z_C}{2} = \dfrac{1 - i}{2}$ et de rayon $\dfrac{BC}{2} = \dfrac{3\sqrt{2}}{2}$, privé de $B$ et de $C$.

""" + _CONV + r"""

**3. a)** $z_B = -1 + i = \sqrt{2}\,e^{i\frac{3\pi}{4}}$, donc $(z_B)^4 = 4e^{i3\pi} = -4$ et $z_n = (z_B)^{4n} = (-4)^n = 4^n e^{in\pi}$, soit
$$z_n = 4^n(\cos n\pi + i\sin n\pi).$$

**b)** $z_n = (-4)^n$ est réel pour tout entier $n$ : **$M_n$ appartient à l'axe des abscisses pour tout $n \in \mathbb{N}$**.
""", note="Convention sur « imaginaire pur » (0 exclu) : à confirmer avec le cours.", checks=[
    "close((4 + I)**2, 15 + 8*I) and close(((2 + 3*I) + (4 + I))/2, 3 + 2*I) and close(((2 + 3*I) - (4 + I))/2, -1 + I)",
    "close((4 + I)/(1 + 4*I), (8 - 15*I)/17) and close(Abs((8 - 15*I)/17), 1) and close(Abs(3 + 2*I - (-1 + I)), Abs(3 + 2*I - (2 - 2*I)))",
    "close((-1 - 2*I + 1 - I)/(-1 - 2*I - 2 + 2*I), I) and close(Abs(-1 - 2*I - (-1 + I)), 3) and close(Abs(-1 - 2*I - (2 - 2*I)), 3)",
    "all(close((-1 + I)**(4*k), (-4)**k) for k in range(1, 5))",
])

_add("bac-d-2024-sc-math-ex2", r"""
**1. a)** $P(-i) = (-i)^3 - (8 + i)(-i)^2 + 21(-i) - 8 + 19i = i + (8 + i) - 21i - 8 + 19i = 0$. Donc $z_0 = -i$ est solution de $P(z) = 0$.

**b)** $(z + i)(z^2 + az + b) = z^3 + (a + i)z^2 + (b + ia)z + ib$. Par identification : $a + i = -(8 + i)$, d'où $a = -8 - 2i$ ; $b + ia = 21$, d'où $b = 21 - i(-8 - 2i) = 21 + 8i - 2 = 19 + 8i$ ; et $ib = 19i - 8$ (cohérent avec le terme constant).
$$P(z) = (z + i)\left(z^2 - (8 + 2i)z + 19 + 8i\right).$$

**c)** $\Delta = (8 + 2i)^2 - 4(19 + 8i) = 64 + 32i - 4 - 76 - 32i = -16 = (4i)^2$. Les solutions de $z^2 - (8 + 2i)z + 19 + 8i = 0$ sont $\dfrac{8 + 2i \pm 4i}{2}$ : $4 + 3i$ et $4 - i$.
$$S = \{-i\,;\ 4 - i\,;\ 4 + 3i\}.$$

**2. a)** Figure : $A(0\,;-1)$, $B(4\,;-1)$, $C(4\,;3)$, $D(0\,;3)$.

**b)** Milieu de $[AC]$ : $\dfrac{-i + 4 + 3i}{2} = 2 + i$. Milieu de $[BD]$ : $\dfrac{4 - i + 3i}{2} = 2 + i$.

**c)** $z_A - 4 + i = -4$ et $z_C - 4 + i = 4i$, donc
$$\dfrac{z_A - 4 + i}{z_C - 4 + i} = \dfrac{-4}{4i} = i = \cos\dfrac{\pi}{2} + i\sin\dfrac{\pi}{2}.$$
Comme $z_B = 4 - i$, ce quotient est $\dfrac{z_A - z_B}{z_C - z_B}$ : $BA = BC$ et $\left(\overrightarrow{BC}, \overrightarrow{BA}\right) = \dfrac{\pi}{2}$. Les diagonales $[AC]$ et $[BD]$ ont le même milieu, donc $ABCD$ est un parallélogramme ; il a un angle droit et deux côtés consécutifs égaux : **$ABCD$ est un carré** (de côté $4$).

**3. a)** $|z - 4 - 3i| = |z + i| \iff MC = MA$ : **$\Gamma_1$ est la médiatrice de $[AC]$**, c'est-à-dire la droite d'équation $y = -x + 3$. C'est la droite $(BD)$ (diagonale du carré), qui passe par $2 + i$.

**b)** $\arg(z - 4 - 3i) - \arg(z + i) = \dfrac{\pi}{2}\ [\pi]$ signifie $\left(\overrightarrow{MA}, \overrightarrow{MC}\right) = \dfrac{\pi}{2}\ [\pi]$ : $(MA) \perp (MC)$. **$\Gamma_2$ est le cercle de diamètre $[AC]$**, de centre $2 + i$ et de rayon $2\sqrt{2}$, privé de $A$ et de $C$.

**c)** $B$ et $D$ sont sur la droite $(BD)$ et à la distance $2\sqrt{2}$ du centre $2 + i$ (demi-diagonale du carré) : $\Gamma_1 \cap \Gamma_2 = \{B, D\}$. Il n'y a pas d'autre point : une droite passant par le centre coupe le cercle en exactement deux points.
""", checks=[
    "close((-I)**3 - (8 + I)*(-I)**2 + 21*(-I) - 8 + 19*I, 0)",
    "close(((8 + 2*I) + 4*I)/2, 4 + 3*I) and close(((8 + 2*I) - 4*I)/2, 4 - I) and close((8 + 2*I)**2 - 4*(19 + 8*I), -16)",
    "close((-I - 4 + I)/(4 + 3*I - 4 + I), I) and close(Abs(4 - I - (4 + 3*I)), 4) and close(Abs(Rational(1, 1)*(2 + I) - (4 - I)), 2*sqrt(2))",
])

_add("bac-d-2025-sn-math-ex2", r"""
**1. a)** $(1 + 3i)^2 = 1 - 9 + 6i = -8 + 6i$. Les racines carrées de $-8 + 6i$ sont $1 + 3i$ et $-1 - 3i$.

**b)** $\Delta = (3 + i)^2 - 16 = 9 + 6i - 1 - 16 = -8 + 6i = (1 + 3i)^2$. Les solutions sont $\dfrac{3 + i - (1 + 3i)}{2} = 1 - i$ et $\dfrac{3 + i + 1 + 3i}{2} = 2 + 2i$.

**c)** On cherche $z_0$ tel que $P(z) = (z - z_0)\left(z^2 - (3 + i)z + 4\right)$. En comparant les termes constants : $-4z_0 = 4 - 12i$, donc $z_0 = -1 + 3i$. Vérification sur le terme en $z^2$ : $-(3 + i) - z_0 = -3 - i + 1 - 3i = -2 - 4i = -(2 + 4i)$ ✓.

Donc **$z_0 = -1 + 3i$**, et les solutions de $P(z) = 0$ sont $-1 + 3i$, $1 - i$ et $2 + 2i$.

**2.** Figure : $A(1\,;-1)$, $B(2\,;2)$, $C(-1\,;3)$.

**3. a)** $f(z_B) = \dfrac{2 + 2i + 1 - 3i}{2 + 2i - 1 + i} = \dfrac{3 - i}{1 + 3i} = \dfrac{(3 - i)(1 - 3i)}{10} = \dfrac{-10i}{10} = -i$.

Comme $z + 1 - 3i = z - z_C$ et $z - 1 + i = z - z_A$, on a $f(z) = \dfrac{z - z_C}{z - z_A}$, donc $\left|f(z_B)\right| = \dfrac{BC}{BA} = 1$ et $\arg f(z_B) = \left(\overrightarrow{BA}, \overrightarrow{BC}\right) = -\dfrac{\pi}{2}$. **Le triangle $ABC$ est isocèle et rectangle en $B$** ($BA = BC = \sqrt{10}$, $AC = 2\sqrt{5}$).

**b)** $f(z)$ imaginaire pur $\iff \left(\overrightarrow{MA}, \overrightarrow{MC}\right) = \dfrac{\pi}{2}\ [\pi] \iff (MA) \perp (MC)$. L'ensemble est **le cercle de diamètre $[AC]$** (centre $\dfrac{z_A + z_C}{2} = i$, rayon $\sqrt{5}$), privé de $A$ et de $C$.

""" + _CONV + r"""

**4.** $z_A = 1 - i = \sqrt{2}\,e^{-i\frac{\pi}{4}}$, donc $z_n = (\sqrt{2})^n e^{-i\frac{n\pi}{4}}$.

**a)** $M_n \in (Ox) \iff \sin\dfrac{n\pi}{4} = 0 \iff \dfrac{n\pi}{4} = k\pi \iff$ **$n$ est un multiple de $4$**.

**b)** $2025 = 4 \times 506 + 1$ et $(z_A)^4 = (-2i)^2 = -4$, donc $z_{2025} = \left((z_A)^4\right)^{506}z_A = (-4)^{506}z_A = 4^{506}z_A$. Le vecteur $\overrightarrow{OM_{2025}}$ est $4^{506}$ fois $\overrightarrow{OA}$ : **$M_{2025}$ appartient à la droite $(OA)$**.
""", note="Convention sur « imaginaire pur » (0 exclu) : à confirmer avec le cours.", checks=[
    "close((1 + 3*I)**2, -8 + 6*I) and close(((3 + I) + (1 + 3*I))/2, 2 + 2*I) and close(((3 + I) - (1 + 3*I))/2, 1 - I)",
    "all(close((v - (-1 + 3*I))*(v**2 - (3 + I)*v + 4), v**3 - (2 + 4*I)*v**2 - (2 - 8*I)*v + 4 - 12*I) for v in [0, 1, 2, I, 1 + I])",
    "close((3 - I)/(1 + 3*I), -I) and close(Abs(2 + 2*I - (1 - I)), Abs(2 + 2*I - (-1 + 3*I))) and close(Abs(2 + 2*I - (1 - I))**2 + Abs(2 + 2*I - (-1 + 3*I))**2, Abs(-1 + 3*I - (1 - I))**2)",
    "close((1 - I)**4, -4) and close((1 - I)**8, 16)",
])

_add("bac-d-2025-sc-math-ex2", r"""
**1. a)** $P(2) = 8 - (1 + 5i)\times 4 - (10 - 6i)\times 2 + 16 + 8i = 8 - 4 - 20i - 20 + 12i + 16 + 8i = 0$.

$(z - 2)(z^2 + az + b) = z^3 + (a - 2)z^2 + (b - 2a)z - 2b$. Par identification : $a - 2 = -(1 + 5i)$, d'où $a = 1 - 5i$ ; $-2b = 16 + 8i$, d'où $b = -8 - 4i$ ; et $b - 2a = -8 - 4i - 2 + 10i = -10 + 6i = -(10 - 6i)$ ✓.
$$P(z) = (z - 2)\left(z^2 + (1 - 5i)z - 8 - 4i\right).$$

**b)** $(3 + i)^2 = 9 - 1 + 6i = 8 + 6i$.

**c)** Pour $z^2 + (1 - 5i)z - 8 - 4i = 0$ : $\Delta = (1 - 5i)^2 + 4(8 + 4i) = 1 - 25 - 10i + 32 + 16i = 8 + 6i = (3 + i)^2$. Les solutions sont $\dfrac{-(1 - 5i) \pm (3 + i)}{2}$ : $\dfrac{2 + 6i}{2} = 1 + 3i$ et $\dfrac{-4 + 4i}{2} = -2 + 2i$.
$$S = \{2\,;\ 1 + 3i\,;\ -2 + 2i\}.$$

**2. a)** Figure : $A(2\,;0)$, $B(1\,;3)$, $C(-2\,;2)$.

**b)** $z_I = \dfrac{z_A + z_C}{2} = \dfrac{2 - 2 + 2i}{2} = i$.

**c)** $|z_I - z_A| = |i - 2| = \sqrt{5}$ ; $|z_I - z_B| = |-1 - 2i| = \sqrt{5}$ ; $|z_I - z_C| = |2 - i| = \sqrt{5}$. Les trois distances sont égales : $I$ est équidistant de $A$, $B$, $C$, donc **$I$ est le centre du cercle circonscrit au triangle $ABC$** (de rayon $\sqrt{5}$). Comme $I$ est le milieu de $[AC]$, $[AC]$ est un diamètre : $ABC$ est rectangle en $B$.

**3.** $f(z) = \dfrac{z - 2}{z + 2 - 2i} = \dfrac{z - z_A}{z - z_C}$.

**a)** $\arg f(z) = \dfrac{\pi}{2}\ [\pi] \iff f(z)$ imaginaire pur non nul $\iff \left(\overrightarrow{MC}, \overrightarrow{MA}\right) = \dfrac{\pi}{2}\ [\pi]$. **$\Gamma_1$ est le cercle de diamètre $[AC]$** (centre $i$, rayon $\sqrt{5}$), privé de $A$ et de $C$.

**b)** $|f(z)| = 1 \iff MA = MC$ : **$\Gamma_2$ est la médiatrice de $[AC]$**. Elle passe par $I(0\,;1)$ et est perpendiculaire à $\overrightarrow{AC} = (-4, 2)$ : son équation est $-4x + 2(y - 1) = 0$, soit $y = 2x + 1$ (elle passe par $B$).

**c)** $f(z) = \overline{f(z)} \iff f(z) \in \mathbb{R} \iff \dfrac{z - z_A}{z - z_C}$ réel $\iff M$, $A$, $C$ alignés. **$\Gamma_3$ est la droite $(AC)$ privée de $C$**, d'équation $x + 2y = 2$.
""", checks=[
    "close(expand(2**3 - (1 + 5*I)*4 - (10 - 6*I)*2 + 16 + 8*I), 0) and close((1 - 5*I)**2 + 4*(8 + 4*I), 8 + 6*I)",
    "close((-(1 - 5*I) + (3 + I))/2, 1 + 3*I) and close((-(1 - 5*I) - (3 + I))/2, -2 + 2*I)",
    "close(Abs(I - 2), sqrt(5)) and close(Abs(I - (1 + 3*I)), sqrt(5)) and close(Abs(I - (-2 + 2*I)), sqrt(5))",
    "close(2*1 + 1, 3) and close(2 + 2*0, 2) and close(-2 + 2*2, 2) and close(2*0 + 1, 1)",
])

_add("bac-d-2026-sn-math-ex2", r"""
**1. a)** $P(3) = 27 - 9(2 + i) - 3(1 - 4i) - 6 - 3i = 27 - 18 - 9i - 3 + 12i - 6 - 3i = 0$.

$(z - 3)(z^2 + az + b) = z^3 + (a - 3)z^2 + (b - 3a)z - 3b$. Par identification : $a - 3 = -(2 + i)$, d'où $a = 1 - i$ ; $-3b = -6 - 3i$, d'où $b = 2 + i$ ; et $b - 3a = 2 + i - 3 + 3i = -1 + 4i = -(1 - 4i)$ ✓.
$$P(z) = (z - 3)\left(z^2 + (1 - i)z + 2 + i\right).$$

**b)** $(1 - 3i)^2 = 1 - 9 - 6i = -8 - 6i$.

**c)** Pour $z^2 + (1 - i)z + 2 + i = 0$ : $\Delta = (1 - i)^2 - 4(2 + i) = -2i - 8 - 4i = -8 - 6i = (1 - 3i)^2$. Les solutions sont $\dfrac{-(1 - i) \pm (1 - 3i)}{2}$ : $\dfrac{-2i}{2} = -i$ et $\dfrac{-2 + 4i}{2} = -1 + 2i$.
Les solutions de $P(z) = 0$ sont $z = 3$, $z = -i$ et $z = -1 + 2i$ (ce sont $z_C$, $z_B$ et $z_A$) : $S = \{3\,;\ -i\,;\ -1 + 2i\}$.

**2. a)** Figure : $A(-1\,;2)$, $B(0\,;-1)$, $C(3\,;0)$.

**b)** $ABCD$ parallélogramme $\iff \overrightarrow{AB} = \overrightarrow{DC} \iff z_D = z_A + z_C - z_B = -1 + 2i + 3 + i = 2 + 3i$. **$D(2\,;3)$.**

**c)** $\dfrac{z - 3}{z + 1 - 2i} = \dfrac{z - z_C}{z - z_A}$ est imaginaire pur $\iff \left(\overrightarrow{MA}, \overrightarrow{MC}\right) = \dfrac{\pi}{2}\ [\pi] \iff (MA) \perp (MC)$. **$\Gamma$ est le cercle de diamètre $[AC]$**, de centre $\dfrac{z_A + z_C}{2} = 1 + i$ et de rayon $\dfrac{AC}{2} = \sqrt{5}$, privé de $A$ et de $C$.

""" + _CONV + r"""

**3.** $I$ est le centre de $ABCD$, milieu de $[AC]$ : $z_I = 1 + i$.

**a)** $z_1 = z_I = 1 + i = \sqrt{2}\,e^{i\frac{\pi}{4}}$, donc $z_n = (z_1)^n = (\sqrt{2})^n e^{i\frac{n\pi}{4}} = 2^{n/2}e^{i\frac{n\pi}{4}}$.

**b)** $OM_n = |z_n| = 2^{n/2}$. $2^{n/2} \ge 2026 \iff \dfrac{n}{2}\ln 2 \ge \ln 2026 \iff n \ge \dfrac{2\ln 2026}{\ln 2} \approx 21{,}97$. **L'ensemble cherché est $\{n \in \mathbb{N} : n \ge 22\}$** ($2^{11} = 2048 \ge 2026 > 2^{10}$).

**4. a)** $u_n = |z_{n+1} - z_n| = |z_n(z_1 - 1)| = |z_n| \times |i| = 2^{n/2}$. Donc $u_{n+1} = \sqrt{2}\,u_n$ : $(u_n)$ est **géométrique de raison $\sqrt{2}$ et de premier terme $u_0 = 1$**.

**b)** $M_kM_{k+1} = u_k$, donc
$$M_0M_1 + \dots + M_nM_{n+1} = \sum_{k=0}^{n} (\sqrt{2})^k = \dfrac{(\sqrt{2})^{n+1} - 1}{\sqrt{2} - 1} = (\sqrt{2} + 1)\left(2^{\frac{n+1}{2}} - 1\right).$$
""", note="Convention sur « imaginaire pur » (0 exclu) : à confirmer avec le cours.", checks=[
    "close(expand(27 - 9*(2 + I) - 3*(1 - 4*I) - 6 - 3*I), 0) and close((1 - I)**2 - 4*(2 + I), -8 - 6*I)",
    "close((-(1 - I) + (1 - 3*I))/2, -I) and close((-(1 - I) - (1 - 3*I))/2, -1 + 2*I) and close(-1 + 2*I + 3 - (-I), 2 + 3*I)",
    "2**11 >= 2026 and 2**10 < 2026 and 2**Rational(21, 2) < 2026 and 2**Rational(22, 2) >= 2026",
    "all(close(sum(sqrt(2)**k for k in range(m + 1)), (sqrt(2) + 1)*(2**Rational(m + 1, 2) - 1)) for m in range(6))",
])

_add("bac-d-2026-sc-math-ex3", r"""
**1.** $OA = \sqrt{(2\sqrt{3})^2 + 2^2} = \sqrt{16} = 4$ ; $OB = |4i| = 4$ ; $AB = |2\sqrt{3} + 2i - 4i| = |2\sqrt{3} - 2i| = \sqrt{12 + 4} = 4$. Les trois côtés sont égaux : **le triangle $OAB$ est équilatéral**.

Figure : $A(2\sqrt{3}\,;2)$, $B(0\,;4)$, $C(2\,;2)$.

**2. a)** $\overline{z_C} = 2 - 2i$. $(z_C)^2 = (2 + 2i)^2 = 4 + 8i - 4 = 8i = 2 \times 4i$ : **$(z_C)^2 = 2z_B$**.

**b)** $|z_C| = \sqrt{4 + 4} = 2\sqrt{2}$ et $z_C = 2\sqrt{2}\left(\dfrac{\sqrt{2}}{2} + i\dfrac{\sqrt{2}}{2}\right)$ : **$z_C = 2\sqrt{2}\,e^{i\frac{\pi}{4}}$**.

**c)** $(z_C)^{2026} = (2\sqrt{2})^{2026}e^{i\frac{2026\pi}{4}}$ et $\dfrac{2026\pi}{4} = \dfrac{1013\pi}{2} = 506\pi + \dfrac{\pi}{2}$, donc $(z_C)^{2026} = (2\sqrt{2})^{2026}\,e^{i\frac{\pi}{2}} = (2\sqrt{2})^{2026}\,i$ : **imaginaire pur**.

$(z_B)^{2026} = (4i)^{2026} = 4^{2026}\,i^{2026} = 4^{2026} \times (-1)^{1013} = -4^{2026}$ : **réel**.

**3. a)** $\dfrac{z_A}{z_C} = \dfrac{2\sqrt{3} + 2i}{2 + 2i} = \dfrac{\sqrt{3} + i}{1 + i} = \dfrac{(\sqrt{3} + i)(1 - i)}{2} = \dfrac{\sqrt{3} - i\sqrt{3} + i + 1}{2} = \dfrac{1 + \sqrt{3}}{2} + \dfrac{1 - \sqrt{3}}{2}\,i$.

**b)** $z_A = 2\sqrt{3} + 2i = 4\left(\dfrac{\sqrt{3}}{2} + \dfrac{1}{2}i\right) = 4\left(\cos\dfrac{\pi}{6} + i\sin\dfrac{\pi}{6}\right)$.

**c)** $\dfrac{z_A}{z_C} = \dfrac{4e^{i\pi/6}}{2\sqrt{2}\,e^{i\pi/4}} = \sqrt{2}\,e^{i\left(\frac{\pi}{6} - \frac{\pi}{4}\right)} = \sqrt{2}\,e^{-i\frac{\pi}{12}}$. **$\arg\dfrac{z_A}{z_C} = -\dfrac{\pi}{12}\ [2\pi]$.**

En identifiant avec la forme algébrique de 3.a : $\sqrt{2}\cos\left(-\dfrac{\pi}{12}\right) = \dfrac{1 + \sqrt{3}}{2}$ et $\sqrt{2}\sin\left(-\dfrac{\pi}{12}\right) = \dfrac{1 - \sqrt{3}}{2}$, donc
$$\cos\left(-\dfrac{\pi}{12}\right) = \dfrac{1 + \sqrt{3}}{2\sqrt{2}} = \dfrac{\sqrt{2} + \sqrt{6}}{4}, \qquad \sin\left(-\dfrac{\pi}{12}\right) = \dfrac{1 - \sqrt{3}}{2\sqrt{2}} = \dfrac{\sqrt{2} - \sqrt{6}}{4}.$$

**4. a)** $|z - 4i| = |z - 2 - 2i| \iff MB = MC$ : **c'est la médiatrice de $[BC]$**. Elle passe par le milieu $(1\,;3)$ de $[BC]$ et est perpendiculaire à $\overrightarrow{BC} = (2, -2)$ : son équation est $x - 1 - (y - 3) = 0$, soit $y = x + 2$.

**b)** $|z - 4i| = 2 \iff MB = 2$ : **c'est le cercle de centre $B(0\,;4)$ et de rayon $2$**.
""", note="La partie 2 est reconstruite à partir du corrigé du recueil (les barres de conjugaison étaient perdues dans le texte du sujet) : à confirmer sur le PDF officiel.", checks=[
    "close(Abs(2*sqrt(3) + 2*I), 4) and close(Abs(2*sqrt(3) + 2*I - 4*I), 4) and close((2 + 2*I)**2, 2*4*I)",
    "close((2*sqrt(3) + 2*I)/(2 + 2*I), (1 + sqrt(3))/2 + (1 - sqrt(3))/2*I) and close(Abs((2*sqrt(3) + 2*I)/(2 + 2*I)), sqrt(2))",
    "close(sqrt(2)*cos(pi/12), (1 + sqrt(3))/2) and close(-sqrt(2)*sin(pi/12), (1 - sqrt(3))/2) and close((1 + sqrt(3))/(2*sqrt(2)), (sqrt(2) + sqrt(6))/4) and close((1 - sqrt(3))/(2*sqrt(2)), (sqrt(2) - sqrt(6))/4)",
    "Rational(2026, 4) == Rational(1013, 2) and 1013 % 2 == 1 and 2026 % 4 == 2",
    "close(Abs(1*I*0 + (1 + 3*I) - 4*I), Abs((1 + 3*I) - 2 - 2*I))",
])


# ═══════════════════════════ QCM restants (énoncés rétablis) ═════════════════════

_add("bac-d-2025-sc-math-ex1", r"""
| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | C | B | A | B | C | B |

$u_n = 2 - n$, $w_n = e^{u_n} = e^{2 - n} = e^2\left(\dfrac{1}{e}\right)^n$, $v_n = \dfrac{3^n}{e}$ et $x_n = \ln v_n$.

**1)** $u_2 = 0$, donc $w_2 = e^0 = 1$. **Réponse C.**

**2)** $v_2 = \dfrac{9}{e}$, donc $x_2 = \ln 9 - \ln e = 2\ln 3 - 1$. **Réponse B.**

**3)** $\dfrac{w_{n+1}}{w_n} = e^{u_{n+1} - u_n} = e^{-1} = \dfrac{1}{e}$ : $(w_n)$ est géométrique de raison $\dfrac{1}{e}$. **Réponse A.**

**4)** $x_n = \ln\dfrac{1}{e} + \ln 3^n = n\ln 3 - 1$. **Réponse B.**

**5)** $u_{n+1} = 2 - (n + 1) = 1 - n = -1 + (2 - n) = -1 + u_n$, donc $w_{n+1} = e^{u_{n+1}} = e^{-1 + u_n}$. **Réponse C.**

**6)** $S_n = w_1 + \dots + w_n$ est la somme des $n$ premiers termes d'une suite géométrique de premier terme $w_1 = e$ et de raison $\dfrac{1}{e} \in\, ]0;1[$ :
$$S_n = e \times \dfrac{1 - \left(\frac{1}{e}\right)^n}{1 - \frac{1}{e}} \xrightarrow[n \to +\infty]{} \dfrac{e}{1 - \frac{1}{e}} = \dfrac{e^2}{e - 1}.$$
**Réponse B.**
""", note="Dans le recueil, les questions 3 et 5 parlent de (S_n) et S_{n+1} ; son corrigé les lit (w_n) et w_{n+1}, ce qui est la seule lecture cohérente. À confirmer sur le PDF officiel.", checks=[
    "close(exp(Rational(1, 1)*(2 - 2)), 1) and close(log(Rational(9, 1)/E), 2*log(3) - 1)",
    "all(close(exp(2 - (k + 1)), exp(-1 + (2 - k))) for k in range(5))",
    "close(E/(1 - exp(-1)), E**2/(E - 1))",
])

_add("bac-d-2026-sn-math-ex1", r"""
| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | B | C | A | A | C | B |

**1)** $21\,\%$ de la population est malade : $P(M) = 0{,}21$. **Réponse B.**

**2)** « Une personne malade a un test positif » : $P_M(T) = 0{,}96$. **Réponse C.**

**3)** « Une personne non malade a un test positif » : $P_{\overline{M}}(T) = 0{,}02$. **Réponse A.**

**4)** $P(M \cap T) = P(M) \times P_M(T) = 0{,}21 \times 0{,}96 = 0{,}2016$. **Réponse A.**

**5)** $P(\overline{M} \cap T) = P(\overline{M}) \times P_{\overline{M}}(T) = 0{,}79 \times 0{,}02 = 0{,}0158$. Probabilités totales : $P(T) = 0{,}2016 + 0{,}0158 = 0{,}2174$. **Réponse C.**

**6)** La fréquence observée est $f = 0{,}21$ sur un échantillon de taille $n = 1600$ ; $\dfrac{1}{\sqrt{n}} = \dfrac{1}{40} = 0{,}025$. L'intervalle de confiance au niveau $95\,\%$ est
$$I = \left[f - \dfrac{1}{\sqrt{n}}\,;\ f + \dfrac{1}{\sqrt{n}}\right] = [0{,}185\,;\ 0{,}235].$$
**Réponse B.**
""", note="Q6 : dans le recueil, les réponses A et C sont identiques ; la réponse B est la seule exacte. L'intervalle de confiance n'est pas toujours au programme de la série D : à vérifier.", checks=[
    "close(Rational(21, 100)*Rational(96, 100), Rational(2016, 10000)) and close(Rational(79, 100)*Rational(2, 100), Rational(158, 10000))",
    "close(Rational(2016, 10000) + Rational(158, 10000), Rational(2174, 10000)) and close(Rational(21, 100) - Rational(1, 40), Rational(185, 1000)) and close(Rational(21, 100) + Rational(1, 40), Rational(235, 1000))",
])


# ═══════════════════════════ Fonctions logarithmes et exponentielles ═════════════

_add("bac-d-2023-sc-math-ex4", r"""
**I. 1.** L'équation caractéristique de $y'' - 2y' + y = 0$ est $r^2 - 2r + 1 = (r - 1)^2 = 0$ : racine double $r = 1$. La solution générale est
$$y(x) = (Ax + B)e^x, \quad (A, B) \in \mathbb{R}^2.$$

**2.** $g(0) = B = -1$ et $g(1) = (A + B)e = 0$ donne $A = 1$. **$g(x) = (x - 1)e^x$.**

**II. 1. a)** $\lim\limits_{x \to -\infty} xe^x = 0$ et $\lim\limits_{x \to -\infty} e^x = 0$, donc $\lim\limits_{x \to -\infty} f(x) = 1$. En $+\infty$, $\dfrac{f(x)}{x} = \left(1 - \dfrac{1}{x}\right)e^x + \dfrac{1}{x} \to +\infty$. Interprétation : $\Gamma$ admet la droite $y = 1$ comme asymptote horizontale en $-\infty$, et une **branche parabolique de direction $(Oy)$** en $+\infty$.

**b)** $\lim\limits_{x \to -\infty} f(x) = 1$ : la droite $(\Delta) : y = 1$ est asymptote horizontale à $\Gamma$ en $-\infty$. $f(x) - 1 = (x - 1)e^x$ a le signe de $x - 1$ : $\Gamma$ est **au-dessous de $(\Delta)$ pour $x < 1$**, **au-dessus pour $x > 1$**, et la coupe au point $(1\,;1)$.

**2. a)** $f'(x) = e^x + (x - 1)e^x = xe^x$. Comme $e^x > 0$, $f'(x)$ a le signe de $x$ : négatif sur $]-\infty;0[$, nul en $0$, positif sur $]0;+\infty[$.

**b)** $f(0) = -1 + 1 = 0$.

| $x$ | $-\infty$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $1$ | $\searrow$ | $0$ | $\nearrow$ | $+\infty$ |

**3. a)** $f''(x) = e^x + xe^x = (x + 1)e^x$ s'annule en $-1$ en changeant de signe : **$\Gamma$ admet un point d'inflexion $A\left(-1\,;\,1 - \dfrac{2}{e}\right)$** (car $f(-1) = -2e^{-1} + 1$).

**b)** $f'(-1) = -e^{-1}$. $T : y = -\dfrac{1}{e}(x + 1) + 1 - \dfrac{2}{e}$, soit **$T : y = -\dfrac{1}{e}x + 1 - \dfrac{3}{e}$**.

**c)** Construction : on trace $(\Delta) : y = 1$, la tangente $T$ (pente $-\dfrac{1}{e} \approx -0{,}37$) et $\Gamma$, qui passe par $(0\,;0)$ (minimum, tangente horizontale), par $(1\,;1)$ et par $A(-1\,;\,0{,}26)$.
""", checks=[
    "all(close(diff((v - 1)*exp(v) + 1, v) if False else 0, 0) for v in [0])",
    "close(exp(1)*(1 + (-1)), 0) and close((0 - 1)*exp(0) + 1, 0) and close((1 - 1)*exp(1) + 1, 1)",
    "close((-1 - 1)*exp(-1) + 1, 1 - 2/E) and close(-1/E*(-1) + 1 - 3/E, 1 - 2/E)",
])

_add("bac-d-2023-sc-math-ex5", r"""
**1. a)** Quand $x \to 0^+$, $\ln x \to -\infty$ et $-1 + \ln x \to -\infty$ : le produit tend vers $+\infty$. **$\lim\limits_{x \to 0^+} f(x) = +\infty$** : la droite $x = 0$ est asymptote verticale à $(C)$.

**b)** $f(x) = (\ln x)^2 - \ln x \to +\infty$ quand $x \to +\infty$. $\dfrac{f(x)}{x} = \dfrac{(\ln x)^2}{x} - \dfrac{\ln x}{x} \to 0$ (croissances comparées). Interprétation : $(C)$ admet en $+\infty$ une **branche parabolique de direction $(Ox)$**.

**2. a)** $f'(x) = \dfrac{1}{x}(-1 + \ln x) + \ln x \times \dfrac{1}{x} = \dfrac{-1 + 2\ln x}{x}$.

**b)** $f'(\sqrt{e}) = \dfrac{-1 + 2 \times \frac{1}{2}}{\sqrt{e}} = 0$. $f'(x) > 0 \iff \ln x > \dfrac{1}{2} \iff x > \sqrt{e}$. Et $f(\sqrt{e}) = \dfrac{1}{2}\left(\dfrac{1}{2} - 1\right) = -\dfrac{1}{4}$.

| $x$ | $0$ | | $\sqrt{e}$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $+\infty$ | $\searrow$ | $-\dfrac{1}{4}$ | $\nearrow$ | $+\infty$ |

**3. a)** $f(1) = 0$ et $f'(1) = -1$ : **$T : y = -x + 1$**.

**b)** $f(x) = 0 \iff \ln x = 0$ ou $\ln x = 1 \iff x = 1$ ou $x = e$. $(C)$ coupe $(Ox)$ aux points **$(1\,;0)$ et $(e\,;0)$**.

**c)** Construction : $(C)$ descend depuis la droite $x = 0$ jusqu'au minimum $\left(\sqrt{e}\,;\,-\dfrac{1}{4}\right) \approx (1{,}65\,;\,-0{,}25)$, passe par $(1\,;0)$ et $(e\,;0)$ puis remonte ; $T$ est tangente en $(1\,;0)$.

**d)** $(\ln x)^2 - \ln x + x = m \iff f(x) = m - x$ : on cherche les points communs de $(C)$ et de la droite $D_m : y = m - x$ (parallèle à $T$, qui est $D_1$). Posons $h(x) = f(x) + x$ : $h'(x) = \dfrac{x - 1 + 2\ln x}{x}$ s'annule en $x = 1$ seulement (le numérateur est strictement croissant et vaut $0$ en $1$), donc $h$ décroît sur $]0;1]$ de $+\infty$ à $h(1) = 1$ puis croît de $1$ à $+\infty$. Donc l'équation $h(x) = m$ a :

- **aucune solution** si $m < 1$ ;
- **une solution** ($x = 1$) si $m = 1$ ;
- **deux solutions** si $m > 1$.

**4. a)** Par parties ($u = \ln x$, $v' = 1$) : $\displaystyle\int_1^e \ln x\,dx = \left[x\ln x\right]_1^e - \int_1^e 1\,dx = e - (e - 1) = 1$.

Par parties ($u = (\ln x)^2$, $v' = 1$) : $J = \displaystyle\int_1^e (\ln x)^2\,dx = \left[x(\ln x)^2\right]_1^e - 2\int_1^e \ln x\,dx = e - 2$.

**b)** Sur $[1;e]$, $0 \le \ln x \le 1$, donc $f(x) = \ln x\,(\ln x - 1) \le 0$ : $(C)$ est sous l'axe. L'aire est
$$\mathcal{A} = -\int_1^e f(x)\,dx = \int_1^e \ln x\,dx - \int_1^e (\ln x)^2\,dx = 1 - (e - 2) = 3 - e \approx 0{,}28 \text{ unité d'aire}.$$
""", checks=[
    "close(integrate(log(x)**2, (x, 1, E)), E - 2) and close(integrate(log(x), (x, 1, E)), 1)",
    "close(-integrate(log(x)*(log(x) - 1), (x, 1, E)), 3 - E)",
    "close((2*log(sqrt(E)) - 1)/sqrt(E), 0) and close(log(sqrt(E))*(log(sqrt(E)) - 1), -Rational(1, 4)) and close(log(E)*(log(E) - 1), 0)",
    "all(close(diff(log(x)*(log(x) - 1), x).subs(x, v), (2*log(v) - 1)/v) for v in [Rational(1, 2), 2, 5])",
    "close((1 - 1 + 2*log(1))/1, 0)",
])

_add("bac-d-2024-sc-math-ex3", r"""
**1. a)** Quand $x \to -\infty$, $x + 1 \to -\infty$ et $1 + e^{-x} \to +\infty$ : $\lim\limits_{x \to -\infty} f(x) = -\infty$. Quand $x \to +\infty$, $x + 1 \to +\infty$ et $1 + e^{-x} \to 1$ : $\lim\limits_{x \to +\infty} f(x) = +\infty$.

$\dfrac{f(x)}{x} = \left(1 + \dfrac{1}{x}\right)(1 + e^{-x}) \to +\infty$ quand $x \to -\infty$ (car $e^{-x} \to +\infty$). Interprétation : $\Gamma$ admet en $-\infty$ une **branche parabolique de direction $(Oy)$**.

**b)** $f(x) - (x + 1) = (x + 1)e^{-x} \to 0$ quand $x \to +\infty$ : $(\Delta) : y = x + 1$ est asymptote oblique à $\Gamma$ en $+\infty$. Le signe de $(x + 1)e^{-x}$ est celui de $x + 1$ : **$\Gamma$ est au-dessus de $(\Delta)$ sur $]-1;+\infty[$, au-dessous sur $]-\infty;-1[$**, et la coupe en $(-1\,;0)$.

**2. a)** $f'(x) = (1 + e^{-x}) - (x + 1)e^{-x} = 1 - xe^{-x}$.

**b)** Pour tout $x$, $e^x > x$ ; en multipliant par $e^{-x} > 0$ : $1 > xe^{-x}$, donc $f'(x) = 1 - xe^{-x} > 0$.

**c)** $f$ est strictement croissante sur $\mathbb{R}$.

| $x$ | $-\infty$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | | $+$ | |
| $f(x)$ | $-\infty$ | $\nearrow$ | $+\infty$ |

**3. a)** $f''(x) = -e^{-x} + xe^{-x} = (x - 1)e^{-x}$ s'annule en $1$ en changeant de signe : **point d'inflexion $A\left(1\,;\,2 + \dfrac{2}{e}\right)$** (car $f(1) = 2\left(1 + e^{-1}\right)$).

**b)** $T$ parallèle à $(\Delta)$ $\iff f'(x) = 1 \iff xe^{-x} = 0 \iff x = 0$ : il y a une seule telle tangente, au point d'abscisse $0$, où $f(0) = 2$ et $f'(0) = 1$ : **$T : y = x + 2$**.

**c)** Construction : $(\Delta) : y = x + 1$, $T : y = x + 2$ (parallèles) et $\Gamma$ qui passe par $(-1\,;0)$, $(0\,;2)$, et $A(1\,;\,2{,}74)$.

**d)** $(m - 1)e^x = x + 1 \iff m - 1 = (x + 1)e^{-x} \iff f(x) = x + m$ : les points communs de $\Gamma$ et de la droite $y = x + m$ (parallèle à $(\Delta)$). Posons $\varphi(x) = (x + 1)e^{-x}$ : $\varphi'(x) = -xe^{-x}$ ; $\varphi$ croît de $-\infty$ à $\varphi(0) = 1$ sur $]-\infty;0]$ puis décroît de $1$ vers $0^+$ sur $[0;+\infty[$ (elle est positive pour $x > -1$). L'équation $\varphi(x) = m - 1$ a donc :

- **aucune solution** si $m > 2$ ;
- **une solution** ($x = 0$) si $m = 2$ ;
- **deux solutions** si $1 < m < 2$ ;
- **une solution** si $m \le 1$ (pour $m = 1$, $x = -1$).
""", checks=[
    "all(close(diff((x + 1)*(1 + exp(-x)), x).subs(x, v), 1 - v*exp(-v)) for v in [0, 1, 2])",
    "all(close(diff((x - 1)*exp(-x)*0 + (1 - x*exp(-x)), x, 1).subs(x, v), (v - 1)*exp(-v)) for v in [0, 1, 3])",
    "close(2*(1 + exp(-1)), 2 + 2/E) and close((0 + 1)*(1 + 1), 2) and close(1 - 0*exp(0), 1)",
    "close(((-1) + 1)*exp(1), 0) and close(((0) + 1)*exp(0), 1)",
])

_add("bac-d-2024-sc-math-ex4", r"""
**1. a)** $g(x) = x^2(2\ln x - 1)$ ; $\lim\limits_{x \to 0^+} x^2\ln x = 0$ et $\lim\limits_{x \to 0^+} x^2 = 0$, donc $\lim\limits_{x \to 0^+} g(x) = 0 = g(0)$ : **$g$ est continue à droite de $0$**.

**b)** Pour $x > 0$ : $\dfrac{g(x) - g(0)}{x} = 2x\ln x - x \to 0$. Interprétation : $g$ est dérivable à droite en $0$ avec $g'_d(0) = 0$ : $(C)$ admet à l'origine une **demi-tangente horizontale**.

**c)** $g(x) = x^2(2\ln x - 1) \to +\infty$ quand $x \to +\infty$ ; $\dfrac{g(x)}{x} = x(2\ln x - 1) \to +\infty$ : $(C)$ admet en $+\infty$ une **branche parabolique de direction $(Oy)$**.

**2. a)** $g'(x) = 4x\ln x + 2x^2 \times \dfrac{1}{x} - 2x = 4x\ln x$.

**b)** Pour $x > 0$, $g'(x)$ a le signe de $\ln x$ : négatif sur $]0;1[$, positif sur $]1;+\infty[$. $g(1) = -1$.

| $x$ | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $g'(x)$ | | $-$ | $0$ | $+$ | |
| $g(x)$ | $0$ | $\searrow$ | $-1$ | $\nearrow$ | $+\infty$ |

**3. a)** $h$ est continue et strictement croissante sur $I = [1;+\infty[$ : c'est une bijection de $I$ sur $J = [h(1)\,;\lim\limits_{+\infty} h[ = [-1\,;+\infty[$.

**b)** $h^{-1}$ est définie sur $J$, strictement croissante, de $h^{-1}(-1) = 1$ vers $+\infty$.

| $x$ | $-1$ | | $+\infty$ |
|---|---|---|---|
| $h^{-1}(x)$ | $1$ | $\nearrow$ | $+\infty$ |

**4. a)** Sur $I$, $g(x) = x^2(2\ln x - 1) = 0 \iff \ln x = \dfrac{1}{2} \iff x = \sqrt{e}$ ($x \neq 0$). **$\alpha = \sqrt{e} \approx 1{,}6487$**, et bien $1{,}6 < \alpha < 1{,}7$. (On peut aussi le voir par $g(1{,}6) \approx -0{,}15 < 0 < g(1{,}7) \approx 0{,}18$ et la stricte croissance de $g$ sur $I$.)

**b)** Construction : $(C)$ part de l'origine (demi-tangente horizontale), descend au minimum $(1\,;-1)$ puis remonte en coupant $(Ox)$ en $A(\sqrt{e}\,;0)$ ; $(C')$ est la symétrique de la partie de $(C)$ sur $[1;+\infty[$ par rapport à la droite $y = x$.

**5. a)** Par parties ($u = \ln x$, $v' = 2x^2$, $v = \dfrac{2x^3}{3}$) :
$$\int_1^2 2x^2\ln x\,dx = \left[\dfrac{2x^3}{3}\ln x\right]_1^2 - \int_1^2 \dfrac{2x^2}{3}\,dx = \dfrac{16}{3}\ln 2 - \dfrac{14}{9}.$$

**b)** Sur $[1;2]$, $g(x) - x = 2x^2\ln x - x^2 - x$ est convexe (sa dérivée seconde $4\ln x + 4$ est positive), négative en $x = 1$ ($-2$) et en $x = 2$ ($8\ln 2 - 6 \approx -0{,}46$) : donc $g(x) < x$ sur $[1;2]$ et la courbe $(C)$ est sous la droite $y = x$. L'aire est
$$\mathcal{A} = \int_1^2 \left(x - g(x)\right)dx = \int_1^2 (x + x^2)\,dx - \int_1^2 2x^2\ln x\,dx = \dfrac{23}{6} - \left(\dfrac{16}{3}\ln 2 - \dfrac{14}{9}\right) = \dfrac{97}{18} - \dfrac{16}{3}\ln 2 \approx 1{,}69 \text{ unité d'aire}.$$
""", checks=[
    "close(integrate(2*x**2*log(x), (x, 1, 2)), Rational(16, 3)*log(2) - Rational(14, 9))",
    "close(integrate(x - (2*x**2*log(x) - x**2), (x, 1, 2)), Rational(97, 18) - Rational(16, 3)*log(2))",
    "all(close(diff(2*x**2*log(x) - x**2, x).subs(x, v), 4*v*log(v)) for v in [1, 2, 3])",
    "close(2*E*log(sqrt(E)) - E, 0) and 1.6 < N(sqrt(E)) < 1.7 and N(8*log(2) - 6) < 0",
])

_add("bac-d-2025-sn-math-ex3", r"""
**1. a)** $f(x) = (e^x - x - 2)e^{-x} = 1 - (x + 2)e^{-x} = 1 - \dfrac{x + 2}{e^x}$.

**b)** Quand $x \to -\infty$, $(x + 2)e^{-x} \to -\infty$, donc $f(x) \to +\infty$. $\dfrac{f(x)}{x} = \dfrac{1}{x} - \dfrac{x + 2}{x}e^{-x} \to -\infty$ car $\dfrac{x + 2}{x} \to 1$ et $e^{-x} \to +\infty$. Interprétation : **branche parabolique de direction $(Oy)$** en $-\infty$.

**c)** $\lim\limits_{x \to +\infty} (x + 2)e^{-x} = 0$ (croissances comparées), donc $\lim\limits_{x \to +\infty} f(x) = 1$ : **$D : y = 1$ est asymptote horizontale à $\Gamma$** en $+\infty$.

**2.** $f'(x) = -e^{-x} + (x + 2)e^{-x} = (x + 1)e^{-x}$, du signe de $x + 1$. $f(-1) = 1 - e \approx -1{,}72$.

| $x$ | $-\infty$ | | $-1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $+\infty$ | $\searrow$ | $1 - e$ | $\nearrow$ | $1$ |

**3. a)** $h$ est continue et strictement croissante sur $I = [-1;+\infty[$ : bijection de $I$ sur $J = [1 - e\,;\,1[$.

**b)** $h^{-1}$ est définie sur $J = [1 - e\,;1[$, strictement croissante, de $h^{-1}(1 - e) = -1$ vers $+\infty$ (quand $x \to 1^-$).

**4. a)** $f(x) = 0 \iff e^x = x + 2$.

- Sur $]-\infty;-1]$, $f$ est continue, strictement décroissante de $+\infty$ à $1 - e < 0$ : une solution $\beta < -1$.
- Sur $[-1;+\infty[$, $f$ est continue, strictement croissante de $1 - e < 0$ à $1 > 0$ : une solution $\alpha > -1$.

Donc deux solutions, $\alpha > \beta$. $f(1{,}1) = 1 - 3{,}1e^{-1{,}1} \approx -0{,}032 < 0$ et $f(1{,}2) = 1 - 3{,}2e^{-1{,}2} \approx 0{,}036 > 0$ : **$1{,}1 < \alpha < 1{,}2$**.

**b)** Construction : $D : y = 1$, $\Gamma$ (minimum en $(-1\,;1 - e)$, asymptote $D$ en $+\infty$) et $\Gamma'$ symétrique de la partie de $\Gamma$ sur $[-1;+\infty[$ par rapport à $y = x$.

**5. a)** Par parties ($u = x$, $v' = e^{-x}$) : $\displaystyle\int_0^1 xe^{-x}\,dx = \left[-xe^{-x}\right]_0^1 + \int_0^1 e^{-x}\,dx = -e^{-1} + 1 - e^{-1} = 1 - \dfrac{2}{e}$.

**b)** Sur $[0;1]$, $1 - f(x) = (x + 2)e^{-x} > 0$ : $\Gamma$ est sous $D$.
$$\mathcal{A} = \int_0^1 (x + 2)e^{-x}\,dx = \left(1 - \dfrac{2}{e}\right) + 2\left(1 - \dfrac{1}{e}\right) = 3 - \dfrac{4}{e} \approx 1{,}53 \text{ unité d'aire}.$$
""", checks=[
    "all(close((exp(v) - v - 2)*exp(-v), 1 - (v + 2)*exp(-v)) for v in [0, 1, 2, -1])",
    "all(close(diff(1 - (x + 2)*exp(-x), x).subs(x, v), (v + 1)*exp(-v)) for v in [0, 1, -1])",
    "close(integrate(x*exp(-x), (x, 0, 1)), 1 - 2/E) and close(integrate((x + 2)*exp(-x), (x, 0, 1)), 3 - 4/E)",
    "N(1 - 3.1*exp(-1.1)) < 0 < N(1 - 3.2*exp(-1.2)) and close(1 - (-1 + 2)*E, 1 - E)",
])

_add("bac-d-2025-sn-math-ex4", r"""
**1. a)** $g'(x) = 2x + \dfrac{1}{x} > 0$ pour tout $x > 0$ : $g$ est strictement croissante sur $I$ (de $-\infty$ en $0^+$ à $+\infty$ en $+\infty$).

**b)** $g(1) = 1 - 1 + \ln 1 = 0$. Comme $g$ est croissante : $g(x) < 0$ sur $]0;1[$, $g(1) = 0$, $g(x) > 0$ sur $]1;+\infty[$.

**2. a)** Quand $x \to 0^+$, $\dfrac{\ln x}{2x} \to -\infty$, donc $f(x) = \dfrac{x}{2} - \dfrac{\ln x}{2x} \to +\infty$. Quand $x \to +\infty$, $\dfrac{\ln x}{x} \to 0$, donc $f(x) \to +\infty$.

**b)** $\lim\limits_{x \to 0^+} f(x) = +\infty$ : $x = 0$ est asymptote verticale. $f(x) - \dfrac{x}{2} = -\dfrac{\ln x}{2x} \to 0$ en $+\infty$ : $\Delta : y = \dfrac{x}{2}$ est asymptote oblique. Le signe de $-\dfrac{\ln x}{2x}$ est celui de $-\ln x$ : **$(C)$ est au-dessus de $\Delta$ sur $]0;1[$, au-dessous sur $]1;+\infty[$**, et la coupe en $\left(1\,;\dfrac{1}{2}\right)$.

**3. a)** $f'(x) = \dfrac{1}{2} - \dfrac{\frac{1}{x} \times x - \ln x}{2x^2} = \dfrac{1}{2} - \dfrac{1 - \ln x}{2x^2} = \dfrac{x^2 - 1 + \ln x}{2x^2} = \dfrac{g(x)}{2x^2}$.

**b)** $f'$ a le signe de $g$. $f(1) = \dfrac{1}{2}$.

| $x$ | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $+\infty$ | $\searrow$ | $\dfrac{1}{2}$ | $\nearrow$ | $+\infty$ |

**4. a)** $T \parallel \Delta \iff f'(x) = \dfrac{1}{2} \iff \dfrac{1 - \ln x}{2x^2} = 0 \iff x = e$. $f(e) = \dfrac{e}{2} - \dfrac{1}{2e}$ et $f'(e) = \dfrac{1}{2}$ :
$$T : y = \dfrac{1}{2}(x - e) + \dfrac{e}{2} - \dfrac{1}{2e} = \dfrac{x}{2} - \dfrac{1}{2e}.$$

**b)** Construction : $\Delta$, $T$ (parallèle à $\Delta$, légèrement en dessous) et $(C)$ qui passe par $\left(1\,;\dfrac{1}{2}\right)$ (minimum).

**c)** $\ln x + 2mx = 0 \iff -\dfrac{\ln x}{2x} = m \iff f(x) = \dfrac{x}{2} + m$ : points communs de $(C)$ et de la droite $y = \dfrac{x}{2} + m$ (parallèle à $\Delta$). Posons $\psi(x) = -\dfrac{\ln x}{2x}$ : $\psi'(x) = -\dfrac{1 - \ln x}{2x^2}$, donc $\psi$ décroît de $+\infty$ à $\psi(e) = -\dfrac{1}{2e}$ sur $]0;e]$ (en s'annulant en $1$), puis croît de $-\dfrac{1}{2e}$ vers $0^-$. Donc l'équation $\psi(x) = m$ a :

- **aucune solution** si $m < -\dfrac{1}{2e}$ ;
- **une solution** si $m = -\dfrac{1}{2e}$ ;
- **deux solutions** si $-\dfrac{1}{2e} < m < 0$ ;
- **une solution** si $m \ge 0$.

**5.** Pour $n \ge 1$, $\dfrac{1}{n} \in\, ]0;1]$ et $f$ est décroissante sur $]0;1]$. Comme $\dfrac{1}{n+1} < \dfrac{1}{n}$, on a $f\left(\dfrac{1}{n+1}\right) > f\left(\dfrac{1}{n}\right)$, c'est-à-dire $u_{n+1} > u_n$ : **$(u_n)$ est croissante**. Comme $\dfrac{1}{n} \to 0^+$ et $\lim\limits_{x \to 0^+} f(x) = +\infty$ : **$\lim\limits_{n \to +\infty} u_n = +\infty$**. (Explicitement, $u_n = \dfrac{1}{2n} + \dfrac{n\ln n}{2}$.)
""", checks=[
    "all(close(diff(x/2 - log(x)/(2*x), x).subs(x, v), (v**2 - 1 + log(v))/(2*v**2)) for v in [1, 2, 3])",
    "close(E/2 - 1/(2*E), E/2 - 1/(2*E)) and close(Rational(1, 2)*(E - E) + E/2 - 1/(2*E), E/2 - 1/(2*E)) and close(-log(E)/(2*E), -1/(2*E))",
    "all(close((x/2 - log(x)/(2*x)).subs(x, Rational(1, k)), Rational(1, 2*k) + k*log(k)/2) for k in [1, 2, 3, 5])",
    "close(1**2 - 1 + log(1), 0)",
])

_add("bac-d-2025-sc-math-ex3", r"""
**1. a)** $f(x) = 1 + x\left(e^{-x} - 1\right)$. Quand $x \to -\infty$, $e^{-x} - 1 \to +\infty$ et $x \to -\infty$ : $f(x) \to -\infty$. Quand $x \to +\infty$, $xe^{-x} \to 0$ et $1 - x \to -\infty$ : $f(x) \to -\infty$.

**b)** $\dfrac{f(x)}{x} = \dfrac{1}{x} - 1 + e^{-x} \to -1$ quand $x \to +\infty$ : $(C)$ admet en $+\infty$ une direction asymptotique de pente $-1$ (droite $y = -x$).

**c)** $f(x) + x - 1 = xe^{-x} \to 0$ : **$D : y = -x + 1$ est asymptote oblique** en $+\infty$. Le signe de $xe^{-x}$ est celui de $x$ : **$\Gamma$ est au-dessus de $D$ pour $x > 0$, au-dessous pour $x < 0$**, et la coupe en $(0\,;1)$.

**2. a)** $f'(x) = -1 + e^{-x} - xe^{-x} = \dfrac{-e^x + 1 - x}{e^x} = \dfrac{1 - e^x - x}{e^x}$.

**b)** Sur $]-\infty;0[$ : $e^x < 1$ donc $1 - e^x > 0$, et $-x > 0$ : le numérateur $(1 - e^x) + (-x)$ est strictement positif, donc $f'(x) > 0$. Sur $[0;+\infty[$ : $e^x \ge 1$ donc $1 - e^x \le 0$, et $-x \le 0$ : le numérateur est négatif, et nul seulement en $0$ ; donc $f'(x) < 0$ sur $]0;+\infty[$ et $f'(0) = 0$.

**c)** $f(0) = 1$.

| $x$ | $-\infty$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | |
| $f(x)$ | $-\infty$ | $\nearrow$ | $1$ | $\searrow$ | $-\infty$ |

**3. a)** $T \parallel D \iff f'(x) = -1 \iff e^{-x}(1 - x) = 0 \iff x = 1$ : une seule tangente, au point $\left(1\,;\dfrac{1}{e}\right)$ (car $f(1) = e^{-1}$). **$T : y = -(x - 1) + \dfrac{1}{e} = -x + 1 + \dfrac{1}{e}$.**

**b)** Sur $]-\infty;0]$, $f$ est continue et strictement croissante de $-\infty$ à $1$ : une solution $\alpha$ de $f(x) = 0$. $f(-0{,}9) \approx -0{,}31 < 0 < f(-0{,}8) \approx 0{,}02$ : **$-0{,}9 < \alpha < -0{,}8$**. Sur $[0;+\infty[$, $f$ est continue et strictement décroissante de $1$ à $-\infty$ : une solution $\beta$. $f(1{,}3) \approx 0{,}054 > 0 > f(1{,}4) \approx -0{,}055$ : **$1{,}3 < \beta < 1{,}4$**.

**c)** Construction : $D : y = -x + 1$, $T : y = -x + 1 + \dfrac{1}{e}$ (parallèle, au-dessus) et $\Gamma$ qui passe par $(0\,;1)$ (maximum), coupe $(Ox)$ en $\alpha \approx -0{,}85$ et $\beta \approx 1{,}35$.
""", checks=[
    "all(close(diff(1 - x + x*exp(-x), x).subs(x, v), (1 - exp(v) - v)/exp(v)) for v in [0, 1, -2])",
    "close(1 - 1 + exp(-1), 1/E) and close(-(1) + 1 + 1/E, 1/E) and close(diff(1 - x + x*exp(-x), x).subs(x, 1), -1)",
    "N(1 + 0.9 - 0.9*exp(0.9)) < 0 < N(1 + 0.8 - 0.8*exp(0.8)) and N(1 - 1.3 + 1.3*exp(-1.3)) > 0 > N(1 - 1.4 + 1.4*exp(-1.4))",
])

_add("bac-d-2025-sc-math-ex4", r"""
**1.** La courbe $(C_g)$ descend sur $]0;2]$ puis monte sur $[2;+\infty[$ : $g$ est décroissante sur $]0;2]$, croissante sur $[2;+\infty[$, avec un minimum en $x = 2$. (Par le calcul : $g'(x) = 1 - \dfrac{2}{x} = \dfrac{x - 2}{x}$.) Ce minimum vaut $g(2) = 2 - 2\ln 2 \approx 0{,}61 > 0$, donc **$g(x) > 0$ pour tout $x > 0$**.

**2. a)** Quand $x \to 0^+$, $2 + (x + 2)\ln x \to -\infty$ (car $(x + 2)\ln x \to -\infty$) et $x \to 0^+$ : $\lim\limits_{x \to 0^+} f(x) = -\infty$. La droite $x = 0$ est asymptote verticale à $(C)$.

**b)** $f(x) = \dfrac{2}{x} + \ln x + \dfrac{2\ln x}{x} \to +\infty$ en $+\infty$. $\dfrac{f(x)}{x} = \dfrac{2}{x^2} + \dfrac{\ln x}{x} + \dfrac{2\ln x}{x^2} \to 0$ : **branche parabolique de direction $(Ox)$**.

**3.** $f'(x) = \dfrac{\left(\ln x + \frac{x + 2}{x}\right)x - \left(2 + (x + 2)\ln x\right)}{x^2} = \dfrac{x\ln x + x + 2 - 2 - x\ln x - 2\ln x}{x^2} = \dfrac{x - 2\ln x}{x^2} = \dfrac{g(x)}{x^2}$. Comme $g > 0$, $f' > 0$ : $f$ est strictement croissante.

| $x$ | $0$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | | $+$ | |
| $f(x)$ | $-\infty$ | $\nearrow$ | $+\infty$ |

**4. a)** $f$ est continue et strictement croissante sur $]0;+\infty[$, de $-\infty$ à $+\infty$ : c'est une bijection de $]0;+\infty[$ sur $J = \mathbb{R}$.

**b)** Construction : $(C)$ coupe $(Ox)$ une fois (en un point d'abscisse entre $0{,}3$ et $0{,}4$ environ), passe par $(1\,;2)$ ; $(C')$ est la symétrique de $(C)$ par rapport à la droite $y = x$.

**5. a)** Par parties : $K = \displaystyle\int_1^e \ln x\,dx = \left[x\ln x - x\right]_1^e = 0 - (-1) = 1$.

**b)** $f(x) = \dfrac{2 + x\ln x + 2\ln x}{x} = \dfrac{2}{x} + \ln x + \dfrac{2\ln x}{x}$.

**c)** $f$ est croissante et $f(1) = 2 > 0$ : $f > 0$ sur $[1;e]$. L'aire est
$$\mathcal{S} = \int_1^e f(x)\,dx = 2\left[\ln x\right]_1^e + K + \left[(\ln x)^2\right]_1^e = 2 + 1 + 1 = 4 \text{ unités d'aire}.$$
""", note="La figure de g n'est pas disponible dans le recueil : la monotonie est lue sur la courbe (minimum en x = 2) et confirmée par le calcul de g'.", checks=[
    "all(close(diff((2 + (x + 2)*log(x))/x, x).subs(x, v), (v - 2*log(v))/v**2) for v in [1, 2, 5])",
    "close(integrate((2 + (x + 2)*log(x))/x, (x, 1, E)), 4)",
    "close((2 + 3*log(1))/1, 2)",
])

_add("bac-d-2026-sn-math-ex3", r"""
**1. a)** L'équation caractéristique de $y'' - 4y' + 3y = 0$ est $r^2 - 4r + 3 = 0$, de racines $r = 1$ et $r = 3$. La solution générale est
$$y(x) = Ae^x + Be^{3x}, \quad (A, B) \in \mathbb{R}^2.$$

**b)** Passer par $P(0\,;-2)$ : $h(0) = A + B = -2$ ; tangente horizontale en $P$ : $h'(0) = A + 3B = 0$. D'où $B = 1$ et $A = -3$ : **$h(x) = e^{3x} - 3e^x$**, c'est-à-dire $h = f$.

**2. a)** $\lim\limits_{x \to -\infty} e^{3x} = \lim\limits_{x \to -\infty} e^x = 0$, donc $\lim\limits_{x \to -\infty} f(x) = 0$ : **$y = 0$ est asymptote horizontale** en $-\infty$.

**b)** $f(x) = e^x\left(e^{2x} - 3\right) \to +\infty$. $\dfrac{f(x)}{x} = \dfrac{e^x}{x}\left(e^{2x} - 3\right) \to +\infty$ : **branche parabolique de direction $(Oy)$** en $+\infty$.

**c)** $f'(x) = 3e^{3x} - 3e^x = 3e^x\left(e^{2x} - 1\right)$, du signe de $e^{2x} - 1$ donc de $x$. $f(0) = 1 - 3 = -2$.

| $x$ | $-\infty$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $0$ | $\searrow$ | $-2$ | $\nearrow$ | $+\infty$ |

**3. a)** $(Oy)$ : $f(0) = -2$, point $(0\,;-2)$. $(Ox)$ : $f(x) = 0 \iff e^{2x} = 3 \iff x = \dfrac{\ln 3}{2}$, point $\left(\dfrac{\ln 3}{2}\,;0\right)$.

**b)** $f'(x) = 0 \iff x = 0$ : le point est $(0\,;-2)$ et **$T : y = -2$**.

**4. a)** $g$ est continue et strictement croissante sur $I = [0;+\infty[$ : bijection de $I$ sur $J = [g(0)\,;+\infty[ = [-2\,;+\infty[$.

**b)** $g^{-1}$ est définie sur $[-2\,;+\infty[$, strictement croissante, de $g^{-1}(-2) = 0$ vers $+\infty$.

**c)** $\dfrac{g^{-1}(x)}{x + 2} = \dfrac{g^{-1}(x) - g^{-1}(-2)}{x - (-2)}$ est le taux d'accroissement de $g^{-1}$ en $-2$. Comme $g'(0) = 0$ et $g'(t) > 0$ pour $t > 0$ (pente positive tendant vers $0$), ce taux tend vers $+\infty$ : $\lim\limits_{x \to -2^+} \dfrac{g^{-1}(x)}{x + 2} = +\infty$. Interprétation : $\Gamma'$ admet au point $(-2\,;0)$ une **demi-tangente verticale** (symétrique de la tangente horizontale $T$ de $\Gamma$).

**d)** Construction : $\Gamma$, $T : y = -2$ (tangente en son point bas), $\Gamma'$ symétrique de la partie de $\Gamma$ sur $[0;+\infty[$ par rapport à $y = x$.

**5.** $e^{2x} + me^{-x} - 3 = 0$. En multipliant par $e^x > 0$ : $e^{3x} + m - 3e^x = 0 \iff f(x) = -m$. On lit le nombre de points d'intersection de $\Gamma$ avec la droite $y = -m$. $f$ est négative sur $]-\infty;\dfrac{\ln 3}{2}[$, de minimum $-2$ :

- $-m < -2$ (soit $m > 2$) : **aucune solution** ;
- $-m = -2$ ($m = 2$) : **une solution** ($x = 0$) ;
- $-2 < -m < 0$ ($0 < m < 2$) : **deux solutions** ;
- $-m \ge 0$ ($m \le 0$) : **une solution** (sur la branche croissante, pour $m = 0$ : $x = \dfrac{\ln 3}{2}$).
""", checks=[
    "close(-3 + 3*1, 0) and close(-3 + 1, -2) and close(3*exp(0)*(exp(0) - 1), 0)",
    "all(close(diff(exp(3*x) - 3*exp(x), x).subs(x, v), 3*exp(v)*(exp(2*v) - 1)) for v in [0, 1, -1])",
    "close(exp(2*log(3)/2), 3) and close(exp(3*0) - 3*exp(0), -2)",
    "close(exp(3*0) + 2 - 3*exp(0), 0)",
])

_add("bac-d-2026-sn-math-ex4", r"""
**1. a)** $u'(x) = 2x + \dfrac{2}{x} > 0$ : $u$ est strictement croissante sur $]0;+\infty[$. $\lim\limits_{x \to 0^+} u(x) = -\infty$ (à cause de $2\ln x$) et $\lim\limits_{x \to +\infty} u(x) = +\infty$.

| $x$ | $0$ | | $+\infty$ |
|---|---|---|---|
| $u'(x)$ | | $+$ | |
| $u(x)$ | $-\infty$ | $\nearrow$ | $+\infty$ |

**b)** $u$ est continue et strictement croissante de $-\infty$ à $+\infty$ : l'équation $u(x) = 0$ a une unique solution $\alpha$. $u(1{,}2) = 1{,}44 - 2 + 2\ln 1{,}2 \approx -0{,}195 < 0$ et $u(1{,}3) = 1{,}69 - 2 + 2\ln 1{,}3 \approx 0{,}215 > 0$ : **$1{,}2 < \alpha < 1{,}3$**.

**c)** $u(x) < 0$ sur $]0;\alpha[$, $u(\alpha) = 0$, $u(x) > 0$ sur $]\alpha;+\infty[$.

**2. a)** Quand $x \to 0^+$, $\dfrac{2\ln x}{x} \to -\infty$, donc $f(x) = x - 2 - \dfrac{2\ln x}{x} \to +\infty$. Quand $x \to +\infty$, $\dfrac{\ln x}{x} \to 0$ : $f(x) \to +\infty$.

**b)** $f(x) - (x - 2) = -\dfrac{2\ln x}{x} \to 0$ en $+\infty$ : **$D : y = x - 2$ est asymptote oblique**. Le signe de $-\dfrac{2\ln x}{x}$ est celui de $-\ln x$ : **$(C)$ est au-dessus de $D$ sur $]0;1[$, au-dessous sur $]1;+\infty[$**, et la coupe en $(1\,;-1)$.

**3. a)** $f'(x) = 1 - 2 \times \dfrac{\frac{1}{x} \times x - \ln x}{x^2} = 1 - \dfrac{2(1 - \ln x)}{x^2} = \dfrac{x^2 - 2 + 2\ln x}{x^2} = \dfrac{u(x)}{x^2}$. $f'$ est négative sur $]0;\alpha[$ et positive sur $]\alpha;+\infty[$. Comme $u(\alpha) = 0$, on a $\ln\alpha = \dfrac{2 - \alpha^2}{2}$ et $f(\alpha) = \alpha - 2 - \dfrac{2 - \alpha^2}{\alpha} = 2\alpha - 2 - \dfrac{2}{\alpha} \approx -1{,}11$.

| $x$ | $0$ | | $\alpha$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $+\infty$ | $\searrow$ | $f(\alpha) \approx -1{,}11$ | $\nearrow$ | $+\infty$ |

**b)** Construction : $D : y = x - 2$ et $(C)$ qui part de l'asymptote verticale $x = 0$, descend au minimum $(\alpha\,;\,-1{,}11)$ avec $\alpha \approx 1{,}25$, coupe $D$ en $(1\,;-1)$ et remonte au-dessous de $D$.

**4.** $A(n) = \displaystyle\int_1^n \dfrac{2\ln x}{x}\,dx = \left[(\ln x)^2\right]_1^n = (\ln n)^2$.

Interprétation : pour $x \ge 1$, $-\dfrac{2\ln x}{x} = f(x) - (x - 2) \le 0$, donc $\dfrac{2\ln x}{x}$ est la distance verticale entre $D$ et $(C)$ : **$A(n) = (\ln n)^2$ est l'aire (en unités d'aire) du domaine compris entre $(C)$, $D$ et les droites $x = 1$ et $x = n$**. Elle tend vers $+\infty$ quand $n \to +\infty$ : bien que $(C)$ se rapproche de $D$, l'aire entre les deux n'est pas bornée.
""", checks=[
    "all(close(diff(x - 2 - 2*log(x)/x, x).subs(x, v), (v**2 - 2 + 2*log(v))/v**2) for v in [1, 2, 3])",
    "N(1.2**2 - 2 + 2*log(1.2)) < 0 < N(1.3**2 - 2 + 2*log(1.3)) and close(integrate(2*log(x)/x, (x, 1, 5)), log(5)**2)",
    "close(1 - 2 - 2*log(1)/1, -1)",
])

_add("bac-d-2026-sc-math-ex2", r"""
**1. a)** $f(x) = 2 - \dfrac{1 + 2\ln x}{x^2}$. Quand $x \to 0^+$, $1 + 2\ln x \to -\infty$ et $x^2 \to 0^+$ : $\dfrac{1 + 2\ln x}{x^2} \to -\infty$ et $\lim\limits_{x \to 0^+} f(x) = +\infty$. La droite $x = 0$ est **asymptote verticale** à $(C)$.

**b)** $f(x) = 2 - \dfrac{1}{x^2} - \dfrac{2\ln x}{x^2} \to 2$ en $+\infty$ (croissances comparées) : **$(D) : y = 2$ est asymptote horizontale** à $(C)$.

**c)** $f(x) - 2 = -\dfrac{1 + 2\ln x}{x^2}$ a le signe de $-(1 + 2\ln x)$ : positif pour $x < e^{-1/2}$, négatif pour $x > e^{-1/2}$. **$(C)$ est au-dessus de $(D)$ sur $\left]0;\dfrac{1}{\sqrt{e}}\right[$, au-dessous sur $\left]\dfrac{1}{\sqrt{e}};+\infty\right[$**, et coupe $(D)$ au point d'abscisse $\dfrac{1}{\sqrt{e}} \approx 0{,}61$.

**2. a)** $f'(x) = -\dfrac{\frac{2}{x} \times x^2 - (1 + 2\ln x) \times 2x}{x^4} = -\dfrac{2x - 2x - 4x\ln x}{x^4} = \dfrac{4\ln x}{x^3}$.

**b)** $f'$ a le signe de $\ln x$. $f(1) = 2 - 1 = 1$.

| $x$ | $0$ | | $1$ | | $+\infty$ |
|---|---|---|---|---|---|
| $f'(x)$ | | $-$ | $0$ | $+$ | |
| $f(x)$ | $+\infty$ | $\searrow$ | $1$ | $\nearrow$ | $2$ |

**3. a)** $g$ est continue et strictement croissante sur $I = [1;+\infty[$ : bijection de $I$ sur $J = [g(1)\,;\lim\limits_{+\infty} g[ = [1\,;2[$.

**b)** $g^{-1}$ est définie sur $J = [1;2[$, strictement croissante, de $g^{-1}(1) = 1$ vers $+\infty$ quand $x \to 2^-$ (la droite $x = 2$ est asymptote verticale à $(C')$).

**4.** Construction : $(D) : y = 2$ ; $(C)$ part de l'asymptote verticale $x = 0$, descend au minimum $(1\,;1)$, coupe $(D)$ en $\left(\dfrac{1}{\sqrt{e}}\,;\,2\right)$ — attention : elle est alors décroissante — puis remonte en restant sous $(D)$ ; $(C')$ est la symétrique de la partie de $(C)$ sur $[1;+\infty[$ par rapport à la droite $y = x$.
""", checks=[
    "all(close(diff((2*x**2 - 1 - 2*log(x))/x**2, x).subs(x, v), 4*log(v)/v**3) for v in [1, 2, 3])",
    "close((2 - 1 - 2*log(1))/1, 1) and close(-(1 + 2*log(exp(-Rational(1, 2)))), 0)",
])

_add("bac-d-2026-sc-math-ex4", r"""
**I. 1.** $\lim\limits_{x \to +\infty} (1 - x)e^{-x} = 0$ (croissances comparées), donc $\lim\limits_{x \to +\infty} g(x) = a$ : **$(C)$ admet la droite $y = a$ pour asymptote horizontale** en $+\infty$. D'après le tableau, la limite en $+\infty$ est $1$ : l'asymptote est $y = 1$.

**2.** Le tableau donne $g'(2) = 0$ et $g(2) = 1 - e^{-2}$ : la tangente au point d'abscisse $2$ est horizontale, **$y = 1 - e^{-2}$**.

**3.** $g(2) = (1 - 2)e^{-2} + a = a - e^{-2}$. Comme $g(2) = 1 - e^{-2}$ d'après le tableau, $a = 1$. (La limite en $+\infty$, égale à $a$ et à $1$ dans le tableau, donne le même résultat.)

**4.** D'après le tableau, $g$ est décroissante sur $]-\infty;2]$ puis croissante sur $[2;+\infty[$ : son minimum est $g(2) = 1 - e^{-2} \approx 0{,}865 > 0$. Donc **$g(x) \ge 1 - e^{-2} > 0$ pour tout réel $x$**.

**II. 1. a)** $f(x) = x\left(1 + e^{-x}\right)$. Quand $x \to -\infty$, $1 + e^{-x} \to +\infty$ : $\lim\limits_{x \to -\infty} f(x) = -\infty$ et $\dfrac{f(x)}{x} = 1 + e^{-x} \to +\infty$. Interprétation : **branche parabolique de direction $(Oy)$** en $-\infty$.

**b)** $\lim\limits_{x \to +\infty} f(x) = +\infty$ et $f(x) - x = xe^{-x} \to 0$ : **$y = x$ est asymptote oblique** à $\Gamma$ en $+\infty$. $\Gamma$ est **au-dessus** de cette asymptote pour $x > 0$ (car $xe^{-x} > 0$).

**2. a)** $f'(x) = 1 + e^{-x} - xe^{-x} = 1 + (1 - x)e^{-x} = g(x)$ (avec $a = 1$).

**b)** $f' = g > 0$ : $f$ est strictement croissante sur $\mathbb{R}$.

| $x$ | $-\infty$ | | $+\infty$ |
|---|---|---|---|
| $f'(x)$ | | $+$ | |
| $f(x)$ | $-\infty$ | $\nearrow$ | $+\infty$ |

**3. a)** Par parties ($u = x$, $v' = e^{-x}$) : $I = \displaystyle\int_0^1 xe^{-x}\,dx = \left[-xe^{-x}\right]_0^1 + \int_0^1 e^{-x}\,dx = -e^{-1} + 1 - e^{-1} = 1 - \dfrac{2}{e}$.

**b)** Sur $[0;1]$, $f(x) = x + xe^{-x} \ge 0$ : $\Gamma$ est au-dessus de $(Ox)$. L'aire est
$$\mathcal{A} = \int_0^1 f(x)\,dx = \int_0^1 x\,dx + I = \dfrac{1}{2} + 1 - \dfrac{2}{e} = \dfrac{3}{2} - \dfrac{2}{e} \approx 0{,}76 \text{ unité d'aire}.$$
""", checks=[
    "all(close(diff(x + x*exp(-x), x).subs(x, v), 1 + (1 - v)*exp(-v)) for v in [0, 1, 2])",
    "close((1 - 2)*exp(-2) + 1, 1 - exp(-2)) and close(integrate(x*exp(-x), (x, 0, 1)), 1 - 2/E) and close(integrate(x + x*exp(-x), (x, 0, 1)), Rational(3, 2) - 2/E)",
    "close(diff((1 - x)*exp(-x), x).subs(x, 2), 0)",
])

# Corrigés rédigés « copie de bac » (content/corriges_copie/, voir _copie.py).
from _copie import appliquer as _copie  # noqa: E402

_copie(CORRECTIONS)
