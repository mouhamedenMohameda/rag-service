"""Énoncés — maths série C, sessions 2001 à 2009 (normales et complémentaires).

Remplacent les brouillons abrégés (extraction Gemini, ~60 %) de
scripts/fill_bac_c_math_2001_2010.py. Chaque sujet est retranscrit depuis le scan
du sujet officiel publié dans le recueil de l'IPN « Annales du Baccalauréat
National, Mathématiques séries C & TMGM » (IPN/Mr/2012-2013),
MATH_C_recueil_2002-2012_corrige.pdf (pages 19 à 65), lu deux fois (lecture puis
seconde lecture comparée) et confronté mot à mot à une lecture OCR indépendante.
Rien n'est deviné : ce qui est illisible sur le scan est marqué et signalé dans
la note de l'exercice ; une coquille évidente du sujet est corrigée et signalée.

Numérotation : celle des cases existantes (ex1, ex2... dans l'ordre du sujet ;
le problème est le dernier exercice).

Chargé par scripts/load_enonces.py (brouillon : rien n'est validé).
"""
ENONCES: dict[str, dict] = {}
CPLX = "Nombres complexes"
FN = "Fonctions Logarithmes et Exponentielles"
IN = "Intégration et Primitives"
SUITES = "Suites numériques"
SIM = "Similitudes planes directes"
AR = "Arithmétique"
CON = "Coniques"
SRC = ("Source : sujet officiel, scan du recueil IPN « Annales du Baccalauréat National, Mathématiques "
       "séries C & TMGM » (2012-2013), retranscrit et relu deux fois.")


def _add(eid, chapitre, enonce, chapitres=None, note=""):
    assert eid not in ENONCES, eid
    ENONCES[eid] = {"chapitre": chapitre, "chapitres": [chapitre] + [c for c in (chapitres or []) if c != chapitre],
                    "enonce": enonce.strip(), "note": (note + " " + SRC).strip(), "replace_ocr": True}


# ════════════════════ 2001 — session normale ════════════════════
_add("bac-c-2001-sn-math-ex1", SIM, r"""
**Exercice 1 (4 points)**

Le plan complexe est muni d'un repère orthonormé $(O ; \vec{u}, \vec{v})$. Pour tout réel $\theta \in \left]0 ; \dfrac{\pi}{2}\right[$, on définit l'application $f_\theta$ du plan complexe dans lui-même qui, à tout point $M$ d'affixe $z$, associe le point $M'$ d'affixe $z'$ telle que : $z' = (1 - i\cos\theta)z - \cos\theta$.

**1.** Montrer que $f_\theta$ est une similitude directe dont on précisera le rapport, en fonction de $\theta$, et le centre.

**2.** Soit $\Omega$ le point d'affixe $i$ et soit $\alpha$ la mesure de l'angle de la similitude $f_\theta$ telle que $-\pi < \alpha \leq \pi$.

**a)** Démontrer que si $M$ est un point distinct de $\Omega$, alors le triangle $\Omega MM'$ est rectangle et de sens indirect.

**b)** Prouver que si $M$ est un point distinct de $\Omega$, alors $\dfrac{\Omega M}{\Omega M'} > \dfrac{1}{\sqrt{2}}$ ; en déduire que : $-\dfrac{\pi}{4} < \alpha < 0$.

**3.** Soit $A$ un point du plan distinct de $\Omega$. Déterminer les ensembles de points suivants quand $\theta$ décrit $\left]0 ; \dfrac{\pi}{2}\right[$ :

**a)** $\Gamma_1$ : l'ensemble des points $M$ tels que $f_\theta(A) = M$ ($\Gamma_1$ est l'ensemble des images de $A$) ;

**b)** $\Gamma_2$ : l'ensemble des points $M$ tels que $f_\theta(M) = A$ ($\Gamma_2$ est l'ensemble des antécédents de $A$).

**4.** Construire sur la même figure les ensembles $\Gamma_1$ et $\Gamma_2$ dans le cas particulier $A(1 ; 1)$.
""", chapitres=[CPLX], note="L'application est notée $f_0$ (indice zéro) sur le scan ; c'est $f_\\theta$, qui dépend de $\\theta$ (question 1).")

_add("bac-c-2001-sn-math-ex2", SIM, r"""
**Exercice 2 (5 points)**

Dans le plan orienté, on considère un losange $ABCD$ direct de centre $O$ tel que : $(\overrightarrow{AB} ; \overrightarrow{AD}) = \dfrac{\pi}{3}\ [2\pi]$ et soient les points $I$, $J$, $K$ et $L$ les milieux respectifs des segments $[AB]$, $[BC]$, $[CD]$ et $[DA]$ ; soit le point $P \in [OA]$ tel que le triangle $PBD$ soit rectangle en $P$. On considère les transformations suivantes :

- $r_1$ : la rotation de centre $D$ et d'angle $-\dfrac{\pi}{3}$ ; $\quad r_2$ : la rotation de centre $B$ et d'angle $\dfrac{2\pi}{3}$ ;
- $s_1$ : la réflexion d'axe $(BD)$ ; $\quad s_2$ : la réflexion d'axe $(BC)$ ; et $g = r_1 \circ s_2$.

**1. a)** Placer les données précédentes sur une figure qui sera complétée au fur et à mesure (pour une meilleure construction, prendre $(AC)$ horizontale et $AB > 5$ cm).

**b)** Déterminer les images des deux points $B$ et $C$ par : $r_1$, $r_2$ et $s_1$.

**2. a)** Déterminer $g(B)$ et $g(C)$.

**b)** Déterminer la nature de $g$ puis donner sa forme réduite.

**3.** Soit $(E)$ l'ellipse de foyers $B$ et $C$ et passant par le point $O$, et soit $2a$ $(a > 0)$ la longueur du grand axe de $(E)$.

**a)** Montrer que $K \in (E)$ et que $CP = 2a$.

**b)** En déduire une construction géométrique (à justifier) des deux sommets de l'axe focal de $(E)$, puis de ses deux autres sommets ; construire $(E)$ sur la figure précédente.

**4.** On pose $r_1(E) = E_1$ ; $r_2(E) = E_2$ ; $s_1(E) = E_3$ ; $g(E) = E_4$.

**a)** En utilisant les questions précédentes, déterminer $(E_1)$, $(E_2)$, $(E_3)$ et $(E_4)$ ; quelle remarque peut-on tirer concernant ces quatre courbes ?

**b)** Construire $E_1$ sur la figure précédente ; puis les points $(K_i)_{1 \leq i \leq 4}$ tels que : $r_1(K) = K_1$ ; $r_2(K) = K_2$ ; $s_1(K) = K_3$ ; $g(K) = K_4$. Quelle remarque peut-on en tirer ? Interpréter.
""", chapitres=[CON])

_add("bac-c-2001-sn-math-ex3", FN, r"""
**Problème (11 points)**

*On se propose dans ce problème d'étudier une famille de fonctions et quelques propriétés de leurs graphes.*

**Partie A : fonction auxiliaire**

Soit $g_m$ le trinôme défini pour tout $x$ réel par : $g_m(x) = x^2 + 2x - 2m$ où $m$ est un paramètre réel non nul.

**1.** Discuter, suivant les valeurs de $m$, le nombre de solutions dans $\mathbb{R}$ de l'équation $g_m(x) = 0$.

**2.** Dans le cas où l'équation $g_m(x) = 0$ admet deux solutions réelles distinctes $x'$ et $x''$ telles que $x' < x''$ ; montrer que si $m < 0$, alors $-2 < x' < x'' < 0$ ; et que si $m > 0$, alors $x' < -2 < 0 < x''$.

*N.B. : dans la suite du problème, on suppose que $m > 0$, et on considère le plan rapporté au repère orthonormé $(O ; \vec{\imath}, \vec{\jmath})$, unité $1$ cm.*

**Partie B : étude d'une famille de fonctions**

Soit la fonction numérique $f_m$ définie par : $f_m(x) = x + m\ln\left|\dfrac{x + 2}{x}\right|$, où $\ln$ désigne la fonction logarithme népérien, et soit $(C_m)$ sa courbe représentative dans le repère $(O ; \vec{\imath}, \vec{\jmath})$.

**1. a)** Déterminer l'ensemble de définition de $f_m$ puis calculer les limites de $f_m$ à ses bornes.

**b)** Étudier, suivant les valeurs du paramètre réel strictement positif $m$, les variations de $f_m$.

**2. a)** Prouver que toutes les courbes $(C_m)$ passent par un point fixe $I$ dont on déterminera les coordonnées, et que ce point est un centre de symétrie de toute courbe $(C_m)$.

**b)** Déterminer les asymptotes à $(C_m)$ puis étudier la position relative de $(C_m)$ par rapport à son asymptote oblique $(\Delta)$.

**c)** Tracer la courbe $(C_1)$ dans le repère $(O ; \vec{\imath}, \vec{\jmath})$ (les points d'inflexion et d'intersection avec les axes de coordonnées ne sont pas demandés).

**Partie C : construction d'une courbe $(C_m)$ à partir de $(C_1)$**

Soit $\varphi_m$ l'application du plan dans lui-même qui, à tout point $M(x ; y)$ d'affixe $z$, associe le point $M'(x' ; y')$ d'affixe $z'$ tel que : $z' = \dfrac{1}{2}\big[(1 + m) + (1 - m)i\big]z + \dfrac{1}{2}\big[(1 - m) + (1 - m)i\big]\bar{z}$ où $m \in \mathbb{R}_+^* \setminus \{1\}$ et $\bar{z}$ désigne le conjugué de $z$.

**1. a)** Écrire $x'$ et $y'$ en fonction de $x$, $y$ et du paramètre $m$.

**b)** Démontrer que l'ensemble des points invariants par $\varphi_m$ est la droite $(\Delta)$ d'équation $y = x$.

**c)** Démontrer que si $M$ n'est pas un point de $(\Delta)$, alors la droite $(MM')$ est parallèle à une droite fixe $(\Delta')$ dont on donnera un vecteur directeur.

**d)** Soit $M_0$ le projeté de $M$ sur $(\Delta)$ parallèlement à $(\Delta')$ ; exprimer $\overrightarrow{M_0M'}$ en fonction de $\overrightarrow{M_0M}$.

**2. a)** Démontrer que $\varphi_m(C_1) = (C_m)$ ; en déduire une construction géométrique simple de $(C_m)$, point par point, à partir de $(C_1)$.

**b)** Construire alors $(C_2)$ dans le même repère $(O ; \vec{\imath}, \vec{\jmath})$.

**Partie D : étude de la convergence d'une suite**

Soit $\lambda$ un réel tel que $0 < \lambda < 1$ et $A(\lambda)$ l'aire du domaine délimité par $(C_m)$, $(C_{m+1})$ et les droites d'équations respectives $x = \lambda$ et $x = 1$ dans le repère $(O ; \vec{\imath}, \vec{\jmath})$.

**1.** En utilisant une intégration par parties, calculer $A(\lambda)$ puis déterminer $\displaystyle\lim_{\lambda \to 0} A(\lambda)$.

**2.** On considère la fonction $h$ définie pour tout réel strictement positif par : $h(x) = \ln\left(1 + \dfrac{2}{x}\right)$ et, pour tout entier naturel $n \geq 1$, on considère la suite $(S_n)_{n \in \mathbb{N}^*}$ de terme général : $S_n = \dfrac{1}{n}\displaystyle\sum_{p=1}^{n} h\left(\dfrac{p}{n}\right)$.

**a)** Déterminer le sens de variation de $h$ sur $]0 ; 1]$ puis prouver que pour tout entier naturel $p$ vérifiant $1 \leq p \leq n - 1$ on a : $\dfrac{1}{n}h\left(\dfrac{p + 1}{n}\right) \leq \displaystyle\int_{\frac{p}{n}}^{\frac{p+1}{n}} h(x)\,dx \leq \dfrac{1}{n}h\left(\dfrac{p}{n}\right)$.

**b)** En déduire que : $S_n - \dfrac{1}{n}h\left(\dfrac{1}{n}\right) \leq A\left(\dfrac{1}{n}\right) \leq S_n$ et que : $A\left(\dfrac{1}{n}\right) \leq S_n \leq A\left(\dfrac{1}{n}\right) + \dfrac{1}{n}h\left(\dfrac{1}{n}\right)$.

**c)** Déduire de D.1) que : $\displaystyle\lim_{n \to +\infty} S_n = \ln\left(\dfrac{27}{4}\right)$.
""", chapitres=[IN, "Suites numériques", CPLX])


# ════════════════════ 2001 — session complémentaire ════════════════════
_add("bac-c-2001-sc-math-ex1", CPLX, r"""
**Exercice 1 (4 points) — uniquement pour les candidats de la série C**

Pour tout nombre complexe $z$ on pose : $P(z) = z^4 - (2 + 6i)z^3 + (-12 + 9i)z^2 + (13 + 9i)z + 2 - 6i$.

**1. a)** Calculer $P(i)$ et $P(2i)$.

**b)** Déterminer les nombres complexes $a$ et $b$ tels que pour tout nombre complexe $z$ on a : $P(z) = (z^2 - 3iz - 2)(z^2 + az + b)$.

**c)** Déterminer les nombres complexes $z_1$, $z_2$, $z_3$ et $z_4$ solutions de l'équation $P(z) = 0$ tels que : $|z_1| < |z_2| < |z_3| < |z_4|$.

**2.** On écrit chacun des nombres $z_1$, $z_2$, $z_3$ et $z_4$ sur l'une des quatre faces d'un dé tétraédrique truqué. On lance ce dé et on admet que la probabilité pour que l'une de ces faces soit cachée est proportionnelle au carré du module du nombre complexe $z_k$ inscrit sur cette face, c'est-à-dire que : $p_k = t|z_k|^2$ ; $k \in \{1 ; 2 ; 3 ; 4\}$ où $t \in \mathbb{R}_+^*$.

**a)** Démontrer que : $p_1 = \dfrac{1}{12}$.

**b)** Calculer $p_2$, $p_3$ et $p_4$.

**c)** Soit $X$ la variable aléatoire réelle qui, à chaque jet du tétraèdre, associe la somme des parties imaginaires des nombres inscrits sur les faces latérales de ce dé. Vérifier que $X$ prend exactement deux valeurs puis déterminer sa loi de probabilité.
""", chapitres=["Probabilités"],
     note="Le sujet a deux exercices 1 au choix selon la série : celui-ci (série C) et l'exercice 1 de la série TMGM (équations différentielles), repris à part.")

_add("bac-c-2001-sc-math-ex2", "Équations différentielles", r"""
**Exercice 1 (4 points) — uniquement pour les candidats de la série TMGM**

**1.** Résoudre l'équation différentielle suivante : $(E)$ : $y'' - 4y' + 5y = 0$.

**2.** On considère l'équation différentielle : $(E')$ : $y'' - 4y' + 5y = (-x + 1)e^x$.

**a)** Déterminer les réels $a$ et $b$ tels que la fonction $g$ définie par $g(x) = (ax + b)e^x$ soit une solution de $(E')$.

**b)** $h$ désignant une solution quelconque de l'équation différentielle $(E)$, montrer que la fonction $f$ telle que $f(x) = g(x) + h(x)$ est une solution de l'équation $(E')$.

**3.** Déterminer, parmi les fonctions $f$ définies au 2.b), celle dont la courbe représentative dans un repère orthonormé passe par le point $A(0 ; 1)$ et admet en ce point une tangente parallèle à la droite d'équation $y + x = 0$.
""", note="Exercice réservé à la série TMGM (le sujet donne au choix l'exercice 1 de la série C, repris à part).")

_add("bac-c-2001-sc-math-ex3", IN, r"""
**Exercice 2 (5 points)**

Soit la fonction $f_n$ définie par : $\forall x \in \mathbb{R}$, $f_n(x) = x^ne^{1-x}$, où $n$ est un entier naturel non nul et $e$ est la base du logarithme népérien $\ln$.

**1.** Dresser le tableau de variations de la fonction $f_1$ (le cas où $n = 1$).

**2.** Pour tout entier naturel non nul $n$ on pose : $U_n = \displaystyle\int_0^1 f_n(x)\,dx$.

**a)** En utilisant une intégration par parties, prouver que : $U_1 = e - 2$.

**b)** Démontrer que : $\forall n \in \mathbb{N}^*$, $\dfrac{1}{n + 1} \leq U_n \leq \dfrac{e}{n + 1}$.

**c)** Démontrer, en utilisant une intégration par parties, la relation de récurrence suivante : $\forall n \in \mathbb{N}^*$, $U_{n+1} = (n + 1)U_n - 1$.

**3.** Pour tout entier naturel non nul $n$ on pose : $V_n = n!\,e - U_n$.

**a)** Démontrer que : $\forall n \in \mathbb{N}^*$, $V_{n+1} = (n + 1)V_n + 1$.

**b)** Démontrer par récurrence que : $\forall n \in \mathbb{N}^*$, $V_n \in \mathbb{N}$.

**c)** Montrer que pour tout entier $n \geq 2$, le nombre $n!\,e = V_n + U_n$ n'est pas un entier naturel.

**4.** Soient $p$ et $q$ deux entiers naturels strictement positifs.

**a)** Prouver que pour tout entier naturel $n \geq q$, le nombre $\dfrac{n!\,p}{q}$ est un entier naturel.

**b)** Prouver, en utilisant une démonstration par l'absurde, que le nombre $e$ n'est pas rationnel (pour cela on peut supposer que $e = \dfrac{p}{q}$ où $p, q \in \mathbb{N}^*$).
""", chapitres=["Suites numériques", FN])

_add("bac-c-2001-sc-math-ex4", SIM, r"""
**Problème (11 points)**

**Partie A**

Dans le plan orienté, on considère le triangle direct $ABB'$ dont tous les angles sont aigus et on pose $(\overrightarrow{AB} ; \overrightarrow{AB'}) = \theta\ [2\pi]$. On construit à l'extérieur de ce triangle deux carrés $ABCD$ et $AB'C'D'$ de centres respectifs $O$ et $O'$, et soit $P$ et $Q$ les milieux respectifs de $[BB']$ et $[DD']$.

**1. a)** Faire une figure illustrant les données précédentes.

**b)** Prouver que $B'D = BD'$ et que $(B'D) \perp (BD')$ ; en déduire la nature du quadrilatère $OPO'Q$.

**2.** Soit $I$ le point de concours des segments $[B'D]$ et $[BD']$.

**a)** Prouver que les points $A$ et $I$ sont symétriques par rapport à la droite $(OO')$.

**b)** En déduire que : $AQ = IP = \dfrac{BB'}{2}$ et $AP = IQ = \dfrac{DD'}{2}$.

**3.** Les droites $(AQ)$ et $(BB')$ se coupent en $H$ et les droites $(AP)$ et $(DD')$ se coupent en $K$.

**a)** Calculer les produits scalaires suivants : $\overrightarrow{AQ} \cdot \overrightarrow{BB'}$ et $\overrightarrow{AP} \cdot \overrightarrow{DD'}$ ; en déduire que les droites $(AQ)$ et $(AP)$ sont respectivement des hauteurs dans les triangles $ABB'$ et $ADD'$.

**b)** Prouver que les six points $O$, $O'$, $P$, $Q$, $H$ et $K$ sont cocycliques.

**Partie B**

On suppose, dans la suite du problème, que $\theta \in \left]0 ; \dfrac{\pi}{2}\right[ \setminus \left\{\dfrac{\pi}{4}\right\}$ où $(\overrightarrow{AB} ; \overrightarrow{AB'}) = \theta\ [2\pi]$. Soient $\Gamma$ et $\Gamma'$ les deux cercles circonscrits respectivement aux carrés $ABCD$ et $AB'C'D'$. On considère la similitude directe $s$ de centre $I$ qui transforme $O$ en $O'$.

**1. a)** Faire une nouvelle figure (pour une meilleure construction, prendre $\theta = 50°$ ; $AB' = 7$ cm ; $AB = 5$ cm) puis déterminer l'intersection des deux cercles $\Gamma$ et $\Gamma'$.

**b)** Construire le point $A_1$ tel que $s(A) = A_1$ ; donner une justification de cette construction.

**2.** Soit $M$ un point de $\Gamma$ distinct de $A$ et de $I$ ; on pose $s(M) = M_1$.

**a)** Comparer les deux angles $(\overrightarrow{OI} ; \overrightarrow{OM})$ et $(\overrightarrow{O'I} ; \overrightarrow{O'M_1})$ ; puis démontrer que les points $A$, $M$ et $M_1$ sont alignés.

**b)** Déduire de ce qui précède une construction simple de $M_1$ pour un point $M$ donné de $\Gamma$ distinct de $A$ et de $I$.

**3.** Soient les points $A_1$, $B_1$, $C_1$ et $D_1$ les images respectives des points $A$, $B$, $C$ et $D$ par $s$ ; on pose : $[AB'] \cap [A_1B_1] = \{E\}$, $[B'C'] \cap [A_1D_1] = \{F\}$, $[C'D'] \cap [D_1C_1] = \{G\}$ et $[D'A] \cap [C_1B_1] = \{J\}$.

**a)** Construire les points $B_1$, $C_1$ et $D_1$ ; en déduire une deuxième méthode de construction du point $A_1$ (le point $A_1$ a été construit au B.1.b).

**b)** Montrer que le quadrilatère $A_1B_1C_1D_1$ est un carré de centre $O'$.

**4.** Soit $r$ la rotation de centre $O'$ et d'angle $\dfrac{\pi}{2}$. Démontrer que $r(E) = F$ et $r(F) = G$ ; en déduire que le quadrilatère $EFGJ$ est un carré de centre $O'$.

**Partie C**

Dans cette partie on conserve la figure précédente (celle de la partie B). On désigne par $\alpha$ l'angle de la similitude $s$ définie dans la partie B. On pose : $\beta = (\overrightarrow{B_1A_1} ; \overrightarrow{AB'})\ [2\pi]$.

**1. a)** Prouver que : $\alpha = -\theta - \dfrac{\pi}{2}\ [2\pi]$ $\quad (1)$ ; $\quad \alpha = \theta - \beta + \pi\ [2\pi]$ $\quad (2)$.

**b)** En déduire que : $\beta = 2\theta - \dfrac{\pi}{2}\ [2\pi]$ $\quad (3)$.

**2. a)** Démontrer que : $(\overrightarrow{O'B_1} ; \overrightarrow{O'A}) = \beta\ [2\pi]$.

**b)** Pour quelles valeurs de $\beta$ l'octogone formé par les sommets des deux carrés $AB'C'D'$ et $A_1B_1C_1D_1$ est-il régulier ?

**c)** En déduire les valeurs de l'angle $\theta = (\overrightarrow{AB} ; \overrightarrow{AB'})$ pour lesquelles l'octogone précédent est régulier.

**3.** Calculer, dans la situation précédente C.2.c), l'aire du carré $EFGJ$ en fonction de $AB' = a$, longueur du côté du triangle $ABB'$.
""")


# ════════════════════ 2002 — session normale ════════════════════
_add("bac-c-2002-sn-math-ex1", "Géométrie dans l'espace", r"""
**Exercice 1 (4 points)**

On considère le cube $ABCDEFGH$ de centre $O$ et d'arête $a$ $(a > 0)$ (une figure du cube accompagne le sujet ; ne pas refaire la figure).

**1.** Montrer que les triangles $BED$ et $CHF$ sont équilatéraux.

**2.** Soient $I$ et $J$ les centres de gravité respectifs des triangles $BED$ et $CHF$.

**a)** Prouver que : $\overrightarrow{AI} = \dfrac{1}{3}\overrightarrow{AG}$ et $\overrightarrow{GJ} = \dfrac{1}{3}\overrightarrow{GA}$.

**b)** En déduire que : $\overrightarrow{AI} = \overrightarrow{IJ} = \overrightarrow{JG}$ et que $O$ est le milieu de $[IJ]$.

**3.** Soit $s_1$ la réflexion de plan $(BAG)$ et soit $s_2$ la réflexion de plan $(DAG)$ ; on pose $f = s_1 \circ s_2$.

**a)** Montrer que $f$ est une rotation puis déterminer $f(G)$ et $f(A)$ ; que peut-on en déduire ?

**b)** Montrer que la droite $(AG)$ est perpendiculaire aux deux plans $(BED)$ et $(CHF)$.

**c)** Montrer que $f$ laisse globalement invariants les triangles $BED$ et $CHF$.

**d)** En déduire l'angle de $f$ par rapport à un axe orienté dont on donnera le sens.
""", note="Sur la figure du sujet, $ABCD$ est la face du bas et $E$, $F$, $G$, $H$ sont respectivement au-dessus de $A$, $B$, $C$, $D$.")

_add("bac-c-2002-sn-math-ex2", SIM, r"""
**Exercice 2 (5 points)**

On considère un triangle $ABC$ direct, rectangle et isocèle en $A$ et soit $\Sigma$ et $\Gamma$ deux cercles passant par $A$ et de centres respectifs $B$ et $C$. Soit $G$ le deuxième point d'intersection de $\Sigma$ et $\Gamma$ et soit $D$ le point de $\Sigma$ diamétralement opposé à $A$.

**1. a)** Faire une figure illustrant les données précédentes, à compléter au fur et à mesure (on prend pour la construction $AB = 4$ cm).

**b)** Prouver l'existence d'une unique rotation $r$ qui transforme $A$ en $D$ et $C$ en $B$ ; donner ses éléments caractéristiques.

**2.** Pour tout point $M$ de $\Gamma$, distinct de $G$, on pose $r(M) = M'$ ; la droite $(GM)$ coupe $\Sigma$ en $N'$ et la droite $(GM')$ coupe $\Gamma$ en $N$.

**a)** Construire les deux points $R$ et $S$ tels que les deux quadrilatères $M'GMR$ et $N'GNS$ soient des carrés, puis déterminer les éléments caractéristiques de la similitude directe $s$ qui transforme $M$ en $R$ et $N$ en $S$.

**b)** Prouver que la droite $(RS)$ passe par un point fixe lorsque $M$ décrit $\Gamma$ privé de $G$.

**3.** Soit $s'$ la similitude directe qui transforme $D$ en $B$ et $B$ en $C$ ; et soit $I$ son centre.

**a)** Déterminer l'angle et le rapport de $s'$.

**b)** Démontrer que $(\overrightarrow{ID}, \overrightarrow{IB}) = (\overrightarrow{GD}, \overrightarrow{GB})\ [\pi]$ $\quad (1)$ et $(\overrightarrow{ID}, \overrightarrow{IC}) = (\overrightarrow{AD}, \overrightarrow{AC})\ [\pi]$ $\quad (2)$.

**c)** Déduire de $(1)$ et de $(2)$ la position du point $I$, centre de $s'$, puis déterminer la nature du quadrilatère $ACID$.

**4.** On pose $f = s \circ s'$ ; montrer que $f$ est une homothétie et déterminer son rapport et son centre.
""")

_add("bac-c-2002-sn-math-ex3", FN, r"""
**Problème (11 points)**

*N.B. : la partie C de ce problème peut être traitée avant la partie B.*

**Partie A**

On considère la fonction numérique $f$ définie par : $f(x) = \dfrac{1}{\ln x}$ pour $x \in ]0 ; 1[ \cup ]1 ; +\infty[$ et $f(0) = 0$. Soit $C_0$ sa courbe représentative dans un repère orthonormé $(O ; \vec{\imath}, \vec{\jmath})$ (unité $1$ cm).

**1.** Étudier la continuité et la dérivabilité de $f$ au point d'abscisse $x_0 = 0$.

**2.** Dresser le tableau de variation de $f$.

**3.** Démontrer que $C_0$ admet un point d'inflexion dont on donnera les coordonnées.

**4.** Construire $C_0$ dans le repère $(O ; \vec{\imath}, \vec{\jmath})$.

**Partie B**

Soit $f_n$ la fonction définie sur $\mathbb{R}_+^* \setminus \{e^n\}$ par : $f_n(x) = \dfrac{e^n}{-n + \ln x}$ où $n$ est un entier naturel, et soit $C_n$ sa courbe représentative dans le repère orthonormé $(O ; \vec{\imath}, \vec{\jmath})$.

**1.** Démontrer que $C_n$ est l'image de $C_0$ par une homothétie $h_n$ de centre $O$ dont on donnera le rapport.

**2.** Dresser le tableau de variation de $f_n$ (on pourra le déduire de celui de $f$).

**3.** Démontrer que la courbe $C_{n+1}$ de $f_{n+1}$ est l'image de $C_n$ par $h_1$.

**4. a)** Démontrer que les deux courbes $C_n$ et $C_{n+1}$ se coupent en un point $M_n$ d'abscisse $x_n = e^{n - \frac{1}{e - 1}}$.

**b)** Démontrer que les points $M_n$ appartiennent à une droite fixe passant par $O$.

**c)** Construire, dans un même repère, une allure de $C_n$ et $C_{n+1}$ ; en déduire la position relative de ces deux courbes (à résumer dans un tableau).

**5.** Soit $g$ la fonction définie sur $\mathbb{R}_+^* \setminus \{e\}$ par : $g(x) = \dfrac{e}{-1 + \ln x}$. Comment déduire de $C_0$ une construction de la courbe $\Gamma$ représentative de $g$ (sans étudier $g$) ? Construire $C_0$ et $\Gamma$ dans un nouveau repère.

**Partie C**

Soit $F$ la fonction numérique définie par : $F(x) = \displaystyle\int_x^{e^{x-1}} f(t)\,dt$ pour $x > 1$ et $F(1) = 0$, où $f$ est la fonction définie à la partie A (le calcul de l'intégrale $F(x)$ n'est pas demandé).

**1.** Montrer que pour tout $x > 1$ on a : $e^{x-1} \geq x$ puis justifier l'existence de $F(x)$ pour tout $x \geq 1$.

**2. a)** Montrer que pour tout $x > 1$ on a : $\dfrac{e^{x-1} - x}{x - 1} \leq F(x) \leq \dfrac{e^{x-1} - x}{\ln x}$ $\quad (*)$.

**b)** En déduire que $F$ est continue au point d'abscisse $x_1 = 1$.

**3.** Soit $G$ la restriction de $F$ sur $[2 ; +\infty[$.

**a)** Calculer $G'(x)$ et $G''(x)$ puis montrer que $\forall x \geq 2$ : $G'(x) > 0$.

**b)** Calculer $\displaystyle\lim_{x \to +\infty} G(x)$ et $\displaystyle\lim_{x \to +\infty} \dfrac{G(x)}{x}$ (on pourra utiliser l'inégalité $(*)$).

**c)** Dresser le tableau de variation de $G$ puis construire une allure de sa courbe représentative dans un nouveau repère orthonormé.
""", chapitres=[IN], note="En B.4.a), l'exposant de $x_n$ est imprimé en très petit : lu $n - \\frac{1}{e-1}$, valeur que donne le calcul $f_n(x) = f_{n+1}(x)$.")


# ════════════════════ 2002 — session complémentaire ════════════════════
_add("bac-c-2002-sc-math-ex1", CON, r"""
**Exercice 1 (4 points)**

Soit $\theta$ un nombre réel tel que $\theta \in [0, 2\pi]$.

**1.** Résoudre, dans l'ensemble des nombres complexes, l'équation : $z^2 - (8\cos\theta)z + 16 - 7\sin^2\theta = 0$ et soient $z_1$ et $z_2$ ses deux solutions.

**2.** On considère le plan complexe muni d'un repère orthonormé $(O ; \vec{u}, \vec{v})$, unité $1$ cm. On note $M_1$ et $M_2$ les points d'affixes respectives $z_1$ et $z_2$ et soit $\Gamma$ l'ensemble des points $M_1$ et $M_2$ lorsque $\theta$ décrit $[0, 2\pi]$.

**a)** Déterminer une équation cartésienne de $\Gamma$.

**b)** Quelle est la nature de $\Gamma$ ? Donner ses éléments caractéristiques puis construire cet ensemble dans le repère $(O ; \vec{u}, \vec{v})$.

**3.** Soit le point $A(0 ; 1)$ et soit $M$ un point de $\Gamma$. On considère le point $G$ barycentre du système de points pondérés $\{(A, -3), (M, 1)\}$.

**a)** Démontrer que lorsque $M$ décrit $\Gamma$ alors le point $G$ décrit une ellipse $\Gamma'$ dont on précisera le centre et les sommets.

**b)** En déduire une équation cartésienne de $\Gamma'$ dans le repère $(O ; \vec{u}, \vec{v})$ puis la construire.

**c)** Pour $\theta = \dfrac{\pi}{3}$, construire les points $M_1$, $M_2$, $G_1$ et $G_2$ sur la figure précédente.
""", chapitres=[CPLX])

_add("bac-c-2002-sc-math-ex2", SIM, r"""
**Exercice 2 (5 points)**

Dans le plan orienté, on considère un triangle $ABC$ équilatéral de sens direct. Soit $I$ le milieu du segment $[BC]$ et $O$ le milieu du segment $[AC]$ et soit $B'$ le symétrique de $B$ par rapport à $O$.

**1.** Soit $t$ la translation de vecteur $\overrightarrow{OB}$ et soit $r$ la rotation de centre $A$ et d'angle $\dfrac{\pi}{3}$ ; on pose $f = t \circ r$.

**a)** Faire une figure illustrant les données précédentes puis placer les points $f(A) = A'$ et $f(B) = C'$.

**b)** Déterminer la nature du triangle $ICO$ puis préciser $f(C)$.

**c)** Caractériser l'application $f$ ; en déduire la nature du triangle $IAA'$.

**2.** Soit $s$ la similitude directe telle que $s(O) = A$ et $s(C) = I$. Montrer que $s(I) = A'$ puis déterminer l'angle et le rapport de $s$.

**3.** Soit $\Omega$ le centre de $s$.

**a)** Démontrer que les points $\Omega$, $I$, $C$ et $A$ sont cocycliques et qu'il en est de même des points $\Omega$, $A$, $O$ et $B'$.

**b)** En déduire la position du point $\Omega$ et sa construction.

**4. a)** Montrer que le quadrilatère $\Omega OIC$ est un losange.

**b)** Donner un programme de construction des images du losange $\Omega OIC$ par $s^2 = s \circ s$ et par $s^3 = s \circ s \circ s$ puis les construire.

**c)** Quelle est la particularité de l'application $s^6$ ?
""")

_add("bac-c-2002-sc-math-ex3", FN, r"""
**Problème (11 points)**

**I. Étude d'une fonction auxiliaire**

On considère la fonction numérique $f$ définie pour tout réel $x$ par : $f(x) = \dfrac{x}{1 + x + x^2}$. Soit $C$ la courbe représentative de $f$ dans un repère orthonormé $(O ; \vec{\imath}, \vec{\jmath})$ (unité $1$ cm).

**1.** Dresser le tableau de variation de $f$ et construire sa courbe $C$ dans le repère $(O ; \vec{\imath}, \vec{\jmath})$.

**2.** Discuter graphiquement, suivant les valeurs du paramètre $m$, le nombre et le signe des solutions, dans $\mathbb{R}$, de l'équation : $mx^2 + (m - 1)x + m = 0$.

**II. Étude des tangentes à une courbe**

Soit $g$ la fonction numérique définie par : $g(0) = 0$ et $g(x) = (x + 1)e^{-\frac{1}{x}}$ pour $x > 0$. Et soit $\Gamma$ sa courbe représentative dans un nouveau repère orthonormé $(O ; \vec{\imath}, \vec{\jmath})$, unité $3$ cm.

**1. a)** Démontrer que $\Gamma$ admet une tangente en chacun de ses points d'abscisse $x > 0$ ; préciser sa tangente à l'origine.

**b)** Dresser le tableau de variation de $g$.

**2.** Soit $T_a$ la tangente à $\Gamma$ au point d'abscisse $a$.

**a)** Démontrer que les tangentes $T_a$ et $T_{\frac{1}{a}}$ $(a > 0$ et $a \neq 1)$ coupent $(Ox)$ au point d'abscisse $f(a) = \dfrac{a}{1 + a + a^2}$.

**b)** Démontrer que toutes les tangentes à $\Gamma$ coupent le segment $[OB]$ où $B$ est le point de coordonnées $\left(\dfrac{1}{3} ; 0\right)$ (on pourra utiliser I-1).

**c)** Démontrer que de chaque point $A(m ; 0)$ du segment $[OB]$ privé de $O$ passent deux tangentes distinctes à $\Gamma$ (on pourra utiliser I-2).

**d)** Démontrer que $\Gamma$ admet un point d'inflexion puis donner une équation de la tangente $T$ à $\Gamma$ en ce point et préciser le point d'intersection de cette tangente $T$ avec l'axe des abscisses.

**3.** Soit $h$ la fonction numérique définie par : $h(t) = 1 - (1 + t)e^{-t}$, $t \geq 0$.

**a)** Démontrer que pour tout réel $t \geq 0$ on a : $0 \leq h'(t) \leq t$ ; en déduire que $0 \leq h(t) \leq \dfrac{t^2}{2}$.

**b)** Démontrer que : $\forall x > 0$, $0 \leq x - g(x) \leq \dfrac{1}{2x}$ ; donner une interprétation graphique de ce résultat.

**4.** Construire, dans le repère $(O ; \vec{\imath}, \vec{\jmath})$, les tangentes $T_0$, $T_1$, $T_2$, $T_{\frac{1}{2}}$ et la courbe $\Gamma$.

**III. Étude d'une suite**

Soit $f_n$ la fonction numérique définie sur $\mathbb{R}$ par : $f_n(x) = \dfrac{x^n}{1 + x + x^2}$ où $n$ est un entier naturel strictement positif, et soit $(U_n)_{n \in \mathbb{N}^*}$ la suite numérique définie par : $U_n = \displaystyle\int_0^1 f_n(x)\,dx$.

**1.** Démontrer que $(U_n)_{n \in \mathbb{N}^*}$ est décroissante et que $\forall n \in \mathbb{N}^*$ : $0 \leq U_n \leq \dfrac{1}{n + 1}$ ; en déduire $\displaystyle\lim_{n \to +\infty} U_n$.

**2.** On pose : $\varphi(x) = \dfrac{1 + 2x}{(1 + x + x^2)^2}$, $x \in [0 ; 1]$.

**a)** En utilisant une intégration par parties, démontrer que : $\forall n \in \mathbb{N}^*$, $U_n = \dfrac{1}{3(n + 1)} + \dfrac{1}{n + 1}\displaystyle\int_0^1 x^{n+1}\varphi(x)\,dx$.

**b)** Démontrer que : $\forall x \in [0 ; 1]$, $\dfrac{1}{3} \leq \varphi(x) \leq 1$.

**3.** Démontrer que : $\forall n \geq 1$, $\dfrac{n + 3}{3(n + 1)(n + 2)} \leq U_n \leq \dfrac{n + 5}{3(n + 1)(n + 2)}$ ; en déduire $\displaystyle\lim_{n \to +\infty} nU_n$.
""", chapitres=[IN, "Suites numériques"],
     note=("Page 2 du sujet rognée sur le bord gauche dans le recueil : le numéro « 2. » de la question I-2 et le début de "
           "« de l'équation » manquent ; le sujet lui-même y renvoie (« On pourra utiliser I-2 »)."))


# ════════════════════ 2003 — session normale ════════════════════
_add("bac-c-2003-sn-math-ex1", FN, r"""
**Exercice 1 (4 points)**

On considère la fonction $f$ définie sur l'intervalle $]1, +\infty[$ par : $f(x) = \dfrac{1}{\ln x}$ et soit $g_n$ la fonction définie, pour tout entier naturel $n \geq 2$, par : $g_n(x) = \displaystyle\int_x^{nx} f(t)\,dt$, $x > 1$, et soit $(C_n)$ la courbe représentative de $g_n$ dans un repère orthonormé $(O ; \vec{\imath}, \vec{\jmath})$.

**1.** Dresser le tableau de variations de $f$.

**2. a)** Démontrer que : $\forall t > 1$, $0 < \ln t < t - 1$ ; en déduire que $g_2(x) \geq \ln\dfrac{2x - 1}{x - 1}$.

**b)** Démontrer que : $\forall n \geq 2$, $g_n(x) \geq g_2(x)$ ; en déduire que $\displaystyle\lim_{x \to 1^+} g_n(x) = +\infty$.

**3. a)** Démontrer que pour tout $x > 1$ on a : $\dfrac{(n - 1)x}{\ln(nx)} \leq g_n(x) \leq \dfrac{(n - 1)x}{\ln(x)}$.

**b)** Calculer les limites suivantes : $\displaystyle\lim_{x \to +\infty} g_n(x)$ et $\displaystyle\lim_{x \to +\infty} \dfrac{g_n(x)}{x}$.

**4. a)** Montrer que pour tout $x > 1$ on a : $g_n'(x) = \dfrac{n\ln(x) - \ln(nx)}{\ln(x)\ln(nx)}$ et dresser le tableau de variations de la fonction $g_n$.

**b)** Construire l'allure de la courbe représentative $(C_2)$ de $g_2$ ; on donnera un encadrement de l'ordonnée du point $\Omega_2$ en lequel la tangente à $(C_2)$ est parallèle à l'axe des abscisses.
""", chapitres=[IN])

_add("bac-c-2003-sn-math-ex2", IN, r"""
**Exercice 2 (5 points)**

On définit la suite numérique $(U_n)$ pour tout $n \in \mathbb{N}^*$ par : $U_n = \displaystyle\int_0^1 \dfrac{e^{-nx}}{1 + e^x}\,dx$ et on pose $S_n = \displaystyle\sum_{p=1}^{n} U_p$. Le but de cet exercice est le calcul des limites suivantes : $\displaystyle\lim_{n \to +\infty} U_n$, $\displaystyle\lim_{n \to +\infty} nU_n$ et $\displaystyle\lim_{n \to +\infty} S_n$.

**1.** Pour tout $n \in \mathbb{N}^*$ on pose $W_n = \displaystyle\sum_{p=1}^{n} \dfrac{1}{p}$.

**a)** Démontrer que : $\forall p \in \mathbb{N}^*$, $\dfrac{1}{p + 1} \leq \ln(p + 1) - \ln(p) \leq \dfrac{1}{p}$ $\quad (1)$ (on pourra utiliser le fait que la fonction $x \mapsto \dfrac{1}{x}$ est décroissante sur l'intervalle $[p ; p + 1]$).

**b)** En utilisant la relation $(1)$, démontrer que : $\forall n \in \mathbb{N}^*$, $\ln(n + 1) \leq W_n \leq 1 + \ln(n + 1)$ $\quad (2)$ ; en déduire $\displaystyle\lim_{n \to +\infty} W_n$.

**2.** Soit $(V_n)$ la suite définie pour tout entier $n \in \mathbb{N}^*$ par : $V_n = \dfrac{1 - e^{-n}}{n}$ et on pose $T_n = \displaystyle\sum_{p=1}^{n} V_p$.

**a)** Prouver que $\forall x \in [0 ; 1]$ : $\dfrac{e^{-x}}{2} \leq \dfrac{1}{1 + e^x} \leq \dfrac{1}{2}$ $\quad (3)$.

**b)** Prouver que : $V_n = \displaystyle\int_0^1 e^{-nx}\,dx$ ; en déduire que : $\dfrac{1}{2}V_{n+1} \leq U_n \leq \dfrac{1}{2}V_n$.

**c)** Déduire de ce qui précède $\displaystyle\lim_{n \to +\infty} U_n$ et $\displaystyle\lim_{n \to +\infty} nU_n$.

**3. a)** En remarquant que : $\forall p > 0$, $\dfrac{e^{-p}}{p} \leq e^{-p}$, montrer que : $0 \leq \displaystyle\sum_{p=1}^{n} \dfrac{e^{-p}}{p} \leq \dfrac{1}{e - 1}$.

**b)** En utilisant $(2)$, montrer que : $\displaystyle\lim_{n \to +\infty} T_n = +\infty$ puis calculer $\displaystyle\lim_{n \to +\infty} \dfrac{T_n}{\ln(n)}$.

**c)** Que peut-on en déduire pour $\displaystyle\lim_{n \to +\infty} S_n$ ?
""", chapitres=["Suites numériques"])

_add("bac-c-2003-sn-math-ex3", CPLX, r"""
**Problème (11 points)**

On considère un triangle $ABC$ de sens direct et on construit à l'extérieur de ce triangle trois triangles $ACQ$, $BAR$ et $CBP$ rectangles et isocèles respectivement en $A$, $B$ et $C$. Soient $P'$, $Q'$ et $R'$ les milieux respectifs des segments $[BP]$, $[CQ]$ et $[AR]$. L'objectif de ce problème est l'étude de quelques propriétés de la configuration précédente.

**Partie A**

L'objectif de cette partie est de montrer que les triangles $ABC$, $PQR$ et $P'Q'R'$ ont le même centre de gravité. On considère le plan complexe muni du repère orthonormé $(O ; \vec{u}, \vec{v})$ et soient $a$, $b$, $c$, $p$, $q$, $r$, $p'$, $q'$ et $r'$ les affixes respectives des points $A$, $B$, $C$, $P$, $Q$, $R$, $P'$, $Q'$ et $R'$.

**1.** Faire une construction illustrant les données précédentes.

**2. a)** Montrer que $p' = \dfrac{b - ic}{1 - i}$ puis écrire $q'$ en fonction de $a$ et $c$ ; $r'$ en fonction de $a$ et $b$.

**b)** Calculer $p' + q' + r'$ en fonction de $a$, $b$ et $c$ puis en déduire que les triangles $ABC$ et $P'Q'R'$ ont le même centre de gravité $G$ d'affixe $g$.

**3.** Exprimer chacun des complexes $p$, $q$ et $r$ en fonction de $a$, $b$ et $c$ puis montrer que les triangles $ABC$ et $PQR$ ont le même centre de gravité $G$.

**Partie B**

L'objectif de cette partie est de construire le triangle $ABC$ à partir du triangle $P'Q'R'$.

**1.** À l'aide de la configuration de la partie A :

**a)** Déterminer le rapport et l'angle de la similitude directe $s_1$ de centre $C$ transformant $Q$ en $A$ et déterminer $s_1(B)$.

**b)** Déterminer le rapport et l'angle de la similitude $s_2$ de centre $A$ transformant $Q'$ en $Q$ puis déterminer $s_2(R')$.

**2. a)** Quelle est la nature de la transformation $\sigma = s_1 \circ s_2$ ?

**b)** En utilisant la transformation $\sigma$, démontrer que : $P'A = R'Q'$ et $(\overrightarrow{R'Q'}, \overrightarrow{P'A}) = \dfrac{\pi}{2}\ [2\pi]$.

**c)** Vérifier le résultat précédent en utilisant les affixes des points appropriés (voir partie A).

**d)** Quelles sont les relations semblables que l'on peut en déduire ?

**3.** Étant donné un triangle $P'Q'R'$ direct dont les angles sont aigus :

**a)** Prouver l'unicité du point $A$ et le construire géométriquement.

**b)** Construire les points $B$ et $C$ à partir des points $A$, $P'$, $Q'$ et $R'$ en justifiant les étapes de la construction.

**c)** En déduire l'existence et l'unicité du triangle $ABC$ solution du problème à partir du triangle $P'Q'R'$ donné.

**Partie C**

L'objectif de cette partie est l'étude du cas particulier où le triangle $ABC$ est équilatéral.

**1.** Construire les triangles $ABC$, $PQR$ et $P'Q'R'$ dans ce cas particulier.

**2.** Dans cette question, on se propose de démontrer que les triangles $PQR$ et $P'Q'R'$ sont équilatéraux. Pour cela on considère la rotation $r\left(G, \dfrac{2\pi}{3}\right)$ où $G$ est le centre de gravité du triangle $ABC$.

**a)** Déterminer $r(B)$ et $r(C)$ puis démontrer que $r(P') = Q'$ et $r(Q') = R'$.

**b)** Justifier alors le fait que $r(P) = Q$ et $r(Q) = R$.

**c)** Conclure.

**3.** Soit $a$ la longueur du côté du triangle $ABC$. On considère les similitudes directes $\sigma_1$ et $\sigma_2$ de centre $G$ telles que : $\sigma_1$ transforme $(B, C, A)$ en $(P', Q', R')$ et $\sigma_2$ transforme $(B, C, A)$ en $(P, Q, R)$. Dans cette question, on se propose de caractériser les similitudes $\sigma_1$ et $\sigma_2$ puis de comparer les aires des triangles $ABC$, $PQR$ et $P'Q'R'$.

**a)** Calculer $GP'$ en fonction de $a$ et déterminer le rapport $k_1$ et l'angle $\theta_1$ de la similitude directe $\sigma_1$.

**b)** Calculer $GP$ en fonction de $a$ et déterminer le rapport $k_2$ de la similitude directe $\sigma_2$ et donner la valeur exacte de $\cos\theta_2$ où $\theta_2$ est l'angle de $\sigma_2$.

**c)** Écrire les aires des triangles $PQR$ et $P'Q'R'$ en fonction de celle du triangle $ABC$.

**4.** On pose $f = \sigma_1 \circ r$ ; préciser la nature et les éléments caractéristiques de $f$ et déterminer les images des points $A$, $B$ et $C$ par $f$. Que peut-on remarquer ?
""", chapitres=[SIM])


# ════════════════════ 2003 — session complémentaire ════════════════════
_add("bac-c-2003-sc-math-ex1", CON, r"""
**Exercice 1 (5 points)**

Dans l'ensemble des nombres complexes $\mathbb{C}$, on considère l'équation $(E)$ d'inconnue $z$ telle que : $z^2 - (4\cos t)z + 4 + 5\sin^2 t = 0$ où $t \in [0 ; \pi[$ est un paramètre réel.

**1.** Résoudre, dans $\mathbb{C}$, l'équation $(E)$ ; on notera $z_1$ et $z_2$ les solutions de $(E)$ avec $\operatorname{Im}(z_1) > 0$.

**2.** Le plan complexe étant muni d'un repère orthonormé $(O ; \vec{u}, \vec{v})$, soient $M_1$ et $M_2$ les deux points d'affixes respectives $z_1$ et $z_2$.

**a)** Démontrer que lorsque le paramètre $t$ décrit $[0 ; \pi[$, les points $M_1$ et $M_2$ décrivent une ellipse $\Gamma$ dont on donnera une équation cartésienne.

**b)** Donner les éléments caractéristiques de la courbe $\Gamma$ puis la construire dans le repère $(O ; \vec{u}, \vec{v})$.

**c)** Placer sur le graphique les points $M_1$ et $M_2$ pour $t = \dfrac{\pi}{6}$.

**3.** Soit $f$ l'application du plan dans lui-même qui à tout point $M(x ; y)$ d'affixe $z$ associe le point $M'(x' ; y')$ d'affixe $z'$ tel que $z' = \dfrac{5z + \bar{z}}{4}$.

**a)** Écrire $x'$ et $y'$ en fonction de $x$ et $y$.

**b)** On pose $f(\Gamma) = \Gamma'$ ; donner une équation cartésienne de la courbe $\Gamma'$, vérifier que $\Gamma'$ est un cercle dont on donnera le centre et le rayon puis le construire dans le repère précédent.

**c)** En déduire une méthode géométrique qui permet de construire l'ellipse $\Gamma$ point par point à partir de $\Gamma'$.
""", chapitres=[CPLX])

_add("bac-c-2003-sc-math-ex2", SIM, r"""
**Exercice 2 (5 points)**

Dans le plan orienté, on considère trois cercles $\Gamma_1$, $\Gamma_2$ et $\Gamma_3$ de même rayon et de centres respectifs $M$, $N$ et $P$. Ces trois cercles sont concourants en un point $K$ et se coupent deux à deux en $A$, $B$ et $C$ tels que :

- $\Gamma_1$ et $\Gamma_2$ se coupent en $A$ et $K$ ;
- $\Gamma_2$ et $\Gamma_3$ se coupent en $B$ et $K$ ;
- $\Gamma_3$ et $\Gamma_1$ se coupent en $C$ et $K$.

**1.** Faire une construction illustrant les données précédentes.

**2.** On pose $r_1 = s_{(KB)} \circ s_{(KA)}$, $r_2 = s_{(KP)} \circ s_{(KC)}$ et $f = s_{(KB)} \circ s_{(KA)} \circ s_{(KC)}$.

**a)** Déterminer la nature de chacune des transformations $r_1$ et $r_2$.

**b)** Déterminer $r_1(M)$ et $r_2(M)$ ; que peut-on en déduire ?

**c)** En déduire que $f$ est une réflexion dont on donnera l'axe.

**3. a)** Montrer que $(\overrightarrow{KA}, \overrightarrow{KB}) = (\overrightarrow{KC}, \overrightarrow{KP})\ [\pi]$ et écrire (sans le démontrer) deux relations semblables.

**b)** Vérifier que $(\overrightarrow{KA}, \overrightarrow{BC}) = \dfrac{\pi}{2}\ [\pi]$.

**c)** En déduire que $K$ est l'orthocentre du triangle $ABC$.

**4.** Soient $\Gamma_4$ et $\Gamma_5$ les deux cercles circonscrits respectivement aux triangles $ABC$ et $MNP$. Montrer que les cinq cercles $\Gamma_1$, $\Gamma_2$, $\Gamma_3$, $\Gamma_4$ et $\Gamma_5$ sont de même rayon.
""")

_add("bac-c-2003-sc-math-ex3", FN, r"""
**Problème (10 points)**

On considère la fonction numérique $f_n$ définie sur $\mathbb{R}$ par : $f_n(x) = \big(2 + \sin(nx)\big)e^{1+nx}$ où $n \in \mathbb{N}^*$ et soit $(C_n)$ sa courbe représentative dans un repère orthonormé $(O ; \vec{\imath}, \vec{\jmath})$.

**Partie A : étude et représentation graphique de la fonction $f_1$**

On considère la fonction numérique $f$ définie sur $\mathbb{R}$ par : $f(x) = f_1(x) = (2 + \sin x)e^{1+x}$.

**1. a)** Démontrer que : $\forall x \in \mathbb{R}$, $\cos x + \sin x = \sqrt{2}\cos\left(x - \dfrac{\pi}{4}\right)$.

**b)** En déduire que : $\forall x \in \mathbb{R}$, $f'(x) = \left(2 + \sqrt{2}\cos\left(x - \dfrac{\pi}{4}\right)\right)e^{1+x}$ et que $f$ est strictement croissante.

**2. a)** Démontrer l'inégalité suivante : $\forall x \in \mathbb{R}$, $e^{1+x} \leq f(x) \leq 3e^{1+x}$ $\quad [1]$.

**b)** À l'aide de $[1]$, calculer $\displaystyle\lim_{x \to -\infty} f(x)$, $\displaystyle\lim_{x \to +\infty} f(x)$ et $\displaystyle\lim_{x \to +\infty} \dfrac{f(x)}{x}$ et interpréter géométriquement.

**3.** Dresser le tableau des variations de $f$ et montrer que $f$ réalise une bijection de $\mathbb{R}$ sur un intervalle que l'on déterminera.

**4.** Montrer que : $\forall x \in \mathbb{R}$, $f''(x) = 2(1 + \cos x)e^{1+x}$.

**5. a)** Montrer que la courbe $(C_1)$ est située entre deux courbes $\Gamma_1$ et $\Gamma_2$ représentatives de deux fonctions que l'on déterminera ($\Gamma_1$ au-dessus de $\Gamma_2$).

**b)** Déterminer les points de contact de $(C_1)$ avec $\Gamma_1$ et $\Gamma_2$. Montrer que $(C_1)$ est tangente à $\Gamma_1$ et $\Gamma_2$ en leurs points de contact (on dit que deux courbes sont tangentes en un point si elles ont la même tangente en ce point).

**6.** Construire, dans le même repère $(O ; \vec{\imath}, \vec{\jmath})$, les courbes $(C_1)$, $\Gamma_1$ et $\Gamma_2$ pour $x \in [-\pi ; \pi]$.

**7.** Calculer l'aire du domaine limité par la courbe $(C_1)$, l'axe des abscisses et les droites d'équations respectives $x = 0$ et $x = 1$.

**Partie B : calcul d'une intégrale**

On pose : $A_n = \displaystyle\int_0^1 f_n(x)\,dx$.

**1.** Démontrer que : $A_n = \dfrac{2}{n}e^{1+n} - \dfrac{2}{n}e + \displaystyle\int_0^1 \sin(nx)e^{1+nx}\,dx$.

**2.** On pose : $I_n = \displaystyle\int_0^1 \sin(nx)e^{1+nx}\,dx$ et $J_n = \displaystyle\int_0^1 \cos(nx)e^{1+nx}\,dx$.

**a)** En utilisant l'intégration par parties, montrer que : $I_n = \dfrac{\sin n}{n}e^{1+n} - J_n$ et $J_n = \dfrac{\cos n}{n}e^{1+n} - \dfrac{e}{n} + I_n$.

**b)** En déduire $I_n$ et $J_n$ en fonction de $n$.

**3. a)** Donner l'expression de $A_n$ en fonction de $n$.

**b)** Calculer $A_1$ et comparer ce résultat avec celui de la question A.7).
""", chapitres=[IN])


# ════════════════════ 2004 — session normale ════════════════════
_add("bac-c-2004-sn-math-ex1", SIM, r"""
**Exercice 1 (5 points)**

Dans le plan orienté, on considère un carré direct $ABCD$ de centre $O$ et de côté $a$. Soient $I$, $J$, $K$ et $L$ les milieux respectifs des segments $[AB]$, $[BC]$, $[CD]$ et $[DA]$ et soit $H$ l'intersection des droites $(AJ)$ et $(DI)$.

*L'objectif de cet exercice est l'étude de quelques propriétés de la configuration précédente.*

**1.** Faire une figure illustrant les données précédentes que l'on complétera au fur et à mesure (on pourra prendre $AB = a = 8$ cm et la droite $(AB)$ horizontale).

**2. Étude d'une rotation $r_1$.**

**a)** Montrer qu'il existe une unique rotation $r_1$ qui transforme $A$ en $I$ et $J$ en $D$.

**b)** Soit $R$ le quart de tour vectoriel direct ; montrer que $R(\overrightarrow{AJ}) = \overrightarrow{ID}$ ; en déduire l'angle de la rotation $r_1$.

**c)** On se propose, dans cette question, de déterminer le centre $\Omega$ de la rotation $r_1$ par trois méthodes :

**i)** Méthode 1 : montrer que les points $\Omega$, $A$, $H$ et $I$ d'une part et $\Omega$, $J$, $H$ et $D$ d'autre part sont cocycliques ; en déduire une construction de $\Omega$.

**ii)** Méthode 2 : déterminer $r_1(L)$ puis $r_1 \circ r_1(L)$ et montrer que $\Omega$ appartient à $(IL)$ en précisant sa position sur $(IL)$.

**iii)** Méthode 3 : déterminer une droite $(\Delta)$ telle que $r_1 = S_{(AC)} \circ S_{(\Delta)}$ (où $S$ est la réflexion par rapport à l'axe associé) puis déterminer deux réels $\alpha$ et $\gamma$ tels que $\Omega$ soit le barycentre du système $\{(A, \alpha) ; (C, \gamma)\}$.

**3. Caractérisation de quelques transformations et étude de leurs actions sur le rectangle $ABJL$.**

**a)** Déterminer $r_1(B)$. Déduire des questions précédentes l'image du rectangle $ABJL$ par $r_1$.

**b)** Soit $g$ l'antidéplacement qui transforme $K$ en $J$ et laisse $C$ invariant. Reconnaître $g$ et préciser l'image du rectangle $ABJL$ par $g$.

**c)** Soit $r_2$ la transformation définie par : $r_2 = S_{(JL)} \circ S_{(AC)}$. Déterminer la nature de $r_2$, donner ses éléments caractéristiques et préciser l'image du rectangle $ABJL$ par $r_2$.
""")

_add("bac-c-2004-sn-math-ex2", SIM, r"""
**Exercice 2 (5 points)**

On considère un triangle direct $ABC$ rectangle en $A$ avec $AB = 2AC$ et soient $H$ le milieu du segment $[AB]$ et $E$ le symétrique de $H$ par rapport à $A$. Les points $J$ et $K$ sont les projetés orthogonaux respectifs des points $A$ et $E$ sur $(BC)$ et $I$ le projeté orthogonal du point $A$ sur $(EK)$.

*L'objectif de cet exercice est l'étude de la configuration précédente.*

**1.** Faire une figure illustrant les données précédentes que l'on complétera au fur et à mesure.

**2.** On considère la rotation $r$ de centre $A$ et d'angle $-\dfrac{\pi}{2}$.

**a)** Déterminer $r(E)$ ; en déduire l'image de la droite $(EK)$ par $r$.

**b)** Montrer que $r(I) = J$.

**c)** Déterminer $r(C)$ ; en déduire l'image de la droite $(BC)$ par $r$ puis la construire.

**d)** On pose $r(K) = L$ ; déterminer le point $L$ puis le construire et montrer que $\overrightarrow{BL} = \dfrac{1}{3}\overrightarrow{BK}$.

**3.** Soit $h$ l'homothétie de centre $B$ qui transforme $A$ en $E$. Déterminer le rapport de $h$ et montrer que $h(J) = K$.

**4.** On pose $s = h \circ r$ et on se propose de caractériser $s$.

**a)** Montrer que $s$ est une similitude directe. Donner son rapport et son angle.

**b)** Soit $\Omega$ le centre de $s$ ; déterminer $s(I)$ et $s(A)$ ; montrer que $\Omega$ appartient aux deux cercles de diamètres respectifs $[AE]$ et $[IK]$ ; construire $\Omega$.

**5.** Soit $(P)$ une parabole de directrice $(BC)$ et qui passe par les deux points $A$ et $I$.

**a)** Démontrer qu'il existe deux paraboles $(P_1)$ et $(P_2)$ vérifiant la condition précédente ; on note $F_1$ et $F_2$ leurs foyers respectifs, où $F_1$ est le foyer le plus proche de la directrice $(BC)$. Construire les foyers $F_1$ et $F_2$ en justifiant cette construction.

**b)** Construire, en le justifiant, l'axe focal et le sommet de chacune des paraboles $(P_1)$ et $(P_2)$ puis représenter $(P_1)$ et $(P_2)$ sur la figure.

**c)** Déterminer le foyer, le sommet et la directrice de la parabole $(P_1')$ image de $(P_1)$ par la similitude $s$ puis construire $(P_1')$.
""", chapitres=[CON])

_add("bac-c-2004-sn-math-ex3", FN, r"""
**Problème (10 points)**

**Partie A**

Soit $f_n$ la fonction numérique définie par : $f_n(x) = x^n(1 + \ln x)$ si $x > 0$ et $f_n(0) = 0$, où $n$ est un entier naturel tel que $n \geq 1$ et $x$ est une variable réelle. Soit $(C_n)$ la courbe représentative de $f_n$ dans un repère orthogonal $(O ; \vec{u}, \vec{v})$.

**1.** Étudier la continuité et la dérivabilité de $f_n$ au point $x_0 = 0$ ; interpréter géométriquement (distinguer le cas particulier où $n = 1$).

**2.** Étudier les variations de $f_n$ et dresser son tableau de variations.

**3.** Montrer, par le calcul, que toutes les courbes $(C_n)$ passent par trois points communs que l'on déterminera.

**4.** Étudier la position relative de $(C_n)$ et $(C_{n+1})$ (faire un tableau).

**5.** Les courbes $(E)$, $(F)$ et $(G)$ données dans le sujet (figure non reproduite ici) représentent les fonctions $f_1$, $f_2$ et $f_3$. Associer à chaque courbe sa fonction puis justifier votre réponse (on ne demande pas de reproduire cette figure).

**Partie B**

Le plan est rapporté à un repère orthonormé $(O ; \vec{\imath}, \vec{\jmath})$. Soit le point $M_n(x_n ; y_n)$ de la courbe $(C_n)$ d'abscisse $x_n = e^{-\left(1 + \frac{1}{n}\right)}$, où $n$ est un entier naturel non nul.

**1.** Calculer $y_n$ en fonction de $n$ et montrer que tous les points $M_n(x_n ; y_n)$ appartiennent à une branche de courbe d'une fonction numérique $\varphi$ que l'on déterminera.

**2.** Montrer que la suite $(x_n)$ est croissante et majorée.

**3.** Calculer $\displaystyle\lim_{n \to +\infty} x_n$ et $\displaystyle\lim_{n \to +\infty} y_n$ ; en déduire que, quand $n$ tend vers $+\infty$, le point $M_n$ tend vers une position donnée que l'on déterminera.

**4.** Soit $U_n$ l'aire du domaine plan délimité par la courbe $(C_n)$, l'axe des abscisses et les deux droites d'équations $x = e^{-1}$ et $x = 1$.

**a)** En utilisant une intégration par parties, écrire $U_n$ en fonction de $n$ puis calculer $\displaystyle\lim_{n \to +\infty} U_n$ et interpréter graphiquement.

**b)** Montrer que la suite $(U_n)$ est décroissante et positive ; donner une interprétation graphique.

**Partie C**

On considère la fonction $g$ définie sur $]0 ; +\infty[$ par : $g(x) = (1 + \ln x)\,e^{\frac{-\ln x}{1 + \ln x}}$ pour $x \in \left]0, \dfrac{1}{e}\right[ \cup \left]\dfrac{1}{e}, +\infty\right[$ et $g\left(\dfrac{1}{e}\right) = 0$.

**1.** Calculer $\displaystyle\lim_{x \to \frac{1}{e}^-} g(x)$ et $\displaystyle\lim_{x \to \frac{1}{e}^+} g(x)$ puis étudier la continuité et la dérivabilité de $g$ au point $x_0 = \dfrac{1}{e}$ ; donner une interprétation géométrique.

**2.** Calculer $\displaystyle\lim_{x \to +\infty} g(x)$, $\displaystyle\lim_{x \to +\infty} \dfrac{g(x)}{x}$ et $\displaystyle\lim_{x \to 0^+} g(x)$ puis interpréter géométriquement.

**3.** Calculer $g'(x)$ puis étudier son signe.

**4.** Dresser le tableau de variations de $g$ et construire sa courbe $\Gamma$ dans un nouveau repère.

**5. a)** Montrer que pour tout entier naturel $n \geq 1$, les courbes $\Gamma$ et $(C_n)$ ont trois points d'intersection dont deux sont indépendants de $n$, que l'on déterminera, et donner les coordonnées du troisième point en fonction de $n$.

**b)** Reconnaître le troisième point cité en 5.a). Déterminer ses coordonnées et le placer sur $\Gamma$ dans les deux cas : $n = 1$ et $n = 2$.
""", chapitres=[IN, "Suites numériques"],
     note=("Figure de A.5 (non reproduite) : les trois courbes $(E)$ (trait plein), $(F)$ et $(G)$ (pointillés) passent par $O$, par le point $\\left(\\frac{1}{e} ; 0\\right)$ et par le point $(1 ; 1)$. "
           "Entre $\\frac{1}{e}$ et $1$, $(E)$ est au-dessus de $(F)$, elle-même au-dessus de $(G)$ ; après $x = 1$ l'ordre s'inverse. "
           "Entre $0$ et $\\frac{1}{e}$, seule $(E)$ descend nettement sous l'axe des abscisses. "
           "Page 3 du sujet rognée sur le bord gauche dans le recueil : les numéros des questions des parties B et C sont "
           "remis dans l'ordre (le sujet lui-même renvoie à « 5.a) ») ; le texte des questions est entier. En C.1), les deux "
           "limites sont lues à gauche et à droite de $\\frac{1}{e}$ (signes en indice très petits)."))


# ════════════════════ 2004 — session complémentaire ════════════════════
_add("bac-c-2004-sc-math-ex1", "Géométrie dans l'espace", r"""
**Exercice 1 (4 points)**

Dans l'espace muni d'un repère orthogonal $(O ; \overrightarrow{OI}, \overrightarrow{OJ}, \overrightarrow{OK})$, on donne les points $A(2 ; -3 ; 1)$, $B(3 ; -5 ; 0)$, $C(2 ; 5 ; -4)$, $D(3 ; 2 ; 3)$. (Une figure du tétraèdre accompagne le sujet ; elle n'est pas reproduite ici.)

**1. a)** Calculer les coordonnées des vecteurs $\overrightarrow{AD}$, $\overrightarrow{DB}$, $\overrightarrow{CD}$.

**b)** Montrer que la droite $(CD)$ est orthogonale au plan $(ABD)$.

**2.** Soit $H$ le projeté orthogonal du point $C$ sur la droite $(AB)$.

**a)** Montrer que la droite $(AB)$ est orthogonale au plan $(CDH)$.

**b)** Déterminer une équation cartésienne du plan $(CDH)$ et une représentation paramétrique de la droite $(AB)$.

**c)** En déduire les coordonnées du point $H$.

**3. a)** Calculer les longueurs $AB$, $CD$ et $DH$. En déduire le volume $V$ du tétraèdre $ABCD$ (on rappelle que $V = \dfrac{1}{3}B_1 \times h_1$, où $B_1$ est la base du tétraèdre et $h_1$ la hauteur correspondante).

**b)** Calculer la distance du point $D$ au plan $(ABC)$.
""")

_add("bac-c-2004-sc-math-ex2", SIM, r"""
**Exercice 2 (5 points)**

Dans le plan orienté, on considère un triangle équilatéral $ABC$ de côté $a$ (où $a$ est un réel strictement positif) et tel que $(\overrightarrow{AB}, \overrightarrow{AC}) = \dfrac{\pi}{3}\ [2\pi]$. Soit $D$ le barycentre du système $\{(A, -1) ; (B, -2) ; (C, 2)\}$.

**1. a)** Construire $D$ (prendre $a = 3$ cm et compléter cette figure au fur et à mesure).

**b)** Montrer que les droites $(BC)$ et $(AD)$ sont parallèles.

**c)** Montrer que le triangle $ABD$ est rectangle en $B$.

**2.** Pour tout point $M$ du plan, on pose $f(M) = -MA^2 - 2MB^2 + 2MC^2$. On désigne par $(F)$ l'ensemble des points $M$ du plan tels que $f(M) = 0$.

**a)** Vérifier que le point $A$ appartient à $(F)$.

**b)** Exprimer $f(M)$ en fonction des distances $MD$ et $a$.

**c)** Déterminer et construire l'ensemble $(F)$.

**3.** Pour tout point $M$ du plan, on pose $g(M) = 2\overrightarrow{MA} \cdot \overrightarrow{DB} + a^2$.

**a)** Déterminer et construire l'ensemble $(G)$ des points $M$ du plan tels que $g(M) = a^2$.

**b)** Soit $E$ le point d'intersection autre que $A$ des ensembles $(F)$ et $(G)$ ; donner, en le justifiant, la nature du triangle $ADE$.

**c)** Donner, en le justifiant, la nature du triangle $ACE$.

**4.** Soit $s$ la similitude de centre $A$ qui transforme $B$ en $D$.

**a)** Donner l'angle et le rapport de la similitude $s$.

**b)** Déterminer, en le justifiant, l'image du triangle $ABC$ par $s$.

**c)** Soit $s^{-1}$ la similitude réciproque de la similitude $s$ ; déterminer et construire les images par $s^{-1}$ des ensembles $(F)$ et $(G)$.
""")

_add("bac-c-2004-sc-math-ex3", FN, r"""
**Problème (11 points)**

Le plan est rapporté au repère orthonormal $(O ; \vec{\imath}, \vec{\jmath})$, unité $2$ cm.

**Partie I**

**1.** Soit $f$ la fonction numérique définie sur $\mathbb{R}$ par : $f(x) = x - e^{x-1}$. Soit $(C)$ la courbe représentative de $f$ dans le repère $(O ; \vec{\imath}, \vec{\jmath})$.

**a)** Établir le tableau de variation de $f$.

**b)** Montrer que la droite $(\Delta)$ d'équation $y = x$ est asymptote à la courbe $(C)$ et préciser la position de $(C)$ et $(\Delta)$.

**c)** Tracer la droite $(\Delta)$ et la courbe $(C)$ dans le repère $(O ; \vec{\imath}, \vec{\jmath})$.

**2. a)** Déterminer les positions relatives de $(C)$ et de la droite $(\Delta_1)$ d'équation $y = x - 3$.

**b)** Calculer l'aire $\mathcal{A}$ de la partie $P$ du plan délimitée par la courbe $(C)$ et les droites $(\Delta_0)$ : $x = 1$ et $(\Delta_1)$ : $y = x - 3$.

**Partie II**

Dans cette partie, on associe à tout point $M(x, y)$ son affixe $z = x + iy$. Soit $s$ l'application du plan dans lui-même qui à tout point $M(z)$ associe le point $M'(z')$ tel que : $z' = -\dfrac{1}{2}(1 + i)z + 2$.

**1.** Déterminer la nature de $s$ et donner ses éléments caractéristiques.

**2.** Calculer les coordonnées $x$ et $y$ du point $M$ en fonction de $x'$ et $y'$, celles du point $M'$.

**3.** Déterminer les équations des transformées par $s$ des droites $(\Delta_0)$ : $x = 1$ et $(\Delta_1)$ : $y = x - 3$.

**4.** Soit $g$ la fonction numérique définie sur $]-\infty, 2[$ par $g(x) = 1 - x - \ln(4 - 2x)$ et soit $(\Gamma)$ sa courbe représentative dans le repère $(O ; \vec{\imath}, \vec{\jmath})$.

**a)** Si $M$ est un point de $(C)$ et $M' = s(M)$, montrer alors que l'abscisse $x'$ de $M'$ est strictement inférieure à $2$ et que $M'$ est un point de la courbe $(\Gamma)$.

**b)** Si $M'$ est sur $(\Gamma)$, montrer alors qu'il existe un point $M$ de $(C)$ tel que $M' = s(M)$.

**c)** Déduire de ce qui précède que $(\Gamma)$ est l'image de $(C)$ par $s$.

**Partie III**

**1.** Dresser le tableau de variation de la fonction $g$, en précisant ses limites en $-\infty$ et en $2^-$.

**2.** Soit $h$ la fonction numérique définie sur $]-\infty, 2[$ par : $h(x) = f(x) - g(x) = 2x - 1 - e^{x-1} + \ln(4 - 2x)$. Calculer $h'(x)$ et $h''(x)$, où $h'$ et $h''$ sont [fin de la phrase illisible sur le scan].

**3. a)** Déterminer le sens de variation de $h'$ sur $]-\infty, 2[$ puis calculer $h'(1)$.

**b)** Dresser le tableau de variation de $h$ sur $]-\infty, 2[$ et calculer $\displaystyle\lim_{x \to -\infty} h(x)$ et $\displaystyle\lim_{x \to 2^-} h(x)$.

**c)** En déduire que l'équation $h(x) = 0$ admet exactement deux solutions $\alpha$ et $\beta$ sur $]-\infty, 2[$ avec $\alpha < \beta$ et $-0{,}1 < \alpha < 0$ et $1{,}6 < \beta < 1{,}7$.

**d)** Préciser les positions relatives des courbes $(C)$ et $(\Gamma)$.

**4.** Tracer $(\Gamma)$ dans le repère $(O ; \vec{\imath}, \vec{\jmath})$.

**5.** Soit $P'$ la partie du plan délimitée par la courbe $(\Gamma)$ et les droites d'équations respectives $y = -x + 1$ et $x = \dfrac{1}{2}$. On admet que la partie $P$ est transformée en $P'$ par $s$ ; calculer l'aire $\mathcal{A}'$ de la partie $P'$.
""", chapitres=[SIM],
     note="En III.2), la fin de la phrase est barrée et illisible sur le scan : elle est marquée telle quelle, rien n'est deviné.")


# ════════════════════ 2005 — session normale ════════════════════
_add("bac-c-2005-sn-math-ex1", CPLX, r"""
**Exercice 1 (4 points)**

Le plan complexe est muni d'un repère orthonormé $(O ; \vec{u}, \vec{v})$.

**1.** On pose : $P(z) = z^3 - (5 + 7i)z^2 + (-6 + 26i)z + 24 - 24i$ où $z$ est un nombre complexe.

**a)** Montrer que l'équation $P(z) = 0$ admet une solution imaginaire pure.

**b)** Résoudre, dans l'ensemble des nombres complexes, l'équation $P(z) = 0$.

**2.** Soient les points $A$, $B$ et $C$ images des solutions de l'équation $P(z) = 0$ avec $|z_A| < |z_B| < |z_C|$.

**a)** Placer les points $A$, $B$ et $C$. Montrer que les points $O$, $A$, $B$ et $C$ sont cocycliques.

**b)** Calculer l'affixe du point $G$ barycentre du système $\{(O ; 5), (A ; -3), (C ; 4)\}$. Vérifier que $G$ est le milieu de $[AB]$.

**c)** Déterminer et représenter l'ensemble $\mathcal{C}$ des points $M$ d'affixe $z$ tels que le nombre $\dfrac{z - 2}{z - 4i}$ soit imaginaire pur.

**3.** Pour tout point $M$ du plan on pose $\varphi(M) = 5MO^2 - 3MA^2 + 4MC^2$ et $\Gamma_k$ l'ensemble des points $M$ tels que $\varphi(M) = k$ où $k$ est un réel.

**a)** Discuter, suivant les valeurs de $k$, la nature de $\Gamma_k$.

**b)** Reconnaître et construire $\Gamma_{60}$.

**4.** Soit $f$ l'application qui à tout point $M(x, y)$ d'affixe $z$ associe le point $M'(x', y')$ d'affixe $z'$ tel que : $z' = \dfrac{3z - \bar{z}}{4}$ ($\bar{z}$ est le conjugué de $z$) et soit $\Gamma$ le cercle d'équation $(x - 1)^2 + (y - 2)^2 = 5$.

**a)** Écrire $x'$ et $y'$ en fonction de $x$ et $y$.

**b)** Donner une équation cartésienne de l'ensemble $\Gamma'$ image du cercle $\Gamma$ par l'application $f$.

**c)** Montrer que $\Gamma'$ est une ellipse dont on déterminera le centre, les sommets et l'excentricité.

**5.** Représenter $\Gamma$ et $\Gamma'$ sur la figure précédente.
""", chapitres=[CON], note="En 3.b), l'indice imprimé en petit est lu 60 : $\\Gamma_{60}$ est le cercle $\\Gamma$ de la question 4 (centre $G$, rayon $\\sqrt{5}$), ce qui le confirme.")

_add("bac-c-2005-sn-math-ex2", FN, r"""
**Exercice 2 (6 points)**

Soit $n \in \mathbb{N}^*$ et soit $f_n$ la fonction numérique définie pour tout $x$ de $]0, +\infty[$ par : $f_n(x) = \dfrac{\ln x}{x^n}$. On désigne par $(C_n)$ sa courbe représentative dans un repère orthonormé $(O ; \vec{\imath}, \vec{\jmath})$ d'unité $5$ cm.

**1.** Dresser le tableau de variation de $f_n$.

**2. a)** Montrer que toutes les courbes $(C_n)$ passent par un point fixe $A$, dont on déterminera les coordonnées, et que ces courbes $(C_n)$ admettent la même tangente en $A$.

**b)** Étudier la position relative de $(C_n)$ et $(C_{n+1})$.

**c)** Soit $M_n$ le point de $(C_n)$ en lequel la tangente est horizontale. Montrer que tous les points $M_n$ sont situés sur une branche d'une courbe dont on donnera une équation.

**3.** Tracer $(C_3)$.

**4.** Dans cette question on pose : $f = f_3$ et pour tout $n \geq 2$ : $S_n = \displaystyle\sum_{k=2}^{n} f(k) = \dfrac{\ln 2}{2^3} + \dfrac{\ln 3}{3^3} + \cdots + \dfrac{\ln n}{n^3}$.

**a)** Montrer que pour tout $k \geq 2$ on a : $f(k + 1) \leq \displaystyle\int_k^{k+1} f(x)\,dx \leq f(k)$.

**b)** Montrer que pour tout $n \geq 2$ on a : $S_n - \dfrac{\ln 2}{8} \leq \displaystyle\int_2^n f(x)\,dx \leq S_n - \dfrac{\ln n}{n^3}$.

**c)** En déduire que pour tout $n \geq 2$ on a : $\displaystyle\int_2^n f(x)\,dx + \dfrac{\ln n}{n^3} \leq S_n \leq \int_2^n f(x)\,dx + \dfrac{\ln 2}{8}$.

**d)** Calculer $\displaystyle\int_2^n f(x)\,dx$ ; en déduire que la suite $(S_n)$ est convergente.

**e)** On pose $\displaystyle\lim_{n \to +\infty} S_n = \lambda$ ; montrer que $\dfrac{\ln(2\sqrt{e})}{8} < \lambda < \dfrac{\ln(4\sqrt{e})}{8}$.
""", chapitres=[IN, "Suites numériques"], note="En 3., l'indice de la courbe à tracer est imprimé en petit : lu 3 (cohérent avec la question 4, où $f = f_3$).")

_add("bac-c-2005-sn-math-ex3", SIM, r"""
**Problème (10 points)**

Dans le plan orienté, on considère un carré direct $ABCD$ de côté $a$. Soit $M$ un point variable du segment $[AC]$. Soient $E$, $F$, $G$ et $H$ les projetés orthogonaux respectifs de $M$ sur $[AB]$, $[BC]$, $[CD]$ et $[DA]$. Dans tout le problème, $M$ est distinct de $A$ et de $C$. L'objectif de ce problème est l'étude de quelques propriétés de la configuration précédente.

**Partie A**

Dans cette partie, on se propose de démontrer par deux méthodes que lorsque le point $M$ varie sur $[AC]$, les droites $(DM)$, $(CE)$ et $(AF)$ d'une part et les droites $(BM)$, $(CH)$ et $(AG)$ d'autre part restent concourantes.

**1.** Faire une figure illustrant les données précédentes que l'on complétera au fur et à mesure (on pourra prendre $AB = 8$ cm et la droite $(AB)$ horizontale).

**2. Utilisation d'homothéties.** Pour une position donnée du point $M$ sur $[AC]$, on désigne par $P$ le point d'intersection des droites $(AF)$ et $(CE)$. On considère deux homothéties $h_1$ et $h_2$ de même centre $P$ telles que $h_1$ transforme $A$ en $F$ et $h_2$ transforme $C$ en $E$.

**a)** Déterminer l'image de la droite $(AD)$ par $h_1$.

**b)** Déterminer l'image de la droite $(BC)$ par $h_2$.

**c)** En déduire l'image de la droite $(AD)$ par $h_2 \circ h_1$.

**d)** Déterminer l'image de la droite $(DC)$ par $h_1 \circ h_2$.

**e)** En déduire que, quelle que soit la position de $M$ sur $[AC]$, les droites $(DM)$, $(CE)$ et $(AF)$ restent concourantes.

**3. Utilisation d'une rotation vectorielle.** On considère la rotation vectorielle $\varphi$ d'angle $\dfrac{\pi}{2}$.

**a)** Prouver que $\varphi(\overrightarrow{DE}) = \overrightarrow{AF}$. En déduire que les droites $(DE)$ et $(AF)$ sont perpendiculaires.

**b)** Trouver $\varphi(\overrightarrow{DF})$ et $\varphi(\overrightarrow{DM})$. En déduire que, quelle que soit la position de $M$ sur $[AC]$, les droites $(DM)$, $(CE)$ et $(AF)$ sont concourantes.

**4.** Déduire de ce qui précède, en utilisant une réflexion appropriée, que quelle que soit la position de $M$ sur $[AC]$, les droites $(BM)$, $(CH)$ et $(AG)$ restent concourantes.

**Partie B**

Soient $\Gamma_1$, $\Gamma_2$, $\Gamma_3$ et $\Gamma_4$ les cercles de diamètres respectifs $[FM]$, $[ME]$, $[GA]$ et $[CH]$. On se propose dans cette partie de démontrer que lorsque le point $M$ varie sur $[AC]$, les cercles $\Gamma_1$, $\Gamma_2$, $\Gamma_3$ et $\Gamma_4$ restent concourants.

**1.** Pour une position donnée du point $M$ sur $[AC]$, on désigne par $\Omega$ le point d'intersection de $(DM)$ et $(EF)$.

**a)** Prouver qu'il existe une unique similitude directe $s$ de centre $\Omega$ qui transforme $M$ en $F$.

**b)** Déterminer l'angle de $s$ et montrer que $s(E) = M$.

**2.** Déterminer l'image du carré $AEMH$ par la similitude $s$.

**3.** En déduire que lorsque le point $M$ varie sur $[AC]$, les cercles $\Gamma_1$, $\Gamma_2$, $\Gamma_3$ et $\Gamma_4$ restent concourants.

**4.** Sur la figure précédente, déduire un ensemble de quatre autres cercles qui possèdent la même propriété.

**Partie C**

Dans cette partie on se propose d'étudier un ensemble de carrés.

**1.** Sur une nouvelle figure placer les points $O_1$, $O_2$, $I$ et $J$ milieux respectifs des segments $[CM]$, $[AM]$, $[BM]$ et $[DM]$. Montrer que le quadrilatère $O_1JO_2I$ est un carré et que son aire est constante quelle que soit la position de $M$ sur $[AC]$.

**2.** Déterminer le lieu géométrique du point $J$ lorsque $M$ varie sur $[AC]$.

**3.** On considère les deux points $S$ et $T$ tels que le quadrilatère $SGTH$ soit un carré direct.

**a)** Montrer que lorsque $M$ varie sur $[AC]$, le point $S$ reste fixe, puis le placer sur la figure.

**b)** Déterminer et représenter le lieu géométrique du point $T$ lorsque $M$ varie sur $[AC]$.

**4.** On pose $AE = x$ avec $0 < x < a$. Soit $f(x)$ l'aire de la partie délimitée par les deux carrés $O_1JO_2I$ et $SGTH$.

**a)** Calculer l'aire du carré $SGTH$ en fonction de $x$ et $a$.

**b)** Écrire $f(x)$ en fonction de $x$ et $a$.

**c)** Quelle est la position du point $M$ pour laquelle la surface commune $f(x)$ est minimale ?

**Partie D**

Dans cette partie on considère que le point $M$ est fixé au centre du carré $ABCD$. On se propose d'étudier deux tangentes communes à deux coniques : la parabole $\mathcal{P}$ de sommet $H$ et de directrice $(CD)$ et l'ellipse $\mathcal{E}$ de foyers $A$ et $B$ et de longueur du grand axe $a\sqrt{2}$.

**1. a)** Faire une nouvelle figure, déterminer le foyer de $\mathcal{P}$ et montrer que $B$ appartient à $\mathcal{P}$.

**b)** Montrer que $M$ est un sommet de l'ellipse $\mathcal{E}$. Construire les autres sommets et justifier la construction.

**2.** Montrer que la droite $(FH)$ est une tangente commune à $\mathcal{P}$ et $\mathcal{E}$.

**3.** Soient $(\Delta)$ la droite passant par $F$ et orthogonale à $(AF)$ et $(\Delta')$ la droite passant par $B$ et orthogonale à $(BD)$, et soit $N$ le point d'intersection de $(\Delta)$ et $(\Delta')$.

**a)** Montrer que $(\Delta)$ est une tangente à $\mathcal{P}$ et déterminer leur point de contact.

**b)** Montrer que $(\Delta)$ est la tangente à $\mathcal{E}$ en $N$.

**c)** Représenter $\mathcal{E}$ et $\mathcal{P}$ sur la figure.
""", chapitres=[CON])


# ════════════════════ 2005 — session complémentaire ════════════════════
_add("bac-c-2005-sc-math-ex1", CPLX, r"""
**Exercice 1 (4 points)**

Dans l'ensemble des nombres complexes, on considère l'équation $(E)$ d'inconnue $z$ : $z^2 - 2z + 1 - e^{2i\theta} = 0$ où $\theta$ est un paramètre réel appartenant à $[0, 2\pi[$.

**1. a)** Résoudre l'équation $(E)$ ; on note $z_1$ et $z_2$ ses deux solutions.

**b)** Discuter suivant les valeurs du paramètre $\theta$ le module et un argument de $z_1$ et de $z_2$.

**2.** On considère le plan complexe muni d'un repère orthonormé $(O ; \vec{u}, \vec{v})$ et soient $M_1$ et $M_2$ les deux points d'affixes respectives $z_1$ et $z_2$.

**a)** Montrer que lorsque $\theta$ décrit $[0, 2\pi[$ alors les points $M_1$ et $M_2$ décrivent un cercle $\Gamma$ de centre $A(1, 0)$ dont on déterminera le rayon, et que la droite $(M_1M_2)$ passe par un point fixe que l'on déterminera.

**b)** Représenter $M_1$ et $M_2$ sur $\Gamma$ dans le cas où $\theta = \dfrac{\pi}{3}$.

**3.** Pour tout entier naturel $n$ tel que $n \geq 2$, on considère l'équation $(E_n)$ d'inconnue complexe $z$ : $(z - 1)^n - e^{2i\theta} = 0$ où $\theta$ est un paramètre réel appartenant à $[0, 2\pi[$.

**a)** Déterminer les nombres $(z_k)$ solutions de l'équation $(E_n)$.

**b)** Montrer que $z_0 + z_1 + \cdots + z_{n-1} = n$.

**c)** Montrer que les points $M_k$ d'affixes $z_k$ appartiennent au cercle $\Gamma$.

**d)** On pose $S_n = M_0M_1 + M_1M_2 + \cdots + M_{n-1}M_n$. Calculer $S_n$ en fonction de $\theta$ et $n$, puis montrer que $\displaystyle\lim_{n \to +\infty} S_n = 2\pi$ ; interpréter cette limite.
""")

_add("bac-c-2005-sc-math-ex2", SIM, r"""
**Exercice 2 (5 points)**

Dans le plan orienté, on considère un triangle direct $ABC$ rectangle et isocèle en $A$. Les points $I$, $J$ et $K$ sont les milieux respectifs de $[BC]$, $[AC]$ et $[AB]$. Le point $D$ est l'image du point $K$ par la réflexion d'axe $(AC)$.

**1. a)** Faire une figure illustrant les données précédentes que l'on complétera au fur et à mesure.

**b)** Soit $r$ la rotation de centre $A$ et d'angle $\dfrac{\pi}{2}$ ; déterminer $r(B)$ et $r(J)$. En déduire que $(BJ)$ et $(CD)$ sont perpendiculaires.

**c)** Soit $s$ la similitude directe de centre $A$, d'angle $\dfrac{\pi}{2}$ et de rapport $\dfrac{1}{2}$ ; déterminer $s(B)$ et $s(C)$. En déduire que $(BC)$ et $(DJ)$ sont perpendiculaires.

**d)** Déduire de ce qui précède que $J$ est l'orthocentre du triangle $BCD$.

**2.** Soit $F$ le point d'intersection des droites $(BJ)$ et $(CD)$. Montrer que les points $A$, $D$, $F$ et $J$ sont cocycliques et que les points $A$, $B$, $C$ et $F$ le sont aussi.

**3.** On considère le cercle $\Gamma_1$ circonscrit au triangle $ABC$. Pour tout point $M$ du plan, on pose $s(M) = M'$. Déterminer le lieu géométrique du point $M'$ lorsque $M$ décrit $\Gamma_1$.

**4.** Pour tout point $M$ du plan distinct de $A$, on désigne par $N$ le milieu du segment $[MM']$.

**a)** Calculer $\dfrac{AN}{AM}$ et montrer que l'angle $(\overrightarrow{AM}, \overrightarrow{AN})$ a une mesure constante $\alpha$ lorsque $M$ varie.

**b)** Vérifier que $\cos\alpha = \dfrac{2\sqrt{5}}{5}$.

**c)** En déduire que le point $N$ est l'image du point $M$ par une similitude directe $\sigma$ que l'on caractérisera.

**d)** Déterminer et construire, sur la figure précédente, le lieu géométrique $\Gamma$ de $N$ lorsque $M$ décrit $\Gamma_1$.
""")

_add("bac-c-2005-sc-math-ex3", FN, r"""
**Problème (11 points)**

**Partie A**

Pour tout entier naturel non nul $n$ et pour tout réel $x$ on pose : $S_n(x) = 1 - x + x^2 + \cdots + (-1)^nx^n$.

**1. a)** Donner une primitive de la fonction $S_n$ sur $\mathbb{R}$.

**b)** Démontrer que pour tout $x \neq -1$ et $n \geq 2$ on a : $S_{n-1}(x) = \dfrac{1}{1 + x} - \dfrac{(-1)^nx^n}{1 + x}$ $\quad [1]$.

**2. a)** En déduire que : $\forall x > -1$, $\forall n \geq 2$ : $\ln(1 + x) = x - \dfrac{1}{2}x^2 + \cdots + \dfrac{(-1)^{n-1}}{n}x^n + (-1)^n\displaystyle\int_0^x \dfrac{t^n}{1 + t}\,dt$ $\quad [2]$.

**b)** Déduire de $[2]$ que :

$\forall x > 0$ : $x - \dfrac{1}{2}x^2 \leq \ln(1 + x) \leq x - \dfrac{1}{2}x^2 + \dfrac{1}{3}x^3$ $\quad [3]$ ;

$\forall x \in ]-1, 0[$ : $x - \dfrac{1}{2}x^2 + \dfrac{1}{3}x^3 \leq \ln(1 + x) \leq x - \dfrac{1}{2}x^2$ $\quad [4]$.

**c)** En utilisant $[3]$ et $[4]$, démontrer que : $\displaystyle\lim_{x \to 0} \dfrac{\ln(1 + x) - x}{x^2} = -\dfrac{1}{2}$.

**Partie B**

On considère la fonction numérique $f$ définie par : $f(x) = \dfrac{\ln(1 + x)}{x}$ pour $x \in ]-1, 0[ \cup ]0, +\infty[$ et $f(0) = 1$.

**1. a)** Montrer que $f$ est continue au point d'abscisse $x_0 = 0$.

**b)** Montrer que $f$ est dérivable en $x_0 = 0$ puis calculer $f'(0)$ (on pourra utiliser A.2.c)).

**2.** Soit la fonction numérique $u$ définie par : $u(x) = x - (x + 1)\ln(x + 1)$.

**a)** Étudier les variations de $u$ et montrer que : $\forall x > -1$, $u(x) \leq 0$.

**b)** Vérifier que : $\forall x \in ]-1, 0[ \cup ]0, +\infty[$, $f'(x) = \dfrac{u(x)}{x^2(x + 1)}$.

**c)** Dresser le tableau de variation de $f$.

**Partie C**

On considère la fonction numérique $g$ définie par : $g(x) = f\left(\dfrac{1}{x}\right) = x\ln\left(\dfrac{1 + x}{x}\right)$ pour $x \neq 0$ et $g(0) = 0$, et soit $(C)$ sa courbe représentative dans un repère orthonormé $(O ; \vec{\imath}, \vec{\jmath})$.

**1. a)** Montrer que $g$ est définie sur $D = ]-\infty, -1[ \cup [0, +\infty[$.

**b)** Étudier la continuité et la dérivabilité de $g$ à droite du point d'abscisse $x_0 = 0$.

**2. a)** Calculer $g'(x)$ puis vérifier que $g$ est croissante sur $D$.

**b)** Du tableau de variation de $f$, déduire celui de $g$.

**c)** Construire la courbe $(C)$.

**3.** On considère la transformation $\sigma$ du plan dans lui-même qui associe à tout point $M(x, y)$ le point $M'(x', y')$ tel que : $x' = -x - 1$ et $y' = y$. On pose $\sigma(C) = (C')$ et soit $h$ la fonction numérique dont la courbe représentative est $(C')$ dans le repère précédent.

**a)** Déterminer l'expression de $h(x)$ et vérifier que $h(x) = g(-x - 1)$.

**b)** Du tableau de variation de $g$, déduire celui de $h$.

**c)** Vérifier que $\sigma$ est la réflexion d'axe $\Delta$ d'équation $x = -\dfrac{1}{2}$. En déduire la construction de $(C')$ à partir de $(C)$ dans le repère précédent.

**4.** Pour tout entier naturel $n \geq 2$ on pose $U_n = \left(1 + \dfrac{1}{n}\right)^n$ ; $V_n = \left(1 + \dfrac{1}{n}\right)^{n+1}$.

**a)** Montrer que pour tout $n \geq 2$ : $g(n) \leq 1 \leq h(n)$ ; en déduire que $U_n \leq e \leq V_n$.

**b)** Montrer que pour tout $n \geq 2$ : $1 \leq \dfrac{e}{U_n} \leq 1 + \dfrac{1}{n}$ ; en déduire $\displaystyle\lim_{n \to +\infty} U_n$.

**c)** Montrer que les suites $(U_n)$ et $(V_n)$ sont adjacentes.
""", chapitres=["Suites numériques"], note="En A.2.a), la borne supérieure de l'intégrale (pâle) est lue $x$, la seule cohérente avec l'égalité.")


# ════════════════════ 2006 — session normale ════════════════════
_add("bac-c-2006-sn-math-ex1", CON, r"""
**Exercice 1 (4 points)**

Dans un plan muni d'un repère orthonormé direct $(O ; \vec{\imath}, \vec{\jmath})$, on considère la parabole $(P)$ de foyer $F(0, 2)$ et de directrice la droite $(D)$ d'équation : $y = 4$. On désigne par $(\Delta)$ la droite parallèle à $(D)$ et passant par le point $F$.

**1.** Soit $M$ un point de $(P)$ d'ordonnée inférieure strictement à $2$ et $H$ le projeté orthogonal de $M$ sur $(\Delta)$.

**a)** Montrer que : $MF - MH = 2$.

**b)** En déduire que le cercle de centre $M$ et de rayon $MH$ est tangent au cercle de diamètre $[AB]$ où $A$ et $B$ sont les points d'intersection de $(P)$ avec la droite $(\Delta)$.

**2. a)** Trouver une équation de $(P)$ dans le repère $(O ; \vec{\imath}, \vec{\jmath})$ puis tracer $(P)$.

**b)** Soit $(D_m)$ une droite variable d'équation $y = mx + 2$ où $m$ est un paramètre réel. La droite $(D_m)$ coupe $(P)$ en $S$ et $T$. Montrer que le milieu $I$ de $[ST]$ appartient à une conique fixe $(P')$ dont on donnera une équation dans le repère $(O ; \vec{\imath}, \vec{\jmath})$.

**3.** Soit l'ellipse $(E)$ d'excentricité $e = \dfrac{1}{3}$, de foyer $F(0, 2)$ et de directrice associée la droite $(D)$.

**a)** Justifier que $(P)$ et $(E)$ n'ont aucun point commun.

**b)** Trouver une équation de $(E)$ dans le repère $(O ; \vec{\imath}, \vec{\jmath})$.

**c)** Déterminer les sommets de $(E)$, son deuxième foyer $F'$ et sa deuxième directrice $(D')$.

**d)** Tracer $F'$, $(D')$ et $(E)$ dans le repère $(O ; \vec{\imath}, \vec{\jmath})$.
""")

_add("bac-c-2006-sn-math-ex2", SIM, r"""
**Exercice 2 (5 points)**

Dans le plan orienté, on considère le carré direct $ABCD$ de centre $O$. On désigne par $I$, $J$ et $K$ les milieux respectifs de $[AB]$, $[AD]$ et $[BC]$.

**1.** Montrer qu'il existe un seul antidéplacement $f$ qui transforme $D$ en $A$ et $J$ en $I$. Vérifier que $f = S_{(DB)} \circ t_{\overrightarrow{JK}}$ où $t_{\overrightarrow{JK}}$ est la translation de vecteur $\overrightarrow{JK}$ et $S_{(DB)}$ est la réflexion d'axe $(DB)$.

**2.** Caractériser l'antidéplacement $f$ :

**a)** en décomposant convenablement la translation $t_{\overrightarrow{JK}}$ ;

**b)** en exploitant l'écriture complexe de $f$ dans le repère orthonormé direct $(A ; \overrightarrow{AI}, \overrightarrow{AJ})$.

**3.** Montrer que : $f(A) = B$.

**4.** On pose : $g = S_{(AI)} \circ f$. Montrer que $g$ est un déplacement que l'on caractérisera.

**5.** Soit $S$ la similitude directe qui transforme $D$ en $O$ et $C$ en $I$.

**a)** Donner le rapport et un angle de $S$.

**b)** Préciser $S\big[(BC)\big]$ et $S\big[(BD)\big]$ ; en déduire $S(B)$.

**c)** Montrer que : $S(A) = J$.

**d)** Soit $\Omega$ le centre de $S$. Montrer que les points $\Omega$, $I$, $B$ et $C$ sont cocycliques.

**6. a)** Donner la nature de $S \circ S$ et préciser ses éléments caractéristiques.

**b)** En déduire que $\Omega$ est le barycentre des deux points $(B, 1)$ et $(J, 4)$ puis construire $\Omega$.

**7.** Soit $E$ le point du plan défini par : $\overrightarrow{BE} = 2\overrightarrow{BA}$ et soit $S'$ la similitude directe de centre $B$ qui transforme $C$ en $E$. Caractériser $S \circ S'$ et montrer que $\Omega E = 2\Omega D$ et que $(\Omega E) \perp (\Omega D)$.
""")

_add("bac-c-2006-sn-math-ex3", FN, r"""
**Problème (11 points)**

**Partie A**

Soit $f$ la fonction de variable réelle $x$ définie par : $f(x) = \dfrac{e^x}{e^{2x} + 1}$ si $x \geq 0$ et $f(x) = \dfrac{-\ln(1 - x)}{2x}$ si $x < 0$. Soit $(C_f)$ sa courbe représentative dans un repère orthonormé direct $(O ; \vec{\imath}, \vec{\jmath})$ d'unité $2$ cm.

**1.** Étudier la continuité de $f$ en $0$.

**2.** Justifier que $f$ est dérivable sur $]-\infty, 0[$ et sur $[0, +\infty[$. Donner la valeur de la dérivée à droite de $0$.

**3.** Soit $h$ un réel strictement négatif. On définit sur $]-\infty, 0]$ la fonction $u$ par : $u(x) = \left(\dfrac{\ln(1 - h) + h}{h^2}\right)x^2 - \ln(1 - x) - x$.

**a)** En utilisant le théorème des accroissements finis, montrer qu'il existe un réel $c$ appartenant à $]h, 0[$ tel que : $\dfrac{\ln(1 - h) + h}{h^2} = \dfrac{1}{2(c - 1)}$.

**b)** Prouver que : $\displaystyle\lim_{h \to 0^-} \dfrac{\ln(1 - h) + h}{h^2} = -\dfrac{1}{2}$.

**c)** Prouver que $f$ est dérivable à gauche en $0$ et donner la valeur de la dérivée à gauche en $0$.

**d)** $f$ est-elle dérivable en $0$ ?

**4. a)** Calculer $f'(x)$ pour $x > 0$. En déduire le sens de variation de $f$ sur $[0, +\infty[$.

**b)** Calculer $f'(x)$ pour $x < 0$.

**c)** Pour $x \leq 0$, on pose : $v(x) = x + (1 - x)\ln(1 - x)$. Établir le tableau de variation de la fonction $v$ puis déterminer le signe de $f'(x)$ pour $x < 0$.

**d)** Dresser le tableau de variation de $f$ en y précisant les limites de $f$ en $+\infty$ et en $-\infty$.

**5.** Tracer la courbe $(C_f)$ dans le repère précédent $(O ; \vec{\imath}, \vec{\jmath})$.

**Partie B**

**1.** Justifier que $f$ possède des primitives sur $[0, +\infty[$.

**2.** Soit la fonction $G$ définie sur $I = \left[\dfrac{\pi}{4}, \dfrac{\pi}{2}\right[$ par : $G(x) = \displaystyle\int_0^{\ln(\tan x)} f(t)\,dt$.

**a)** Calculer $G\left(\dfrac{\pi}{4}\right)$ et $G'(x)$ pour tout $x$ de $I$.

**b)** Prouver que : $\forall x \in I$, $G(x) = x - \dfrac{\pi}{4}$.

**c)** Soit $\beta$ un réel positif ; justifier l'existence d'un unique réel $\alpha$ de $I$ tel que : $\beta = \ln(\tan\alpha)$.

**d)** On suppose que si $\beta$ tend vers $+\infty$ alors $\alpha$ tend vers $\dfrac{\pi}{2}$. Calculer en cm², l'aire $A(\beta)$ de la partie du plan délimitée par la courbe $(C_f)$, l'axe des abscisses et les droites d'équations $x = 0$ et $x = \beta$, puis calculer $\displaystyle\lim_{\beta \to +\infty} A(\beta)$.

**Partie C**

Soit $g$ la restriction de $f$ sur $[0, +\infty[$.

**1. a)** Montrer que $g$ réalise une bijection de $[0, +\infty[$ sur un intervalle $J$ que l'on déterminera.

**b)** Tracer, dans le repère précédent $(O ; \vec{\imath}, \vec{\jmath})$, la courbe $(C_{g^{-1}})$ représentative de $g^{-1}$.

**c)** Déterminer $g^{-1}(x)$ pour tout $x$ de $J$.

**2.** Pour tout entier naturel non nul $n$, on considère les fonctions $h_n$ et $k_n$ définies sur $]-\infty, 0[$ par : $h_n(x) = \displaystyle\int_1^{f(x)} t(\ln t)^n\,dt$ et $k_n(x) = \displaystyle\int_1^{f(x)} t^n(\ln t)\,dt$.

**a)** Calculer $h_1(x)$ et $\displaystyle\lim_{x \to -\infty} h_1(x)$.

**b)** Montrer, à l'aide d'une intégration par parties, que pour tout entier naturel $n \geq 1$ : $h_{n+1}(x) = \dfrac{1}{2}[f(x)]^2\big[\ln(f(x))\big]^{n+1} - \dfrac{n + 1}{2}h_n(x)$ et $k_n(x) = \dfrac{1}{n + 1}[f(x)]^{n+1}\ln\big(f(x)\big) - \dfrac{1}{(n + 1)^2}\left([f(x)]^{n+1} - 1\right)$.

**c)** Montrer, par récurrence sur $n$, que la fonction $h_n$ admet en $-\infty$ une limite finie non nulle $L_n$. Montrer que : $\forall n \in \mathbb{N}^*$, $L_n = (-1)^{n+1}\dfrac{n!}{2^{n+1}}$.

**d)** Montrer que : $\displaystyle\lim_{x \to -\infty} k_n(x) = \dfrac{1}{(n + 1)^2}$.

**Partie D**

*Dans cette partie on se propose de calculer la limite de la suite $(S_n)$ définie ci-dessous.*

Pour tout $n \geq 1$, posons $u_n = \dfrac{1}{(n + 1)^2}$ et $S_n = 1 + \displaystyle\sum_{i=1}^{n-1} u_i = 1 + \dfrac{1}{2^2} + \dfrac{1}{3^2} + \cdots + \dfrac{1}{n^2}$.

On définit la fonction $\Phi$, dérivable sur $\left[0, \dfrac{\pi}{2}\right]$ et dont la fonction dérivée est continue sur $\left[0, \dfrac{\pi}{2}\right]$, par : $\Phi(t) = \dfrac{\frac{t^2}{\pi} - t}{\sin t}$ pour $t \in \left]0, \dfrac{\pi}{2}\right]$ et $\Phi(0) = -1$.

**1.** Sans calculer $\Phi'(t)$, justifier l'existence d'un réel $M$ tel que : $|\Phi'(t)| \leq M$, $\forall t \in \left[0, \dfrac{\pi}{2}\right]$.

**2.** Pour tout entier naturel non nul $n$, on pose : $I_n = \displaystyle\int_0^{\frac{\pi}{2}} \Phi(t)\sin\big((2n + 1)t\big)\,dt$.

**a)** En intégrant par parties, montrer que : $I_n = \dfrac{-1}{2n + 1} + \dfrac{1}{2n + 1}\displaystyle\int_0^{\frac{\pi}{2}} \Phi'(t)\cos\big((2n + 1)t\big)\,dt$.

**b)** Montrer alors que : $|I_n| \leq \dfrac{1}{2n + 1}\left(1 + \dfrac{\pi}{2}M\right)$ et en déduire que : $\displaystyle\lim_{n \to +\infty} I_n = 0$.

**3.** Soit $x$ un réel de $\left]0, \dfrac{\pi}{2}\right]$ et soit $n$ un entier naturel non nul.

**a)** Exprimer la somme $\displaystyle\sum_{k=1}^{n} e^{i(2kx)}$ en fonction de $n$ et $x$ (où $i$ est le nombre complexe vérifiant : $i^2 = -1$).

**b)** En déduire que : $\displaystyle\sum_{k=1}^{n} \cos(2kx) = \dfrac{\sin\big((2n + 1)x\big)}{2\sin x} - \dfrac{1}{2}$.

**4. a)** À l'aide de deux intégrations par parties, montrer que : $\forall k \in \mathbb{N}^*$, $\displaystyle\int_0^{\frac{\pi}{2}} \left(\dfrac{t^2}{\pi} - t\right)\cos(2kt)\,dt = \dfrac{1}{4k^2}$.

**b)** Déduire que $S_n = 2I_n + \dfrac{\pi^2}{6}$ et calculer $\displaystyle\lim_{n \to +\infty} S_n$.
""", chapitres=[IN, "Suites numériques"],
     note=("Coquilles du sujet corrigées : en C.2.b) le scan imprime $k_n(x) = \\frac{1}{n+1}[f(x)]^{n+1} - \\dots$ sans le facteur "
           "$\\ln(f(x))$ que donne l'intégration par parties ; en D.3.b) il écrit le second membre avec la variable $t$ au lieu de $x$. "
           "La borne inférieure de $k_n$ (pâle) est lue 1, la seule compatible avec 2.b). "
           "Enfin en C.2.c), le scan imprime $L_n = (-1)^n\\frac{n!}{2^{n+1}}$, ce qui donnerait $L_1 = -\\frac{1}{4}$ ; "
           "or $L_1 = \\lim h_1 = \\int_1^0 t\\ln t\\,dt = \\frac{1}{4}$, et la relation de 2.b) donne $L_{n+1} = -\\frac{n+1}{2}L_n$, d'où $L_n = (-1)^{n+1}\\frac{n!}{2^{n+1}}$."))


# ════════════════════ 2006 — session complémentaire ════════════════════
_add("bac-c-2006-sc-math-ex1", SIM, r"""
**Exercice 1 (5 points)**

*Dans tout l'exercice :*

- le plan complexe $(P)$ est muni d'un repère orthonormé direct $(O ; \vec{u}, \vec{v})$ ;
- $a$ est un nombre réel strictement positif ;
- $A$ est le point de coordonnées $(a ; 0)$ ;
- $(D)$ est la droite d'équation $x = a$ ;
- $f$ est une fonction réelle strictement positive de variable réelle $t$, définie sur $\left]-\dfrac{\pi}{2}, \dfrac{\pi}{2}\right[$.

Pour chaque valeur du paramètre $t$, on note $s_t$ l'application de $(P)$ dans $(P)$ qui à tout point $M$ d'affixe $z$ fait correspondre le point $M_t = s_t(M)$ d'affixe $z_t$ telle que : $z_t = f(t)(\cos t + i\sin t)z$.

**1. a)** Quelle est la nature de l'application $s_t$ ? Donner ses éléments caractéristiques.

**b)** Donner les équations analytiques qui définissent $s_t$ et celles qui définissent $s_t^{-1}$ par rapport à $(O ; \vec{u}, \vec{v})$ ($s_t^{-1}$ est l'application réciproque de $s_t$).

**2.** Dans cette question, on pose : $f(t) = \dfrac{1}{\cos t}$ pour tout $t \in \left]-\dfrac{\pi}{2}, \dfrac{\pi}{2}\right[$.

**a)** Montrer que si $M \neq O$ alors, $\forall t \in \left]-\dfrac{\pi}{2}, \dfrac{\pi}{2}\right[$, le triangle $OMM_t$ est rectangle en $M$.

**b)** Le point $M$ étant fixe, quel est l'ensemble $\Gamma(M)$ décrit par $M_t$ lorsque $t$ décrit $\left]-\dfrac{\pi}{2}, \dfrac{\pi}{2}\right[$ ?

**c)** Montrer que l'image de la droite $(D)$ par $s_t$ est une droite $(D_t)$ dont on donnera une équation cartésienne dépendant seulement de $a$ et de $\tan(t)$.

**3.** Dans cette question, on pose : $f(t) = \cos t$ pour tout $t \in \left]-\dfrac{\pi}{2}, \dfrac{\pi}{2}\right[$.

**a)** Montrer que si $M \neq O$ alors, $\forall t \in \left]-\dfrac{\pi}{2}, \dfrac{\pi}{2}\right[$, le triangle $OMM_t$ est rectangle en $M_t$.

**b)** Le point $M$ étant fixe, quel est l'ensemble $\Gamma'(M)$ décrit par $M_t$ lorsque $t$ décrit $\left]-\dfrac{\pi}{2}, \dfrac{\pi}{2}\right[$ ?

**4.** On suppose toujours que $f(t) = \cos t$ mais avec $t \neq 0$. On pose $A_t = s_t(A)$.

**a)** Donner une mesure de l'angle $\left(\overrightarrow{AM}, \overrightarrow{A_tM_t}\right)$.

**b)** Soit $H_t$ le point d'intersection des droites $(AM)$ et $(A_tM_t)$. Montrer que les points $O$, $H_t$, $A$ et $A_t$ sont cocycliques.

**c)** Montrer que les points $O$, $H_t$, $M$ et $M_t$ sont cocycliques. Quelle est la projection orthogonale de $O$ sur la droite $(AM)$ ?

**d)** Soit $(D_t)$ l'image de la droite $(D)$ par $s_t$. Montrer que, lorsque $t$ varie, $(D_t)$ passe par un point fixe.
""", chapitres=[CPLX])

_add("bac-c-2006-sc-math-ex2", CPLX, r"""
**Exercice 2 (4 points)**

On considère, dans l'ensemble des nombres complexes, l'équation suivante : $(E_n)$ : $(iz)^n = (z + 2i)^n$, où $n$ est un entier supérieur ou égal à $2$.

**1. a)** Déterminer et écrire sous forme trigonométrique les solutions $z_1$ et $z_2$ de l'équation $(E_2)$, où $z_1$ est la solution telle que : $\operatorname{Re}(z_1) < 0$.

**b)** Posons : $u = -\dfrac{\sqrt{2}}{2}z_1$. Montrer que : $\forall p \in \mathbb{N}$, $u^p + \bar{u}^p = 2\cos\left(\dfrac{p\pi}{4}\right)$ (où $\bar{u}$ est le conjugué de $u$).

**c)** On considère l'application $f$ définie de l'ensemble des nombres complexes sur lui-même par : $f(z) = \displaystyle\sum_{p=0}^{n} C_n^p z^p\cos\left(\dfrac{p\pi}{4}\right)$. Montrer que : $f(z) = \dfrac{1}{2}\left[(1 + uz)^n + (1 + \bar{u}z)^n\right]$.

**d)** Résoudre, dans l'ensemble des nombres complexes, l'équation $f(z) = 0$.

**2.** On considère, dans le plan complexe muni d'un repère orthonormé direct $(O ; \vec{u}, \vec{v})$, les deux points $A(-2i)$ et $M(z)$ où $z$ est un nombre complexe.

**a)** Montrer que si $z$ est solution de $(E_n)$ alors $OM = AM$.

**b)** En déduire que toute solution de $(E_n)$ peut s'écrire sous la forme $a - i$ où $a$ est un réel.

**3. a)** Résoudre, dans l'ensemble des nombres complexes, l'équation $(E_n)$.

**b)** Montrer que les solutions de $(E_n)$ peuvent s'écrire sous la forme : $z_k = -i + \tan\left(\dfrac{\pi}{4} - \dfrac{k\pi}{n}\right)$ où $k \in \{0, 1, \ldots, n - 1\}$.
""")

_add("bac-c-2006-sc-math-ex3", FN, r"""
**Problème (11 points)**

**Partie A**

Soit $f$ la fonction numérique définie par : $f(x) = \dfrac{1}{2}\ln\left(\dfrac{1 + x}{1 - x}\right)$.

**1. a)** Déterminer l'ensemble $D$ de définition de $f$.

**b)** Montrer que $f$ est une fonction impaire.

**c)** Dresser le tableau de variations de $f$.

**d)** Tracer la courbe représentative $(C)$ de $f$ dans un repère orthonormé $(O ; \vec{\imath}, \vec{\jmath})$ d'unité $4$ cm.

**2. a)** Montrer que $f$ réalise une bijection de $D$ sur $\mathbb{R}$.

**b)** Soit $g$ la réciproque de $f$. Montrer que pour tout réel $x$, $g(x) = \dfrac{e^x - e^{-x}}{e^x + e^{-x}}$.

**c)** Tracer la courbe représentative $(C')$ de $g$ dans le repère $(O ; \vec{\imath}, \vec{\jmath})$.

**3.** Déterminer l'aire de la partie du plan comprise entre les deux courbes $(C)$ et $(C')$ et située dans le carré défini par : $-1 \leq x \leq 1$ et $-1 \leq y \leq 1$.

**Partie B**

Pour tout entier naturel $n$ et pour tout réel $x \geq 0$, on pose : $I_n(x) = \displaystyle\int_0^x [g(t)]^n\,dt$ et on convient que $[g(t)]^0 = 1$.

**1. a)** Justifier l'existence de $I_n(x)$, $\forall n \in \mathbb{N}$ et $\forall x \geq 0$.

**b)** Calculer $I_0(x)$ et $I_1(x)$.

**c)** Montrer que $\forall p \geq 1$ et $\forall x \geq 0$, on a : $0 \leq I_{2p}(x) \leq x\big(g(x)\big)^{2p}$.

**d)** Déduire que $\forall x \geq 0$, la suite $\big(I_{2p}(x)\big)$ est convergente et calculer sa limite.

**2. a)** Vérifier que : $\forall t \in \mathbb{R}$, on a : $[g(t)]^2 = 1 - g'(t)$.

**b)** Montrer que : $\forall n \in \mathbb{N}$ et $\forall x \geq 0$, on a : $I_{n+2}(x) = I_n(x) - \dfrac{1}{n + 1}[g(x)]^{n+1}$.

**c)** Déduire alors que $\forall p \geq 1$ et $\forall x \geq 0$, on a : $I_{2p}(x) = x - \left[g(x) + \dfrac{1}{3}\big(g(x)\big)^3 + \cdots + \dfrac{1}{2p - 1}\big(g(x)\big)^{2p-1}\right]$.

**d)** En utilisant les questions précédentes, calculer : $\displaystyle\lim_{p \to +\infty} \left[\dfrac{1}{3} + \dfrac{1}{3}\left(\dfrac{1}{3}\right)^3 + \dfrac{1}{5}\left(\dfrac{1}{3}\right)^5 + \cdots + \dfrac{1}{2p - 1}\left(\dfrac{1}{3}\right)^{2p-1}\right]$.

**Partie C**

Soit $h$ la fonction numérique définie sur $]-1 ; 1[$ par : $h(x) = \displaystyle\int_0^x \dfrac{t^2}{1 - t^2}\,dt$.

**1. a)** Justifier la définition de $h$ sur $]-1 ; 1[$.

**b)** Montrer que : $\forall t \in \mathbb{R} \setminus \{-1 ; 1\}$, $\dfrac{t^2}{1 - t^2} = a + \dfrac{b}{1 - t} + \dfrac{c}{1 + t}$ où $a$, $b$ et $c$ sont des réels à déterminer.

**c)** En déduire que : $\forall x \in ]-1 ; 1[$, $h(x) = -x + f(x)$ où $f$ est la fonction définie dans la partie A.

*Dans le recueil, la page 3 du sujet est rognée sur le bord gauche : les numéros des questions qui suivent et leurs premiers mots manquent (marqués […]). Les formules sont entièrement lisibles.*

**[…]** la fonction $h$ et construire sa courbe représentative $(C'')$ dans un nouveau repère orthonormé.

**[…]** que : $\forall x > 0$ et $\forall k \in \mathbb{N}^*$, on a : $\ln x \leq \dfrac{x}{k} - 1 + \ln k$.

**[…]** déduire que : $\forall k \in \mathbb{N}^*$, $\displaystyle\int_{k-\frac{1}{2}}^{k+\frac{1}{2}} \ln x\,dx \leq \ln k$ et que : $\forall n \in \mathbb{N}^*$, $\displaystyle\int_{\frac{1}{2}}^{n+\frac{1}{2}} \ln x\,dx \leq \ln(n!)$.

**[…]** déduire que : $\forall n \in \mathbb{N}^*$, $\ln(n!) \geq \left(n + \dfrac{1}{2}\right)\ln\left(n + \dfrac{1}{2}\right) - n + \dfrac{1}{2}\ln 2$.

**[…]** $(U_n)_{n \geq 1}$ la suite définie sur $\mathbb{N}^*$ par : $U_n = \ln(n!) - \left(n + \dfrac{1}{2}\right)\ln(n) + n$.

**[…]** que : $\forall n \in \mathbb{N}^*$, $U_n - U_{n+1} = (2n + 1)\,h\left(\dfrac{1}{2n + 1}\right)$.

**[…]** que : $\forall n \in \mathbb{N}^*$, $U_n \geq \dfrac{1}{2}\ln 2$.

**[…]** alors que la suite $(U_n)_{n \in \mathbb{N}^*}$ est convergente.
""", chapitres=[IN, "Suites numériques"],
     note=("Partie C : la page 3/3 du sujet est rognée sur le bord gauche dans le recueil IPN ; les numéros et premiers mots des questions qui suivent 1.c) "
           "sont marqués […], rien n'est deviné. Trois points corrigés et vérifiés par le calcul : la borne supérieure de la deuxième intégrale "
           "(imprimée très petit) est $n + \\frac{1}{2}$, seule compatible avec l'inégalité sur $\\ln(n!)$ qui suit ; le quantificateur de cette même intégrale "
           "est imprimé « $\\forall k$ » au lieu de « $\\forall n$ » ; dans $U_n - U_{n+1}$ le scan semble imprimer $f$, or "
           "$U_n - U_{n+1} = (n + \\frac{1}{2})\\ln\\frac{n+1}{n} - 1 = (2n+1)f(\\frac{1}{2n+1}) - 1 = (2n+1)h(\\frac{1}{2n+1})$ avec $h = -x + f$ (question 1.c)."))


# ════════════════════ 2007 — session normale ════════════════════
_add("bac-c-2007-sn-math-ex1", CPLX, r"""
**Exercice 1 (4 points)**

Le plan est muni d'un repère orthonormé direct. On considère le triangle direct $ABC$ d'angles aigus et de centre de gravité $G$. On construit les trois segments $[AA']$, $[BB']$ et $[CC']$ tels que :

$AA' = BC$ et $(\overrightarrow{BC}, \overrightarrow{AA'}) = \dfrac{\pi}{2}\ [2\pi]$ ; $\quad [1]$

$BB' = CA$ et $(\overrightarrow{CA}, \overrightarrow{BB'}) = \dfrac{\pi}{2}\ [2\pi]$ ; $\quad [2]$

$CC' = AB$ et $(\overrightarrow{AB}, \overrightarrow{CC'}) = \dfrac{\pi}{2}\ [2\pi]$. $\quad [3]$

On note $a$, $b$, $c$, $a'$, $b'$ et $c'$ les affixes respectives des points $A$, $B$, $C$, $A'$, $B'$ et $C'$. On considère la rotation vectorielle $\varphi$ d'angle $-\dfrac{\pi}{2}$. (Une figure accompagne le sujet ; elle n'est pas reproduite ici.)

L'objectif de cet exercice est l'étude de la configuration précédente en utilisant deux méthodes.

**A)** Dans cette partie on se propose de démontrer, par deux méthodes, que les triangles $ABC$ et $A'B'C'$ ont le même centre de gravité.

**1. Méthode 1 : utilisation des nombres complexes**

**a)** Montrer que : $a' = a - ib + ic$.

**b)** Écrire $b'$ et $c'$ en fonction de $a$, $b$ et $c$.

**c)** En déduire que les triangles $ABC$ et $A'B'C'$ ont le même centre de gravité.

**2. Méthode 2 : utilisation d'une rotation vectorielle**

**a)** Vérifier que $\varphi\left(\overrightarrow{AA'} + \overrightarrow{BB'} + \overrightarrow{CC'}\right) = \vec{0}$.

**b)** En déduire que $\overrightarrow{GA'} + \overrightarrow{GB'} + \overrightarrow{GC'} = \vec{0}$.

**c)** En déduire que les triangles $ABC$ et $A'B'C'$ ont le même centre de gravité.

**B)** L'objectif de cette partie est de construire le triangle $ABC$ connaissant le triangle $A'B'C'$.

**1. Méthode 1 : utilisation des nombres complexes**

**a)** Démontrer que $\dfrac{c - b'}{c - a'} = i$ ; en déduire la nature du triangle $A'B'C$.

**b)** En déduire les deux résultats similaires au résultat précédent.

**2. Méthode 2 : utilisation d'une rotation vectorielle**

**a)** Démontrer que $\varphi\left(\overrightarrow{CB'}\right) = \overrightarrow{CA'}$ ; en déduire la nature du triangle $A'B'C$.

**b)** Donner les résultats similaires au résultat précédent.

**3.** Construire, en le justifiant, le triangle $ABC$ à partir d'un triangle $A'B'C'$ donné d'angles aigus.
""", chapitres=[SIM])

_add("bac-c-2007-sn-math-ex2", SIM, r"""
**Exercice 2 (5 points)**

Dans le plan orienté, on considère le losange direct $ABCD$ de centre $I$ tel que $IB = 2IC = 2a$. On désigne par $\Gamma_1$ le cercle de centre $C$ et de rayon $CI = a$ et par $\Gamma_2$ le cercle de centre $B$ et de rayon $BI = 2a$.

**1. a)** Faire une figure (on pourra prendre $(BD)$ horizontale).

**b)** Placer sur la figure précédente les points $E$ et $F$ tels que : $\overrightarrow{EB} + 2\overrightarrow{EC} = \vec{0}$ et $\overrightarrow{FB} - 2\overrightarrow{FC} = \vec{0}$.

**2.** On considère l'ensemble $\Gamma_3$ des points $M$ du plan tels que : $\dfrac{MB}{MC} = 2$.

**a)** Vérifier que les points $I$, $E$ et $F$ appartiennent à $\Gamma_3$.

**b)** Déterminer puis construire l'ensemble $\Gamma_3$.

**3.** Montrer qu'il existe une unique rotation $r$ qui transforme $C$ en $B$ et $A$ en $I$. Déterminer l'angle et le centre $\Omega$ de cette rotation. Placer $\Omega$ sur la figure.

**4. a)** Montrer qu'il existe une unique similitude $s$ qui transforme $C$ en $B$ et $A$ en $D$.

**b)** Montrer que $s(I) = I$.

**c)** Donner les éléments caractéristiques de $s$.

**d)** Montrer que $s(\Gamma_1) = \Gamma_2$.

**5.** On pose $f = h \circ r$, où $h$ est l'homothétie de centre $B$ et de rapport $2$, et $r$ la rotation définie en 3).

**a)** Montrer que $f = s$.

**b)** Donner la forme réduite de $s$.

**6.** Soit $s'$ une similitude directe qui transforme $\Gamma_1$ en $\Gamma_2$.

**a)** Montrer que toutes les similitudes $s'$ ont le même rapport $k'$ que l'on déterminera.

**b)** Déterminer le lieu géométrique des centres des similitudes $s'$.

**c)** Dans le cas où $s'$ est une homothétie, donner les positions possibles du centre et les valeurs du rapport de cette homothétie.
""")

_add("bac-c-2007-sn-math-ex3", FN, r"""
**Problème (11 points)**

**Partie A**

Soit $f$ la fonction de variable réelle $x$ définie par : $f(x) = \ln\left|\dfrac{x}{x - 1}\right|$ ; $x \in \mathbb{R} \setminus \{0 ; 1\}$. Soit $C$ sa courbe représentative dans un repère orthonormé direct $(O ; \vec{\imath}, \vec{\jmath})$ d'unité $2$ cm.

**1. a)** Calculer $\displaystyle\lim_{x \to 0} f(x)$, $\displaystyle\lim_{x \to 1} f(x)$, $\displaystyle\lim_{x \to -\infty} f(x)$ et $\displaystyle\lim_{x \to +\infty} f(x)$. Interpréter graphiquement ces limites.

**b)** Déterminer $f'(x)$ où $f'$ est la fonction dérivée de $f$.

**c)** Dresser le tableau de variation de $f$.

**2. a)** Pour tout $x$ appartenant à $\mathbb{R} \setminus \{0 ; 1\}$, montrer que $f(x) + f(1 - x) = 0$. Interpréter ce résultat.

**b)** Tracer $C$ dans le repère $(O ; \vec{\imath}, \vec{\jmath})$.

**3.** Pour $k \in \mathbb{R}^*$ on définit, sur $\mathbb{R} \setminus \{0 ; 1\}$, la fonction $f_k$ par : $f_k(x) = \ln\left|\dfrac{kx}{x - 1}\right|$. Soit $C_k$ sa courbe représentative dans un repère orthonormé $(O ; \vec{\imath}, \vec{\jmath})$ d'unité $2$ cm.

**a)** Montrer que le point $\Omega\left(\dfrac{1}{2} ; \ln|k|\right)$ est un centre de symétrie de $C_k$.

**b)** Montrer que $C_k$ est l'image de $C$ par une transformation simple que l'on déterminera.

**c)** Que peut-on dire des courbes $C_k$ et $C_{-k}$ ?

**d)** En déduire que si $|k| \neq |k'|$, alors $C_k$ et $C_{k'}$ n'ont pas de points communs.

**e)** Dresser, en utilisant 1), le tableau de variation de la fonction $f_e$ (le cas où $k = e$), et construire sa courbe.

**4.** Soit $h$ la restriction de $f$ sur l'intervalle $I = ]0 ; 1[$, ce qui signifie que $h(x) = \ln\left(\dfrac{x}{1 - x}\right)$.

**a)** Montrer que $h$ est une bijection de $I$ sur un intervalle $J$ que l'on déterminera.

**b)** Soit $h^{-1}$ la fonction réciproque de $h$. Dresser le tableau de variation de $h^{-1}$. Expliciter $h^{-1}(x)$.

**c)** Montrer que l'équation $h(x) = x$ admet une unique solution $\alpha$. Vérifier que $0{,}5 < \alpha < 1$.

**Partie B**

Soit $g$ la fonction de variable réelle $x$ définie par : $g(x) = \dfrac{e^x}{e^x + 1}$ ; $x \in \mathbb{R}$.

**1. a)** Donner l'expression de $h \circ g(x)$, pour tout réel $x$, où $h$ est la fonction définie au A 4). Interpréter.

**b)** Déterminer $g'(x)$ où $g'$ est la fonction dérivée de $g$, puis déterminer les réels $a$ et $b$ tels que : $\forall x \in \mathbb{R}$, $g'(x) = a\dfrac{e^x}{e^x + 1} + b\left(\dfrac{e^x}{e^x + 1}\right)^2$.

**c)** Vérifier que : $\forall x \in \mathbb{R}$, $g''(x) = g'(x) - 2g(x)g'(x)$.

**2.** Pour tout entier naturel non nul, on pose $I_n = \displaystyle\int_0^\alpha g^n(t)\,dt$ où $\alpha$ est le réel trouvé en A.4.c).

**a)** Calculer $I_1$.

**b)** Montrer que : $\forall n \in \mathbb{N}^*$, on a $I_{n+1} - I_n = \dfrac{1}{n}\left(\dfrac{1}{2^n} - \alpha^n\right)$.

**c)** Montrer que la suite $(I_n)$ est décroissante et positive ; que peut-on en déduire ?

**3. a)** Montrer que : $\forall n \in \mathbb{N}^*$, $\dfrac{\alpha}{2^n} \leq I_n \leq \alpha^{n+1}$.

**b)** En déduire : $\displaystyle\lim_{n \to +\infty} I_n$.

**4. a)** Montrer que : $I_n = -\ln\big(2(1 - \alpha)\big) + \displaystyle\sum_{k=1}^{n-1} \dfrac{1}{k}\left(\dfrac{1}{2^k} - \alpha^k\right)$.

**b)** En déduire : $\displaystyle\lim_{n \to +\infty} \sum_{k=1}^{n-1} \dfrac{1}{k}\left(\dfrac{1}{2^k} - \alpha^k\right)$.
""", chapitres=[IN, "Suites numériques"], note="$g^n$ désigne la puissance $n$-ième de $g$ (et non une dérivée), d'après 2.b).")


# ════════════════════ 2007 — session complémentaire ════════════════════
_add("bac-c-2007-sc-math-ex1", SIM, r"""
**Exercice 1 (4 points)**

Dans le plan orienté $P$, on considère le carré direct $ABCD$ de centre $O$ et de côté $a$ $(a > 0)$. On note $E$ le symétrique de $C$ par rapport à $D$.

**1. a)** Construire le carré puis déterminer l'ensemble des points $M$ du plan $P$ dans chacun des cas suivants :

$M \in \Gamma_1 \iff \left\|\overrightarrow{MA} - \overrightarrow{MB} + \overrightarrow{MC}\right\| = a$ ;

$M \in \Gamma_2 \iff MA^2 - MB^2 + MC^2 = a^2$ ;

$M \in \Gamma_3 \iff \left(\overrightarrow{MA} - \overrightarrow{MB} - \overrightarrow{MD}\right) \cdot \left(2\overrightarrow{MA} - 2\overrightarrow{MB} + \overrightarrow{MC}\right) = 0$ ;

$M \in \Gamma_4 \iff \left\|\overrightarrow{MA} - \overrightarrow{MB} - \overrightarrow{ME}\right\| = \left\|\overrightarrow{MD} - \overrightarrow{MC}\right\|$.

**b)** Quel constat peut-on faire à propos de ces quatre ensembles ?

**2.** Pour tout réel $k$, on définit l'application $f_k$ du plan $P$ dans lui-même qui à tout point $M$ du plan associe le point $M'$ tel que : $\overrightarrow{MM'} = \overrightarrow{MA} - \overrightarrow{MB} + (1 - k)\overrightarrow{MC}$.

**a)** Pour quelles valeurs de $k$ l'application $f_k$ est-elle une translation ? Déterminer alors son vecteur.

**b)** On suppose que $k \in \mathbb{R}^* \setminus \{1\}$. Montrer que $f_k$ admet un unique point invariant $\Omega_k$. Reconnaître alors $f_k$ et donner ses éléments caractéristiques.

**c)** Déterminer et construire le lieu géométrique des points $\Omega_k$ lorsque $k$ décrit $\mathbb{R}^* \setminus \{1\}$.

**d)** Pour $k = \dfrac{1}{2}$, déterminer et construire le lieu géométrique du point $G$, centre de gravité du triangle $DMM'$, lorsque $M$ décrit le cercle $\Gamma$ de diamètre $[CE]$.
""", note="Le début de 2.b) (« Reconnaître alors $f_k$ ») et de 2.c) (« Déterminer ») est très pâle sur le scan ; lu d'après la fin de la phrase.")

_add("bac-c-2007-sc-math-ex2", SIM, r"""
**Exercice 2 (6 points)**

Dans le plan orienté, on considère le carré direct $ABCD$ de centre $O$ et de côté $a$ $(a > 0)$. $I$, $J$, $K$ et $L$ sont les milieux respectifs des côtés $[AB]$, $[BC]$, $[CD]$ et $[DA]$.

**1. a)** Faire une figure (on pourra prendre $(AB)$ horizontale).

**b)** Montrer qu'il existe une unique rotation $r$ qui transforme $A$ en $O$ et $I$ en $K$.

**c)** Déterminer l'angle et le centre de cette rotation.

**2. a)** Vérifier que $r = S_{(OJ)} \circ S_{(LI)} = S_{(DA)} \circ S_{(LK)}$.

**b)** En déduire la nature et les éléments caractéristiques de $g$ telle que : $g = S_{(OJ)} \circ S_{(LI)} \circ S_{(LK)}$.

**3. a)** Montrer qu'il existe une unique similitude directe $s_1$ qui transforme $O$ en $I$ et $C$ en $B$.

**b)** Déterminer le rapport et l'angle de $s_1$.

**c)** Vérifier que : $s_1(A) = A$.

**4.** Soit $s_2$ la similitude directe qui transforme $A$ en $O$ et $B$ en $D$.

**a)** Déterminer le rapport et l'angle de $s_2$.

**b)** Montrer que le centre $T$ de $s_2$ appartient au cercle $(C_1)$ de centre $C$ et de rayon $CD$ et au cercle $(C_2)$ de diamètre $[AB]$. Placer $T$.

**5.** On pose $h = s_2 \circ s_1^{-1}$ ; pour tout point $M$ du plan on pose $s_1(M) = M'$ et $s_2(M) = M''$.

**a)** En utilisant $h$, montrer que le milieu $F$ du segment $[M'M'']$ est un point fixe que l'on déterminera. En déduire que le quadrilatère $AM'OM''$ est un parallélogramme.

**b)** Montrer que $s_2(O) = L$.

**c)** En déduire que les points $A$, $F$, $T$ et $L$ sont cocycliques.

**6. a)** Déterminer la position des points $M'$ et $M''$ dans chacun des cas suivants : $M = A$, $M = F$, $M = T$ et $M = L$.

**b)** On suppose que $M$ est distinct des points $A$, $L$, $F$ et $T$. Montrer que $(\overrightarrow{MM'}, \overrightarrow{MF}) = -\dfrac{\pi}{4} + (\overrightarrow{MA}, \overrightarrow{MF})\ [\pi]$.

**c)** En déduire l'ensemble $\Gamma$ des points $M$ du plan tels que les points $M$, $M'$ et $M''$ soient alignés. Tracer $\Gamma$.
""")

_add("bac-c-2007-sc-math-ex3", FN, r"""
**Problème (10 points)**

**Partie A (5 points)**

Pour tout entier naturel $n$ on définit la fonction $f_n$ sur $\mathbb{R}_+^*$ par : $f_n(x) = x - n\ln x$. Soit $C_n$ sa courbe représentative dans un repère orthonormé direct $(O ; \vec{\imath}, \vec{\jmath})$ d'unité $2$ cm.

**1.** Dans cette question on suppose que $n = 1$, et pour tout $x$ de $\mathbb{R}_+^*$ on a : $f_1(x) = x - \ln x$.

**a)** Calculer $\displaystyle\lim_{x \to 0^+} f_1(x)$. Donner une interprétation graphique.

**b)** Calculer $\displaystyle\lim_{x \to +\infty} f_1(x)$ ; $\displaystyle\lim_{x \to +\infty} \dfrac{f_1(x)}{x}$ ; $\displaystyle\lim_{x \to +\infty} \big(f_1(x) - x\big)$. Donner une interprétation graphique.

**c)** Dresser le tableau de variation de $f_1$.

**d)** Tracer $C_1$ dans le repère $(O ; \vec{\imath}, \vec{\jmath})$.

**2.** Dans cette question, on suppose que $n \geq 1$.

**a)** Dresser le tableau de variation de $f_n$.

**b)** Déterminer les points communs à toutes les courbes $C_n$, puis étudier les positions relatives de $C_n$ et $C_{n+1}$.

**c)** Montrer que les tangentes aux courbes $C_n$ aux points d'abscisse $x_0 = e$ passent par un point commun que l'on déterminera.

**3.** On considère les points $M_0$, $M_1$ et $M_n$, de même abscisse $x$, et appartenant respectivement aux courbes $C_0$, $C_1$ et $C_n$.

**a)** Vérifier que pour tout $x > 0$ on a : $f_n(x) - f_0(x) = n\big(f_1(x) - f_0(x)\big)$.

**b)** En déduire que : $\overrightarrow{M_0M_n} = n\overrightarrow{M_0M_1}$.

**c)** Tracer $C_0$ dans le repère précédent et donner une méthode géométrique simple pour la construction de $C_n$, point par point, à partir de $C_0$ et $C_1$. Construire alors la courbe $C_2$ dans ce repère.

**Partie B (5 points)**

Soit $g$ la fonction de variable réelle $x$ définie par : $g(x) = \dfrac{f_0(x)}{f_1(x)} = \dfrac{x}{x - \ln x}$ pour $x > 0$, et $g(0) = 0$. Soit $\Gamma$ la courbe de $g$ dans un nouveau repère orthonormé $(O ; \vec{\imath}, \vec{\jmath})$.

**1. a)** Déduire de A.1.c) que le domaine de définition de $g$ est $D_g = [0 ; +\infty[$.

**b)** Montrer que la fonction $g$ est continue sur $D_g$.

**2. a)** Calculer $\displaystyle\lim_{x \to +\infty} g(x)$. Donner une interprétation graphique.

**b)** Calculer $\displaystyle\lim_{x \to 0^+} \dfrac{g(x)}{x}$. Donner une interprétation graphique.

**3. a)** Calculer $g'(x)$ pour $x > 0$.

**b)** Dresser le tableau de variation de $g$ puis construire sa courbe $\Gamma$.

**4.** À partir d'un encadrement de $g(x)$ sur l'intervalle $[1 ; e]$, démontrer que : $\forall x \in [1 ; e]$ on a $0 \leq \dfrac{\ln x}{x} \leq \dfrac{1}{e}$.

**5.** Pour tout entier naturel $n$, on définit la suite numérique $(U_n)$ par : $U_n = \displaystyle\int_1^e \left(\dfrac{\ln x}{x}\right)^n dx$ pour $n > 0$ ; et $U_0 = \displaystyle\int_1^e dx$.

**a)** Calculer $U_0$ et $U_1$.

**b)** Montrer que $(U_n)$ est positive et décroissante. Que peut-on en conclure ?

**c)** Montrer que pour tout entier naturel $n > 1$ on a : $0 \leq U_n \leq \dfrac{e - 1}{e^n}$. En déduire $\displaystyle\lim_{n \to +\infty} U_n$.

**6)** On pose $I = \displaystyle\int_1^e g(x)\,dx = \int_1^e \dfrac{x}{x - \ln x}\,dx$ et pour tout entier naturel $n$ : $S_n = U_0 + U_1 + \cdots + U_n$.

**a)** Montrer que : $S_n = \displaystyle\int_1^e \dfrac{1 - \left(\frac{\ln x}{x}\right)^{n+1}}{1 - \frac{\ln x}{x}}\,dx$.

**b)** Montrer que : $I - S_n = \displaystyle\int_1^e \dfrac{x}{x - \ln x}\left(\dfrac{\ln x}{x}\right)^{n+1} dx$.

**c)** En utilisant B.4), montrer que : $0 \leq I - S_n \leq \dfrac{1}{e^{n-1}}$. En déduire que : $\displaystyle\lim_{n \to +\infty} S_n = I$.

**d)** Montrer que : $S_n \leq I \leq S_n + \dfrac{1}{e^{n-1}}$.

**e)** Pour quelles valeurs de $n$, $S_n$ est-il une valeur approchée de $I$ à $10^{-2}$ près ?
""", chapitres=[IN, "Suites numériques"],
     note="Scan pâle, deux passages relus à la loupe. En A.1.a), l'indice de la limite est très effacé ; on en voit la trace « $x \\to 0^+$ », et c'est la seule borne de $]0 ; +\\infty[$ que 1.b) ne traite pas. En B.6.c), l'exposant de $e$ est effacé ; « $n+1$ » rendrait l'inégalité fausse (pour $n = 0$, $I - S_0 \\approx 0{,}74 > e^{-1}$), seul « $n-1$ » est juste, et c'est la borne imprimée lisiblement en 6.d).")


# ════════════════════ 2008 — session normale ════════════════════
_add("bac-c-2008-sn-math-ex1", FN, r"""
**Exercice 1 (3 points)**

Soit la fonction $f$ définie sur $\mathbb{R}$ par : $f(x) = x + \dfrac{1}{e^x + 1}$. On note $(C)$ sa courbe représentative dans un repère orthonormé $(O ; \vec{\imath}, \vec{\jmath})$ d'unité $2$ cm.

**1. a)** Dresser le tableau de variation de $f$.

**b)** Démontrer que $f$ réalise une bijection de $\mathbb{R}$ sur un intervalle $J$ que l'on déterminera.

**2.** Démontrer et interpréter géométriquement chacune des relations suivantes :

**a)** $\displaystyle\lim_{x \to -\infty} \big(f(x) - (x + 1)\big) = 0$ ;

**b)** $\displaystyle\lim_{x \to +\infty} \big(f(x) - x\big) = 0$ ;

**c)** $\forall x \in \mathbb{R}$ ; $x \leq f(x) \leq x + 1$ ;

**d)** $\forall x \in \mathbb{R}$ ; $f(-x) + f(x) = 1$ ;

**e)** $f(-0{,}7) \times f(-0{,}6) < 0$.

**3.** Construire la courbe $(C)$.
""")

_add("bac-c-2008-sn-math-ex2", IN, r"""
**Exercice 2 (3 points)**

Pour tout entier naturel $n \in \mathbb{N}^*$ on pose : $U_n = \displaystyle\int_1^e x^3(\ln x)^n\,dx$.

**1. a)** Démontrer en utilisant une intégration par parties que : $U_1 = \dfrac{3e^4 + 1}{16}$.

**b)** Montrer que la suite $(U_n)$ est décroissante et positive. Que peut-on en déduire ?

**2. a)** Montrer, en utilisant une intégration par parties, que pour tout $n \geq 2$ on a : $4U_n + nU_{n-1} = e^4$.

**b)** En déduire le calcul de $U_2$ et $U_3$.

**3. a)** Démontrer que pour tout entier $n \in \mathbb{N}^*$ on a : $\dfrac{e^4}{n + 5} \leq U_n \leq \dfrac{e^4}{n + 4}$.

**b)** En déduire $\displaystyle\lim_{n \to +\infty} U_n$ et $\displaystyle\lim_{n \to +\infty} (nU_n)$.
""", chapitres=["Suites numériques"])

_add("bac-c-2008-sn-math-ex3", CPLX, r"""
**Exercice 3 (4 points)**

Dans l'ensemble des nombres complexes $\mathbb{C}$, on pose : $P(z) = z^3 - (5 + 6i)z^2 + (-4 + 14i)z + 8 - 8i$.

**1. a)** Calculer $P(1)$.

**b)** Résoudre l'équation $P(z) = 0$.

**2.** Dans le plan complexe muni d'un repère orthonormé direct $(O ; \vec{u}, \vec{v})$, on considère quatre points $A$, $B$, $C$ et $G$ tels que : $z_A = 2i$, $z_B = 1$, $G = \operatorname{bar}\{(A, 2), (B, -2), (C, -1)\}$ et $z_G = 6$.

**a)** Calculer l'affixe $z_C$ du point $C$ et montrer que le triangle $ABC$ est rectangle en $A$. Placer les points $A$, $B$, $C$ et $G$ sur la figure.

**b)** Déterminer puis construire les deux ensembles $\Gamma_1$ et $\Gamma_2$ des points $M$ du plan définis par :

$$M \in \Gamma_1 \iff 2MA^2 - 2MB^2 - MC^2 = -10$$

$$M \in \Gamma_2 \iff MA^2 - MB^2 = -5.$$

**c)** Que peut-on dire à propos de la position relative des deux ensembles $\Gamma_1$ et $\Gamma_2$ ?
""")

_add("bac-c-2008-sn-math-ex4", FN, r"""
**Exercice 4 (4 points)**

**1)** On considère la fonction $u$ définie sur $]1 ; +\infty[$ par : $u(x) = \dfrac{1}{\ln x}$. Dresser le tableau de variation de $u$.

**2)** On considère la fonction $f$ définie sur $]1 ; +\infty[$ par : $f(x) = e^{u(x)} = e^{\frac{1}{\ln x}}$. Démontrer que $f$ est strictement décroissante sur $]1 ; +\infty[$ et dresser son tableau de variation.

**3)** Pour tout entier naturel $n \in \mathbb{N}^*$ on pose : $F_n(x) = \displaystyle\int_x^{x+n} f(t)\,dt = \int_x^{x+n} e^{\frac{1}{\ln t}}\,dt$ où $x \in ]1 ; +\infty[$.

**a)** Montrer que : $\forall x \in ]1 ; +\infty[$ ; $nf(x + n) \leq F_n(x) \leq nf(x)$. En déduire $\displaystyle\lim_{x \to +\infty} F_n(x)$.

**b)** Montrer que : $\forall x > 0$ ; $e^x > 1 + x$. En déduire que : $\forall t > 1$ ; $0 < \ln t < t - 1$.

**c)** Montrer que : $\forall x \in ]1 ; +\infty[$ ; $F_n(x) - n > \ln\left(\dfrac{x + n - 1}{x - 1}\right)$. En déduire $\displaystyle\lim_{x \to 1^+} F_n(x)$.

**d)** Dresser le tableau de variation de $F_n$.

**e)** Tracer une allure de la courbe représentative de la fonction $F_1$ dans un repère orthonormé $(O ; \vec{\imath}, \vec{\jmath})$ (cas $n = 1$).
""", chapitres=[IN])

_add("bac-c-2008-sn-math-ex5", SIM, r"""
**Exercice 5 (6 points)**

Dans le plan orienté, on considère un triangle $ABE$ direct rectangle et isocèle en $A$. Soient $F$ et $G$ les points tels que le quadrilatère $AEFG$ soit un carré direct. Les points $I$, $O$ et $C$ sont les milieux respectifs des segments $[AB]$, $[BE]$ et $[EA]$. Le point $J$ est le symétrique de $I$ par rapport à $O$.

**1. a)** Faire une figure illustrant les données précédentes (on pourra prendre $(AB)$ horizontale).

**b)** Démontrer qu'il existe une unique rotation $r$ qui transforme $A$ en $B$ et $E$ en $A$.

**c)** Déterminer l'angle et le centre de $r$.

**d)** Déterminer $r(J)$.

**2. a)** Démontrer qu'il existe une unique similitude directe $s$ qui transforme $C$ en $A$ et $A$ en $B$.

**b)** Déterminer l'angle et le rapport de $s$.

**c)** Montrer que $s(E) = G$ et déterminer l'image du carré $COJE$ par la similitude directe $s$.

**3)** Soit $\Omega$ le centre de la similitude $s$.

**a)** Montrer que le point $\Omega$ appartient aux cercles de diamètres $[JF]$, $[EG]$, $[CA]$ et $[AB]$.

**b)** Démontrer que les deux cercles de diamètres $[JF]$ et $[AB]$ sont tangents en $\Omega$.

**4.** On considère les deux cercles $\Gamma$ et $\Gamma'$ passant par $\Omega$ et de centres respectifs $A$ et $B$. Soit $D$ l'intersection de ces deux cercles autre que $\Omega$.

**a)** Démontrer que $s(\Gamma) = \Gamma'$. En déduire que les points $\Omega$, $A$, $B$ et $D$ sont cocycliques.

**b)** Soit $M$ un point de $\Gamma$ distinct de $\Omega$ et de $D$. On pose $s(M) = M'$. Démontrer que les points $M$, $M'$ et $D$ sont alignés.
""")


# ════════════════════ 2008 — session complémentaire ════════════════════
_add("bac-c-2008-sc-math-ex1", CPLX, r"""
**Exercice 1 (4 points)**

Dans l'ensemble des nombres complexes $\mathbb{C}$, on pose : $P(z) = z^3 - (4 + 8i)z^2 + (-16 + 20i)z + 24 + 8i$.

**1. a)** Calculer $P(2i)$.

**b)** Déterminer les complexes $\alpha$ et $\beta$ tels que pour tout complexe $z$ on a : $P(z) = (z - 2i)(z^2 + \alpha z + \beta)$ puis résoudre l'équation $P(z) = 0$.

**2)** Dans le plan complexe muni d'un repère orthonormé $(O ; \vec{u}, \vec{v})$, on considère les points $A$ et $B$ d'affixes respectives $z_A = 2 + 2i$ et $z_B = 2i$ et le cercle $\Gamma$ de diamètre $[OA]$. Soit $M$ un point variable appartenant au cercle $\Gamma$ et distinct des points $O$ et $A$. On considère les deux triangles $AEM$ et $OMF$ directs, isocèles et rectangles respectivement en $A$ et en $O$. On désigne par $G$ le centre de gravité du triangle $OAM$ et on appelle $e$, $f$, $g$ et $m$ les affixes respectives des points $E$, $F$, $G$ et $M$.

**a)** Construire une figure et démontrer que, quel que soit le point $M$ choisi sur le cercle $\Gamma$, on a $|m - 1 - i| = \sqrt{2}$.

**b)** Écrire en fonction de $m$ chacun des nombres complexes $e$, $f$ et $g$.

**c)** Démontrer que le milieu $H$ du segment $[EF]$ est un point de $\Gamma$ indépendant de la position du point $M$ sur $\Gamma$.

**d)** Déterminer et représenter les lieux géométriques des points $E$, $F$ et $G$ lorsque $M$ décrit $\Gamma$.

**e)** Préciser la position de $M$ pour laquelle la droite $(EF)$ est tangente au cercle $\Gamma$. Déterminer alors l'affixe du point $E$.
""")

_add("bac-c-2008-sc-math-ex2", IN, r"""
**Exercice 2 (4 points)**

**1.** Soit $(U_n)$ la suite définie par : $U_0 = \displaystyle\int_0^1 \dfrac{1}{1 + x^2}\,dx$ et $U_n = \displaystyle\int_0^1 \dfrac{x^{2n}}{1 + x^2}\,dx$, $n \in \mathbb{N}^*$.

**a)** En posant $x = \tan t$, où $t \in \left[0 ; \dfrac{\pi}{2}\right[$, montrer que $U_0 = \dfrac{\pi}{4}$.

**b)** Montrer que $(U_n)$ est positive et décroissante ; en déduire qu'elle est convergente.

**c)** Montrer que pour tout entier naturel $n$ on a : $U_{n+1} + U_n = \dfrac{1}{2n + 1}$ ; en déduire $U_1$ et $U_2$.

**d)** Donner un encadrement de $U_n$ qui permet de calculer la limite de $U_n$ puis calculer $\displaystyle\lim_{n \to +\infty} U_n$.

**2.** Soit $(V_n)$ la suite définie par : $V_0 = \displaystyle\int_0^1 \ln(1 + x^2)\,dx$ et $V_n = \displaystyle\int_0^1 (2n + 1)x^{2n}\ln(1 + x^2)\,dx$, $n \in \mathbb{N}^*$.

**a)** En utilisant une intégration par parties démontrer que pour tout entier naturel $n \geq 0$ on a : $V_n = \ln 2 - 2U_{n+1}$.

**b)** En déduire la valeur exacte de $\displaystyle\int_0^1 \ln(x^2 + 1)\,dx$.

**c)** Déduire de ce qui précède les variations de $(V_n)$ et la valeur de $\displaystyle\lim_{n \to +\infty} V_n$.
""", chapitres=["Suites numériques"])

_add("bac-c-2008-sc-math-ex3", FN, r"""
**Exercice 3 (4 points)**

**1.** Soit $f$ la fonction numérique définie sur $\mathbb{R}_+^*$ par $f(x) = \dfrac{\ln x}{x^2}$. Dresser le tableau de variation de $f$ et tracer sa courbe représentative dans un repère orthonormé $(O ; \vec{\imath}, \vec{\jmath})$.

**2.** Soit $f_k$ la fonction numérique définie sur $\mathbb{R}_+^*$ par $f_k(x) = \dfrac{\ln x}{x^2} - kx$ où $k$ est un paramètre réel, $k \in [0 ; 1]$, et soit $(C_k)$ sa courbe représentative dans le repère $(O ; \vec{\imath}, \vec{\jmath})$.

**a)** Calculer $\displaystyle\lim_{x \to +\infty} f_k(x)$ et $\displaystyle\lim_{x \to 0^+} f_k(x)$. En déduire les équations des asymptotes éventuelles à $(C_k)$.

**b)** Montrer que l'équation $1 - kx^3 - 2\ln x = 0$ admet, dans $\mathbb{R}_+^*$, une unique solution $\alpha_k$ et que $1 \leq \alpha_k \leq \sqrt{e}$.

**c)** Calculer $f_k'(x)$ et dresser le tableau de variation de $f_k$.

**3. a)** Étudier la position relative des courbes $(C_k)$ et $(C_{k'})$ où $k$ et $k'$ sont deux réels avec $0 \leq k < k' \leq 1$.

**b)** Sur la figure du sujet (non reproduite ici) on a représenté les courbes $(C_k)$ pour $k \in \{0 ; 0{,}2 ; 0{,}4 ; 0{,}6 ; 0{,}8 ; 1\}$, nommées $(E)$, $(F)$, $(G)$, $(H)$, $(I)$ et $(J)$. Reconnaître celle qui représente $(C_0)$, $(C_{0,2})$ et $(C_{0,8})$.

**4.** Soit $M_k$ le point de $(C_k)$ en lequel la tangente est horizontale. Les points $M_k$ sont situés sur la courbe $(\Gamma)$ (voir la figure du sujet) ; donner une équation cartésienne de $(\Gamma)$.
""", note="La figure du sujet n'est pas reproduite. Ce qu'elle montre, pour $x$ entre $0$ et environ $5$ : six courbes nommées, de haut en bas, $(E)$, $(F)$, $(G)$, $(H)$, $(I)$ et $(J)$ ; $(E)$ est la seule qui coupe l'axe des abscisses au voisinage de $x = 1$ et reste proche de cet axe ensuite, les autres descendent d'autant plus vite qu'elles sont basses ; la courbe $(\\Gamma)$ passe par le sommet de chacune. En 3.b), le dernier indice est imprimé en très petit : lu 0,8.")

_add("bac-c-2008-sc-math-ex4", SIM, r"""
**Exercice 4 (4 points)**

Dans le plan orienté on considère un carré $ABCD$ de sens direct de côté $a$ $(a > 0)$. Les points $E$, $F$, $G$ et $H$ sont définis respectivement par : $\overrightarrow{AE} = \dfrac{1}{3}\overrightarrow{AB}$, $\overrightarrow{BF} = \dfrac{1}{3}\overrightarrow{BC}$, $\overrightarrow{CG} = \dfrac{1}{3}\overrightarrow{CD}$ et $\overrightarrow{DH} = \dfrac{1}{3}\overrightarrow{DA}$.

**1.** Faire une figure que l'on complétera au fur et à mesure (on prendra $(AB)$ horizontale).

**2. a)** Montrer qu'il existe une unique rotation $r$ telle que $r(A) = B$ et $r(E) = F$.

**b)** Déterminer un angle et le centre de la rotation $r$.

**c)** Montrer que $EFGH$ est un carré et calculer son aire en fonction de $a$.

**3.** Soit $s$ la similitude directe de centre $O$ qui transforme $A$ en $E$.

**a)** Montrer que $s(B) = F$ puis déterminer $s(C)$ et $s(D)$.

**b)** Calculer le rapport de $s$.

**c)** Soit $\alpha$ une mesure de l'angle de $s$ ; déterminer la valeur exacte de $\cos\alpha$.

**4.** Soient $I$, $J$, $K$ et $L$ les points définis par : $I$ l'intersection des segments $[AG]$ et $[BH]$ ; $J$ l'intersection des segments $[BH]$ et $[CE]$ ; $K$ l'intersection des segments $[CE]$ et $[DF]$ ; $L$ l'intersection des segments $[DF]$ et $[AG]$.

**a)** Montrer que $IJKL$ est un carré.

**b)** Montrer que $K = \operatorname{bar}\{(D, 4) ; (F, 9)\} = \operatorname{bar}\{(C, 7) ; (E, 6)\}$.

**c)** En déduire l'aire du carré $IJKL$ en fonction de $a$.
""", note="Le sujet ne définit pas le point $O$ ; c'est le centre du carré $ABCD$ (centre de la rotation $r$ de la question 2).")

_add("bac-c-2008-sc-math-ex5", SIM, r"""
**Exercice 5 (4 points)**

Dans le plan orienté, on considère un triangle équilatéral $ABC$ direct de côté $a$ $(a > 0)$. Soient $D$ et $E$ les images respectives de $A$ et $B$ par la symétrie de centre $C$. Soit $I$ le milieu du segment $[BC]$.

**1.** Faire une figure (qui sera complétée au fur et à mesure) illustrant les données précédentes.

**2. a)** Démontrer qu'il existe une unique similitude directe $s_1$ de centre $B$ et qui transforme $D$ en $A$.

**b)** Déterminer l'angle et le rapport de $s_1$.

**c)** Soit $M$ un point de la droite $(DE)$ distinct de $D$ et de $E$. Déterminer le lieu géométrique du point $M'$ image de $M$ par $s_1$. Construire $M'$ à partir d'une position donnée de $M$ sur $(DE)$ puis démontrer que les points $M'$, $M$, $B$ et $E$ sont cocycliques quelle que soit la position de $M$ sur $(DE)$.

**3.** Soit $s_2$ la similitude directe qui transforme $I$ en $B$ et $E$ en $D$.

**a)** Déterminer l'angle et le rapport de $s_2$.

**b)** Déterminer le centre de $s_2$.

**4.** On pose $f = s_1 \circ s_2$.

**a)** Montrer que $f$ est une similitude directe puis donner son angle et son rapport.

**b)** Montrer que le centre de $f$ est le point d'intersection du cercle de diamètre $[BE]$ avec un deuxième cercle $\Gamma$ que l'on déterminera. Construire ce centre.
""")


# ════════════════════ 2009 — session normale ════════════════════
_add("bac-c-2009-sn-math-ex1", CPLX, r"""
**Exercice 1 (4 points)**

On considère le plan complexe muni d'un repère orthonormé $(O ; \vec{u}, \vec{v})$. Soit l'équation $E_\theta$ : $z^2 - 2(1 + i\sin\theta)z + 2i\sin\theta = 0$ avec $\theta \in [0 ; 2\pi]$.

**1. a)** Résoudre, dans l'ensemble des nombres complexes, chacune des équations $E_{\frac{\pi}{2}}$ et $E_\pi$.

**b)** Déterminer les solutions $z'$ et $z''$ de l'équation $E_\theta$ sachant que $\operatorname{Re} z' \geq \operatorname{Re} z''$ si $\cos\theta \geq 0$.

**2.** Soient $M'$ et $M''$ les points d'affixes respectives $z'$ et $z''$.

**a)** Démontrer que si $\theta$ décrit l'intervalle $[0 ; 2\pi]$ alors le lieu géométrique $\Gamma$ des points $M'$ et $M''$ est un cercle à déterminer.

**b)** Démontrer que si $M'$ et $M''$ sont distincts alors la droite $(M'M'')$ a une direction fixe indépendante de $\theta$.

**c)** Construire le cercle $\Gamma$ et placer les points $M'$ et $M''$ pour $\theta = \dfrac{\pi}{6}$.

**3.** Soit $G$ le point défini par : $G = \operatorname{bar}\{(M' ; 3), (M'' ; 2)\}$.

**a)** Déterminer l'affixe $z_G$ de $G$ en fonction de $\theta$.

**b)** Démontrer que si $\theta$ décrit $[0 ; 2\pi]$ alors le lieu géométrique $\Gamma'$ de $G$ est une ellipse dont on donnera une équation cartésienne.

**c)** Déterminer le centre et les sommets et calculer l'excentricité de l'ellipse $\Gamma'$. Construire $\Gamma'$ dans le repère précédent.
""", chapitres=["Coniques"])

_add("bac-c-2009-sn-math-ex2", FN, r"""
**Exercice 2 (4 points)**

On considère la fonction $f$ définie sur l'intervalle $]-1 ; +\infty[$ par : $f(x) = x^2\ln(x + 1)$. Soit $(C)$ sa courbe représentative dans un repère orthonormé $(O ; \vec{\imath}, \vec{\jmath})$ d'unité $2$ cm.

**1. a)** Calculer $f'(x)$ et montrer que la fonction $f$ est strictement croissante sur $]-1 ; +\infty[$.

**b)** Déterminer une équation de la tangente $T$ à la courbe $(C)$ au point d'abscisse $x_0 = 0$ et étudier leur position relative. Interpréter graphiquement.

**c)** Dresser le tableau de variation de $f$.

**2. a)** Démontrer que $f$ admet une fonction réciproque que l'on notera $g$. Soit $(C')$ sa courbe représentative dans le repère précédent.

**b)** Montrer que les courbes $(C)$ et $(C')$ se coupent en trois points dont un seul est d'abscisse strictement négative $\alpha$. Vérifier que : $-0{,}8 < \alpha < -0{,}7$.

**c)** Construire les courbes $(C)$ et $(C')$.

**3. a)** Déterminer les réels $a$, $b$, $c$ et $d$ tels que pour tout réel $x$ de $]-1 ; +\infty[$ : $\dfrac{x^3}{x + 1} = ax^2 + bx + c + \dfrac{d}{x + 1}$.

**b)** En utilisant une intégration par parties, calculer en fonction de $\alpha$, l'aire du domaine plan des points $M(x ; y)$ délimité par les courbes $(C)$ et $(C')$ où $\alpha \leq x \leq 0$.
""", chapitres=[IN])

_add("bac-c-2009-sn-math-ex3", FN, r"""
**Exercice 3 (5 points)**

À tout entier naturel $n \in \mathbb{N}^*$ on associe la fonction $f_n$ définie sur $\mathbb{R}$ par : $f_n(x) = x^ne^{-x}$. Soit $C_n$ la courbe représentative de $f_n$ dans un repère orthonormé $(O ; \vec{\imath}, \vec{\jmath})$.

**1. a)** Étudier les variations de la fonction $f_1$ telle que $f_1(x) = xe^{-x}$ et représenter sa courbe $C_1$.

**b)** Calculer l'aire du domaine délimité par $C_1$, l'axe des abscisses et les droites $x = 0$ et $x = 1$.

**2. a)** Démontrer que toutes les courbes $C_n$ passent par deux points fixes que l'on déterminera.

**b)** Étudier la position relative des courbes $C_n$ et $C_{n+1}$ en fonction de la parité de $n$.

**3.** Pour tout entier naturel non nul ($n \in \mathbb{N}^*$) on pose : $I_n = \displaystyle\int_0^1 f_n(x)\,dx$.

**a)** Vérifier que : $I_1 = 1 - 2e^{-1}$.

**b)** En utilisant une intégration par parties, démontrer que pour tout $n \in \mathbb{N}^*$ on a : $I_{n+1} = -e^{-1} + (n + 1)I_n$.

**c)** Démontrer que pour tout $n \in \mathbb{N}^*$ on a : $0 \leq I_n \leq \dfrac{1}{n + 1}$. En déduire $\displaystyle\lim_{n \to +\infty} I_n$.

**4.** Pour tout entier naturel non nul ($n \in \mathbb{N}^*$) on pose : $J_n = \dfrac{e}{n!}I_n$.

**a)** Démontrer que pour tout $n \in \mathbb{N}^*$ on a : $J_{n+1} - J_n = \dfrac{-1}{(n + 1)!}$.

**b)** En déduire que pour tout $n \in \mathbb{N}^*$ on a : $J_n = e - \left(\dfrac{1}{0!} + \dfrac{1}{1!} + \dfrac{1}{2!} + \cdots + \dfrac{1}{n!}\right)$.

**c)** Calculer $\displaystyle\lim_{n \to +\infty} J_n$. En déduire $\displaystyle\lim_{n \to +\infty} \left(\dfrac{1}{0!} + \dfrac{1}{1!} + \dfrac{1}{2!} + \cdots + \dfrac{1}{n!}\right)$.
""", chapitres=[IN, "Suites numériques"])

_add("bac-c-2009-sn-math-ex4", SIM, r"""
**Exercice 4 (7 points)**

Dans le plan orienté on considère quatre points deux à deux distincts $A$, $B$, $C$ et $D$ tels que : $AC = BD$, $(\overrightarrow{AC} ; \overrightarrow{BD}) = \dfrac{\pi}{2}\ [2\pi]$. Soient les points $M$ milieu de $[AC]$, $N$ milieu de $[BD]$ et $H$ le point d'intersection de $(AC)$ et $(BD)$. On considère les cercles $\Gamma_1$, $\Gamma_2$, $\Gamma_3$ et $\Gamma_4$ de diamètres respectifs $[AB]$, $[BC]$, $[CD]$ et $[DA]$ (on pourra s'aider de la figure jointe au sujet, non reproduite ici ; on ne demande pas de la reproduire).

**1. a)** Démontrer qu'il existe une unique rotation $r_1$ qui transforme $A$ en $B$ et $C$ en $D$. Préciser son angle et montrer que son centre $P$ appartient aux cercles $\Gamma_1$ et $\Gamma_3$.

**b)** Soit $r_2$ la rotation qui transforme $A$ en $D$ et $C$ en $B$. Préciser son angle et montrer que son centre $Q$ appartient aux cercles $\Gamma_2$ et $\Gamma_4$.

**c)** Démontrer que le quadrilatère $PMQN$ est un carré.

**2.** Soient $P_1$ et $P_2$ les points diamétralement opposés à $P$ respectivement sur les cercles $\Gamma_1$ et $\Gamma_3$. Soient $Q_1$ et $Q_2$ les points diamétralement opposés à $Q$ respectivement sur les cercles $\Gamma_2$ et $\Gamma_4$.

**a)** Démontrer qu'il existe une unique similitude directe $s_1$ qui transforme $A$ en $P_1$ et $C$ en $P_2$. Déterminer les éléments caractéristiques de cette similitude.

**b)** Déterminer $s_1(M)$ ; en déduire que les points $P_1$, $P_2$, $Q$ et $H$ sont alignés.

**3.** On considère la similitude directe $s_2$ de centre $Q$, de rapport $\dfrac{1}{\sqrt{2}}$ et d'angle $\dfrac{\pi}{4}$.

**a)** Déterminer les images des points $Q_1$, $Q_2$ et $P$ par $s_2$.

**b)** En déduire que les points $Q_1$, $Q_2$, $P$ et $H$ sont alignés.

**4.** On pose $\sigma = s_1 \circ s_2$.

**a)** Déterminer la nature et les éléments caractéristiques de $\sigma$.

**b)** Démontrer que : $P_1P_2 = Q_1Q_2$ et $(\overrightarrow{P_1P_2}, \overrightarrow{Q_1Q_2}) = \dfrac{\pi}{2}\ [2\pi]$.

**5.** Soit $r$ la rotation qui transforme $P_1$ en $Q_1$ et $P_2$ en $Q_2$.

**a)** Reconnaître le centre de la rotation $r$.

**b)** Démontrer la cocyclicité des points $M$, $H$, $P_2$ et $Q_2$.

**c)** Quelles sont les cocyclicités semblables que l'on peut remarquer ?

**d)** Démontrer que : $P_2A^2 + P_2C^2 = Q_2A^2 + Q_2C^2$.

**e)** Quelles sont les relations semblables que l'on peut remarquer ?
""")


# ════════════════════ 2009 — session complémentaire ════════════════════
_add("bac-c-2009-sc-math-ex1", CPLX, r"""
**Exercice 1 (4 points)**

Le plan complexe est muni d'un repère orthonormé $(O ; \vec{u}, \vec{v})$. Soit la transformation ponctuelle $f_\omega$ qui associe à tout point $M$ du plan d'affixe $z$ le point $M'$ d'affixe $z'$ tel que : $z' = \left(\dfrac{1}{2} + \omega i\right)z + 1 - 2\omega i$, $\omega \in \mathbb{C}$.

**1.** Reconnaître et caractériser la transformation $f_\omega$ pour les valeurs suivantes du nombre complexe $\omega$ :

**a)** $\omega = \dfrac{\sqrt{3}}{2}$ ; **b)** $\omega = -\dfrac{1}{2}i$ ; **c)** $\omega = 1 + \dfrac{1}{2}i$ ; **d)** $\omega = 2i$.

**2.** Dans la suite de l'exercice on considère $\omega \in \mathbb{R}$ et on pose $\theta = \arg\left(\dfrac{1}{2} + \omega i\right)$ avec $\theta \in ]-\pi ; \pi]$. On considère les points $A(2 ; 0)$ et $M_0(3 ; 0)$. Pour tout $n \in \mathbb{N}$ on pose : $M_{n+1} = f_\omega(M_n)$ et on désigne $z_n$ l'affixe de $M_n$.

**a)** Vérifier que $z_1 = \dfrac{5}{2} + \omega i$ puis calculer $z_2$ en fonction de $\omega$.

**b)** Prouver que pour tout $n \in \mathbb{N}$ on a : $z_n = 2 + \left(\dfrac{1}{2\cos\theta}\right)^n e^{in\theta}$.

**c)** Pour tout $n \in \mathbb{N}$ on pose : $V_n = |z_n - 2|$. Montrer que la suite $(V_n)$ est géométrique puis déterminer les valeurs de $\theta$ pour lesquelles la suite $(V_n)$ est convergente.

**d)** Pour tout $n \in \mathbb{N}$ on pose : $d_n = \|\overrightarrow{M_nM_{n+1}}\|$. Montrer que $d_n = V_{n+1}$ puis calculer, en fonction de $n$, la somme $S_n = \displaystyle\sum_{k=0}^{n} d_k$, en donner une interprétation géométrique.
""", chapitres=[SIM, "Suites numériques"])

_add("bac-c-2009-sc-math-ex2", FN, r"""
**Exercice 2 (5 points)**

On considère la fonction numérique $f_n$ définie par : $f_n(x) = \dfrac{e^{(1-n)x}}{1 + e^x}$ où $n$ est un entier naturel. Soit $C_n$ sa courbe représentative dans un repère orthonormé $(O ; \vec{\imath}, \vec{\jmath})$.

**1. a)** Dresser le tableau de variation de $f_0$ où $f_0(x) = \dfrac{e^x}{1 + e^x}$.

**b)** Montrer que $C_0$ admet deux asymptotes horizontales que l'on déterminera.

**c)** Montrer que le point $\Omega\left(0, \dfrac{1}{2}\right)$ est un centre de symétrie de la courbe $C_0$ puis construire $C_0$.

**2. a)** Vérifier que pour tout réel $x$ : $f_1(x) = f_0(-x)$. En déduire une transformation géométrique simple qui permet de construire $C_1$ à partir de $C_0$.

**b)** Vérifier que pour tout réel $x$ : $f_1(x) = 1 - f_0(x)$. En déduire une transformation géométrique simple qui permet de construire $C_1$ à partir de $C_0$.

**c)** Construction de $C_1$ à partir de $C_0$ dans le repère précédent.

**3.** On pose pour tout entier naturel $n$ : $U_n = \displaystyle\int_0^1 f_n(x)\,dx$.

**a)** Calculer $U_0$ et $U_1$.

**b)** Prouver que pour tout entier naturel $n > 1$ on a : $0 < U_n < \dfrac{1}{n - 1}$. En déduire $\displaystyle\lim_{n \to +\infty} U_n$.

**4.** On pose pour tout entier naturel non nul $n$ : $V_n = \dfrac{(-1)^n}{n}\left(1 - \dfrac{1}{e^n}\right)$ et $V_0 = 1$. Soit $S_n = V_0 + V_1 + \cdots + V_n$.

**a)** Vérifier que pour tout entier naturel $n$ non nul on a : $U_{n+1} + U_n = |V_n|$.

**b)** Prouver que pour tout entier naturel $n$ non nul on a : $|S_n - U_0| = |U_{n+1}|$. En déduire $\displaystyle\lim_{n \to +\infty} S_n$.
""", chapitres=[IN, "Suites numériques"],
     note="Borne supérieure de l'intégrale $U_n$ imprimée en tout petit sur le scan, lue 1 (cohérent avec 3.b et 4.a).")

_add("bac-c-2009-sc-math-ex3", SIM, r"""
**Exercice 3 (5 points)**

Dans le plan orienté on considère un triangle équilatéral $ABC$ de sens direct et de côté $a$. Soit $G$ le centre de gravité de ce triangle et soit $D$ le symétrique de $A$ par rapport à $C$.

**1.** Faire une figure illustrant les données précédentes. Elle sera complétée au fur et à mesure.

**2. a)** Prouver qu'il existe une unique rotation $r$ qui transforme $A$ en $C$ et $B$ en $D$.

**b)** Préciser un angle de $r$ et déterminer son centre $E$ puis le placer sur la figure.

**3.** Prouver que les points $A$, $B$, $D$ et $E$ sont cocycliques, préciser le centre et le rayon de ce cercle puis le construire.

**4.** Soit $s$ la similitude directe de centre $B$ qui transforme $D$ en $C$.

**a)** Déterminer un angle et le rapport de $s$.

**b)** Déterminer l'image du triangle $BDE$ par $s \circ s$.

**5.** On pose $f = r \circ s$ et $g = s \circ r$.

**a)** Préciser et construire $f(B)$, $f(E)$, $g(B)$ et $g(A)$.

**b)** Déterminer la nature et les éléments caractéristiques de $f$ et $g$.

**c)** Démontrer que les cercles de diamètres respectifs $[AG]$, $[BC]$, $[CE]$ et $[DB]$ ont un point commun. Quelle est la particularité de ce point ?
""")

_add("bac-c-2009-sc-math-ex4", FN, r"""
**Exercice 4 (6 points)**

On considère la fonction numérique définie par : $f(x) = 2x - 3 + \ln\left(\dfrac{x^2 - 2x + 2}{x^2}\right)$ et soit $(C)$ sa courbe représentative dans un repère orthonormé.

**1. a)** Vérifier que l'ensemble de définition de $f$ est $\mathbb{R}^*$.

**b)** Calculer $\displaystyle\lim_{x \to 0} f(x)$, interpréter graphiquement.

**c)** Calculer $\displaystyle\lim_{x \to +\infty} f(x)$ et $\displaystyle\lim_{x \to -\infty} f(x)$.

**d)** Montrer que $(C)$ admet deux asymptotes dont l'une notée $D$ est oblique. Étudier la position relative de $(C)$ et de $D$.

**2. a)** Calculer $f'(x)$ puis vérifier que $f'(x) = \dfrac{2(x - 1)}{x}\varphi(x)$ où $\varphi$ est une fonction strictement positive pour tout $x \neq 0$ à déterminer.

**b)** Dresser le tableau de variation de $f$.

**c)** Démontrer que l'équation $f(x) = 0$ admet trois solutions distinctes $\alpha$, $\beta$ et $\gamma$ dont on donnera un encadrement d'amplitude $5 \times 10^{-1}$.

**d)** Construire $(C)$.

**3.** On se propose dans cette question de calculer l'aire $S$ du domaine délimité par la courbe et les droites d'équations respectives : $y = 2x - 3$, $x = 2$ et $x = 1 + \sqrt{3}$.

**a)** Vérifier que pour tout réel $x$ on a : $\dfrac{2x - 4}{x^2 - 2x + 2} = \dfrac{2x - 2}{x^2 - 2x + 2} - \dfrac{2}{1 + (x - 1)^2}$.

**b)** Calculer $A = \displaystyle\int_2^{1+\sqrt{3}} \dfrac{2x - 2}{x^2 - 2x + 2}\,dx$.

**c)** En posant $x = 1 + \tan t$ pour tout $t \in \left[0 ; \dfrac{\pi}{2}\right[$ ; calculer $B = \displaystyle\int_2^{1+\sqrt{3}} \dfrac{2}{1 + (x - 1)^2}\,dx$.

**d)** Déduire de ce qui précède le calcul de l'aire $S$ exprimée en unité d'aire.
""", chapitres=[IN],
     note="Coquille du sujet corrigée en 3.a) : le scan imprime « + » devant $\\frac{2}{1+(x-1)^2}$ ; l'égalité n'est vraie qu'avec « − » ($(2x-2) - 2 = 2x - 4$).")


# Exercices de géométrie dans l'espace : la base n'a pas encore de chapitre de maths
# « Géométrie dans l'espace » et load_enonces.py refuse un chapitre inconnu (comme pour
# bac-c-2012-sn-math-ex2, voir enonces_c_2012_sn.py). Les énoncés vérifiés restent ici,
# intacts, mais ne sont pas chargés tant que ce chapitre n'existe pas.
EN_ATTENTE: dict[str, dict] = {k: ENONCES.pop(k) for k in [k for k, v in ENONCES.items() if v["chapitre"] == "Géométrie dans l'espace"]}
