# Types de questions du bac mauritanien (C et D) et réponse attendue par le correcteur

Relevé fait le 18/12/2026 sur les corrigés de `content/` (maths et physique-chimie,
bac 2000 à 2026) : 399 exercices, 3251 couples question → réponse découpés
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
| Nommer | « Nommer », « Quel nom », « Donner le nom (systématique) », « Quel est le nom de cette réaction » | 29 / 0 | Le nom, en gras, avec au plus un mot de justification (« chaîne à 4 carbones : acide butanoïque »). |
| Écrire une équation | « Écrire l'équation-bilan », « Établir l'équation de la réaction », demi-équations | 44 / 3 | L'équation équilibrée, avec les formules demandées (F.S.D. si demandé). Demi-équations seulement en oxydoréduction. Pas de phrase. |
| Calculer / déterminer | « Calculer », « Déterminer », « Quelle est la valeur », « Exprimer » | 246 / 612 | Formule littérale, application numérique, **résultat encadré ou en gras avec unité**. En PC : une ligne de formule, une ligne de calcul. |
| Montrer / vérifier / établir | « Montrer que », « Vérifier que », « Établir l'expression », « Démontrer » | 72 / 805 | Le calcul ou le raisonnement qui mène exactement au résultat donné, qui est recopié à la fin. En PC « établir » = loi physique utilisée (2e loi de Newton, conservation…) + projection + expression. |
| En déduire | « En déduire », « Déduire » | 64 / 214 | Une à trois lignes qui utilisent le résultat précédent (« d'après 2.1 … ») ; on ne refait pas la question précédente. |
| Justifier / expliquer / interpréter | « Justifier », « Expliquer », « Pourquoi », « Interpréter graphiquement » | 19 / 193 | Une phrase avec l'argument décisif. Interprétation graphique : « la droite d'équation … est asymptote à (C) », « tangente horizontale au point … ». |
| Identifier une courbe (dosage, oscillations, réglages) | « La courbe (1) correspond à… », « Associer chaque courbe », « Identifier la courbe », « Quelle courbe » | 2 / 0 (rangée à part ; les 2 en circuits RLC) | Le choix + **« car »** + le critère visible sur la courbe. Officiel : « La courbe (1) correspond au dosage d'une base forte par un acide fort car elle présente un point d'inflexion à l'équivalence et le pH_E = 7. » |
| Caractériser / préciser la nature | « Préciser la nature », « Caractériser », « éléments caractéristiques » | 26 / 25 | La nature + ses éléments (centre, angle, rapport ; ou « lente et limitée »), avec la propriété qui le prouve. |
| Comparer | « Comparer les mouvements de M et N » | 5 / 1 | Le calcul qui décide (écart / λ) et la conclusion (« en opposition de phase »). |
| Tracer / construire / représenter | « Tracer », « Construire », « Représenter », « Faire une figure » | 9 / 195 | Tableau de valeurs ou étapes, éléments remarquables (asymptotes, tangentes, points), puis la figure. Pas de texte inutile. |
| Tableau de variation | « Dresser le tableau de variation », « Étudier les variations » | 0 / 126 | Signe de la dérivée justifié, limites aux bornes, puis le tableau. |
| Résoudre | « Résoudre dans ℂ / ℝ » | 0 / 55 | Méthode en une ligne (discriminant, changement de variable), calcul, **ensemble des solutions S = {…}**. |
| QCM / vrai-faux (`qcm`) | « Indiquer la ou les réponses exactes », liste A/B/C ou tableau « \| 1 \| … \| A \| B \| C \| » (une ligne par question) | 66 / 216 | Le numéro de question et la ou les lettres, avec une justification d'une ligne au plus (le barème ne note que la réponse). |
| Discussion graphique | « Discuter graphiquement suivant m » | 0 / 27 | Équation ramenée à f(x) = expression de m, puis tableau des cas (nombre de solutions selon m). |
| Probabilités (`proba`) | « Loi de probabilité », « Espérance », « Calculer la probabilité » | 0 / 16 (mais 107 questions dans le chapitre Probabilités, dont 89 de QCM : voir le tableau par chapitre) | Tableau de la loi (valeurs, probabilités), total = 1, puis E(X). |
| Autre | consignes sans verbe reconnu (« Soit … », phrases d'énoncé numérotées) | 64 / 92 | La forme du type le plus proche. |

Noms des types dans l'ordre du tableau (champ `type` de `/catalog/questions`) : `definir`,
`nommer`, `equation`, `calculer`, `montrer`, `deduire`, `justifier`, `identifier_courbe`,
`preciser_nature`, `comparer`, `tracer`, `variations`, `resoudre`, `qcm`, `discussion`, `proba`, `autre`.

## Types par chapitre

Le type seul ne suffit pas : « Calculer » ne s'écrit pas de la même façon en
cinétique et en mécanique, et les questions de probabilités sont surtout des QCM.
Nombre de couples question → réponse par chapitre (chapitre de l'exercice : champ
`chapitre` / `chapitres` des ENONCES de `content/`, sinon le lexique des chapitres ;
`python3 scripts/types_questions.py --chapitres` refait le tableau) :

| Matière | Chapitre | Total | calc | montr | déd | just | trac | var | rés | qcm | proba | déf | nom | équ | nat | courbe | comp | disc | autre |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| maths | Fonctions Logarithmes et Exponentielles | 1372 | 254 | 527 | 139 | 148 | 114 | 119 | 2 |  |  |  |  | 2 | 3 |  |  | 23 | 41 |
| maths | Nombres complexes | 471 | 210 | 78 | 29 | 15 | 37 |  | 51 | 7 |  |  |  |  | 7 |  | 1 | 3 | 33 |
| maths | Similitudes planes directes | 298 | 77 | 130 | 19 | 20 | 32 |  |  | 2 |  |  |  | 1 | 13 |  |  |  | 4 |
| maths | Suites numériques | 151 | 20 | 21 | 8 | 4 | 1 |  |  | 95 |  |  |  |  |  |  |  |  | 2 |
| maths | Probabilités | 107 | 1 |  | 2 |  |  |  |  | 89 | 15 |  |  |  |  |  |  |  |  |
| maths | Coniques | 57 | 30 | 8 | 5 | 2 | 4 |  | 1 |  |  |  |  |  | 2 |  |  |  | 5 |
| maths | Fonctions numériques (Limites et Continuité) | 42 |  | 8 | 4 |  | 3 | 2 |  | 23 |  |  |  |  |  |  |  |  | 2 |
| maths | Équations différentielles | 35 | 8 | 14 | 2 | 2 | 3 | 3 | 1 |  |  |  |  |  |  |  |  | 1 | 1 |
| maths | Intégration et Primitives | 28 | 8 | 12 | 3 |  | 1 | 2 |  |  |  |  |  |  |  |  |  |  | 2 |
| maths | Arithmétique | 19 | 4 | 7 | 3 | 2 |  |  |  |  | 1 |  |  |  |  |  |  |  | 2 |
| PC | Chimie Organique | 123 | 25 | 4 | 8 | 2 |  |  |  | 20 |  |  | 26 | 13 | 10 |  |  |  | 15 |
| PC | Cinétique chimique | 97 | 15 | 4 | 11 | 3 |  |  |  | 30 |  | 11 |  | 8 | 2 |  |  |  | 13 |
| PC | Cinématique et lois de Newton | 94 | 61 | 13 | 10 |  | 1 |  |  |  |  | 1 |  | 2 | 1 |  |  |  | 5 |
| PC | Équilibres chimiques et pH des solutions aqueuses | 79 | 27 | 8 | 10 | 3 |  |  |  | 10 |  | 1 | 2 | 9 | 1 |  |  |  | 8 |
| PC | Mouvements dans des champs uniformes | 59 | 22 | 12 | 3 | 1 | 2 |  |  | 5 |  | 2 |  | 4 | 4 |  |  |  | 4 |
| PC | Circuits RLC (Régime transitoire et sinusoïdal) | 42 | 17 | 4 | 8 | 3 | 2 |  |  |  |  |  |  |  | 2 | 2 |  |  | 4 |
| PC | Gravitation et Satellites | 34 | 17 | 7 | 3 |  | 1 |  |  |  |  | 1 |  | 1 |  |  |  |  | 4 |
| PC | Champ magnétique | 26 | 12 | 5 | 3 |  |  |  |  |  |  | 2 |  |  |  |  | 2 |  | 2 |
| PC | Effet photoélectrique (Dualité onde-corpuscule) | 23 | 11 | 1 | 3 | 1 |  |  |  |  |  | 3 |  |  | 1 |  | 1 |  | 2 |
| PC | Oscillations mécaniques | 23 | 11 | 8 | 3 |  |  |  |  |  |  | 1 |  |  |  |  |  |  |  |
| PC | Induction et auto-induction électromagnétique | 23 | 10 |  | 1 | 3 | 1 |  |  |  |  |  |  | 4 | 1 |  | 2 |  | 1 |
| PC | Radioactivité et réactions nucléaires | 17 | 10 | 1 |  |  |  |  |  | 1 |  | 1 |  | 2 | 1 |  |  |  | 1 |
| PC | Ondes mécaniques | 16 | 6 | 3 | 1 | 2 | 1 |  |  |  |  |  |  | 1 |  |  |  |  | 2 |
| PC | Ondes et Lumière | 15 | 2 | 2 |  | 1 | 1 |  |  |  |  | 2 | 1 |  | 3 |  |  |  | 3 |

Abréviations : calc = calculer, montr = montrer, déd = en déduire, just = justifier,
trac = tracer, var = tableau de variation, rés = résoudre, déf = définir, nom = nommer,
équ = équation, nat = préciser la nature, courbe = identifier une courbe, comp = comparer,
disc = discussion graphique. Le chapitre est celui de l'exercice entier : une question
de suites dans un exercice classé « Fonctions Logarithmes et Exponentielles » compte
dans ce chapitre.

## Forme du correcteur par couple type × chapitre

Quand la forme diffère de celle du type, elle est donnée ci-dessous (données dans
`content/methode_correcteur.py`, `PAIRES` ; `python3 scripts/types_questions.py --paires`
refait ce tableau avec les nombres). Les exemples sont des extraits de corrigés de la
base (id de l'exercice, question).

| Couple (type × chapitre) | Nombre | Forme attendue | Exemple de corrigé |
|---|---|---|---|
| Calculer en cinétique (`calculer` × cinetique) | 15 | lecture graphique nommée (palier, tangente) ou tableau d'avancement, puis la valeur avec unité ; vitesse = coefficient directeur de la tangente (v = dx/dt, en mol/min, comme dans les corrigés). | « Le palier de la courbe donne x_f = 5 × 10⁻⁵ mol. » (bac-d-2022-sc-pc-ex1, 2.1) |
| En déduire en cinétique (`deduire` × cinetique) | 11 | relation stœchiométrique avec le résultat précédent (v_dis(I⁻) = 2v), une ligne. | « n(I⁻) = n₀(I⁻) − 2x, donc v_I⁻ = 2v ≈ 2,73 × 10⁻⁶ mol/min. » (bac-d-2022-sc-pc-ex1, 3.2) |
| Définir en cinétique (vitesse, temps de demi-réaction, facteur cinétique) (`definir` × cinetique) | 11 | la phrase du cours, puis la formule (v = dx/dt). | — |
| Montrer que en suites (`montrer` × suites) | 21 | partir de u_{n+1} (ou de la récurrence), écrire la relation demandée (u_{n+1} = q·u_n), conclure avec la raison et le premier terme. | « v_{n+1} = 2√2 · v_n : (v_n) est géométrique de raison 2√2 et de premier terme v₀ = 1. » (bac-d-2018-sn-math-ex2, 3.b) |
| Exprimer en fonction de n (`calculer` × suites) | 20 | terme général v_n = v₀·qⁿ, puis retour à u_n ; une somme se coupe en sommes connues. | « v_n = 5 × 0,8ⁿ, donc u_n = 5 + 5 × 0,8ⁿ. » (bac-d-2022-sn-math-ex3, 3.b) |
| QCM en suites (`qcm` × suites) | 95 | une ligne de calcul (formule du terme général ou de la somme) puis « Réponse B ». | « U₁₀ = U₅ + 5r = 17 + 15 = 32. Réponse B. » (bac-d-2010-sc-math-ex1, 1) |
| Calculer une probabilité (`proba` × probabilit) | 15 | nommer l'événement, citer la formule (dénombrement C_n^p, P(A∪B), probabilité conditionnelle), valeur exacte. | « P(BB) = C₃²/45 = 3/45 = 1/15. » (bac-d-2006-sc-math-ex2, 1.a) |
| Calculer en probabilités (`calculer` × probabilit) | 1 | formule (espérance E(X) = Σ xᵢpᵢ, loi binomiale, conditionnelle) puis valeur exacte. | « E(X) = 10 ⟺ 31p + 295 = 450 ⟺ p = 5. » (bac-d-2006-sc-math-ex2, 3.c) |
| QCM en probabilités (`qcm` × probabilit) | 89 | la formule appliquée en une ligne (réunion, contraire, conditionnelle) puis « Réponse B ». | « P(G ∪ S) = 0,58 + 0,6 − 0,34 = 0,84. Réponse B. » (bac-d-2022-sn-math-ex1, 4) |
| Identifier une courbe de dosage (`identifier_courbe` × ph) | 0 | la courbe + « car » + pH à l'équivalence et forme (point d'inflexion, demi-équivalence). | « La courbe (1) correspond au dosage d'une base forte par un acide fort car elle présente un point d'inflexion à l'équivalence et le pH_E = 7. » (corrigé officiel D 2005-2014, session normale, exercice 2, transmis par l'utilisateur) |
| Identifier une courbe en électricité (`identifier_courbe` × rlc) | 2 | la courbe + « car » + le critère (amplitude, déphasage, valeur à N = 0). | « U_m = Z·I_m > U_Rm = R·I_m : la courbe I, de plus grande amplitude, est u_A(t). » (bac-c-2023-sc-pc-ex6, 2.1) |
| Justifier en acide-base (`justifier` × ph) | 3 | une phrase avec l'argument décisif (acide faible car pH > −log C ; à l'équivalence, l'espèce conjuguée présente donne pH < 7 si c'est un acide faible, pH > 7 si c'est une base faible, pH = 7 pour acide fort et base forte). Pas de formule de pH ni de Ka/Kb non demandés. | « À l'équivalence du dosage d'un acide faible par une base forte, la solution contient la base conjuguée C₂H₅COO⁻ : elle est basique. » (bac-c-2023-sc-pc-ex3, 3.1) |
| Nature de la solution à l'équivalence (`preciser_nature` × ph) | 1 | l'espèce présente à l'équivalence, puis acide, basique ou neutre, en une phrase. | « À l'équivalence du dosage d'un acide faible par une base forte, la solution contient la base conjuguée C₂H₅COO⁻ : elle est basique. » (bac-c-2023-sc-pc-ex3, 3.1) |
| Calculer en acide-base (`calculer` × ph) | 27 | relation à l'équivalence C_A·V_A = C_B·V_B ou pH = −log[H₃O⁺], application numérique, résultat. | « [H₃O⁺] = 5 × 10⁻⁴ mol/L, d'où pH = −log(5 × 10⁻⁴) ≈ 3,3. » (bac-d-2024-sc-pc-ex2, 4) |
| Calculer en mécanique (`calculer` × newton) | 72 | système, référentiel galiléen, forces, deuxième loi de Newton projetée sur l'axe, puis la valeur. | « E = ½·K·X_m² = ½ × 20 × 0,02² = 4 × 10⁻³ J. » (bac-d-2017-sn-pc-ex3, 3) |
| Établir (trajectoire, expression) (`montrer` × newton) | 21 | deuxième loi de Newton, projection, conditions initiales, équations horaires, puis l'expression demandée. | « x = V_B cos α · t, y = −½gt² + V_B sin α · t, donc y = −g/(2V_B² cos²α)·x² + x tan α. » (bac-d-2020-sn-pc-ex3, 2.1) |
| Établir en champ uniforme (`montrer` × champs) | 17 | force (qE ou qv∧B), deuxième loi de Newton projetée, puis l'expression (r = mV₀/(eB)). | « eV₀B = m·V₀²/r, donc r = mV₀/(eB). » (bac-d-2025-sn-pc-ex5, 2.1.2) |
| Calculer en gravitation (`calculer` × gravitation) | 17 | expression littérale (troisième loi de Kepler, énergie mécanique) puis la valeur. | « (R + Z)³ = GMT²/4π², donc Z = ∛(GMT²/4π²) − R ≈ 36 100 km. » (bac-d-2018-sn-pc-ex3, 3.2) |
| Nommer en chimie organique (`nommer` × organique) | 26 | le nom en gras avec la raison en quelques mots (chaîne, groupe fonctionnel). | « Chaîne de 4 atomes de carbone portant le groupe carboxyle : acide butanoïque. » (bac-c-2024-sn-pc-ex2, 1.1) |
| Résoudre dans ℂ (`resoudre` × complexes) | 51 | discriminant (ou factorisation par la racine connue), racine carrée δ, les solutions, rangées comme l'énoncé le demande. | « Δ' = (−2)² − 5 = −1 = i², donc z = 2 ± i : z₁ = 2 + i, z₂ = 2 − i. » (bac-d-2012-sn-math-ex2, 1.a) |
| Caractériser une transformation (`preciser_nature` × similitudes) | 13 | nature, puis centre, rapport et angle (écriture complexe z' = az + b ou point fixe). | « f a pour angle 2π/3 + π/3 = π : c'est une symétrie centrale de centre K (f(K) = K). » (bac-c-2015-sc-math-ex3, 2.a) |
| Montrer en géométrie (`montrer` × similitudes) | 130 | le critère utilisé (rapport, angle, point fixe, quotient complexe), le calcul, la conclusion. | « s = r ∘ h est une similitude directe de rapport ½ et d'angle π/2. » (bac-c-2012-sc-math-ex4, 2.a) |
| Interpréter une limite (`justifier` × logarithme) | 148 | la limite, puis « la droite d'équation … est asymptote (verticale, horizontale, oblique) à (C) ». | « lim f(x) = −∞ en −1⁺ : la droite x = −1 est asymptote verticale à (C). » (bac-c-2010-sc-math-ex4, II.1.a) |
| Tableau de variation (`variations` × logarithme) | 121 | dérivée et son signe justifié, limites aux bornes, valeurs remarquables, puis le tableau. | « g'(x) = −3x² − 2x − 2 < 0 (Δ = −20 < 0) : g est strictement décroissante. » (bac-c-2011-sc-math-ex2, 1.a) |
| Discuter graphiquement (`discussion` × logarithme) | 23 | ramener l'équation à f(x) = x + m (droite parallèle à une droite connue), puis le nombre de solutions par intervalle de m. | « (m + 1)x − 1 − ln x = 0 ⟺ f(x) = x + m : solutions = points communs de (C) et D_m. » (bac-d-2011-sn-math-ex4, 5.c) |

## Utilisation par le service et le site

`POST /catalog/questions` renvoie, en plus des questions reconnues et des définitions :
- `chapitre` : chapitre des exercices reconnus, sinon chapitre détecté dans le texte ;
- `methode` : au plus 5 lignes — une par type de question présent dans le texte de
  l'élève (la ligne du couple type × chapitre quand elle existe, avec son exemple),
  puis une ligne propre au chapitre (`methode_lines` de `content/methode_correcteur.py`).

Le site (debloquemoi, `src/lib/prompts.ts`) met dans le bloc STYLE du prompt les
principes communs ci-dessus (6 lignes, `PRINCIPES`) et ces lignes `methode` seulement :
le catalogue complet n'est plus envoyé à chaque requête.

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
