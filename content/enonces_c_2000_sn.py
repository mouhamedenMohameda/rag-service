"""Énoncés — maths série C, session normale 2000 (exercice 1 et problème).

Case vide en base. Retranscrit à la main depuis le recueil de l'IPN « Annales du
Baccalauréat National Mathématiques Séries C & TMGM » (IPN/Mr/2012-2013), publié sur
sigmaths.net (baccmaths.pdf, pages 66 à 68 : scan du sujet manuscrit).

L'exercice 2 (application affine de l'espace) n'est PAS repris : dans le recueil,
la page s'arrête au milieu de sa définition et la suite du scan manque (le corrigé
de l'IPN ne le traite pas non plus). Il reste à trouver sur un autre exemplaire.

Chargé par scripts/load_enonces.py (brouillon : rien n'est validé).
"""
ENONCES: dict[str, dict] = {}
CPLX = "Nombres complexes"
FN = "Fonctions Logarithmes et Exponentielles"
IN = "Intégration et Primitives"
SUITES = "Suites numériques"
SRC = ("Source : recueil IPN « Annales du Baccalauréat National Mathématiques Séries C & TMGM » (sigmaths.net), "
       "scan du sujet manuscrit, retranscrit page par page.")


def _add(eid, chapitre, enonce, chapitres=None, note=""):
    assert eid not in ENONCES, eid
    ENONCES[eid] = {"chapitre": chapitre, "chapitres": [chapitre] + [c for c in (chapitres or []) if c != chapitre],
                    "enonce": enonce.strip(), "note": (note + " " + SRC).strip(), "replace_ocr": False}


_add("bac-c-2000-sn-math-ex1", CPLX, r"""
**Exercice 1 (5 points)**

On pose, pour tout nombre complexe $z$ : $f(z) = z^4 + 4z^3 + 6z^2 + (6 - 2i)z + 3 - 2i$.

**1°)** Montrer que le polynôme $f(z)$ possède une, et une seule, racine réelle $z_0$ que l'on déterminera. En déduire une factorisation de $f(z)$ sous la forme $(z - z_0)Q(z)$, où $Q(z)$ est un polynôme du troisième degré que l'on précisera.

**2°)** Vérifier que $Q(i) = 0$ ; en déduire les solutions de l'équation $f(z) = 0$.

**3°)** On note $P$ un plan affine euclidien orienté muni d'un repère orthonormé direct $(O;\vec{u},\vec{v})$. $z_1$, $z_2$, $z_3$ désignant les solutions de l'équation $Q(z) = 0$, on appelle $M_0$, $M_1$, $M_2$, $M_3$ les points de $P$ d'affixes respectives $z_0$, $z_1$, $z_2$, $z_3$. Montrer que $M_1M_2M_3$ est un triangle équilatéral dont le centre de gravité est $M_0$, et faire la figure correspondante.
""")

_add("bac-c-2000-sn-math-ex3", IN, r"""
**Problème (10 points)**

Pour tout entier naturel $n$, soit $f_n$ la fonction définie sur $\mathbb{R}$ par $f_n(x) = \dfrac{e^{-nx}}{1 + e^{-x}}$.

**Partie A**

**1) a)** Étudier les variations de la fonction $f_0$.

**b)** Construire la courbe $(C_0)$ de $f_0$ dans un repère orthonormé $(O;\vec{i},\vec{j})$, unité graphique 4 cm. Montrer que $(C_0)$ admet un centre de symétrie. Comparer $f_1(x)$ et $f_0(-x)$, et construire $(C_1)$ dans le repère $(O;\vec{i},\vec{j})$.

**2)** On pose $U_n = \displaystyle\int_0^1 f_n(x)\,dx$.

**a)** Vérifier que $f_0(x) = \dfrac{e^x}{1 + e^x}$, puis vérifier que $U_0 + U_1 = 1$.

**b)** Montrer que pour tout $n \geq 2$ : $U_n + U_{n-1} = \dfrac{1 - e^{1-n}}{n - 1}$.

**c)** Calculer $U_1$ et $U_2$.

**d)** Montrer que la suite $(U_n)$ est convergente et calculer sa limite.

**Partie B**

Pour tout entier naturel $n$, on note $g_n$ l'application de $[0;1]$ dans $\mathbb{R}$ définie par :

$$g_0(x) = \sqrt{1 - x} + \frac{1}{1 + e^{-x}} \qquad\text{et, si } n \neq 0,\qquad g_n(x) = \frac{x^n\sqrt{1 - x}}{1 + e^{-x}} + \frac{x^n\sqrt{1 - x} + e^{-(n-1)x}}{1 + e^x}.$$

**1) a)** Étudier la continuité et la dérivabilité de $g_n$.

**b)** Vérifier que, pour tout $n$, on a $g_n(x) = f_n(x) + h_n(x)$, où $h_n(x) = x^n\sqrt{1 - x}$.

**2) a)** Donner, en distinguant selon la valeur de $n$, le tableau de variation de $h_n$.

**b)** Tracer les courbes $(A_0)$, $(A_1)$ et $(A_2)$ représentatives de $h_0$, $h_1$ et $h_2$ dans un repère orthonormé.

**3)** Pour tout $n$, on pose $I_n = \displaystyle\int_0^1 g_n(x)\,dx$ et $J_n = \displaystyle\int_0^1 h_n(x)\,dx$.

**a)** Montrer, en intégrant par parties, que pour tout $n \geq 1$ : $J_n = \dfrac{2n}{2n + 3}J_{n-1}$.

**b)** En déduire une expression de $J_n$.

**c)** Donner une expression de $I_n + I_{n-1}$.

**d)** Montrer que pour tout $n$ : $J_n \leq \dfrac{1}{n + 1}$.

**e)** Montrer que pour tout $n > 1$ : $I_n \leq \dfrac{3 - e^{1-n}}{n - 1}$.
""", chapitres=[SUITES, FN], note="Le mot « Problème » et son barème (10 points) ne sont pas lisibles sur le scan ; déduits du total (5 + 5 + 10). La borne inférieure de U_n est peu lisible : 0 est la seule cohérente avec les questions 2 a) et 2 b).")
