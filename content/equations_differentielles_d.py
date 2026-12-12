"""Chapitre « Équations différentielles » (série D) — notions + cours (format court, 6 sections).

Rédigé à partir des exercices du bac D 2010-2024 (équations y' = ay, y'' + ay' + by = 0,
concentration d'un médicament, solution vérifiant des conditions initiales).

Chargé sur le serveur par ``scripts/load_chapter_content.py`` (appelé par ``scripts/deploy_content.sh``).
"""

CHAPITRE = "Équations différentielles"
MATIERE = "math"
SOURCE = "Bac D 2010-2024 (exercices d'équations différentielles) + programme de terminale D"

NOTIONS = [
    {
        "id": "math.eqdiff.premier-ordre",
        "label": "Équation différentielle y' = ay et condition initiale",
        "series": ["D"],
        "keywords": ["y' =", "y′", "premier ordre", "condition initiale", "concentration", "ay"],
        "lesson": r"""## 1. L'idée en une phrase
L'équation y' = ay décrit une quantité dont la vitesse de variation est proportionnelle à elle-même : ses solutions sont des exponentielles.

## 2. Définitions
- Une **équation différentielle** d'inconnue $y$ relie $y$ et ses dérivées.
- $(E) : y' + by = 0$ s'écrit y' = ay avec $a = -b$.

## 3. Propriétés à connaître
- Les solutions de y' = ay sont les fonctions $y(t) = Ae^{at}$, $A \in \mathbb{R}$.
- Il existe **une seule** solution vérifiant $y(t_0) = y_0$ : on détermine $A$ avec la condition initiale.
- Si $a < 0$, $y(t) \to 0$ quand $t \to +\infty$ (décroissance exponentielle).

## 4. Méthodes
- **Montrer que $Ae^{-0{,}4t}$ est solution** : dériver, remplacer dans $y' + 0{,}4y$ et trouver $0$.
- **Trouver quand $Q(t) \le s$** : résoudre l'inéquation exponentielle avec $\ln$ (croissante), en faisant attention au signe de $a$.

## 5. Exemple corrigé
$Q' + 0{,}4Q = 0$, $Q(0) = 2$ : $Q(t) = 2e^{-0{,}4t}$. $Q(t) \le 0{,}1 \iff e^{-0{,}4t} \le 0{,}05 \iff t \ge \dfrac{\ln 20}{0{,}4} \approx 7{,}49$ h.

## 6. Pièges fréquents
- Se tromper de signe : $y' + 0{,}4y = 0$ a pour solutions $Ae^{-0{,}4t}$ (et non $Ae^{0{,}4t}$).
- Changer le sens de l'inégalité en divisant par un nombre négatif.
""",
    },
    {
        "id": "math.eqdiff.second-ordre",
        "label": "Équation différentielle y'' + ay' + by = 0",
        "series": ["D"],
        "keywords": ["y''", "y″", "second ordre", "équation caractéristique", "equation caracteristique"],
        "lesson": r"""## 1. L'idée en une phrase
Pour y'' + ay' + by = 0, on résout l'**équation caractéristique** $r^2 + ar + b = 0$ : ses racines donnent la forme des solutions.

## 2. Définitions
- Équation caractéristique : $r^2 + ar + b = 0$, de discriminant $\Delta = a^2 - 4b$.

## 3. Propriétés à connaître
- $\Delta > 0$, racines $r_1 \neq r_2$ : $y(x) = Ae^{r_1x} + Be^{r_2x}$.
- $\Delta = 0$, racine double $r$ : $y(x) = (Ax + B)e^{rx}$.
- $\Delta < 0$, racines $\alpha \pm i\beta$ : $y(x) = e^{\alpha x}(A\cos\beta x + B\sin\beta x)$.
- Deux conditions initiales ($y(x_0)$ et $y'(x_0)$) déterminent $A$ et $B$.

## 4. Méthodes
- **Trouver la solution qui vérifie $h(0) = -1$ et $h'(0) = -1$** : écrire la forme générale, calculer $h(0)$ puis $h'(0)$, résoudre le système en $A, B$.

## 5. Exemple corrigé
$y'' - 4y' + 4y = 0$ : $r^2 - 4r + 4 = (r - 2)^2$, donc $y(x) = (Ax + B)e^{2x}$. Avec $h(0) = -1$ : $B = -1$ ; $h'(x) = (A + 2Ax + 2B)e^{2x}$, $h'(0) = A + 2B = -1$ donc $A = 1$ : $h(x) = (x - 1)e^{2x}$.

## 6. Pièges fréquents
- Oublier la dérivée du produit $(Ax + B)e^{rx}$.
- Confondre les formes selon le signe de $\Delta$.
""",
    },
]

_K = {
    "P1": "math.eqdiff.premier-ordre",
    "P2": "math.eqdiff.second-ordre",
}
_TAGS = {
    "bac-d-2024-sn-math-ex2": "P1",
}
EXERCISE_TAGS = {eid: [_K[k] for k in keys.split()] for eid, keys in _TAGS.items()}
