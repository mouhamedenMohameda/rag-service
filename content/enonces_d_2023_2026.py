"""Énoncés — maths série D, sessions 2023 complémentaire à 2026 (25 exercices).

Source : recueil « Annales du Bac D, Mathématiques 2010-2026 » (texte des sujets).
Les barres de négation et les figures étaient perdues dans le texte : elles ont été
rétablies à partir de la logique des questions et du corrigé du recueil, et les
points douteux sont signalés dans la note admin de l'exercice. À comparer au PDF
officiel avant validation. Aucune correction ici : tout reste en brouillon.

Les exercices n'existent pas encore en base (squelettes à créer par
``scripts/seed_skeletons.py --from-year 2023 --to-year 2026 --only filiere=D,matiere=math``).
"""

ENONCES: dict[str, dict] = {}
SUITES = "Suites numériques"
PROBA = "Probabilités"
CPLX = "Nombres complexes"
LOGEXP = "Fonctions Logarithmes et Exponentielles"
EQDIFF = "Équations différentielles"
SRC = "Retranscrit depuis le recueil d'annales D (texte) ; à confirmer sur le PDF officiel."


def _add(eid: str, chapitre: str, enonce: str, chapitres: list[str] | None = None, note: str = "") -> None:
    assert eid not in ENONCES, eid
    ENONCES[eid] = {"chapitre": chapitre, "chapitres": [chapitre] + [c for c in (chapitres or []) if c != chapitre],
                    "enonce": enonce.strip(), "note": (note + " " + SRC).strip(), "replace_ocr": True}


# ═══════════════════════════ 2023 — session complémentaire ════════════════════

_add("bac-d-2023-sc-math-ex1", SUITES, r"""
**Exercice 1 (3 points)**

On considère la suite $(u_n)$ définie par : $u_0 = 1$ et, pour tout $n \in \mathbb{N}$, $u_{n+1} = \dfrac{1}{e}\sqrt{u_n}$. On définit : $v_n = \ln(u_n)$ et $w_n = v_n + 2$.

Parmi les réponses proposées, pour chaque question, une seule réponse est correcte.

| N° | Question | Réponse A | Réponse B | Réponse C |
|---|---|---|---|---|
| 1 | Valeur de $u_2$ | $\dfrac{1}{e}$ | $\left(\dfrac{1}{e}\right)^{3/2}$ | $\left(\dfrac{1}{e}\right)^{1/2}$ |
| 2 | Valeur de $v_1$ | $-1$ | $0$ | $1$ |
| 3 | Forme de $v_{n+1}$ | $\dfrac{1}{2}v_n + 1$ | $\dfrac{1}{e}v_n - 1$ | $\dfrac{1}{2}v_n - 1$ |
| 4 | Nature de $(w_n)$ | Géométrique | Arithmétique | Constante |
| 5 | Terme général de $w_n$ | $\left(\dfrac{1}{2}\right)^n$ | $\left(\dfrac{1}{2}\right)^{n-1}$ | $\left(\dfrac{1}{2}\right)^{n-2}$ |
| 6 | Expression de $u_n$ | $\dfrac{1}{e^2}\,e^{\left(\frac{1}{2}\right)^{n-1}}$ | (illisible dans le recueil) | (illisible dans le recueil) |

Recopier sur la feuille de réponse et compléter le tableau ci-dessous en choisissant la bonne réponse. Aucune justification n'est demandée.

| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | | | | | | |
""", note="Q6 : seule la réponse A (donnée par le corrigé du recueil) est lisible ; les réponses B et C sont illisibles dans le recueil et à reprendre sur le PDF officiel.")

_add("bac-d-2023-sc-math-ex2", PROBA, r"""
**Exercice 2 (3 points)**

Un feu tricolore à Nouakchott reste : rouge pendant $45$ s, vert pendant $33$ s et jaune pendant $2$ s. Un cycle complet dure donc $80$ s.

**1.** Une personne arrive devant ce feu entre $12$ h $00$ min et $12$ h $01$ min $20$ s ; l'instant d'arrivée, en secondes, suit la loi uniforme sur $[0\,;80]$. Calculer les probabilités des évènements :

$A$ : « la personne trouve le feu vert » ;

$B$ : « la personne trouve le feu rouge » ;

$C$ : « la personne trouve le feu rouge, sachant que son arrivée est dans l'intervalle $[20\,;70]$ ».

**2.** La durée de vie $X$ d'une ampoule (en heures) suit la loi exponentielle de paramètre $\lambda = 0{,}00002$.

**a)** Calculer la probabilité que l'ampoule dure plus de $30\,000$ heures.

**b)** Calculer la probabilité qu'elle dure plus de $30\,000$ heures sachant qu'elle a déjà duré $20\,000$ heures.
""", note="Le texte ne dit pas dans quel ordre se succèdent les couleurs au cours du cycle : le corrigé devra poser une hypothèse explicite (ordre du recueil à relire).")

_add("bac-d-2023-sc-math-ex3", CPLX, r"""
**Exercice 3 (4 points)**

Le plan complexe est muni d'un repère orthonormé direct $(O;\vec{u},\vec{v})$.

**1. Nombres complexes**

**a)** Déterminer les racines carrées du nombre complexe $15 + 8i$.

**b)** Résoudre dans $\mathbb{C}$ l'équation : $z^2 - (2 + 3i)z - 5 + i = 0$.

**2. Étude géométrique.** On considère les points $A$, $B$ et $C$ d'affixes respectives $z_A = 3 + 2i$, $z_B = -1 + i$, $z_C = 2 - 2i$. On définit la fonction : $f(z) = \dfrac{z + 1 - i}{z - 2 + 2i}$.

**a)** Placer les points $A$, $B$ et $C$ dans le repère.

**b)** Écrire le nombre complexe $f(z_A)$ sous forme algébrique, puis en déduire que le triangle $ABC$ est isocèle.

**c)** Résoudre dans $\mathbb{C}$ l'équation : $f(z) = i$. Interpréter graphiquement le résultat obtenu.

**d)** Déterminer puis construire l'ensemble $\Gamma$ des points $M$ d'affixe $z$ tels que $f(z)$ soit un imaginaire pur.

**3. Suite de nombres complexes.** Pour tout entier naturel $n$, on pose : $z_n = (z_B)^{4n}$, et on note $M_n$ le point d'affixe $z_n$.

**a)** Écrire $z_n$ sous forme trigonométrique.

**b)** Déterminer l'ensemble des entiers naturels $n$ pour lesquels le point $M_n$ appartient à l'axe des abscisses.
""")

_add("bac-d-2023-sc-math-ex4", LOGEXP, r"""
**Exercice 4 (5 points)**

**I. Équations différentielles**

**1.** Déterminer la solution générale de l'équation différentielle $(E)$ : $y'' + y = 2y'$.

**2.** Déterminer la solution $g$ de l'équation différentielle $(E)$ vérifiant les conditions : $g(0) = -1$ et $g(1) = 0$.

**II. Étude de fonction**

Soit $f$ la fonction définie sur $\mathbb{R}$ par : $f(x) = (x - 1)e^x + 1$. On note $\Gamma$ sa courbe représentative dans un repère orthonormé $(O;\vec{i},\vec{j})$.

**1. Limites et interprétation**

**a)** Calculer $\lim\limits_{x \to -\infty} f(x)$ et vérifier que $\lim\limits_{x \to +\infty} \dfrac{f(x)}{x} = +\infty$. Interpréter graphiquement ces résultats.

**b)** Montrer que la droite $(\Delta)$ d'équation $y = 1$ est une asymptote horizontale à la courbe $\Gamma$, puis étudier la position relative de $\Gamma$ par rapport à $(\Delta)$.

**2. Étude des variations**

**a)** Montrer que, pour tout réel $x$, $f'(x) = xe^x$, puis déterminer le signe de $f'(x)$ sur $\mathbb{R}$.

**b)** Dresser le tableau de variation de la fonction $f$.

**3. Convexité et représentation graphique**

**a)** Montrer que la courbe $\Gamma$ admet un point d'inflexion $A$, et déterminer ses coordonnées.

**b)** Déterminer une équation de la tangente $T$ à la courbe $\Gamma$ au point $A$.

**c)** Construire dans le repère : la droite $(\Delta)$, la tangente $T$ et la courbe $\Gamma$.
""", chapitres=[EQDIFF])

_add("bac-d-2023-sc-math-ex5", LOGEXP, r"""
**Exercice 5 (5 points)**

On considère la fonction $f$ définie sur $]0;+\infty[$ par $f(x) = (\ln x)(-1 + \ln x)$, et on note $(C)$ sa courbe représentative dans un repère orthonormé $(O;\vec{i},\vec{j})$.

**1. Limites**

**a)** Montrer que $\lim\limits_{x \to 0^+} f(x) = +\infty$, puis interpréter graphiquement le résultat.

**b)** Calculer $\lim\limits_{x \to +\infty} f(x)$ et $\lim\limits_{x \to +\infty} \dfrac{f(x)}{x}$. Interpréter graphiquement.

**2. Dérivée et variations**

**a)** Montrer que, pour tout $x > 0$, $f'(x) = \dfrac{-1 + 2\ln x}{x}$.

**b)** Calculer $f'(\sqrt{e})$, étudier le signe de $f'(x)$ et dresser le tableau de variation de $f$.

**3. Tangente, intersections et représentation graphique**

**a)** Déterminer une équation de la tangente $T$ à $(C)$ au point d'abscisse $1$.

**b)** Déterminer les points d'intersection de $(C)$ avec l'axe des abscisses.

**c)** Construire $(C)$ et $T$ dans le repère $(O;\vec{i},\vec{j})$.

**d)** Discuter graphiquement, suivant les valeurs du paramètre réel $m$, le nombre de solutions de l'équation : $(\ln x)^2 - \ln x + x = m$.

**4. Calcul d'aire**

**a)** Utiliser des intégrations par parties pour montrer que $\displaystyle\int_1^e \ln x\,dx = 1$ et calculer $J = \displaystyle\int_1^e (\ln x)^2\,dx$.

**b)** En déduire l'aire $\mathcal{A}$ de la partie du plan délimitée par $(C)$, l'axe des abscisses et les droites d'équations $x = 1$ et $x = e$.
""", note="Question 3.d : l'équation (ln x)² − ln x + x = m se lit f(x) + x = m, donc il faut tracer la droite y = m − x, non pas y = m : à vérifier sur le PDF officiel (le sujet du recueil dit « discuter graphiquement » sans préciser).")

# ═══════════════════════════ 2024 — session complémentaire ════════════════════

_add("bac-d-2024-sc-math-ex1", SUITES, r"""
**Exercice 1 (3 points)**

On considère les suites numériques $(U_n)$, $(V_n)$ et $(W_n)$ définies pour tout $n \in \mathbb{N}$ par : $U_n = \left(\dfrac{2}{3}\right)^n$, $V_n = \ln(U_n)$, $W_n = U_{n+1} - U_n$.

Pour chacune des questions suivantes, une et une seule des réponses proposées est correcte.

| N° | Question | Réponse A | Réponse B | Réponse C |
|---|---|---|---|---|
| 1 | La suite $(U_n)$ est | Positive | Croissante | Divergente |
| 2 | La valeur de $V_2$ est égale à | $\ln\left(\dfrac{3}{2}\right)$ | $2(\ln 2 - \ln 3)$ | $\dfrac{3}{2}\ln 2$ |
| 3 | La valeur de $W_1$ est égale à | $-\dfrac{2}{9}$ | $\dfrac{3}{2}$ | $\dfrac{6}{2}$ |
| 4 | La suite $(V_n)$ est | Géométrique | Arithmétique | Constante |
| 5 | Pour tout $n \in \mathbb{N}$, $W_n = \cdots$ | $\dfrac{3}{2}U_n$ | $\dfrac{1}{3}U_n$ | $-\dfrac{1}{3}U_n$ |
| 6 | La somme $V_0 + V_1 + V_2 + \dots + V_n$ en fonction de $n$ est | $\ln\left(\dfrac{2}{3}\right)\dfrac{n(n+1)}{2}$ | $-\dfrac{1}{3}\left[\left(\dfrac{3}{2}\right)^{n+1} - 1\right]$ | $\dfrac{3}{2} \times \dfrac{n(n+1)}{2}$ |

Recopier et compléter le tableau suivant en choisissant la bonne réponse. Aucune justification n'est demandée.

| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | | | | | | |
""", note="Q5 et Q6 : fractions et signes difficiles à lire dans le recueil ; à confirmer sur le PDF officiel.")

_add("bac-d-2024-sc-math-ex2", CPLX, r"""
**Exercice 2 (5 points)**

On considère le polynôme $P$ défini, pour tout nombre complexe $z$, par $P(z) = z^3 - (8 + i)z^2 + 21z - 8 + 19i$.

**1. a)** Montrer que le nombre complexe $z_0 = -i$ est une solution de l'équation $P(z) = 0$.

**b)** Déterminer les nombres complexes $a$ et $b$ tels que, pour tout $z \in \mathbb{C}$, $P(z) = (z + i)(z^2 + az + b)$.

**c)** Résoudre dans $\mathbb{C}$ l'équation $P(z) = 0$.

**2.** Le plan complexe est rapporté à un repère orthonormé $(O;\vec{u},\vec{v})$.

**a)** Placer les points $A$, $B$, $C$ et $D$ d'affixes respectives $z_A = -i$, $z_B = 4 - i$, $z_C = 4 + 3i$ et $z_D = 3i$.

**b)** Déterminer l'affixe de chacun des milieux des segments $[AC]$ et $[BD]$.

**c)** Écrire sous forme trigonométrique le nombre $\dfrac{z_A - 4 + i}{z_C - 4 + i}$ et en déduire la nature du quadrilatère $ABCD$.

**3. a)** Déterminer et construire l'ensemble $\Gamma_1$ des points $M$, d'affixe $z$, tels que $|z - 4 - 3i| = |z + i|$.

**b)** Déterminer et construire l'ensemble $\Gamma_2$ des points $M$, d'affixe $z$, tels que $\arg(z - 4 - 3i) - \arg(z + i) = \dfrac{\pi}{2}\ [\pi]$.

**c)** Déterminer l'intersection des ensembles $\Gamma_1$ et $\Gamma_2$.
""", note="Dans 2.c, le texte du recueil donne z_A − 4 + i : c'est z_A − z_B (avec z_B = 4 − i) ; z_C − 4 + i vaut z_C − z_B. Écriture conservée telle quelle.")

_add("bac-d-2024-sc-math-ex3", LOGEXP, r"""
**Exercice 3 (6 points)**

Soit $f$ la fonction définie sur $\mathbb{R}$ par $f(x) = (x + 1)(1 + e^{-x})$. On note $\Gamma$ sa courbe représentative dans un repère orthonormé $(O;\vec{i},\vec{j})$.

**1. a)** Calculer $\lim\limits_{x \to -\infty} f(x)$ et $\lim\limits_{x \to +\infty} f(x)$, puis vérifier et interpréter $\lim\limits_{x \to -\infty} \dfrac{f(x)}{x} = +\infty$.

**b)** Montrer que la droite $(\Delta)$ d'équation $y = x + 1$ est une asymptote oblique à la courbe $\Gamma$ en $+\infty$. Étudier leur position relative.

**2. a)** Montrer que, pour tout $x \in \mathbb{R}$, $f'(x) = 1 - xe^{-x}$.

**b)** Sachant que, pour tout $x \in \mathbb{R}$, $e^x > x$, montrer que, pour tout $x \in \mathbb{R}$, $f'(x) > 0$.

**c)** Dresser le tableau de variation de $f$.

**3. a)** Montrer que la courbe $\Gamma$ admet un point d'inflexion $A$ et préciser ses coordonnées.

**b)** Montrer que $\Gamma$ admet une tangente $T$ parallèle à la droite $(\Delta)$.

**c)** Construire $(\Delta)$, $T$ et $\Gamma$ dans le repère précédent.

**d)** Discuter graphiquement, suivant les valeurs du paramètre réel $m$, le nombre de solutions de l'équation $(m - 1)e^x = x + 1$.
""")

_add("bac-d-2024-sc-math-ex4", LOGEXP, r"""
**Exercice 4 (6 points)**

On définit sur $[0;+\infty[$ la fonction $g$ par : $g(0) = 0$ et, pour tout $x > 0$, $g(x) = 2x^2\ln x - x^2$. Soit $(C)$ la courbe représentative de $g$ dans un repère orthonormé $(O;\vec{i},\vec{j})$.

**1. a)** Étudier la continuité de $g$ à droite de $0$.

**b)** Montrer que $\lim\limits_{x \to 0^+} \dfrac{g(x) - g(0)}{x - 0} = 0$. Interpréter graphiquement cette limite.

**c)** Calculer $\lim\limits_{x \to +\infty} g(x)$ et vérifier que $\lim\limits_{x \to +\infty} \dfrac{g(x)}{x} = +\infty$. Interpréter graphiquement.

**2. a)** Montrer que $g'(x) = 4x\ln x$.

**b)** Dresser le tableau de variation de $g$.

**3.** Soit $h$ la restriction de $g$ à l'intervalle $I = [1;+\infty[$.

**a)** Montrer que $h$ est une bijection de $I$ sur un intervalle $J$ que l'on déterminera.

**b)** Dresser le tableau de variation de $h^{-1}$.

**4. a)** Montrer que l'équation $g(x) = 0$ admet, dans $I$, une unique solution $\alpha$ et que $1{,}6 < \alpha < 1{,}7$.

**b)** Construire $(C)$ et $(C')$ dans le repère $(O;\vec{i},\vec{j})$, où $(C')$ est la courbe représentative de $h^{-1}$.

**5. a)** Utiliser une intégration par parties pour calculer $\displaystyle\int_1^2 2x^2\ln x\,dx$.

**b)** En déduire l'aire $\mathcal{A}$ du domaine plan délimité par la courbe $(C)$, la droite d'équation $y = x$ et les droites d'équations respectives $x = 1$ et $x = 2$.
""")

# ═══════════════════════════ 2025 — session normale ═══════════════════════════

_add("bac-d-2025-sn-math-ex1", PROBA, r"""
**Exercice 1 (3 points)**

On dispose, à l'intérieur d'un carton, de $120$ fleurs de deux types : parfumées et non parfumées. Certaines de ces fleurs sont blanches et les autres sont rouges. On sait que :

- $25\,\%$ des fleurs sont parfumées ;
- $40\,\%$ des fleurs parfumées sont rouges ;
- $55\,\%$ des fleurs sont de couleur blanche.

On choisit, au hasard, une fleur et on suppose que toutes les fleurs ont la même probabilité d'être choisies. On considère les évènements suivants :

$S$ : « la fleur choisie est parfumée » ; $R$ : « la fleur choisie est de couleur rouge » ; $B$ : « la fleur choisie est de couleur blanche ».

Pour chacune des questions suivantes, une et une seule des réponses proposées est correcte.

| N° | Question | Réponse A | Réponse B | Réponse C |
|---|---|---|---|---|
| 1 | La probabilité $P(S)$ est | $0{,}25$ | $0{,}025$ | $0{,}4$ |
| 2 | La probabilité $P_S(R)$ est | $0{,}1$ | $0{,}25$ | $0{,}4$ |
| 3 | La probabilité $P(B)$ est | $0{,}4$ | $0{,}55$ | $0{,}6$ |
| 4 | La probabilité $P(B \cap S)$ est | $0{,}15$ | $0{,}55$ | $0{,}6$ |
| 5 | La probabilité $P(B \cap \overline{S})$ est | $0{,}25$ | $0{,}4$ | $0{,}55$ |
| 6 | La probabilité $P(S \cap R)$ est | $0{,}1$ | $0{,}4$ | $0{,}6$ |

Recopier sur la feuille de réponse et compléter le tableau ci-dessous en choisissant la bonne réponse. Aucune justification n'est demandée.

| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | | | | | | |
""", note="Q5 : la barre sur S (non parfumée) est perdue dans le recueil ; rétablie d'après les valeurs proposées (0,4 = 48/120).")

_add("bac-d-2025-sn-math-ex2", CPLX, r"""
**Exercice 2 (5 points)**

**1.** Pour tout nombre complexe $z$, on pose $P(z) = z^3 - (2 + 4i)z^2 - (2 - 8i)z + 4 - 12i$.

**a)** Calculer les racines carrées du nombre complexe $-8 + 6i$.

**b)** Résoudre, dans $\mathbb{C}$, l'équation $z^2 - (3 + i)z + 4 = 0$.

**c)** Déterminer le nombre complexe $z_0$ tel que, pour tout $z \in \mathbb{C}$, $P(z) = (z - z_0)\left(z^2 - (3 + i)z + 4\right)$.

**2.** Le plan complexe est rapporté à un repère orthonormé $(O;\vec{u},\vec{v})$. Placer les points $A$, $B$ et $C$ d'affixes respectives $z_A = 1 - i$, $z_B = 2 + 2i$ et $z_C = -1 + 3i$.

**3.** Pour tout nombre complexe $z \neq 1 - i$, on pose $f(z) = \dfrac{z + 1 - 3i}{z - 1 + i}$.

**a)** Vérifier que $f(z_B) = -i$ et en déduire la nature du triangle $ABC$.

**b)** Déterminer et construire l'ensemble des points $M$ d'affixe $z$ tels que $f(z)$ soit imaginaire pur.

**4.** Pour tout entier $n \in \mathbb{N}^*$, on pose $z_n = (z_A)^n$ et soit $M_n$ le point d'affixe $z_n$.

**a)** Déterminer les entiers $n$ pour lesquels le point $M_n$ appartient à l'axe des abscisses.

**b)** Montrer que le point $M_{2025}$ appartient à la droite $(OA)$.
""")

_add("bac-d-2025-sn-math-ex3", LOGEXP, r"""
**Exercice 3 (6 points)**

Soit $f$ la fonction définie sur $\mathbb{R}$ par $f(x) = (e^x - x - 2)e^{-x}$. On note $\Gamma$ sa courbe représentative dans un repère orthonormé $(O;\vec{i},\vec{j})$.

**1. a)** Montrer que, pour tout $x \in \mathbb{R}$, $f(x) = 1 - \dfrac{x + 2}{e^x}$.

**b)** Justifier que $\lim\limits_{x \to -\infty} f(x) = +\infty$ et $\lim\limits_{x \to -\infty} \dfrac{f(x)}{x} = -\infty$, puis interpréter graphiquement.

**c)** Calculer $\lim\limits_{x \to +\infty} f(x)$ et en déduire que la courbe $\Gamma$ possède une asymptote horizontale $D$.

**2.** Montrer que, pour tout $x \in \mathbb{R}$, $f'(x) = (x + 1)e^{-x}$. Dresser le tableau de variation de $f$.

**3.** Soit $h$ la restriction de $f$ sur l'intervalle $I = [-1;+\infty[$.

**a)** Montrer que $h$ est une bijection de $I$ sur un intervalle $J$ que l'on déterminera.

**b)** Dresser le tableau de variation de $h^{-1}$.

**4. a)** Montrer que l'équation $f(x) = 0$ admet, sur $\mathbb{R}$, deux solutions $\alpha$ et $\beta$ avec $\alpha > \beta$. Justifier que $1{,}1 < \alpha < 1{,}2$.

**b)** Construire $D$, $\Gamma$ et $\Gamma'$ ($\Gamma'$ étant la courbe représentative de $h^{-1}$).

**5. a)** À l'aide d'une intégration par parties, calculer la valeur de l'intégrale $\displaystyle\int_0^1 xe^{-x}\,dx$.

**b)** Calculer l'aire $\mathcal{A}$ du domaine délimité par la courbe $\Gamma$, l'asymptote horizontale $D$ et les deux droites d'équations respectives $x = 0$ et $x = 1$.
""")

_add("bac-d-2025-sn-math-ex4", LOGEXP, r"""
**Exercice 4 (6 points)**

Soit $f$ la fonction définie sur l'intervalle $I = ]0;+\infty[$ par $f(x) = \dfrac{x}{2} - \dfrac{\ln x}{2x}$, et soit $(C)$ sa courbe représentative dans un repère orthonormé $(O;\vec{i},\vec{j})$.

**1.** On considère la fonction $g$ définie sur $I$ par $g(x) = x^2 - 1 + \ln x$.

**a)** Calculer $g'(x)$ pour tout $x \in I$ et étudier les variations de $g$.

**b)** Calculer $g(1)$, puis en déduire le signe de $g$ sur $I$.

**2. a)** Calculer $\lim\limits_{x \to 0^+} f(x)$ et $\lim\limits_{x \to +\infty} f(x)$.

**b)** Montrer que $(C)$ admet deux asymptotes dont l'une est la droite $\Delta$ d'équation $y = \dfrac{x}{2}$. Étudier la position relative de $(C)$ et $\Delta$.

**3. a)** Montrer que, pour tout $x > 0$, $f'(x) = \dfrac{g(x)}{2x^2}$ ($g$ étant la fonction définie à la question 1).

**b)** En déduire le signe de $f'$ puis dresser le tableau de variation de la fonction $f$.

**4. a)** Montrer que $(C)$ admet une tangente $T$ parallèle à $\Delta$ et en donner une équation.

**b)** Construire la courbe $(C)$, l'asymptote $\Delta$ et la tangente $T$ dans le même repère.

**c)** Discuter graphiquement, suivant les valeurs du paramètre réel $m$, le nombre de solutions de l'équation $\ln x + 2mx = 0$.

**5.** Soit $(u_n)$ la suite définie, pour tout entier naturel $n$ non nul, par $u_n = f\left(\dfrac{1}{n}\right)$. Montrer que la suite $(u_n)$ est croissante et calculer sa limite.
""", chapitres=[SUITES])

# ═══════════════════════════ 2025 — session complémentaire ════════════════════

_add("bac-d-2025-sc-math-ex1", SUITES, r"""
**Exercice 1 (3 points)**

On considère les deux suites $(u_n)$ et $(v_n)$ définies par : $u_n = 2 - n$ et $v_n = \dfrac{1}{e} \times 3^n$.

Pour tout $n \in \mathbb{N}$, soient $w_n = e^{u_n}$, $x_n = \ln(v_n)$ et $S_n = w_1 + w_2 + \dots + w_n$.

Pour chacune des six questions suivantes, une et une seule des réponses proposées est correcte.

| N° | Question | Réponse A | Réponse B | Réponse C |
|---|---|---|---|---|
| 1 | La valeur de $w_2$ est égale à | $-1$ | $0$ | $1$ |
| 2 | La valeur de $x_2$ est égale à | $1 + 2\ln 3$ | $2\ln 3 - 1$ | $1 - 2\ln 3$ |
| 3 | La suite $(S_n)$ est géométrique de raison | $\dfrac{1}{e}$ | $e$ | $e^2$ |
| 4 | Le terme général de la suite $(x_n)$ est | $1 + n\ln 3$ | $n\ln 3 - 1$ | $1 - n\ln 3$ |
| 5 | $S_{n+1}$ s'écrit sous la forme | $e^{-1-u_n}$ | $e^{-u_n}$ | $e^{-1+u_n}$ |
| 6 | $\lim\limits_{n \to +\infty} S_n$ est égale à | $\dfrac{e}{e - 1}$ | $\dfrac{e^2}{e - 1}$ | $\dfrac{e^3}{e - 1}$ |

Recopier sur la feuille de réponse et compléter le tableau ci-dessous en choisissant la bonne réponse. Aucune justification n'est demandée.

| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | | | | | | |
""", note="Q3 et Q5 : énoncés mal formulés dans le recueil (S_n n'est pas une suite géométrique ; l'expression de S_{n+1} est ambiguë). À reprendre sur le PDF officiel avant de corriger.")

_add("bac-d-2025-sc-math-ex2", CPLX, r"""
**Exercice 2 (5 points)**

**1.** On considère le polynôme $P$ défini pour tout nombre complexe $z$ par : $P(z) = z^3 - (1 + 5i)z^2 - (10 - 6i)z + 16 + 8i$.

**a)** Calculer $P(2)$ et déterminer les nombres $a$ et $b$ tels que, pour tout $z \in \mathbb{C}$, $P(z) = (z - 2)(z^2 + az + b)$.

**b)** Écrire le nombre complexe $(3 + i)^2$ sous forme algébrique.

**c)** Résoudre, dans $\mathbb{C}$, l'équation $P(z) = 0$.

**2.** Le plan complexe est rapporté à un repère orthonormé $(O;\vec{u},\vec{v})$.

**a)** Placer les points $A$, $B$ et $C$ d'affixes respectives $z_A = 2$, $z_B = 1 + 3i$ et $z_C = -2 + 2i$.

**b)** Déterminer l'affixe $z_I$ du point $I$ milieu du segment $[AC]$.

**c)** Montrer que $|z_I - z_A| = |z_I - z_B| = |z_I - z_C|$ puis en déduire que le point $I$ est le centre du cercle circonscrit au triangle $ABC$.

**3.** Pour tout nombre complexe $z \neq -2 + 2i$, on pose $f(z) = \dfrac{z - 2}{z + 2 - 2i}$.

**a)** Déterminer et construire l'ensemble $\Gamma_1$ des points $M$, d'affixe $z$, tels que $\arg\left(f(z)\right) = \dfrac{\pi}{2}\ [\pi]$.

**b)** Déterminer et construire l'ensemble $\Gamma_2$ des points $M$, d'affixe $z$, tels que $|f(z)| = 1$.

**c)** Déterminer et construire l'ensemble $\Gamma_3$ des points $M$, d'affixe $z$, tels que $f(z) = \overline{f(z)}$.
""", note="3.c : la barre de conjugaison est perdue dans le recueil ; rétablie (f(z) = conjugué de f(z), c'est-à-dire f(z) réel).")

_add("bac-d-2025-sc-math-ex3", LOGEXP, r"""
**Exercice 3 (5,5 points)**

Soit $f$ la fonction définie sur $\mathbb{R}$ par $f(x) = 1 - x + xe^{-x}$. On note $\Gamma$ sa courbe représentative dans un repère orthonormé $(O;\vec{i},\vec{j})$.

**1. a)** Justifier que $\lim\limits_{x \to -\infty} f(x) = -\infty$ et $\lim\limits_{x \to +\infty} f(x) = -\infty$.

**b)** Calculer et interpréter graphiquement $\lim\limits_{x \to +\infty} \dfrac{f(x)}{x}$.

**c)** Calculer $\lim\limits_{x \to +\infty} \left(f(x) + x - 1\right)$ et en déduire que la droite $D$ d'équation $y = -x + 1$ est une asymptote oblique à $\Gamma$. Déterminer la position relative de $D$ et $\Gamma$.

**2. a)** Montrer que $f'(x) = \dfrac{1 - e^x - x}{e^x}$, $\forall x \in \mathbb{R}$ (où $f'$ est la dérivée de $f$).

**b)** Étudier le signe des expressions $1 - e^x$ et $-x$ sur chacun des intervalles $]-\infty;0[$ et $[0;+\infty[$ puis en déduire le signe de $f'(x)$.

**c)** Dresser le tableau de variation de $f$.

**3. a)** Démontrer que la courbe $\Gamma$ admet une seule tangente $T$ parallèle à la droite $D$, puis déterminer une équation de cette tangente.

**b)** Démontrer que l'équation $f(x) = 0$ admet deux solutions $\alpha$ et $\beta$ dans $\mathbb{R}$ telles que : $-0{,}9 < \alpha < -0{,}8$ et $1{,}3 < \beta < 1{,}4$.

**c)** Construire $D$, $T$ et $\Gamma$ dans le même repère $(O;\vec{i},\vec{j})$.
""")

_add("bac-d-2025-sc-math-ex4", LOGEXP, r"""
**Exercice 4 (5,5 points)**

On considère la fonction $f$ définie sur $]0;+\infty[$ par $f(x) = \dfrac{2 + (x + 2)\ln x}{x}$ et on note $(C)$ sa courbe représentative dans un repère orthonormé $(O;\vec{i},\vec{j})$.

Soit $g$ la fonction définie sur $]0;+\infty[$ par $g(x) = x - 2\ln x$ ; sa courbe $(C_g)$ est donnée par la figure du sujet.

*Description de la figure* : $(C_g)$ décroît jusqu'à son minimum d'abscisse $2$, puis croît ; elle reste au-dessus de l'axe des abscisses (repère gradué de $1$ à $7$ en abscisse et de $1$ à $4$ en ordonnée).

**1.** Étudier, graphiquement, les variations de $g$ et en déduire qu'elle est positive.

**2. a)** Montrer que $\lim\limits_{x \to 0^+} f(x) = -\infty$ et interpréter graphiquement cette limite.

**b)** Montrer que $\lim\limits_{x \to +\infty} f(x) = +\infty$ puis calculer et interpréter graphiquement $\lim\limits_{x \to +\infty} \dfrac{f(x)}{x}$.

**3.** Montrer que, $\forall x \in ]0;+\infty[$, $f'(x) = \dfrac{g(x)}{x^2}$ puis dresser le tableau de variation de $f$.

**4. a)** Montrer que $f$ est une bijection de $]0;+\infty[$ sur un intervalle $J$ à préciser.

**b)** Construire $(C)$ et $(C')$, où $(C')$ est la courbe représentative de la réciproque $f^{-1}$ de $f$.

**5. a)** En utilisant une intégration par parties, calculer l'intégrale $K = \displaystyle\int_1^e \ln x\,dx$.

**b)** Vérifier que, $\forall x \in ]0;+\infty[$, $f(x) = \dfrac{2}{x} + \ln x + \dfrac{2\ln x}{x}$.

**c)** Déduire l'aire $\mathcal{S}$ du domaine délimité par la courbe $(C)$, l'axe des abscisses et les deux droites d'équations respectives $x = 1$ et $x = e$.
""", note="La figure de g est remplacée par une description (minimum en x = 2, g(2) = 2 − 2 ln 2 > 0) ; la figure officielle est à ajouter.")

# ═══════════════════════════ 2026 — session normale ═══════════════════════════

_add("bac-d-2026-sn-math-ex1", PROBA, r"""
**Exercice 1 (3 points)**

Le paludisme est une maladie parasitaire transmise par les moustiques Anophèles infectés. Un test de diagnostic rapide (TDR) permet de détecter la présence du parasite dans le sang. Selon le laboratoire fabricant :

- la probabilité qu'une personne malade ait un test positif est de $0{,}96$ ;
- la probabilité qu'une personne non malade ait un test positif est de $0{,}02$.

Un dépistage systématique est réalisé sur une population cible de $1600$ individus. Les résultats montrent que $21\,\%$ de cette population est atteinte de la maladie. On choisit au hasard un individu de cette population et on considère les évènements :

$M$ : « l'individu est malade » et $T$ : « le test de l'individu est positif ».

Soit $I$ : « l'intervalle de confiance à $95\,\%$ de la proportion d'individus malades dans cette population ».

Pour chacune des questions suivantes, une seule réponse est correcte.

| N° | Question | Réponse A | Réponse B | Réponse C |
|---|---|---|---|---|
| 1 | La probabilité $P(M)$ est | $0{,}96$ | $0{,}21$ | $0{,}02$ |
| 2 | La probabilité $P_M(T)$ est | $0{,}03$ | $0{,}94$ | $0{,}96$ |
| 3 | La probabilité $P_{\overline{M}}(T)$ est | $0{,}02$ | $0{,}08$ | $0{,}09$ |
| 4 | La probabilité $P(M \cap T)$ est | $0{,}2016$ | $0{,}2025$ | $0{,}2026$ |
| 5 | La probabilité $P(T)$ est | $0{,}0288$ | $0{,}1974$ | $0{,}2174$ |
| 6 | L'intervalle $I$ est égal à | $[0{,}125\,;0{,}175]$ | $[0{,}185\,;0{,}235]$ | $[0{,}125\,;0{,}175]$ |

Recopier sur la feuille de réponse et compléter le tableau ci-dessous en choisissant la bonne réponse. Aucune justification n'est demandée.

| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | | | | | | |
""", note="Q3 : barre sur M perdue dans le recueil, rétablie (0,02 est donné dans l'énoncé). Q6 : les réponses A et C sont identiques dans le recueil ; l'intervalle de confiance au niveau 95 % est [f − 1/√n ; f + 1/√n]. À confirmer sur le PDF officiel. L'intervalle de confiance n'est pas toujours au programme de la série D : à vérifier.")

_add("bac-d-2026-sn-math-ex2", CPLX, r"""
**Exercice 2 (5,5 points)**

Le plan complexe est rapporté à un repère orthonormé $(O;\vec{u},\vec{v})$.

**1.** Pour tout nombre complexe $z$, on pose $P(z) = z^3 - (2 + i)z^2 - (1 - 4i)z - 6 - 3i$.

**a)** Calculer $P(3)$ et déterminer les nombres $a$ et $b$ tels que, pour tout $z \in \mathbb{C}$, $P(z) = (z - 3)(z^2 + az + b)$.

**b)** Écrire le nombre complexe $(1 - 3i)^2$ sous forme algébrique.

**c)** Résoudre, dans $\mathbb{C}$, l'équation $P(z) = 0$.

**2.** Soient $A$, $B$ et $C$ les points d'affixes respectives $z_A = -1 + 2i$, $z_B = -i$ et $z_C = 3$.

**a)** Placer les points $A$, $B$ et $C$ dans le repère $(O;\vec{u},\vec{v})$.

**b)** Déterminer l'affixe du point $D$ tel que $ABCD$ soit un parallélogramme.

**c)** Déterminer et construire l'ensemble $\Gamma$ des points $M$ du plan, d'affixe $z$, tels que le nombre $\dfrac{z - 3}{z + 1 - 2i}$ soit imaginaire pur.

**3.** Soit $I$ le centre du parallélogramme $ABCD$. On pose $z_0 = 1$ et, pour tout entier naturel $n$, $z_n = (z_1)^n$ où $z_1 = z_I$ ; soit $M_n$ le point d'affixe $z_n$.

**a)** Vérifier que $z_1 = 1 + i$ puis écrire le nombre $z_n$ sous forme exponentielle.

**b)** Déterminer l'ensemble des entiers naturels $n$ pour lesquels on a $OM_n \ge 2026$.

**4.** Pour tout entier naturel $n$, on pose $u_n = |z_{n+1} - z_n|$.

**a)** Montrer que $(u_n)$ est une suite géométrique. Déterminer sa raison et son premier terme.

**b)** Exprimer la somme des longueurs $M_0M_1 + M_1M_2 + \dots + M_nM_{n+1}$ en fonction de $n$.
""", chapitres=[SUITES])

_add("bac-d-2026-sn-math-ex3", LOGEXP, r"""
**Exercice 3 (6,5 points)**

**1. a)** Résoudre l'équation différentielle $(E)$ : $y'' - 4y' + 3y = 0$.

**b)** Déterminer la solution $h$ de $(E)$ dont la courbe, dans un repère orthonormé, passe par le point $P(0;-2)$ et admet en ce point une tangente horizontale.

**2.** Soit $f$ la fonction définie sur $\mathbb{R}$ par $f(x) = e^{3x} - 3e^x$. On note $\Gamma$ sa courbe représentative dans un repère orthonormé $(O;\vec{i},\vec{j})$.

**a)** Justifier que $\lim\limits_{x \to -\infty} f(x) = 0$. Interpréter graphiquement.

**b)** Vérifier que $\lim\limits_{x \to +\infty} f(x) = +\infty$ puis calculer et interpréter graphiquement $\lim\limits_{x \to +\infty} \dfrac{f(x)}{x}$.

**c)** Montrer que, pour tout $x \in \mathbb{R}$, $f'(x) = 3e^x(e^{2x} - 1)$ puis dresser le tableau de variation de $f$.

**3. a)** Déterminer les points d'intersection de $\Gamma$ avec les axes $(Ox)$ et $(Oy)$.

**b)** Déterminer le point de $\Gamma$ où la tangente $T$ en ce point est parallèle à l'axe $(Ox)$.

**4.** Soit $g$ la restriction de $f$ sur l'intervalle $I = [0;+\infty[$.

**a)** Montrer que $g$ réalise une bijection de $I$ sur un intervalle $J$ à déterminer.

**b)** En déduire le tableau de variation de la réciproque $g^{-1}$ de $g$ à partir de celui de $f$.

**c)** Calculer et interpréter graphiquement $\lim\limits_{x \to -2^+} \dfrac{g^{-1}(x)}{x + 2}$.

**d)** Soit $\Gamma'$ la courbe de $g^{-1}$. Construire $\Gamma$, $\Gamma'$ et $T$ dans le repère $(O;\vec{i},\vec{j})$.

**5.** Discuter graphiquement, suivant les valeurs du paramètre réel $m$, le nombre de solutions de l'équation $e^{2x} + me^{-x} - 3 = 0$.
""", chapitres=[EQDIFF])

_add("bac-d-2026-sn-math-ex4", LOGEXP, r"""
**Exercice 4 (5 points)**

Soit $f$ la fonction définie sur $]0;+\infty[$ par $f(x) = x - 2 - \dfrac{2\ln x}{x}$, et soit $(C)$ sa courbe représentative dans un repère orthonormé $(O;\vec{i},\vec{j})$.

**1.** Soit $u$ la fonction définie sur $]0;+\infty[$ par $u(x) = x^2 - 2 + 2\ln x$.

**a)** Dresser le tableau de variation de $u$.

**b)** Montrer que l'équation $u(x) = 0$ admet une unique solution $\alpha$ et que $1{,}2 < \alpha < 1{,}3$.

**c)** En déduire le signe de $u(x)$ sur $]0;+\infty[$.

**2. a)** Calculer $\lim\limits_{x \to 0^+} f(x)$ et $\lim\limits_{x \to +\infty} f(x)$.

**b)** Montrer que la courbe $(C)$ admet une asymptote oblique $D$ et étudier leur position relative.

**3. a)** Montrer que $f'(x) = \dfrac{u(x)}{x^2}$, puis dresser le tableau de variation de $f$.

**b)** Construire la courbe $(C)$ et son asymptote $D$ dans le repère $(O;\vec{i},\vec{j})$.

**4.** Pour tout entier naturel non nul $n$, on pose $A(n) = \displaystyle\int_1^n \dfrac{2\ln x}{x}\,dx$. Exprimer $A(n)$ en fonction de $n$ et interpréter graphiquement sa valeur.
""")

# ═══════════════════════════ 2026 — session complémentaire ════════════════════

_add("bac-d-2026-sc-math-ex1", SUITES, r"""
**Exercice 1 (3 points)**

On considère les suites $(u_n)$ et $(v_n)$ définies par $u_0 = 2$ et, pour tout $n \in \mathbb{N}$, $u_{n+1} = 3u_n + 4^n$ et $v_n = 4u_n - u_{n+1}$.

Pour chacune des six questions suivantes, une seule des réponses proposées est correcte.

| N° | Question | Réponse A | Réponse B | Réponse C |
|---|---|---|---|---|
| 1 | La valeur de $v_1$ est égale à | $3$ | $7$ | $28$ |
| 2 | Pour tout $n \in \mathbb{N}$, on a $v_n = \dots$ | $3u_n - 4^n$ | $u_n + 4^n$ | $u_n - 4^n$ |
| 3 | Le terme général de $(v_n)$ est | $3^n$ | $4^n$ | $2 \times 3^n$ |
| 4 | Pour tout $n \in \mathbb{N}$, on a $u_n = \dots$ | $4^n - 3^n$ | $4^n + 3^n$ | $3 \times 4^n$ |
| 5 | La suite $(u_n)$ est une suite | croissante | décroissante | non monotone |
| 6 | La somme $S_n = u_0 + u_1 + \dots + u_n$ est égale à | $\dfrac{3^{n+1} - 3}{2}$ | $\dfrac{4^{n+1} - 4}{3}$ | $\dfrac{2 \times 4^{n+1} + 3^{n+2} - 5}{6}$ |

Recopier sur la feuille de réponse et compléter le tableau ci-dessous en choisissant, sans justification, la bonne réponse.

| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | | | | | | |
""", note="Q6 : fractions reconstituées à partir du texte du recueil (exponentielles mal lues) ; à confirmer sur le PDF officiel.")

_add("bac-d-2026-sc-math-ex2", LOGEXP, r"""
**Exercice 2 (5,5 points)**

Soit $f$ la fonction définie sur $]0;+\infty[$ par $f(x) = \dfrac{2x^2 - 1 - 2\ln x}{x^2}$ et $(C)$ sa courbe représentative dans un repère orthonormé $(O;\vec{i},\vec{j})$.

**1. a)** Montrer que $\lim\limits_{x \to 0^+} f(x) = +\infty$ puis interpréter graphiquement le résultat.

**b)** Montrer que $\lim\limits_{x \to +\infty} f(x) = 2$ et déduire que la courbe $(C)$ admet une asymptote $(D)$ à préciser.

**c)** Étudier la position relative de $(C)$ et $(D)$.

**2. a)** Montrer que $f'(x) = \dfrac{4\ln x}{x^3}$.

**b)** Dresser le tableau de variation de $f$.

**3.** Soit $g$ la restriction de $f$ sur l'intervalle $I = [1;+\infty[$.

**a)** Montrer que $g$ est une bijection de $I$ sur un intervalle $J$ que l'on déterminera.

**b)** Dresser le tableau de variation de $g^{-1}$.

**4.** Construire $(D)$, $(C)$ et $(C')$, $(C')$ étant la courbe représentative de $g^{-1}$.
""")

_add("bac-d-2026-sc-math-ex3", CPLX, r"""
**Exercice 3 (6 points)**

Le plan complexe est muni d'un repère orthonormé $(O;\vec{u},\vec{v})$. On considère les points $A$, $B$ et $C$ d'affixes respectives $z_A = 2\sqrt{3} + 2i$, $z_B = 4i$ et $z_C = 2 + 2i$.

**1.** Montrer que le triangle $OAB$ est équilatéral et placer les points $A$, $B$ et $C$.

**2. a)** Déterminer le conjugué $\overline{z_C}$ de $z_C$ et montrer que $(z_C)^2 = 2 \times z_B$.

**b)** Écrire $z_C$ sous forme exponentielle.

**c)** Montrer que $(z_C)^{2026}$ est imaginaire pur et que $(z_B)^{2026}$ est réel.

**3. a)** Montrer que $\dfrac{z_A}{z_C} = \dfrac{1 + \sqrt{3}}{2} + \dfrac{1 - \sqrt{3}}{2}i$.

**b)** Justifier que $z_A = 4\left(\cos\dfrac{\pi}{6} + i\sin\dfrac{\pi}{6}\right)$.

**c)** Déterminer $\arg\dfrac{z_A}{z_C}$ et déduire les valeurs exactes de $\cos\left(-\dfrac{\pi}{12}\right)$ et $\sin\left(-\dfrac{\pi}{12}\right)$.

**4. a)** Déterminer et construire l'ensemble des points $M$ du plan d'affixe $z$ tels que $|z - 4i| = |z - 2 - 2i|$.

**b)** Montrer que l'ensemble des points $M$ du plan d'affixe $z$ tels que $|z - 4i| = 2$ est un cercle ; déterminer son centre et son rayon.
""", note="Les barres de conjugaison sont perdues dans le recueil : la partie 2 est rétablie d'après son corrigé ((z_C)² = (2+2i)² = 8i = 2 z_B, et z_C = 2√2 e^{iπ/4}). À confirmer sur le PDF officiel.")

_add("bac-d-2026-sc-math-ex4", LOGEXP, r"""
**Exercice 4 (5,5 points)**

**I)** Le tableau de variation ci-dessous est celui d'une fonction $g$ définie sur $\mathbb{R}$ par $g(x) = (1 - x)e^{-x} + a$, où $a$ est un nombre réel. Soit $(C)$ la courbe de $g$ dans un repère orthonormé.

| $x$ | $-\infty$ | | $2$ | | $+\infty$ |
|---|---|---|---|---|---|
| $g'(x)$ | | $-$ | $0$ | $+$ | |
| $g(x)$ | $+\infty$ | $\searrow$ | $1 - e^{-2}$ | $\nearrow$ | $1$ |

**1.** Montrer que $(C)$ admet une asymptote horizontale à préciser.

**2.** Donner une équation de la tangente à $(C)$ au point d'abscisse $2$.

**3.** Montrer que $a = 1$.

**4.** Montrer que $g(x)$ est positive pour tout réel $x$.

**II)** Soit $f$ la fonction définie sur $\mathbb{R}$ par $f(x) = x + xe^{-x}$ et $\Gamma$ sa courbe représentative dans un repère orthonormé $(O;\vec{i},\vec{j})$.

**1. a)** Calculer $\lim\limits_{x \to -\infty} f(x)$ et $\lim\limits_{x \to -\infty} \dfrac{f(x)}{x}$ puis interpréter graphiquement.

**b)** Calculer $\lim\limits_{x \to +\infty} f(x)$ et $\lim\limits_{x \to +\infty} \left(f(x) - x\right)$ puis interpréter graphiquement.

**2. a)** Montrer que pour tout réel $x$, $f'(x) = g(x)$.

**b)** Dresser le tableau de variation de $f$.

**3. a)** Calculer, à l'aide d'une intégration par parties, l'intégrale $I = \displaystyle\int_0^1 xe^{-x}\,dx$.

**b)** En déduire l'aire de la partie du plan délimitée par $\Gamma$, l'axe $(Ox)$ et les droites d'équations $x = 0$ et $x = 1$.
""", note="Tableau de g : g(2) = (1−2)e⁻² + a = a − e⁻² = 1 − e⁻² donne bien a = 1 (question I.3) ; la limite en +∞ vaut a = 1 et celle en −∞ est +∞.")
