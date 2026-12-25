# Habitudes des correcteurs du bac mauritanien (maths, SVT, physique-chimie)

Relevé fait le 23/12/2026 pour que le correcteur IA de BacUp rédige comme un
correcteur du bac : ce qu'il écrit, ce qu'il exige comme justification, ce que
rapporte chaque point du barème. Les chiffres sont refaits par
`python3 scripts/habitudes_correcteurs.py` (tableaux complets à la fin).

## Sources

| Matière | Corrigés retenus | Réponses mesurées |
|---|---|---|
| Maths | corrigés **officiels de l'IPN**, série C, sessions 2001 à 2010 (recueil « Annales du Baccalauréat National, Mathématiques séries C & TMGM », IPN 2012-2013), transcrits dans `content/corrections_c_2001_2009.py` et `corrections_c_2010_s*.py` | 662 réponses, 62 exercices |
| Physique-chimie | corrigés **de l'IPN** (recueil « Corrigé des sujets du baccalauréat 7e C 2002-2012 » et « Solution » des Annales D 2005-2014) et **d'enseignants** (fichiers des corrigés 2015-2021 sans restriction d'usage), transcrits dans `content/pc_corriges_AAAA.py` | 1644 réponses (1017 de l'IPN, 627 d'enseignants), 293 exercices |
| SVT | `content/svt_corriges/` : exercices **officiels** (ministère : D 2015 SN, 2017 SN, 2019 SN, 2022 SN, 2023 SN, 2025 SC) et **non officiels** (corrigés d'enseignants : D 2011, 2013, 2014, 2016, 2018, 2024 et 2025 SN, C 2023 SN, et le recueil D 2000-2010) | 996 réponses (216 officielles, 780 d'enseignants), 189 exercices |

Écartés : tout ce que BacUp a rédigé (corrigés « redige » de SVT,
`content/corriges_copie/`, corrections de maths C 2011+ et D, rédigées puis
comparées au corrigé), et les lignes « _Correction : …_ » que BacUp a ajoutées
aux corrigés d'enseignants. En PC : les corrigés rédigés par BacUp (fichier
interdisant la modification, ou absent) et les parties « Complément BacUp ». Dans les corrigés de maths, quelques compléments
rédigés au style du corrigé (signalés dans la note de l'exercice) restent dans
les comptes ; aucun exemple cité ici n'en vient.

Limites :
- Aucun corrigé de la série D en maths n'est officiel dans la base : le style
  « maths » est celui des corrigés de la série C (mêmes correcteurs de l'IPN).
- Les corrigés ne donnent jamais de grille de pénalités. La partie « ce qui
  coûte des points » se déduit de ce que chaque réponse officielle contient
  toujours (et de ce que le barème du sujet note) : c'est une déduction, pas un
  texte du ministère.
- Aucun des corrigés d'enseignants retenus n'interdit la copie ou la
  modification (vérifié sur leur première page) ; on n'en tire que des
  habitudes générales, aucun texte n'est recopié dans le correcteur.

## Ce que font tous les correcteurs

1. **Une réponse par question, sous son numéro**, sans introduction ni rappel
   du contexte de l'énoncé.
2. **Court.** Maths : 27 mots au milieu pour un « Montrer que », 26 pour un
   calcul (les corrections rédigées par BacUp en font 43 et 37). SVT officielle :
   24 mots pour une question à 1 point.
3. **Le résultat est écrit tel que la question l'attend** : l'égalité demandée
   recopiée, l'ensemble S = {…}, le nom de l'hormone, le génotype.
4. **Pas de cours récité.** Un théorème se cite par son nom ou par ses
   hypothèses en une proposition (« f est continue et strictement croissante,
   donc … »), jamais par son énoncé complet.

## Maths (corrigés officiels IPN)

### Rédaction attendue

- **Calcul en chaîne.** Les étapes s'enchaînent par ⟹ et ⟺ sur une ou deux
  lignes (32 % des réponses ont ⟹, 20 % ⟺, ce dernier seulement quand chaque
  étape se renverse), et la phrase de conclusion commence
  par « Donc » ou « D'où » (40 % et 23 % des réponses). « On a : » ouvre un
  calcul qui part d'un résultat connu (21 %).
  > $M \in \Gamma_1 \iff -MG^2 + 10 = -10 \iff MG^2 = 20 \iff MG = 2\sqrt{5}$.
  > Donc $\Gamma_1$ est le cercle de centre $G$ passant par $C$. (C 2008 SN, ex. 3, 2.b)
- **Étude de fonction en rubriques**, dans cet ordre, chacune en une ligne :
  ensemble de définition, « Limites aux bornes de D_f » (avec l'asymptote ou la
  branche parabolique déduite), « Dérivée et sens de variation », « Tableau de
  variations ». Toutes les réponses aux questions de variations du corpus
  contiennent le tableau (100 %).
  > $f_1'(x) = (1 - x)e^{-x}$ ; $f_1'(x) \geq 0$ pour $x \leq 1$ ; $f_1'(x) \leq 0$ pour $x \geq 1$. (C 2009 SN, ex. 3, 1.a)
- **Limite = limite + interprétation** dans la même ligne :
  > $\lim_{x \to 0} f(x) = +\infty$ (car …) $\Rightarrow x = 0$ est une asymptote verticale de $(C)$. (C 2009 SC, ex. 4, 1.b)
- **Résoudre** : discriminant (Δ ou Δ'), sa racine carrée, les solutions, puis
  « S = {…} ». Un polynôme de degré 3 se factorise par Horner (tableau).
- **Récurrence** : « Démontrons par récurrence que … », puis « Initialisation »
  et « Hérédité » en deux tirets.
- **Intégration par parties** : « on pose u(x) = …, v'(x) = … ⟹ u'(x) = …,
  v(x) = … », puis le calcul ; une aire se termine par l'unité (u.a. ou cm²).
- **Géométrie (similitudes, rotations)** : les hypothèses avant la conclusion.
  > Comme $AC = BD$ et $\overrightarrow{AC} \neq \overrightarrow{BD}$, il existe une unique rotation $r_1$ telle que $r_1(A) = B$ et $r_1(C) = D$. (C 2009 SN, ex. 4, 1.a)
  > La nature s'écrit avec ses éléments : $S \circ S = S(\Omega ; \pi ; \tfrac14) \iff S \circ S = h_{(\Omega ; -\frac14)}$. (C 2006 SN, ex. 2, 6.a)
- **Lieux géométriques** : « $M \in \Gamma \iff$ … » jusqu'à la forme
  reconnue, puis « Donc Γ est le cercle de centre … et de rayon … ».
- **Figures** : « Construction : » suivi des éléments à placer (centre, rayon,
  points avec coordonnées) ; pas de texte autour.

### Justifications exigées

| Situation | Ce que le correcteur écrit |
|---|---|
| Existence d'une réciproque, d'une solution unique | « f est continue et strictement croissante sur I, donc f réalise une bijection de I sur f(I) » (C 2006 SC, ex. 3, 2.a ; C 2008 SN, ex. 1, 1.b) |
| Limite d'une suite encadrée | l'encadrement, puis « d'après le théorème des gendarmes » (C 2009 SN, ex. 3, 3.c) |
| Similitude, rotation | les conditions d'existence (≠, égalité des distances), puis centre, rapport, angle |
| Signe d'une dérivée | factorisation ou discriminant, jamais « on voit que » |
| Position relative de deux courbes | signe de la différence, dans un tableau si le signe change |
| Résultat d'une question précédente | « d'après 1.b) » ou « d'après la relation précédente » |

« car » et « puisque » sont rares (13 % des réponses) : la justification est
le plus souvent la chaîne de calcul elle-même.

### Barème

Les sujets de maths donnent des points **par exercice** (4, 5, 11 points pour
le problème), pas par question. Le corrigé ne détaille pas le barème : la
longueur des réponses donne l'ordre de grandeur (une question ≈ 2 à 3 lignes,
27 mots au milieu, 61 au plus pour 9 réponses sur 10).

### Ce qui coûte des points (d'après ce que chaque réponse contient)

- un tableau de variations sans le signe de la dérivée ni les limites aux bornes ;
- une limite sans son interprétation graphique quand l'énoncé la demande ;
- une bijection affirmée sans « continue et strictement monotone » ;
- un « Montrer que » qui ne finit pas sur l'égalité demandée ;
- une aire sans unité, un ensemble de solutions sans « S = » ;
- une similitude ou une rotation sans ses conditions d'existence ni ses éléments.

### Formulations types

« On a : … », « Donc … », « D'où … », « … ⟹ … ⟺ … », « Comme …, alors … »,
« d'après 2.a) », « D'où les points cherchés ont pour coordonnées … »,
« f réalise une bijection de I sur J », « … est asymptote verticale de (C) »,
« (C) admet une branche parabolique de direction (Oy) », « S = {…} »,
« le lieu géométrique Γ des points M est … », « u.a. ».

## SVT (ministère et enseignants)

### Rédaction attendue

- **Étiquette « : » réponse.** 78 % des réponses ont la forme « X : Y »
  (« Hormone X : progestérone ; hormone Y : œstradiol. »). Presque aucun mot de
  liaison : « donc » dans 9 % des réponses, « car » dans 4 %.
- **Nommer, identifier** : le nom seul, puis au plus l'indice qui le prouve.
  > a + c : Ovogenèse ; étranglement ou disposition excentrique. (D 2015 SN, ex. 1, A.1, officiel)
- **Légender** : « 1 = … ; 2 = … » (ou « a : … »), dans l'ordre des numéros, avec
  le titre du document s'il est demandé.
  > Légendes : 1 = ovocyte I ; 2 = granulosa ; 3 = thèque interne. (D 2015 SN, ex. 1, B.1, officiel)
- **Analyser un document** : des constats chiffrés lus sur le document, avec
  les valeurs, les unités et les intervalles (« de 20 mmol/kg à 4 mmol/kg »,
  « 0-18 ms »), phase par phase, sans explication.
  > Temps de latence (0-18 ms) ; contraction (18-60 ms) ; relâchement (60-120 ms). (D 2017 SN, ex. 2, 1, officiel)
- **Analyser puis déduire** : constat, « donc », conclusion, en une phrase.
  > L'amplitude du potentiel récepteur augmente en fonction de la masse (étirement), donc le potentiel récepteur est codé en modulation d'amplitude. (D 2017 SN, ex. 5, 3, officiel)
- **Expliquer, interpréter** : le mécanisme en une ou deux phrases avec le
  vocabulaire du programme (LT4, plasmocytes, CMH, rétrocontrôle…).
- **Hypothèses** : deux hypothèses, en tirets ou « soit …, soit … ».
  > La substance X inhibe la sécrétion de progestérone, soit en détruisant le corps jaune, soit en bloquant la sécrétion de la progestérone. (D 2025 SC, ex. 3, 2, officiel)
- **Calcul** : la formule puis la valeur avec l'unité, pour chaque cas.
  > Va = 100 mm / 1 ms = 100 m/s ; Vb = 100 mm / 2 ms = 50 m/s. (D 2015 SN, ex. 5, A.4, officiel)
- **Compléter un tableau** : une ligne par case, dans l'ordre du tableau.
- **QCM** : la lettre et la proposition (« d (l'augmentation de la calcémie) »),
  6 mots au milieu.
- **Schéma** : les éléments du schéma et leurs flèches (« hypocalcémie →
  parathyroïdes → PTH → … »), annotés ; pas de paragraphe.

### Génétique : forme imposée

- Conclusions du croisement P × P en mots-clés : « Dihybridisme ; les parents
  sont de races pures ; double dominance : b+ > b et vg+ > vg. » (D 2015 SN, ex. 4, A.1, officiel)
- Le type de croisement nommé et ce qu'il prouve : « Back-cross (test-cross) ;
  présence de 4 phénotypes à proportions égales : les gènes sont indépendants. »
- Écriture : génotypes avec barre (b+/b vg+/vg ou b+//b ; gènes liés écrits
  sur le même chromosome, b+ n+ // b n), phénotypes entre
  crochets [b+ vg+], gamètes listés avec leur proportion, puis l'échiquier ou la
  liste des descendants et le bilan (« 6/16 [b+ r+] ; 2/16 [b r] »), et la
  vérification avec les résultats de l'énoncé (« comme les résultats obtenus »,
  « vérifie la 1re loi de Mendel »).
- Lié au sexe : chromosomes écrits (X^r+/Y), et l'argument par les fils et les
  filles (« les mâles de F'1 se distinguent des femelles : le gène est porté par X »).
- Arbre généalogique : on élimine les cas un par un (« pas porté par Y car …,
  pas porté par X car … »), chaque fois avec l'individu qui le prouve (II2, III4).
- Gènes liés : pourcentage de recombinés = distance en cM, puis la carte.

### Barème

Les sujets de SVT impriment les points **à chaque question** (« (0,5 pt) »).
La longueur suit le barème :

| Barème | Corrigé officiel (mots, médiane) | Corrigés d'enseignants (mots, médiane) |
|---|---|---|
| 0,25 pt | 13 | 16 |
| 0,5 pt | 18 | 27 |
| 0,75 pt | 26 | 39 |
| 1 pt | 24 | 46 |
| 1,5 pt | 57 | 62 |
| 2 pt | 65 (1 réponse) | 87 |

Le ministère écrit environ deux fois moins que les enseignants : un élément de
réponse par quart de point (0,25 pt = une idée, 1 pt = quatre idées ou un
constat + une conclusion justifiée).

### Ce qui coûte des points (d'après ce que chaque réponse contient)

- une analyse sans les valeurs lues sur le document (ni unités, ni intervalles) ;
- une déduction qui ne part pas d'un constat (« donc » sans ce qui le fonde) ;
- un nom approché à la place du terme exact (potentiel local / potentiel
  d'action, phase folliculaire / lutéale, LT4 / LT8) ;
- en génétique : phénotype sans crochets, génotype sans les deux allèles,
  gamètes sans proportions, bilan sans vérification avec l'énoncé ;
- une seule hypothèse quand deux sont demandées ;
- une légende qui ne suit pas les numéros du document.

### Formulations types

« Hormone X : … ; hormone Y : … », « Légendes : 1 = … ; 2 = … », « Le document
N montre que … », « On constate que … », « …, donc … », « Il s'agit de … »,
« Conclusion : … », « Dihybridisme ; … ; double dominance : … »,
« Back-cross (test-cross) ; … », « Génotypes des parents : … × … »,
« Gamètes : … », « Bilan phénotypique : … », « Causes probables : … »,
« Remède : … ».

## Physique-chimie (IPN et enseignants)

### Rédaction attendue

- **Très court.** 17 mots au milieu pour un calcul (IPN), 8 pour une équation,
  22 pour un « Montrer » ou « Établir » : une ligne de relation, une ligne de
  valeur.
- **La relation d'abord, puis la valeur.** La loi est écrite plutôt que
  nommée : « ΣF⃗ext = ma⃗ » (« = ma⃗ » dans 96 réponses), « ΔEc = ΣW », « C_A·V_A = C_B·V_B » ;
  puis l'expression littérale, puis la valeur avec son unité (76 % des calculs
  de l'IPN ont une unité ; « ≈ » dans 36 %). « Application numérique : » est rare
  (2 %). Le résultat est arrondi au nombre de chiffres significatifs des données.
  > En appliquant le théorème de l'énergie cinétique au solide S : ½MV² = Mgh ⟹ V = √(2gh) = √(2 × 10 × 0,1) ≈ 1,4 m/s. (C 2003 SC, ex. 3, 3.1)
- **Enchaînement par ⟹** (41 % des réponses) et « d'où » ; presque jamais
  « référentiel galiléen » ni « bilan des forces » écrits en toutes lettres.
- **Établir une trajectoire** : projections numérotées (1), (2), t tiré de (1)
  et remplacé dans (2), l'équation, puis sa nature.
  > a_x = 0 ⟹ x = V₀t (1) ; a_y = eE/m ⟹ y = ½(eE/m)t² (2) … La trajectoire est un arc de parabole. (D 2005 SC, ex. 3, 2.1.1)
- **Équations chimiques** seules, équilibrées : ⇌ pour un équilibre (86
  réponses), → pour une réaction totale ; en oxydoréduction, les couples et
  leurs demi-équations, puis l'équation-bilan.
  > Couple H₂O₂/H₂O : H₂O₂ + 2H⁺ + 2e⁻ → 2H₂O ; couple I₂/I⁻ : 2I⁻ → I₂ + 2e⁻. (D 2013 SN, ex. 1, 1)
- **Définir** : la phrase, la formule et sa lecture graphique.
  > La vitesse de formation de I₂ est la dérivée de la concentration de I₂ par rapport au temps, V = d[I₂]/dt ; elle correspond au coefficient directeur de la tangente à la courbe. (C 2004 SN, ex. 1, 3.2.1)
- **Lecture d'un oscillogramme ou d'une courbe** : divisions × sensibilité,
  puis la comparaison avec la valeur calculée.
  > e_m = 62,5 mV ; graphiquement e_m = 3 × 21 = 63 mV. (C 2002 SN, ex. 3, 3.2)

### Justifications exigées

- « Justifier » appelle « car » (31 % de ces réponses) et un argument chiffré :
  « L'acide A₁H est fort, car pH = −log C₁ = 3 : il est totalement dissocié. »
  (D 2006 SC, ex. 1, 1.2).
- Réactif limitant : la comparaison des quantités divisées par les
  coefficients, puis la conclusion (C 2006 SN, ex. 1, 2).
- Une hypothèse (poids négligeable…) se vérifie par un rapport chiffré.

### Barème

Les sujets de PC impriment souvent les points par question. Au corrigé de
l'IPN : 0,5 pt ≈ 17 mots, 0,75 pt ≈ 26, 1 pt ≈ 28. Les enseignants écrivent à
peu près autant (15 mots au milieu pour un calcul).

### Ce qui coûte des points (d'après ce que chaque réponse contient)

- une valeur sans unité, ou une expression littérale absente avant la valeur ;
- une équation non équilibrée, ou → à la place de ⇌ pour un équilibre ;
- une trajectoire sans sa nature, des équations horaires sans conditions initiales ;
- une lecture graphique sans l'échelle utilisée ;
- un réactif limitant affirmé sans la comparaison.

### Formulations types

« En appliquant le théorème de l'énergie cinétique à … », « ΣF⃗ext = ma⃗ ⟹ … »,
« En projetant sur l'axe Ox », « d'où », « Application numérique : » (rare),
« … ≈ … unité », « La trajectoire est un arc de parabole », « graphiquement … »,
« c'est … qui est le réactif limitant », « L'équation bilan est : … ».

## Branché dans BacUp

- `content/methode_correcteur.py` : principes par matière (`PRINCIPES_MATIERE`,
  repris dans le prompt du site), forme par type de question de SVT
  (`SVT_TYPES`) et par chapitre de SVT, couples type × chapitre de maths et de
  PC tirés des corrigés officiels, motifs (bijection, limite, récurrence… ;
  réactif limitant, oscillogramme, oxydoréduction).
- `question_bank.catalog_questions` : la SVT reçoit maintenant sa méthode
  (types de SVT reconnus par `svt_question_type`).
- Site (`src/lib/prompts.ts`) : bloc STYLE propre à la matière (maths, SVT,
  physique et chimie) ;
  théorèmes cités par leur nom et leurs hypothèses, comme le corrigé.

## Chiffres complets

Refaits par `python3 scripts/habitudes_correcteurs.py` (types de questions :
`question_bank.question_type` en maths, `methode_correcteur.svt_question_type`
en SVT).

### Maths (officiel IPN, C 2001-2010) : 662 réponses, 62 exercices (officiel 662)

| Type | Réponses | Mots (médiane / 90 %) | Lignes (médiane) | « car »/« puisque » | Tableau | Fin la plus fréquente |
|---|---|---|---|---|---|---|
| montrer | 289 | 27 / 61 | 3 | 15 % | 5 % | autre 47 %, chaîne ⟹ jusqu'au résultat 27 %, Donc / D'où … 22 % |
| calculer | 138 | 26 / 54 | 3 | 12 % | 5 % | autre 57 %, Donc / D'où … 23 %, chaîne ⟹ jusqu'au résultat 14 % |
| deduire | 78 | 25 / 62 | 2 | 17 % | 6 % | autre 50 %, chaîne ⟹ jusqu'au résultat 23 %, Donc / D'où … 19 % |
| tracer | 49 | 29 / 50 | 1 | 2 % | 0 % | autre 96 %, chaîne ⟹ jusqu'au résultat 4 % |
| autre | 36 | 22 / 45 | 1 | 14 % | 11 % | autre 58 %, chaîne ⟹ jusqu'au résultat 25 %, tableau 8 % |
| justifier | 27 | 35 / 87 | 2 | 19 % | 7 % | autre 63 %, Donc / D'où … 19 %, chaîne ⟹ jusqu'au résultat 15 % |
| variations | 23 | 32 / 56 | 7 | 4 % | 100 % | tableau 65 %, autre 30 %, Donc / D'où … 4 % |
| resoudre | 9 | 23 / 31 | 5 | 0 % | 22 % | autre 44 %, chaîne ⟹ jusqu'au résultat 33 %, Donc / D'où … 22 % |
| preciser_nature | 7 | 19 / 44 | 2 | 0 % | 14 % | autre 43 %, Donc / D'où … 29 %, chaîne ⟹ jusqu'au résultat 14 % |
| discussion | 3 | 30 / 30 | 5 | 67 % | 33 % | autre 67 %, tableau 33 % |
| nommer | 1 | 3 / 3 | 1 | 0 % | 0 % | autre 100 % |
| identifier_courbe | 1 | 53 / 53 | 8 | 0 % | 100 % | autre 100 % |
| qcm | 1 | 43 / 43 | 1 | 0 % | 0 % | autre 100 % |

| Mot de liaison | Pour 1000 mots | % des réponses |
|---|---|---|
| « X : Y » (deux-points) | 29.2 | 58 % |
| ⟹ (implique) | 21.7 | 32 % |
| ⟺ (équivaut) | 17.1 | 20 % |
| donc | 16.2 | 40 % |
| d'où | 9.1 | 23 % |
| on a | 7.5 | 21 % |
| soit / c'est-à-dire | 5.1 | 13 % |
| car / puisque | 4.9 | 13 % |
| or | 4.3 | 12 % |
| comme | 3.6 | 11 % |
| alors | 3.6 | 10 % |
| d'après | 3.3 | 10 % |
| conclusion | 2.7 | 9 % |
| on pose | 1.4 | 4 % |
| on constate / on observe | 0.5 | 2 % |
| ainsi | 0.2 | 1 % |
| flèche → | 0.0 | 0 % |

| Justification nommée (maths) | % des réponses |
|---|---|
| point fixe / centre | 19 % |
| similitude (rapport, angle, centre) | 7 % |
| unicité (∃!) | 4 % |
| gendarmes / encadrement | 2 % |
| continue et strictement monotone → bijection | 1 % |
| récurrence | 1 % |
| barycentre | 1 % |
| valeurs intermédiaires | 0 % |
| intégration par parties | 0 % |
| inégalité des accroissements finis | 0 % |

### SVT (officiel ministère + enseignants) : 990 réponses, 188 exercices (non_officiel 774, officiel 216)

| Type | Réponses | Mots (médiane / 90 %) | Lignes (médiane) | « car »/« puisque » | Tableau | Fin la plus fréquente |
|---|---|---|---|---|---|---|
| nommer | 303 | 28 / 80 | 1 | 4 % | 0 % | autre 99 %, Donc / D'où … 1 % |
| genetique | 172 | 45 / 100 | 1 | 9 % | 0 % | autre 99 %, Donc / D'où … 1 % |
| expliquer | 125 | 51 / 100 | 1 | 6 % | 0 % | autre 100 % |
| analyser | 98 | 58 / 130 | 1 | 3 % | 0 % | autre 97 %, Donc / D'où … 3 % |
| autre | 74 | 33 / 78 | 1 | 1 % | 0 % | autre 100 % |
| deduire | 48 | 31 / 94 | 1 | 0 % | 0 % | autre 98 %, Donc / D'où … 2 % |
| schematiser | 44 | 45 / 87 | 1 | 2 % | 0 % | autre 100 % |
| legender | 35 | 36 / 70 | 1 | 0 % | 0 % | autre 100 % |
| qcm | 29 | 6 / 12 | 1 | 3 % | 0 % | autre 100 % |
| hypothese | 24 | 33 / 57 | 1 | 0 % | 0 % | autre 100 % |
| completer | 16 | 47 / 74 | 1 | 0 % | 0 % | autre 100 % |
| calculer | 14 | 51 / 80 | 1 | 0 % | 0 % | autre 100 % |
| definir | 8 | 32 / 50 | 1 | 0 % | 0 % | autre 100 % |

| Mot de liaison | Pour 1000 mots | % des réponses |
|---|---|---|
| « X : Y » (deux-points) | 44.3 | 78 % |
| flèche → | 5.2 | 5 % |
| donc | 2.2 | 9 % |
| soit / c'est-à-dire | 1.7 | 5 % |
| car / puisque | 1.3 | 4 % |
| alors | 1.1 | 5 % |
| d'où | 0.4 | 2 % |
| on constate / on observe | 0.3 | 1 % |
| or | 0.2 | 1 % |
| ainsi | 0.2 | 1 % |
| conclusion | 0.2 | 1 % |
| comme | 0.1 | 0 % |
| d'après | 0.1 | 1 % |
| ⟹ (implique) | 0.0 | 0 % |
| ⟺ (équivaut) | 0.0 | 0 % |
| on a | 0.0 | 0 % |
| on pose | 0.0 | 0 % |

| Barème de la question (SVT) | Réponses | Mots (médiane) |
|---|---|---|
| non_officiel 0.25 pt | 19 | 16 |
| non_officiel 0.5 pt | 174 | 27 |
| non_officiel 0.75 pt | 37 | 39 |
| non_officiel 1 pt | 324 | 47 |
| non_officiel 1.5 pt | 59 | 62 |
| non_officiel 2 pt | 80 | 88 |
| officiel 0.25 pt | 18 | 13 |
| officiel 0.5 pt | 81 | 18 |
| officiel 0.75 pt | 19 | 26 |
| officiel 1 pt | 56 | 24 |
| officiel 1.5 pt | 16 | 57 |
| officiel 2 pt | 1 | 65 |

### Physique-chimie (officiel IPN + enseignants) : 1644 réponses, 293 exercices (officiel 1017, non_officiel 627)

| Type | Réponses | Mots (médiane / 90 %) | Lignes (médiane) | « car »/« puisque » | Tableau | Fin la plus fréquente |
|---|---|---|---|---|---|---|
| calculer | 624 | 16 / 41 | 2 | 2 % | 2 % | autre 68 %, chaîne ⟹ jusqu'au résultat 28 %, Donc / D'où … 2 % |
| autre | 211 | 21 / 49 | 1 | 2 % | 3 % | autre 86 %, chaîne ⟹ jusqu'au résultat 9 %, tableau 3 % |
| montrer | 162 | 24 / 52 | 3 | 8 % | 1 % | autre 65 %, chaîne ⟹ jusqu'au résultat 29 %, Donc / D'où … 4 % |
| deduire | 152 | 17 / 45 | 2 | 2 % | 2 % | autre 62 %, chaîne ⟹ jusqu'au résultat 36 %, Donc / D'où … 2 % |
| equation | 141 | 8 / 25 | 1 | 0 % | 0 % | autre 97 %, chaîne ⟹ jusqu'au résultat 1 %, Donc / D'où … 1 % |
| justifier | 87 | 33 / 65 | 1 | 31 % | 0 % | autre 94 %, chaîne ⟹ jusqu'au résultat 3 %, Donc / D'où … 1 % |
| nommer | 66 | 18 / 46 | 1 | 2 % | 2 % | autre 88 %, chaîne ⟹ jusqu'au résultat 6 %, Donc / D'où … 5 % |
| definir | 62 | 35 / 48 | 2 | 3 % | 0 % | autre 90 %, chaîne ⟹ jusqu'au résultat 10 % |
| preciser_nature | 59 | 26 / 49 | 1 | 3 % | 0 % | autre 92 %, chaîne ⟹ jusqu'au résultat 8 % |
| tracer | 37 | 38 / 67 | 1 | 0 % | 22 % | autre 95 %, tableau 5 % |
| qcm | 23 | 27 / 40 | 3 | 4 % | 17 % | autre 74 %, chaîne ⟹ jusqu'au résultat 13 %, tableau 13 % |
| identifier_courbe | 9 | 33 / 64 | 1 | 33 % | 0 % | autre 67 %, chaîne ⟹ jusqu'au résultat 22 %, Donc / D'où … 11 % |
| variations | 6 | 33 / 50 | 1 | 0 % | 0 % | autre 100 % |
| comparer | 5 | 36 / 40 | 3 | 0 % | 20 % | autre 40 %, chaîne ⟹ jusqu'au résultat 40 %, tableau 20 % |

| Mot de liaison | Pour 1000 mots | % des réponses |
|---|---|---|
| « X : Y » (deux-points) | 57.7 | 69 % |
| ⟹ (implique) | 27.7 | 41 % |
| donc | 7.0 | 14 % |
| d'où | 6.5 | 14 % |
| soit / c'est-à-dire | 5.0 | 10 % |
| flèche → | 4.1 | 6 % |
| ⟺ (équivaut) | 3.7 | 7 % |
| d'après | 2.9 | 6 % |
| car / puisque | 1.9 | 4 % |
| or | 1.1 | 2 % |
| comme | 0.9 | 2 % |
| on constate / on observe | 0.7 | 2 % |
| on a | 0.6 | 1 % |
| alors | 0.6 | 1 % |
| conclusion | 0.2 | 0 % |
| on pose | 0.1 | 0 % |
| ainsi | 0.1 | 0 % |

| Barème de la question (PC) | Réponses | Mots (médiane) |
|---|---|---|
| officiel 0.25 pt | 4 | 14 |
| officiel 0.5 pt | 99 | 17 |
| officiel 0.75 pt | 50 | 26 |
| officiel 1 pt | 65 | 28 |
| officiel 1.5 pt | 1 | 93 |
| officiel 2 pt | 1 | 42 |
