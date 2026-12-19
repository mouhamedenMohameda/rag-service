"""Annales de maths en PDF : sujets et corrigés, par série, année et session.

Même fonctionnement que la physique-chimie et la SVT (annales_pdf.py) : les PDF
de l'archive « Sujets corrigés math » du Mac (celle qui a servi à retaper les
exercices) sont rangés sous des noms fixes dans
``$RAG_PDF_ROOT/annales_maths/<C|D>/`` (ou ``RAG_ANNALES_MATHS_DIR``) par
``scripts/ranger_annales_maths.py`` :

    MATH_C_2019_sn_sujet.pdf
    MATH_D_2021_sc_corrige.pdf
    MATH_C_recueil_2016-2025.pdf

L'élève les ouvre à la place des exercices retapés en KaTeX.

Routes (clé S2S) :
  - GET /catalog/annales-maths?filiere=C          années, sessions, sujets, corrigés, recueils
  - GET /catalog/annales-maths/file/{nom}         le PDF (nom canonique seulement)
"""
from __future__ import annotations

import os
import re
from pathlib import Path
from typing import Optional

from annales_pdf import AnnalesPdf, Exam, Recueil, filiere_of_folder, norm_name

MATHS = AnnalesPdf("MATH", "annales-maths", "Maths")
EXAM_RE = MATHS.exam_re
RECUEIL_RE = MATHS.recueil_re

# Mots d'une autre matière : jamais des maths.
OTHER_SUBJECT = {"pc", "physique", "chimie", "phisique", "svt", "science", "sciences", "naturelle", "naturelles"}


def _norm(name: str) -> str:
    s = norm_name(name)
    s = s.replace("bacc", "bac c").replace("bacd", "bac d")
    s = re.sub(r"(?<=[a-z])(?=\d)|(?<=\d)(?=[a-z])", " ", s)
    s = re.sub(r"[\s_\-.&+,()]+", " ", s)
    return s.strip()


def is_maths_folder(parts: list[str]) -> bool:
    """Vrai si un des dossiers parents est un dossier de maths (« Sujets corrigés math »)."""
    return any(re.search(r"\bmath", norm_name(p)) for p in parts)


def classify_source_name(name: str, parents: list[str]) -> tuple[Optional[Exam | Recueil], Optional[str]]:
    """(clé, None) pour un PDF de maths reconnu ; (None, raison) pour un PDF de
    maths écarté ; (None, None) pour ce qui n'est pas des maths ou reste illisible.

    ``parents`` : noms des dossiers parents, du plus proche au plus lointain.
    """
    s = _norm(name)
    toks = s.split()
    named_maths = bool({"ma", "math", "maths", "mathematiques"} & set(toks)) or "math" in s.replace(" ", "")
    if not named_maths and not is_maths_folder(parents):
        return None, None
    if OTHER_SUBJECT & set(toks):
        return None, "pas des maths"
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
        return Recueil(filiere, (years[0], years[-1]), "corrige" if corrige else None, "MATH"), None
    if not years:
        return None, None
    if {"sc", "comp", "complementaire"} & set(toks):
        session = "sc"
    elif {"sn", "normale", "normal"} & set(toks):
        session = "sn"
    else:
        return None, None
    return Exam(filiere, years[0], session, "corrige" if corrige else "sujet", "MATH"), None


def default_root() -> Optional[Path]:
    explicit = os.environ.get("RAG_ANNALES_MATHS_DIR")
    if explicit:
        return Path(explicit)
    pdf_root = os.environ.get("RAG_PDF_ROOT")
    return Path(pdf_root) / "annales_maths" if pdf_root else None


def build_annales_maths_router(root: Optional[Path], api_key: str):
    return MATHS.router(root, api_key)
