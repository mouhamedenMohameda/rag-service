"""Annales de physique-chimie en PDF : sujets et corrigés, par série, année et session.

Les PDF sont rangés à part, sous des noms fixes, dans
``$RAG_PDF_ROOT/annales_pc/<C|D>/`` :

    PC_C_2019_sn_sujet.pdf        sujet, session normale
    PC_C_2019_sc_corrige.pdf      corrigé, session complémentaire
    PC_C_2019_sc_corrige_2.pdf    un deuxième corrigé de la même épreuve
    PC_D_recueil_2005-2014_corrige.pdf   recueil de plusieurs années

Ce dossier n'est pas indexé par ``ingest.py`` (aucun motif de
``common.FOLDER_PATTERNS`` ne le reconnaît) : les mêmes PDF existent déjà,
sous leurs noms d'origine, dans le dossier « phisique et chimie ».

``scripts/ranger_annales_pc.py`` copie les PDF téléchargés (Telegram, Drive…)
dans ce dossier en devinant série, année, session et sujet/corrigé à partir du
nom de fichier (``classify_source_name``).

Routes (clé S2S) :
  - GET /catalog/annales-pc?filiere=C          années, sessions, sujets, corrigés, recueils
  - GET /catalog/annales-pc/file/{nom}         le PDF (nom canonique seulement)
"""
from __future__ import annotations

import os
import re
from pathlib import Path
from typing import Optional

from annales_pdf import (  # noqa: F401  (réexportés pour les scripts et les tests)
    CODE_OF_SESSION,
    FILIERES,
    MIN_BYTES,
    SESSION_OF_CODE,
    AnnalesPdf,
    Exam,
    Recueil,
    filiere_of_folder,
    norm_name,
)

PC = AnnalesPdf("PC", "annales-pc", "Physique-chimie")
# Noms canoniques. Rien d'autre n'est listé ni servi.
EXAM_RE = PC.exam_re
RECUEIL_RE = PC.recueil_re


# ─── Classer un nom de fichier d'origine ────────────────────────────────────


# Noms que la règle générale classerait mal. Clé : nom normalisé
# (``_norm``), sans « .pdf » ni « (1) ». Valeur None : à ignorer.
OVERRIDES: dict[str, Optional[Exam | Recueil]] = {
    # Sur le Mac, ce fichier contient en fait les sujets de la série D 2015-2019,
    # déjà présents un par un.
    "bac c pc 2015 a 2019 corrige": None,
    # Chaîne Telegram de la série C, sans la série dans le nom.
    "correction bac 2024 pc sc": Exam("C", 2024, "sc", "corrige"),
    # Chaîne Telegram de la série D ; vérifié : Bac 2024, Sciences de la nature,
    # session normale.
    "correction bac 2024 physique chimie": Exam("D", 2024, "sn", "corrige"),
}


def _norm(name: str) -> str:
    s = norm_name(name)
    s = s.replace("p.c", "pc")
    s = s.replace("bacc", "bac c").replace("bacd", "bac d")
    s = re.sub(r"(?<=[a-z])(?=\d)|(?<=\d)(?=[a-z])", " ", s)
    s = s.replace("pcsn", "pc sn").replace("pcsc", "pc sc")
    s = re.sub(r"[\s_\-.&+,]+", " ", s)
    return s.strip()


def is_pc_folder(parts: list[str]) -> bool:
    """Vrai si un des dossiers parents est un dossier de physique-chimie."""
    return any(re.search(r"\bph[iy]sique\b", _norm(part)) for part in parts)


# Mots d'une autre matière : un fichier qui les porte n'est jamais classé en PC
# d'après son seul dossier (le dossier « bac c » du Mac contient aussi des maths).
OTHER_SUBJECT = {"ma", "math", "maths", "mathematiques", "science", "sciences", "svt", "sn7"}


def classify_source_name(
    name: str, folder_filiere: Optional[str] = None, pc_folder: bool = False,
) -> Optional[Exam | Recueil]:
    """Devine série, année, session et sujet/corrigé d'après un nom de fichier.

    ``folder_filiere`` : série du dossier, utilisée seulement si le nom n'en
    donne pas. ``pc_folder`` : le fichier est rangé dans un dossier de
    physique-chimie, ce qui suffit quand le nom ne dit pas « PC ». None : pas
    un PDF de physique-chimie reconnu (maths, SVT, livre…) ou trop ambigu
    (série ou session absente).
    """
    s = _norm(name)
    if s in OVERRIDES:
        return OVERRIDES[s]
    toks = s.split()
    if not ({"pc", "physique", "chimie"} & set(toks)):
        if not pc_folder or OTHER_SUBJECT & set(toks):
            return None
    filieres = {t.upper() for t in toks if t in ("c", "d")}
    if not filieres and folder_filiere in FILIERES:
        filieres = {folder_filiere}
    if len(filieres) != 1:
        return None
    filiere = filieres.pop()
    years = sorted({int(t) for t in toks if re.fullmatch(r"(19|20)\d\d", t)})
    corrige = any(t.startswith("corr") for t in toks)
    if len(years) >= 2:
        return Recueil(filiere, (years[0], years[-1]), "corrige" if corrige else None)
    if not years:
        if "annales" in toks:
            return Recueil(filiere, None, "corrige" if corrige else None)
        return None
    sessions = {t for t in toks if t in SESSION_OF_CODE}
    if len(sessions) != 1:
        return None
    return Exam(filiere, years[0], sessions.pop(), "corrige" if corrige else "sujet")


# ─── Lire le dossier rangé ──────────────────────────────────────────────────


def default_root() -> Optional[Path]:
    explicit = os.environ.get("RAG_ANNALES_PC_DIR")
    if explicit:
        return Path(explicit)
    pdf_root = os.environ.get("RAG_PDF_ROOT")
    return Path(pdf_root) / "annales_pc" if pdf_root else None


def index(root: Optional[Path], filiere: str) -> dict:
    """Années (récentes d'abord) → sessions → sujets et corrigés, puis recueils."""
    return PC.index(root, filiere)


def file_path(root: Optional[Path], name: str) -> Optional[Path]:
    """Chemin du PDF pour un nom canonique, ou None (nom refusé ou absent)."""
    return PC.file_path(root, name)


def build_annales_pc_router(root: Optional[Path], api_key: str):
    return PC.router(root, api_key)
