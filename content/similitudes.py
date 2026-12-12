"""Chapitre « Similitudes planes directes » (série C) — notions + cours (format court, 6 sections).

Rédigé à partir des exercices du bac C 2015-2025 (content/similitudes_c.py) et du
programme de terminale C : isométries (déplacements, antidéplacements), puis
similitudes directes. Chaque notion correspond à une compétence réellement
demandée au bac.

Chargé sur le serveur par ``scripts/load_chapter_content.py`` (appelé par
``scripts/deploy_content.sh``) : notions dans le registre, cours en brouillon,
liste de notions du chapitre ; ``validate_and_publish.py`` valide ensuite les
cours identiques à ce fichier et publie le chapitre.
"""

CHAPITRE = "Similitudes planes directes"
MATIERE = "math"
SOURCE = "Bac C 2015-2025 (exercices de similitudes) + programme de terminale C"

NOTIONS = [
    # ─────────────────────────────────────────────────────────────────────────
    {
        "id": "math.similitudes.deplacements",
        "label": "Déplacements : translations et rotations",
        "series": ["C"],
        "keywords": ["déplacement", "deplacement", "rotation", "translation"],
        "lesson": r"""## 1. L'idée en une phrase
Un déplacement est une isométrie qui conserve les angles orientés : c'est une translation ou une rotation, et il est entièrement déterminé par l'image de deux points distincts.

## 2. Définitions
- Une **isométrie** conserve les distances : $f(A)f(B) = AB$ pour tous $A$, $B$.
- Un **déplacement** est une isométrie qui conserve les angles orientés ; écriture complexe $z' = e^{i\theta}z + b$.
- $\theta = 0$ : translation de vecteur d'affixe $b$ ; $\theta \neq 0$ : rotation d'angle $\theta$ et de centre $\omega = \dfrac{b}{1 - e^{i\theta}}$.

## 3. Propriétés à connaître
- **Existence et unicité** : si $AB = A'B'$ avec $A \neq B$, il existe un unique déplacement $f$ tel que $f(A) = A'$ et $f(B) = B'$.
- Son angle est $\left(\overrightarrow{AB}, \overrightarrow{A'B'}\right)$ ; si $\overrightarrow{AB} = \overrightarrow{A'B'}$, c'est la translation de vecteur $\overrightarrow{AA'}$.
- La composée de deux déplacements est un déplacement dont l'angle est la somme des angles.
- Décomposition : la rotation de centre $\Omega$ et d'angle $\theta$ est $s_{D'} \circ s_D$, où $D$ et $D'$ passent par $\Omega$ et l'angle de $D$ à $D'$ vaut $\dfrac{\theta}{2}$ ; la translation de vecteur $\vec{u}$ est $s_{D'} \circ s_D$ avec $D \parallel D'$, perpendiculaires à $\vec{u}$, $D'$ image de $D$ par la translation de vecteur $\dfrac{1}{2}\vec{u}$.

## 4. Méthodes
- **Caractériser le déplacement qui envoie $A$ sur $A'$ et $B$ sur $B'$** : vérifier $AB = A'B'$, calculer l'angle $\left(\overrightarrow{AB}, \overrightarrow{A'B'}\right)$, puis chercher le centre : point fixe évident (centre d'un carré, d'un triangle équilatéral…) ou calcul $\omega = \dfrac{b}{1 - a}$.
- **Composer une rotation et une translation** : écrire chacune comme composée de deux symétries en choisissant la droite commune, qui se simplifie ($s_D \circ s_D = \text{Id}$).

## 5. Exemple corrigé
$ABC$ est équilatéral direct ($z_A = 0$, $z_B = 1$, $z_C = e^{i\pi/3}$). Caractériser $t_{\overrightarrow{AB}} \circ r$, où $r$ est la rotation de centre $A$ et d'angle $\dfrac{\pi}{3}$.

$r(z) = e^{i\pi/3}z$, donc $t_{\overrightarrow{AB}} \circ r(z) = e^{i\pi/3}z + 1$ : rotation d'angle $\dfrac{\pi}{3}$ et de centre $\omega = \dfrac{1}{1 - e^{i\pi/3}} = e^{i\pi/3} = z_C$. C'est la rotation de centre $C$ et d'angle $\dfrac{\pi}{3}$.

## 6. Pièges fréquents
- Vérifier $AB = A'B'$ avant d'affirmer l'existence du déplacement.
- Une rotation d'angle $\pi$ est une symétrie centrale.
- La composée d'une translation et d'une rotation d'angle $\theta \neq 0$ est une rotation de **même angle**, mais de centre différent.
""",
    },
    # ─────────────────────────────────────────────────────────────────────────
    {
        "id": "math.similitudes.antideplacements",
        "label": "Antidéplacements : symétries orthogonales et symétries glissantes",
        "series": ["C"],
        "keywords": ["antidéplacement", "antideplacement", "symétrie glissante", "symetrie glissante",
                     "forme réduite", "forme reduite"],
        "lesson": r"""## 1. L'idée en une phrase
Un antidéplacement est une isométrie qui renverse les angles orientés : c'est une symétrie orthogonale (s'il a un point fixe) ou une symétrie glissante (s'il n'en a pas).

## 2. Définitions
- **Antidéplacement** : isométrie qui change les angles orientés en leurs opposés ; écriture complexe $z' = a\bar z + b$ avec $|a| = 1$.
- **Symétrie glissante** : $f = t_{\vec{u}} \circ s_\Delta$ avec $\vec{u} \neq \vec 0$ un vecteur directeur de $\Delta$. Cette écriture, unique, est la **forme réduite** ; on a aussi $t_{\vec{u}} \circ s_\Delta = s_\Delta \circ t_{\vec{u}}$.

## 3. Propriétés à connaître
- Si $AB = A'B'$ avec $A \neq B$, il existe un unique antidéplacement $f$ tel que $f(A) = A'$ et $f(B) = B'$.
- $f \circ f = t_{2\vec{u}}$ pour une symétrie glissante, $f \circ f = \text{Id}$ pour une symétrie orthogonale.
- L'axe $\Delta$ d'une symétrie glissante contient le milieu de $[M\,f(M)]$ pour tout point $M$.
- Un antidéplacement sans point fixe est une symétrie glissante ; un antidéplacement qui fixe un point est une symétrie orthogonale.

## 4. Méthodes
- **Prouver que $f$ est une symétrie glissante** : montrer que $f$ n'a pas de point fixe, ou que $f \circ f \neq \text{Id}$ (par exemple $f(f(A)) \neq A$).
- **Trouver la forme réduite** : $2\vec{u}$ est le vecteur de $f \circ f$, donc $\vec{u} = \dfrac{1}{2}\overrightarrow{A\,f(f(A))}$ ; l'axe passe par les milieux de $[A\,f(A)]$ et de $[B\,f(B)]$.
- **En complexes** : poser $f(z) = \alpha\bar z + \beta$, trouver $\alpha$ et $\beta$ avec deux points, puis chercher les points fixes en identifiant parties réelles et imaginaires.

## 5. Exemple corrigé
Forme réduite de $f(z) = \bar z + 1 + 2i$.

Points fixes : $x - iy + 1 + 2i = x + iy$ donne $x + 1 = x$ en parties réelles, impossible : $f$ est une symétrie glissante. $f \circ f(z) = z + 2$, donc $\vec{u}$ a pour affixe $1$. $z \mapsto \bar z + 2i$ est la symétrie d'axe la droite $y = 1$, dirigée par $\vec{u}$ : $f = t_{\vec{u}} \circ s_\Delta$ avec $\Delta : y = 1$.

## 6. Pièges fréquents
- Dans la forme réduite, $\vec{u}$ doit être **parallèle** à l'axe ; sinon l'écriture n'est pas réduite.
- Le vecteur de la forme réduite est la **moitié** du vecteur de $f \circ f$.
- Ne pas confondre l'antidéplacement (qui renverse les angles) avec une rotation.
""",
    },
    # ─────────────────────────────────────────────────────────────────────────
    {
        "id": "math.similitudes.definition-elements",
        "label": "Similitude directe : rapport, angle, centre, écriture complexe",
        "series": ["C"],
        "keywords": ["similitude directe", "rapport", "centre de s", "centre de la similitude"],
        "lesson": r"""## 1. L'idée en une phrase
Une similitude directe multiplie les distances par un même nombre $k > 0$ et conserve les angles orientés ; en complexes, elle s'écrit $z' = az + b$ avec $a \neq 0$.

## 2. Définitions
- **Similitude directe** de rapport $k > 0$ et d'angle $\theta$ : $z' = az + b$ avec $a = ke^{i\theta}$.
- Si $a \neq 1$, elle a un unique point fixe, son **centre** $\Omega$ : $\omega = \dfrac{b}{1 - a}$, et $z' - \omega = a(z - \omega)$.
- Cas particuliers : $k = 1$ (déplacement), $\theta = 0$ (homothétie de rapport $k$), $\theta = \pi$ (homothétie de rapport $-k$).

## 3. Propriétés à connaître
- Pour tout point $M \neq \Omega$ d'image $M'$ : $\Omega M' = k\,\Omega M$ et $\left(\overrightarrow{\Omega M}, \overrightarrow{\Omega M'}\right) = \theta$.
- Pour tous points $M \neq N$ : $M'N' = k\,MN$ et $\left(\overrightarrow{MN}, \overrightarrow{M'N'}\right) = \theta$.
- Le triangle $\Omega MM'$ garde la même forme quand $M$ varie (angle en $\Omega$ égal à $\theta$, rapport $\dfrac{\Omega M'}{\Omega M} = k$).

## 4. Méthodes
- **Lire rapport et angle** sur l'écriture $z' = az + b$ : rapport $|a|$, angle $\arg a$.
- **Calculer le centre** : résoudre $\omega = a\omega + b$.
- **Écrire une similitude de centre, rapport et angle donnés** : $z' = \omega + ke^{i\theta}(z - \omega)$.

## 5. Exemple corrigé
$s(z) = \dfrac{i}{2}z + 1$. Rapport $\left|\dfrac{i}{2}\right| = \dfrac{1}{2}$, angle $\arg\dfrac{i}{2} = \dfrac{\pi}{2}$, centre $\omega = \dfrac{1}{1 - \frac{i}{2}} = \dfrac{2}{2 - i} = \dfrac{4 + 2i}{5}$.

## 6. Pièges fréquents
- Le rapport d'une similitude est **positif** : $z' = -2z$ a pour rapport $2$ et pour angle $\pi$ (c'est l'homothétie de rapport $-2$).
- L'angle se lit sur $a$, pas sur $b$.
- Une translation ($a = 1$) n'a pas de centre.
""",
    },
    # ─────────────────────────────────────────────────────────────────────────
    {
        "id": "math.similitudes.determination",
        "label": "Déterminer la similitude qui envoie A sur A' et B sur B' ; trouver son centre",
        "series": ["C"],
        "keywords": ["qui transforme", "transformant", "unique similitude", "il existe une unique similitude"],
        "lesson": r"""## 1. L'idée en une phrase
Deux points distincts et leurs images (distinctes) déterminent une unique similitude directe : le rapport et l'angle se lisent sur $\dfrac{z_{B'} - z_{A'}}{z_B - z_A}$, le centre se trouve par un point fixe ou par des cercles.

## 2. Définitions
- Si $A \neq B$ et $A' \neq B'$, il existe une **unique** similitude directe $s$ telle que $s(A) = A'$ et $s(B) = B'$.
- Son rapport est $k = \dfrac{A'B'}{AB}$ et son angle $\theta = \left(\overrightarrow{AB}, \overrightarrow{A'B'}\right)$.

## 3. Propriétés à connaître
- En complexes : $a = \dfrac{z_{B'} - z_{A'}}{z_B - z_A}$, puis $b = z_{A'} - az_A$.
- **Centre par les cercles** : si $s(A) = A'$ et que l'angle vaut $\dfrac{\pi}{2}$, alors $\left(\overrightarrow{\Omega A}, \overrightarrow{\Omega A'}\right) = \dfrac{\pi}{2}$ et $\Omega$ est sur le cercle de diamètre $[AA']$. Plus généralement, $\Omega$ est sur le cercle passant par $A$, $A'$ et le point d'intersection $P$ des droites $(AB)$ et $(A'B')$ (si elles se coupent).
- **Cocyclicité** : $M$, $N$, $P$, $Q$ (trois non alignés) sont cocycliques si et seulement si $\left(\overrightarrow{PM}, \overrightarrow{PN}\right) = \left(\overrightarrow{QM}, \overrightarrow{QN}\right) \pmod \pi$.

## 4. Méthodes
- **Existence/unicité** : vérifier $A \neq B$ et $A' \neq B'$.
- **Rapport et angle** : calcul du quotient complexe, ou longueurs et angles de la figure.
- **Centre** :
  - chercher un point fixe évident, par exemple $s(C) = C$ ;
  - ou calculer $\omega = \dfrac{b}{1 - a}$ ;
  - ou utiliser deux cercles qui passent par $\Omega$ et dont on connaît l'autre point commun.
- **Montrer que $\Omega$ est sur un cercle** : comparer l'angle $\left(\overrightarrow{\Omega A}, \overrightarrow{\Omega A'}\right) = \theta$ à un angle inscrit du cercle.

## 5. Exemple corrigé
$z_A = 0$, $z_B = 2$, $z_I = 1$, $z_J = 1 + i$. Similitude $S$ telle que $S(A) = I$ et $S(B) = J$.

$a = \dfrac{(1 + i) - 1}{2 - 0} = \dfrac{i}{2}$ : rapport $\dfrac{1}{2}$, angle $\dfrac{\pi}{2}$ ; $b = z_I - a z_A = 1$, donc $S(z) = \dfrac{i}{2}z + 1$ et $\omega = \dfrac{4 + 2i}{5}$. Comme l'angle vaut $\dfrac{\pi}{2}$, $\Omega$ est sur le cercle de diamètre $[AI]$ : $\left|\omega - \dfrac{1}{2}\right| = \left|\dfrac{3 + 4i}{10}\right| = \dfrac{1}{2}$.

## 6. Pièges fréquents
- L'angle est $\left(\overrightarrow{AB}, \overrightarrow{A'B'}\right)$, pas $\left(\overrightarrow{AA'}, \overrightarrow{BB'}\right)$.
- Deux cercles se coupent en général en **deux** points : justifier lequel est le centre (le bon angle, ou un calcul).
- Les angles inscrits sont égaux **modulo $\pi$** (et non $2\pi$).
""",
    },
    # ─────────────────────────────────────────────────────────────────────────
    {
        "id": "math.similitudes.composition",
        "label": "Composition de similitudes, homothéties et rotations ; puissances",
        "series": ["C"],
        "keywords": ["composée", "composee", "homothétie", "homothetie", "s o", "h o", "\\circ"],
        "lesson": r"""## 1. L'idée en une phrase
Composer deux similitudes directes multiplie les rapports et ajoute les angles ; on reconnaît alors une homothétie (angle $0$ ou $\pi$), un déplacement (rapport $1$) ou une similitude.

## 2. Définitions
- Si $s_1$ a pour rapport $k_1$ et angle $\theta_1$, et $s_2$ pour rapport $k_2$ et angle $\theta_2$, alors $s_2 \circ s_1$ est une similitude directe de rapport $k_1k_2$ et d'angle $\theta_1 + \theta_2$.
- La réciproque $s^{-1}$ a pour rapport $\dfrac{1}{k}$ et pour angle $-\theta$, même centre.
- $s^n = s \circ s \circ \cdots \circ s$ ($n$ fois) : rapport $k^n$, angle $n\theta$, même centre.

## 3. Propriétés à connaître
- Deux similitudes de **même centre** $\Omega$ ont une composée de centre $\Omega$.
- Une similitude d'angle $0$ (ou $\pi$) et de rapport $k \neq 1$ est l'homothétie de rapport $k$ (ou $-k$).
- Si $s^n$ a pour angle $n\theta \equiv 0 \pmod{2\pi}$, $s^n$ est une homothétie de rapport positif $k^n$.

## 4. Méthodes
- **Nature d'une composée** : calculer rapport et angle, puis conclure (homothétie, rotation, translation…).
- **Centre d'une homothétie composée** $h$ : trouver un point $M$ et son image $h(M)$, puis écrire $\overrightarrow{\Omega h(M)} = k\,\overrightarrow{\Omega M}$, c'est-à-dire $\Omega$ barycentre de $(h(M), 1)$ et $(M, -k)$.
- **Puissances** : chercher le plus petit $p$ tel que $p\theta \equiv 0$ ou $\pi$, puis diviser l'exposant par $p$.

## 5. Exemple corrigé
$S$ a pour centre $O$, rapport $\dfrac{1}{2}$, angle $-\dfrac{2\pi}{3}$. Nature de $S^{3}$ et de $S^{3m}$.

$S^3$ : rapport $\dfrac{1}{8}$, angle $-2\pi \equiv 0$, donc homothétie de centre $O$ et de rapport $\dfrac{1}{8}$. Alors $S^{3m} = \left(S^3\right)^m$ est l'homothétie de centre $O$ et de rapport $\left(\dfrac{1}{8}\right)^m > 0$.

## 6. Pièges fréquents
- L'ordre compte en général : $s_2 \circ s_1 \neq s_1 \circ s_2$ (même si rapport et angle sont les mêmes, le centre peut changer).
- Angle $\pi$ et rapport $k$ : homothétie de rapport **$-k$**.
- $s_2 \circ s_1$ applique d'abord $s_1$.
""",
    },
    # ─────────────────────────────────────────────────────────────────────────
    {
        "id": "math.similitudes.images-figures",
        "label": "Images de figures et propriétés conservées (alignement, milieux, cercles)",
        "series": ["C"],
        "keywords": ["image du carré", "image du cercle", "image du triangle", "alignés", "alignes",
                     "point fixe", "cocycliques"],
        "lesson": r"""## 1. L'idée en une phrase
Une similitude directe transforme une figure en une figure de même forme : elle conserve l'alignement, les milieux, les barycentres, les angles orientés et les rapports de longueurs.

## 2. Définitions
- Image d'une droite : une droite ; d'un segment $[AB]$ : le segment $[A'B']$ ; d'un cercle de centre $I$ et de rayon $R$ : le cercle de centre $I'$ et de rayon $kR$.
- Image d'un carré direct : un carré direct ; d'un triangle équilatéral : un triangle équilatéral.

## 3. Propriétés à connaître
- $s$ conserve les **milieux** et plus généralement les **barycentres** : si $I$ est le milieu de $[AB]$, $s(I)$ est le milieu de $[s(A)\,s(B)]$.
- $s$ conserve les angles orientés et le parallélisme.
- Si $s$ a pour centre $\Omega$ et $M' = s(M)$, l'angle $\left(\overrightarrow{M\Omega}, \overrightarrow{MM'}\right)$ ne dépend pas de $M$.

## 4. Méthodes
- **Image d'un polygone** : calculer l'image de deux sommets consécutifs, puis conclure par la forme (carré direct, triangle équilatéral direct…).
- **Image d'un milieu** : utiliser la conservation des milieux plutôt qu'un calcul.
- **Montrer que $(MM')$ passe par un point fixe quand $M$ décrit un cercle $\Gamma$ passant par $\Omega$** : comparer l'angle constant $\left(\overrightarrow{M\Omega}, \overrightarrow{MM'}\right)$ à l'angle inscrit $\left(\overrightarrow{M\Omega}, \overrightarrow{MP}\right)$ pour un point $P$ de $\Gamma$.

## 5. Exemple corrigé
$S$ transforme $B$ en $C$ et $I$ en $A$ ; $L$ est le milieu de $[BI]$ et $M$ celui de $[CA]$. Alors $S(L)$ est le milieu de $[S(B)\,S(I)] = [CA]$, donc $S(L) = M$, sans aucun calcul.

## 6. Pièges fréquents
- Une similitude ne conserve pas les longueurs (sauf si $k = 1$) : elles sont multipliées par $k$.
- L'image d'un cercle a pour centre l'**image du centre**, pas le même centre.
- Bien respecter l'ordre des sommets pour l'image d'un polygone.
""",
    },
    # ─────────────────────────────────────────────────────────────────────────
    {
        "id": "math.similitudes.suites-points",
        "label": "Suites de points définies par une similitude",
        "series": ["C"],
        "keywords": ["suite de points", "suite des points", "m_{n+1}", "m_n"],
        "lesson": r"""## 1. L'idée en une phrase
Si $M_{n+1} = s(M_n)$ avec $s$ de centre $\Omega$, de rapport $k$ et d'angle $\theta$, alors $\overrightarrow{\Omega M_n}$ s'obtient en multipliant par $k^n$ et en tournant de $n\theta$ : en complexes, $z_n - \omega = a^n(z_0 - \omega)$.

## 2. Définitions
- $M_0$ donné et $M_{n+1} = s(M_n)$ : $(M_n)$ est une suite de points.
- Avec $s(z) = az + b$ de centre $\omega$ : $z_{M_n} - \omega = a^n\left(z_{M_0} - \omega\right)$.

## 3. Propriétés à connaître
- $\Omega M_n = k^n\,\Omega M_0$ : suite géométrique de raison $k$ ; si $k < 1$, $M_n$ se rapproche de $\Omega$.
- $\left(\overrightarrow{\Omega M_0}, \overrightarrow{\Omega M_n}\right) = n\theta \pmod{2\pi}$.
- Les longueurs $M_nM_{n+1}$ forment une suite géométrique de raison $k$ ; leur somme se calcule par la formule $1 + k + \cdots + k^n = \dfrac{1 - k^{n+1}}{1 - k}$.

## 4. Méthodes
- **Position de $M_n$ pour un grand $n$** : calculer $a^n$ en réduisant $n\theta$ modulo $2\pi$ (ou en utilisant $a^p$ réel pour un petit $p$).
- **Montrer que $M_n$ est sur un segment $[\Omega P]$** : établir $\overrightarrow{\Omega M_n} = \lambda\,\overrightarrow{\Omega P}$ avec $0 \leq \lambda \leq 1$.
- **Nature du triangle $\Omega M_nM_{n+1}$ ou $AM_nM_{n+1}$** : calculer le quotient $\dfrac{z_{M_n} - z_{M_{n+1}}}{z_A - z_{M_{n+1}}}$, qui ne dépend pas de $n$.

## 5. Exemple corrigé
$s(z) = \dfrac{i}{\sqrt{3}}(z - \omega) + \omega$ et $M_1 = C$. Où est $M_{2021}$ ?

$z_{M_{2021}} - \omega = \left(\dfrac{i}{\sqrt{3}}\right)^{2020}(z_C - \omega) = \dfrac{i^{2020}}{3^{1010}}(z_C - \omega) = \dfrac{1}{3^{1010}}(z_C - \omega)$, car $i^{2020} = 1$. Comme $0 < \dfrac{1}{3^{1010}} < 1$, $M_{2021} \in [\Omega C]$.

## 6. Pièges fréquents
- Attention au décalage d'indice : si on part de $M_1$, l'exposant est $n - 1$.
- $i^n$ ne dépend que du reste de $n$ modulo $4$.
- Un rapport $k < 1$ fait **tendre** $M_n$ vers $\Omega$ sans jamais l'atteindre (si $M_0 \neq \Omega$).
""",
    },
]

# ─── Tags vérifiés exercice par exercice (corrections de content/similitudes_c.py) ─
_K = {
    "DE": "math.similitudes.deplacements",
    "AD": "math.similitudes.antideplacements",
    "DF": "math.similitudes.definition-elements",
    "DT": "math.similitudes.determination",
    "CO": "math.similitudes.composition",
    "IM": "math.similitudes.images-figures",
    "SU": "math.similitudes.suites-points",
}

_TAGS = {
    "bac-c-2015-sn-math-ex2": "DE AD DF DT IM",
    "bac-c-2015-sc-math-ex3": "DE CO DF DT IM",
    "bac-c-2016-sn-math-ex5": "DE DF DT CO IM",
    "bac-c-2016-sc-math-ex4": "DE AD DF DT IM",
    "bac-c-2017-sc-math-ex3": "DE AD DF DT IM",
    "bac-c-2017-sn-math-ex2": "DE AD DF DT CO IM SU",
    "bac-c-2018-sc-math-ex3": "DE AD DF DT CO IM",
    "bac-c-2018-sn-math-ex3": "DE AD DF DT IM",
    "bac-c-2019-sc-math-ex3": "AD DF DT CO IM",
    "bac-c-2019-sn-math-ex4": "DE AD DF DT SU",
    "bac-c-2021-sn-math-ex2": "AD DF DT IM SU",
    "bac-c-2022-sc-math-ex3": "DE AD DF DT CO",
    "bac-c-2022-sn-math-ex3": "DE AD DF CO SU",
    "bac-c-2023-sc-math-ex2": "DE DF DT CO",
    "bac-c-2023-sn-math-ex2": "DE AD DF CO",
    "bac-c-2024-sc-math-ex3": "DE DF CO IM",
    "bac-c-2024-sn-math-ex5": "DE AD DF DT IM",
    "bac-c-2025-sn-math-ex3": "DE AD DF DT IM",
}

EXERCISE_TAGS = {eid: [_K[k] for k in keys.split()] for eid, keys in _TAGS.items()}
