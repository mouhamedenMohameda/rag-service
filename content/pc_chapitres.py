"""Chapitres de physique-chimie : notions affichées aux élèves (sans cours).

Les maths ont un module par chapitre (CHAPITRE + NOTIONS avec leur cours).
En physique-chimie il n'y a pas encore de cours (décision du 16/12/2026) : ce
module donne seulement, pour chaque chapitre de la base, la liste des notions
sous lesquelles les exercices vérifiés sont rangés pour les élèves.

- Les noms de chapitres sont ceux de la base (mêmes intitulés que les
  modules pc_*.py de content/).
- Une notion : id (pc.<chapitre>.<notion>), label (ce que voit l'élève),
  series, keywords (mots en minuscules cherchés dans l'énoncé et la correction
  pour ranger un exercice sous la notion ; aussi utilisés par la détection
  des photos).
- Chargé par scripts/load_chapitres_sans_cours.py (registre des notions,
  listes du chapitre, notions des exercices vérifiés), lancé par
  deploy_content.sh ; publié par validate_and_publish.py (AUTO_PUBLISH).
- Un test vérifie que chaque exercice vérifié de PC est rangé sous au moins
  une notion de son chapitre principal : un nouvel exercice dont le chapitre
  ou les notions manquent ici fait échouer la CI.
"""
from __future__ import annotations

MATIERE = "pc"

# Intitulés des chapitres, EXACTEMENT tels qu'ils sont écrits dans la base du
# serveur (relevé du 17/12/2026). Les modules pc_*.py de content/ les importent
# d'ici : un renommage se fait à un seul endroit. La base a aussi des doublons
# (« Acides et Bases », « Mécanique de Newton », « Physique Nucléaire »…) :
# on range le contenu vérifié sous l'intitulé du référentiel officiel.
# Force de Laplace → « Champ magnétique », interférences → « Ondes et Lumière ».
CIN = "Cinétique chimique"
AB = "Équilibres chimiques et pH des solutions aqueuses"
ORG = "Chimie Organique"
CH = "Cinématique et lois de Newton"
MCU = "Mouvements dans des champs uniformes"
GRAV = "Gravitation et Satellites"
NUC = "Radioactivité et réactions nucléaires"
IND = "Induction et auto-induction électromagnétique"
OND = "Ondes mécaniques"
OPT = "Ondes et Lumière"
PHOTO = "Effet photoélectrique (Dualité onde-corpuscule)"
OSC = "Oscillations mécaniques"
LAP = "Champ magnétique"
RLC = "Circuits RLC (Régime transitoire et sinusoïdal)"



def _n(chap: str, slug: str, label: str, keywords: list[str], series=("C", "D")) -> dict:
    return {"id": f"pc.{chap}.{slug}", "label": label, "series": list(series), "keywords": keywords}


CHAPITRES: dict[str, list[dict]] = {
    # ─── Physique ────────────────────────────────────────────────────────
    CH: [
        _n("newton", "cinematique", "Vitesse, accélération et équations horaires",
           ["équation horaire", "équations horaires", "rectiligne uniforme", "uniformément",
            "chronophotograph", "vitesse instantanée", "nature du mouvement"]),
        _n("newton", "deuxieme-loi", "Deuxième loi de Newton et bilan des forces",
           ["loi de newton", "lois de newton", "relation fondamentale", "bilan des forces",
            "principe fondamental", "\\sum \\vec{f}", "\\sum\\vec{f}"]),
        _n("newton", "energie-cinetique", "Théorème de l'énergie cinétique et travail d'une force",
           ["énergie cinétique", "travail", "e_c"]),
        _n("newton", "energie-mecanique", "Énergie potentielle et conservation de l'énergie mécanique",
           ["énergie mécanique", "énergie potentielle", "e_m", "e_p"]),
        _n("newton", "plan-incline", "Plan incliné, réaction et frottements",
           ["incliné", "force de frottement", "forces de frottement", "frottement constant",
            "frottements constants", "réaction de la piste"]),
        _n("newton", "mouvement-circulaire", "Mouvement circulaire : accélération normale",
           ["circulaire", "arc de cercle", "quart de cercle", "accélération normale", "pendule",
            "centripète"]),
        _n("newton", "projectile", "Projectile dans le champ de pesanteur",
           ["parabol", "portée", "flèche", "chute libre", "projectile"]),
        _n("newton", "ressort", "Ressort : tension et allongement",
           ["ressort", "raideur", "allongement"]),
    ],
    MCU: [
        _n("champs", "pesanteur", "Projectile dans le champ de pesanteur uniforme",
           ["parabol", "portée", "flèche", "champ de pesanteur"]),
        _n("champs", "champ-electrique", "Particule chargée dans un champ électrique uniforme",
           ["champ électrique", "plaques", "déviation", "accélératrice", "accélérée", "accélérés",
            "q\\vec{e}"]),
        _n("champs", "champ-magnetique", "Particule chargée dans un champ magnétique uniforme",
           ["champ magnétique", "lorentz", "q\\vec{v}", "rayon de la trajectoire", "mouvement circulaire"]),
        _n("champs", "spectrographe", "Spectrographe de masse, isotopes et filtre de vitesse",
           ["spectrograph", "isotope", "filtre de vitesse", "sélecteur de vitesse"]),
        _n("champs", "energie", "Énergie cinétique d'une particule accélérée",
           ["énergie cinétique", "e_c"]),
    ],
    GRAV: [
        _n("gravitation", "loi", "Loi de la gravitation universelle et champ de gravitation",
           ["gravitation universelle", "gravitation", "attraction", "champ de gravitation",
            "6{,}67"]),
        _n("gravitation", "mouvement-satellite", "Mouvement circulaire uniforme d'un satellite",
           ["satellite", "orbite", "vitesse orbitale", "circulaire uniforme", "révolution"]),
        _n("gravitation", "periode-kepler", "Période de révolution et troisième loi de Kepler",
           ["kepler", "période de révolution", "t^2", "t^{2}"]),
        _n("gravitation", "geostationnaire", "Satellite géostationnaire",
           ["géostationnaire"]),
        _n("gravitation", "energie", "Énergie d'un satellite",
           ["énergie potentielle", "énergie mécanique", "énergie cinétique"]),
    ],
    NUC: [
        _n("nucleaire", "noyau", "Composition du noyau et isotopes",
           ["noyau", "nucléon", "isotope", "protons", "neutrons"]),
        _n("nucleaire", "desintegrations", "Désintégrations α, β, γ et lois de conservation",
           ["désintégration", "radioactiv", "émetteur", "\\alpha", "\\beta", "lois de conservation",
            "conservation"]),
        _n("nucleaire", "decroissance", "Loi de décroissance, demi-vie et activité",
           ["demi-vie", "période radioactive", "activité", "décroissance", "constante radioactive"]),
        _n("nucleaire", "energie", "Défaut de masse, énergie de liaison et énergie libérée",
           ["défaut de masse", "énergie de liaison", "mev", "fission", "fusion", "énergie libérée"]),
        _n("nucleaire", "datation", "Datation par radioactivité",
           ["datation", "carbone 14", "âge"]),
    ],
    IND: [
        _n("induction", "flux", "Flux magnétique",
           ["flux"]),
        _n("induction", "fem", "Force électromotrice induite (loi de Lenz-Faraday)",
           ["induit", "induite", "électromotrice", "lenz", "faraday", "f.é.m", "f.e.m"]),
        _n("induction", "auto-induction", "Auto-induction : bobine et inductance",
           ["auto-induction", "inductance", "bobine", "solénoïde"]),
        _n("induction", "energie", "Énergie magnétique d'une bobine",
           ["énergie magnétique", "\\frac{1}{2}li", "\\dfrac{1}{2}li", "\\frac{1}{2} l i",
            "\\dfrac{1}{2} l i"]),
    ],
    LAP: [
        _n("laplace", "force", "Force de Laplace sur un conducteur parcouru par un courant",
           ["laplace", "i\\vec{\\ell}", "i \\vec{\\ell}"]),
        _n("laplace", "equilibre", "Équilibre et mouvement d'un conducteur dans un champ magnétique",
           ["équilibre", "rails", "tige", "barre", "cadre"]),
    ],
    RLC: [
        _n("rlc", "condensateur", "Condensateur : charge, capacité et courant",
           ["condensateur", "capacité", "q_a", "courant constant"]),
        _n("rlc", "transitoire", "Dipôles RC et RL en régime transitoire",
           ["constante de temps", "\\tau", "régime transitoire", "dipôle rc", "dipôle rl"]),
        _n("rlc", "sinusoidal", "Circuit RLC en régime sinusoïdal forcé : impédance et Fresnel",
           ["impédance", "fresnel", "gbf", "déphasage", "sinusoïdal", "intensité efficace"]),
        _n("rlc", "resonance", "Résonance d'intensité",
           ["résonance"]),
        _n("rlc", "oscillations", "Oscillations électriques libres (LC, RLC)",
           ["oscillations électriques", "circuit lc", "pseudo-période"]),
    ],
    OSC: [
        _n("oscillateurs", "equation", "Équation différentielle et solution sinusoïdale",
           ["équation différentielle", "\\ddot", "sinusoïdal", "pulsation", "amplitude"]),
        _n("oscillateurs", "periode", "Période propre de l'oscillateur",
           ["période propre", "t_0", "période"]),
        _n("oscillateurs", "energie", "Énergie de l'oscillateur",
           ["énergie mécanique", "énergie potentielle", "énergie cinétique"]),
        _n("oscillateurs", "pendule", "Pendule pesant et pendule simple",
           ["pendule"]),
    ],
    OND: [
        _n("ondes", "propagation", "Propagation : célérité, période et longueur d'onde",
           ["célérité", "longueur d'onde", "propagation", "corde"]),
        _n("ondes", "elongation", "Élongation d'un point et comparaison des phases",
           ["élongation", "en phase", "opposition de phase", "retard"]),
        _n("ondes", "stroboscope", "Observation au stroboscope",
           ["stroboscop"]),
        _n("ondes", "interferences", "Interférences mécaniques",
           ["interférence", "nappe", "immobiles"]),
    ],
    OPT: [
        _n("optique", "difference-de-marche", "Différence de marche, franges et interfrange",
           ["différence de marche", "interfrange", "frange", "fentes"]),
        _n("optique", "longueur-onde", "Longueur d'onde et lumière blanche",
           ["longueur d'onde", "lumière blanche", "radiation", "monochromatique"]),
    ],
    PHOTO: [
        _n("photo", "photon", "Photon, seuil et travail d'extraction",
           ["photon", "seuil", "travail d'extraction", "photoélectrique", "cellule"]),
        _n("photo", "energie-cinetique", "Énergie cinétique des électrons et potentiel d'arrêt",
           ["potentiel d'arrêt", "tension d'arrêt", "énergie cinétique", "électrons"]),
        _n("photo", "niveaux", "Niveaux d'énergie de l'atome",
           ["niveau d'énergie", "niveaux d'énergie", "état fondamental", "ionisation"]),
    ],
    # ─── Chimie ──────────────────────────────────────────────────────────
    CIN: [
        _n("cinetique", "vitesse", "Vitesse de formation ou de disparition",
           ["vitesse"]),
        _n("cinetique", "avancement", "Avancement, tableau d'évolution et quantités de matière",
           ["avancement", "tableau", "quantité de matière", "quantités de matière"]),
        _n("cinetique", "facteurs", "Facteurs cinétiques et catalyse",
           ["facteur cinétique", "facteurs cinétiques", "température", "catalys"]),
        _n("cinetique", "demi-reaction", "Temps de demi-réaction",
           ["demi-réaction", "t_{1/2}"]),
        _n("cinetique", "suivi", "Suivi d'une réaction par dosage ou par mesure",
           ["dosage", "trempe", "glacée", "thiosulfate", "spectrophotom"]),
    ],
    AB: [
        _n("acide-base", "ph", "pH, acide fort et base forte",
           ["ph", "acide fort", "base forte"]),
        _n("acide-base", "pka", "Acide faible, base faible : Ka et pKa",
           ["pka", "k_a", "acide faible", "base faible", "constante d'acidité"]),
        _n("acide-base", "dosage", "Dosage acide-base et équivalence",
           ["dosage", "équivalence", "titrage"]),
        _n("acide-base", "tampon", "Demi-équivalence et solution tampon",
           ["demi-équivalence", "tampon"]),
        _n("acide-base", "indicateur", "Choix d'un indicateur coloré",
           ["indicateur", "zone de virage"]),
        _n("acide-base", "dilution", "Préparation et dilution d'une solution",
           ["dilu", "fiole"]),
    ],
    ORG: [
        _n("organique", "nomenclature", "Formules, nomenclature et isomérie",
           ["isomère", "nomenclature", "semi-développée", "formule brute", "nommer"]),
        _n("organique", "alcools", "Alcools et oxydation ménagée (aldéhydes, cétones)",
           ["alcool", "oxydation", "aldéhyde", "cétone", "dnph", "fehling", "tollens", "schiff"]),
        _n("organique", "esters", "Estérification et hydrolyse d'un ester",
           ["ester", "estérification", "hydrolyse"]),
        _n("organique", "saponification", "Saponification",
           ["saponification", "savon"]),
        _n("organique", "acides-derives", "Acides carboxyliques et dérivés (chlorure d'acyle, anhydride)",
           ["acide carboxylique", "chlorure d'acyle", "anhydride", "monoacide"]),
        _n("organique", "amines", "Amines et amides",
           ["amine", "amide"]),
        _n("organique", "rendement", "Équilibre et rendement",
           ["rendement", "équilibre", "constante d'équilibre"]),
    ],
}


def notions_of(chapitre: str, serie: str | None = None) -> list[dict]:
    """Notions d'un chapitre (pour une série si donnée)."""
    out = CHAPITRES.get((chapitre or "").strip(), [])
    return [n for n in out if serie is None or serie in n["series"]]


def detect(text: str, notions: list[dict]) -> list[str]:
    """Ids des notions dont un mot-clé apparaît dans le texte (minuscules).

    « ph » est cherché comme mot entier (pas dans « photon » ni « graphe »)."""
    import re

    t = (text or "").lower()
    out = []
    for n in notions:
        for k in n["keywords"]:
            k = k.lower()
            hit = re.search(rf"(?<![a-zà-ÿ]){re.escape(k)}(?![a-zà-ÿ])", t) if len(k) <= 3 else k in t
            if hit:
                out.append(n["id"])
                break
    return out
