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
    "close(expand((z - (-1 + 3*I))*(z**2 - (3 + I)*z + 4)), z**3 - (2 + 4*I)*z**2 - (2 - 8*I)*z + 4 - 12*I)",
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
$$S = \{3\,;\ -i\,;\ -1 + 2i\} = \{z_C\,;\ z_B\,;\ z_A\}.$$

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
