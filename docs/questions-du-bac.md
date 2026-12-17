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
| `content/definitions_bac.py` | `DEFINITIONS` (concept, mots_cles, definition, source, officielle) et `find_definitions(text)`. |
| `admin_chapters.py` | Route S2S `POST /catalog/questions` (clé `X-Api-Key`). |
| `scripts/questions_offline.py` | Même réponse que la route, hors ligne, index construit depuis `content/` ; `--eval` : mesures. |
| `scripts/types_questions.py` | Comptage des types de questions (tableau du catalogue). |
| `tests/test_question_bank.py` | Découpage, types, reconnaissance, faux positifs, définitions, CLI, route (401, visibilité). |

## Route

`POST /catalog/questions` `{filiere: "C"|"D", text, matiere?: "math"|"pc"}` →

```json
{"questions": [{"label": "1.1.", "type": "nommer",
                "match": {"id": "bac-c-2024-sn-pc-ex2", "key": "1.1", "annee": 2024,
                          "session": "normale", "serie": "C", "exercice_numero": 2,
                          "question": "…", "answer": "…", "officielle": true, "score": 1.0}}],
 "definitions": [{"concept": "base forte et base faible", "definition": "…",
                  "source": "…", "officielle": true}]}
```

`type` : un des types du catalogue. `match` est `null` quand la question n'est
pas reconnue. Visibilité identique à `/catalog/analyze` : seuls les exercices
validés, avec une correction, d'un chapitre publié pour la série de l'élève (et
de cette série) fournissent une réponse. `officielle` est faux pour un corrigé
non officiel (D 2026, C 2023 session normale, corrigés BacUp) : ne jamais le
présenter comme officiel.

## Règles de reconnaissance (strictes)

- Texte sans numéro de question : UNE question. Numéros reconnus : « 1. », « 1.2 »,
  « 1-2) », « 2° a) », « b) » (hérite du numéro parent), numéros en gras.
- Question de cours pure (définir / énoncer / qu'appelle-t-on, sans calcul ni
  donnée, réponse qui ne s'appuie pas sur l'exercice) : reconnue sur le concept
  (Jaccard des mots de contenu ≥ 0,8).
- Toute autre question : mêmes mots, mêmes nombres et mêmes formules que la
  question d'annale ; TOUTES les données de l'élève (nombres, suites de 5 jetons
  de formule) se retrouvent dans l'énoncé de l'annale ; au moins 12 suites de
  formule ou 2 nombres significatifs en commun. Une donnée changée (« 330 g » →
  « 340 g », « x² » → « x³ ») suffit à refuser.
- Deux questions d'annale possibles avec des réponses différentes : aucune.

## Mesures (`python3 scripts/questions_offline.py --eval`, content/ du 17/12/2026)

344 exercices, 2893 couples question → réponse.

| Essai | Résultat |
|---|---|
| A. Exercice retiré de l'index (leave-one-exercise-out) : questions reconnues dans un AUTRE exercice | **0** (0 fausse) |
| B. Exercice entier présent : question retrouvée avec la bonne clé | 2845 / 2893 (98,3 %), 0 fausse |
| C. Début de l'exercice jusqu'à une question (photo d'une partie) | 1004 / 1029 (97,6 %), 0 fausse |
| D. Une donnée chiffrée changée (1208 essais, données décimales et petits entiers dans les formules) | **0** question à données reconnue |

Limites : la reconnaissance exige le même texte aux variantes de présentation
près (LaTeX `\dfrac`/`\frac`, virgule décimale, espaces, gras) ; une photo mal
lue (chiffre ou mot faux) n'est pas reconnue, ce qui est voulu. Une question
de cours n'est reconnue que si la question d'annale est elle aussi de cours pure
(4 dans la base) ; les autres définitions passent par `definitions_bac.py`.

## Définitions

34 définitions : 1 du corrigé officiel transmis par l'utilisateur (base forte /
base faible), 15 extraites des corrigés de la base (9 de corrigés officiels, 6 de
corrigés BacUp non officiels, `officielle: false`), 18 formulations standard du
programme marquées « formulation BacUp à valider » (`officielle: false`).
`find_definitions` ne renvoie une définition que si une question la DEMANDE
(verbe de définition et concept dans la même phrase).

## Hors ligne

    python3 scripts/questions_offline.py --filiere C --text-file exo.txt [--exclude id1,id2] [--matiere math|pc]
