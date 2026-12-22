"""Annales en PDF (sujets et corrigés) d'une matière : partie commune.

Une matière (physique-chimie, SVT…) range ses PDF sous des noms fixes dans
``$RAG_PDF_ROOT/<dossier>/<C|D>/`` :

    PC_C_2019_sn_sujet.pdf                   sujet, session normale
    PC_C_2019_sc_corrige.pdf                 corrigé, session complémentaire
    PC_C_2019_sc_corrige_2.pdf               un deuxième corrigé de la même épreuve
    SVT_D_2024_sn_corrige_nonofficiel.pdf    corrigé qui n'est pas celui du jury
    SVT_D_2025_sn_sujet_ressaisi.pdf         sujet retapé (pas un scan de l'original)
    PC_D_recueil_2005-2014_corrige.pdf       recueil de plusieurs années

La mention ``_nonofficiel`` ou ``_ressaisi`` fait partie du nom : elle voyage
avec le fichier (rsync) et l'élève la voit sur le bouton.

Routes (clé S2S), pour chaque matière ``<route>`` (``annales-pc``, ``annales-svt``) :
  - GET /catalog/<route>?filiere=C          années, sessions, sujets, corrigés, recueils
  - GET /catalog/<route>/file/{nom}         le PDF (nom canonique seulement)
"""
from __future__ import annotations

import os
import re
import unicodedata
from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING, Iterator, Optional

# FastAPI n'est importé que pour monter les routes (``router``) : les scripts
# de rangement (scripts/ranger_annales_*.py) tournent sur le Mac avec python3
# seul, sans les dépendances du serveur.
if TYPE_CHECKING:
    from fastapi import APIRouter

FILIERES = ("C", "D")
SESSION_OF_CODE = {"sn": "normale", "sc": "complementaire"}
CODE_OF_SESSION = {v: k for k, v in SESSION_OF_CODE.items()}
# Mentions possibles dans le nom, montrées à l'élève.
TAGS = ("nonofficiel", "ressaisi")

MIN_BYTES = 5_000  # en dessous : PDF vide (Telegram en garde plusieurs d'1 Ko)

_TAG = r"(?:_(" + "|".join(TAGS) + r"))?"
_NUM = r"(?:_([2-9]))?"


def exam_re(prefix: str) -> re.Pattern:
    """Groupes : série, année, sn|sc, sujet|corrige, mention, numéro."""
    return re.compile(
        rf"^{prefix}_(C|D)_((?:19|20)\d\d)_(sn|sc)_(sujet|corrige){_TAG}{_NUM}\.pdf$"
    )


def recueil_re(prefix: str) -> re.Pattern:
    """Groupes : série, années (ou « annales »), sujet|corrige, mention, numéro."""
    return re.compile(
        rf"^{prefix}_(C|D)_recueil_((?:19|20)\d\d-(?:19|20)\d\d|annales)(?:_(sujet|corrige))?{_TAG}{_NUM}\.pdf$"
    )


@dataclass(frozen=True)
class Exam:
    filiere: str
    annee: int
    session: str  # "sn" | "sc"
    kind: str  # "sujet" | "corrige"
    prefix: str = "PC"
    tag: Optional[str] = None  # "nonofficiel" | "ressaisi" | None

    def canonical(self, n: int = 1) -> str:
        tag = f"_{self.tag}" if self.tag else ""
        suffix = f"_{n}" if n > 1 else ""
        return f"{self.prefix}_{self.filiere}_{self.annee}_{self.session}_{self.kind}{tag}{suffix}.pdf"


@dataclass(frozen=True)
class Recueil:
    filiere: str
    years: Optional[tuple[int, int]]
    kind: Optional[str]  # "sujet" | "corrige" | None (les deux, ou inconnu)
    prefix: str = "PC"
    tag: Optional[str] = None

    def canonical(self, n: int = 1) -> str:
        span = f"{self.years[0]}-{self.years[1]}" if self.years else "annales"
        kind = f"_{self.kind}" if self.kind else ""
        tag = f"_{self.tag}" if self.tag else ""
        suffix = f"_{n}" if n > 1 else ""
        return f"{self.prefix}_{self.filiere}_recueil_{span}{kind}{tag}{suffix}.pdf"


def norm_name(name: str) -> str:
    """Nom de fichier → minuscules sans accents ni ponctuation, « .pdf » et « (1) » retirés."""
    s = unicodedata.normalize("NFKD", name)
    s = "".join(ch for ch in s if not unicodedata.combining(ch)).lower().strip()
    while s.endswith(".pdf"):
        s = s[: -len(".pdf")].strip()
    s = re.sub(r"\s*\(\d+\)$", "", s)  # « (1) » ajouté par le navigateur
    return s


def filiere_of_folder(parts: list[str]) -> Optional[str]:
    """« …/bac c/… » → C : la série donnée par un dossier « bac c » ou « bac d ».

    ``parts`` : noms des dossiers parents, du plus proche au plus lointain.
    """
    for part in parts:
        m = re.fullmatch(r"bac\s*([cd])", norm_name(part).strip())
        if m:
            return m.group(1).upper()
    return None


def file_version(st: os.stat_result) -> str:
    """Version d'un PDF : change dès que le fichier est remplacé. Sert d'ETag, et
    de « ?v= » dans l'adresse pour que l'appareil de l'élève garde le PDF."""
    return f"{int(st.st_mtime):x}-{st.st_size:x}"


def _poids(p: Path) -> dict:
    st = p.stat()
    return {"bytes": st.st_size, "v": file_version(st)}


def parse_range(header: Optional[str], size: int) -> Optional[tuple[int, int]]:
    """« bytes=100-199 » → (100, 199), bornes comprises. None : pas de plage
    utilisable, on envoie tout. ValueError : plage hors du fichier (416)."""
    m = re.fullmatch(r"bytes=(\d*)-(\d*)", (header or "").strip(), re.ASCII)
    if not m or not (m.group(1) or m.group(2)):
        return None
    if not m.group(1):  # « bytes=-500 » : les 500 derniers octets
        n = int(m.group(2))
        if n == 0:
            raise ValueError("plage vide")
        return max(0, size - n), size - 1
    start = int(m.group(1))
    end = min(int(m.group(2)), size - 1) if m.group(2) else size - 1
    if start >= size:
        raise ValueError("plage hors du fichier")
    return (start, end) if start <= end else None


def _read_range(p: Path, start: int, end: int, block: int = 64 * 1024) -> Iterator[bytes]:
    left = end - start + 1
    with p.open("rb") as f:
        f.seek(start)
        while left > 0:
            data = f.read(min(block, left))
            if not data:
                return
            left -= len(data)
            yield data


class AnnalesPdf:
    """Lecture du dossier rangé d'une matière et routes /catalog/<route>."""

    def __init__(self, prefix: str, route: str, label: str):
        self.prefix = prefix
        self.route = route
        self.label = label
        self.exam_re = exam_re(prefix)
        self.recueil_re = recueil_re(prefix)

    def _files(self, root: Optional[Path], filiere: str) -> list[Path]:
        if root is None:
            return []
        folder = root / filiere
        if not folder.is_dir():
            return []
        return sorted(p for p in folder.iterdir() if p.is_file() and p.stat().st_size >= MIN_BYTES)

    def index(self, root: Optional[Path], filiere: str) -> dict:
        """Années (récentes d'abord) → sessions → sujets et corrigés, puis recueils."""
        years: dict[int, dict[str, dict[str, list[dict]]]] = {}
        recueils: list[dict] = []
        for p in self._files(root, filiere):
            name = unicodedata.normalize("NFC", p.name)
            m = self.exam_re.match(name)
            if m and m.group(1) == filiere:
                annee, code, kind = int(m.group(2)), m.group(3), m.group(4)
                slot = years.setdefault(annee, {}).setdefault(SESSION_OF_CODE[code], {"sujet": [], "corrige": []})
                slot[kind].append({"file": name, **_poids(p), "note": m.group(5)})
                continue
            m = self.recueil_re.match(name)
            if m and m.group(1) == filiere:
                recueils.append({
                    "file": name,
                    "annees": None if m.group(2) == "annales" else m.group(2),
                    "kind": m.group(3),
                    "note": m.group(4),
                    **_poids(p),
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

    def file_path(self, root: Optional[Path], name: str) -> Optional[Path]:
        """Chemin du PDF pour un nom canonique, ou None (nom refusé ou absent)."""
        if root is None:
            return None
        m = self.exam_re.match(name) or self.recueil_re.match(name)
        if not m:
            return None
        p = root / m.group(1) / name
        return p if p.is_file() and p.stat().st_size >= MIN_BYTES else None

    def router(self, root: Optional[Path], api_key: str) -> "APIRouter":
        from fastapi import APIRouter, Depends, Header, HTTPException, Query
        from fastapi.responses import FileResponse, Response, StreamingResponse

        router = APIRouter(prefix=f"/catalog/{self.route}", tags=["catalog"])

        def require_key(x_api_key: Optional[str] = Header(default=None)) -> None:
            if not x_api_key or x_api_key != api_key:
                raise HTTPException(401, "Clé S2S invalide.")

        @router.get("", dependencies=[Depends(require_key)])
        def browse(filiere: str = Query(...)) -> dict:
            f = filiere.strip().upper()
            if f not in FILIERES:
                raise HTTPException(400, "Série inconnue (C ou D).")
            return self.index(root, f)

        @router.get("/file/{name}", dependencies=[Depends(require_key)])
        def serve(
            name: str,
            if_none_match: Optional[str] = Header(default=None),
            range_: Optional[str] = Header(default=None, alias="Range"),
            if_range: Optional[str] = Header(default=None),
        ):
            """Le PDF entier (200), rien si l'élève a déjà cette version (304), ou
            la partie demandée (206) : reprise d'un téléchargement coupé."""
            p = self.file_path(root, name)
            if p is None:
                raise HTTPException(404, "Annale introuvable.")
            st = p.stat()
            etag = f'"{file_version(st)}"'
            headers = {
                "Content-Disposition": f'inline; filename="{name}"',
                "Cache-Control": "public, max-age=604800",
                "X-Content-Type-Options": "nosniff",
                "ETag": etag,
                "Accept-Ranges": "bytes",
            }
            known = [t.strip().removeprefix("W/") for t in (if_none_match or "").split(",")]
            if etag in known or "*" in known:
                return Response(status_code=304, headers=headers)
            # If-Range : la plage ne vaut que pour la version déjà commencée.
            wanted = range_ if not if_range or if_range.strip() == etag else None
            try:
                part = parse_range(wanted, st.st_size)
            except ValueError:
                return Response(status_code=416, headers={"Content-Range": f"bytes */{st.st_size}"})
            if part:
                start, end = part
                return StreamingResponse(
                    _read_range(p, start, end), status_code=206, media_type="application/pdf",
                    headers={**headers, "Content-Range": f"bytes {start}-{end}/{st.st_size}",
                             "Content-Length": str(end - start + 1)},
                )
            return FileResponse(p, media_type="application/pdf", headers=headers, stat_result=st)

        return router
