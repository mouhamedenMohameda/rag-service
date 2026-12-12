"""Énoncés — maths série C, session complémentaire 2012 (exercices 1, 2 et 3).

Source : recueil « Annales du Bac C, Mathématiques 2000-2026 » (texte du sujet).
L'exercice 4 (similitudes) est déjà dans ``similitudes_c``. Tout reste en brouillon
tant que le PDF officiel n'a pas été comparé.
"""
ENONCES: dict[str, dict] = {}
CPLX = "Nombres complexes"
FN = "Fonctions Logarithmes et Exponentielles"
IN = "Intégration et Primitives"
SRC = "Retranscrit depuis le recueil d'annales C (texte) ; à confirmer sur le PDF officiel."


def _add(eid, chapitre, enonce, chapitres=None, note=""):
    ENONCES[eid] = {"chapitre": chapitre, "chapitres": [chapitre] + [c for c in (chapitres or []) if c != chapitre],
                    "enonce": enonce.strip(), "note": (note + " " + SRC).strip(), "replace_ocr": True}


_add("bac-c-2012-sc-math-ex1", CPLX, r"""
**Exercice 1 (4 points)**

Le plan complexe est muni d'un repère orthonormé $(O ; \vec{u}, \vec{v})$.

**1.** Pour tout nombre complexe $z$, on pose : $P(z) = z^3 - (4 - 2i)z^2 + (4 - 6i)z - 4 + 8i$.

**a)** Calculer $P(-2i)$ et déterminer les nombres $a$ et $b$ tels que pour tout $z$ de $\mathbb{C}$ : $P(z) = (z + 2i)(z^2 + az + b)$.

**b)** Résoudre, dans l'ensemble des nombres complexes, l'équation $P(z) = 0$.

**2.** Soient $A$, $B$ et $C$ les images des solutions de l'équation $P(z) = 0$ avec $|z_A| < |z_B| < |z_C|$.

**a)** Placer les points $A$, $B$ et $C$.

**b)** Calculer l'affixe du point $G$ barycentre du système $\{(O, 3) ; (A, -4) ; (B, 1) ; (C, 2)\}$. Vérifier que $A$ est le barycentre du système $\{(O, 5) ; (B, -5) ; (G, 2)\}$.

**c)** Déterminer et représenter l'ensemble $\Gamma$ des points $M$ d'affixe $z$ telle que le nombre $\dfrac{z - 1 - i}{z + 2i}$ soit imaginaire pur.

**3.** Pour tout point $M$ du plan on pose : $\varphi(M) = 3MO^2 - 4MA^2 + MB^2 + 2MC^2$ et on note $\Gamma_k$ l'ensemble des points $M$ tels que $\varphi(M) = k$, où $k$ est un réel.

**a)** Discuter suivant les valeurs de $k$, la nature de $\Gamma_k$.

**b)** Déterminer et construire $\Gamma_{16}$.
""")

_add("bac-c-2012-sc-math-ex2", FN, r"""
**Exercice 2 (4 points)**

Soit $f$ la fonction numérique définie sur $]0 ; 1[ \cup ]1 ; +\infty[$ par : $f(x) = \dfrac{1}{x\ln x}$. On désigne par $(C)$ sa courbe représentative dans un repère orthonormé $(O ; \vec{\imath}, \vec{\jmath})$.

**1. a)** Calculer et interpréter graphiquement : $\displaystyle\lim_{x \to 0^+} f(x)$, $\displaystyle\lim_{x \to 1^-} f(x)$, $\displaystyle\lim_{x \to 1^+} f(x)$, $\displaystyle\lim_{x \to +\infty} f(x)$.

**b)** Dresser le tableau de variation de $f$.

**c)** Construire la courbe $(C)$.

**2.** Pour tout entier naturel $n \geq 2$, on pose : $U_n = \displaystyle\sum_{k=2}^{n} \dfrac{1}{k\ln k} - \ln(\ln n) = \dfrac{1}{2\ln 2} + \dfrac{1}{3\ln 3} + \cdots + \dfrac{1}{n\ln n} - \ln(\ln n)$.

**a)** Montrer que pour tout entier naturel $n \geq 2$, $\dfrac{1}{(n+1)\ln(n+1)} \leq \displaystyle\int_n^{n+1} f(t)\,dt \leq \dfrac{1}{n\ln n}$.

**b)** Montrer que pour tout entier naturel $n \geq 2$, $U_{n+1} - U_n = \dfrac{1}{(n+1)\ln(n+1)} - \displaystyle\int_n^{n+1} f(t)\,dt$. En déduire le sens de variation de $(U_n)$.

**c)** Montrer que pour tout entier naturel $n \geq 2$, $U_{n+1} - U_n \geq f(n+1) - f(n)$. En déduire que $U_n \geq -\ln(\ln 2)$.

**d)** Déduire de ce qui précède que la suite $(U_n)$ est convergente vers une limite $\ell$ telle que $-\ln(\ln 2) \leq \ell \leq \dfrac{1}{2\ln 2} - \ln(\ln 2)$.
""", chapitres=[IN, "Suites numériques"])

_add("bac-c-2012-sc-math-ex3", FN, r"""
**Exercice 3 (6 points)**

Soit $f$ la fonction numérique définie sur $\mathbb{R}$ par : $f(x) = \dfrac{2x^3 - 3x^2 + 1}{e^x}$. On désigne par $(C)$ sa courbe représentative dans un repère orthonormé $(O ; \vec{\imath}, \vec{\jmath})$.

**1. a)** Calculer $\displaystyle\lim_{x \to +\infty} f(x)$, $\displaystyle\lim_{x \to -\infty} f(x)$, $\displaystyle\lim_{x \to -\infty} \dfrac{f(x)}{x}$. Interpréter graphiquement.

**b)** Montrer que la courbe $(C)$ de $f$ admet trois tangentes horizontales dont l'une est au point d'abscisse $1$.

**2. a)** Dresser le tableau de variation de $f$.

**b)** Construire la courbe $(C)$.

**3.** Pour tout entier naturel $n$, on pose : $I_n = \displaystyle\int_0^1 x^n e^{-x}\,dx$.

**a)** Montrer que l'écriture précédente définit bien une suite numérique $(I_n)$.

**b)** Montrer que la suite $(I_n)$ est positive et décroissante. Que peut-on en conclure ?

**c)** Donner un encadrement du nombre $I_n$ qui permet de calculer $\displaystyle\lim_{n \to +\infty} I_n$. Calculer cette limite.

**4. a)** Calculer $I_0$.

**b)** Montrer, en utilisant une intégration par parties, que pour tout $n$ : $I_{n+1} = -\dfrac{1}{e} + (n + 1)I_n$.

**c)** Calculer l'aire sous la courbe $(C)$ délimitée par l'axe des abscisses et les droites d'équations respectives $x = 0$ et $x = 1$.
""", chapitres=[IN, "Suites numériques"])
