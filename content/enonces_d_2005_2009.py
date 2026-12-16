"""Énoncés des sujets de maths série D 2005-2009 (sessions normale et complémentaire).

Cases vides en base. Retranscrits à la main, page par page (lecture de l'image),
depuis le recueil « ANNALE Mathématiques BAC D 2005-2014 » publié sur
sigmaths.net (annale_serie_D_2005-2014_corr.pdf) : sujets avec l'en-tête
officiel (Direction des examens et de l'évaluation), suivis d'un corrigé.

Les coquilles du recueil sont corrigées dans le texte et signalées dans la note.
Non repris : le problème de 2006 session normale (figure absente du recueil et
énoncé incohérent, à reprendre sur le sujet original).

Chargé par scripts/load_enonces.py (brouillon : rien n'est validé).
"""

ENONCES: dict[str, dict] = {}

SRC = "Source : recueil « ANNALE Mathématiques BAC D 2005-2014 » (sigmaths.net), retranscrit page par page."


def _add(eid: str, chapitre: str, enonce: str, chapitres: list[str] | None = None, note: str = "") -> None:
    assert eid not in ENONCES, eid
    ENONCES[eid] = {"chapitre": chapitre, "chapitres": chapitres or [], "enonce": enonce.strip(),
                    "note": (note + " " + SRC).strip(), "replace_ocr": False}


FN = "Fonctions Logarithmes et Exponentielles"
CPLX = "Nombres complexes"
PROBA = "Probabilités"
SUITES = "Suites numériques"
INTEG = "Intégration et Primitives"
LIM = "Fonctions numériques (Limites et Continuité)"


# ═══════════════════════════════════ 2005 — session normale ═══════════════════

_add("bac-d-2005-sn-math-ex1", PROBA, r"""
**Exercice 1 (3 points)**

Un jeu de tir est formé d'un dispositif lançant, de façon aléatoire, une flèche en direction d'une cible sous la forme d'un ruban constitué de 30 cases identiques, dont certaines portent des chiffres et d'autres sont vides, comme l'indique la figure ci-dessous.

| 9 cases vides | 0 | 0 | 0 | 1 | 1 | 2 | 2 | 1 | 1 | 0 | 0 | 0 | 9 cases vides |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

(On ne demande pas de reproduire la figure sur la copie.)

On admet que lors de chaque tir, la flèche atteint toujours une case et une seule de la cible et que les cases ont la même probabilité d'être atteintes par la flèche.

- Si la flèche atteint une case portant le chiffre 2, alors le joueur gagne 2700 UM.
- Si la flèche atteint une case portant le chiffre 1, alors le joueur gagne 900 UM.
- Si la flèche atteint une case portant le chiffre 0, alors le joueur ne gagne rien et ne perd rien.
- Si la flèche atteint une case vide, alors le joueur perd $n$ ouguiyas, où $n$ est un réel strictement positif.

**1°) a)** Soit $X$ la variable aléatoire qui associe à chaque tir ce que le joueur gagne, compté négativement quand il perd. Déterminer l'ensemble des valeurs de $X$ et donner sa loi de probabilité.

**b)** Calculer $n$ pour que le jeu soit équitable, c'est-à-dire que l'espérance mathématique $E(X)$ soit nulle.

**2°)** Un joueur est considéré comme gagnant s'il a obtenu un gain strictement positif.

**a)** Montrer que la probabilité qu'un joueur gagne est $0{,}2$.

**b)** Un joueur joue 10 parties consécutives et indépendantes. Calculer la probabilité de chacun des événements suivants :

$A$ : « le joueur gagne exactement deux fois » ;

$B$ : « le joueur gagne au moins une fois ».
""", note="Figure du ruban redonnée sous forme de tableau (lue sur le recueil : 9 cases vides, puis 0 0 0 1 1 2 2 1 1 0 0 0, puis 9 cases vides).")

_add("bac-d-2005-sn-math-ex2", CPLX, r"""
**Exercice 2 (5 points)**

On considère le plan complexe muni d'un repère orthonormal direct $(O;\vec{i},\vec{j})$.

**1) a)** Soit le polynôme $P$ tel que pour tout nombre complexe $z$ : $P(z) = z^3 - z^2 + 2z + 4$. Calculer $P(-1)$.

**b)** Déterminer deux nombres $a$ et $b$ tels que pour tout nombre complexe $z$ : $P(z) = (z + 1)(z^2 + az + b)$.

**c)** Résoudre dans $\mathbb{C}$ l'équation $P(z) = 0$.

**2)** Soient $A$, $B$ et $C$ les points d'affixes respectives $z_1 = -1$, $z_2 = 1 + i\sqrt{3}$ et $z_3 = 1 - i\sqrt{3}$.

**a)** Calculer le module et un argument des nombres $z_1$, $z_2$ et $z_3$.

**b)** Représenter les points $A$, $B$ et $C$ dans le repère $(O;\vec{i},\vec{j})$.

**3) a)** Calculer le module du nombre complexe $\dfrac{z_3 + 1}{z_2 + 1}$.

**b)** En déduire la nature du triangle $ABC$.

**c)** Déterminer l'affixe $z_4$ du point $D$ tel que le quadrilatère $ABCD$ soit un parallélogramme ; placer $D$ sur la figure.

**d)** Déterminer et représenter l'ensemble $\Gamma$ des points $M$ d'affixe $z$ tels que $\left|\dfrac{z - 1 - i\sqrt{3}}{z + 1}\right| = 1$.
""")

_add("bac-d-2005-sn-math-ex3", FN, r"""
**Problème (12 points)**

**Partie A**

On considère la fonction numérique $g$ définie sur $]-1;+\infty[$ par $g(x) = 2x + \ln(x + 1)$.

**1)** Calculer les limites $\lim\limits_{x \to -1^+} g(x)$ et $\lim\limits_{x \to +\infty} g(x)$.

**2)** Calculer $g'(x)$ où $g'$ est la dérivée de $g$. Dresser le tableau de variation de $g$.

**3)** Calculer $g(0)$, en déduire le signe de $g(x)$.

**4)** Pour tout $x > -1$, on pose $u(x) = (x + 1)\ln(x + 1)$.

**a)** Calculer $u'(x)$ et montrer que pour tout $x > -1$ on a $g(x) = u'(x) + 2x - 1$.

**b)** En déduire la primitive $G$ de la fonction $g$ sur $]-1;+\infty[$ qui vérifie $G(0) = -1$.

**Partie B**

Soit $f$ la fonction numérique définie sur $[-1;+\infty[$ par :

$$f(x) = x^2 - x - 1 + (x + 1)\ln(x + 1) \text{ si } x > -1 \quad\text{et}\quad f(-1) = 1.$$

On note $(C)$ sa courbe représentative dans un repère orthonormé $(O;\vec{i},\vec{j})$.

**1) a)** Montrer que $f$ est continue à droite du point d'abscisse $x_0 = -1$.

**b)** Montrer que $\lim\limits_{x \to -1^+} \dfrac{f(x) - f(-1)}{x + 1} = -\infty$ ; interpréter ce résultat.

**2)** Calculer $\lim\limits_{x \to +\infty} f(x)$ et $\lim\limits_{x \to +\infty} \dfrac{f(x)}{x}$ ; interpréter graphiquement.

**3) a)** Calculer $f'(x)$ où $f'$ est la dérivée de $f$. Vérifier que pour tout $x > -1$, $f'(x) = g(x)$ où $g$ est la fonction définie dans la partie A.

**b)** Dresser le tableau de variation de $f$.

**4) a)** Montrer que l'équation $f(x) = 0$ admet dans l'intervalle $[-1;+\infty[$ exactement deux solutions que l'on note $\alpha$ et $\beta$ avec $\alpha < \beta$.

**b)** Vérifier que $-1 < \alpha < 0 < \beta < 1$ et donner un encadrement de $\alpha$ et de $\beta$ d'amplitude $0{,}5$.

**c)** Vérifier que $f'(\beta) = \dfrac{\beta^2 + 3\beta + 1}{\beta + 1}$.

**5) a)** Donner une équation de la tangente $(T)$ à $(C)$ au point d'abscisse $x_0 = e - 1$.

**b)** Déterminer les points d'intersection de la courbe $(C)$ avec les axes de coordonnées.

**c)** Tracer $(T)$ et $(C)$ dans le repère $(O;\vec{i},\vec{j})$.

**Partie C**

Soit $h$ la restriction de $f$ à $I = [\beta;+\infty[$.

**1) a)** Montrer que $h$ réalise une bijection de $I$ sur un intervalle $J$ que l'on déterminera.

**b)** Dresser le tableau de variation de $h^{-1}$.

**c)** Calculer $h^{-1}\big((e - 1)^2\big)$ et $(h^{-1})'\big((e - 1)^2\big)$ (on pourra utiliser la question B.5 a).

**d)** En utilisant la question B.2, calculer $\lim\limits_{x \to +\infty} \dfrac{h^{-1}(x)}{x}$.

**e)** Tracer $(C')$, courbe de $h^{-1}$, dans le repère précédent.

**2) a)** En utilisant une intégration par parties, calculer $\displaystyle\int_1^{e-1} (x + 1)\ln(x + 1)\,dx$.

**b)** Calculer, en cm², l'aire du domaine plan délimité par la courbe $(C)$, l'axe des abscisses et les droites d'équations $x = 1$ et $x = e - 1$.
""", chapitres=[INTEG], note="L'unité graphique n'est pas indiquée dans le recueil : la correction donne l'aire en unités d'aire.")


# ═══════════════════════════════ 2005 — session complémentaire ════════════════

_add("bac-d-2005-sc-math-ex1", CPLX, r"""
**Exercice 1 (5 points)**

On pose $Z_1 = \dfrac{-1 + 5i}{3 - 2i}$ et $Z_2 = \dfrac{4i\sqrt{3}}{\sqrt{3} + i}$.

**1.** Montrer que $Z_1 = -1 + i$ et $Z_2 = \sqrt{3} + 3i$.

**2.** Donner l'écriture trigonométrique de $Z_1$ et de $Z_2$.

**3.** On pose $Z_3 = \dfrac{Z_1}{Z_2}$.

**a)** Donner une écriture algébrique de $Z_3$.

**b)** Donner une écriture trigonométrique de $Z_3$.

**c)** Déduire de ce qui précède les valeurs exactes de $\cos\dfrac{5\pi}{12}$ et de $\sin\dfrac{5\pi}{12}$.
""")

_add("bac-d-2005-sc-math-ex2", FN, r"""
**Exercice 2 (4 points)**

On considère la fonction numérique $f$ définie sur $I = ]0;+\infty[$ par $f(x) = \ln\left(\dfrac{x + 1}{x}\right)$.

**1.** Calculer les limites $\lim\limits_{x \to +\infty} f(x)$ et $\lim\limits_{x \to 0^+} f(x)$, puis interpréter graphiquement.

**2.** Montrer que $f$ est décroissante et dresser son tableau de variation.

**3.** Construire la courbe représentative $(C)$ de $f$ dans un repère orthonormé $(O;\vec{i},\vec{j})$, unité 4 cm.

**4.** On considère la suite $(u_n)$ définie pour tout $n \geq 1$ par $u_n = f(n)$.

**a)** Calculer $u_1$ et $u_2$ puis les représenter sur l'axe des ordonnées.

**b)** Prouver que $(u_n)$ est décroissante et positive, puis déterminer $\lim u_n$.

**c)** Pour tout $n \geq 1$ on pose $s_n = u_1 + u_2 + \cdots + u_n$. Donner l'expression de $s_n$ en fonction de $n$ puis calculer $\lim s_n$.
""", chapitres=[SUITES], note="4 a) : le recueil dit « sur l'axe des abscisses » ; u1 et u2 sont des valeurs de f, elles se lisent sur l'axe des ordonnées (corrigé ici).")

_add("bac-d-2005-sc-math-ex3", FN, r"""
**Problème (11 points)**

**Partie A**

On considère la fonction numérique $f$ définie sur $\mathbb{R}$ par $f(x) = (x^2 + x + 1)e^{x-1} - 1$. Soit $(C)$ la courbe représentative de $f$ dans un repère $(O;\vec{i},\vec{j})$ d'unité 2 cm.

**1.** Pour tout réel $x$ on pose $u(x) = x^2 + 3x + 2$.

**a)** Résoudre dans $\mathbb{R}$ l'équation $u(x) = 0$.

**b)** Étudier le signe de $u(x)$.

**2. a)** Calculer les limites $\lim\limits_{x \to +\infty} f(x)$ et $\lim\limits_{x \to +\infty} \dfrac{f(x)}{x}$, puis les interpréter graphiquement.

**b)** Démontrer que $\lim\limits_{x \to -\infty} f(x) = -1$ et que $f(x) + 1 > 0$ ; interpréter graphiquement ces deux résultats.

**3. a)** Calculer $f'(x)$, où $f'$ est la fonction dérivée de $f$, et vérifier que pour tout $x$ de $\mathbb{R}$ : $f'(x) = u(x)e^{x-1}$.

**b)** Donner les valeurs exactes de $f(-1)$ et $f(-2)$, puis leurs valeurs approchées à $10^{-2}$ près.

**c)** Dresser le tableau de variation de $f$.

**4.** Soit $g$ la restriction de $f$ à l'intervalle $I = [-1;+\infty[$.

**a)** Montrer que $g$ réalise une bijection de $I$ sur un intervalle $J$ que l'on déterminera.

**b)** Montrer que l'équation $g(x) = 0$ admet une solution unique $\alpha$ telle que $0 < \alpha < 1$, puis donner un encadrement de $\alpha$ à $10^{-1}$ près.

**c)** Dresser le tableau de variation de $g^{-1}$.

**5.** Déterminer le signe de $f(x)$ sur $\mathbb{R}$. En déduire que $\alpha$ est l'unique solution de l'équation $f(x) = 0$ dans $\mathbb{R}$.

**6. a)** Déterminer le point $A$, intersection de $(C)$ avec l'axe des ordonnées.

**b)** Donner une équation de la tangente $(T)$ à $(C)$ au point $A$.

**c)** En déduire $(g^{-1})'(e^{-1} - 1)$.

**7.** Tracer $(T)$ et $(C)$ dans le repère $(O;\vec{i},\vec{j})$.

**Partie B**

On considère la fonction numérique $F$ définie sur $\mathbb{R}$ par $F(x) = (ax^2 + bx + c)e^{x-1} - x$, où $a$, $b$ et $c$ sont des réels.

**1.** Déterminer les réels $a$, $b$ et $c$ pour que $F$ soit une primitive de la fonction $f$ de la partie A.

**2.** Vérifier que $F(\alpha) = \dfrac{-\alpha^3 - 2\alpha + 2}{\alpha^2 + \alpha + 1}$, où $\alpha$ est la solution de l'équation $g(x) = 0$.

**3.** Calculer, en fonction de $\alpha$ et en cm², l'aire du domaine plan défini par $\{\alpha \leq x \leq 1 ;\ 0 \leq y \leq f(x)\}$.
""", chapitres=[INTEG], note="Coquilles du recueil corrigées : I = [-1;+∞[ (imprimé « ]-1,+∞] ») ; 6 a) « axe des ordonnées » (imprimé « axe des coordonnées »).")


# ═══════════════════════════════════ 2006 — session normale ═══════════════════

_add("bac-d-2006-sn-math-ex1", PROBA, r"""
**Exercice 1 (5 points)**

**1°)** Reproduire et compléter le tableau suivant :

| $Z$ | $1+i$ | $2$ | $1-i$ | $i\sqrt{2}$ | $1+i\sqrt{3}$ | $1-i\sqrt{3}$ | $\sqrt{2}$ | $-\sqrt{2}$ | $\sqrt{3}+i$ | $2i$ | $-3$ | $-1+i$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $\lvert Z\rvert$ | | | | | | | | | | | | |
| $\arg Z$ | | | | | | | | | | | | |

**2°)** Une boîte contient 12 cartons indiscernables au toucher, portant les 12 nombres complexes du tableau précédent (chaque carton porte un seul nombre complexe). On tire au hasard un carton de la boîte (on suppose l'équiprobabilité des tirages).

**a)** Quelle est la probabilité de tirer un carton portant un nombre réel ?

**b)** Quelle est la probabilité de tirer un carton portant un nombre complexe dont le module est égal à $\sqrt{2}$ ?

**c)** Quelle est la probabilité de tirer un carton portant un nombre complexe dont un argument $\theta$ est tel que $0 \leq \theta \leq \dfrac{\pi}{2}$ ?

**3°)** Un jeu consiste à tirer un carton de la boîte précédente. Si le nombre complexe inscrit sur le carton est de module 3, le joueur gagne 10000 UM et le jeu s'arrête. Sinon, le carton tiré est remis dans la boîte et le joueur procède à un deuxième tirage : si ce carton porte un nombre complexe de module 3, le joueur gagne 8000 UM ; s'il est de module 2, il gagne 5000 UM ; sinon il ne gagne rien. Le jeu s'arrête alors.

Soit $X$ la variable aléatoire égale au gain du joueur.

**a)** Donner la loi de probabilité de $X$.

**b)** Calculer l'espérance mathématique de $X$.
""", chapitres=[CPLX])

_add("bac-d-2006-sn-math-ex2", SUITES, r"""
**Exercice 2 (4 points)**

On pose pour tout entier naturel non nul $n$ : $S_n = 1 + \dfrac{1}{2} + \dfrac{1}{3} + \cdots + \dfrac{1}{n}$, et on considère la suite $(U_n)$ définie pour tout entier naturel non nul $n$ par $U_n = S_n - \ln n$.

**1)** Calculer $U_1$, $U_2$, $U_3$ et $U_4$.

**2)** On admet dans cette partie que, pour tout $x > -1$, on a : $x - \ln(1 + x) \geq 0$ $\quad[1]$.

**a)** Démontrer que, pour tout $n \geq 1$ : $U_{n+1} - U_n = \dfrac{1}{n + 1} + \ln\left(1 - \dfrac{1}{n + 1}\right)$.

**b)** En déduire que la suite $(U_n)$ est décroissante (on pourra poser $x = -\dfrac{1}{n + 1}$ et utiliser $[1]$).

**3)** On définit la suite $(V_n)$, pour tout entier $n \geq 1$, par $V_n = U_n - \dfrac{1}{n}$.

**a)** Démontrer que, pour tout $n \geq 1$ : $V_{n+1} - V_n = \dfrac{1}{n} - \ln\left(1 + \dfrac{1}{n}\right)$.

**b)** En déduire que la suite $(V_n)$ est croissante.

**4)** En exploitant l'égalité $V_n - U_n = -\dfrac{1}{n}$, montrer que :

**a)** la suite $(U_n)$ est minorée et que la suite $(V_n)$ est majorée ;

**b)** les deux suites $(U_n)$ et $(V_n)$ sont convergentes vers la même limite $\ell$ (on ne demande pas de calculer la valeur de $\ell$).

**5)** Déterminer le plus petit entier naturel $n$ pour que les deux termes $U_n$ et $V_n$ donnent un encadrement d'amplitude $10^{-3}$ du nombre $\ell$.
""", chapitres=[FN], note="Coquilles du recueil corrigées : 3 b) « (V_n) croissante » (imprimé « décroissante », faux : 1/n − ln(1 + 1/n) ≥ 0) ; 2) x > −1 (imprimé x ≥ −1, où ln(1 + x) n'est pas défini). Le problème (11 points) de ce sujet n'est pas repris : sa figure manque dans le recueil et son texte y est incohérent.")


# ═══════════════════════════════ 2006 — session complémentaire ════════════════

_add("bac-d-2006-sc-math-ex1", CPLX, r"""
**Exercice 1 (5 points)**

On considère les nombres complexes $a = -1 + i$, $b = 2$ et $c = 3(1 + i)$.

**1°)** Écrire les nombres $a$, $b$ et $c$ sous forme trigonométrique.

**2°)** Dans le plan $(P)$ muni d'un repère orthonormé direct $(O;\vec{i},\vec{j})$, on note $A$, $B$ et $C$ les images respectives des nombres $a$, $b$ et $c$.

**a)** Placer les points $A$, $B$ et $C$ dans le repère $(O;\vec{i},\vec{j})$.

**b)** Montrer que le triangle $ABC$ est rectangle et isocèle.

**3°)** Soit $f$ l'application du plan $(P)$ dans $(P)$ qui à tout point $M(z)$ associe le point $M'(z')$ tel que $z' = 2iz + 1 - 2i$. Soient $A'$, $B'$, $C'$ les images des points $A$, $B$ et $C$ par $f$ et $a'$, $b'$, $c'$ leurs affixes respectives.

**a)** Calculer $a'$, $b'$, $c'$ puis placer les points $A'$, $B'$, $C'$.

**b)** On pose $w = \dfrac{c' - b'}{c - b}$. Donner l'écriture algébrique et trigonométrique de $w$.

**c)** En déduire la valeur exacte de $\dfrac{B'C'}{BC}$ et une mesure de l'angle $\left(\overrightarrow{BC},\overrightarrow{B'C'}\right)$.

**d)** Justifier que les droites $(BC)$ et $(B'C')$ sont perpendiculaires.
""")

_add("bac-d-2006-sc-math-ex2", PROBA, r"""
**Exercice 2 (5 points)**

Une urne contient 3 boules blanches, 2 boules vertes et 5 boules rouges. On tire au hasard et simultanément deux boules de l'urne.

**1°) a)** Quelle est la probabilité de tirer deux boules blanches ?

**b)** Quelle est la probabilité de tirer deux boules vertes ?

**c)** Quelle est la probabilité de tirer deux boules rouges ?

**2°)** En déduire la probabilité de tirer deux boules de couleurs différentes.

**3°)** Un jeu consiste à tirer simultanément et au hasard deux boules de l'urne.

- Si les boules sont de couleur blanche, alors on gagne 25 points.
- Si les boules sont de couleur verte, alors on gagne 100 points.
- Si les boules sont de couleur rouge, alors on gagne 12 points.
- Si les boules sont de couleurs différentes, alors on gagne $p$ points.

On désigne par $X$ la variable aléatoire égale au gain obtenu.

**a)** Déterminer la loi de probabilité de $X$.

**b)** Calculer l'espérance mathématique $E(X)$.

**c)** Déterminer la valeur de $p$ pour laquelle $E(X) = 10$.
""")

_add("bac-d-2006-sc-math-ex3", FN, r"""
**Problème (10 points)**

**Partie A**

Soit $f$ la fonction numérique d'une variable réelle définie par $f(x) = 1 - x\ln x$ pour $x > 0$ et $f(0) = 1$.

**1) a)** Étudier la continuité et la dérivabilité de $f$ en $0$ ; interpréter géométriquement ces résultats.

**b)** Étudier le sens de variation de $f$ et dresser son tableau de variation.

**c)** Représenter la courbe $(C_1)$ de la fonction $f$ dans un repère orthonormé $(O;\vec{i},\vec{j})$ d'unité 4 cm.

**2)** Soit $g$ la fonction numérique d'une variable réelle définie par $g(x) = 1 - \ln x - e^{1-x}$ pour $x > 0$.

**a)** Étudier le sens de variation de $g$ et dresser son tableau de variation.

**b)** Calculer $g(1)$ et en déduire le signe de $g(x)$ pour $x$ élément de $]0;+\infty[$ (on ne demande pas de représenter $g$).

**Partie B**

Soit $h$ la fonction numérique d'une variable réelle définie par $h(x) = 1 - x\ln x - e^{1-x}$ pour $x > 0$ et $h(0) = 1 - e$.

**1) a)** Montrer que $h$ est continue à droite de $0$.

**b)** $h$ est-elle dérivable à droite de $0$ ?

**c)** Donner une interprétation géométrique de ces résultats.

**2)** Calculer $\lim\limits_{x \to +\infty} h(x)$.

**3) a)** Déterminer $h'(x)$, où $h'$ est la fonction dérivée de $h$.

**b)** Dresser le tableau de variation de $h$ (on pourra utiliser la partie A).

**4)** On désigne par $(C_2)$ la représentation graphique de $h$ dans le repère $(O;\vec{i},\vec{j})$.

**a)** Étudier le signe de $f(x) - h(x)$ pour tout $x$ élément de $\mathbb{R}_+$.

**b)** En déduire la position relative de $(C_2)$ par rapport à $(C_1)$.

**c)** Calculer $\lim\limits_{x \to +\infty} \big(f(x) - h(x)\big)$ puis interpréter géométriquement.

**d)** Construire $(C_2)$ dans le repère $(O;\vec{i},\vec{j})$.

**Partie C**

Soit $(U_n)_{n \in \mathbb{N}}$ la suite réelle définie pour tout $n \in \mathbb{N}$ par $U_n = \displaystyle\int_n^{n+1} \big(f(x) - h(x)\big)\,dx$.

**1)** Donner une interprétation géométrique de $U_n$ pour tout entier naturel $n$.

**2) a)** Calculer $U_n$ en fonction de $n$.

**b)** En déduire que $(U_n)$ est une suite géométrique convergente dont on précisera la raison et le premier terme $U_0$.

**3)** Soit $(S_n)_{n \in \mathbb{N}}$ la suite réelle définie pour tout $n \in \mathbb{N}$ par $S_n = U_0 + U_1 + U_2 + \cdots + U_n$.

**a)** Exprimer $S_n$ en fonction de $n$.

**b)** Calculer $\lim S_n$.
""", chapitres=[INTEG, SUITES], note="B 2) : limite en +∞ (le recueil imprime une limite en 0+, déjà traitée en 1 a). B 3 b) : le recueil renvoie à « A.2 b » ; avec g telle qu'imprimée, h'(x) = −(1 + ln x − e^(1−x)), dont le signe s'étudie de la même façon (la correction le fait directement). Peut-être une coquille sur g (1 + ln x) dans le recueil : à confirmer sur le sujet original.")


# ═══════════════════════════════════ 2007 — session normale ═══════════════════

_add("bac-d-2007-sn-math-ex1", FN, r"""
**Exercice 1 (3 points)**

Soit $g$ la fonction numérique définie sur $\mathbb{R}$ par $g(x) = xe^x$. Soit $(C)$ sa courbe représentative dans un repère orthonormé $(O;\vec{i},\vec{j})$ d'unité 1 cm.

**1) a)** Calculer $\lim\limits_{x \to -\infty} g(x)$, $\lim\limits_{x \to +\infty} g(x)$ et $\lim\limits_{x \to +\infty} \dfrac{g(x)}{x}$.

**b)** Calculer $g'(x)$, où $g'$ est la dérivée de $g$, puis dresser le tableau de variation de $g$.

**c)** Tracer la courbe $(C)$ de $g$.

**2) a)** Vérifier que pour tout réel $x$ on a $g(x) = g'(x) - e^x$. En déduire une primitive $G$ de $g$ sur $\mathbb{R}$.

**b)** Calculer en fonction de $\alpha$ l'aire $A(\alpha)$ du domaine plan limité par la courbe $(C)$, l'axe $(Ox)$ et les droites d'équations $x = 0$ et $x = \alpha$, où $\alpha$ est un réel strictement négatif.

**c)** Montrer que $\lim\limits_{\alpha \to -\infty} A(\alpha) = 1$.
""", chapitres=[INTEG])

_add("bac-d-2007-sn-math-ex2", INTEG, r"""
**Exercice 2 (4 points)**

Soit $f$ la fonction numérique définie sur $]1;+\infty[$ par $f(x) = \dfrac{2}{x(x^2 - 1)}$.

**1) a)** Déterminer les réels $a$, $b$ et $c$ tels que $f(x) = \dfrac{a}{x - 1} + \dfrac{b}{x} + \dfrac{c}{x + 1}$.

**b)** En déduire une primitive $F$ de $f$ sur $]1;+\infty[$.

**c)** Calculer l'intégrale $I = \displaystyle\int_2^3 f(x)\,dx$ et montrer que $I = \ln\dfrac{32}{27}$.

**2)** On considère la suite numérique $(U_n)$ définie pour tout entier naturel $n \geq 2$ par $U_n = \dfrac{2}{n(n^2 - 1)}$. On pose $s_n = U_2 + U_3 + \cdots + U_n$.

**a)** Montrer que pour tout entier naturel $n \geq 2$ : $U_n = \dfrac{1}{n - 1} - \dfrac{1}{n} + \dfrac{1}{n + 1} - \dfrac{1}{n}$ et $U_n = \dfrac{1}{(n - 1)n} - \dfrac{1}{n(n + 1)}$.

**b)** En déduire que pour tout entier naturel $n \geq 2$ on a $s_n = \dfrac{1}{2} - \dfrac{1}{n(n + 1)}$, puis calculer $\lim s_n$.

**c)** Simplifier la somme $\dfrac{2}{1 \times 2 \times 3} + \dfrac{2}{2 \times 3 \times 4} + \dfrac{2}{3 \times 4 \times 5} + \cdots + \dfrac{2}{2006 \times 2007 \times 2008}$.
""", chapitres=[SUITES])

_add("bac-d-2007-sn-math-ex3", CPLX, r"""
**Exercice 3 (6 points)**

Le plan complexe est muni d'un repère orthonormé direct $(O;\vec{i},\vec{j})$.

**1)** On pose $z_1 = \dfrac{10 + 4i}{3 + 7i}$, $z_2 = (1 + i)(1 - i)$ et $z_3 = \dfrac{7 + 3i}{5 - 2i}$.

**a)** Donner la forme algébrique de chacun des nombres $z_1$, $z_2$, $z_3$.

**b)** Donner la forme trigonométrique des nombres $z_1$, $z_2$, $z_3$.

**2) a)** Placer dans le repère $(O;\vec{i},\vec{j})$ les points $A$, $B$ et $C$ d'affixes respectives $z_A = 1 - i$, $z_B = 2$ et $z_C = 1 + i$.

**b)** Montrer que le triangle $ABC$ est rectangle et isocèle, puis donner la nature du quadrilatère $OABC$.

**c)** Déterminer et construire l'ensemble $\Delta$ des points $M$ d'affixe $z$ tels que $\left|\dfrac{z}{z - 2}\right| = 1$.

**3)** À tout point $M$ du plan d'affixe $z$ ($z \neq 2$), on associe le point $M'$ d'affixe $z'$ tel que $z' = \dfrac{-2}{z - 2}$.

**a)** Résoudre dans l'ensemble $\mathbb{C}$ des nombres complexes l'équation $z' = z$.

**b)** Montrer que pour tout nombre complexe $z$ différent de $2$, on a $|z' - 1| = \dfrac{|z|}{|z - 2|}$ ; en déduire une relation entre les distances $OM$, $BM$ et $IM'$, où $I$ est le milieu du segment $[OB]$.

**c)** En déduire que si $M$ décrit $\Delta$, alors $M'$ décrit un cercle $\Gamma$ dont on donnera le centre et le rayon.
""")

_add("bac-d-2007-sn-math-ex4", FN, r"""
**Exercice 4 (7 points)**

Soit $f$ la fonction définie sur $]0;+\infty[$ par $f(x) = x^2 - x - 1 + (x - 2)\ln x$. Soit $\Gamma$ la représentation graphique de $f$ dans un repère orthonormé $(O;\vec{i},\vec{j})$.

**1) a)** Calculer $\lim\limits_{x \to 0^+} f(x)$ et interpréter graphiquement.

**b)** Calculer $\lim\limits_{x \to +\infty} f(x)$ et $\lim\limits_{x \to +\infty} \dfrac{f(x)}{x}$ et interpréter graphiquement.

**2) a)** Calculer $f'(x)$, où $f'$ est la dérivée de $f$.

**b)** Calculer $f''(x)$, où $f''$ est la dérivée de $f'$, et vérifier que $f'$ est strictement croissante sur $]0;+\infty[$.

**c)** Calculer $f'(1)$ puis déterminer le signe de $f'(x)$ sur $]0;+\infty[$.

**3)** Dresser le tableau de variation de $f$.

**4) a)** Montrer que sur $]0;+\infty[$ l'équation $f(x) = 0$ admet exactement deux solutions $\alpha$ et $\beta$ telles que $\alpha < \beta$.

**b)** Vérifier que $0{,}4 < \alpha < 0{,}5$ et $1{,}6 < \beta < 1{,}7$.

**c)** Donner une interprétation graphique des solutions de l'équation $f(x) = 0$.

**5)** Construire la courbe $\Gamma$ dans le repère $(O;\vec{i},\vec{j})$.

**6) a)** En utilisant une intégration par parties, calculer $H(x) = \displaystyle\int_1^x (t - 2)\ln t\,dt$.

**b)** En déduire la primitive $F$ de $f$ sur l'intervalle $]0;+\infty[$ telle que $\lim\limits_{x \to 0^+} F(x) = 0$.

**7)** Pour tout entier naturel $n$ non nul, on note $U_n$ l'aire, en unités d'aire, du domaine plan limité par la courbe $\Gamma$, l'axe des abscisses et les droites d'équations respectives $x = \alpha$ et $x = \dfrac{1}{n}$.

**a)** Écrire $U_1$ et $U_2$ sous forme d'intégrales.

**b)** Justifier que pour tout $n \geq 3$ on a $U_n = \displaystyle\int_{1/n}^{\alpha} f(x)\,dx$.

**c)** Montrer que $\lim\limits_{n \to +\infty} U_n = F(\alpha)$, où $F$ est la primitive de $f$ calculée en 6 b). Donner une interprétation graphique de cette limite.
""", chapitres=[INTEG])


# ═══════════════════════════════ 2007 — session complémentaire ════════════════

_add("bac-d-2007-sc-math-ex1", SUITES, r"""
**Exercice 1 (4 points)**

On considère les suites $(U_n)$ et $(V_n)$ définies pour tout entier naturel $n$ par $U_n = \left(\dfrac{1}{2}\right)^n + 3n - 1$ et $V_n = \left(\dfrac{1}{2}\right)^n - 2n + 1$.

**1°)** Pour tout $n \in \mathbb{N}$ on pose $a_n = 2U_n + 3V_n - 1$ et $b_n = U_n - V_n$. Calculer $a_0$, $a_1$, $b_0$ et $b_1$.

**2°) a)** Vérifier que pour tout $n \in \mathbb{N}$ : $a_n = 5\left(\dfrac{1}{2}\right)^n$, puis en déduire la nature de la suite $(a_n)$ et la caractériser.

**b)** Vérifier que pour tout $n \in \mathbb{N}$ : $b_n = 5n - 2$, puis en déduire la nature de la suite $(b_n)$ et la caractériser.

**3°)** Pour tout $n \in \mathbb{N}$ on pose $s_n = a_0 + a_1 + \cdots + a_n$ et $s'_n = b_0 + b_1 + \cdots + b_n$. Exprimer $s_n$ et $s'_n$ en fonction de $n$.

**4°) a)** Pour tout $n \in \mathbb{N}$ on pose $X_n = U_0 + U_1 + \cdots + U_n$ et $Y_n = V_0 + V_1 + \cdots + V_n$. Exprimer $X_n$ et $Y_n$ en fonction de $n$.

**b)** Montrer que $\lim \dfrac{X_n}{n^2} = \dfrac{3}{2}$ et $\lim \dfrac{Y_n}{n^2} = -1$.
""")

_add("bac-d-2007-sc-math-ex2", CPLX, r"""
**Exercice 2 (4 points)**

Pour tout nombre complexe $z$ différent de $1 + i$, on pose $f(z) = \dfrac{z - i}{z - 1 - i}$.

**1°)** Calculer $z_0 = f(1)$ puis l'écrire sous forme algébrique et trigonométrique.

**2°)** Résoudre dans $\mathbb{C}$ l'équation $f(z) = iz$ ; on note $z_1$ et $z_2$ ses deux solutions, avec $\operatorname{Im}(z_2) > 0$.

**a)** Calculer le module et un argument de $z_1$ et de $z_2$.

**b)** Vérifier que $z_1 + z_2 = z_1 \times z_2 = 1$.

**3°) a)** Déterminer l'ensemble $\Gamma_1$ des points $M$ du plan d'affixe $z$ tels que $|f(z)| = 1$.

**b)** Déterminer l'ensemble $\Gamma_2$ des points $M$ du plan d'affixe $z$ tels que $f(z)$ soit imaginaire pur.

**c)** Construire ces deux ensembles dans le repère $(O;\vec{i},\vec{j})$.
""")

_add("bac-d-2007-sc-math-ex3", FN, r"""
**Exercice 3 (5 points)**

On considère la fonction numérique $f$ définie sur $[0;+\infty[$ par $f(x) = \dfrac{x}{e^{2x^2 - 1}} = xe^{-2x^2 + 1}$. Soit $(C)$ sa courbe représentative dans un repère orthonormé $(O;\vec{i},\vec{j})$.

**1) a)** Calculer les limites $\lim\limits_{x \to +\infty} \dfrac{e}{2x}$ et $\lim\limits_{t \to +\infty} \dfrac{t}{e^t}$.

**b)** Vérifier que pour tout $x$ appartenant à $]0;+\infty[$ on a $f(x) = \dfrac{e}{2x} \times \dfrac{2x^2}{e^{2x^2}}$.

**c)** En déduire $\lim\limits_{x \to +\infty} f(x)$ puis interpréter graphiquement cette limite.

**2) a)** Calculer $f'(x)$, où $f'$ est la dérivée de $f$, puis vérifier que pour tout $x$ appartenant à $[0;+\infty[$ : $f'(x) = (1 - 2x)(1 + 2x)e^{-2x^2 + 1}$.

**b)** Étudier le signe de $f'(x)$ pour tout $x$ appartenant à $[0;+\infty[$.

**3) a)** Déduire des résultats précédents le tableau de variation de $f$.

**b)** Construire $(C)$.

**4)** On considère la suite $(U_n)$ définie pour tout entier naturel $n$ non nul par $U_n = \displaystyle\int_n^{n+1} f(t)\,dt$.

**a)** Interpréter géométriquement $U_n$.

**b)** Sans calculer $U_n$, montrer que pour tout entier naturel $n$ non nul : $f(n + 1) \leq U_n \leq f(n)$.

**c)** En déduire que la suite $(U_n)$ est décroissante.

**d)** Prouver que la suite $(U_n)$ est convergente et déterminer sa limite.
""", chapitres=[INTEG, SUITES], note="1 b) : le recueil écrit « pour tout x de [0;+∞[ » ; l'égalité n'a de sens que pour x > 0 (corrigé ici).")

_add("bac-d-2007-sc-math-ex4", FN, r"""
**Exercice 4 (7 points)**

Soit $f$ la fonction définie sur $]0;+\infty[$ par $f(x) = x + (x - 1)\ln x$. Soit $\Gamma$ la courbe représentative de $f$ dans un repère orthonormé $(O;\vec{i},\vec{j})$.

**1.** On considère la fonction numérique $u$ définie sur $]0;+\infty[$ par $u(x) = 2 - \dfrac{1}{x} + \ln x$.

**a)** Calculer $\lim\limits_{x \to 0^+} u(x)$ et $\lim\limits_{x \to +\infty} u(x)$.

**b)** Calculer $u'(x)$, où $u'$ est la dérivée de $u$, puis dresser le tableau de variation de $u$.

**c)** Montrer que $u$ réalise une bijection de $]0;+\infty[$ sur un intervalle $J$ que l'on déterminera.

**d)** Montrer que sur $]0;+\infty[$ l'équation $u(x) = 0$ admet une unique solution $\alpha$ telle que $0{,}64 < \alpha < 0{,}65$ ; en déduire le signe de $u(x)$ sur $]0;+\infty[$.

**2. a)** Calculer $\lim\limits_{x \to 0^+} f(x)$, $\lim\limits_{x \to +\infty} f(x)$ et $\lim\limits_{x \to +\infty} \dfrac{f(x)}{x}$, et interpréter graphiquement.

**b)** Montrer que pour tout $x > 0$ : $f'(x) = u(x)$, où $f'$ est la fonction dérivée de $f$.

**c)** Dresser le tableau de variation de $f$.

**3. a)** Montrer que $f(\alpha) = \dfrac{-\alpha^2 + 3\alpha - 1}{\alpha}$, où $\alpha$ est le réel trouvé à la question 1 d).

**b)** Donner une équation de la tangente $\Delta$ à la courbe $\Gamma$ au point d'abscisse $\alpha$.

**4.** Montrer que la droite $D$ d'équation $y = x$ est la tangente à $\Gamma$ au point d'abscisse $x_0 = 1$.

**5. a)** Construire la courbe $\Gamma$ et les droites $D$ et $\Delta$ dans le repère $(O;\vec{i},\vec{j})$ (on pourra prendre $\alpha \approx 0{,}6$ et $f(\alpha) \approx 0{,}8$).

**b)** Discuter graphiquement, suivant les valeurs du paramètre réel $m$, le nombre de solutions de l'équation $(x - 1)\ln x = m$.
""")


# ═══════════════════════════════════ 2008 — session normale ═══════════════════

_add("bac-d-2008-sn-math-ex1", INTEG, r"""
**Exercice 1 (4 points)**

Soit $f$ la fonction définie sur $\mathbb{R} \setminus \{1\}$ par $f(x) = \dfrac{2x^2 - x + 1}{x - 1}$, dont la courbe représentative $(C)$ est donnée dans le sujet (figure non reproduite ici). On ne demande pas d'étudier $f$.

**1) a)** Déterminer les réels $a$, $b$ et $c$ tels que, pour tout réel $x$ de $\mathbb{R} \setminus \{1\}$, on a $f(x) = ax + b + \dfrac{c}{x - 1}$.

**b)** Déterminer les équations des asymptotes à la courbe $(C)$ et les coordonnées de son centre de symétrie.

**2) a)** Déterminer une primitive $F$ de $f$ sur l'intervalle $[2;+\infty[$.

**b)** Pour tout entier naturel $n \geq 2$, on considère l'aire $U_n$ du domaine plan limité par la courbe $(C)$, l'asymptote oblique et les droites d'équations $x = n$ et $x = n + 1$. Exprimer $U_n$ en fonction de $n$, puis montrer que la suite $(U_n)$ est décroissante et positive. Que peut-on en déduire ?

**c)** Calculer $\lim U_n$.

**3)** On pose $S_n = U_2 + U_3 + \cdots + U_n$, où $n$ est un entier naturel, $n \geq 2$.

**a)** Calculer $S_2$ et $S_3$.

**b)** Donner l'expression de $S_n$ en fonction de $n$, puis vérifier que $\lim S_n = +\infty$.

**c)** Déterminer le plus petit entier naturel $n_0$ tel que, pour $n \geq n_0$, on a $S_n \geq 20$.
""", chapitres=[SUITES], note="La figure de la courbe (C) manque dans le recueil (cadre vide) ; elle n'est pas nécessaire pour répondre (asymptotes x = 1 et y = 2x + 1).")

_add("bac-d-2008-sn-math-ex2", CPLX, r"""
**Exercice 2 (5 points)**

Le plan complexe est muni d'un repère orthonormé $(O;\vec{u},\vec{v})$. Pour tout nombre complexe $z$ ($z \neq -2i$), on pose $f(z) = \dfrac{(-4 + 2i)z - 5}{z + 2i}$.

**1°)** Calculer $Z_1 = f(1)$ et l'écrire sous forme algébrique.

**2°)** Résoudre dans $\mathbb{C}$ l'équation $f(z) = z$.

**3°) a)** Placer dans le repère $(O;\vec{u},\vec{v})$ les points $A$ et $B$ d'affixes $z_A = -2i$ et $z_B = -1 - \dfrac{1}{2}i$.

**b)** Déterminer l'ensemble $\Gamma_1$ des points $M$ du plan d'affixe $z$ tels que $|f(z) + 4 - 2i| = \sqrt{65}$.

**c)** Vérifier que pour tout nombre complexe $z$ ($z \neq -2i$) on a $f(z) = \dfrac{(-4 + 2i)\left(z + 1 + \frac{1}{2}i\right)}{z + 2i}$. En déduire l'ensemble $\Gamma_2$ des points $M$ du plan d'affixe $z$ tels que $|f(z)| = \sqrt{20}$.

**d)** Construire $\Gamma_1$ et $\Gamma_2$ dans le repère $(O;\vec{u},\vec{v})$.
""")

_add("bac-d-2008-sn-math-ex3", FN, r"""
**Exercice 3 (5 points)**

On considère la fonction $f$ définie sur $\mathbb{R}$ par $f(x) = \dfrac{e^x}{e^x + 1}$ et $(C)$ sa courbe dans un repère orthonormé $(O;\vec{i},\vec{j})$ d'unité 2 cm.

**1) a)** Justifier que $\lim\limits_{x \to +\infty} f(x) = 1$ et que $\lim\limits_{x \to -\infty} f(x) = 0$, puis interpréter graphiquement.

**b)** Montrer que le point $\Omega\left(0;\dfrac{1}{2}\right)$ est un centre de symétrie de $(C)$.

**2) a)** Montrer que $f$ est strictement croissante.

**b)** Dresser le tableau de variation de $f$.

**3) a)** Déterminer une équation de la tangente $(T)$ à la courbe $(C)$ au point $\Omega$.

**b)** Construire la tangente $(T)$ et la courbe $(C)$.

**4) a)** Montrer que la fonction $f$ réalise une bijection de $\mathbb{R}$ sur un intervalle $J$ que l'on déterminera.

**b)** Donner l'expression de la fonction $f^{-1}$.

**c)** Calculer de deux manières $(f^{-1})'\left(\dfrac{1}{2}\right)$ (on pourra utiliser la question 3 a).
""", chapitres=[LIM], note="3 a) : le mot « Ω » manque dans le recueil (« au point . ») ; rétabli d'après la question 4 c).")

_add("bac-d-2008-sn-math-ex4", FN, r"""
**Exercice 4 (6 points)**

On considère la fonction $f$ définie sur $]0;+\infty[$ par $f(x) = x - 3 - \dfrac{\ln x}{x}$ ; on note $(C)$ sa courbe dans un repère orthonormé $(O;\vec{i},\vec{j})$ d'unité 2 cm.

**1.** Démontrer chacun des résultats suivants et en donner une interprétation géométrique :

**a)** $\lim\limits_{x \to 0^+} f(x) = +\infty$ ;

**b)** $\lim\limits_{x \to +\infty} f(x) = +\infty$ ;

**c)** $\lim\limits_{x \to +\infty} \big[f(x) - (x - 3)\big] = 0$.

**2. a)** Montrer que pour tout $x$ de l'intervalle $]0;+\infty[$ on a $f'(x) = \dfrac{x^2 - 1 + \ln x}{x^2}$.

**b)** Vérifier que : $x \geq 1 \Rightarrow f'(x) \geq 0$ et $0 < x \leq 1 \Rightarrow f'(x) \leq 0$.

**c)** Dresser le tableau de variation de $f$.

**3. a)** Montrer que l'équation $f(x) = 0$ admet dans l'intervalle $]0;+\infty[$ exactement deux solutions $\alpha$ et $\beta$. Vérifier que $0{,}37 < \alpha < 0{,}38$ et $3{,}36 < \beta < 3{,}37$.

**b)** Déterminer un point de $(C)$ où la tangente est parallèle à la droite d'équation $y = x$, et déterminer une équation de cette tangente.

**c)** Construire la courbe $(C)$.

**d)** Discuter graphiquement le nombre de solutions de l'équation $\ln x = mx$, où $m$ est un paramètre réel.
""")


# ═══════════════════════════════ 2008 — session complémentaire ════════════════

_add("bac-d-2008-sc-math-ex1", SUITES, r"""
**Exercice 1 (4 points)**

On considère la suite numérique $(U_n)$ définie pour tout entier naturel $n \geq 2$ par $U_n = \dfrac{n^2}{e^n}$.

**1.** Calculer $U_2$ et $U_3$, et en donner une valeur décimale à $10^{-2}$ près.

**2.** Montrer que pour tout $n \geq 2$ on a $\dfrac{U_{n+1}}{U_n} = \left(1 + \dfrac{1}{n}\right)^2 \times \dfrac{1}{e}$.

**3.** Montrer que pour tout $n \geq 2$ on a $\left(1 + \dfrac{1}{n}\right)^2 \times \dfrac{1}{e} \leq \dfrac{9}{4e}$. En déduire que $(U_n)$ est décroissante.

**4.** Montrer que pour tout $n \geq 2$ on a $0 \leq U_{n+1} \leq \dfrac{9}{4e}U_n$. En déduire que $0 \leq U_n \leq \left(\dfrac{9}{4e}\right)^{n-2} \times \dfrac{4}{e^2}$.

**5.** En déduire $\lim U_n$.
""")

_add("bac-d-2008-sc-math-ex2", CPLX, r"""
**Exercice 2 (5 points)**

**1.** On pose $P(z) = z^3 - 2z + 4$, où $z$ est un nombre complexe.

**a)** Calculer $P(-2)$.

**b)** Déterminer deux réels $a$ et $b$ tels que $P(z) = (z + 2)(z^2 + az + b)$.

**c)** Résoudre, dans l'ensemble des nombres complexes $\mathbb{C}$, l'équation $P(z) = 0$.

**2.** Dans le plan complexe rapporté à un repère orthonormal direct $(O;\vec{u},\vec{v})$, on considère les points $A$, $B$ et $C$ d'affixes respectives $z_A = -2$, $z_B = 1 + i$ et $z_C = 1 - i$.

**a)** Calculer le module et un argument de chacun des nombres $z_A$, $z_B$ et $z_C$.

**b)** Placer les points $A$, $B$ et $C$ dans le repère $(O;\vec{u},\vec{v})$.

**3. a)** Calculer le module du complexe $\dfrac{z_C + 2}{z_B + 2}$ puis en déduire la nature du triangle $ABC$.

**b)** Déterminer l'affixe $z_D$ du point $D$ pour que $ABCD$ soit un parallélogramme.

**4. a)** Déterminer l'affixe $z_J$ du point $J$, milieu du segment $[BC]$.

**b)** Déterminer et représenter l'ensemble $\Gamma$ des points $M$ d'affixe $z$ tels que $|z - 1| = 1$.
""")

_add("bac-d-2008-sc-math-ex3", FN, r"""
**Exercice 3 (5 points)**

On considère la fonction $f$ définie sur $]0;+\infty[$ par $f(x) = \ln\left(1 + \dfrac{1}{x}\right) - \dfrac{1}{x + 1}$. Soit $(C)$ la courbe représentative de la fonction $f$ dans un repère orthonormal direct d'unité graphique 5 cm.

**1.** Montrer que $\lim\limits_{x \to 0^+} f(x) = +\infty$ et que $\lim\limits_{x \to +\infty} f(x) = 0$, puis interpréter graphiquement ces résultats.

**2.** Calculer $f'(x)$. En déduire les variations de $f$.

**3.** Dresser le tableau des variations de $f$.

**4.** Trouver une équation de la tangente $T$ à $(C)$ au point d'abscisse $x_0 = 1$.

**5. a)** Montrer que la fonction $f$ réalise une bijection de $]0;+\infty[$ sur un intervalle que l'on déterminera.

**b)** Calculer $(f^{-1})'\left(\dfrac{-1 + \ln 4}{2}\right)$ ; on pourra utiliser la question 4.

**c)** Construire $(C)$.
""", chapitres=[LIM])

_add("bac-d-2008-sc-math-ex4", FN, r"""
**Exercice 4 (6 points)**

**1.** On considère la fonction numérique $g$ définie sur $\mathbb{R}$ par $g(x) = xe^x - e^x - 1$.

**a)** Calculer $\lim\limits_{x \to -\infty} g(x)$ et $\lim\limits_{x \to +\infty} g(x)$.

**b)** Calculer $g'(x)$.

**c)** Dresser le tableau de variation de $g$.

**d)** Montrer que l'équation $g(x) = 0$ admet une unique solution $\alpha$ dans $\mathbb{R}$ et que $1{,}2 \leq \alpha \leq 1{,}3$.

**e)** En déduire le signe de $g(x)$ sur $\mathbb{R}$.

**2.** On considère la fonction numérique $f$ définie sur $\mathbb{R}$ par $f(x) = (x - 2)(e^x - 1)$, et soit $(C)$ sa courbe dans un repère orthonormé $(O;\vec{u},\vec{v})$ d'unité 2 cm.

**a)** Calculer les limites suivantes et en donner des interprétations graphiques : $\lim\limits_{x \to +\infty} \dfrac{f(x)}{x}$ et $\lim\limits_{x \to -\infty} \big(f(x) - (-x + 2)\big)$.

**b)** Calculer $f'(x)$ et en déduire les variations de $f$ (on utilisera la question 1 e).

**c)** Montrer que $f(\alpha) = \dfrac{(2 - \alpha)^2}{1 - \alpha}$, puis en déduire une valeur approchée à $10^{-2}$ près de $f(\alpha)$.

**d)** Déterminer les points d'intersection de $(C)$ avec les axes de coordonnées.

**e)** Construire la courbe $(C)$.

**f)** En utilisant une intégration par parties, calculer, en cm², l'aire du domaine plan délimité par la courbe $(C)$, l'axe des abscisses et les droites d'équations respectives $x = 0$ et $x = 2$.
""", chapitres=[INTEG], note="Numéroté « Exercice 3 » dans le recueil (doublon) ; c'est le quatrième exercice du sujet (4 + 5 + 5 + 6 = 20 points).")


# ═══════════════════════════════════ 2009 — session normale ═══════════════════

_add("bac-d-2009-sn-math-ex1", PROBA, r"""
**Exercice 1 (3 points)**

Une urne contient six boules indiscernables au toucher, dont trois sont rouges, deux sont vertes et une seule est jaune. On tire simultanément et au hasard trois boules de cette urne. Soit $X$ la variable aléatoire qui, à chaque tirage, associe le nombre de couleurs des boules tirées.

Parmi les réponses proposées pour chaque question ci-après, une seule réponse est exacte.

| N° | Question | Réponse A | Réponse B | Réponse C |
|---|---|---|---|---|
| 1 | Le nombre de tirages possibles est : | $C_6^3$ | $A_6^3$ | $6^3$ |
| 2 | La probabilité que le tirage soit unicolore est : | $\dfrac{1}{3}$ | $\dfrac{1}{20}$ | $\dfrac{1}{2}$ |
| 3 | La probabilité que le tirage soit tricolore est : | $0{,}3$ | $\dfrac{11}{40}$ | $\dfrac{7}{6}$ |
| 4 | La probabilité que le tirage soit bicolore est : | $\dfrac{29}{40}$ | $\dfrac{6}{20}$ | $\dfrac{13}{20}$ |
| 5 | L'espérance mathématique de la variable $X$ est : | $\dfrac{9}{4}$ | $-\dfrac{7}{20}$ | $4$ |

Recopie et complète le tableau suivant en choisissant la bonne réponse. Aucune justification n'est demandée.

| Question N° | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Réponse | | | | | |
""")

_add("bac-d-2009-sn-math-ex2", CPLX, r"""
**Exercice 2 (5 points)**

On considère le plan complexe muni d'un repère orthonormé $(O;\vec{u},\vec{v})$.

**1.** Résoudre dans l'ensemble des nombres complexes chacune des équations suivantes :

$(E_1)$ : $z^2 - 4z + 13 = 0$ ; $\quad (E_2)$ : $z^2 - 6z + 13 = 0$.

**2.** Pour tout nombre complexe $z$ tel que $z \neq 3 - 2i$, on pose $f(z) = \dfrac{z - 2 - 3i}{z - 3 + 2i}$. Calculer $\alpha = f(7 + 4i)$ puis donner son écriture algébrique et trigonométrique.

**3.** On considère les points $A$, $B$ et $C$ d'affixes respectives $Z_A = 2 + 3i$, $Z_B = 3 - 2i$ et $Z_C = 5 + i$.

**a)** Placer dans le repère $(O;\vec{u},\vec{v})$ les points $A$, $B$ et $C$.

**b)** Calculer $f(Z_C)$ puis donner son écriture algébrique et trigonométrique. En déduire la nature du triangle $ABC$.

**c)** Déterminer puis construire l'ensemble $\Gamma_1$ des points $M$ du plan d'affixe $z$ tels que $|f(z)| = 1$.

**d)** Déterminer puis construire l'ensemble $\Gamma_2$ des points $M$ du plan d'affixe $z$ tels que le nombre $f(z)$ soit imaginaire pur.
""")

_add("bac-d-2009-sn-math-ex3", FN, r"""
**Exercice 3 (5 points)**

Soit $f$ la fonction définie sur $\mathbb{R}$ par $f(x) = \dfrac{x}{e^x} = xe^{-x}$.

**1) a)** Calculer $\lim\limits_{x \to +\infty} f(x)$, $\lim\limits_{x \to -\infty} f(x)$ et $\lim\limits_{x \to -\infty} \dfrac{f(x)}{x}$, et interpréter graphiquement.

**b)** Calculer $f'(x)$, où $f'$ est la dérivée de $f$, et vérifier que $f$ est décroissante sur $[1;+\infty[$.

**c)** Dresser le tableau de variation de $f$ et construire sa courbe $(C)$ dans un repère orthonormal $(O;\vec{i},\vec{j})$, unité 4 cm.

**2)** On considère la suite numérique de terme général $U_n = f(n) = \dfrac{n}{e^n}$, pour tout entier naturel $n \geq 1$.

**a)** Calculer $U_1$ et $U_2$.

**b)** Prouver que $(U_n)$ est décroissante et positive (on peut utiliser la question 1 b), puis calculer $\lim U_n$.

**c)** Démontrer que, pour tout $n \in \mathbb{N}^*$ : $U_{n+1} = \dfrac{1}{e}U_n + \dfrac{1}{e^{n+1}}$ $\quad(*)$.

**3)** Pour tout entier naturel $n \geq 1$, on pose $S_n = U_1 + U_2 + \cdots + U_n$.

**a)** En utilisant l'égalité $(*)$, prouver que $S_n = -\dfrac{1}{e - 1}U_n + \dfrac{e}{(e - 1)^2}\left(1 - \dfrac{1}{e^n}\right)$.

**b)** Déduire de ce qui précède $\lim S_n$.
""", chapitres=[SUITES], note="1 b) : le recueil imprime « f est croissante sur [1;+∞[ », ce qui est faux (f'(x) = (1 − x)e^(−x) ≤ 0 sur [1;+∞[) ; corrigé en « décroissante », ce qu'utilise la question 2 b).")

_add("bac-d-2009-sn-math-ex4", FN, r"""
**Exercice 4 (7 points)**

On considère la fonction numérique $f$ définie sur $]0;+\infty[$ par $f(x) = x^2 - 2 + (x - 3)\ln x$. Soit $(C)$ sa courbe représentative dans un repère orthonormé $(O;\vec{i},\vec{j})$, unité 2 cm.

**1.** Calculer, et en donner une interprétation graphique : $\lim\limits_{x \to 0^+} f(x)$, $\lim\limits_{x \to +\infty} f(x)$ et $\lim\limits_{x \to +\infty} \dfrac{f(x)}{x}$.

**2. a)** Calculer $f'(x)$ et montrer que la courbe $(C)$ admet au point d'abscisse $x_0 = 1$ une tangente horizontale dont on donnera une équation.

**b)** Calculer $f''(x)$. En déduire les variations de $f'$ et le signe de $f'$.

**c)** Dresser le tableau de variation de $f$.

**3. a)** Montrer que l'équation $f(x) = 0$ admet dans l'intervalle $]0;+\infty[$ exactement deux solutions $\alpha$ et $\beta$ telles que $\alpha < \beta$. Vérifier que $0{,}4 < \alpha < 0{,}5$ et $1{,}6 < \beta < 1{,}7$.

**b)** Construire la courbe $(C)$.

**4.** Soit $g$ la restriction de la fonction $f$ à l'intervalle $I = ]0;1]$.

**a)** Montrer que $g$ réalise une bijection de $I$ sur un intervalle $J$ que l'on déterminera.

**b)** Dresser le tableau de variation de la fonction $g^{-1}$, réciproque de $g$, puis justifier que $\lim\limits_{x \to -1^+} \dfrac{g^{-1}(x) - g^{-1}(-1)}{x + 1} = -\infty$.

**c)** Construire, dans le repère précédent, la courbe $(C')$ représentative de $g^{-1}$.

**5.** Soit la suite numérique $(A_n)$ définie pour tout entier naturel $n \geq 3$ par $A_n = \displaystyle\int_{1/n}^{\alpha} f(t)\,dt$.

**a)** Vérifier que la suite $(A_n)$ est croissante et positive.

**b)** Utiliser une intégration par parties pour calculer $G(x) = \displaystyle\int_1^x (t - 3)\ln t\,dt$. En déduire la primitive $F$ de $f$ sur l'intervalle $]0;+\infty[$ qui vérifie $F(1) = \dfrac{13}{12}$.

**c)** Donner l'expression de $A_n$ en fonction de $n$ et de $\alpha$, et montrer que $\lim A_n = F(\alpha)$.

**d)** Quelle interprétation géométrique peut-on donner à cette limite ?
""", chapitres=[INTEG], note="Numéroté « Exercice 1 » dans le recueil (coquille) ; c'est le quatrième exercice du sujet (3 + 5 + 5 + 7 = 20 points).")


# ═══════════════════════════════ 2009 — session complémentaire ════════════════

_D09SC = ("Classé en 2009 session complémentaire : l'en-tête de l'énoncé dans le recueil porte « 2010 », mais son corrigé "
          "est titré « baccalauréat 2009 session complémentaire » et le sujet D 2010 complémentaire est un autre sujet. ")

_add("bac-d-2009-sc-math-ex1", CPLX, r"""
**Exercice 1 (3 points)**

Parmi les réponses proposées pour chaque question ci-après, une seule réponse est exacte.

| N° | Question | Réponse A | Réponse B | Réponse C |
|---|---|---|---|---|
| 1 | Si $z = 2 - 3i$, son conjugué est : | $\bar{z} = 2 + 3i$ | $\bar{z} = -2 + 3i$ | $\bar{z} = -2 - 3i$ |
| 2 | Si $z = 3 - 3i$, un argument de $z$ est : | $\dfrac{\pi}{2}$ | $-\dfrac{\pi}{4}$ | $\dfrac{3\pi}{4}$ |
| 3 | Si $z = 3 + 4i$, alors $\lvert z\rvert$ est égal à : | $25$ | $\sqrt{7}$ | $5$ |
| 4 | Les solutions dans $\mathbb{C}$ de l'équation $z^2 + 2z + 4 = 0$ sont : | $-1 - i\sqrt{3}$ et $-1 + i\sqrt{3}$ | $2$ et $-2$ | $1 - i\sqrt{3}$ et $1 + i\sqrt{3}$ |
| 5 | Si $A(1 + i)$ et $B(1 - i)$, l'ensemble des points $M$ d'affixe $z$ tels que $\lvert z - 1 + i\rvert = \lvert z - 1 - i\rvert$ est : | le milieu du segment $[AB]$ | la droite $(AB)$ | la médiatrice du segment $[AB]$ |
| 6 | Si $P$, $Q$ et $R$ sont trois points tels que $\dfrac{z_R - z_P}{z_Q - z_P} = -\dfrac{1}{2} - i\dfrac{\sqrt{3}}{2}$, alors le triangle $PQR$ est : | équilatéral | rectangle | isocèle |

Recopie sur la feuille et complète le tableau suivant.

| Question | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Réponse | | | | | | |
""", note=_D09SC)

_add("bac-d-2009-sc-math-ex2", SUITES, r"""
**Exercice 2 (4 points)**

Pour tout entier naturel $n$ on pose $U_n = 2^{2n+1} + 4n - 6$ et $V_n = 2^{2n+1} - 2n + 3$, puis $a_n = U_n - V_n$ et $b_n = U_n + 2V_n$.

**1) a)** Calculer $a_0$, $a_1$, $b_0$ et $b_1$.

**b)** Démontrer que $(a_n)$ est une suite arithmétique dont on donnera le premier terme et la raison.

**c)** Démontrer que $(b_n)$ est une suite géométrique dont on donnera le premier terme et la raison.

**2)** On pose $c_n = \ln b_n$.

**a)** Déterminer la nature de la suite $(c_n)$ et la caractériser.

**b)** On pose $S_n = c_0 + c_1 + \cdots + c_n$ ; vérifier que $S_n$ peut s'écrire sous la forme $S_n = \alpha n^2 + \beta n + \gamma$, où $\alpha$, $\beta$ et $\gamma$ sont des réels à déterminer.
""", note=_D09SC)

_add("bac-d-2009-sc-math-ex3", FN, r"""
**Exercice 3 (6 points)**

Soit $f$ la fonction définie sur $\mathbb{R}$ par $f(x) = (x^2 - 2x + 1)e^x$. Soit $(C)$ sa courbe représentative dans un repère orthonormé $(O;\vec{i},\vec{j})$ d'unité 1 cm.

**1) a)** Calculer $\lim\limits_{x \to -\infty} f(x)$ et interpréter graphiquement.

**b)** Calculer $\lim\limits_{x \to +\infty} f(x)$ et $\lim\limits_{x \to +\infty} \dfrac{f(x)}{x}$, et interpréter graphiquement.

**2)** Calculer $f'(x)$ et vérifier que $(C)$ admet deux tangentes horizontales que l'on déterminera.

**3)** Dresser le tableau de variation de $f$.

**4)** Déterminer l'intersection de $(C)$ avec les axes de coordonnées, puis construire $(C)$ dans le repère $(O;\vec{i},\vec{j})$.

**5) a)** Déterminer les réels $a$, $b$ et $c$ tels que la fonction $F$ définie par $F(x) = (ax^2 + bx + c)e^x$ soit une primitive de $f$ sur $\mathbb{R}$.

**b)** Calculer l'aire du domaine plan délimité par la courbe $(C)$, l'axe des abscisses et les droites d'équations respectives $x = 0$ et $x = 1$.
""", chapitres=[INTEG], note=_D09SC + "1 a) : le recueil imprime une limite en 0+ ; c'est la limite en −∞ qui a une interprétation graphique (corrigé ici).")

_add("bac-d-2009-sc-math-ex4", FN, r"""
**Exercice 4 (7 points)**

Soit $f$ la fonction définie sur $]0;+\infty[$ par $f(x) = \dfrac{3 - 2\ln x}{x^2}$. Soit $(C)$ sa courbe représentative dans un repère orthonormé $(O;\vec{i},\vec{j})$ d'unité 1 cm.

**1) a)** Calculer $\lim\limits_{x \to +\infty} f(x)$ et interpréter graphiquement.

**b)** Calculer $\lim\limits_{x \to 0^+} f(x)$ et interpréter graphiquement.

**c)** Calculer $f'(x)$.

**2) a)** Dresser le tableau de variation de $f$.

**b)** Représenter la courbe $(C)$ dans le repère $(O;\vec{i},\vec{j})$.

**3) a)** Montrer que la restriction $g$ de $f$ à $]0;2[$ est une bijection.

**b)** Dresser le tableau de variation de $g$.

**c)** En déduire que l'équation $g(x) = 3$ admet une unique solution dans l'intervalle $\left[\dfrac{1}{2};\dfrac{3}{2}\right]$.

**4) a)** Déterminer une équation de la tangente à $(C)$ au point d'abscisse $x = 1$.

**b)** Calculer $(g^{-1})'(3)$.
""", note=_D09SC)
