# Questions déjà tombées au bac et définitions du bac

But : quand l'exercice d'un élève n'est pas reconnu en entier (pas de corrigé
d'exercice servi tel quel), l'IA reprend quand même, question par question, la
réponse du corrigé des questions déjà tombées, et donne les définitions dans la
forme des corrigés (une ou deux phrases). Pour les questions jamais tombées, le
site applique le style des correcteurs (`docs/types-de-questions-bac.md`).

## Pièces

| Fichier | Rôle |
|---|---|
| `question_bank.py` | Découpe chaque exercice validé avec correction (maths, PC) en couples (clé, question, réponse) ; découpe le texte de l'élève ; reconnaît ses questions (`match_questions`). Index en mémoire reconstruit quand `json_bac.json` change (`get_bank`). |
| `content/definitions_bac.py` | `DEFINITIONS` (concept, mots_cles, definition, source, officielle) et `find_definitions(text, exclude)`. |
| `content/methode_correcteur.py` | Forme du correcteur par type de question et par couple type × chapitre (`methode_lines`). |
| `admin_chapters.py` | Route S2S `POST /catalog/questions` (clé `X-Api-Key`). |
| `scripts/questions_offline.py` | Même réponse que la route, hors ligne, index construit depuis `content/` ; `--eval` : mesures. |
| `scripts/types_questions.py` | Comptage des types de questions, par matière et par chapitre (tableaux du catalogue). |
| `tests/test_question_bank.py` | Découpage, types, reconnaissance, faux positifs, définitions, CLI, route (401, visibilité). |

## Route

`POST /catalog/questions` `{filiere: "C"|"D", text, matiere?: "math"|"pc"}` →

```json
{"questions": [{"label": "1.1.", "key": "1.1", "type": "nommer",
                "match": {"id": "bac-c-2024-sn-pc-ex2", "key": "1.1", "annee": 2024,
                          "session": "normale", "serie": "C", "exercice_numero": 2,
                          "question": "…", "answer": "…", "officielle": true, "score": 1.0,
                          "donnees_identiques": true}}],
 "definitions": [{"concept": "base forte", "definition": "…",
                  "source": "…", "officielle": true}],
 "chapitre": "Chimie Organique",
 "methode": ["Nommer en chimie organique : … Exemple : « … »", "Chimie organique : …"]}
```

`type` : un des types du catalogue. `key` : numéro normalisé, préfixé par la
partie (« II.2.b »). `match` est `null` quand la question n'est pas reconnue ;
`donnees_identiques` est vrai quand le texte de l'élève a exactement les données
de l'annale (faux : une donnée diffère, dont la question ne dépend pas).
`chapitre` : chapitre des exercices reconnus, sinon détecté dans le texte.
`methode` : forme du correcteur pour les types de questions présents
(`content/methode_correcteur.py`, voir `docs/types-de-questions-bac.md`). Visibilité identique à `/catalog/analyze` : seuls les exercices
validés, avec une correction, d'un chapitre publié pour la série de l'élève (et
de cette série) fournissent une réponse. `officielle` est faux pour un corrigé
non officiel (D 2026, C 2023 session normale, corrigés BacUp) : ne jamais le
présenter comme officiel.

## Règles de reconnaissance (question par question)

- Texte sans numéro de question : UNE question. Numéros reconnus : « 1. », « 1.2 »,
  « 1-2) », « 2° a) », « b) » (hérite du numéro parent), numéros en gras, titre
  « Exercice 2 — 1-1 », parties « I. », « II. », « Partie A », « A. 1° » : la clé
  est préfixée par la partie (« II.2.b »), jamais de réponse de la partie I pour
  une question de la partie II. QCM en liste (A) B) C)) ou en tableau
  (« | 1 | … | A | B | C | », une question par ligne). « (fig. 1) » n'est pas un numéro.
- Texte comparé en jetons : mots sans accents, nombres normalisés (« 2,5 » = « 2.5 »),
  commandes LaTeX ; « $ » et accolades ignorés (photo mal lue).
- Une question est reconnue si (1) son texte est celui d'une question d'annale
  (alignement ≥ 0,90, aucun nombre ni formule différent, ≤ 8 % de mots
  différents) et (2) le contexte fourni est compatible : le texte entier de
  l'élève s'aligne sur l'énoncé de l'annale, au plus 3 mots + 8 % en plus et au
  plus 2 données changées, et il contient au moins une suite de 5 jetons propre
  à ce sujet (hors de la question, ou dans une question qui porte une donnée
  chiffrée ; 10 suites pour une question seule sans donnée). Une ligne générique
  sans donnée (« Calculer la limite de f en +∞ ») n'est donc jamais reconnue seule.
- Donnée changée : seules les questions qui en dépendent perdent leur réponse —
  celle qui contient la donnée, celles dont la question ou la réponse de
  référence utilise cette valeur, puis de proche en proche (et « En déduire »
  qui suit). Une formule changée retire toutes les questions qui suivent, sauf
  définitions, noms et équations. Une figure (« tracer », « faire une figure »)
  est retirée dès qu'une donnée change ou que du texte est ajouté.
- Plusieurs questions d'annale possibles : le numéro de l'élève départage dans
  un même exercice ; entre sujets différents à réponses différentes, aucune.
- Sujets repris presque à l'identique (même énoncé, autre année) : regroupés,
  une suite de jetons n'est « propre » qu'à un groupe.

## Mesures (`python3 scripts/questions_offline.py --eval`, content/ du 18/12/2026)

399 exercices, 3251 questions d'annale. Chaque question est présentée sous
plusieurs formes ; « fausse » = réponse d'une autre question ou d'un autre
exercice (avec l'exercice dans l'index), ou reconnaissance dans un AUTRE
exercice quand le sien est retiré (leave-one-out, sujets presque identiques
retirés avec lui).

| Forme | Bonne | Fausse |
|---|---|---|
| a. exercice entier | 3233 (99,4 %) | 0 |
| b. question + préambule de l'exercice et de sa partie | 3057 (94,0 %) | 0 |
| c. ligne seule | 1249 (38,4 %) — 292 / 310 (94,2 %) des lignes qui portent une donnée chiffrée | 0 |
| d. forme b bruitée (OCR : $ et accents perdus, « 1-1 », « 2-a) ») | 3011 (92,6 %) | 0 |
| p. début de l'exercice jusqu'à la question | 3180 / 3244 (98,0 %) | 0 |
| e / ep. une donnée changée : questions qui en dépendent | 0 reconnue (134 / 158 essais) | 0 |
| ep. une donnée changée : questions du début qui n'en dépendent pas | 219 / 262 (83,6 %) encore reconnues | 0 |
| Hb / Hc / Hd. leave-one-out (formes b, c, d) | — | 1 / 0 / 1 (0,03 %) |

La fausse reconnaissance restante (D 2024 SN ex. 4 1.c servie par D 2022 SC ex. 2
1.c) est le même polynôme dans les deux sujets : la réponse est juste.
Sur les sujets 2022-2026 seuls (1033 questions) : a 99,0 %, b 95,2 %, c 48,1 %,
d 93,4 %, 0 fausse sauf la même (Hb, Hd).

Limites : une ligne seule sans donnée n'est reconnue que si sa formulation est
propre au sujet (10 suites de jetons rares) : « Dresser le tableau de variation
de f » (2 / 126), « Tracer (C) » (4 / 204), « Résoudre dans ℂ l'équation (E) »
(9 / 55) ne le sont pas seules ; elles le sont avec le préambule (forme b).

## Définitions

60 entrées pour 49 concepts : 16 de corrigés officiels (dont base forte et base
faible, transmises par l'utilisateur), 6 de corrigés BacUp non officiels
(`officielle: false`), 38 formulations BacUp « à valider » (`officielle: false`),
dont les lois et théorèmes à énoncer (lois de Newton, centre d'inertie, TEC,
énergie mécanique, Lenz, Faraday, Laplace, Kepler, décroissance radioactive,
Descartes). Les définitions en paire sont des entrées séparées : « Définir un
acide faible » ne renvoie que l'acide faible. `find_definitions` ne renvoie une
définition que si une question la DEMANDE (verbe de définition et concept dans
la même phrase ; « 2e », « 2ème », « seconde » = « deuxième »). Un concept qui a
plusieurs entrées est servi par la première dont la source n'est pas exclue :
`--exclude` d'un exercice retire aussi les définitions tirées de son corrigé.

## Hors ligne

    python3 scripts/questions_offline.py --filiere C --text-file exo.txt [--exclude id1,id2] [--matiere math|pc]
    python3 scripts/questions_offline.py --eval [--annees 2022-2026] [--sample N] [--verbose]

Sortie : la même que la route (`questions`, `definitions`, `chapitre`, `methode`).
`--exclude` retire aussi les définitions tirées du corrigé des exercices exclus.
