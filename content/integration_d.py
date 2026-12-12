"""Chapitre « Intégration et Primitives » (série D) — notions + cours (format court, 6 sections).

Rédigé à partir des exercices D 2010-2024 et du programme de terminale D.
"""

CHAPITRE = "Intégration et Primitives"
MATIERE = "math"
SOURCE = "Bac D 2013-2024 (calcul d'intégrales, aires) + programme de terminale D"

NOTIONS = [
    {
        "id": 'math.integration.primitives-integrale',
        "label": "Primitives et calcul d'une intégrale",
        "series": ["D"],
        "keywords": ['primitive', 'intégrale', 'integrale', "calculer l'intégrale"],
        "lesson": r"""## 1. L'idée en une phrase
Calculer $\displaystyle\int_a^b f(x)\,dx$, c'est trouver une primitive $F$ de $f$ puis calculer $F(b)-F(a)$.

## 2. Définitions
- $F$ est une **primitive** de $f$ sur un intervalle $I$ si $F' = f$ sur $I$.
- $\displaystyle\int_a^b f(x)\,dx = F(b) - F(a) = \Big[F(x)\Big]_a^b$ ; la valeur ne dépend pas de la primitive choisie.

## 3. Propriétés à connaître
- $\displaystyle\int_a^b (\alpha f + \beta g) = \alpha\int_a^b f + \beta\int_a^b g$ (linéarité) ; relation de Chasles $\displaystyle\int_a^c f = \int_a^b f + \int_b^c f$.
- Primitives usuelles : $x^n \to \dfrac{x^{n+1}}{n+1}$ ($n \neq -1$), $\dfrac1x \to \ln|x|$, $e^x \to e^x$, $\dfrac{u'}{u} \to \ln|u|$, $u'e^u \to e^u$, $u'u^n \to \dfrac{u^{n+1}}{n+1}$.
- Si $f \ge 0$ sur $[a;b]$ et $a \le b$, alors $\displaystyle\int_a^b f \ge 0$.

## 4. Méthodes
- **Vérifier qu'une fonction est une primitive** : la dériver et retrouver $f$.
- **Primitive de $\dfrac{\ln x}{x}$, $\dfrac{1}{x\ln x}$...** : reconnaître la forme $u'u^n$ ou $\dfrac{u'}{u}$.

## 5. Exemple corrigé
$\displaystyle\int_1^e \dfrac{\ln x}{x}\,dx$ : avec $u = \ln x$, $u' = \dfrac1x$, une primitive est $\dfrac{(\ln x)^2}{2}$, donc l'intégrale vaut $\dfrac{1}{2} - 0 = \dfrac12$.

## 6. Pièges fréquents
- Oublier le $-F(a)$ ou se tromper de signe quand la borne est $0$ ou $1$.
- Écrire $\ln x$ pour $\dfrac1x$ à la place de $\ln|x|$ sans préciser que $x>0$.
""",
    },
    {
        "id": 'math.integration.ipp',
        "label": 'Intégration par parties',
        "series": ["D"],
        "keywords": ['intégration par parties', 'integration par parties', 'ipp'],
        "lesson": r"""## 1. L'idée en une phrase
L'intégration par parties transforme une intégrale d'un produit en une intégrale plus simple.

## 2. Définitions
Si $u$ et $v$ sont dérivables à dérivées continues sur $[a;b]$ :
$$\int_a^b u(x)\,v'(x)\,dx = \Big[u(x)\,v(x)\Big]_a^b - \int_a^b u'(x)\,v(x)\,dx.$$

## 3. Propriétés à connaître
- On choisit $u$ pour qu'elle se **simplifie en dérivant** ($\ln x$, un polynôme) et $v'$ facile à intégrer ($e^x$, $x^n$).
- Pour $\displaystyle\int \ln x\,dx$, on prend $u = \ln x$ et $v' = 1$.

## 4. Méthodes
- Écrire $u, v', u', v$ dans un petit tableau avant de remplacer.
- Parfois deux IPP successives sont nécessaires (polynôme de degré 2 fois $e^x$).

## 5. Exemple corrigé
$\displaystyle\int_1^e \ln x\,dx$ : $u = \ln x$, $v' = 1$, $u' = \dfrac1x$, $v = x$. Donc $\Big[x\ln x\Big]_1^e - \displaystyle\int_1^e 1\,dx = e - (e-1) = 1$.

## 6. Pièges fréquents
- Choisir $u$ et $v'$ à l'envers et obtenir une intégrale plus compliquée.
- Oublier le crochet $[uv]_a^b$ ou son signe.
""",
    },
    {
        "id": 'math.integration.aire',
        "label": "Aire sous une courbe et unités d'aire",
        "series": ["D"],
        "keywords": ['aire', "unité d'aire", "unites d'aire", 'domaine'],
        "lesson": r"""## 1. L'idée en une phrase
Une intégrale de fonction positive est une aire ; on la convertit en cm² avec l'unité d'aire du repère.

## 2. Définitions
Si $f \ge 0$ sur $[a;b]$, l'aire du domaine limité par la courbe, l'axe des abscisses et les droites $x=a$, $x=b$ vaut $\displaystyle\int_a^b f(x)\,dx$ **unités d'aire**. Une unité d'aire est l'aire du rectangle $\|\vec i\| \times \|\vec j\|$.

## 3. Propriétés à connaître
- Entre deux courbes avec $f \ge g$ : aire $= \displaystyle\int_a^b \big(f(x)-g(x)\big)dx$.
- Si $f$ change de signe, on découpe aux points d'annulation et on prend la valeur absolue de chaque morceau.

## 4. Méthodes
- Étudier le **signe** de $f$ (ou de $f-g$) avant d'intégrer.
- Convertir : aire en cm² $=$ aire en u.a. $\times$ (unité sur $(Ox)$ en cm) $\times$ (unité sur $(Oy)$ en cm).

## 5. Exemple corrigé
Aire entre $y = x$ et $y = x^2$ sur $[0;1]$ : $x \ge x^2$, aire $= \displaystyle\int_0^1 (x - x^2)dx = \dfrac12 - \dfrac13 = \dfrac16$ u.a.

## 6. Pièges fréquents
- Intégrer sans avoir vérifié le signe, ce qui donne une aire négative.
- Oublier de convertir l'unité d'aire en cm² quand l'énoncé donne les unités graphiques.
""",
    },
]

_K = {'PR': 'math.integration.primitives-integrale', 'IPP': 'math.integration.ipp', 'AI': 'math.integration.aire'}
_TAGS = {
    'bac-d-2013-sn-math-ex4': 'PR IPP AI',
    'bac-d-2014-sn-math-ex4': 'PR IPP AI',
    'bac-d-2014-sc-math-ex4': 'PR IPP',
    'bac-d-2015-sc-math-ex4': 'PR AI',
    'bac-d-2015-sn-math-ex3': 'PR',
    'bac-d-2015-sn-math-ex4': 'PR IPP AI',
    'bac-d-2016-sc-math-ex3': 'PR',
    'bac-d-2016-sc-math-ex4': 'PR IPP AI',
    'bac-d-2016-sn-math-ex3': 'PR AI',
    'bac-d-2016-sn-math-ex4': 'PR IPP AI',
    'bac-d-2017-sc-math-ex3': 'PR IPP AI',
    'bac-d-2018-sc-math-ex4': 'PR IPP AI',
    'bac-d-2018-sn-math-ex4': 'PR IPP AI',
    'bac-d-2019-sc-math-ex4': 'PR IPP',
    'bac-d-2019-sn-math-ex4': 'PR IPP AI',
    'bac-d-2020-sn-math-ex4': 'PR IPP AI',
    'bac-d-2021-sn-math-ex3': 'PR',
    'bac-d-2022-sc-math-ex4': 'PR',
    'bac-d-2022-sn-math-ex5': 'PR IPP',
    'bac-d-2017-sn-math-ex4': 'PR IPP AI',
    'bac-d-2020-sc-math-ex4': 'PR IPP',
    'bac-d-2021-sc-math-ex3': 'PR IPP',
    'bac-d-2023-sn-math-ex3': 'PR',
}
EXERCISE_TAGS = {eid: [_K[k] for k in keys.split()] for eid, keys in _TAGS.items()}
