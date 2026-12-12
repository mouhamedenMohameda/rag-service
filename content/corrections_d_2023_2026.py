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
    "close(exp(-2)*exp(Rational(1, 2)**(-0 - 1 + 1)) , exp(-2)*exp(1)) and close(exp(-2)*exp(Rational(1, 2)**0), exp(-1))",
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

**2)** $V_2 = \ln(U_2) = \ln\left(\dfrac{2}{3}\right)^2 = 2\ln\dfrac{2}{3} = 2(\ln 2 - \ln 3)$. **Réponse B.**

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
