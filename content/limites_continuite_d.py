"""Chapitre « Fonctions numériques (Limites et Continuité) » (série D) — notions + cours (format court, 6 sections).

Rédigé à partir des exercices D 2010-2024 et du programme de terminale D.
"""

CHAPITRE = "Fonctions numériques (Limites et Continuité)"
MATIERE = "math"
SOURCE = "Bac D 2010-2023 (limites, asymptotes, TVI) + programme de terminale D"

NOTIONS = [
    {
        "id": 'math.limites.limites-asymptotes',
        "label": 'Limites et asymptotes',
        "series": ["D"],
        "keywords": ['limite', 'asymptote', 'branche infinie', 'croissances comparées', 'croissances comparees'],
        "lesson": r"""## 1. L'idée en une phrase
Calculer les limites aux bornes d'un domaine révèle les asymptotes de la courbe.

## 2. Définitions
- $\displaystyle\lim_{x\to\pm\infty} f(x) = \ell$ : droite $y=\ell$ **asymptote horizontale**.
- $\displaystyle\lim_{x\to a} f(x) = \pm\infty$ : droite $x=a$ **asymptote verticale**.
- $\displaystyle\lim_{x\to\infty}\big(f(x)-(ax+b)\big) = 0$ : droite $y=ax+b$ **asymptote oblique**.

## 3. Propriétés à connaître
- Croissances comparées : $\displaystyle\lim_{x\to+\infty}\dfrac{\ln x}{x}=0$, $\displaystyle\lim_{x\to+\infty}\dfrac{e^x}{x}=+\infty$, $\displaystyle\lim_{x\to 0^+} x\ln x = 0$, $\displaystyle\lim_{x\to-\infty} x e^x = 0$.
- Si $\displaystyle\lim \dfrac{f(x)}{x} = +\infty$ : branche parabolique de direction $(Oy)$ ; si $=a$ et $f(x)-ax\to\infty$ : de direction $y=ax$.

## 4. Méthodes
- **Forme indéterminée** ($\infty-\infty$, $\dfrac{\infty}{\infty}$, $0\times\infty$) : factoriser le terme dominant ou utiliser les croissances comparées.
- Pour la position relative, étudier le signe de $f(x)-(ax+b)$.

## 5. Exemple corrigé
$f(x) = x - 1 + \dfrac{\ln x}{x}$ en $+\infty$ : $\dfrac{\ln x}{x}\to0$ donc $f(x)-(x-1)\to0$ : $y=x-1$ est asymptote oblique.

## 6. Pièges fréquents
- Conclure à une asymptote verticale sans avoir vu que la limite est infinie.
- Oublier de préciser **de quel côté** on prend la limite en $0^+$ ou $0^-$.
""",
    },
    {
        "id": 'math.limites.continuite-tvi',
        "label": 'Continuité et théorème des valeurs intermédiaires',
        "series": ["D"],
        "keywords": ['continuité', 'continuite', 'valeurs intermédiaires', 'valeurs intermediaires', 'solution unique', 'équation f(x)', 'dérivabilité'],
        "lesson": r"""## 1. L'idée en une phrase
Pour montrer qu'une équation $f(x)=k$ a une solution unique, on combine continuité, stricte monotonie et théorème des valeurs intermédiaires.

## 2. Définitions
- $f$ est **continue en $a$** si $\displaystyle\lim_{x\to a} f(x) = f(a)$.
- **TVI** : si $f$ est continue sur $[a;b]$ et $k$ est compris entre $f(a)$ et $f(b)$, l'équation $f(x)=k$ a au moins une solution dans $[a;b]$.

## 3. Propriétés à connaître
- Si de plus $f$ est **strictement monotone**, la solution est **unique** (corollaire).
- Les fonctions usuelles (polynômes, $\ln$, $\exp$, quotients) sont continues sur leur domaine ; toute fonction dérivable est continue.

## 4. Méthodes
- Étudier les variations, calculer les limites ou valeurs aux bornes, vérifier que $k$ est dans l'image, puis conclure en citant le théorème.
- Encadrer la solution $\alpha$ avec la calculatrice par dichotomie (précision demandée).

## 5. Exemple corrigé
$f(x) = x + \ln x$ sur $[\tfrac12;1]$ : $f(\tfrac12)=\tfrac12-\ln 2<0$ et $f(1)=1>0$, $f$ est continue, donc $f(x)=0$ a une solution dans $[\tfrac12;1]$ ; elle est unique car $f'(x)=1+\dfrac1x>0$ : $f$ est strictement croissante.

## 6. Pièges fréquents
- Oublier de vérifier la **continuité** ou la **stricte monotonie** avant de conclure à l'unicité.
- Appliquer le TVI sur un intervalle où $f$ n'est pas définie.
""",
    },
]

_K = {'AS': 'math.limites.limites-asymptotes', 'TV': 'math.limites.continuite-tvi'}
_TAGS = {
    'bac-d-2010-sn-math-ex1': 'AS TV',
    'bac-d-2011-sc-math-ex1': 'AS',
    'bac-d-2018-sn-math-ex3': 'AS TV',
    'bac-d-2019-sc-math-ex1': 'AS TV',
    'bac-d-2019-sn-math-ex3': 'AS',
    'bac-d-2021-sn-math-ex3': 'AS',
    'bac-d-2022-sn-math-ex4': 'AS',
    'bac-d-2020-sc-math-ex1': 'AS',
    'bac-d-2023-sn-math-ex3': 'AS',
}
EXERCISE_TAGS = {eid: [_K[k] for k in keys.split()] for eid, keys in _TAGS.items()}
