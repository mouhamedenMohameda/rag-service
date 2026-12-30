"""Réglages du correcteur (/api/hint du site), changés depuis l'admin.

``correcteur_reglages.json`` (à côté de json_bac.json, sur le serveur) :
  - ``fiches_cours`` (faux par défaut) : /catalog/questions renvoie aussi les
    fiches des cours BacUp utiles à l'exercice (fiches_cours.py), que le site
    met dans la consigne du correcteur.

Routes admin (``X-Api-Key`` S2S) :
  - GET /admin/correcteur/reglages
  - PUT /admin/correcteur/reglages   {"fiches_cours": true|false}
"""
from __future__ import annotations

import json
import os
import tempfile
import threading
from pathlib import Path
from typing import Optional

from pydantic import BaseModel

DEFAUTS = {"fiches_cours": False}
_lock = threading.Lock()


class ReglagesStore:
    def __init__(self, path: Path):
        self.path = Path(path)

    def load(self) -> dict:
        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            data = {}
        return {k: bool(data.get(k, v)) for k, v in DEFAUTS.items()}

    def save(self, changes: dict) -> dict:
        with _lock:
            data = self.load()
            for k in DEFAUTS:
                if k in changes and changes[k] is not None:
                    data[k] = bool(changes[k])
            self.path.parent.mkdir(parents=True, exist_ok=True)
            fd, tmp = tempfile.mkstemp(dir=str(self.path.parent), suffix=".tmp")
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=1)
            os.replace(tmp, self.path)
            return data


# Au niveau du module : avec « from __future__ import annotations », FastAPI ne
# retrouve pas un modèle défini dans la fonction et le serveur ne démarre plus.
class Patch(BaseModel):
    fiches_cours: Optional[bool] = None


def build_reglages_router(store: ReglagesStore, api_key: str):
    from fastapi import APIRouter, Depends, Header, HTTPException

    router = APIRouter(prefix="/admin/correcteur", tags=["admin-correcteur"])

    def require_key(x_api_key: Optional[str] = Header(default=None)) -> None:
        if not x_api_key or x_api_key != api_key:
            raise HTTPException(401, "Auth S2S requise.")

    @router.get("/reglages", dependencies=[Depends(require_key)])
    def get_reglages() -> dict:
        return store.load()

    @router.put("/reglages", dependencies=[Depends(require_key)])
    def put_reglages(body: Patch) -> dict:
        return store.save(body.model_dump() if hasattr(body, "model_dump") else body.dict())

    return router


QUESTION_MAX = 300  # caractères envoyés par question à l'IA qui étiquette
QUESTIONS_MAX = 25


def fiches_pour(text: str, matiere: Optional[str], chapitre: Optional[str],
                notions: Optional[list] = None) -> Optional[dict]:
    """Fiches de cours pour le texte d'un exercice (sans IA). None sans matière.

    ``notions`` : savoir-faire choisis par l'IA pour chaque question (même ordre que
    ``questions`` de la réponse), dans la liste fermée ``liste`` du chapitre."""
    if matiere not in ("math", "pc", "svt"):
        return None
    import fiches_cours
    import question_bank

    _, sqs = question_bank.split_student(text)
    questions = [q.text for q in sqs if q.kind == "q" and q.text.strip()] or [text]
    c = fiches_cours.choisir(matiere, questions, chapitre, notions=notions)
    etiquetees = sum(1 for i in range(len(questions))
                     if notions and i < len(notions) and fiches_cours.notions_valides(matiere, chapitre, notions[i]))
    return {
        "texte": c.texte,
        "tokens": c.tokens,
        "refs": [{"ref": f["ref"], "cours": f["cours"], "titre": f["titre"], "tokens": f["tokens"]} for f in c.fiches],
        "sans_fiche": c.sans_fiche,
        # Pour l'étiquette de l'IA : questions découpées (début) et liste fermée du chapitre.
        "questions": [q.strip()[:QUESTION_MAX] for q in questions][:QUESTIONS_MAX],
        "liste": fiches_cours.notions_du_chapitre(matiere, chapitre),
        "etiquetees": etiquetees,
    }
