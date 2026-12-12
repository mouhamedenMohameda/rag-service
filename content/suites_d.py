"""Chapitre « Suites numériques » (série D) — notions + cours (format court, 6 sections).

Rédigé à partir des exercices de suites du bac D 2010-2024 (QCM de suites,
suites auxiliaires géométriques, sommes, limites) et du programme de terminale D.

Chargé sur le serveur par ``scripts/load_chapter_content.py`` (appelé par
``scripts/deploy_content.sh``) : notions au registre, cours en brouillon, liste de
notions du chapitre ; ``validate_and_publish.py`` valide ensuite les cours
identiques à ce fichier et publie le chapitre.
"""

CHAPITRE = "Suites numériques"
MATIERE = "math"
SOURCE = "Bac D 2010-2024 (exercices de suites) + programme de terminale D"

NOTIONS = [
    {
        "id": "math.suites.arithmetique-geometrique",
        "label": "Reconnaître une suite arithmétique ou géométrique",
        "series": ["D"],
        "keywords": ["arithmétique", "arithmetique", "géométrique", "geometrique", "raison", "terme général"],
        "lesson": r"""## 1. L'idée en une phrase
Une suite arithmétique avance par **ajout** d'une constante, une suite géométrique par **multiplication** par une constante : pour les reconnaître, on étudie $u_{n+1} - u_n$ ou $\dfrac{u_{n+1}}{u_n}$.

## 2. Définitions
- $(u_n)$ est **arithmétique** de raison $r$ si $u_{n+1} = u_n + r$ pour tout $n$ : $u_n = u_0 + nr = u_p + (n - p)r$.
- $(u_n)$ est **géométrique** de raison $q$ si $u_{n+1} = q\,u_n$ pour tout $n$ : $u_n = u_0\,q^n = u_p\,q^{n-p}$.

## 3. Propriétés à connaître
- Si $u_{n+1} - u_n$ est **constant**, la suite est arithmétique ; si $\dfrac{u_{n+1}}{u_n}$ est constant (termes non nuls), elle est géométrique.
- Une suite de la forme $u_n = a^n$ est géométrique de raison $a$ ; $u_n = an + b$ est arithmétique de raison $a$.
- Si $(u_n)$ est géométrique à termes strictement positifs, $v_n = \ln u_n$ est arithmétique de raison $\ln q$. Réciproquement, si $(v_n)$ est arithmétique, $e^{v_n}$ est géométrique de raison $e^r$.
- Pour montrer qu'une suite n'est ni arithmétique ni géométrique, un contre-exemple sur les trois premiers termes suffit.

## 4. Méthodes
- **Démontrer qu'une suite est géométrique** : exprimer $v_{n+1}$ à l'aide de $v_n$ et factoriser : on doit obtenir $q\,v_n$.
- **Terme général** : $u_n = u_0 \times q^n$ (ou $u_0 + nr$), en repérant d'abord le premier terme.

## 5. Exemple corrigé
$u_n = 3^n + n - 1$ est-elle arithmétique ou géométrique ? $u_0 = 0$, $u_1 = 3$, $u_2 = 10$ : $u_1 - u_0 = 3 \neq u_2 - u_1 = 7$ donc elle n'est pas arithmétique ; $u_0 = 0$ et $u_1 \neq 0$, elle n'est pas géométrique.

## 6. Pièges fréquents
- Dire « géométrique » sans avoir montré que le rapport est **constant** (indépendant de $n$).
- Oublier que $u_n = u_0 q^n$ part de l'indice $0$ ; à partir de l'indice $1$, c'est $u_1 q^{n-1}$.
""",
    },
    {
        "id": "math.suites.sommes",
        "label": "Somme de termes consécutifs",
        "series": ["D"],
        "keywords": ["somme", "premiers termes", "sommation"],
        "lesson": r"""## 1. L'idée en une phrase
Pour sommer des termes consécutifs, on décompose en sommes connues : arithmétique, géométrique, ou somme des entiers.

## 2. Définitions
- Somme de $p$ termes consécutifs : $S = u_k + u_{k+1} + \dots + u_{k+p-1}$ ($p$ termes, pas $p - 1$).
- Somme des entiers : $1 + 2 + \dots + n = \dfrac{n(n + 1)}{2}$.

## 3. Propriétés à connaître
- **Arithmétique** : somme $= \text{nombre de termes} \times \dfrac{\text{premier} + \text{dernier}}{2}$.
- **Géométrique** de raison $q \neq 1$ : somme $= \text{premier terme} \times \dfrac{1 - q^{\text{nombre de termes}}}{1 - q}$ ; pour $q = 1$, somme $=$ nombre de termes $\times$ premier terme.
- La somme est **linéaire** : $\sum (a u_k + b v_k) = a \sum u_k + b \sum v_k$.

## 4. Méthodes
- **Compter les termes** : de l'indice $0$ à $n$ il y a $n + 1$ termes ; de $1$ à $n$, $n$ termes.
- **Terme mixte** (par exemple $2^k - 2k$) : séparer en une somme géométrique et une somme arithmétique, puis vérifier avec $n = 1$ ou $n = 2$.

## 5. Exemple corrigé
$u_k = 2^k - 2k$, $S_n = u_1 + \dots + u_n$ : $S_n = \dfrac{2(2^n - 1)}{2 - 1} - 2 \times \dfrac{n(n + 1)}{2} = 2^{n+1} - 2 - n^2 - n$. Test : $S_1 = 0$ et $2^2 - 2 - 1 - 1 = 0$.

## 6. Pièges fréquents
- Se tromper sur le nombre de termes ($n$ ou $n + 1$).
- Appliquer la formule géométrique avec le mauvais premier terme.
""",
    },
    {
        "id": "math.suites.suite-auxiliaire",
        "label": "Suite auxiliaire géométrique pour une suite récurrente",
        "series": ["D"],
        "keywords": ["suite auxiliaire", "auxiliaire", "récurrente", "recurrente", "récurrence"],
        "lesson": r"""## 1. L'idée en une phrase
Pour une suite définie par récurrence, on introduit une suite auxiliaire $v_n = u_n - (\text{terme simple})$ qui est géométrique, puis on revient à $u_n$.

## 2. Définitions
- Suite récurrente : $u_{n+1} = a\,u_n + b$ (ou $a\,u_n + bn + c$), avec $u_0$ donné.
- Pour $u_{n+1} = a u_n + b$ ($a \neq 1$), on cherche $\ell$ tel que $\ell = a\ell + b$ et on pose $v_n = u_n - \ell$.

## 3. Propriétés à connaître
- Dans ce cas $v_{n+1} = a\,v_n$ : $(v_n)$ est géométrique de raison $a$, donc $u_n = \ell + (u_0 - \ell)a^n$.
- Si $|a| < 1$, $u_n \to \ell$ ; si $a > 1$ et $u_0 > \ell$, $u_n \to +\infty$.
- Quand l'énoncé donne $v_n$ (par exemple $v_n = u_n - 2n$ ou $v_n = u_{n+1} - \tfrac{1}{3}u_n$), il suffit de calculer $v_{n+1}$ et de le comparer à $v_n$.

## 4. Méthodes
- **Montrer que $(v_n)$ est géométrique** : écrire $v_{n+1}$ avec la définition de $u_{n+1}$, remplacer, puis **factoriser** pour faire apparaître $v_n$.
- **Revenir à $u_n$** : $u_n = v_n + (\text{terme retiré})$.

## 5. Exemple corrigé
$u_0 = 10$, $u_{n+1} = 0{,}8u_n + 1$ et $v_n = u_n - 5$ : $v_{n+1} = 0{,}8u_n - 4 = 0{,}8(u_n - 5) = 0{,}8v_n$. $(v_n)$ est géométrique de raison $0{,}8$, $v_0 = 5$, donc $u_n = 5 + 5 \times 0{,}8^n \to 5$.

## 6. Pièges fréquents
- Ne pas factoriser jusqu'à faire apparaître $v_n$ (le calcul semble « ne pas marcher »).
- Oublier de revenir à $u_n$ après avoir calculé $v_n$.
""",
    },
    {
        "id": "math.suites.monotonie-limite",
        "label": "Monotonie, convergence et limite d'une suite",
        "series": ["D"],
        "keywords": ["croissante", "décroissante", "monotone", "convergente", "divergente", "limite", "gendarmes", "majorée"],
        "lesson": r"""## 1. L'idée en une phrase
Pour une suite, on étudie son sens de variation (signe de $u_{n+1} - u_n$) puis son comportement à l'infini (limite finie : convergente ; sinon divergente).

## 2. Définitions
- **Croissante** : $u_{n+1} \ge u_n$ pour tout $n$ ; **décroissante** : $u_{n+1} \le u_n$ ; **monotone** si l'une des deux.
- **Convergente** vers $\ell$ : $\lim u_n = \ell$ réel ; **divergente** sinon (limite infinie ou pas de limite).

## 3. Propriétés à connaître
- $q^n \to 0$ si $|q| < 1$ ; $q^n \to +\infty$ si $q > 1$.
- **Gendarmes** : $v_n \le u_n \le w_n$ et $v_n, w_n \to \ell$ $\Rightarrow$ $u_n \to \ell$ ; en particulier $|u_n - \ell| \le v_n \to 0 \Rightarrow u_n \to \ell$.
- Toute suite **croissante et majorée** converge ; toute suite décroissante et minorée converge.
- Croissances comparées : $\dfrac{2^n}{n} \to +\infty$.

## 4. Méthodes
- **Sens de variation** : étudier le signe de $u_{n+1} - u_n$ ; pour une suite géométrique de raison $q > 1$ à termes positifs, elle est croissante.
- **Limite par encadrement** : trouver deux suites de même limite entre lesquelles $u_n$ est coincée.
- **Montrer qu'une suite n'est pas monotone** : deux comparaisons de sens contraire sur des termes consécutifs.

## 5. Exemple corrigé
$|u_n - 3| \le \left(\tfrac{1}{2}\right)^n$ avec $\left(\tfrac{1}{2}\right)^n \to 0$ : par les gendarmes $u_n \to 3$.

## 6. Pièges fréquents
- Confondre « tend vers $-2$ » et « atteint $-2$ ».
- Dire qu'une suite est divergente parce qu'elle est croissante (une suite croissante majorée converge).
""",
    },
]

# Exercices D vérifiés à la main (tags exacts).
_K = {
    "AG": "math.suites.arithmetique-geometrique",
    "SO": "math.suites.sommes",
    "AU": "math.suites.suite-auxiliaire",
    "ML": "math.suites.monotonie-limite",
}
_TAGS = {
    "bac-d-2015-sc-math-ex1": "AG SO ML",
    "bac-d-2016-sc-math-ex1": "AG SO ML",
    "bac-d-2017-sc-math-ex1": "AG SO ML",
    "bac-d-2018-sc-math-ex1": "AG AU SO ML",
    "bac-d-2019-sn-math-ex1": "AG SO ML",
    "bac-d-2020-sn-math-ex1": "AG SO ML",
    "bac-d-2021-sn-math-ex1": "AG AU SO ML",
    "bac-d-2021-sc-math-ex1": "AG AU",
    "bac-d-2022-sn-math-ex3": "AG AU ML",
    "bac-d-2023-sn-math-ex1": "AG SO ML",
}
EXERCISE_TAGS = {eid: [_K[k] for k in keys.split()] for eid, keys in _TAGS.items()}
