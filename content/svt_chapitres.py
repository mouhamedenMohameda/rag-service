"""Chapitres de SVT : notions sous lesquelles les exercices corrigés sont rangés.

Même rôle que pc_chapitres.py (pas de cours) : le catalogue des chapitres et,
pour chacun, les notions (id svt.<chapitre>.<notion>, label vu par l'élève,
mots-clés en minuscules cherchés dans l'énoncé et la correction). Les noms sont
ceux de svt_sujets.CHAPITRES. Chargé par scripts/load_chapitres_sans_cours.py.

La SVT n'est pas dans AUTO_PUBLISH (scripts/deploy_content.sh) : rien n'est
montré aux élèves tant qu'un professeur n'a pas relu et que l'admin n'a pas
validé. tests/test_svt_annales.py vérifie que chaque exercice de svt_annales
tombe sous au moins une notion de son chapitre principal.
"""
from __future__ import annotations

from pc_chapitres import detect  # noqa: F401  (même règle de détection)

MATIERE = "svt"

GEN = "Génétique classique et humaine"
REP = "Reproduction humaine et endocrinologie"
NEU = "Neurophysiologie"
IMM = "Immunologie"
REG = "Régulation du milieu intérieur"
GEO = "Géologie"


def _n(chap: str, slug: str, label: str, keywords: list[str], series=("C", "D")) -> dict:
    return {"id": f"svt.{chap}.{slug}", "label": label, "series": list(series), "keywords": keywords}


CHAPITRES: dict[str, list[dict]] = {
    GEN: [
        _n("genetique", "croisements", "Croisements : un ou deux couples d'allèles",
           ["drosophile", "test-cross", "test cross", "première génération", "race pure", "lignées", "croisement"]),
        _n("genetique", "linkage", "Gènes liés et distance entre gènes",
           ["gènes liés", "centimorgan", "taux de recombinaison", "recombiné", "crossing", "carte factorielle"]),
        _n("genetique", "arbres", "Arbres généalogiques et maladies héréditaires",
           ["pedigree", "pédigrée", "autosomale récessive", "anomalie génétique", "arbre généalogique", "maladie héréditaire", "anomalie héréditaire", "tare héréditaire"]),
        _n("genetique", "caryotype", "Caryotype et anomalies chromosomiques",
           ["caryotype", "klinefelter", "trisomie", "turner", "non-disjonction"]),
        _n("genetique", "adn", "Allèles et analyse de l'ADN",
           ["électrophorèse", "analyse de l'adn", "nombre d'allèles", "sonde"]),
    ],
    REP: [
        _n("reproduction", "gametogenese", "Gamétogenèse et méiose",
           ["spermatogenèse", "ovogenèse", "spermiogenèse", "spermatocyte", "ovocyte", "méiose"]),
        _n("reproduction", "cycles", "Cycles sexuels et régulation hormonale",
           ["cycle sexuel", "cycles sexuels", "progestérone", "œstrogène", "gonadostimuline", "testostérone",
            "corps jaune", "inhibine", "hypophys"]),
        _n("reproduction", "fecondation", "Fécondation, grossesse et maîtrise de la reproduction",
           ["acrosome", "nidation", "hcg", "fécondation in vitro", "fivete", "contracepti", "accouchement",
            "polyspermie", "grossesse"]),
        _n("reproduction", "plantes", "Reproduction des plantes à fleurs",
           ["angiosperme", "spermaphyte", "grain de pollen", "sac embryonnaire", "pistil", "albumen"]),
    ],
    NEU: [
        _n("neuro", "potentiels", "Potentiel de repos et potentiel d'action",
           ["potentiel de repos", "potentiel d'action", "potentiels d'action", "potentiel local"]),
        _n("neuro", "conduction", "Propagation du message nerveux",
           ["saltatoire", "de proche en proche", "vitesse du message", "vitesse de conduction", "propagation",
            "conductibilité"]),
        _n("neuro", "synapse", "Synapses et intégration",
           ["synap", "ppse", "ppsi", "neurotransmetteur", "intégrateur"]),
        _n("neuro", "reflexes", "Réflexes et activité du muscle",
           ["réflexe", "fuseau neuromusculaire", "arc réflexe", "myotatique", "contraction musculaire", "sarcomère"]),
        _n("neuro", "muscle", "Muscle : contraction et énergie",
           ["sarcomère", "myosine", "secousse", "unité motrice", "glycolyse", "acide lactique"]),
    ],
    IMM: [
        _n("immuno", "humorale", "Réponse à médiation humorale et anticorps",
           ["rimh", "médiation humorale", "plasmocyte", "anticorps", "immunoglobuline"]),
        _n("immuno", "cellulaire", "Réponse à médiation cellulaire et greffes",
           ["rimc", "médiation cellulaire", "cytotoxique", "perforine", "greffe", "hla"]),
        _n("immuno", "vaccin", "Mémoire immunitaire, vaccination et sérothérapie",
           ["vaccin", "sérothérapie", "anatoxine", "mémoire immunitaire", "réponse secondaire"]),
        _n("immuno", "dysfonctionnements", "Sida et allergie",
           ["vih", "sida", "allerg", "mastocyte", "histamine"]),
    ],
    REG: [
        _n("regulation", "pression", "Pression artérielle et activité du cœur",
           ["pression artérielle", "fréquence cardiaque", "barorécepteur", "hering", "cardio"]),
        _n("regulation", "volemie", "Volémie : ADH, rénine et aldostérone",
           ["volémie", "aldostérone", "angiotensine", "vasopressine", "adh"]),
        _n("regulation", "glycemie", "Régulation de la glycémie",
           ["glycémie", "insuline", "glucagon", "diabète", "pancréas"]),
        _n("regulation", "calcemie", "Régulation de la calcémie",
           ["calcémie", "parathormone", "calcitonine", "parathyroïde"]),
    ],
    GEO: [
        _n("geologie", "eau", "Eaux souterraines", ["nappe", "aquifère", "piézométrique", "hydrogéolog"]),
        _n("geologie", "ressources", "Pétrole, minerais et géologie de la Mauritanie",
           ["pétrole", "hydrocarbure", "minerai", "gisement", "réguibat", "rgueibat", "taoudéni"]),
        _n("geologie", "fossiles", "Fossiles, stratigraphie et roches",
           ["fossile", "stratigraph", "paléontolog", "sédiment", "magma", "tectonique"]),
    ],
}


def notions_of(chapitre: str, filiere: str | None = None) -> list[dict]:
    """Notions du chapitre (dans l'ordre), restreintes à la série si donnée."""
    return [n for n in CHAPITRES.get(chapitre, []) if filiere is None or filiere in n["series"]]
