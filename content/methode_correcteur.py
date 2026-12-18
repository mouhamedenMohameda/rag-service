"""Forme de réponse attendue par le correcteur du bac mauritanien (C et D),
par type de question et, quand elle diffère, par couple type × chapitre.

Source : relevé des corrigés de content/ (docs/types-de-questions-bac.md, recompté
par scripts/types_questions.py). Les exemples sont des extraits courts de corrigés
de la base (id de l'exercice et question entre parenthèses).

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
        "Définir en cinétique (vitesse, temps de demi-réaction, facteur cinétique) : la phrase du cours, puis la formule (v = dx/dt).",
        "",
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
        "Justifier en acide-base : une phrase avec l'argument décisif (acide faible car pH > −log C ; à l'équivalence, l'espèce conjuguée présente donne pH < 7 si c'est un acide faible, pH > 7 si c'est une base faible, pH = 7 pour acide fort et base forte). Pas de formule de pH ni de Ka/Kb non demandés.",
        "« À l'équivalence du dosage d'un acide faible par une base forte, la solution contient la base conjuguée C₂H₅COO⁻ : elle est basique. » (bac-c-2023-sc-pc-ex3, 3.1)",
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
        "Calculer en mécanique : système, référentiel galiléen, forces, deuxième loi de Newton projetée sur l'axe, puis la valeur.",
        "« E = ½·K·X_m² = ½ × 20 × 0,02² = 4 × 10⁻³ J. » (bac-d-2017-sn-pc-ex3, 3)",
    ),
    ("montrer", "newton"): (
        "Établir (trajectoire, expression) : deuxième loi de Newton, projection, conditions initiales, équations horaires, puis l'expression demandée.",
        "« x = V_B cos α · t, y = −½gt² + V_B sin α · t, donc y = −g/(2V_B² cos²α)·x² + x tan α. » (bac-d-2020-sn-pc-ex3, 2.1)",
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
        "Caractériser une transformation : nature, puis centre, rapport et angle (écriture complexe z' = az + b ou point fixe).",
        "« f a pour angle 2π/3 + π/3 = π : c'est une symétrie centrale de centre K (f(K) = K). » (bac-c-2015-sc-math-ex3, 2.a)",
    ),
    ("montrer", "similitudes"): (
        "Montrer en géométrie : le critère utilisé (rapport, angle, point fixe, quotient complexe), le calcul, la conclusion.",
        "« s = r ∘ h est une similitude directe de rapport ½ et d'angle π/2. » (bac-c-2012-sc-math-ex4, 2.a)",
    ),
    ("justifier", "logarithme"): (
        "Interpréter une limite : la limite, puis « la droite d'équation … est asymptote (verticale, horizontale, oblique) à (C) ».",
        "« lim f(x) = −∞ en −1⁺ : la droite x = −1 est asymptote verticale à (C). » (bac-c-2010-sc-math-ex4, II.1.a)",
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

# Ligne propre au chapitre (indépendante du type), quand elle aide.
LIGNES_CHAPITRE: dict[str, str] = {
    "cinetique": "Cinétique : lectures graphiques nommées (palier, tangente), tableau d'avancement, unités mol et mol·L⁻¹·min⁻¹.",
    "probabilit": "Probabilités : nommer chaque événement et donner la valeur exacte (fraction) avant l'arrondi.",
    "ph": "Acide-base : espèces présentes, électroneutralité et conservation de la matière ; pH à 0,1 près.",
    "newton": "Mécanique : système, référentiel galiléen, bilan des forces, puis la loi utilisée nommée.",
    "organique": "Chimie organique : formules semi-développées et noms systématiques.",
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
                  max_chars: int = 900) -> list[str]:
    """Lignes de méthode pour les types présents (sans doublon) : d'abord les
    couples type × chapitre (les plus précis, avec leur exemple), puis la ligne
    générique des types que les principes ne couvrent pas, puis la ligne du
    chapitre. Au plus ``max_lines`` lignes ; au-delà de ``max_chars`` caractères,
    les exemples sont retirés (en partant de la fin). ``matiere`` est accepté
    pour l'API (le chapitre suffit)."""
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
    out = pairs + generic
    if key and key in LIGNES_CHAPITRE:
        out.append(LIGNES_CHAPITRE[key])
    out = out[:max_lines]
    for i in range(len(out) - 1, -1, -1):
        if sum(len(x) for x in out) <= max_chars:
            break
        out[i] = out[i].split(" Exemple : ")[0]
    return out
