# Types de questions du bac mauritanien (C et D) et réponse attendue par le correcteur

Relevé fait le 17/12/2026 sur les corrigés de `content/` (maths et physique-chimie,
bac 2000 à 2026) : 344 exercices, 2893 couples question → réponse découpés
automatiquement (`scripts/types_questions.py` refait le comptage ; découpage et
classement : `question_bank.py`, voir aussi `docs/questions-du-bac.md`).

Deux remarques sur la source :
- les corrections de `content/` sont rédigées par BacUp puis **comparées** au corrigé
  officiel (même résultat, même méthode). Les corrigés officiels sont plus courts
  encore : une définition y tient en une ligne, une justification en une phrase
  (exemple officiel plus bas). La forme décrite ici est celle des corrigés officiels ;
- D 2026 et C 2023 session normale sont des corrigés BacUp **non officiels**
  (pas de corrigé officiel publié) : ils ne servent pas de référence de style.

## Principes du correcteur (valables pour tous les types)

1. **On répond à la question posée, rien de plus.** Pas de rappel de théorie, de
   constante ou de cas général que la question ne demande pas.
2. **Une définition = la phrase du cours, une ligne.** Celle du corrigé si la question
   est déjà tombée, mot pour mot.
3. **Une justification = un argument décisif**, introduit par « car », « puisque »,
   « d'après ». Pas une démonstration de cours.
4. **Un calcul = formule littérale → application numérique → résultat avec unité**
   (et le bon nombre de chiffres significatifs en PC).
5. **Le résultat est écrit tel que l'énoncé l'attend** : « Montrer que … » se termine
   par l'égalité demandée, recopiée.
6. Le barème suit ces étapes : la formule et le résultat rapportent les points ; le
   commentaire n'en rapporte aucun.

## Catalogue

| Type (`type` de /catalog/questions) | Formulations dans l'énoncé | Nombre (PC / maths) | Réponse attendue par le correcteur |
|---|---|---|---|
| Définir / énoncer | « Définir… », « Qu'appelle-t-on… », « Énoncer la loi de… », « après avoir donné sa définition » | 25 / 0 | La définition du cours en **une phrase** (deux au plus), puis la formule si la question la demande. Pas d'historique, pas de théorie (pas de Brønsted, pas de Kb si non demandé). |
| Nommer | « Nommer », « Donner le nom (systématique) », « Quel est le nom de cette réaction » | 26 / 0 | Le nom, en gras, avec au plus un mot de justification (« chaîne à 4 carbones : acide butanoïque »). |
| Écrire une équation | « Écrire l'équation-bilan », « Établir l'équation de la réaction », demi-équations | 44 / 3 | L'équation équilibrée, avec les formules demandées (F.S.D. si demandé). Demi-équations seulement en oxydoréduction. Pas de phrase. |
| Calculer / déterminer | « Calculer », « Déterminer », « Quelle est la valeur », « Exprimer » | 245 / 590 | Formule littérale, application numérique, **résultat encadré ou en gras avec unité**. En PC : une ligne de formule, une ligne de calcul. |
| Montrer / vérifier / établir | « Montrer que », « Vérifier que », « Établir l'expression », « Démontrer » | 71 / 750 | Le calcul ou le raisonnement qui mène exactement au résultat donné, qui est recopié à la fin. En PC « établir » = loi physique utilisée (2e loi de Newton, conservation…) + projection + expression. |
| En déduire | « En déduire », « Déduire » | 64 / 199 | Une à trois lignes qui utilisent le résultat précédent (« d'après 2.1 … ») ; on ne refait pas la question précédente. |
| Justifier / expliquer / interpréter | « Justifier », « Expliquer », « Pourquoi », « Interpréter graphiquement » | 19 / 180 | Une phrase avec l'argument décisif. Interprétation graphique : « la droite d'équation … est asymptote à (C) », « tangente horizontale au point … ». |
| Identifier une courbe (dosage, oscillations, réglages) | « La courbe (1) correspond à… », « Associer chaque courbe », « Identifier » | 2 / 0 (souvent rangée dans Calculer) | Le choix + **« car »** + le critère visible sur la courbe. Officiel : « La courbe (1) correspond au dosage d'une base forte par un acide fort car elle présente un point d'inflexion à l'équivalence et le pH_E = 7. » |
| Caractériser / préciser la nature | « Préciser la nature », « Caractériser », « éléments caractéristiques » | 26 / 24 | La nature + ses éléments (centre, angle, rapport ; ou « lente et limitée »), avec la propriété qui le prouve. |
| Comparer | « Comparer les mouvements de M et N » | 5 / 0 | Le calcul qui décide (écart / λ) et la conclusion (« en opposition de phase »). |
| Tracer / construire / représenter | « Tracer », « Construire », « Représenter », « Faire une figure » | 9 / 190 | Tableau de valeurs ou étapes, éléments remarquables (asymptotes, tangentes, points), puis la figure. Pas de texte inutile. |
| Tableau de variation | « Dresser le tableau de variation », « Étudier les variations » | 0 / 117 | Signe de la dérivée justifié, limites aux bornes, puis le tableau. |
| Résoudre | « Résoudre dans ℂ / ℝ » | 0 / 51 | Méthode en une ligne (discriminant, changement de variable), calcul, **ensemble des solutions S = {…}**. |
| QCM / vrai-faux (`qcm`) | « Indiquer la ou les réponses exactes » | 10 / 4 | Le numéro de question et la ou les lettres, avec une justification d'une ligne au plus (le barème ne note que la réponse). |
| Discussion graphique | « Discuter graphiquement suivant m » | 0 / 27 | Équation ramenée à f(x) = expression de m, puis tableau des cas (nombre de solutions selon m). |
| Probabilités | « Loi de probabilité », « Espérance » | 0 / 3 | Tableau de la loi (valeurs, probabilités), total = 1, puis E(X). |
| Autre | consignes sans verbe reconnu (« Soit … », phrases d'énoncé numérotées) | 100 / 109 | La forme du type le plus proche. |

Noms des types dans l'ordre du tableau (champ `type` de `/catalog/questions`) : `definir`,
`nommer`, `equation`, `calculer`, `montrer`, `deduire`, `justifier`, `identifier_courbe`,
`preciser_nature`, `comparer`, `tracer`, `variations`, `resoudre`, `qcm`, `discussion`, `proba`, `autre`.

## Définitions : forme des corrigés officiels

Corrigé officiel (annales PC D 2005-2014, session normale, exercice 2, question 1-1,
transmis par l'utilisateur le 17/12/2026) :

> Une base forte est toute espèce chimique qui réagit totalement avec l'eau en donnant OH⁻.
> Une base faible est toute espèce qui ne réagit pas totalement avec l'eau en donnant OH⁻.

C'est la forme à suivre : sujet + « est » + propriété qui distingue, en une ligne.
Les définitions relevées dans les corrigés de la base sont dans
`content/definitions_bac.py` (avec la source de chacune).

## Pour une question jamais tombée

1. Repérer le type (tableau ci-dessus) d'après le verbe de la question.
2. Répondre dans la forme de ce type, avec la longueur d'une question du même barème
   (0,25 pt ≈ une ligne ; 0,5 pt ≈ deux lignes ; 1 pt ≈ formule + calcul + résultat).
3. Pour une définition absente de `definitions_bac.py` : la phrase du cours du
   programme mauritanien, sans théorie ajoutée.
