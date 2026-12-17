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
import unicodedata
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

from fastapi import APIRouter, Depends, Header, HTTPException, Query
from fastapi.responses import FileResponse

FILIERES = ("C", "D")
SESSION_OF_CODE = {"sn": "normale", "sc": "complementaire"}
CODE_OF_SESSION = {v: k for k, v in SESSION_OF_CODE.items()}

# Noms canoniques. Rien d'autre n'est listé ni servi.
EXAM_RE = re.compile(r"^PC_(C|D)_((?:19|20)\d\d)_(sn|sc)_(sujet|corrige)(?:_([2-9]))?\.pdf$")
RECUEIL_RE = re.compile(r"^PC_(C|D)_recueil_((?:19|20)\d\d-(?:19|20)\d\d|annales)(?:_(sujet|corrige))?(?:_([2-9]))?\.pdf$")

MIN_BYTES = 5_000  # en dessous : PDF vide (Telegram en garde plusieurs d'1 Ko)


# ─── Classer un nom de fichier d'origine ────────────────────────────────────


@dataclass(frozen=True)
class Exam:
    filiere: str
    annee: int
    session: str  # "sn" | "sc"
    kind: str  # "sujet" | "corrige"

    def canonical(self, n: int = 1) -> str:
        suffix = f"_{n}" if n > 1 else ""
        return f"PC_{self.filiere}_{self.annee}_{self.session}_{self.kind}{suffix}.pdf"


@dataclass(frozen=True)
class Recueil:
    filiere: str
    years: Optional[tuple[int, int]]
    kind: Optional[str]  # "sujet" | "corrige" | None (les deux, ou inconnu)

    def canonical(self, n: int = 1) -> str:
        span = f"{self.years[0]}-{self.years[1]}" if self.years else "annales"
        kind = f"_{self.kind}" if self.kind else ""
        suffix = f"_{n}" if n > 1 else ""
        return f"PC_{self.filiere}_recueil_{span}{kind}{suffix}.pdf"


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
    s = unicodedata.normalize("NFKD", name)
    s = "".join(ch for ch in s if not unicodedata.combining(ch)).lower().strip()
    while s.endswith(".pdf"):
        s = s[: -len(".pdf")].strip()
    s = re.sub(r"\s*\(\d+\)$", "", s)  # « (1) » ajouté par le navigateur
    s = s.replace("p.c", "pc")
    s = s.replace("bacc", "bac c").replace("bacd", "bac d")
    s = re.sub(r"(?<=[a-z])(?=\d)|(?<=\d)(?=[a-z])", " ", s)
    s = s.replace("pcsn", "pc sn").replace("pcsc", "pc sc")
    s = re.sub(r"[\s_\-.&+,]+", " ", s)
    return s.strip()


def filiere_of_folder(parts: list[str]) -> Optional[str]:
    """« …/bac c/… » → C : la série donnée par un dossier « bac c » ou « bac d ».

    ``parts`` : noms des dossiers parents, du plus proche au plus lointain.
    """
    for part in parts:
        m = re.fullmatch(r"bac ([cd])", _norm(part))
        if m:
            return m.group(1).upper()
    return None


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


def _files(root: Optional[Path], filiere: str) -> list[Path]:
    if root is None:
        return []
    folder = root / filiere
    if not folder.is_dir():
        return []
    return sorted(p for p in folder.iterdir() if p.is_file() and p.stat().st_size >= MIN_BYTES)


def index(root: Optional[Path], filiere: str) -> dict:
    """Années (récentes d'abord) → sessions → sujets et corrigés, puis recueils."""
    years: dict[int, dict[str, dict[str, list[dict]]]] = {}
    recueils: list[dict] = []
    for p in _files(root, filiere):
        name = unicodedata.normalize("NFC", p.name)
        m = EXAM_RE.match(name)
        if m and m.group(1) == filiere:
            annee, code, kind = int(m.group(2)), m.group(3), m.group(4)
            slot = years.setdefault(annee, {}).setdefault(SESSION_OF_CODE[code], {"sujet": [], "corrige": []})
            slot[kind].append({"file": name, "bytes": p.stat().st_size})
            continue
        m = RECUEIL_RE.match(name)
        if m and m.group(1) == filiere:
            recueils.append({
                "file": name,
                "annees": None if m.group(2) == "annales" else m.group(2),
                "kind": m.group(3),
                "bytes": p.stat().st_size,
            })
    out_years = []
    for annee in sorted(years, reverse=True):
        sessions = []
        for session in ("normale", "complementaire"):
            slot = years[annee].get(session)
            if slot:
                sessions.append({"session": session, "sujets": slot["sujet"], "corriges": slot["corrige"]})
        out_years.append({"annee": annee, "sessions": sessions})
    return {"filiere_id": filiere, "years": out_years, "recueils": recueils}


def file_path(root: Optional[Path], name: str) -> Optional[Path]:
    """Chemin du PDF pour un nom canonique, ou None (nom refusé ou absent)."""
    if root is None:
        return None
    m = EXAM_RE.match(name) or RECUEIL_RE.match(name)
    if not m:
        return None
    p = root / m.group(1) / name
    return p if p.is_file() and p.stat().st_size >= MIN_BYTES else None


def build_annales_pc_router(root: Optional[Path], api_key: str) -> APIRouter:
    router = APIRouter(prefix="/catalog/annales-pc", tags=["catalog"])

    def require_key(x_api_key: Optional[str] = Header(default=None)) -> None:
        if not x_api_key or x_api_key != api_key:
            raise HTTPException(401, "Clé S2S invalide.")

    @router.get("", dependencies=[Depends(require_key)])
    def browse(filiere: str = Query(...)) -> dict:
        f = filiere.strip().upper()
        if f not in FILIERES:
            raise HTTPException(400, "Série inconnue (C ou D).")
        return index(root, f)

    @router.get("/file/{name}", dependencies=[Depends(require_key)])
    def serve(name: str):
        p = file_path(root, name)
        if p is None:
            raise HTTPException(404, "Annale introuvable.")
        return FileResponse(p, media_type="application/pdf", headers={
            "Content-Disposition": f'inline; filename="{name}"',
            "Cache-Control": "public, max-age=86400",
            "X-Content-Type-Options": "nosniff",
        })

    return router
