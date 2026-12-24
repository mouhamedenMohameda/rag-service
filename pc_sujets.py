"""Sujets de physique-chimie vérifiés contre leur PDF (énoncés seuls), pour les
épreuves qui n'ont pas encore d'exercices corrigés et vérifiés dans content/.

Même méthode que la SVT (svt_sujets.py) : chaque épreuve est transcrite à
partir du PDF servi par ``/api/bac/annales-pc/pdf/<fichier>`` (rangé par
``scripts/ranger_annales_pc.py``), relue contre une seconde lecture OCR
indépendante, sans rien deviner.

Fichiers : ``content/pc_sujets/PC_<C|D>_<année>_<sn|sc>.md``, un par épreuve :

    ---
    fichier: PC_D_2021_sn_sujet.pdf
    serie: D
    annee: 2021
    session: sn
    pages: 2
    ---
    En-tête du sujet…

    ## Exercice 1 — Cinétique chimique
    Exercice 1 (4pts)
    1.1. Citer deux facteurs cinétiques…

    ## Exercice 3 = bac-d-2021-sn-pc-ex3      (déjà corrigé et vérifié dans
                                              content/pc_*.py : pas recopié)

Conventions : texte du PDF tel quel (coquilles du sujet comprises),
formules en $…$ (LaTeX), « [?] » pour ce qui est illisible (jamais deviné),
tableaux sur une ligne « Tableau : a ; b / c ; d » (pas de « | »), figures
non reproduites (seules leurs légendes écrites dans le texte le sont). Le
QCM des sujets récents compte comme exercice 1, comme dans content/pc_*.py.
Les chapitres d'un exercice sont ceux de content/pc_chapitres.py.

Ces énoncés servent à reconnaître un exercice (badge « tombé au bac ») ; sans
corrigé vérifié, aucune réponse n'est servie (comme la SVT). Pour une épreuve
vérifiée ici, les exercices de PC de json_bac.json (texte OCR non vérifié) de
la même épreuve sont remplacés, sauf ceux qui ont déjà un corrigé vérifié dans
content/pc_*.py.

Vérification : ``content/pc_sujets/verification.json`` (mêmes champs que la
SVT). Une épreuve sans fiche complète n'est pas chargée.
"""
from __future__ import annotations

import re
import sys
from functools import lru_cache
from pathlib import Path
from typing import Optional

from svt_sujets import SujetError, _front, load_verification, verified  # noqa: F401

_ROOT = Path(__file__).resolve().parent
DEFAULT_DIR = _ROOT / "content" / "pc_sujets"
CONTENT_DIR = _ROOT / "content"

if str(CONTENT_DIR) not in sys.path:
    sys.path.insert(0, str(CONTENT_DIR))
import pc_chapitres  # noqa: E402

CHAPITRES = tuple(pc_chapitres.CHAPITRES)

_NAME_RX = re.compile(r"^PC_([CD])_(\d{4})_(sn|sc)$")
_EXO_RX = re.compile(
    r"^## Exercice (\d{1,2})(?:\s*=\s*(\S+)\s*$|(?:\s*\[([^\]]+)\])?(?:\s*[—–-]\s*(.*))?$)", re.M)
_ID_RX = re.compile(r"\"(bac-[cd]-\d{4}-s[nc]-pc-ex\d+)\"")


def exercise_id(serie: str, annee: int, session: str, numero: int) -> str:
    return f"bac-{serie.lower()}-{annee}-{session}-pc-ex{numero}"


def content_ids(content_dir: Optional[Path] = None) -> frozenset:
    """Ids des exercices de PC corrigés et vérifiés dans content/pc_*.py."""
    d = Path(content_dir or CONTENT_DIR)
    out: set[str] = set()
    for p in sorted(d.glob("pc_*.py")):
        out |= set(_ID_RX.findall(p.read_text(encoding="utf-8")))
    return frozenset(out)


def parse(path: Path) -> dict:
    """Une épreuve → {nom, fichier, serie, annee, session, consigne, exercices: [{numero, chapitres, enonce, ref}]}."""
    name = path.stem
    nm = _NAME_RX.match(name)
    if not nm:
        raise SujetError(f"{path.name} : nom attendu PC_<C|D>_<année>_<sn|sc>.md")
    meta, body = _front(path.read_text(encoding="utf-8"))
    serie, annee, session = nm.group(1), int(nm.group(2)), nm.group(3)
    if (meta.get("serie"), meta.get("annee"), meta.get("session")) != (serie, str(annee), session):
        raise SujetError(f"{path.name} : en-tête différent du nom du fichier")
    fichier = meta.get("fichier") or ""
    if not re.match(rf"^PC_{serie}_{annee}_{session}_(?:sujet|corrige)(?:_\d)?\.pdf$", fichier):
        raise SujetError(f"{path.name} : fichier PDF inattendu ({fichier!r})")
    heads = list(_EXO_RX.finditer(body))
    if not heads:
        raise SujetError(f"{path.name} : aucun « ## Exercice N »")
    exos = []
    for i, h in enumerate(heads):
        num = int(h.group(1))
        if num != i + 1:
            raise SujetError(f"{path.name} : exercices non numérotés 1, 2, 3… ({num} en position {i + 1})")
        end = heads[i + 1].start() if i + 1 < len(heads) else len(body)
        enonce = body[h.end():end].strip()
        ref = h.group(2)
        if ref:
            if ref != exercise_id(serie, annee, session, num):
                raise SujetError(f"{path.name} exercice {num} : renvoi {ref!r} inattendu")
            if enonce:
                raise SujetError(f"{path.name} exercice {num} : renvoi suivi d'un texte")
            exos.append({"numero": num, "titre": "", "chapitres": [], "enonce": "", "ref": ref})
            continue
        titre = (h.group(3) or "").strip()
        chaps = [c.strip() for c in (h.group(4) or "").split(";") if c.strip()]
        if not chaps:
            raise SujetError(f"{path.name} exercice {num} : chapitre manquant")
        for c in chaps:
            if c not in CHAPITRES:
                raise SujetError(f"{path.name} exercice {num} : chapitre inconnu {c!r}")
        if len(enonce) < 40:
            raise SujetError(f"{path.name} exercice {num} : énoncé vide ou trop court")
        if "|" in enonce:
            raise SujetError(f"{path.name} exercice {num} : « | » interdit (tableaux : « Tableau : a ; b / c ; d »)")
        exos.append({"numero": num, "titre": titre, "chapitres": chaps, "enonce": enonce, "ref": None})
    return {
        "nom": name, "fichier": fichier, "serie": serie, "annee": annee, "session": session,
        "consigne": body[: heads[0].start()].strip(), "exercices": exos,
    }


def sujets(directory: Optional[Path] = None) -> list[dict]:
    """Épreuves dont la fiche de vérification est complète."""
    d = Path(directory or DEFAULT_DIR)
    if not d.is_dir():
        return []
    fiches = load_verification(d)
    out = []
    for p in sorted(d.glob("PC_*.md")):
        s = parse(p)
        fiche = fiches.get(s["nom"])
        if verified(fiche) and fiche.get("pdf") == s["fichier"]:
            out.append(s)
    return out


def rows(directory: Optional[Path] = None) -> list[dict]:
    """Exercices vérifiés (hors renvois vers content/), au format de json_bac.json, sans correction."""
    out = []
    for s in sujets(directory):
        for e in s["exercices"]:
            if e["ref"]:
                continue
            out.append({
                "id": exercise_id(s["serie"], s["annee"], s["session"], e["numero"]),
                "filiere_id": s["serie"],
                "matiere_id": "pc",
                "annee": s["annee"],
                "session": "normale" if s["session"] == "sn" else "complementaire",
                "exercice_numero": e["numero"],
                "exercice_titre": e["titre"] or None,
                "ennonce_complet": e["enonce"],
                "correction": "",
                "correction_officielle": False,
                "validated_by_admin": True,
                "verifie_pdf": True,
                "sujet_pdf": s["fichier"],
                "chapitre": e["chapitres"][0],
                "chapitres": e["chapitres"],
            })
    return out


def signature(directory: Optional[Path] = None) -> tuple:
    d = Path(directory or DEFAULT_DIR)
    if not d.is_dir():
        return ()
    return tuple(sorted((p.name, p.stat().st_mtime_ns, p.stat().st_size) for p in d.iterdir() if p.is_file()))


@lru_cache(maxsize=4)
def _cached(directory: str, sig: tuple) -> tuple:
    d = Path(directory)
    keys = frozenset((s["serie"], s["annee"], s["session"]) for s in sujets(d))
    return tuple(rows(d)), keys, content_ids()


def _is_pc(e: dict) -> bool:
    return (e.get("matiere_id") or "").strip().lower() in ("pc", "physique", "chimie")


def _key(e: dict) -> Optional[tuple]:
    f = (e.get("filiere_id") or "").strip().upper()
    try:
        a = int(e.get("annee"))
    except (TypeError, ValueError):
        return None
    s = (e.get("session") or "").strip().lower()
    s = "sn" if s.startswith("n") or s == "sn" else "sc" if s.startswith("c") or s == "sc" else s
    return f, a, s


def with_verified_pc(data: list[dict], directory: Optional[Path] = None) -> list[dict]:
    """Les exercices du serveur, où la PC des épreuves vérifiées ici est remplacée
    par les énoncés vérifiés (sauf les exercices déjà corrigés dans content/)."""
    d = Path(directory or DEFAULT_DIR)
    vrows, keys, done = _cached(str(d), signature(d))
    if not keys:
        return list(data)
    kept = [e for e in data
            if not (_is_pc(e) and _key(e) in keys and (e.get("id") or "") not in done)]
    return kept + [dict(r) for r in vrows if r["id"] not in done]
