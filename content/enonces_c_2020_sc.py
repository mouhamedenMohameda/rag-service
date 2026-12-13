"""Énoncés — maths série C, session complémentaire 2020 (4 exercices).

Source : scan du sujet « Bac C 2020 MA sc.pdf » (2 pages, sans corrigé ni figure), relu sur
l'image des deux pages. Tout reste en brouillon tant qu'un second lecteur ne l'a pas relu.
"""
ENONCES: dict[str, dict] = {}
CPLX = "Nombres complexes"
SIM = "Similitudes planes directes"
FN = "Fonctions Logarithmes et Exponentielles"
IN = "Intégration et Primitives"
AR = "Arithmétique"
SRC = "Retranscrit du scan du sujet (sans corrigé officiel) ; brouillon à faire relire sur le PDF officiel."


def _add(eid, chapitre, enonce, chapitres=None, note=""):
    ENONCES[eid] = {"chapitre": chapitre, "chapitres": [chapitre] + [c for c in (chapitres or []) if c != chapitre],
                    "enonce": enonce.strip(), "note": (note + " " + SRC).strip(), "replace_ocr": True}


_add("bac-c-2020-sc-math-ex1", AR, r"""
**Exercice 1**

Dans cet exercice $n$ est un entier naturel supérieur ou égal à 2.

**1.** Montrer que $n$ et $2n-1$ sont premiers entre eux.

**2.** On pose $a=n-2$, $b=2n-1$ et $d=\text{PGCD}(a\,;b)$.

**a)** Calculer $b-2a$ et en déduire les valeurs possibles de $d$.

**b)** Montrer que $a$ et $b$ sont multiples de 3 si et seulement si $n+1$ est multiple de 3.

**c)** Soit $p=n^3+n^2-6n$ et $q=2n^2+5n-3$. Justifier que $p$ et $q$ sont divisibles par $n+3$.

**3.** On pose $S=\text{PGCD}\big(n(n-2)\,;\,2n-1\big)$.

**a)** Démontrer que $d$ divise $S$.

**b)** Démontrer que $S$ et $n$ sont premiers entre eux.

**c)** Déduire des questions 3. a) et 3. b) que $S$ est égal à $d$.

**d)** Déterminer le $\text{PGCD}(p\,;q)$ en fonction de $n$.

**4.** Déterminer le $\text{PGCD}(p\,;q)$ pour $n=2020$.
""")

_add("bac-c-2020-sc-math-ex2", FN, r"""
**Exercice 2**

On définit la fonction $f$ sur $\mathbb{R}_+$ par $f(x)=2x-e^{-x^2}$ et on note $(C)$ sa courbe représentative dans un repère orthonormé $(O;\vec i,\vec j)$.

**1. a)** Calculer $\displaystyle\lim_{x\to+\infty} f(x)$ et $\displaystyle\lim_{x\to+\infty}\big(f(x)-2x\big)$.

**b)** Calculer $f'(x)$ et en déduire son signe.

**c)** Dresser le tableau de variation de $f$.

**2. a)** Montrer que $f$ réalise une bijection de $\mathbb{R}_+$ sur un intervalle $J$ que l'on déterminera.

**b)** En déduire que l'équation $f(x)=0$ admet une unique solution $\alpha$ et que $0<\alpha<1$.

**c)** En déduire le signe de $f$ sur $\mathbb{R}_+$.

**3. a)** Justifier que $(C)$ admet une asymptote oblique $D$ à déterminer.

**b)** Montrer que $(C)$ admet une tangente $T$ parallèle à $D$ dont on donnera une équation.

**c)** Construire les droites $D$ et $T$ ainsi que les courbes $(C)$ et $(C')$ où $(C')$ est la courbe de la fonction réciproque $f^{-1}$ de $f$.

**4.** On définit la fonction $g$ sur $\mathbb{R}_+$ par $g(x)=x^2-\displaystyle\int_0^x e^{-t^2}\,dt$.

**a)** Montrer que $g$ est dérivable sur $\mathbb{R}_+$ et que pour tout $x\in\mathbb{R}_+$, $g'(x)=f(x)$.

**b)** Exprimer en fonction de $g(\alpha)$ l'aire $S$ du domaine plan fermé par la courbe $(C)$ et les axes de coordonnées.
""", chapitres=[IN])

_add("bac-c-2020-sc-math-ex3", CPLX, r"""
**Exercice 3**

**1.** Le plan complexe est muni d'un repère orthonormé $(O;\vec u,\vec v)$. Pour tout nombre complexe $z$ on pose :
$$P(z)=z^3-\big(3\sqrt{3}+7i\big)z^2+\big(-8+12i\sqrt{3}\big)z+12\sqrt{3}-4i.$$

**a)** Calculer $P(2i)$ puis résoudre l'équation $P(z)=0$. Soit $A$, $B$ et $C$ les images des solutions de cette équation avec $\text{Im}(z_B)<\text{Im}(z_A)<\text{Im}(z_C)$.

**b)** Placer les points $A$, $B$ et $C$ et préciser la nature du triangle $ABC$.

**c)** Montrer que $O$ est le barycentre du système $\{(A;1);(B;2);(C;-1)\}$.

**d)** Déterminer la nature du triangle $OAB$ et celle du quadrilatère $AOCB$.

**2. a)** Déterminer et construire l'ensemble $\Gamma_1$ des points $M$ du plan tels que $MA^2+2MB^2-MC^2=-8$.

**b)** Déterminer et construire l'ensemble $\Gamma_2$ des points $M$ du plan tels que $MA^2-2MB^2+MC^2=8$.

**c)** Déterminer et construire l'ensemble $\Gamma_3$ des points $M$ du plan tels que $\big(\overrightarrow{MA}+2\overrightarrow{MB}-\overrightarrow{MC}\big)\cdot\big(\overrightarrow{MA}-2\overrightarrow{MB}+\overrightarrow{MC}\big)=-16$.

**3. a)** Déterminer l'écriture complexe de la similitude directe $S$ de centre $A$ qui transforme $B$ en $C$.

**b)** Préciser le rapport et une mesure de l'angle de $S$.

**c)** Soit $D$ l'image de $C$ par $S$, montrer que l'affixe de $D$ est $z_D=10i$.

**d)** Déterminer l'affixe du point $E$ tel que $S(E)=O$.
""", chapitres=[SIM], note="Le scan porte « transforme B et C » en 3.a : lu « B en C », ce que confirme z_D = 10i en 3.c.")

_add("bac-c-2020-sc-math-ex4", FN, r"""
**Exercice 4**

Soit $f$ la fonction numérique de variable réelle $x$ définie par :
$$\begin{cases} f(x)=\dfrac{\ln x}{1-\ln x}, & \text{si } x>0 f(0)=-1 \end{cases}$$
On désigne par $\Gamma$ sa courbe représentative dans un repère orthonormé $(O;\vec i,\vec j)$.

**1. a)** Déterminer le domaine de définition de $f$.

**b)** Montrer que $f$ est continue à droite de 0.

**c)** Étudier et interpréter graphiquement la dérivabilité de $f$ à droite de 0.

**2. a)** Calculer les limites de $f$ aux bornes de son domaine de définition.

**b)** Préciser les asymptotes de la courbe $\Gamma$.

**3. a)** Calculer $f'(x)$ et dresser le tableau de variation de $f$.

**b)** Montrer que le point $A\left(\dfrac1e\,;-\dfrac12\right)$ est un point d'inflexion pour $\Gamma$.

**c)** Écrire l'équation réduite de la tangente $T$ à $\Gamma$ au point $A$.

**d)** Construire $\Gamma$, ses asymptotes et sa tangente $T$.

**4.** Pour tout $n\in\mathbb{N}^*$ on note $I_n=\displaystyle\int_{\frac1e}^{1} e\,\big(1+f(x)\big)^n\,dx$.

**a)** Justifier que pour tout $n\in\mathbb{N}^*$, $I_n=\displaystyle\int_{\frac1e}^{1}\dfrac{e}{(1-\ln x)^n}\,dx$.

**b)** Montrer que la suite $(I_n)$ est décroissante et positive puis en déduire sa convergence.

**c)** Montrer à l'aide d'une intégration par parties que pour tout $n\in\mathbb{N}^*$, $I_n+nI_{n+1}=e-\dfrac{1}{2^n}$.

**d)** Montrer que pour tout $n\ge2$, $\dfrac{1}{n+1}\left(e-\dfrac{1}{2^n}\right)\le I_n\le\dfrac1n\left(e-\dfrac{1}{2^{n-1}}\right)$.

**e)** En déduire $\displaystyle\lim_{n\to+\infty} I_n$ et $\displaystyle\lim_{n\to+\infty} nI_n$.
""", chapitres=[IN, "Suites numériques"], note="Bornes de l'intégrale lues 1/e et 1 sur le scan ; elles redonnent bien la relation du 4.c.")
