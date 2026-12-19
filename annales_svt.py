"""Annales de SVT (sciences naturelles) en PDF : sujets et corrigés, par série, année et session.

Même fonctionnement que la physique-chimie (annales_pc.py, annales_pdf.py) :
les PDF sont rangés sous des noms fixes dans ``$RAG_PDF_ROOT/annales_svt/<C|D>/``
(ou ``RAG_ANNALES_SVT_DIR``) par ``scripts/ranger_annales_svt.py``, qui lit le
dossier « Science naturelle » des annales sur le Mac.

    SVT_D_2019_sn_sujet.pdf
    SVT_D_2024_sn_corrige_nonofficiel.pdf
    SVT_D_2025_sn_sujet_ressaisi.pdf
    SVT_D_recueil_2000-2010_corrige_nonofficiel.pdf

Corrigés : seuls ceux qui portent l'en-tête et le barème de l'épreuve (relevé du
19 décembre 2026, ``verification_svt_2026-12-19.md`` sur le Mac) sont rangés
sans mention. Tous les autres sont rangés « non officiel », par prudence.

Routes (clé S2S) :
  - GET /catalog/annales-svt?filiere=D          années, sessions, sujets, corrigés, recueils
  - GET /catalog/annales-svt/file/{nom}         le PDF (nom canonique seulement)
"""
from __future__ import annotations

import os
import re
from pathlib import Path
from typing import Optional

from annales_pdf import AnnalesPdf, Exam, Recueil, filiere_of_folder, norm_name

SVT = AnnalesPdf("SVT", "annales-svt", "SVT")
EXAM_RE = SVT.exam_re
RECUEIL_RE = SVT.recueil_re

# Corrigés à l'apparence officielle (en-tête du ministère, barème). Les autres
# sont rangés avec la mention « nonofficiel ».
OFFICIAL_CORRIGES = {
    ("D", 2015, "sn"), ("D", 2017, "sn"), ("D", 2019, "sn"), ("D", 2022, "sn"), ("D", 2023, "sn"),
    ("D", 2025, "sc"),
}

# Sujets venus de Telegram qui sont retapés, pas scannés : rangés « ressaisi ».
RESSAISIS = {("D", 2025, "sn"), ("D", 2025, "sc"), ("D", 2026, "sn"), ("D", 2026, "sc"), ("C", 2024, "sc")}
TELEGRAM_FOLDER = "telegram-a-verifier"

# Fichiers à ne pas publier, avec la raison montrée par le script. Clé : nom
# normalisé (``_norm``).
SKIP: dict[str, str] = {
    "bac d sn 2012 sn corrige": "page blanche",
    "bac d sn 2013 sn corrige": "page blanche",
    "bac d sn 2020 sn corrige": "page blanche",
    "bac c sn 2011 2020 sn corrige": "cahier commercial (papeterie) : pas à BacUp de le diffuser",
    "c 2024 sc sujet": "sujet retapé, figure de l'exercice 3 fausse : à comparer à l'original",
}

# Mots d'une autre matière : jamais de la SVT.
OTHER_SUBJECT = {"pc", "physique", "chimie", "phisique", "math", "maths", "mathematiques", "ma"}


def _norm(name: str) -> str:
    s = norm_name(name)
    s = s.replace("s.c", "sc").replace("s.n", "sn")
    s = re.sub(r"(?<=[a-z])(?=\d)|(?<=\d)(?=[a-z])", " ", s)
    s = re.sub(r"[\s_\-.&+,]+", " ", s)
    return s.strip()


def is_svt_folder(parts: list[str]) -> bool:
    """Vrai si un des dossiers parents est le dossier de SVT (« Science naturelle »)."""
    return any(re.search(r"\bsciences? naturelles?\b|\bsvt\b", norm_name(p)) for p in parts)


def _session(toks: list[str]) -> Optional[str]:
    """sn / sc, sachant que « SN » veut aussi dire « sciences naturelles ».

    « Bac D SN 2011 sc » → sc ; « Bac C 2010 SN sn » → sn (deux fois) ;
    « D-2025-sn-sujet » → sn (après l'année) ; « Bac D SN 2013 » → None.
    """
    if "normale" in toks or "normal" in toks:
        return "sn"
    if "complementaire" in toks:
        return "sc"
    if "sc" in toks:
        return "sc"
    n = toks.count("sn")
    if n >= 2:
        return "sn"
    if n == 1:
        years = [i for i, t in enumerate(toks) if re.fullmatch(r"(19|20)\d\d", t)]
        if years and toks.index("sn") > years[0]:
            return "sn"
    return None


def classify_source_name(name: str, parents: list[str]) -> tuple[Optional[Exam | Recueil], Optional[str]]:
    """(clé, None) pour un PDF de SVT reconnu ; (None, raison) pour un PDF de SVT
    écarté ; (None, None) pour ce qui n'est pas de la SVT ou reste illisible.

    ``parents`` : noms des dossiers parents, du plus proche au plus lointain.
    """
    s = _norm(name)
    toks = s.split()
    named_svt = bool({"svt", "science", "sciences"} & set(toks))
    if not named_svt and not is_svt_folder(parents):
        return None, None
    if OTHER_SUBJECT & set(toks):
        return None, "pas de la SVT"
    if s in SKIP:
        return None, SKIP[s]
    filieres = {t.upper() for t in toks if t in ("c", "d")}
    if not filieres:
        f = filiere_of_folder(parents)
        filieres = {f} if f else set()
    if len(filieres) != 1:
        return None, None
    filiere = filieres.pop()
    corrige = any(t.startswith("corr") for t in toks) or any("corrig" in norm_name(p) for p in parents[:1])
    years = sorted({int(t) for t in toks if re.fullmatch(r"(19|20)\d\d", t)})
    if len(years) >= 2:
        kind = "corrige" if corrige else None
        return Recueil(filiere, (years[0], years[-1]), kind, "SVT", "nonofficiel" if corrige else None), None
    if not years:
        return None, None
    session = _session(toks)
    if session is None:
        return None, None
    annee = years[0]
    tag = None
    if corrige and (filiere, annee, session) not in OFFICIAL_CORRIGES:
        tag = "nonofficiel"
    if not corrige and (filiere, annee, session) in RESSAISIS and TELEGRAM_FOLDER in parents:
        tag = "ressaisi"
    return Exam(filiere, annee, session, "corrige" if corrige else "sujet", "SVT", tag), None


def default_root() -> Optional[Path]:
    explicit = os.environ.get("RAG_ANNALES_SVT_DIR")
    if explicit:
        return Path(explicit)
    pdf_root = os.environ.get("RAG_PDF_ROOT")
    return Path(pdf_root) / "annales_svt" if pdf_root else None


def build_annales_svt_router(root: Optional[Path], api_key: str):
    return SVT.router(root, api_key)
