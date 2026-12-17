"""Énoncés — maths série C, session normale 2012 (exercices 1 à 4).

Source : recueil « Annales du Bac C, Mathématiques 2000-2026 » (texte du sujet).
L'exercice 5 (similitudes) est déjà dans ``similitudes_c``. Tout reste en brouillon
tant que le PDF officiel n'a pas été comparé.
"""
ENONCES: dict[str, dict] = {}
CPLX = "Nombres complexes"
FN = "Fonctions Logarithmes et Exponentielles"
IN = "Intégration et Primitives"
ESP = "Géométrie dans l'espace"
SRC = "Retranscrit depuis le recueil d'annales C (texte) ; à confirmer sur le PDF officiel."


def _add(eid, chapitre, enonce, chapitres=None, note=""):
    ENONCES[eid] = {"chapitre": chapitre, "chapitres": [chapitre] + [c for c in (chapitres or []) if c != chapitre],
                    "enonce": enonce.strip(), "note": (note + " " + SRC).strip(), "replace_ocr": True}


_add("bac-c-2012-sn-math-ex1", FN, r"""
**Exercice 1 (3 points)**

Soit la fonction $f$ définie sur $\mathbb{R}$ par $f(x) = e^x\ln(e^x + 1)$. Soit $(C)$ la courbe représentative de $f$ dans un repère orthonormé $(O ; \vec{\imath}, \vec{\jmath})$.

**1.** Justifier et interpréter graphiquement les limites suivantes : $\displaystyle\lim_{x \to -\infty} f(x) = 0$, $\displaystyle\lim_{x \to +\infty} f(x) = +\infty$ et $\displaystyle\lim_{x \to +\infty} \dfrac{f(x)}{x} = +\infty$.

**2. a)** Dresser le tableau de variation de $f$.

**b)** Montrer que $f$ réalise une bijection de $\mathbb{R}$ sur un intervalle $J$ que l'on déterminera.

**c)** Tracer la courbe $(C)$.

**3.** On pose $I = \displaystyle\int_0^1 f(x)\,dx$. On se propose de calculer $I$ par deux méthodes.

**Méthode a :** Déterminer trois réels $a$, $b$ et $c$ tels que pour tout réel $x$ : $f'(x) = f(x) + ae^x + b + \dfrac{c\,e^{-x}}{1 + e^{-x}}$. En déduire $I$.

**Méthode b :** En posant $t = e^x + 1$, utiliser une intégration par parties pour calculer $I$.
""", chapitres=[IN])

_add("bac-c-2012-sn-math-ex2", ESP, r"""
**Exercice 2 (3 points)**

L'espace est rapporté à un repère orthonormal $(O ; \vec{\imath}, \vec{\jmath}, \vec{k})$. On considère les points $A(2 ; 1 ; 3)$, $B(3 ; 2 ; 1)$, $C(4 ; 1 ; 4)$, $D(5 ; 3 ; -2)$ et $E(6 ; -2 ; -4)$.

**1. a)** Calculer $\overrightarrow{AB}$, $\overrightarrow{AC}$, $\overrightarrow{DE}$. Vérifier que le vecteur $\overrightarrow{DE}$ est normal au plan $(ABC)$.

**b)** Déterminer une équation cartésienne du plan $(ABC)$.

**c)** Déterminer une représentation paramétrique de la droite $(DE)$.

**d)** Déterminer les coordonnées du point $F$ projeté orthogonal de $D$ sur le plan $(ABC)$. Déterminer un réel $k$ tel que $\overrightarrow{EF} = k\,\overrightarrow{DF}$.

**2. a)** Calculer le volume $V$ du tétraèdre $ABCD$. (On rappelle que $V = \dfrac{1}{3}\,\text{Base} \times \text{Hauteur}$.)

**b)** Déterminer les deux ensembles $\Gamma_1$ et $\Gamma_2$ des points $M$ de l'espace définis par : $M \in \Gamma_1 \iff 11MD^2 - ME^2 = -30$ ; $M \in \Gamma_2 \iff MD^2 - ME^2 = -36$.
""")

_add("bac-c-2012-sn-math-ex3", CPLX, r"""
**Exercice 3 (4 points)**

Le plan complexe est muni d'un repère orthonormé $(O ; \vec{u}, \vec{v})$. Dans $\mathbb{C}$, on considère l'équation $E_\theta : z^2 - (6\cos\theta)z + 4 + 5\cos^2\theta = 0$, $\theta \in [0 ; 2\pi[$.

**1. a)** Résoudre, dans $\mathbb{C}$, l'équation $E_\theta$. On note $z_1$, $z_2$ les solutions de $E_\theta$ avec $\operatorname{Im}(z_1) \geq 0$ si $\theta \in [0 ; \pi[$.

**b)** Préciser les valeurs de $\theta$ et les solutions de $E_\theta$ dans les cas suivants :

- L'équation $E_\theta$ admet des solutions doubles. Dans ce cas on note $A_1$ et $A_2$ les points d'affixes respectives $z_1$, $z_2$ avec $\operatorname{Re}(z_1) \geq 0$.
- L'équation $E_\theta$ admet deux solutions imaginaires pures. Dans ce cas on note $B_1$ et $B_2$ les points d'affixes respectives $z_1$, $z_2$ avec $\operatorname{Im}(z_1) \geq 0$.

**2.** Dans le cas général on note $M_1$ et $M_2$ les points d'affixes respectives $z_1$, $z_2$.

**a)** Déterminer le lieu géométrique $\Gamma$ des points $M_1$ et $M_2$ lorsque $\theta$ décrit $[0 ; 2\pi[$.

**b)** Préciser la nature et les éléments caractéristiques de l'ensemble $\Gamma$ et le construire.

**3.** On définit l'application $f$ qui à tout point $M$ d'affixe $z$ associe le point $M'$ d'affixe $z'$, barycentre du système $\{(A_1, -4) ; (B_1, 2) ; (M, 3)\}$.

**a)** Écrire $z'$ en fonction de $z$ puis reconnaître $f$ et donner ses éléments caractéristiques.

**b)** Donner une équation cartésienne de $\Gamma' = f(\Gamma)$. Donner les éléments caractéristiques de $\Gamma'$ dans $(O ; \vec{u}, \vec{v})$.
""", note="Les valeurs $\\theta = 0$ et $\\theta = \\pi$ donnent chacune une solution double ($3$ et $-3$) ; la condition $\\operatorname{Re}(z_1) \\geq 0$ retient $\\theta = 0$, donc $A_1 = A_2$ est le point d'affixe $3$.")

_add("bac-c-2012-sn-math-ex4", FN, r"""
**Exercice 4 (4 points)**

On se propose dans cet exercice de calculer la limite de la suite numérique de terme général $U_n = \dfrac{\sqrt[n]{n!}}{n}$, $n \geq 2$. On considère la fonction $f$ définie sur $]0 ; +\infty[$ par $f(x) = x - \ln x$.

**1.** Dresser le tableau de variation de $f$.

**2.** Soit $\lambda \in \mathbb{R}^*$ ; on pose $I(\lambda) = \displaystyle\int_\lambda^1 f(x)\,dx$.

**a)** En utilisant une intégration par parties, calculer $\displaystyle\int_\lambda^1 \ln x\,dx$.

**b)** En déduire le calcul de $I(\lambda)$ puis $\displaystyle\lim_{\lambda \to 0^+} I(\lambda)$.

**3.** Soit $n \in \mathbb{N}$, $n \geq 2$ ; $k \in \mathbb{N}$ tel que $1 \leq k \leq n$, on pose : $S_n = \dfrac{1}{n}\displaystyle\sum_{k=1}^{n} f\left(\dfrac{k}{n}\right)$.

**a)** Montrer que : $\dfrac{1}{n}f\left(\dfrac{k+1}{n}\right) \leq \displaystyle\int_{k/n}^{(k+1)/n} f(t)\,dt \leq \dfrac{1}{n}f\left(\dfrac{k}{n}\right)$ pour $1 \leq k \leq n - 1$.

**b)** En déduire que : $S_n - \dfrac{1}{n}f\left(\dfrac{1}{n}\right) \leq I\left(\dfrac{1}{n}\right) \leq S_n$ puis que : $I\left(\dfrac{1}{n}\right) \leq S_n \leq I\left(\dfrac{1}{n}\right) + \dfrac{1}{n}f\left(\dfrac{1}{n}\right)$.

**c)** En utilisant 3.b) montrer que $\displaystyle\lim_{n \to +\infty} S_n = \dfrac{3}{2}$.

**4. a)** Montrer que : $\displaystyle\sum_{k=1}^{n} \ln\left(\dfrac{k}{n}\right) = \ln\left(\dfrac{n!}{n^n}\right)$ et que $\displaystyle\sum_{k=1}^{n} k = \dfrac{n(n+1)}{2}$.

**b)** En déduire que : $S_n = \dfrac{n^2 + n}{2n^2} - \ln U_n$.

**c)** Déduire de ce qui précède $\displaystyle\lim_{n \to +\infty} U_n$.
""", chapitres=[IN, "Suites numériques"], note="Le terme général $U_n$ est lu $\\sqrt[n]{n!}/n$ (le recueil a perdu le signe racine n-ième) ; il est cohérent avec la question 4.b), qui donne $\\ln U_n = \\frac{1}{n}\\ln\\frac{n!}{n^n}$.")

# Exercice 2 (géométrie dans l'espace) : la base n'a pas encore de chapitre de maths
# « Géométrie dans l'espace » et load_enonces.py refuse un chapitre inconnu (il
# bloquait tout le fichier, et donc les corrections des exercices 1, 3 et 4).
# L'énoncé vérifié reste ici, intact, mais n'est pas chargé tant que ce chapitre
# n'existe pas : le remettre dans ENONCES à ce moment-là.
EN_ATTENTE: dict[str, dict] = {"bac-c-2012-sn-math-ex2": ENONCES.pop("bac-c-2012-sn-math-ex2")}
