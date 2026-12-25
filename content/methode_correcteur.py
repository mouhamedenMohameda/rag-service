"""Forme de réponse attendue par le correcteur du bac mauritanien (C et D),
par type de question et, quand elle diffère, par couple type × chapitre.

Source : relevé des corrigés de content/ (docs/types-de-questions-bac.md, recompté
par scripts/types_questions.py). Les exemples sont des extraits courts de corrigés
de la base (id de l'exercice et question entre parenthèses).

Habitudes des correcteurs par matière (corrigés officiels IPN de maths, corrigés
du ministère et des enseignants en SVT) : docs/habitudes-correcteurs.md, chiffres
refaits par scripts/habitudes_correcteurs.py. ``PRINCIPES_MATIERE`` est repris
tel quel dans le prompt du site (src/lib/prompts.ts, CORRECTEUR_STYLE_MATIERE).

Utilisation : ``methode_lines(types, chapitre, matiere)`` → lignes à mettre dans
le bloc STYLE du prompt (debloquemoi) : la ligne du couple type × chapitre quand
il y en a une, sinon celle du type (sauf les types déjà couverts par les
principes), pour les seuls types présents dans le texte de l'élève. Les principes
communs (PRINCIPES) restent dans le prompt du site.
"""
from __future__ import annotations

import re
import unicodedata

# Principes communs (≤ 8 lignes) : repris tels quels dans le prompt du site.
PRINCIPES = [
    "Répondre à la question posée, rien de plus : pas de rappel de cours ni de cas général non demandé.",
    "Définition = la phrase du cours en une ligne (celle du corrigé si la question est déjà tombée).",
    "Justification = un argument décisif introduit par « car », « puisque », « d'après ».",
    "Calcul = formule littérale → application numérique → résultat avec unité (chiffres significatifs en PC).",
    "« Montrer que » se termine par l'égalité demandée, recopiée.",
    "Le barème note la formule et le résultat, pas le commentaire : 0,25 pt ≈ une ligne, 1 pt ≈ formule + calcul + résultat.",
]

# Principes propres à la matière (docs/habitudes-correcteurs.md) : repris tels
# quels dans le prompt du site, à la place des principes communs, pour la matière.
PRINCIPES_MATIERE: dict[str, list[str]] = {
    "math": [
        "Comme le corrigé officiel : une réponse par question, en 2 ou 3 lignes, sans introduction ni rappel de cours.",
        "Calcul en chaîne avec ⟹ (⟺ seulement si chaque étape est réversible) ; « On a : » pour partir d'un résultat connu ; la conclusion commence par « Donc » ou « D'où ».",
        "Un théorème se cite par son nom ou ses hypothèses en une proposition (« f est continue et strictement croissante sur I, donc f réalise une bijection de I sur f(I) »), jamais par son énoncé complet.",
        "Étude de fonction en rubriques : ensemble de définition, limites aux bornes (avec l'asymptote ou la branche parabolique), dérivée et son signe, tableau de variations.",
        "Résultat sous la forme attendue : égalité demandée recopiée, S = {…}, aire avec son unité (u.a. ou cm²), « Γ est le cercle de centre … et de rayon … ».",
    ],
    "svt": [
        "Comme le corrigé officiel : forme « étiquette : réponse » (« Hormone X : progestérone »), phrases courtes, sans introduction ni cours.",
        "Longueur selon le barème de la question : 0,25 pt ≈ une idée (une ligne) ; 1 pt ≈ un constat chiffré et sa conclusion (deux lignes).",
        "Analyser = les valeurs lues sur le document, avec unités et intervalles ; déduire = le constat, « donc », la conclusion, en une phrase.",
        "Le terme exact du programme (potentiel d'action, phase lutéale, LT4, CMH, rétrocontrôle positif), jamais une périphrase.",
        "Génétique : génotypes avec barre (b+/b vg+/vg ; gènes liés : b+ vg+ // b vg), phénotypes entre crochets [b+ vg+], gamètes avec leurs proportions, bilan comparé aux résultats de l'énoncé.",
    ],
    "pc": [
        "Comme le corrigé officiel : une réponse par question, en 1 à 3 lignes, sans introduction ni rappel de cours.",
        "Calcul : la relation écrite (ΣF⃗ext = ma⃗, ΔEc = ΣW, C_A·V_A = C_B·V_B…), l'expression littérale, puis la valeur avec son unité, arrondie (« ≈ ») au nombre de chiffres significatifs des données.",
        "Les étapes s'enchaînent par ⟹ et « d'où » ; « car » seulement pour une justification demandée.",
        "Équation : l'équation équilibrée seule, ⇌ pour un équilibre (acide ou base faible, estérification), → pour une réaction totale ; demi-équations seulement en oxydoréduction.",
        "Lecture graphique : la valeur lue avec l'échelle (divisions × sensibilité) ou la pente de la tangente, comparée à la valeur calculée si l'énoncé le demande.",
    ],
}


def principes(matiere: str | None) -> list[str]:
    """Principes du correcteur pour la matière (liste vide si la matière n'a pas
    encore les siens : le site garde alors les principes communs)."""
    return list(PRINCIPES_MATIERE.get((matiere or "").lower(), []))


# Forme par type (champ `type` de /catalog/questions).
TYPES: dict[str, str] = {
    "definir": "Définir / énoncer : la définition du cours en une phrase (deux au plus), puis la formule si elle est demandée.",
    "nommer": "Nommer : le nom en gras, avec au plus un mot de justification.",
    "equation": "Équation : l'équation équilibrée, sans phrase ; demi-équations seulement en oxydoréduction.",
    "calculer": "Calculer / déterminer : formule littérale, application numérique, résultat en gras avec unité.",
    "montrer": "Montrer / vérifier / établir : le calcul qui mène exactement au résultat donné, recopié à la fin.",
    "deduire": "En déduire : une à trois lignes qui partent du résultat précédent (« d'après 2.1 … »), sans refaire la question.",
    "justifier": "Justifier / interpréter : une phrase avec l'argument décisif ; interprétation graphique = asymptote ou tangente nommée avec son équation.",
    "identifier_courbe": "Identifier une courbe : le choix + « car » + le critère visible sur la courbe.",
    "preciser_nature": "Préciser la nature / caractériser : la nature + ses éléments caractéristiques, avec la propriété qui le prouve.",
    "comparer": "Comparer : le calcul qui décide, puis la conclusion en une phrase.",
    "tracer": "Tracer / construire : éléments remarquables (asymptotes, tangentes, points), puis la figure ; pas de texte inutile.",
    "variations": "Tableau de variation : signe de la dérivée justifié, limites aux bornes, puis le tableau.",
    "resoudre": "Résoudre : méthode en une ligne, calcul, puis l'ensemble des solutions S = {…}.",
    "qcm": "QCM : le numéro et la ou les lettres (« Réponse B »), avec au plus une ligne de calcul ou de justification.",
    "discussion": "Discussion graphique : équation ramenée à f(x) = expression de m (intersection avec une droite), puis les cas selon m.",
    "proba": "Probabilités : l'événement nommé, la formule utilisée, la valeur (fraction simplifiée ou décimal).",
}

# Couples type × chapitre dont la forme diffère de celle du type.
# Clé : (type, mot du chapitre sans accents) ; valeur : (forme, exemple de corrigé).
PAIRES: dict[tuple[str, str], tuple[str, str]] = {
    ("calculer", "cinetique"): (
        "Calculer en cinétique : lecture graphique nommée (palier, tangente) ou tableau d'avancement, puis la valeur avec unité ; vitesse = coefficient directeur de la tangente (v = dx/dt, en mol/min, comme dans les corrigés).",
        "« Le palier de la courbe donne x_f = 5 × 10⁻⁵ mol. » (bac-d-2022-sc-pc-ex1, 2.1)",
    ),
    ("deduire", "cinetique"): (
        "En déduire en cinétique : relation stœchiométrique avec le résultat précédent (v_dis(I⁻) = 2v), une ligne.",
        "« n(I⁻) = n₀(I⁻) − 2x, donc v_I⁻ = 2v ≈ 2,73 × 10⁻⁶ mol/min. » (bac-d-2022-sc-pc-ex1, 3.2)",
    ),
    ("definir", "cinetique"): (
        "Définir en cinétique (vitesse, temps de demi-réaction, facteur cinétique) : la phrase du cours, puis la formule (v = dx/dt) et sa lecture graphique (coefficient directeur de la tangente).",
        "« La vitesse de formation de I₂ est la dérivée de la concentration de I₂ par rapport au temps, V = d[I₂]/dt ; elle correspond au coefficient directeur de la tangente à la courbe. » (corrigé officiel bac-c-2004-sn-pc-ex1, 3.2.1)",
    ),
    ("montrer", "suites"): (
        "Montrer que en suites : partir de u_{n+1} (ou de la récurrence), écrire la relation demandée (u_{n+1} = q·u_n), conclure avec la raison et le premier terme.",
        "« v_{n+1} = 2√2 · v_n : (v_n) est géométrique de raison 2√2 et de premier terme v₀ = 1. » (bac-d-2018-sn-math-ex2, 3.b)",
    ),
    ("calculer", "suites"): (
        "Exprimer en fonction de n : terme général v_n = v₀·qⁿ, puis retour à u_n ; une somme se coupe en sommes connues.",
        "« v_n = 5 × 0,8ⁿ, donc u_n = 5 + 5 × 0,8ⁿ. » (bac-d-2022-sn-math-ex3, 3.b)",
    ),
    ("qcm", "suites"): (
        "QCM en suites : une ligne de calcul (formule du terme général ou de la somme) puis « Réponse B ».",
        "« U₁₀ = U₅ + 5r = 17 + 15 = 32. Réponse B. » (bac-d-2010-sc-math-ex1, 1)",
    ),
    ("proba", "probabilit"): (
        "Calculer une probabilité : nommer l'événement, citer la formule (dénombrement C_n^p, P(A∪B), probabilité conditionnelle), valeur exacte.",
        "« P(BB) = C₃²/45 = 3/45 = 1/15. » (bac-d-2006-sc-math-ex2, 1.a)",
    ),
    ("calculer", "probabilit"): (
        "Calculer en probabilités : formule (espérance E(X) = Σ xᵢpᵢ, loi binomiale, conditionnelle) puis valeur exacte.",
        "« E(X) = 10 ⟺ 31p + 295 = 450 ⟺ p = 5. » (bac-d-2006-sc-math-ex2, 3.c)",
    ),
    ("qcm", "probabilit"): (
        "QCM en probabilités : la formule appliquée en une ligne (réunion, contraire, conditionnelle) puis « Réponse B ».",
        "« P(G ∪ S) = 0,58 + 0,6 − 0,34 = 0,84. Réponse B. » (bac-d-2022-sn-math-ex1, 4)",
    ),
    ("identifier_courbe", "ph"): (
        "Identifier une courbe de dosage : la courbe + « car » + pH à l'équivalence et forme (point d'inflexion, demi-équivalence).",
        "« La courbe (1) correspond au dosage d'une base forte par un acide fort car elle présente un point d'inflexion à l'équivalence et le pH_E = 7. » (corrigé officiel D 2005-2014, session normale, exercice 2, transmis par l'utilisateur)",
    ),
    ("identifier_courbe", "rlc"): (
        "Identifier une courbe en électricité : la courbe + « car » + le critère (amplitude, déphasage, valeur à N = 0).",
        "« U_m = Z·I_m > U_Rm = R·I_m : la courbe I, de plus grande amplitude, est u_A(t). » (bac-c-2023-sc-pc-ex6, 2.1)",
    ),
    ("justifier", "ph"): (
        "Justifier en acide-base : une phrase avec l'argument décisif (acide fort car pH = −log C, faible car pH > −log C ; à l'équivalence, l'espèce conjuguée présente donne pH < 7 si c'est un acide faible, pH > 7 si c'est une base faible, pH = 7 pour acide fort et base forte). Pas de formule de pH ni de Ka/Kb non demandés.",
        "« L'acide A₁H est fort, car pH = −log C₁ = 3 : il est totalement dissocié. » (corrigé officiel bac-d-2006-sc-pc-ex1, 1.2)",
    ),
    ("preciser_nature", "ph"): (
        "Nature de la solution à l'équivalence : l'espèce présente à l'équivalence, puis acide, basique ou neutre, en une phrase.",
        "« À l'équivalence du dosage d'un acide faible par une base forte, la solution contient la base conjuguée C₂H₅COO⁻ : elle est basique. » (bac-c-2023-sc-pc-ex3, 3.1)",
    ),
    ("calculer", "ph"): (
        "Calculer en acide-base : relation à l'équivalence C_A·V_A = C_B·V_B ou pH = −log[H₃O⁺], application numérique, résultat.",
        "« [H₃O⁺] = 5 × 10⁻⁴ mol/L, d'où pH = −log(5 × 10⁻⁴) ≈ 3,3. » (bac-d-2024-sc-pc-ex2, 4)",
    ),
    ("calculer", "newton"): (
        "Calculer en mécanique : la loi écrite (ΣF⃗ext = ma⃗ projetée sur l'axe, ou théorème de l'énergie cinétique ΔEc = ΣW), l'expression littérale, puis la valeur avec son unité.",
        "« En appliquant le théorème de l'énergie cinétique au solide S : ½MV² = Mgh ⟹ V = √(2gh) ≈ 1,4 m/s. » (corrigé officiel bac-c-2003-sc-pc-ex3, 3.1)",
    ),
    ("montrer", "newton"): (
        "Établir (trajectoire, expression) : la force, ΣF⃗ = ma⃗ projetée, conditions initiales, équations horaires numérotées (1), (2), t éliminé, l'expression, puis la nature de la trajectoire.",
        "« a_x = 0 ⟹ x = V₀t (1) ; a_y = eE/m ⟹ y = ½(eE/m)t² (2) … y = eU/(2mdV₀²)·x². La trajectoire est un arc de parabole. » (corrigé officiel bac-d-2005-sc-pc-ex3, 2.1.1)",
    ),
    ("montrer", "champs"): (
        "Établir en champ uniforme : force (qE ou qv∧B), deuxième loi de Newton projetée, puis l'expression (r = mV₀/(eB)).",
        "« eV₀B = m·V₀²/r, donc r = mV₀/(eB). » (bac-d-2025-sn-pc-ex5, 2.1.2)",
    ),
    ("calculer", "gravitation"): (
        "Calculer en gravitation : expression littérale (troisième loi de Kepler, énergie mécanique) puis la valeur.",
        "« (R + Z)³ = GMT²/4π², donc Z = ∛(GMT²/4π²) − R ≈ 36 100 km. » (bac-d-2018-sn-pc-ex3, 3.2)",
    ),
    ("nommer", "organique"): (
        "Nommer en chimie organique : le nom en gras avec la raison en quelques mots (chaîne, groupe fonctionnel).",
        "« Chaîne de 4 atomes de carbone portant le groupe carboxyle : acide butanoïque. » (bac-c-2024-sn-pc-ex2, 1.1)",
    ),
    ("resoudre", "complexes"): (
        "Résoudre dans ℂ : discriminant (ou factorisation par la racine connue), racine carrée δ, les solutions, rangées comme l'énoncé le demande.",
        "« Δ' = (−2)² − 5 = −1 = i², donc z = 2 ± i : z₁ = 2 + i, z₂ = 2 − i. » (bac-d-2012-sn-math-ex2, 1.a)",
    ),
    ("preciser_nature", "similitudes"): (
        "Caractériser une transformation : nature, puis centre, rapport et angle (écriture complexe z' = az + b ou point fixe), écrits S(Ω ; k ; θ).",
        "« S ∘ S = S(Ω ; π ; 1/4) ⟺ S ∘ S = h(Ω ; −1/4). » (corrigé officiel bac-c-2006-sn-math-ex2, 6.a)",
    ),
    ("montrer", "similitudes"): (
        "Montrer en géométrie : les conditions d'existence d'abord (« Comme AC = BD et AC ≠ BD, il existe une unique rotation … »), puis centre, rapport, angle et la conclusion.",
        "« Comme AC = BD et →AC ≠ →BD, il existe une unique rotation r₁ telle que r₁(A) = B et r₁(C) = D. » (corrigé officiel bac-c-2009-sn-math-ex4, 1.a)",
    ),
    ("justifier", "logarithme"): (
        "Interpréter une limite : la limite, puis « ⟹ la droite d'équation … est asymptote (verticale, horizontale, oblique) de (C) » ou « (C) admet une branche parabolique de direction … », dans la même ligne.",
        "« lim f(x) = +∞ quand x → 0 ⟹ x = 0 est une asymptote verticale de (C). » (corrigé officiel bac-c-2009-sc-math-ex4, 1.b)",
    ),
    ("calculer", "integration"): (
        "Calculer une intégrale : primitive reconnue, ou intégration par parties écrite « on pose u(x) = …, v'(x) = … ⟹ u'(x) = …, v(x) = … », puis le crochet ; une aire finit par son unité (u.a. ou cm²).",
        "« On pose u(x) = x, v'(x) = e^(−x) ⟹ u'(x) = 1, v(x) = −e^(−x) … = 1 − 2/e u.a. » (corrigé officiel bac-c-2009-sn-math-ex3, 1.b)",
    ),
    ("deduire", "suites"): (
        "En déduire une limite de suite : l'encadrement obtenu, puis « d'après le théorème des gendarmes » ; une suite croissante et majorée converge.",
        "« 0 ≤ I_n ≤ 1/(n + 1) ; lim I_n = 0, d'après le théorème des gendarmes. » (corrigé officiel bac-c-2009-sn-math-ex3, 3.c)",
    ),
    ("variations", "logarithme"): (
        "Tableau de variation : dérivée et son signe justifié, limites aux bornes, valeurs remarquables, puis le tableau.",
        "« g'(x) = −3x² − 2x − 2 < 0 (Δ = −20 < 0) : g est strictement décroissante. » (bac-c-2011-sc-math-ex2, 1.a)",
    ),
    ("discussion", "logarithme"): (
        "Discuter graphiquement : ramener l'équation à f(x) = x + m (droite parallèle à une droite connue), puis le nombre de solutions par intervalle de m.",
        "« (m + 1)x − 1 − ln x = 0 ⟺ f(x) = x + m : solutions = points communs de (C) et D_m. » (bac-d-2011-sn-math-ex4, 5.c)",
    ),
}

# Motifs de question (sur le texte sans accents) qui appellent une rédaction
# précise du corrigé officiel, quel que soit le type : ligne la plus précise.
MOTIFS: dict[str, list[tuple[str, str, str]]] = {
    "math": [
        (r"bijection|\breciproque\b|admet une (seule|unique) solution|solution unique|unique (reel|solution)",
         "Bijection, solution unique : « f est continue et strictement croissante (ou décroissante) sur I, donc f réalise une bijection de I sur f(I) », puis 0 ∈ f(I) ⟹ il existe un unique α ; encadrement de α par le signe de f aux bornes.",
         "« f est continue et strictement croissante sur ]−1 ; 1[, donc f réalise une bijection de ]−1 ; 1[ sur ℝ. » (corrigé officiel bac-c-2006-sc-math-ex3, 2.a)"),
        (r"\blimites?\b|\blim\b",
         "Limite : la valeur et sa raison en une parenthèse (« car … → 0 »), puis « ⟹ … est asymptote de (C) » ou la branche parabolique, dans la même ligne, si l'énoncé demande l'interprétation.",
         "« lim f(x) = +∞ quand x → 0 (car (x² − 2x + 2)/x² → +∞) ⟹ x = 0 est une asymptote verticale de (C). » (corrigé officiel bac-c-2009-sc-math-ex4, 1.b)"),
        (r"recurrence",
         "Récurrence : « Démontrons par récurrence que … », puis « Initialisation : » et « Hérédité : supposons … et montrons que … », et la conclusion.",
         ""),
        (r"par parties",
         "Intégration par parties : « on pose u(x) = …, v'(x) = … ⟹ u'(x) = …, v(x) = … », puis le crochet et l'intégrale restante.",
         "« On pose u(x) = x, v'(x) = e^(−x) ⟹ u'(x) = 1, v(x) = −e^(−x). » (corrigé officiel bac-c-2009-sn-math-ex3, 1.b)"),
        (r"ensemble des points|lieu (geometrique|des points)",
         "Lieu géométrique : « M ∈ Γ ⟺ … » jusqu'à la forme reconnue, puis « Donc Γ est le cercle de centre … et de rayon … » (ou la droite, la médiatrice …).",
         "« M ∈ Γ₁ ⟺ −MG² + 10 = −10 ⟺ MG = 2√5. Donc Γ₁ est le cercle de centre G passant par C. » (corrigé officiel bac-c-2008-sn-math-ex3, 2.b)"),
    ],
    "pc": [
        (r"reactif limitant|melange (initial )?stoechiometrique",
         "Réactif limitant : comparer n₀/coefficient (ou C₀/coefficient) pour chaque réactif, puis « c'est … qui est le réactif limitant ».",
         "« Comme [S₂O₈²⁻]₀/1 > [I⁻]₀/2, c'est I⁻ qui est le réactif limitant. » (corrigé officiel bac-c-2006-sn-pc-ex1, 2)"),
        (r"oscillogramme|oscillographe|oscilloscope|sensibilite|balayage",
         "Lecture d'un oscillogramme : nombre de divisions × sensibilité (ou × balayage), puis la valeur avec son unité, comparée à la valeur calculée si demandé.",
         "« e_m = 62,5 mV ; graphiquement e_m = 3 × 21 = 63 mV. » (corrigé officiel bac-c-2002-sn-pc-ex3, 3.2)"),
        (r"demi.equation|couples? (redox|oxydant)|oxydoreduction",
         "Oxydoréduction : chaque couple avec sa demi-équation, puis l'équation-bilan sans électrons.",
         "« Couple H₂O₂/H₂O : H₂O₂ + 2H⁺ + 2e⁻ → 2H₂O ; couple I₂/I⁻ : 2I⁻ → I₂ + 2e⁻. L'équation bilan est : H₂O₂ + 2H⁺ + 2I⁻ → 2H₂O + I₂ » (corrigé officiel bac-d-2013-sn-pc-ex1, 1)"),
    ],
}
_MOTIFS_RX = {m: [(re.compile(rx), line, ex) for rx, line, ex in v] for m, v in MOTIFS.items()}


def motif_lines(texte: str | None, matiere: str | None) -> list[str]:
    """Lignes des motifs présents dans le texte de l'élève (exemple compris)."""
    q = _norm(texte or "")
    out = []
    for rx, line, ex in _MOTIFS_RX.get((matiere or "").lower(), []):
        if rx.search(q):
            ex = re.sub(r"\s*\([^()]*\)\s*$", "", ex)
            out.append(line + (f" Exemple : {ex}" if ex else ""))
    return out


# Ligne propre au chapitre (indépendante du type), quand elle aide.
LIGNES_CHAPITRE: dict[str, str] = {
    "cinetique": "Cinétique : lectures graphiques nommées (palier, tangente), tableau d'avancement, unités mol et mol·L⁻¹·min⁻¹.",
    "probabilit": "Probabilités : nommer chaque événement et donner la valeur exacte (fraction) avant l'arrondi.",
    "ph": "Acide-base : espèces présentes, électroneutralité et conservation de la matière ; pH à 0,1 près.",
    "newton": "Mécanique : forces nommées, ΣF⃗ext = ma⃗ (ou ΔEc = ΣW) écrite puis projetée sur les axes ; conditions initiales avant les équations horaires.",
    "organique": "Chimie organique : formules semi-développées et noms systématiques.",
    "complexes": "Lieu géométrique : « M ∈ Γ ⟺ … » jusqu'à la forme reconnue, puis « Donc Γ est le cercle de centre … et de rayon … » (ou la droite …).",
    "similitudes": "Similitudes : conditions d'existence (points distincts, rapport des distances), puis centre, rapport et angle, notés S(Ω ; k ; θ).",
    "logarithme": "Étude de fonction : ensemble de définition, limites aux bornes et asymptotes, dérivée et son signe, tableau de variations, dans cet ordre.",
    "nucleaire": "Radioactivité : équation de désintégration avec conservation du nombre de masse A et du nombre de charge Z ; N(t) = N₀e^(−λt), λ = ln 2 / T ; après n périodes, m = m₀/2ⁿ.",
    "ondes": "Ondes : y_M(t) = y_O(t − θ) avec θ = x/c, puis le terme 2πx/λ ; λ = c/N ; points en phase si d = kλ, en opposition de phase si d = (2k + 1)λ/2.",
    "induction": "Induction : B = μ₀(N/ℓ)I pour un solénoïde, Φ = NBS cos θ, e = −dΦ/dt, L = μ₀N²S/ℓ ; valeur avec son unité (T, Wb, V, H).",
    "rlc": "Circuit RLC : Z = √(R² + (Lω − 1/(Cω))²), tan φ = (Lω − 1/(Cω))/R, résonance LCω₀² = 1 ; lecture des oscillogrammes avec les sensibilités.",
    "champs": "Force dans un champ : ses caractéristiques en tirets (point d'application, direction, sens, intensité), F⃗ = qE⃗ ou F⃗ = qV⃗ ∧ B⃗ ; théorème de l'énergie cinétique pour la vitesse.",
    "integration": "Intégrales : « on pose u, v' ⟹ u', v » pour une intégration par parties ; une aire se donne en u.a. ou en cm².",
}


def _norm(s: str) -> str:
    s = unicodedata.normalize("NFD", (s or "").lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


# Chapitres de la base → mot-clé utilisé dans PAIRES / LIGNES_CHAPITRE.
_CHAP_KEYS = [
    ("cinetique", "cinetique"), ("suites", "suites"), ("probabilit", "probabilit"),
    ("ph des solutions", "ph"), ("acide", "ph"), ("dosage", "ph"),
    ("newton", "newton"), ("oscillations mecaniques", "newton"),
    ("champs uniformes", "champs"), ("champ magnetique", "champs"),
    ("gravitation", "gravitation"), ("organique", "organique"), ("rlc", "rlc"),
    ("complexes", "complexes"), ("similitudes", "similitudes"),
    ("logarithme", "logarithme"), ("exponentielle", "logarithme"), ("fonctions numeriques", "logarithme"),
    ("integration", "integration"), ("primitive", "integration"),
    ("radioactivit", "nucleaire"), ("nucleaire", "nucleaire"), ("ondes mecaniques", "ondes"),
    ("induction", "induction"),
]


def chapter_key(chapitre: str | None) -> str | None:
    c = _norm(chapitre or "")
    for needle, key in _CHAP_KEYS:
        if needle in c:
            return key
    return None


# Types dont la forme est déjà dans les principes : pas de ligne générique.
DANS_LES_PRINCIPES = frozenset({"definir", "calculer", "montrer", "deduire", "justifier"})


def methode_lines(types, chapitre=None, matiere=None, *, max_lines: int = 5,
                  max_chars: int = 900, texte: str | None = None) -> list[str]:
    """Lignes de méthode pour les types présents (sans doublon) : d'abord les
    couples type × chapitre (les plus précis, avec leur exemple), puis la ligne
    générique des types que les principes ne couvrent pas, puis la ligne du
    chapitre. Au plus ``max_lines`` lignes ; au-delà de ``max_chars`` caractères,
    les exemples sont retirés (en partant de la fin). ``matiere`` est accepté
    pour l'API (le chapitre suffit), et choisit les formes de la SVT. ``texte`` :
    l'énoncé de l'élève, pour les motifs (bijection, limite, récurrence…), qui
    passent en premier."""
    if (matiere or "").lower() == "svt":
        return svt_methode_lines(types, chapitre, max_lines=max_lines, max_chars=max_chars)
    key = chapter_key(chapitre)
    pairs: list[str] = []
    generic: list[str] = []
    seen: set[str] = set()
    for t in types or ():
        if t in seen or t not in TYPES:
            continue
        seen.add(t)
        pair = PAIRES.get((t, key)) if key else None
        if pair:
            ex = re.sub(r"\s*\([^()]*\)\s*$", "", pair[1])  # la source reste dans la doc
            pairs.append(pair[0] + (f" Exemple : {ex}" if ex else ""))
        elif t not in DANS_LES_PRINCIPES:
            generic.append(TYPES[t])
    motifs = motif_lines(texte, matiere) if texte else []
    out = motifs + pairs + generic
    if key and key in LIGNES_CHAPITRE:
        out.append(LIGNES_CHAPITRE[key])
    out = out[:max_lines]
    for i in range(len(out) - 1, -1, -1):
        if sum(len(x) for x in out) <= max_chars:
            break
        out[i] = out[i].split(" Exemple : ")[0]
    return out


# ─── Types de questions de SVT ──────────────────────────────────────────────
# Les verbes des sujets de SVT (« Analysez », « Légendez », « Déduisez »…) ne
# sont pas ceux des maths et de la PC : classement propre, sur le texte sans
# accents. Un QCM se reconnaît à ses propositions en minuscules (« a- … b- … c- »,
# « (a) … (b) ») ; une question qui parle de croisement (génotypes, gamètes, échiquier)
# est de la génétique quel que soit son verbe ; sinon, le premier verbe gagne
# (« Analysez … puis déduisez » est une analyse).
SVT_TYPES = (
    "qcm", "definir", "legender", "schematiser", "genetique", "analyser", "expliquer",
    "hypothese", "deduire", "nommer", "calculer", "completer", "autre",
)
_SVT_PRIORITE = [
    ("definir", r"\bdefini(ssez|r|tion)\b|qu.appelle.t.on|qu.est.ce qu"),
    ("legender", r"\blegend|\bannot|\btitr(ez|e)\b|donnez un titre"),
    ("genetique", r"echiquier|\bgenotype|\bgamete|interpretation chromosomique|\bcroisement|\ballele"
                  r"|\bphenotype|mode de transmission|\bhomozygot|\bheterozygot|\bdescendan|\bautosom"
                  r"|\bgonosom|chromosome sexuel|lie au sexe|porte par (le|un) chromosome|\bcentimorgan|\bcarte factorielle"
                  r"|arbre genealogique|\bprobabilit|\brisque\b|race pure|\bbrassage|\bsoit (une fille|un garcon|malade|atteint)"),
]
_SVT_VERBES = [
    ("schematiser", r"\bschematis|\brepresent(ez|er)\b|\bdessin|\breprodui(sez|re)\b|realis(ez|er) un schema|fai(tes|re) un schema|\btrac(ez|er)\b|\bconstrui"),
    ("analyser", r"\banalys|\bdecri|\bexploit|\bdegag|\bcompar|\bcomment(ez|er)\b|\bdecouvr|\betudi(ez|er)\b|comment (varie|evolue)|qu.observe"),
    ("expliquer", r"determinez si|en quoi consiste|que signifie|qu.apport|\bresum|\bexpliqu|\binterpret|\bjustifi|\bpourquoi\b|\bmontrez\b|\bdemontr|\bargument|\bdiscut"),
    ("hypothese", r"\bhypothes|\bpropos(ez|er)\b|\bformul(ez|er)\b|\bprevoy|\bprevoir\b|\benvisag|\bremed"),
    ("deduire", r"\bdedui|\bconclu|\btirez\b|\bconfirm"),
    ("calculer", r"\bcalcul|\bdetermin(?!ez si)|\bexprim|\bestim|\bvitesse\b"),
    ("completer", r"\bcomplet(ez|er)\b|\bdress(ez|er)\b|\bclass(ez|er)\b|\breconstitu"),
    ("nommer", r"\bnomm|\bidentifi|\bcit(ez|er)\b|\bprecis|\bindiqu|\bdonn(ez|er)\b|\benumer|\blocalis|\breconnai|\bquel(le)?s?\b|\bsitu|\bappel(er|le)\b|\battribu|correspondance"),
]
_SVT_PRIO_RX = [(n, re.compile(rx)) for n, rx in _SVT_PRIORITE]
_SVT_VERB_RX = [(n, re.compile(rx)) for n, rx in _SVT_VERBES]


_SVT_QCM_RX = re.compile(r"(?:^|\s)a\s*[-–)].{1,300}?\sb\s*[-–)].{1,300}?\sc\s*[-–)]|\(a\).{1,300}\(b\)", re.S)
_SVT_QCM_MOTS = re.compile(r"reponses? exactes?|reponse juste|vrai ou faux|\bqcm\b")


def svt_question_type(text: str) -> str:
    q = _norm(text)
    if _SVT_QCM_RX.search(text or "") or _SVT_QCM_MOTS.search(q):
        return "qcm"
    for name, rx in _SVT_PRIO_RX:
        if rx.search(q):
            return name
    best: tuple[int, str] | None = None
    for name, rx in _SVT_VERB_RX:
        m = rx.search(q)
        if m and (best is None or m.start() < best[0]):
            best = (m.start(), name)
    return best[1] if best else "autre"


def question_type_matiere(text: str, matiere: str | None = None) -> str:
    """Type d'une question : classement SVT pour la SVT, celui de question_bank sinon."""
    if (matiere or "").lower() == "svt":
        return svt_question_type(text)
    import question_bank  # import tardif : question_bank importe ce module

    return question_bank.question_type(text)


# ─── Forme des réponses de SVT (corrigés du ministère et des enseignants) ──
# Exemples : corrigés officiels de content/svt_corriges (docs/habitudes-correcteurs.md).
SVT_FORMES: dict[str, tuple[str, str]] = {
    "qcm": ("QCM : la lettre et la proposition, sans justification sauf si elle est demandée.",
            "« d (l'augmentation de la calcémie). »"),
    "definir": ("Définir : la définition du programme en une phrase, sans exemple ni historique.", ""),
    "legender": ("Légender : « 1 = … ; 2 = … » dans l'ordre des numéros (ou des lettres), puis le titre s'il est demandé.",
                 "« Légendes : 1 = ovocyte I ; 2 = granulosa ; 3 = thèque interne. » (corrigé officiel D 2015 SN, ex. 1, B.1)"),
    "schematiser": ("Schéma : les éléments et leurs liens fléchés (« hypocalcémie → parathyroïdes → PTH → … »), annotés, avec un titre ; pas de paragraphe.", ""),
    "genetique": ("Génétique : conclusions en mots-clés (mono/dihybridisme, dominance, races pures), génotypes avec barre (gènes liés sur le même chromosome : b+ vg+ // b vg), phénotypes entre crochets, gamètes avec proportions, échiquier ou liste des descendants, bilan comparé aux résultats de l'énoncé.",
                  "« Back-cross (test-cross) ; présence de 4 phénotypes à proportions égales : les gènes sont indépendants. » (corrigé officiel D 2015 SN, ex. 4, A.2)"),
    "analyser": ("Analyser, décrire, comparer : les constats lus sur le document, avec valeurs, unités et intervalles, phase par phase ; pas d'explication si elle n'est pas demandée.",
                 "« Temps de latence (0-18 ms) ; contraction (18-60 ms) ; relâchement (60-120 ms). » (corrigé officiel D 2017 SN, ex. 2, 1)"),
    "expliquer": ("Expliquer, interpréter, justifier : le mécanisme en une ou deux phrases avec le vocabulaire du programme ; justifier = l'argument tiré du document (« car … »).",
                  "« Le gène est porté par X car les parents présentent chacun un seul type d'ADN et leur enfant 3 ne possède qu'une seule forme F1. » (corrigé officiel D 2015 SN, ex. 8, 1)"),
    "hypothese": ("Hypothèses : le nombre demandé, chacune en une proposition (tirets, ou « soit …, soit … »).",
                  "« La substance X inhibe la sécrétion de progestérone, soit en détruisant le corps jaune, soit en bloquant la sécrétion de la progestérone. » (corrigé officiel D 2025 SC, ex. 3, 2)"),
    "deduire": ("Déduire, conclure : le constat qui fonde, « donc », la conclusion, en une phrase.",
                "« L'amplitude du potentiel récepteur augmente en fonction de la masse (étirement), donc le potentiel récepteur est codé en modulation d'amplitude (gradable). » (corrigé officiel D 2017 SN, ex. 5, 3)"),
    "nommer": ("Nommer, identifier, préciser : « étiquette : nom », avec au plus l'indice qui le prouve.",
               "« Hormone X : progestérone ; hormone Y : œstradiol. » (corrigé officiel D 2015 SN, ex. 1, C.1)"),
    "calculer": ("Calculer : la formule, l'application numérique, le résultat avec son unité, pour chaque cas.",
                 "« Va = 100 mm / 1 ms = 100 m/s ; Vb = 100 mm / 2 ms = 50 m/s. » (corrigé officiel D 2015 SN, ex. 5, A.4)"),
    "completer": ("Compléter un tableau : une ligne par case, dans l'ordre du tableau, sans commentaire.", ""),
}

# Ligne propre au chapitre de SVT (chapitres des sujets vérifiés, svt_sujets).
SVT_LIGNES_CHAPITRE: dict[str, str] = {
    "genetique": "Génétique : notations de l'énoncé gardées (b+, vg) ; arbre généalogique : éliminer Y, puis X, puis conclure, chaque fois avec l'individu qui le prouve (II2, III4) ; gènes liés : % de recombinés = distance en cM.",
    "neuro": "Neurophysiologie : potentiel de repos, potentiel local (gradable) et potentiel d'action (tout ou rien) bien distingués ; vitesse = distance / temps avec les unités ; codage en fréquence ou en amplitude nommé.",
    "reproduction": "Reproduction : phases nommées (folliculaire, ovulation, lutéale, menstruation) avec leurs dates lues sur le document ; hormones (GnRH, FSH, LH, œstradiol, progestérone, HCG) et rétrocontrôle positif ou négatif.",
    "regulation": "Régulation : système réglé, capteurs, centre, effecteurs et hormone nommés ; valeur de référence et écart lus sur le document.",
    "immuno": "Immunologie : cellules nommées (LB, plasmocytes, LT4, LT8, macrophages), réponse à médiation humorale (RIMH) ou cellulaire (RIMC), soi / non-soi par le CMH.",
    "geologie": "Géologie : unités nommées (dorsale Réguibat, bassin de Taoudéni, Mauritanides, bassin côtier) ; roche mère, réservoir, couverture et piège pour un gisement.",
}

_SVT_CHAP_KEYS = [
    ("genetique", "genetique"), ("neuro", "neuro"), ("reproduction", "reproduction"),
    ("regulation", "regulation"), ("milieu interieur", "regulation"), ("immuno", "immuno"),
    ("geologie", "geologie"),
]


def svt_chapter_key(chapitre: str | None) -> str | None:
    c = _norm(chapitre or "")
    for needle, key in _SVT_CHAP_KEYS:
        if needle in c:
            return key
    return None


def svt_methode_lines(types, chapitre=None, *, max_lines: int = 5, max_chars: int = 900) -> list[str]:
    """Lignes de méthode de SVT pour les types présents (sans doublon), dans
    l'ordre d'apparition, puis la ligne du chapitre. Mêmes règles de taille que
    ``methode_lines``."""
    out: list[str] = []
    seen: set[str] = set()
    for t in types or ():
        if t in seen or t not in SVT_FORMES:
            continue
        seen.add(t)
        forme, ex = SVT_FORMES[t]
        ex = re.sub(r"\s*\([^()]*\)\s*$", "", ex)  # la source reste dans la doc
        out.append(forme + (f" Exemple : {ex}" if ex else ""))
    key = svt_chapter_key(chapitre)
    if key:
        out = out[: max_lines - 1] + [SVT_LIGNES_CHAPITRE[key]]
    out = out[:max_lines]
    for i in range(len(out) - 1, -1, -1):
        if sum(len(x) for x in out) <= max_chars:
            break
        out[i] = out[i].split(" Exemple : ")[0]
    return out
