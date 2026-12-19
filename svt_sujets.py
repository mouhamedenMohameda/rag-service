"""Sujets de SVT vérifiés contre leur PDF : la seule source des exercices de SVT
que la recherche et la photo reconnaissent.

Toutes les autres SVT (json_bac.json du serveur, content/svt_*.py) restent
non vérifiées : elles ne servent ni au badge « tombée au bac » ni à la
recherche.

Fichiers : ``content/svt_sujets/SVT_<C|D>_<année>_<sn|sc>.md``, un par épreuve,
transcrits à partir du PDF rangé par ``scripts/ranger_annales_svt.py``
(``/api/bac/annales-svt/pdf/<fichier>``) :

    ---
    fichier: SVT_D_2019_sn_sujet.pdf
    serie: D
    annee: 2019
    session: sn
    pages: 2
    ---
    Consigne générale…

    ## Exercice 1 — Génétique classique et humaine ; Régulation du milieu intérieur
    Exercice 1 (3.75pts)
    …
    ## Exercice 2 [QROC] — Immunologie        (titre entre crochets : nom de la
                                               partie dans le sujet, s'il diffère)
    1-Le croisement de deux drosophiles…

Conventions de transcription : texte du PDF tel quel (fautes d'impression
évidentes du scan corrigées), « [?] » pour ce qui est illisible (jamais
deviné), tableaux sur une ligne « Tableau : a ; b / c ; d », figures non
reproduites. Un QCM présenté en tableau (items en lignes, réponses en
colonnes) est écrit une ligne par item, « 1-… : a- … ; b- … », pour que
chaque item reste une question. Les énoncés servent à reconnaître un exercice ; ils ne sont
jamais montrés aux élèves (le sujet s'affiche en PDF).

Vérification : ``content/svt_sujets/verification.json`` garde, pour chaque
épreuve, la date, le PDF, la méthode (lecture de l'image du PDF + seconde
lecture automatique par OCR, comparaison mot à mot, écarts relus, tableaux
relus à part), le taux d'accord et les incertitudes. Une épreuve sans fiche
de vérification complète n'est pas chargée.
"""
from __future__ import annotations

import json
import re
from functools import lru_cache
from pathlib import Path
from typing import Optional

_ROOT = Path(__file__).resolve().parent
DEFAULT_DIR = _ROOT / "content" / "svt_sujets"

CHAPITRES = (
    "Génétique classique et humaine",
    "Reproduction humaine et endocrinologie",
    "Neurophysiologie",
    "Immunologie",
    "Régulation du milieu intérieur",
    "Géologie",
)

_NAME_RX = re.compile(r"^SVT_([CD])_(\d{4})_(sn|sc)$")
_FRONT_RX = re.compile(r"\A---\n(.*?)\n---\n", re.S)
_EXO_RX = re.compile(r"^## Exercice (\d{1,2})(?:\s*\[([^\]]+)\])?(?:\s*[—–-]\s*(.*))?$", re.M)
# Fiche de vérification : champs exigés pour qu'une épreuve soit chargée.
REQUIRED = ("date", "pdf", "methode", "accord_ocr", "mots_retrouves_ocr", "ecarts_relus", "tableaux_relus")


class SujetError(ValueError):
    pass


def _front(text: str) -> tuple[dict, str]:
    m = _FRONT_RX.match(text)
    if not m:
        raise SujetError("en-tête --- … --- manquant")
    meta: dict = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    return meta, text[m.end():]


def parse(path: Path) -> dict:
    """Une épreuve → {nom, fichier, serie, annee, session, consigne, exercices: [{numero, chapitres, enonce}]}."""
    name = path.stem
    nm = _NAME_RX.match(name)
    if not nm:
        raise SujetError(f"{path.name} : nom attendu SVT_<C|D>_<année>_<sn|sc>.md")
    meta, body = _front(path.read_text(encoding="utf-8"))
    serie, annee, session = nm.group(1), int(nm.group(2)), nm.group(3)
    if (meta.get("serie"), meta.get("annee"), meta.get("session")) != (serie, str(annee), session):
        raise SujetError(f"{path.name} : en-tête différent du nom du fichier")
    fichier = meta.get("fichier") or ""
    if not re.match(rf"^SVT_{serie}_{annee}_{session}_sujet(?:_ressaisi)?\.pdf$", fichier):
        raise SujetError(f"{path.name} : fichier PDF inattendu ({fichier!r})")
    heads = list(_EXO_RX.finditer(body))
    if not heads:
        raise SujetError(f"{path.name} : aucun « ## Exercice N »")
    exos = []
    for i, h in enumerate(heads):
        num = int(h.group(1))
        if num != i + 1:
            raise SujetError(f"{path.name} : exercices non numérotés 1, 2, 3… ({num} en position {i + 1})")
        titre = (h.group(2) or "").strip()
        chaps = [c.strip() for c in (h.group(3) or "").split(";") if c.strip()]
        for c in chaps:
            if c not in CHAPITRES:
                raise SujetError(f"{path.name} exercice {num} : chapitre inconnu {c!r}")
        end = heads[i + 1].start() if i + 1 < len(heads) else len(body)
        enonce = body[h.end():end].strip()
        if len(enonce) < 40:
            raise SujetError(f"{path.name} exercice {num} : énoncé vide ou trop court")
        if "|" in enonce:
            raise SujetError(f"{path.name} exercice {num} : « | » interdit (tableaux : « Tableau : a ; b / c ; d »)")
        exos.append({"numero": num, "titre": titre, "chapitres": chaps, "enonce": enonce})
    return {
        "nom": name, "fichier": fichier, "serie": serie, "annee": annee, "session": session,
        "consigne": body[: heads[0].start()].strip(), "exercices": exos,
    }


def load_verification(directory: Path) -> dict:
    p = directory / "verification.json"
    if not p.exists():
        return {}
    return json.loads(p.read_text(encoding="utf-8"))


def verified(fiche: Optional[dict]) -> bool:
    return bool(fiche) and all(fiche.get(k) not in (None, "", False) for k in REQUIRED)


def exercise_id(serie: str, annee: int, session: str, numero: int) -> str:
    return f"bac-{serie.lower()}-{annee}-{session}-svt-ex{numero}"


def rows(directory: Optional[Path] = None) -> list[dict]:
    """Exercices de SVT vérifiés, au format de json_bac.json (sans correction)."""
    d = Path(directory or DEFAULT_DIR)
    if not d.is_dir():
        return []
    fiches = load_verification(d)
    out = []
    for p in sorted(d.glob("SVT_*.md")):
        s = parse(p)
        fiche = fiches.get(s["nom"])
        if not verified(fiche) or fiche.get("pdf") != s["fichier"]:
            continue
        for e in s["exercices"]:
            out.append({
                "id": exercise_id(s["serie"], s["annee"], s["session"], e["numero"]),
                "filiere_id": s["serie"],
                "matiere_id": "svt",
                "annee": s["annee"],
                "session": "normale" if s["session"] == "sn" else "complementaire",
                "exercice_numero": e["numero"],
                # Nom de la partie dans le sujet quand ce n'est pas « Exercice N »
                # (sujets récents : QCM, QROC, Exercice 1 des compétences…).
                "exercice_titre": e["titre"] or None,
                "ennonce_complet": e["enonce"],
                "correction": "",
                "correction_officielle": False,
                "validated_by_admin": True,
                "verifie_pdf": True,
                "sujet_pdf": s["fichier"],
                "chapitre": e["chapitres"][0] if e["chapitres"] else "",
                "chapitres": e["chapitres"],
            })
    return out


def signature(directory: Optional[Path] = None) -> tuple:
    """Change quand un fichier du dossier change (cache des index)."""
    d = Path(directory or DEFAULT_DIR)
    if not d.is_dir():
        return ()
    return tuple(sorted((p.name, p.stat().st_mtime_ns, p.stat().st_size) for p in d.iterdir() if p.is_file()))


@lru_cache(maxsize=4)
def _rows_cached(directory: str, sig: tuple) -> tuple:
    return tuple(rows(Path(directory)))


def cached_rows(directory: Optional[Path] = None) -> list[dict]:
    d = Path(directory or DEFAULT_DIR)
    return list(_rows_cached(str(d), signature(d)))


def is_svt(e: dict) -> bool:
    return (e.get("matiere_id") or "").strip().lower() == "svt"


def with_verified_svt(data: list[dict], directory: Optional[Path] = None) -> list[dict]:
    """Exercices du serveur sans leur SVT (non vérifiée), plus la SVT vérifiée."""
    return [e for e in data if not is_svt(e)] + cached_rows(directory)
