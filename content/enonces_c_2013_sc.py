"""Énoncés — maths série C, session complémentaire 2013 (exercices 1, 2, 3 et 5).

Source : recueil « Annales du Bac C, Mathématiques 2000-2026 » (texte du sujet).
L'exercice 4 (similitudes) est déjà dans ``similitudes_c``. Tout reste en brouillon
tant que le PDF officiel n'a pas été comparé.
"""
ENONCES: dict[str, dict] = {}
CPLX = "Nombres complexes"
FN = "Fonctions Logarithmes et Exponentielles"
IN = "Intégration et Primitives"
LIM = "Fonctions numériques (Limites et Continuité)"
SRC = "Retranscrit depuis le recueil d'annales C (texte) ; à confirmer sur le PDF officiel."


def _add(eid, chapitre, enonce, chapitres=None, note=""):
    ENONCES[eid] = {"chapitre": chapitre, "chapitres": [chapitre] + [c for c in (chapitres or []) if c != chapitre],
                    "enonce": enonce.strip(), "note": (note + " " + SRC).strip(), "replace_ocr": True}


_add("bac-c-2013-sc-math-ex1", LIM, r"""
**Exercice 1 (3 points)**

Soit la fonction $f_n$ définie sur $\mathbb{R}$ par $f_n(x) = x^3 + 2(n + 2)x + 1$. Le paramètre $n$ est un entier naturel. Soit $C_n$ la courbe représentative de $f_n$ dans le plan rapporté à un repère orthonormé direct $(O ; \vec{u}, \vec{v})$.

**1. a)** Dresser le tableau de variation de la fonction $f_0(x) = x^3 + 4x + 1$.

**b)** Montrer que l'équation $f_0(x) = 0$ admet dans $\mathbb{R}$ une solution unique $U_0$ et que $U_0 \in ]-1 ; 0[$.

**c)** Tracer $C_0$.

**2. a)** Montrer que toutes les courbes $C_n$ passent par un point fixe $A$ que l'on déterminera.

**b)** Étudier les positions relatives des courbes $C_n$ et $C_{n+1}$.

**3. a)** Prouver que pour tout entier naturel $n$, l'équation $f_n(x) = 0$ possède une unique solution $U_n$ et que $U_n \in ]-1 ; 0[$.

**b)** On considère la suite de terme général $U_n$. Montrer que la suite $(U_n)$ est croissante. En déduire qu'elle est convergente.
""", chapitres=["Suites numériques"])

_add("bac-c-2013-sc-math-ex2", CPLX, r"""
**Exercice 2 (4 points)**

Pour tout $z$ de $\mathbb{C}$ on pose : $P(z) = z^3 - (4 + 6i)z^2 + (-5 + 18i)z + 18 - 12i$.

**1. a)** Calculer $P(2)$ et $P(3i)$.

**b)** En déduire les nombres complexes $z_1$, $z_2$, $z_3$ solutions de l'équation $P(z) = 0$ tels que $|z_1| \leq |z_2| \leq |z_3|$.

**2.** Dans le plan complexe rapporté au repère orthonormé direct $(O ; \vec{u}, \vec{v})$, on considère les points $A$, $B$ et $C$ d'affixes respectives $z_1$, $z_2$, $z_3$ et le point $G$ barycentre du système $\{(A, 1), (B, -3), (C, 4)\}$. Pour tout point $M$ du plan on pose : $\varphi_1(M) = MA^2 - 3MB^2 + 4MC^2$ et $\varphi_2(M) = 4MA^2 - 2MB^2 - 2MC^2$.

**a)** Vérifier que l'affixe du point $G$ est $z_G = 5 + \dfrac{3}{2}i$.

**b)** Donner une forme réduite de $\varphi_1(M)$ et de $\varphi_2(M)$.

**c)** Déterminer et construire les ensembles $\Gamma_1$ et $\Gamma_2$ des points $M$ du plan tels que : $M \in \Gamma_1 \iff \varphi_1(M) = -3$ et $M \in \Gamma_2 \iff \varphi_2(M) = 44$.
""")

_add("bac-c-2013-sc-math-ex3", FN, r"""
**Exercice 3 (4 points)**

On considère la fonction $f$ définie sur $[0 ; +\infty[$ par $f(x) = \dfrac{2\ln x}{x^2 - \ln x}$ si $x > 0$ et $f(0) = -2$, et on note $C$ sa courbe représentative.

**1. a)** Montrer que $f$ est continue en $0^+$.

**b)** Étudier la dérivabilité de $f$ en zéro à droite et interpréter graphiquement.

**c)** Justifier que $\displaystyle\lim_{x \to +\infty} f(x) = 0$ et interpréter graphiquement.

**2. a)** Dresser le tableau de variation de $f$.

**b)** Donner l'équation de la tangente à $C$ au point d'abscisse $1$.

**c)** Tracer la courbe de $f$.

**3.** On considère la fonction $g$ définie par : $g(t) = t\,f(t)$. Pour tout $x \in [1 ; +\infty[$, on pose $F(x) = \displaystyle\int_1^x g(t)\,dt = \int_1^x t\,f(t)\,dt$.

**a)** Montrer que $F$ est dérivable sur $[1 ; +\infty[$. Calculer $F'(x)$ et montrer que $F$ est croissante.

**b)** Vérifier que pour tout $t$ de $[1 ; +\infty[$, on a : $g(t) \geq \dfrac{2\ln t}{t}$. En déduire $\displaystyle\lim_{x \to +\infty} F(x)$.

**c)** Dresser le tableau de variation de $F$.
""", chapitres=[IN])

_add("bac-c-2013-sc-math-ex5", FN, r"""
**Exercice 5 (4 points)**

Soit $f$ la fonction de variable réelle $x$ définie par : $f(x) = \dfrac{e^x - 1}{e^x + 1}$. Soit $C$ sa courbe représentative dans un repère orthonormé direct $(O ; \vec{\imath}, \vec{\jmath})$.

**1. a)** Vérifier que pour tout réel $x$ on a : $f(x) = -1 + \dfrac{2e^x}{e^x + 1}$ et $f(x) = 1 - \dfrac{2}{e^x + 1}$.

**b)** Calculer $\displaystyle\lim_{x \to -\infty} f(x)$ et $\displaystyle\lim_{x \to +\infty} f(x)$ et interpréter graphiquement.

**2. a)** Dresser le tableau de variation de $f$.

**b)** Tracer $C$ dans le repère $(O ; \vec{\imath}, \vec{\jmath})$.

**c)** Soit $a$ un réel strictement supérieur à $1$. Calculer en fonction de $a$ l'aire du domaine plan limité par la courbe $C$, l'axe des abscisses, l'axe des ordonnées et la droite d'équation $x = \ln a$.

**3.** Pour tout entier naturel non nul $n$, on pose $I_n = \displaystyle\int_0^{\ln a} \big(f(t)\big)^n\,dt$.

**a)** Vérifier que $I_1 = 2\ln\left(\dfrac{a + 1}{2\sqrt{a}}\right)$.

**b)** Vérifier que pour tout réel $x$ : $f^2(x) = 1 - 2f'(x)$. En déduire la valeur de $I_2$.

**c)** Montrer que pour tout entier naturel $n$ on a : $0 \leq I_n \leq \left(\dfrac{a - 1}{a + 1}\right)^n \ln a$. En déduire $\displaystyle\lim_{n \to +\infty} I_n$.

**d)** Montrer que pour tout entier naturel $n$ on a : $I_n - I_{n+2} = \dfrac{2}{n + 1}\left(\dfrac{a - 1}{a + 1}\right)^{n+1}$.

**4.** Pour tout entier naturel $n \geq 1$, on pose $S_n(a) = \displaystyle\sum_{k=1}^{n} \dfrac{1}{k}\left(\dfrac{a - 1}{a + 1}\right)^k$.

**a)** Écrire $S_n(a)$ en fonction de certains termes de la suite $(I_n)$. En déduire $\displaystyle\lim_{n \to +\infty} S_n(a)$.

**b)** Pour tout entier naturel $n \geq 1$, on pose $T_n = \dfrac{9}{11} + \dfrac{1}{2}\left(\dfrac{9}{11}\right)^2 + \dfrac{1}{3}\left(\dfrac{9}{11}\right)^3 + \cdots + \dfrac{1}{n}\left(\dfrac{9}{11}\right)^n = \displaystyle\sum_{k=1}^{n} \dfrac{1}{k}\left(\dfrac{9}{11}\right)^k$. Déterminer $\displaystyle\lim_{n \to +\infty} T_n$.
""", chapitres=[IN, "Suites numériques"], note="Dans les questions 3.c) et 3.d), $I_0 = \\ln a$ (intégrale de la fonction constante 1), utilisée en 4.a).")
