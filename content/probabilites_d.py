"""Chapitre « Probabilités » (série D) — notions + cours (format court, 6 sections).

Rédigé à partir des QCM et exercices de probabilités du bac D 2010-2024
(tableaux d'effectifs, probabilités conditionnelles, loi binomiale, loi uniforme,
loi exponentielle) et du programme de terminale D.

Chargé sur le serveur par ``scripts/load_chapter_content.py`` (appelé par
``scripts/deploy_content.sh``).
"""

CHAPITRE = "Probabilités"
MATIERE = "math"
SOURCE = "Bac D 2010-2024 (exercices de probabilités) + programme de terminale D"

NOTIONS = [
    {
        "id": "math.probabilites.evenements-operations",
        "label": "Événements, union, intersection et contraire",
        "series": ["D"],
        "keywords": ["union", "intersection", "contraire", "complémentaire", "événement", "evenement"],
        "lesson": r"""## 1. L'idée en une phrase
On traduit chaque phrase de l'énoncé en un événement ($A$, $B$, $\overline{A}$, $A \cap B$, $A \cup B$) puis on applique les formules de probabilité.

## 2. Définitions
- $A \cap B$ : « $A$ **et** $B$ » ; $A \cup B$ : « $A$ **ou** $B$ » (l'un au moins) ; $\overline{A}$ : « $A$ n'est pas réalisé ».
- « Un et un seul » des deux : $(A \cap \overline{B}) \cup (\overline{A} \cap B)$.

## 3. Propriétés à connaître
- $p(\overline{A}) = 1 - p(A)$.
- $p(A \cup B) = p(A) + p(B) - p(A \cap B)$.
- $p(A) = p(A \cap B) + p(A \cap \overline{B})$.
- « Ni $A$ ni $B$ » : $p(\overline{A} \cap \overline{B}) = 1 - p(A \cup B)$.

## 4. Méthodes
- **Exploiter un énoncé en pourcentages** : donner un nom à chaque pourcentage ($p(A) = 0{,}06$…), puis repérer s'il s'agit d'une probabilité simple, d'une intersection ou d'une probabilité conditionnelle.
- **Tableau d'effectifs** : une probabilité est un effectif divisé par l'effectif total.

## 5. Exemple corrigé
$p(A) = 0{,}06$, $p(B) = 0{,}05$, $p(A \cap B) = 0{,}02$ : $p(A \cup B) = 0{,}09$, $p(\overline{A} \cap \overline{B}) = 0{,}91$ et $p(\text{un seul défaut}) = 0{,}09 - 0{,}02 = 0{,}07$.

## 6. Pièges fréquents
- Additionner $p(A) + p(B)$ sans retrancher $p(A \cap B)$.
- Confondre « au moins un » et « exactement un ».
""",
    },
    {
        "id": "math.probabilites.conditionnelle",
        "label": "Probabilités conditionnelles et formule des probabilités totales",
        "series": ["D"],
        "keywords": ["conditionnelle", "sachant", "probabilités totales", "probabilites totales", "arbre"],
        "lesson": r"""## 1. L'idée en une phrase
$p_A(B)$ est la probabilité de $B$ quand on **sait** que $A$ est réalisé : on se restreint à $A$.

## 2. Définitions
- Pour $p(A) \neq 0$ : $p_A(B) = \dfrac{p(A \cap B)}{p(A)}$.
- Une **partition** $A_1, \dots, A_k$ est une famille d'événements deux à deux incompatibles dont l'union est l'univers (par exemple $A$ et $\overline{A}$).

## 3. Propriétés à connaître
- $p(A \cap B) = p(A) \times p_A(B) = p(B) \times p_B(A)$.
- **Probabilités totales** : $p(B) = p(A \cap B) + p(\overline{A} \cap B) = p(A)\,p_A(B) + p(\overline{A})\,p_{\overline{A}}(B)$.
- $p_A(\overline{B}) = 1 - p_A(B)$.
- **Formule de Bayes** : $p_B(A) = \dfrac{p(A)\,p_A(B)}{p(B)}$.

## 4. Méthodes
- **Dessiner un arbre pondéré** : la probabilité d'une branche est conditionnelle ; la probabilité d'un chemin est le produit des branches.
- **Inverser une condition** : calculer d'abord $p(A \cap B)$ puis diviser par $p(B)$ (totales au dénominateur).

## 5. Exemple corrigé
$p(M) = 0{,}1$, $p_M(R) = 0{,}8$, $p_{\overline{M}}(R) = 0{,}3$ : $p(R) = 0{,}1 \times 0{,}8 + 0{,}9 \times 0{,}3 = 0{,}35$ et $p_R(M) = \dfrac{0{,}08}{0{,}35} = \dfrac{8}{35}$.

## 6. Pièges fréquents
- Confondre $p_A(B)$ et $p_B(A)$ : le dénominateur change.
- Dire que $p(A \cap B) = p(A) \times p(B)$ sans avoir montré l'indépendance.
""",
    },
    {
        "id": "math.probabilites.binomiale",
        "label": "Répétition d'épreuves indépendantes et loi binomiale",
        "series": ["D"],
        "keywords": ["binomiale", "épreuves indépendantes", "epreuves independantes", "espérance", "esperance", "au moins un"],
        "lesson": r"""## 1. L'idée en une phrase
On répète $n$ fois, de façon **indépendante**, une même épreuve à deux issues (succès de probabilité $p$) : le nombre de succès suit une loi binomiale.

## 2. Définitions
- $X \sim \mathcal{B}(n, p)$ : $p(X = k) = \binom{n}{k}p^k(1 - p)^{n - k}$ pour $k = 0, \dots, n$.
- Espérance : $E(X) = np$.

## 3. Propriétés à connaître
- $p(X = 0) = (1 - p)^n$ ; donc $p(X \ge 1) = 1 - (1 - p)^n$ (« au moins un succès »).
- $p(X = n) = p^n$.
- Les valeurs de $X$ vont de $0$ à $n$ : $X(\Omega) = \{0, 1, \dots, n\}$.

## 4. Méthodes
- **« Au moins un »** : passer par l'événement contraire « aucun ».
- **Reconnaître la loi** : vérifier $n$ épreuves identiques, indépendantes, deux issues ; identifier $p$ avec la phrase du texte.

## 5. Exemple corrigé
On tire 6 fois avec remise, $p(\text{fille}) = \dfrac{4}{7}$ : $E(X) = 6 \times \dfrac{4}{7} = \dfrac{24}{7}$ et $p(\text{au moins une fille}) = 1 - \left(\dfrac{3}{7}\right)^6$.

## 6. Pièges fréquents
- Oublier le coefficient binomial $\binom{n}{k}$.
- Utiliser $n$ à la place du nombre d'épreuves réellement répétées.
""",
    },
    {
        "id": "math.probabilites.lois-continues",
        "label": "Loi uniforme et loi exponentielle",
        "series": ["D"],
        "keywords": ["uniforme", "exponentielle", "densité", "densite", "durée de vie", "duree de vie"],
        "lesson": r"""## 1. L'idée en une phrase
Pour une variable aléatoire qui prend toutes les valeurs d'un intervalle, une probabilité est une **aire** sous une densité.

## 2. Définitions
- **Uniforme** sur $[a ; b]$ : densité constante $f(x) = \dfrac{1}{b - a}$ sur $[a ; b]$ ; $p(c \le X \le d) = \dfrac{d - c}{b - a}$ pour $[c ; d] \subset [a ; b]$.
- **Exponentielle** de paramètre $\lambda > 0$ : densité $f(x) = \lambda e^{-\lambda x}$ sur $[0 ; +\infty[$.

## 3. Propriétés à connaître
- Exponentielle : $p(X \le t) = 1 - e^{-\lambda t}$ et $p(X > t) = e^{-\lambda t}$.
- **Sans mémoire** : $p_{X > s}(X > s + t) = p(X > t) = e^{-\lambda t}$.
- La probabilité d'une valeur isolée est nulle : $p(X = c) = 0$.

## 4. Méthodes
- **Probabilité conditionnelle avec une loi uniforme** : se ramener à des longueurs d'intervalles.
- **Loi exponentielle** : écrire l'événement avec $X > t$ puis utiliser $e^{-\lambda t}$.

## 5. Exemple corrigé
$T$ suit la loi uniforme sur $[20 ; 60]$ : densité $\dfrac{1}{40}$ et $p(T > 30) = \dfrac{30}{40} = \dfrac{3}{4}$. Pour $T \sim \mathcal{E}(0{,}1)$ : $p(T \le 30) = 1 - e^{-3}$.

## 6. Pièges fréquents
- Prendre la densité $\dfrac{1}{b}$ au lieu de $\dfrac{1}{b - a}$.
- Oublier que le paramètre $\lambda$ multiplie $t$ dans l'exponentielle.
""",
    },
]

_K = {
    "EV": "math.probabilites.evenements-operations",
    "CO": "math.probabilites.conditionnelle",
    "BI": "math.probabilites.binomiale",
    "LC": "math.probabilites.lois-continues",
}
_TAGS = {
    "bac-d-2015-sn-math-ex1": "EV CO",
    "bac-d-2016-sn-math-ex1": "EV CO",
    "bac-d-2017-sn-math-ex1": "EV CO BI",
    "bac-d-2018-sn-math-ex1": "EV CO LC",
    "bac-d-2022-sn-math-ex1": "EV CO LC",
    "bac-d-2022-sc-math-ex1": "EV CO LC",
    "bac-d-2023-sn-math-ex2": "CO",
    "bac-d-2024-sn-math-ex1": "EV CO",
}
EXERCISE_TAGS = {eid: [_K[k] for k in keys.split()] for eid, keys in _TAGS.items()}
