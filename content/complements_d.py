"""Maths série D 2015-2024 : exercices hors log/exp et complexes (probabilités,
suites, équations différentielles, statistiques, lecture graphique).

Énoncés retranscrits depuis les PDF officiels (drive_archive/annals/Sujets
corrigés math/bac d/), lus sur l'image de chaque page, en remplacement du
texte OCR en base. Corrections rédigées puis contrôlées :
  - calculs refaits par calcul formel (sympy) — voir CHECKS ;
  - réponses comparées au corrigé des annales D 2010-2026 ;
  - contrôle automatique (scripts/check_content.py) : 0 erreur.

Chargé par load_enonces.py puis load_corrections.py ; un exercice validé par
l'admin n'est jamais modifié.
"""

ENONCES: dict[str, dict] = {}
CORRECTIONS: dict[str, dict] = {}
CHECKS: dict[str, list[str]] = {}

PROBA = "Probabilités"
SUITES = "Suites numériques"
EQDIFF = "Équations différentielles"
FONC = "Fonctions numériques (Limites et Continuité)"
LOGEXP = "Fonctions Logarithmes et Exponentielles"
STATS = "Statistiques double"


def _add(eid: str, chapitre: str, enonce: str, correction: str, chapitres: list[str] | None = None,
         note: str = "", checks: list[str] | None = None) -> None:
    assert eid not in ENONCES, eid
    ENONCES[eid] = {"chapitre": chapitre, "chapitres": [chapitre] + [c for c in (chapitres or []) if c != chapitre],
                    "enonce": enonce.strip(), "note": note, "replace_ocr": True}
    CORRECTIONS[eid] = {"enonce": enonce.strip(), "correction": correction.strip() + "\n", "note": note}
    CHECKS[eid] = list(checks or [])


# ═══════════════════════════════════ 2015 — session normale ═══════════════════

_add("bac-d-2015-sn-math-ex1", PROBA, r"""
**Exercice 1 (3 points)**

Une usine fabrique une série de montres. Au cours de la fabrication peuvent apparaître deux types de défauts, désignés par **a** et **b**. On a constaté que $6\,\%$ des montres fabriquées présentent le défaut **a** (et peut-être aussi le défaut **b**), $5\,\%$ le défaut **b** (et peut-être aussi le défaut **a**) et $2\,\%$ présentent simultanément les défauts **a** et **b**.

Une montre est tirée au hasard dans la production. On définit les évènements suivants :

$A$ : « la montre tirée présente le défaut **a** » ;

$B$ : « la montre tirée présente le défaut **b** » ;

$C$ : « la montre tirée ne présente aucun des deux défauts » ;

$D$ : « la montre tirée présente un et un seul des deux défauts ».

Parmi les réponses proposées pour chaque question ci-après, une seule réponse est exacte.

| N° | Question | Réponse A | Réponse B | Réponse C |
|---|---|---|---|---|
| 1 | La probabilité $p(A)$ est : | $0{,}6$ | $0{,}06$ | $6$ |
| 2 | La probabilité $p(C)$ est : | $0{,}91$ | $0{,}89$ | $0{,}87$ |
| 3 | La probabilité $p(D)$ est : | $0{,}05$ | $0{,}07$ | $0{,}98$ |
| 4 | La probabilité $p_B(A)$ est : | $0{,}4$ | $0{,}04$ | $0{,}3$ |
| 5 | La probabilité $p_{\overline{A}}(B)$ est : | $\dfrac{3}{96}$ | $\dfrac{91}{94}$ | $\dfrac{3}{94}$ |
| 6 | La probabilité $p_D(A)$ est : | $\dfrac{3}{7}$ | $\dfrac{4}{7}$ | $\dfrac{6}{7}$ |

Recopie sur la feuille de réponse et complète le tableau ci-dessous en choisissant la bonne réponse. Aucune justification n'est demandée.

| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | | | | | | |
""", r"""
| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | B | A | B | A | C | B |

Données : $p(A) = 0{,}06$, $p(B) = 0{,}05$, $p(A \cap B) = 0{,}02$.

**1)** $6\,\%$ des montres ont le défaut **a** : $p(A) = 0{,}06$. **Réponse B.**

**2)** $C = \overline{A \cup B}$ et $p(A \cup B) = p(A) + p(B) - p(A \cap B) = 0{,}06 + 0{,}05 - 0{,}02 = 0{,}09$, donc $p(C) = 1 - 0{,}09 = 0{,}91$. **Réponse A.**

**3)** « Un et un seul défaut » : on retire de $A \cup B$ les montres qui ont les deux défauts, $p(D) = p(A \cup B) - p(A \cap B) = 0{,}09 - 0{,}02 = 0{,}07$. **Réponse B.**

**4)** $p_B(A) = \dfrac{p(A \cap B)}{p(B)} = \dfrac{0{,}02}{0{,}05} = 0{,}4$. **Réponse A.**

**5)** $p(\overline{A} \cap B) = p(B) - p(A \cap B) = 0{,}03$ et $p(\overline{A}) = 0{,}94$, donc $p_{\overline{A}}(B) = \dfrac{0{,}03}{0{,}94} = \dfrac{3}{94}$. **Réponse C.**

**6)** $A \cap D$ : « défaut **a** mais pas **b** », de probabilité $p(A) - p(A \cap B) = 0{,}04$. Donc $p_D(A) = \dfrac{0{,}04}{0{,}07} = \dfrac{4}{7}$. **Réponse B.**
""", checks=[
    "close(1 - (Rational(6, 100) + Rational(5, 100) - Rational(2, 100)), Rational(91, 100))",
    "close(Rational(9, 100) - Rational(2, 100), Rational(7, 100)) and close(Rational(2, 5), Rational(2, 100)/Rational(5, 100))",
    "close(Rational(3, 100)/Rational(94, 100), Rational(3, 94)) and close(Rational(4, 100)/Rational(7, 100), Rational(4, 7))",
])


# ═══════════════════════════════════ 2015 — session complémentaire ════════════

_add("bac-d-2015-sc-math-ex1", SUITES, r"""
**Exercice 1 (3 points)**

On considère la suite $(U_n)$ définie pour tout $n \in \mathbb{N}$ par $U_n = \dfrac{5^n}{2^n}$.

Soit $S_n = U_0 + U_1 + U_2 + \dots + U_n$ et $V_n = \ln U_n$.

Parmi les réponses proposées pour chaque question ci-après, une seule réponse est exacte.

| N° | Question | Réponse A | Réponse B | Réponse C |
|---|---|---|---|---|
| 1 | La suite $(U_n)$ est : | Arithmétique | Géométrique | Ni l'une ni l'autre |
| 2 | La suite $(U_n)$ est : | Convergente vers $0$ | Convergente vers $\dfrac{5}{2}$ | Divergente |
| 3 | La suite $(U_n)$ est : | Croissante | Décroissante | Non monotone |
| 4 | La somme $S_n$ est égale à : | $S_n = \dfrac{3}{2}\left(1 - \left(\dfrac{5}{2}\right)^n\right)$ | $S_n = \dfrac{2}{3}\left(\left(\dfrac{5}{2}\right)^{n+1} - 1\right)$ | $S_n = \dfrac{1 + \left(\frac{5}{2}\right)^n}{\frac{3}{2}}$ |
| 5 | Le plus petit entier naturel $n$ tel que $U_n \ge 2015$ est : | $n = 8$ | $n = 9$ | $n = 10$ |
| 6 | La suite $(V_n)$ est : | Arithmétique | Géométrique | Ni l'une ni l'autre |

Recopie sur la feuille de réponse et complète le tableau ci-dessous en choisissant la bonne réponse. Aucune justification n'est demandée.

| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | | | | | | |
""", r"""
| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | B | C | A | B | B | A |

**1)** $U_n = \left(\dfrac{5}{2}\right)^n$, donc $U_{n+1} = \dfrac{5}{2}U_n$ : $(U_n)$ est **géométrique** de raison $q = \dfrac{5}{2}$ et de premier terme $U_0 = 1$. **Réponse B.**

**2)** $q = \dfrac{5}{2} > 1$ et $U_0 > 0$, donc $\lim\limits_{n \to +\infty} U_n = +\infty$ : la suite est **divergente**. **Réponse C.**

**3)** $U_{n+1} - U_n = \left(\dfrac{5}{2}\right)^n\left(\dfrac{5}{2} - 1\right) = \dfrac{3}{2}\left(\dfrac{5}{2}\right)^n > 0$ : la suite est **croissante**. **Réponse A.**

**4)** $S_n$ est la somme des $n + 1$ premiers termes d'une suite géométrique de raison $\dfrac{5}{2} \neq 1$ :
$$S_n = U_0 \times \dfrac{q^{n+1} - 1}{q - 1} = \dfrac{\left(\frac{5}{2}\right)^{n+1} - 1}{\frac{3}{2}} = \dfrac{2}{3}\left(\left(\dfrac{5}{2}\right)^{n+1} - 1\right).$$
**Réponse B.**

**5)** $U_n \ge 2015 \iff n\ln\dfrac{5}{2} \ge \ln 2015 \iff n \ge \dfrac{\ln 2015}{\ln 2{,}5} \approx 8{,}30$. Vérification : $2{,}5^8 \approx 1525{,}9 < 2015$ et $2{,}5^9 \approx 3814{,}7 \ge 2015$. Le plus petit entier est $n = 9$. **Réponse B.**

**6)** $V_n = \ln\left(\dfrac{5}{2}\right)^n = n\ln\dfrac{5}{2}$, donc $V_{n+1} - V_n = \ln\dfrac{5}{2}$ : $(V_n)$ est **arithmétique** de raison $\ln\dfrac{5}{2}$. **Réponse A.**
""", checks=[
    "all(close(sum(Rational(5, 2)**k for k in range(m + 1)), Rational(2, 3)*(Rational(5, 2)**(m + 1) - 1)) for m in range(6))",
    "Rational(5, 2)**8 < 2015 and Rational(5, 2)**9 >= 2015",
])


# ═══════════════════════════════════ 2016 — session normale ═══════════════════

_add("bac-d-2016-sn-math-ex1", PROBA, r"""
**Exercice 1 (3 points)**

Des études statistiques sur les examens de fin d'année universitaire ont montré que :

- $10\,\%$ d'une population estudiantine donnée possède un ordinateur ;
- la probabilité qu'un étudiant possédant un ordinateur réussisse est de $0{,}8$ ;
- la probabilité qu'un étudiant ne possédant pas un ordinateur réussisse est de $0{,}3$.

On choisit au hasard un étudiant dans cette population. On note $M$ l'évènement « l'étudiant choisi possède un ordinateur » et $R$ l'évènement « l'étudiant choisi réussit ».

Parmi les réponses proposées pour chaque question ci-après, une seule est exacte.

| N° | Question | Réponse A | Réponse B | Réponse C |
|---|---|---|---|---|
| 1 | La probabilité $p(M)$ est : | $0{,}6$ | $0{,}9$ | $0{,}1$ |
| 2 | La probabilité $p_M(R)$ est : | $0{,}8$ | $0{,}9$ | $0{,}7$ |
| 3 | La probabilité $p(M \cap R)$ est : | $0{,}09$ | $0{,}08$ | $0{,}07$ |
| 4 | La probabilité $p(\overline{M} \cap R)$ est : | $0{,}27$ | $0{,}29$ | $0{,}31$ |
| 5 | La probabilité $p(R)$ est : | $0{,}25$ | $0{,}35$ | $0{,}45$ |
| 6 | La probabilité $p_R(M)$ est : | $\dfrac{13}{35}$ | $\dfrac{11}{35}$ | $\dfrac{8}{35}$ |

Recopie sur la feuille de réponse et complète le tableau ci-dessous en choisissant la bonne réponse. Aucune justification n'est demandée.

| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | | | | | | |
""", r"""
| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | C | A | B | A | B | C |

Données : $p(M) = 0{,}1$, $p_M(R) = 0{,}8$, $p_{\overline{M}}(R) = 0{,}3$.

**1)** $10\,\%$ des étudiants ont un ordinateur : $p(M) = 0{,}1$. **Réponse C.**

**2)** C'est la probabilité de réussir sachant qu'on possède un ordinateur : $p_M(R) = 0{,}8$. **Réponse A.**

**3)** $p(M \cap R) = p(M) \times p_M(R) = 0{,}1 \times 0{,}8 = 0{,}08$. **Réponse B.**

**4)** $p(\overline{M} \cap R) = p(\overline{M}) \times p_{\overline{M}}(R) = 0{,}9 \times 0{,}3 = 0{,}27$. **Réponse A.**

**5)** Formule des probabilités totales : $p(R) = p(M \cap R) + p(\overline{M} \cap R) = 0{,}08 + 0{,}27 = 0{,}35$. **Réponse B.**

**6)** $p_R(M) = \dfrac{p(M \cap R)}{p(R)} = \dfrac{0{,}08}{0{,}35} = \dfrac{8}{35}$. **Réponse C.**
""", checks=[
    "close(Rational(1, 10)*Rational(8, 10) + Rational(9, 10)*Rational(3, 10), Rational(35, 100))",
    "close(Rational(8, 100)/Rational(35, 100), Rational(8, 35))",
])


# ═══════════════════════════════════ 2016 — session complémentaire ════════════

_add("bac-d-2016-sc-math-ex1", SUITES, r"""
**Exercice 1 (3 points)**

Pour chaque question, trois réponses sont proposées dont une seule est exacte.

| N° | Question | Réponse A | Réponse B | Réponse C |
|---|---|---|---|---|
| 1 | La suite de terme général $\left(\dfrac{e}{4}\right)^n$ est : | décroissante | croissante | divergente |
| 2 | Si, pour tout $n$ de $\mathbb{N}$, $\lvert u_n - 3 \rvert \le \left(\dfrac{1}{2}\right)^n$, alors : | $\lim\limits_{n \to +\infty} u_n = 0$ | $\lim\limits_{n \to +\infty} u_n = 3$ | $\lim\limits_{n \to +\infty} u_n = +\infty$ |
| 3 | Si $s = 1 + 2 + 2^2 + \dots + 2^{2015}$, alors : | $s = 2^{2015} + 1$ | $s = 1 - 2^{2016}$ | $s = 2^{2016} - 1$ |
| 4 | Si $(v_n)$ est une suite arithmétique de raison $r$ telle que $v_3 = 0$ et $v_5 = -6$, alors : | $r = -3$ et $v_0 = 8$ | $r = -2$ et $v_0 = -9$ | $r = -3$ et $v_0 = 9$ |
| 5 | Toute suite croissante et majorée est : | non bornée | convergente | divergente |
| 6 | Soit $(w_n)$ une suite définie sur $\mathbb{N}^*$ telle que $0 \le w_n \le \ln\left(1 + \dfrac{2}{n}\right)$, alors : | $\lim\limits_{n \to +\infty} w_n = 2$ | $\lim\limits_{n \to +\infty} w_n = 1$ | $\lim\limits_{n \to +\infty} w_n = 0$ |

Recopie sur la feuille de réponse et complète le tableau ci-dessous en choisissant la bonne réponse. Aucune justification n'est demandée.

| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | | | | | | |
""", r"""
| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | A | B | C | C | B | C |

**1)** $\left(\dfrac{e}{4}\right)^n$ est une suite géométrique de premier terme $1$ et de raison $q = \dfrac{e}{4} \approx 0{,}68$, avec $0 < q < 1$ : elle est **décroissante** (et converge vers $0$, elle n'est donc pas divergente). **Réponse A.**

**2)** $\lim\limits_{n \to +\infty} \left(\dfrac{1}{2}\right)^n = 0$ car $0 < \dfrac{1}{2} < 1$. Comme $0 \le \lvert u_n - 3 \rvert \le \left(\dfrac{1}{2}\right)^n$, le théorème des gendarmes donne $\lim\limits_{n \to +\infty} \lvert u_n - 3 \rvert = 0$, donc $\lim\limits_{n \to +\infty} u_n = 3$. **Réponse B.**

**3)** Somme de $2016$ termes d'une suite géométrique de premier terme $1$ et de raison $2$ : $s = \dfrac{2^{2016} - 1}{2 - 1} = 2^{2016} - 1$. **Réponse C.**

**4)** $v_5 = v_3 + 2r$, donc $-6 = 0 + 2r$ et $r = -3$. Puis $v_3 = v_0 + 3r$, donc $v_0 = v_3 - 3r = 0 + 9 = 9$. **Réponse C.**

**5)** Théorème : toute suite croissante et majorée est **convergente**. **Réponse B.**

**6)** $\lim\limits_{n \to +\infty} \left(1 + \dfrac{2}{n}\right) = 1$ et $\ln 1 = 0$, donc $\lim\limits_{n \to +\infty} \ln\left(1 + \dfrac{2}{n}\right) = 0$. Par le théorème des gendarmes, $\lim\limits_{n \to +\infty} w_n = 0$. **Réponse C.**
""", checks=[
    "E/4 < 1 and E/4 > 0",
    "sum(2**k for k in range(2016)) == 2**2016 - 1",
    "close(9 + 3*(-3), 0) and close(9 + 5*(-3), -6)",
])


# ═══════════════════════════════════ 2017 — session normale ═══════════════════

_add("bac-d-2017-sn-math-ex1", PROBA, r"""
**Exercice 1 (3 points)**

Le tableau ci-dessous donne les résultats d'une étude d'efficacité d'un vaccin, sur un groupe de $1000$ personnes.

| | Vaccinée | Non vaccinée | Total |
|---|---|---|---|
| Malade | $100$ | $150$ | $250$ |
| Non malade | $600$ | $150$ | $750$ |
| Total | $700$ | $300$ | $1000$ |

On choisit au hasard une personne de ce groupe, et on note $V$ l'évènement « la personne est vaccinée » et $M$ l'évènement « la personne est malade ».

Pour chacune des six questions suivantes, une seule des réponses proposées est correcte.

| N° | Question | Réponse A | Réponse B | Réponse C |
|---|---|---|---|---|
| 1 | La probabilité $p(V)$ est : | $0{,}7$ | $0{,}6$ | $0{,}1$ |
| 2 | La probabilité $p(M)$ est : | $0{,}1$ | $0{,}15$ | $0{,}25$ |
| 3 | La probabilité $p(V \cap M)$ est : | $0{,}1$ | $0{,}155$ | $0{,}85$ |
| 4 | La probabilité $p_V(M)$ est : | $\dfrac{7}{10}$ | $\dfrac{1}{4}$ | $\dfrac{1}{7}$ |

Le choix est répété, de façon indépendante, durant $10$ jours successifs, à raison d'une personne du groupe par jour. Soit $X$ la variable aléatoire égale au nombre de personnes à la fois malades et vaccinées choisies. Soit $E$ l'évènement « au moins une personne malade et vaccinée est choisie durant ces dix jours ».

| N° | Question | Réponse A | Réponse B | Réponse C |
|---|---|---|---|---|
| 5 | La probabilité $p(E)$ est : | $1 - (0{,}9)^{10}$ | $1 - (0{,}1)^{10}$ | $1 - (0{,}85)^{10}$ |
| 6 | L'espérance mathématique de $X$ est : | $1$ | $2$ | $3$ |

Recopie sur la feuille de réponse et complète le tableau ci-dessous en choisissant la bonne réponse. Aucune justification n'est demandée.

| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | | | | | | |
""", r"""
| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | A | C | A | C | A | A |

Le choix se fait au hasard parmi $1000$ personnes : chaque probabilité est un effectif divisé par $1000$.

**1)** $p(V) = \dfrac{700}{1000} = 0{,}7$. **Réponse A.**

**2)** $p(M) = \dfrac{250}{1000} = 0{,}25$. **Réponse C.**

**3)** $p(V \cap M) = \dfrac{100}{1000} = 0{,}1$. **Réponse A.**

**4)** $p_V(M) = \dfrac{p(V \cap M)}{p(V)} = \dfrac{100}{700} = \dfrac{1}{7}$. **Réponse C.**

**5)** Chaque jour, la probabilité de choisir une personne malade et vaccinée est $p = 0{,}1$, et les $10$ choix sont indépendants : $X$ suit la **loi binomiale** de paramètres $n = 10$ et $p = 0{,}1$. L'évènement contraire de $E$ est « aucune personne malade et vaccinée », de probabilité $(1 - 0{,}1)^{10} = 0{,}9^{10}$. Donc $p(E) = 1 - (0{,}9)^{10} \approx 0{,}65$. **Réponse A.**

**6)** $E(X) = np = 10 \times 0{,}1 = 1$. **Réponse A.**
""", checks=[
    "close(Rational(100, 700), Rational(1, 7))",
    "close(1 - binomial(10, 0)*Rational(9, 10)**10, 1 - Rational(9, 10)**10) and close(10*Rational(1, 10), 1)",
])


# ═══════════════════════════════════ 2017 — session complémentaire ════════════

_add("bac-d-2017-sc-math-ex1", SUITES, r"""
**Exercice 1 (3 points)**

On définit les suites numériques $(u_n)$, $(v_n)$ et $(w_n)$ pour tout $n \ge 1$ par $u_n = 2^n - 2n$, $v_n = 1 + \dfrac{u_n}{2n}$ et $w_n = \ln(n v_n)$. Soit $S_n = u_1 + u_2 + u_3 + \dots + u_n$ la somme des $n$ premiers termes de la suite $(u_n)$.

Parmi les réponses proposées pour chaque question ci-après, une seule est exacte.

| N° | Question | Réponse A | Réponse B | Réponse C |
|---|---|---|---|---|
| 1 | Le terme général de $(v_n)$ est : | $v_n = 1$ | $v_n = 2^n$ | $v_n = \dfrac{2^{n-1}}{n}$ |
| 2 | La suite $(u_n)$ est : | croissante | décroissante | constante |
| 3 | La valeur de $S_n$ est : | $S_n = 2^{n+1} - n^2 - n - 2$ | $S_n = 2^n - n^2 - n - 2$ | $S_n = 2^{n+1} - n^2 - n + 2$ |
| 4 | La suite $(v_n)$ est : | convergente | divergente | constante |
| 5 | La suite $(w_n)$ est : | arithmétique | géométrique | convergente |
| 6 | Si $e^{\ln 1 + \ln 2 + \ln 3 + \dots + \ln n} = 120$, alors la valeur de $n$ est : | $n = 3$ | $n = 4$ | $n = 5$ |

Recopie sur la feuille de réponse et complète le tableau ci-dessous en choisissant la bonne réponse. Aucune justification n'est demandée.

| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | | | | | | |
""", r"""
| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | C | A | A | B | A | C |

**1)** $v_n = 1 + \dfrac{2^n - 2n}{2n} = 1 + \dfrac{2^n}{2n} - 1 = \dfrac{2^n}{2n} = \dfrac{2^{n-1}}{n}$. **Réponse C.**

**2)** $u_{n+1} - u_n = 2^{n+1} - 2(n + 1) - 2^n + 2n = 2^n - 2 \ge 0$ pour $n \ge 1$ (nul seulement pour $n = 1$ : $u_1 = u_2 = 0$, puis $u_3 = 2$, $u_4 = 8$). La suite est **croissante**. **Réponse A.**

**3)** $S_n = (2 + 2^2 + \dots + 2^n) - 2(1 + 2 + \dots + n) = 2 \times \dfrac{2^n - 1}{2 - 1} - 2 \times \dfrac{n(n + 1)}{2} = 2^{n+1} - 2 - n^2 - n$.

Donc $S_n = 2^{n+1} - n^2 - n - 2$ (vérification : $S_1 = u_1 = 0$ et $2^2 - 1 - 1 - 2 = 0$). **Réponse A.**

**4)** $v_n = \dfrac{2^{n-1}}{n} = \dfrac{1}{2} \times \dfrac{2^n}{n}$ et, par croissances comparées, $\lim\limits_{n \to +\infty} \dfrac{2^n}{n} = +\infty$ (car $\dfrac{2^n}{n} = \dfrac{e^{n\ln 2}}{n}$). La suite $(v_n)$ est **divergente**. **Réponse B.**

**5)** $n v_n = 2^{n-1}$, donc $w_n = \ln 2^{n-1} = (n - 1)\ln 2$ et $w_{n+1} - w_n = \ln 2$ : $(w_n)$ est **arithmétique** de raison $\ln 2$ (elle tend vers $+\infty$, elle n'est pas convergente). **Réponse A.**

**6)** $\ln 1 + \ln 2 + \dots + \ln n = \ln(1 \times 2 \times \dots \times n) = \ln(n!)$, donc $e^{\ln(n!)} = n! = 120$. Or $5! = 120$ : $n = 5$. **Réponse C.**
""", checks=[
    "all(close(1 + (2**m - 2*m)/Rational(2*m), Rational(2**(m - 1), m)) for m in range(1, 8))",
    "all(sum(2**k - 2*k for k in range(1, m + 1)) == 2**(m + 1) - m**2 - m - 2 for m in range(1, 10))",
    "factorial(5) == 120",
])


# ═══════════════════════════════════ 2018 — session normale ═══════════════════

_add("bac-d-2018-sn-math-ex1", PROBA, r"""
**Exercice 1 (3 points)**

Un groupe de $100$ candidats a passé un test d'inscription dans un centre de formation professionnelle. Le test est composé de deux épreuves obligatoires : une écrite et une orale. Les résultats ont montré que $60$ candidats ont réussi l'épreuve écrite, dont $45$ ont réussi aussi l'épreuve orale. Parmi ceux qui ont échoué à l'épreuve écrite, $25\,\%$ ont réussi l'épreuve orale.

On choisit au hasard un candidat de ce groupe et on considère les évènements suivants :

$A$ : « le candidat a réussi l'épreuve écrite » ; $B$ : « le candidat a réussi l'épreuve orale ».

Pour chacune des questions de cet exercice, une seule des trois réponses proposées est correcte.

| N° | Question | Réponse A | Réponse B | Réponse C |
|---|---|---|---|---|
| 1 | La probabilité $p(A)$ est : | $0{,}6$ | $0{,}45$ | $0{,}25$ |
| 2 | La probabilité $p(A \cap B)$ est : | $0{,}6$ | $0{,}45$ | $0{,}25$ |
| 3 | La probabilité $p_A(B)$ est : | $0{,}75$ | $0{,}45$ | $0{,}25$ |
| 4 | La probabilité $p_{\overline{A}}(B)$ est : | $0{,}75$ | $0{,}45$ | $0{,}25$ |
| 5 | La probabilité $p(B)$ est : | $0{,}75$ | $0{,}55$ | $0{,}1$ |

La durée de l'épreuve écrite varie de $20$ à $60$ minutes. On suppose que le temps $X$, exprimé en minutes, mis par un candidat avant de remettre sa copie, lors de cette épreuve, est une variable aléatoire qui suit une loi uniforme.

| N° | Question | Réponse A | Réponse B | Réponse C |
|---|---|---|---|---|
| 6 | La fonction de densité de $X$ est : | $f(x) = \dfrac{1}{20}$ | $f(x) = \dfrac{1}{40}$ | $f(x) = \dfrac{1}{60}$ |
| 7 | La probabilité que ce candidat remette sa copie après $30$ minutes est : | $\dfrac{1}{6}$ | $\dfrac{1}{2}$ | $\dfrac{3}{4}$ |

Recopie sur la feuille de réponse et complète le tableau ci-dessous en choisissant la bonne réponse. Aucune justification n'est demandée.

| Question | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Réponse | | | | | | | |
""", r"""
| Question | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Réponse | A | B | A | C | B | B | C |

**1)** $60$ candidats sur $100$ ont réussi l'écrit : $p(A) = 0{,}6$. **Réponse A.**

**2)** $45$ candidats ont réussi l'écrit et l'oral : $p(A \cap B) = \dfrac{45}{100} = 0{,}45$. **Réponse B.**

**3)** $p_A(B) = \dfrac{p(A \cap B)}{p(A)} = \dfrac{0{,}45}{0{,}6} = 0{,}75$. **Réponse A.**

**4)** Parmi ceux qui ont échoué à l'écrit, $25\,\%$ ont réussi l'oral : $p_{\overline{A}}(B) = 0{,}25$. **Réponse C.**

**5)** Probabilités totales : $p(B) = p(A \cap B) + p(\overline{A}) \times p_{\overline{A}}(B) = 0{,}45 + 0{,}4 \times 0{,}25 = 0{,}45 + 0{,}1 = 0{,}55$. **Réponse B.**

**6)** La densité de la loi uniforme sur $[20 ; 60]$ est constante, égale à $\dfrac{1}{60 - 20} = \dfrac{1}{40}$ sur cet intervalle. **Réponse B.**

**7)** $p(X > 30) = p(30 < X \le 60) = \dfrac{60 - 30}{60 - 20} = \dfrac{30}{40} = \dfrac{3}{4}$. **Réponse C.**
""", checks=[
    "close(Rational(45, 100)/Rational(6, 10), Rational(3, 4)) and close(Rational(45, 100) + Rational(4, 10)*Rational(1, 4), Rational(55, 100))",
    "close(integrate(Rational(1, 40), (x, 30, 60)), Rational(3, 4)) and close(integrate(Rational(1, 40), (x, 20, 60)), 1)",
])


# ═══════════════════════════════════ 2018 — session complémentaire ════════════

_add("bac-d-2018-sc-math-ex1", SUITES, r"""
**Exercice 1 (3 points)**

Soit $(u_n)$ et $(v_n)$ les suites numériques définies par $\begin{cases} u_0 = 1 \\ u_{n+1} = \dfrac{1}{2}u_n + n + 2 \end{cases}$ et $v_n = u_n - 2n$.

Parmi les réponses proposées pour chaque question ci-après, une seule est correcte.

| N° | Question | Réponse A | Réponse B | Réponse C |
|---|---|---|---|---|
| 1 | $(v_n)$ est une suite : | arithmétique | géométrique | ni arithmétique ni géométrique |
| 2 | L'expression de $v_n$ en fonction de $n$ est : | $v_n = 2^n + 2n$ | $v_n = 2 + \dfrac{1}{2}n$ | $v_n = \left(\dfrac{1}{2}\right)^n$ |
| 3 | Si $(w_n)$ est la suite définie par $w_n = \ln(v_n)$, alors : | $w_n = -(\ln 2)^n$ | $w_n = -n\ln 2$ | $w_n = 1 - 2\ln n$ |
| 4 | La suite $(w_n)$ est : | bornée | convergente | divergente |
| 5 | La somme $S_n = w_0 + w_1 + w_2 + \dots + w_n$ est égale à : | $\dfrac{-(n^2 + n)\ln 2}{2}$ | $\dfrac{(n + 1)(1 - 2\ln n)}{2}$ | $\dfrac{1 - (\ln 2)^{n+1}}{1 - \ln 2}$ |
| 6 | Le produit $P_n = v_0 \times v_1 \times v_2 \times \dots \times v_n$ est égal à : | $e^{\frac{-(n^2 + n)\ln 2}{2}}$ | $e^{\frac{(n + 1)(1 - 2\ln n)}{2}}$ | $e^{\frac{1 - (\ln 2)^{n+1}}{1 - \ln 2}}$ |

Recopier sur la feuille de réponse et compléter le tableau ci-dessous en choisissant la bonne réponse. Aucune justification n'est demandée.

| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | | | | | | |
""", r"""
| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | B | C | B | C | A | A |

**1)** $v_{n+1} = u_{n+1} - 2(n + 1) = \dfrac{1}{2}u_n + n + 2 - 2n - 2 = \dfrac{1}{2}u_n - n = \dfrac{1}{2}(u_n - 2n) = \dfrac{1}{2}v_n$.

$(v_n)$ est **géométrique** de raison $\dfrac{1}{2}$, de premier terme $v_0 = u_0 - 0 = 1$. **Réponse B.**

**2)** $v_n = v_0 \times \left(\dfrac{1}{2}\right)^n = \left(\dfrac{1}{2}\right)^n$. **Réponse C.**

**3)** $w_n = \ln\left(\dfrac{1}{2}\right)^n = n\ln\dfrac{1}{2} = -n\ln 2$. **Réponse B.**

**4)** $(w_n)$ est arithmétique de raison $-\ln 2 < 0$ : $\lim\limits_{n \to +\infty} w_n = -\infty$. Elle n'est ni bornée ni convergente : elle est **divergente**. **Réponse C.**

**5)** $S_n = -\ln 2\,(0 + 1 + 2 + \dots + n) = -\ln 2 \times \dfrac{n(n + 1)}{2} = \dfrac{-(n^2 + n)\ln 2}{2}$. **Réponse A.**

**6)** Tous les $v_k$ sont strictement positifs et $v_k = e^{w_k}$, donc $P_n = e^{w_0} \times e^{w_1} \times \dots \times e^{w_n} = e^{w_0 + w_1 + \dots + w_n} = e^{S_n} = e^{\frac{-(n^2 + n)\ln 2}{2}}$. **Réponse A.**
""", checks=[
    "(lambda us: all(close(us[k] - 2*k, Rational(1, 2)**k) for k in range(8)))([1, Rational(5, 2), Rational(17, 4), Rational(49, 8), Rational(129, 16), Rational(321, 32), Rational(769, 64), Rational(1793, 128)])",
    "all(close(sum(-k*log(2) for k in range(m + 1)), -(m**2 + m)*log(2)/2) for m in range(6))",
    "all(close(prod(Rational(1, 2)**k for k in range(m + 1)), exp(-(m**2 + m)*log(2)/2)) for m in range(6))",
])


# ═══════════════════════════════════ 2019 — session normale ═══════════════════

_add("bac-d-2019-sn-math-ex1", SUITES, r"""
**Exercice 1 (3 points)**

Soit $(u_n)$ la suite numérique définie par $u_n = 3^n + n - 1$. On pose $v_n = u_{n+1} - u_n$ et $w_n = \ln\left(\dfrac{-1 + v_n}{2}\right)$.

Parmi les réponses proposées pour chaque question ci-après, une seule est correcte.

| N° | Question | Réponse A | Réponse B | Réponse C |
|---|---|---|---|---|
| 1 | La suite $(u_n)$ est : | arithmétique | géométrique | ni arithmétique, ni géométrique |
| 2 | La suite $(u_n)$ est : | convergente | divergente | bornée |
| 3 | Si $S_n = u_0 + u_1 + \dots + u_n$, alors la valeur de $S_n$ est : | $\dfrac{3^{n+1} - 1}{2} + \dfrac{(n + 1)(n - 2)}{2}$ | $\dfrac{1 - 3^{n+1}}{-2} + \dfrac{(n + 1)(n - 1)}{2}$ | $\dfrac{1 - 3^{n+1}}{2} + \dfrac{(n + 1)(n - 2)}{2}$ |
| 4 | Le terme général de la suite $(v_n)$ est : | $v_n = 2 \times 3^n + 1$ | $v_n = 2 \times 3^n + 2n + 1$ | $v_n = 3^n + 1$ |
| 5 | Le plus petit entier naturel $n$ tel que $v_n \ge 2019$ est : | $n = 6$ | $n = 7$ | $n = 8$ |
| 6 | Si $T_n = w_0 + w_1 + \dots + w_n$, alors la valeur de $T_n$ est : | $\dfrac{(n + 1)^2}{2}\ln 3$ | $\ln\left(\dfrac{3^{n+1} - 1}{2}\right)$ | $\dfrac{n^2 + n}{2}\ln 3$ |

Recopier sur la feuille de réponse et compléter le tableau ci-dessous en choisissant la bonne réponse. Aucune justification n'est demandée.

| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | | | | | | |
""", r"""
| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | C | B | A | A | B | C |

**1)** $u_0 = 0$, $u_1 = 3$, $u_2 = 10$ : $u_1 - u_0 = 3 \neq u_2 - u_1 = 7$ (pas arithmétique) et $u_0 = 0$ alors que $u_1 \neq 0$ (pas géométrique). **Réponse C.**

**2)** $\lim\limits_{n \to +\infty} 3^n = +\infty$ (car $3 > 1$), donc $\lim\limits_{n \to +\infty} u_n = +\infty$ : la suite est **divergente** (et non bornée). **Réponse B.**

**3)** $S_n = \sum\limits_{k=0}^{n} 3^k + \sum\limits_{k=0}^{n} (k - 1) = \dfrac{3^{n+1} - 1}{3 - 1} + \dfrac{n(n + 1)}{2} - (n + 1)$.

Or $\dfrac{n(n + 1)}{2} - (n + 1) = \dfrac{(n + 1)(n - 2)}{2}$, donc $S_n = \dfrac{3^{n+1} - 1}{2} + \dfrac{(n + 1)(n - 2)}{2}$. **Réponse A.**

**4)** $v_n = 3^{n+1} + (n + 1) - 1 - 3^n - n + 1 = 3 \times 3^n - 3^n + 1 = 2 \times 3^n + 1$. **Réponse A.**

**5)** $v_n \ge 2019 \iff 2 \times 3^n \ge 2018 \iff 3^n \ge 1009$. Or $3^6 = 729 < 1009$ et $3^7 = 2187 \ge 1009$ : le plus petit entier est $n = 7$. **Réponse B.**

**6)** $\dfrac{-1 + v_n}{2} = \dfrac{2 \times 3^n}{2} = 3^n$, donc $w_n = \ln 3^n = n\ln 3$. Alors $T_n = \ln 3\,(0 + 1 + \dots + n) = \dfrac{n(n + 1)}{2}\ln 3 = \dfrac{n^2 + n}{2}\ln 3$. **Réponse C.**
""", checks=[
    "all(sum(3**k + k - 1 for k in range(m + 1)) == Rational(3**(m + 1) - 1, 2) + Rational((m + 1)*(m - 2), 2) for m in range(8))",
    "all((3**(m + 1) + m) - (3**m + m - 1) == 2*3**m + 1 for m in range(8)) and 2*3**6 + 1 < 2019 and 2*3**7 + 1 >= 2019",
])


# ═══════════════════════════════════ 2019 — session complémentaire ════════════

_add("bac-d-2019-sc-math-ex1", FONC, r"""
**Exercice 1 (3 points)**

Soit $f$ une fonction numérique dérivable sur son domaine de définition et $(C)$ sa courbe représentative dans un repère orthonormé $(O;\vec{i},\vec{j})$. On donne ci-dessous le tableau de variation de $f$ (la double barre en $3$ indique une valeur interdite).

| $x$ | $-\infty$ | | $-3$ | | $0$ | | $3$ | | $+\infty$ |
|---|---|---|---|---|---|---|---|---|---|
| $f'(x)$ | | $+$ | $0$ | $-$ | $0$ | $-$ | $\Vert$ | $+$ | |
| $f(x)$ | $-2$ | $\nearrow$ | $3$ | $\searrow$ | $-1$ | $\searrow$ | $-\infty \;\Vert\; -3$ | $\nearrow$ | $2$ |

Parmi les réponses proposées pour chaque question ci-après, une seule est correcte.

| N° | Question | Réponse A | Réponse B | Réponse C |
|---|---|---|---|---|
| 1 | L'ensemble de définition de $f$ est : | $]-\infty ; 3[\, \cup\, ]3 ; +\infty[$ | $]-\infty ; 3[\, \cup\, [3 ; +\infty[$ | $]-\infty ; +\infty[$ |
| 2 | La fonction $f$ est : | paire | impaire | ni paire, ni impaire |
| 3 | La courbe $(C)$ coupe $(Ox)$ en : | $3$ points | $2$ points | $1$ seul point |
| 4 | Le nombre d'asymptotes de la courbe $(C)$ est : | une seule | deux | trois |
| 5 | Le nombre de tangentes horizontales de $(C)$ est : | $1$ | $2$ | $3$ |
| 6 | Le nombre de solutions de l'équation $f(x) = -2$ est : | $1$ | $2$ | $3$ |

Recopier sur la feuille de réponse et compléter le tableau ci-dessous en choisissant la bonne réponse. Aucune justification n'est demandée.

| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | | | | | | |
""", r"""
| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | A | C | A | C | B | B |

**1)** La double barre en $3$ indique que $f$ n'est pas définie en $3$ : $D_f = \mathbb{R} \setminus \{3\} = \,]-\infty ; 3[\, \cup\, ]3 ; +\infty[$. **Réponse A.**

**2)** $-3 \in D_f$ mais $3 \notin D_f$ : $D_f$ n'est pas symétrique par rapport à $0$, donc $f$ n'est **ni paire, ni impaire**. **Réponse C.**

**3)** On compte les solutions de $f(x) = 0$ intervalle par intervalle (sur chacun, $f$ est continue et strictement monotone) :

- sur $]-\infty ; -3]$, $f$ croît de $-2$ (limite, non atteinte) à $3$ : $0$ est atteint une fois ;
- sur $[-3 ; 0]$, $f$ décroît de $3$ à $-1$ : une solution ;
- sur $[0 ; 3[$, $f(x) \le -1 < 0$ : aucune solution ;
- sur $]3 ; +\infty[$, $f$ croît de $-3$ à $2$ : une solution.

$(C)$ coupe $(Ox)$ en **3 points**. **Réponse A.**

**4)** $\lim\limits_{x \to -\infty} f(x) = -2$ : asymptote horizontale $y = -2$ ; $\lim\limits_{x \to +\infty} f(x) = 2$ : asymptote horizontale $y = 2$ ; $\lim\limits_{x \to 3^-} f(x) = -\infty$ : asymptote verticale $x = 3$. **Trois asymptotes.** **Réponse C.**

**5)** $f'$ s'annule en $-3$ et en $0$ : **deux tangentes horizontales**. **Réponse B.**

**6)** Solutions de $f(x) = -2$ :

- sur $]-\infty ; -3]$, $f(x) > -2$ ($-2$ est une limite, pas une valeur) : aucune ;
- sur $[-3 ; 0]$, $f(x) \ge -1 > -2$ : aucune ;
- sur $]0 ; 3[$, $f$ décroît de $-1$ à $-\infty$ : une solution ;
- sur $]3 ; +\infty[$, $f$ croît de $-3$ à $2$ : une solution.

**Deux solutions.** **Réponse B.**
""", note="Énoncé lu sur un scan annoté à la main (réponses griffonnées sur la copie, ignorées). Réponses vérifiées par lecture du tableau et concordantes avec le corrigé des annales D.")


# ═══════════════════════════════════ 2020 — session normale ═══════════════════

_add("bac-d-2020-sn-math-ex1", SUITES, r"""
**Exercice 1 (3 points)**

On considère les deux suites $(u_n)$ et $(v_n)$ définies pour tout entier naturel non nul $n$ par : $u_n = \dfrac{n}{2n^2 + n}$ et $v_n = \left(\dfrac{1}{3}\right)^n$. Pour tout entier naturel $n \ge 1$ on donne $x_n = \dfrac{1}{u_n}$ et $y_n = \ln(v_n)$.

Pour chacune des six questions suivantes, une seule des réponses proposées est correcte.

| N° | Question | Réponse A | Réponse B | Réponse C |
|---|---|---|---|---|
| 1 | La valeur de $x_5$ est : | $6$ | $11$ | $16$ |
| 2 | La limite de la suite $(u_n)$ est : | $0$ | $\dfrac{1}{2}$ | $1$ |
| 3 | La suite $(v_n)$ est une suite : | croissante | décroissante | non monotone |
| 4 | La suite $(x_n)$ est une suite : | arithmétique | géométrique | convergente |
| 5 | Le terme général de la suite $(y_n)$ est : | $y_n = \dfrac{1}{3}\ln n$ | $y_n = -n\ln 3$ | $y_n = n\ln 3$ |
| 6 | La somme $v_1 + v_2 + \dots + v_n$ est égale à : | $\dfrac{1}{2}\left(1 - \left(\dfrac{1}{3}\right)^{n+1}\right)$ | $\dfrac{1}{2}\left(1 - \left(\dfrac{1}{3}\right)^n\right)$ | $\dfrac{1}{2}\left(1 - \left(\dfrac{1}{3}\right)^{n-1}\right)$ |

Recopie sur la feuille de réponse et complète le tableau ci-dessous en choisissant la bonne réponse. Aucune justification n'est demandée.

| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | | | | | | |
""", r"""
| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | B | A | B | A | B | B |

Pour $n \ge 1$ : $u_n = \dfrac{n}{n(2n + 1)} = \dfrac{1}{2n + 1}$.

**1)** $x_n = \dfrac{1}{u_n} = 2n + 1$, donc $x_5 = 11$. **Réponse B.**

**2)** $\lim\limits_{n \to +\infty} (2n + 1) = +\infty$, donc $\lim\limits_{n \to +\infty} u_n = 0$. **Réponse A.**

**3)** $(v_n)$ est géométrique de raison $\dfrac{1}{3}$, avec $0 < \dfrac{1}{3} < 1$ et des termes positifs : $v_{n+1} - v_n = \left(\dfrac{1}{3}\right)^n\left(\dfrac{1}{3} - 1\right) < 0$. Elle est **décroissante**. **Réponse B.**

**4)** $x_{n+1} - x_n = 2$ : $(x_n)$ est **arithmétique** de raison $2$ (elle tend vers $+\infty$, elle n'est pas convergente). **Réponse A.**

**5)** $y_n = \ln\left(\dfrac{1}{3}\right)^n = n\ln\dfrac{1}{3} = -n\ln 3$. **Réponse B.**

**6)** Somme de $n$ termes d'une suite géométrique de premier terme $v_1 = \dfrac{1}{3}$ et de raison $\dfrac{1}{3}$ :
$$v_1 + \dots + v_n = \dfrac{1}{3} \times \dfrac{1 - \left(\frac{1}{3}\right)^n}{1 - \frac{1}{3}} = \dfrac{1}{2}\left(1 - \left(\dfrac{1}{3}\right)^n\right).$$
**Réponse B.**
""", checks=[
    "all(close(m/Rational(2*m**2 + m), Rational(1, 2*m + 1)) for m in range(1, 8)) and 2*5 + 1 == 11",
    "all(close(sum(Rational(1, 3)**k for k in range(1, m + 1)), Rational(1, 2)*(1 - Rational(1, 3)**m)) for m in range(1, 8))",
])


# ═══════════════════════════════════ 2020 — session complémentaire ════════════

_add("bac-d-2020-sc-math-ex1", FONC, r"""
**Exercice 1 (3 points)**

La figure du sujet représente la courbe $(C)$ d'une fonction $f$, dans un repère orthonormé, et son asymptote $D$ d'équation $y = x - 2$. $(C)$ admet en $-\infty$ une branche parabolique de direction $(Oy)$.

*Description de la figure* : $(C)$ descend depuis le haut à gauche, passe sous l'axe des abscisses entre $-1$ et $0$, atteint son point le plus bas en $(0 ; -1)$ avec une tangente horizontale, puis remonte, recoupe l'axe des abscisses entre $1$ et $2$ et se rapproche de la droite $D$ en restant au-dessus d'elle.

Parmi les réponses proposées pour chaque question ci-après, une seule est correcte.

| N° | Question | Réponse A | Réponse B | Réponse C |
|---|---|---|---|---|
| 1 | Sur $[0 ; +\infty[$, la fonction $f$ est : | croissante | décroissante | non monotone |
| 2 | $f(0) =$ | $1{,}8$ | $-1$ | $-2$ |
| 3 | $\lim\limits_{x \to -\infty} f(x) =$ | $-\infty$ | $0$ | $+\infty$ |
| 4 | $\lim\limits_{x \to +\infty} \dfrac{f(x)}{x} =$ | $0$ | $1$ | $+\infty$ |
| 5 | L'équation $f(x) - x + 3 = 0$ admet : | $0$ solution | $1$ solution | $2$ solutions |
| 6 | Une équation de la tangente à $(C)$ au point d'abscisse $0$ est : | $y = x - 1$ | $y = 0$ | $y = -1$ |

Recopier sur la feuille de réponse et compléter le tableau ci-dessous en choisissant la bonne réponse. Aucune justification n'est demandée.

| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | | | | | | |
""", r"""
| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | A | B | C | B | A | C |

**1)** Sur $[0 ; +\infty[$, la courbe monte : $f$ est **croissante**. **Réponse A.**

**2)** $(C)$ coupe l'axe $(Oy)$ au point $(0 ; -1)$ : $f(0) = -1$. **Réponse B.**

**3)** En $-\infty$, $(C)$ a une branche parabolique de direction $(Oy)$ et monte vers le haut à gauche : $\lim\limits_{x \to -\infty} f(x) = +\infty$. **Réponse C.**

**4)** $D : y = x - 2$ est asymptote à $(C)$ en $+\infty$, de coefficient directeur $1$ : $\lim\limits_{x \to +\infty} \dfrac{f(x)}{x} = 1$. **Réponse B.**

**5)** $f(x) - x + 3 = 0 \iff f(x) = x - 3$. La droite d'équation $y = x - 3$ est parallèle à $D$ et située au-dessous de $D$ ; or $(C)$ est au-dessus de $D$. Il n'y a aucun point commun : **0 solution**. **Réponse A.**

**6)** $f$ admet un minimum en $0$ (tangente horizontale) et $f(0) = -1$ : la tangente a pour équation $y = -1$. **Réponse C.**
""", note="Exercice de lecture graphique : la figure du sujet est remplacée par une description textuelle (minimum (0 ; −1), position au-dessus de D). Le scan porte des réponses manuscrites, ignorées. Réponses concordantes avec le corrigé des annales D.")


# ═══════════════════════════════════ 2021 — session normale ═══════════════════

_add("bac-d-2021-sn-math-ex1", SUITES, r"""
**Exercice 1 (3 points)**

On considère la suite $(u_n)$ définie par $u_0 = 0$, $u_1 = 2$ et, pour tout $n \in \mathbb{N}$, $u_{n+2} = u_{n+1} - \dfrac{2}{9}u_n$.

Soient $v_n = u_{n+1} - \dfrac{1}{3}u_n$ et $S_n = v_0 + v_1 + \dots + v_n$.

Pour chacune des six questions suivantes, une seule des réponses proposées est correcte.

| N° | Question | Réponse A | Réponse B | Réponse C |
|---|---|---|---|---|
| 1 | La valeur de $u_3$ est : | $\dfrac{17}{9}$ | $\dfrac{16}{9}$ | $\dfrac{14}{9}$ |
| 2 | La suite $(u_n)$ est : | croissante | décroissante | non monotone |
| 3 | La suite $(v_n)$ est : | arithmétique | géométrique | ni arithmétique, ni géométrique |
| 4 | Le terme général de $(v_n)$ est : | $2 \times \left(\dfrac{2}{3}\right)^n$ | $2 + \dfrac{2n}{3}$ | $2 - \left(\dfrac{2}{3}\right)^n$ |
| 5 | La valeur de $S_n$ est : | $6 - 4 \times \left(\dfrac{2}{3}\right)^n$ | $\dfrac{(n + 1)(n + 6)}{3}$ | $2n - 1 + 2\left(\dfrac{2}{3}\right)^n$ |
| 6 | La suite $(v_n)$ : | converge vers $0$ | converge vers $1$ | diverge |

Recopier sur la feuille de réponse et compléter le tableau ci-dessous en choisissant la bonne réponse. Aucune justification n'est demandée.

| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | | | | | | |
""", r"""
| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | C | C | B | A | A | A |

**1)** $u_2 = u_1 - \dfrac{2}{9}u_0 = 2$, puis $u_3 = u_2 - \dfrac{2}{9}u_1 = 2 - \dfrac{4}{9} = \dfrac{14}{9}$. **Réponse C.**

**2)** $u_0 = 0 < u_1 = 2$, puis $u_2 = 2$ et $u_3 = \dfrac{14}{9} < u_2$ : la suite monte puis descend, elle est **non monotone**. **Réponse C.**

**3)** $v_{n+1} = u_{n+2} - \dfrac{1}{3}u_{n+1} = u_{n+1} - \dfrac{2}{9}u_n - \dfrac{1}{3}u_{n+1} = \dfrac{2}{3}u_{n+1} - \dfrac{2}{9}u_n = \dfrac{2}{3}\left(u_{n+1} - \dfrac{1}{3}u_n\right) = \dfrac{2}{3}v_n$.

$(v_n)$ est **géométrique** de raison $\dfrac{2}{3}$. **Réponse B.**

**4)** $v_0 = u_1 - \dfrac{1}{3}u_0 = 2$, donc $v_n = 2 \times \left(\dfrac{2}{3}\right)^n$. **Réponse A.**

**5)** $S_n = v_0 \times \dfrac{1 - \left(\frac{2}{3}\right)^{n+1}}{1 - \frac{2}{3}} = 6\left(1 - \left(\dfrac{2}{3}\right)^{n+1}\right) = 6 - 6 \times \dfrac{2}{3}\left(\dfrac{2}{3}\right)^n = 6 - 4 \times \left(\dfrac{2}{3}\right)^n$. **Réponse A.**

**6)** $0 < \dfrac{2}{3} < 1$, donc $\lim\limits_{n \to +\infty} \left(\dfrac{2}{3}\right)^n = 0$ et $(v_n)$ **converge vers $0$**. **Réponse A.**
""", checks=[
    "close(2 - Rational(2, 9)*2, Rational(14, 9))",
    "(lambda u: all(close(u[k + 1] - u[k]/3, 2*Rational(2, 3)**k) for k in range(6)))([0, 2, 2, Rational(14, 9), Rational(10, 9), Rational(62, 81), Rational(14, 27)])",
    "all(close(sum(2*Rational(2, 3)**k for k in range(m + 1)), 6 - 4*Rational(2, 3)**m) for m in range(8))",
])


# ═══════════════════════════════════ 2021 — session complémentaire ════════════

_add("bac-d-2021-sc-math-ex1", SUITES, r"""
**Exercice 1 (3 points)**

On considère la suite $(u_n)$ définie par $u_0 = 2$ et, pour tout $n \in \mathbb{N}$, $u_{n+1} = \dfrac{n + 2}{2n + 2}u_n + \dfrac{n}{2n + 2}$, et soit $v_n = \dfrac{u_n - 1}{n + 1}$.

Pour chacune des cinq questions suivantes, une seule des réponses proposées est correcte.

| N° | Question | Réponse A | Réponse B | Réponse C |
|---|---|---|---|---|
| 1 | La valeur de $u_2$ est : | $\dfrac{7}{6}$ | $\dfrac{7}{5}$ | $\dfrac{7}{4}$ |
| 2 | La suite $(u_n)$ est : | positive | négative | nulle |
| 3 | La valeur de $u_{n+1} - 1$ est : | $\dfrac{(n + 2)u_n + n - 1}{2n + 2}$ | $\dfrac{(n + 2)(u_n - 1)}{2n + 2}$ | $u_n$ |
| 4 | La suite $(v_n)$ est : | géométrique | arithmétique | ni arithmétique, ni géométrique |
| 5 | Le terme général de $(v_n)$ est : | $\dfrac{1}{2^n}$ | $1 + \dfrac{n}{2}$ | $1 + \dfrac{1}{2^n}$ |

Recopie sur la feuille de réponse et complète le tableau ci-dessous en choisissant la bonne réponse. Aucune justification n'est demandée.

| Question | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Réponse | | | | | |
""", r"""
| Question | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Réponse | C | A | B | A | A |

**1)** $u_1 = \dfrac{2}{2}u_0 + 0 = 2$, puis $u_2 = \dfrac{3}{4}u_1 + \dfrac{1}{4} = \dfrac{6}{4} + \dfrac{1}{4} = \dfrac{7}{4}$. **Réponse C.**

**2)** Par récurrence : $u_0 = 2 > 0$ et, si $u_n > 0$, alors $u_{n+1} = \dfrac{n + 2}{2n + 2}u_n + \dfrac{n}{2n + 2} > 0$ (somme d'un terme strictement positif et d'un terme positif). La suite est **positive**. **Réponse A.**

**3)** $u_{n+1} - 1 = \dfrac{(n + 2)u_n + n - (2n + 2)}{2n + 2} = \dfrac{(n + 2)u_n - (n + 2)}{2n + 2} = \dfrac{(n + 2)(u_n - 1)}{2n + 2}$. **Réponse B.**

**4)** $v_{n+1} = \dfrac{u_{n+1} - 1}{n + 2} = \dfrac{(n + 2)(u_n - 1)}{(2n + 2)(n + 2)} = \dfrac{u_n - 1}{2(n + 1)} = \dfrac{1}{2}v_n$. $(v_n)$ est **géométrique** de raison $\dfrac{1}{2}$. **Réponse A.**

**5)** $v_0 = \dfrac{u_0 - 1}{1} = 1$, donc $v_n = \left(\dfrac{1}{2}\right)^n = \dfrac{1}{2^n}$ (vérification : $v_2 = \dfrac{7/4 - 1}{3} = \dfrac{1}{4}$). **Réponse A.**
""", checks=[
    "close(Rational(3, 4)*2 + Rational(1, 4), Rational(7, 4))",
    "(lambda u: all(close((u[k] - 1)/(k + 1), Rational(1, 2**k)) for k in range(6)))([2, 2, Rational(7, 4), Rational(3, 2), Rational(21, 16), Rational(19, 16)])",
])


# ═══════════════════════════════════ 2022 — session normale ═══════════════════

_add("bac-d-2022-sn-math-ex1", PROBA, r"""
**Exercice 1 (3 points)**

Le tableau ci-dessous représente la répartition de $1000$ élèves bacheliers selon le genre et la spécialité. On choisit un élève au hasard et on considère les événements suivants : $G$ « l'élève choisi est un garçon » et $S$ « l'élève choisi est scientifique ».

| | Scientifiques | Littéraires | Total |
|---|---|---|---|
| Garçons | $340$ | $240$ | $580$ |
| Filles | $260$ | $160$ | $420$ |
| Total | $600$ | $400$ | $1000$ |

Pour chacune des questions suivantes, une et une seule des réponses proposées est correcte.

| N° | Question | Réponse A | Réponse B | Réponse C |
|---|---|---|---|---|
| 1 | La probabilité $P(G)$ est : | $0{,}24$ | $0{,}34$ | $0{,}58$ |
| 2 | La probabilité $P(\overline{S})$ est : | $0{,}3$ | $0{,}4$ | $0{,}6$ |
| 3 | La probabilité $P_G(S)$ est : | $\dfrac{17}{29}$ | $\dfrac{21}{29}$ | $\dfrac{23}{29}$ |
| 4 | La probabilité $P(G \cup S)$ est : | $0{,}82$ | $0{,}84$ | $0{,}85$ |

Les statistiques précédentes sont tirées d'un fichier enregistré sur un ordinateur. Soit $T$ la variable aléatoire égale à la durée d'attente pour télécharger ce fichier, exprimée en secondes. On suppose que $T$ suit une loi exponentielle de paramètre $0{,}1$.

| N° | Question | Réponse A | Réponse B | Réponse C |
|---|---|---|---|---|
| 5 | La probabilité $P(T \le 30)$ est : | $e^{-3}$ | $1 - 10e^{-0{,}3}$ | $1 - e^{-3}$ |
| 6 | La probabilité $P_{T > 10}(T \ge 30)$ est : | $e^{-2}$ | $1 - 10e^{-0{,}2}$ | $1 - e^{-2}$ |

Recopier sur la feuille de réponse et compléter le tableau ci-dessous en choisissant la bonne réponse. Aucune justification n'est demandée.

| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | | | | | | |
""", r"""
| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | C | B | A | B | C | A |

**1)** $P(G) = \dfrac{580}{1000} = 0{,}58$. **Réponse C.**

**2)** $P(\overline{S}) = \dfrac{400}{1000} = 0{,}4$ (élèves littéraires). **Réponse B.**

**3)** $P_G(S) = \dfrac{340}{580} = \dfrac{17}{29}$. **Réponse A.**

**4)** $P(G \cup S) = P(G) + P(S) - P(G \cap S) = 0{,}58 + 0{,}6 - 0{,}34 = 0{,}84$. **Réponse B.**

**5)** Pour une loi exponentielle de paramètre $\lambda$ : $P(T \le t) = 1 - e^{-\lambda t}$. Ici $P(T \le 30) = 1 - e^{-0{,}1 \times 30} = 1 - e^{-3}$. **Réponse C.**

**6)** $P(T > t) = e^{-\lambda t}$, donc
$$P_{T > 10}(T \ge 30) = \dfrac{P(T \ge 30)}{P(T > 10)} = \dfrac{e^{-3}}{e^{-1}} = e^{-2}$$
(la loi exponentielle est « sans mémoire » : c'est $P(T \ge 20)$). **Réponse A.**
""", checks=[
    "close(Rational(340, 580), Rational(17, 29)) and close(Rational(580 + 600 - 340, 1000), Rational(84, 100))",
    "close(integrate(Rational(1, 10)*exp(-x/10), (x, 0, 30)), 1 - exp(-3)) and close(exp(-3)/exp(-1), exp(-2))",
])

_add("bac-d-2022-sn-math-ex3", SUITES, r"""
**Exercice 3 (3 points)**

On administre à un patient un médicament par injection intraveineuse à l'aide d'une machine. La machine injecte $10$ millilitres (ml) à l'instant $0$ et, à chaque minute, elle injecte $1$ ml. On estime que $20\,\%$ du médicament présent dans le sang est éliminé par minute.

Pour tout entier naturel $n$, on note $u_n$ la quantité de médicament, en ml, présente dans le sang du patient au bout de $n$ minutes.

**1)** Quelle serait la quantité de médicament présente dans le sang du patient au bout de $2$ minutes ?

**2)** Justifier que pour tout entier naturel $n$, $u_{n+1} = 0{,}8u_n + 1$.

**3)** Pour tout entier naturel $n$, on pose $v_n = u_n - 5$.

**a)** Démontrer que $(v_n)$ est une suite géométrique et la caractériser.

**b)** Exprimer $v_n$ puis $u_n$ en fonction de $n$.

**c)** Calculer $\lim\limits_{n \to +\infty} u_n$. Quelle interprétation peut-on en donner ?
""", r"""
**1)** $u_0 = 10$. En une minute, $20\,\%$ du médicament est éliminé (il en reste $80\,\%$) puis la machine en injecte $1$ ml :

$u_1 = 0{,}8 \times 10 + 1 = 9$ et $u_2 = 0{,}8 \times 9 + 1 = 8{,}2$.

**Au bout de 2 minutes, il y a $8{,}2$ ml de médicament dans le sang.**

**2)** Entre la minute $n$ et la minute $n + 1$, il reste $80\,\%$ de la quantité $u_n$, soit $0{,}8u_n$, auxquels s'ajoute $1$ ml injecté : $u_{n+1} = 0{,}8u_n + 1$.

**3. a)** $v_{n+1} = u_{n+1} - 5 = 0{,}8u_n + 1 - 5 = 0{,}8u_n - 4 = 0{,}8(u_n - 5) = 0{,}8v_n$.

**$(v_n)$ est géométrique de raison $0{,}8$ et de premier terme $v_0 = u_0 - 5 = 5$.**

**b)** $v_n = 5 \times 0{,}8^n$, donc $u_n = v_n + 5 = 5 + 5 \times 0{,}8^n$.

(Vérification : $u_2 = 5 + 5 \times 0{,}64 = 8{,}2$.)

**c)** $0 < 0{,}8 < 1$, donc $\lim\limits_{n \to +\infty} 0{,}8^n = 0$ et $\lim\limits_{n \to +\infty} u_n = 5$.

**Interprétation :** à long terme, la quantité de médicament dans le sang se stabilise autour de $5$ ml (en restant au-dessus de $5$ ml, en décroissant).
""", checks=[
    "close(Rational(8, 10)*(Rational(8, 10)*10 + 1) + 1, Rational(82, 10))",
    "all(close(u, 5 + 5*Rational(8, 10)**k) for k, u in enumerate([10, 9, Rational(82, 10), Rational(756, 100), Rational(7048, 1000)]))",
])


# ═══════════════════════════════════ 2022 — session complémentaire ════════════

_add("bac-d-2022-sc-math-ex1", PROBA, r"""
**Exercice 1 (3 points)**

Durant la période des examens, une association de parents d'élèves met à la disposition de ses adhérents deux lignes téléphoniques. On considère les évènements suivants :

$L_1$ : « la première ligne est occupée » ; $L_2$ : « la deuxième ligne est occupée ».

Des statistiques ont montré que $p(L_1) = 0{,}4$, $p(L_2) = 0{,}2$ et $p_{L_2}(L_1) = 0{,}8$.

Pour chacune des questions de cet exercice, une seule des trois réponses proposées est correcte.

| N° | Question | Réponse A | Réponse B | Réponse C |
|---|---|---|---|---|
| 1 | La probabilité $p(\overline{L_1})$ est : | $0{,}2$ | $0{,}6$ | $0{,}8$ |
| 2 | La probabilité $p(L_1 \cap L_2)$ est : | $0{,}12$ | $0{,}16$ | $0{,}24$ |
| 3 | La probabilité $p_{L_1}(L_2)$ est : | $0{,}4$ | $0{,}6$ | $0{,}8$ |

Lorsque les lignes sont occupées, on a la possibilité de laisser un message vocal. On suppose que la durée $T$ de ces messages, exprimée en secondes, est une variable aléatoire qui suit une loi uniforme sur l'intervalle $]0 ; 60]$.

| N° | Question | Réponse A | Réponse B | Réponse C |
|---|---|---|---|---|
| 4 | La probabilité $p(T \ge 25)$ est : | $\dfrac{7}{12}$ | $\dfrac{15}{12}$ | $\dfrac{25}{12}$ |
| 5 | La probabilité $p(T < 10)$ est : | $\dfrac{1}{12}$ | $\dfrac{1}{6}$ | $\dfrac{5}{6}$ |
| 6 | La probabilité $p_{T \ge 10}(T \le 25)$ est : | $\dfrac{1}{10}$ | $\dfrac{3}{10}$ | $\dfrac{7}{10}$ |

Recopier sur la feuille de réponse et compléter le tableau ci-dessous en choisissant la bonne réponse. Aucune justification n'est demandée.

| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | | | | | | |
""", r"""
| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | B | B | A | A | B | B |

**1)** $p(\overline{L_1}) = 1 - p(L_1) = 1 - 0{,}4 = 0{,}6$. **Réponse B.**

**2)** $p(L_1 \cap L_2) = p(L_2) \times p_{L_2}(L_1) = 0{,}2 \times 0{,}8 = 0{,}16$. **Réponse B.**

**3)** $p_{L_1}(L_2) = \dfrac{p(L_1 \cap L_2)}{p(L_1)} = \dfrac{0{,}16}{0{,}4} = 0{,}4$. **Réponse A.**

Pour la loi uniforme sur $]0 ; 60]$, la probabilité d'un intervalle inclus dans $]0 ; 60]$ est sa longueur divisée par $60$.

**4)** $p(T \ge 25) = \dfrac{60 - 25}{60} = \dfrac{35}{60} = \dfrac{7}{12}$. **Réponse A.**

**5)** $p(T < 10) = \dfrac{10}{60} = \dfrac{1}{6}$. **Réponse B.**

**6)** $p_{T \ge 10}(T \le 25) = \dfrac{p(10 \le T \le 25)}{p(T \ge 10)} = \dfrac{15/60}{50/60} = \dfrac{15}{50} = \dfrac{3}{10}$. **Réponse B.**
""", note="Question 3 : le sujet imprime « 08 » pour la réponse C, c'est 0,8.", checks=[
    "close(Rational(2, 10)*Rational(8, 10), Rational(16, 100)) and close(Rational(16, 100)/Rational(4, 10), Rational(4, 10))",
    "close(Rational(35, 60), Rational(7, 12)) and close(Rational(10, 60), Rational(1, 6)) and close(Rational(15, 60)/Rational(50, 60), Rational(3, 10))",
])


# ═══════════════════════════════════ 2023 — session normale ═══════════════════

_add("bac-d-2023-sn-math-ex1", SUITES, r"""
**Exercice 1 (3 points)**

On considère la suite $(u_n)$ définie pour tout $n \in \mathbb{N}$ par $u_n = e^{\frac{n}{2} + 1}$ et soit $v_n = \ln\left[(u_n)^2\right]$.

Pour chacune des questions suivantes, une et une seule des réponses proposées est correcte.

| N° | Question | Réponse A | Réponse B | Réponse C |
|---|---|---|---|---|
| 1 | La valeur de $u_2$ est égale à : | $e$ | $e^{\frac{3}{2}}$ | $e^2$ |
| 2 | La suite $(u_n)$ est : | géométrique | arithmétique | convergente |
| 3 | Le terme général de $(v_n)$ est : | $v_n = \left(\dfrac{n}{2} + 1\right)^2$ | $v_n = n + 2$ | $v_n = \dfrac{n}{2} + 1 + \ln 2$ |
| 4 | La suite $(u_n)$ est : | croissante | décroissante | non monotone |
| 5 | La somme $v_0 + v_1 + \dots + v_n =$ | $\dfrac{n(n + 1)}{2}$ | $\dfrac{(n + 1)(n + 4)}{2}$ | $\dfrac{(n + 1)(n + 2)}{2}$ |
| 6 | Le produit $u_{2021} \times u_{2022} \times u_{2023} =$ | $e^{2023}$ | $e^{\frac{6069}{2}}$ | $e^{3036}$ |

Recopier sur la feuille de réponse et compléter le tableau ci-dessous en choisissant la bonne réponse. Aucune justification n'est demandée.

| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | | | | | | |
""", r"""
| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | C | A | B | A | B | C |

**1)** $u_2 = e^{\frac{2}{2} + 1} = e^2$. **Réponse C.**

**2)** $\dfrac{u_{n+1}}{u_n} = e^{\frac{n+1}{2} + 1 - \frac{n}{2} - 1} = e^{\frac{1}{2}}$ : $(u_n)$ est **géométrique** de raison $\sqrt{e}$ (et, comme $\sqrt{e} > 1$, elle tend vers $+\infty$ : elle n'est pas convergente). **Réponse A.**

**3)** $v_n = \ln\left(e^{n + 2}\right) = n + 2$. **Réponse B.**

**4)** Raison $\sqrt{e} > 1$ et termes strictement positifs : $(u_n)$ est **croissante**. **Réponse A.**

**5)** $(v_n)$ est arithmétique de raison $1$ et de premier terme $2$ : $v_0 + \dots + v_n = (n + 1) \times \dfrac{v_0 + v_n}{2} = \dfrac{(n + 1)(n + 4)}{2}$. **Réponse B.**

**6)** $u_{2021} \times u_{2022} \times u_{2023} = e^{\frac{2021 + 2022 + 2023}{2} + 3} = e^{\frac{6066}{2} + 3} = e^{3033 + 3} = e^{3036}$. **Réponse C.**
""", checks=[
    "all(sum(k + 2 for k in range(m + 1)) == Rational((m + 1)*(m + 4), 2) for m in range(10))",
    "Rational(2021 + 2022 + 2023, 2) + 3 == 3036",
])

_add("bac-d-2023-sn-math-ex2", PROBA, r"""
**Exercice 2 (3 points)**

Selon des statistiques publiées en 2013 par l'ONS, $48\,\%$ de la population mauritanienne se trouve dans le milieu urbain et $52\,\%$ dans le milieu rural. D'autre part, selon l'Enquête Démographique et de Santé en Mauritanie (EDSM) 2019-2021 publiée en février 2022 par l'ANSADE (en collaboration avec le Ministère de la santé), le pourcentage de possession de moustiquaires imprégnées d'insecticides est $41\,\%$ dans le milieu rural contre $23\,\%$ dans le milieu urbain.

*NB : l'ONS est l'Office national des statistiques ; il s'appelle actuellement ANSADE (Agence Nationale de la Statistique et de l'Analyse Démographique et Économique).*

On choisit, au hasard, un Mauritanien. On suppose que le taux d'urbanisation n'a pas évolué. On note $A$ l'évènement « l'individu choisi est du milieu urbain » et $B$ l'évènement « l'individu choisi possède une moustiquaire imprégnée d'insecticide ». On désigne par $P_A(B)$ la probabilité de réaliser $B$ sachant que $A$ est réalisé.

**1)** Calculer $P(A)$ et vérifier que $P_A(B) = 0{,}23$.

**2)** En déduire les valeurs de $P(A \cap B)$ et $P(B)$, puis calculer $P_B(A)$.
""", r"""
**1)** $48\,\%$ de la population est urbaine : **$P(A) = 0{,}48$**. Parmi les urbains, $23\,\%$ possèdent une moustiquaire imprégnée : c'est la probabilité de $B$ sachant $A$, **$P_A(B) = 0{,}23$**.

De même $P(\overline{A}) = 0{,}52$ et $P_{\overline{A}}(B) = 0{,}41$.

**2)** $P(A \cap B) = P(A) \times P_A(B) = 0{,}48 \times 0{,}23 = \mathbf{0{,}1104}$.

Formule des probabilités totales ($A$ et $\overline{A}$ forment une partition) :
$$P(B) = P(A \cap B) + P(\overline{A}) \times P_{\overline{A}}(B) = 0{,}1104 + 0{,}52 \times 0{,}41 = 0{,}1104 + 0{,}2132 = \mathbf{0{,}3236}.$$

$$P_B(A) = \dfrac{P(A \cap B)}{P(B)} = \dfrac{0{,}1104}{0{,}3236} = \dfrac{276}{809} \approx \mathbf{0{,}341}.$$

Environ $34\,\%$ des personnes qui possèdent une moustiquaire imprégnée vivent en milieu urbain.
""", checks=[
    "close(Rational(48, 100)*Rational(23, 100), Rational(1104, 10000)) and close(Rational(1104, 10000) + Rational(52, 100)*Rational(41, 100), Rational(3236, 10000))",
    "close(Rational(1104, 3236), Rational(276, 809)) and abs(N(Rational(276, 809)) - 0.341) < 0.001",
])


# ═══════════════════════════════════ 2024 — session normale ═══════════════════

_add("bac-d-2024-sn-math-ex1", PROBA, r"""
**Exercice 1 (3 points)**

Une étude statistique a montré que, parmi les personnes consultées dans un centre médical, $8\,\%$ sont atteintes de la grippe, $10\,\%$ présentent les symptômes de la grippe et que, parmi les personnes atteintes de la grippe, $80\,\%$ en présentent les symptômes.

On choisit, au hasard, une personne consultée et on considère les événements :

$G$ : « La personne est atteinte de la grippe » ; $S$ : « La personne présente les symptômes de la grippe ».

Pour chacune des questions suivantes, une et une seule des réponses proposées est correcte.

| N° | Question | Réponse A | Réponse B | Réponse C |
|---|---|---|---|---|
| 1 | La probabilité $P(G)$ est : | $0{,}08$ | $0{,}1$ | $0{,}2$ |
| 2 | La probabilité $P_G(S)$ est : | $0{,}1$ | $0{,}8$ | $0{,}9$ |
| 3 | La probabilité $P(G \cap S)$ est : | $0{,}64$ | $0{,}08$ | $0{,}064$ |
| 4 | La probabilité $P(G \cap \overline{S})$ est : | $0{,}012$ | $0{,}016$ | $0{,}018$ |
| 5 | La probabilité $P(G \cup S)$ est : | $0{,}112$ | $0{,}116$ | $0{,}118$ |
| 6 | La probabilité $P_G(\overline{S})$ est : | $0{,}2$ | $0{,}4$ | $0{,}6$ |

Recopier sur la feuille de réponse et compléter le tableau ci-dessous en choisissant la bonne réponse. Aucune justification n'est demandée.

| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | | | | | | |
""", r"""
| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | A | B | C | B | B | A |

Données : $P(G) = 0{,}08$, $P(S) = 0{,}1$ et $P_G(S) = 0{,}8$.

**1)** $8\,\%$ des personnes ont la grippe : $P(G) = 0{,}08$. **Réponse A.**

**2)** Parmi les grippés, $80\,\%$ ont les symptômes : $P_G(S) = 0{,}8$. **Réponse B.**

**3)** $P(G \cap S) = P(G) \times P_G(S) = 0{,}08 \times 0{,}8 = 0{,}064$. **Réponse C.**

**4)** $P(G \cap \overline{S}) = P(G) - P(G \cap S) = 0{,}08 - 0{,}064 = 0{,}016$. **Réponse B.**

**5)** $P(G \cup S) = P(G) + P(S) - P(G \cap S) = 0{,}08 + 0{,}1 - 0{,}064 = 0{,}116$. **Réponse B.**

**6)** $P_G(\overline{S}) = 1 - P_G(S) = 1 - 0{,}8 = 0{,}2$ (ou $\dfrac{0{,}016}{0{,}08}$). **Réponse A.**
""", note="Corrigé des annales D 2010-2026 incohérent sur les questions 4 et 6 (il calcule P(G̅ ∩ S) et P_G̅(S̅), absents du sujet) : la correction suit le sujet officiel, lu sur le PDF (P(G ∩ S̅) et P_G(S̅)).", checks=[
    "close(Rational(8, 100)*Rational(8, 10), Rational(64, 1000)) and close(Rational(8, 100) - Rational(64, 1000), Rational(16, 1000))",
    "close(Rational(8, 100) + Rational(1, 10) - Rational(64, 1000), Rational(116, 1000)) and close(Rational(16, 1000)/Rational(8, 100), Rational(2, 10))",
])

_add("bac-d-2024-sn-math-ex2", EQDIFF, r"""
**Exercice 2 (2 points)**

À l'instant $t = 0$, on injecte à un patient, par voie intraveineuse, une dose d'un médicament. La concentration du médicament dans le sang $Q(t)$ est mesurée en $\text{mg}/\ell$ et le temps $t$ est en heures. On suppose que $Q(t)$ vérifie l'équation différentielle $(E) : y'(t) + 0{,}4y(t) = 0$ avec $Q(0) = 2$. Le médicament devient inefficace si $Q(t) \le 0{,}1$.

**1)** Montrer que la solution générale de l'équation $(E)$ est de la forme $y(t) = Ae^{-0{,}4t}$, $A \in \mathbb{R}$.

**2)** En déduire que l'expression de la concentration du médicament est $Q(t) = 2e^{-0{,}4t}$.

**3)** Déterminer la concentration du médicament, en $\text{mg}/\ell$, au bout de $5$ heures.

**4)** Déterminer le temps $t$ nécessaire pour que le médicament devienne inefficace.
""", r"""
**1)** $(E)$ s'écrit $y' = -0{,}4y$ : c'est une équation de la forme $y' = ay$ avec $a = -0{,}4$. Ses solutions sont les fonctions $t \mapsto Ae^{at}$, c'est-à-dire **$y(t) = Ae^{-0{,}4t}$, $A \in \mathbb{R}$**.

(Vérification : $y'(t) = -0{,}4Ae^{-0{,}4t}$, donc $y'(t) + 0{,}4y(t) = 0$.)

**2)** $Q$ est une solution de $(E)$, donc $Q(t) = Ae^{-0{,}4t}$, et $Q(0) = A = 2$. **$Q(t) = 2e^{-0{,}4t}$.**

**3)** $Q(5) = 2e^{-0{,}4 \times 5} = 2e^{-2} \approx 0{,}27$. **Au bout de 5 heures, la concentration est $2e^{-2} \approx 0{,}27\ \text{mg}/\ell$.**

**4)** $Q(t) \le 0{,}1 \iff 2e^{-0{,}4t} \le 0{,}1 \iff e^{-0{,}4t} \le 0{,}05 \iff -0{,}4t \le \ln 0{,}05 = -\ln 20$ (la fonction $\ln$ est croissante)
$$\iff t \ge \dfrac{\ln 20}{0{,}4} = 2{,}5\ln 20 \approx 7{,}49.$$

**Le médicament devient inefficace au bout de $2{,}5\ln 20 \approx 7{,}49$ heures, soit environ $7$ h $29$ min.**
""", checks=[
    "close(diff(2*exp(-Rational(2, 5)*t), t) + Rational(2, 5)*2*exp(-Rational(2, 5)*t), 0)",
    "abs(N(2*exp(-2)) - 0.27) < 0.005 and close(2*exp(-Rational(2, 5)*Rational(5, 2)*log(20)), Rational(1, 10)) and abs(N(Rational(5, 2)*log(20)) - 7.49) < 0.005",
])

# Corrigés rédigés « copie de bac » (content/corriges_copie/, voir _copie.py).
from _copie import appliquer as _copie  # noqa: E402

_copie(CORRECTIONS)
