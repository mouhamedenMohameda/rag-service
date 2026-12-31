"""Alertes « cours à revoir » du correcteur (étape 5), sans IA.

Le site (/api/hint) envoie, après une correction faite avec les fiches des cours
BacUp, les manques de cet exercice :
  - ``manques`` : lignes cachées écrites par le correcteur (question, notion,
    « absente » ou « trop peu ») ;
  - ``sans_fiche`` : savoir-faire de l'exercice sans notion dans les cours,
    vus par le code (fiches_cours.choisir).

Une alerte regroupe matière, chapitre et notion, avec le nombre d'exercices
distincts, quelques exemples (id d'annale ou début du texte) et un statut :
``nouvelle``, ``corrigee`` ou ``faux_signal``. Un chapitre sans cours BacUp
donne une seule alerte « cours absent » par chapitre. Une alerte corrigée qui
revient repasse en ``nouvelle``.

Fichier : ``alertes_cours.json`` (à côté de json_bac.json, sur le serveur).

Routes admin (``X-Api-Key`` S2S) :
  - POST /admin/correcteur/alertes        enregistre les manques d'un exercice
  - GET  /admin/correcteur/alertes        liste (?statut=…&matiere=…)
  - PUT  /admin/correcteur/alertes/{id}   {"statut": "corrigee" | "faux_signal" | "nouvelle"}
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import tempfile
import threading
import unicodedata
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

from pydantic import BaseModel

STATUTS = ("nouvelle", "corrigee", "faux_signal")
EXEMPLES_MAX = 10
EXERCICES_MAX = 5000  # clés d'exercices gardées par alerte pour le compte sans doublon
_lock = threading.Lock()


def _norm(s: str) -> str:
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def cle_exercice(exo_id: Optional[str], texte: str) -> str:
    if exo_id:
        return exo_id
    return "txt:" + hashlib.sha1(_norm(texte).encode()).hexdigest()[:12]


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def _cours_du_chapitre(matiere: str) -> dict:
    try:
        import fiches_cours
        return fiches_cours.charger().get("cours_du_chapitre", {}).get(matiere, {})
    except Exception:  # noqa: BLE001
        return {}


def cours_de(matiere: str, chapitre: str) -> list[dict]:
    """Cours BacUp (dossier et PDF de la section « Cours ») du chapitre d'une alerte."""
    import fiches_cours
    dossiers = _cours_du_chapitre(matiere).get(chapitre) or []
    return [{"dossier": d, "pdf": fiches_cours.COURS_PDF[d]} for d in dossiers if d in fiches_cours.COURS_PDF]


def _lies(matiere: str) -> set:
    """Savoir-faire qui ont au moins une fiche de cours."""
    try:
        import fiches_cours
        return set(fiches_cours.charger().get("savoir_faire", {}).get(matiere, {}))
    except Exception:  # noqa: BLE001
        return set()


def _taxonomie(matiere: str):
    import fiches_cours
    return fiches_cours.taxonomie(matiere)


def regrouper(matiere: str, chapitre: Optional[str], manques: list, sans_fiche: list) -> list[dict]:
    """Manques d'un exercice → [{cle, matiere, chapitre, notion, statut_cours, source, question}]."""
    tax = _taxonomie(matiere)
    cours = _cours_du_chapitre(matiere)
    lies = _lies(matiere)
    out: dict[str, dict] = {}

    def ajouter(ch: str, notion: str, statut_cours: str, source: str, question: str = "") -> None:
        ch = ch or chapitre or "(chapitre inconnu)"
        if ch in cours and not cours[ch] and ch != "Méthodes (tous chapitres)":
            notion, statut_cours = "cours absent", "cours absent"  # une alerte par chapitre sans cours
        cle = f"{matiere}|{_norm(ch)}|{_norm(notion)}"
        a = out.setdefault(cle, {"cle": cle, "matiere": matiere, "chapitre": ch, "notion": notion,
                                 "statut_cours": statut_cours, "sources": set(), "questions": set()})
        a["sources"].add(source)
        if question:
            a["questions"].add(question)
        if statut_cours == "absente":
            a["statut_cours"] = "absente"

    for sid in sans_fiche or []:
        s = tax.skills.get(sid)
        if s:
            ajouter(s.chapitre, s.label, "absente", "code")
    for m in manques or []:
        notion = (m.get("notion") or "").strip()
        if not notion:
            continue
        st = "absente" if m.get("statut") == "absente" else "trop peu"
        # Rangée sous le savoir-faire des annales quand celui-ci n'a pas de fiche ; s'il en a,
        # le manque est plus fin que lui (rhéobase dans « potentiel d'action ») : on garde ses mots.
        sids = [x for x in tax.classify(notion, chapitre) if not tax.skills[x].generique]
        if sids:
            s = tax.skills[sids[0]]
            if sids[0] in lies:
                ajouter(s.chapitre, notion, st, "ia", m.get("question") or "")
            else:
                ajouter(s.chapitre, s.label, st, "ia", m.get("question") or "")
        else:
            ajouter(chapitre or "", notion, st, "ia", m.get("question") or "")
    return [{**a, "sources": sorted(a["sources"]), "questions": sorted(a["questions"])} for a in out.values()]


class AlertesStore:
    def __init__(self, path: Path):
        self.path = Path(path)

    def load(self) -> dict:
        try:
            return json.loads(self.path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return {}

    def _save(self, data: dict) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        fd, tmp = tempfile.mkstemp(dir=str(self.path.parent), suffix=".tmp")
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=1)
        os.replace(tmp, self.path)

    def enregistrer(self, matiere: str, chapitre: Optional[str], exo_id: Optional[str], texte: str,
                    manques: list, sans_fiche: list) -> list[str]:
        groupes = regrouper(matiere, chapitre, manques, sans_fiche)
        if not groupes:
            return []
        ex = cle_exercice(exo_id, texte)
        exemple = {"exercice": ex, "id": exo_id or None, "extrait": re.sub(r"\s+", " ", texte or "")[:160]}
        ids = []
        with _lock:
            data = self.load()
            for g in groupes:
                aid = hashlib.sha1(g["cle"].encode()).hexdigest()[:10]
                a = data.get(aid)
                if a is None:
                    a = data[aid] = {"id": aid, "matiere": g["matiere"], "chapitre": g["chapitre"],
                                     "notion": g["notion"], "statut_cours": g["statut_cours"],
                                     "statut": "nouvelle", "exercices": [], "nb_exercices": 0,
                                     "sources": [], "questions": [], "premiere": _now()}
                if ex not in a["exercices"]:
                    if len(a["exercices"]) < EXERCICES_MAX:
                        a["exercices"].append(ex)
                    a["nb_exercices"] = a.get("nb_exercices", 0) + 1
                    a.setdefault("exemples", [])
                    if len(a["exemples"]) < EXEMPLES_MAX:
                        a["exemples"].append(exemple)
                    if a["statut"] == "corrigee":
                        a["statut"] = "nouvelle"  # le manque revient après la correction du cours
                a["sources"] = sorted(set(a["sources"]) | set(g["sources"]))
                a["questions"] = sorted(set(a["questions"]) | set(g["questions"]))[:20]
                if g["statut_cours"] == "absente":
                    a["statut_cours"] = a["statut_cours"] if a["statut_cours"] == "cours absent" else "absente"
                a["derniere"] = _now()
                ids.append(aid)
            self._save(data)
        return ids

    def lister(self, statut: Optional[str] = None, matiere: Optional[str] = None) -> list[dict]:
        rows = [a for a in self.load().values()
                if (not statut or a["statut"] == statut) and (not matiere or a["matiere"] == matiere)]
        rows.sort(key=lambda a: (a["statut"] != "nouvelle", -a["nb_exercices"], a["matiere"], a["chapitre"]))
        return [{**{k: v for k, v in a.items() if k != "exercices"}, "cours": cours_de(a["matiere"], a["chapitre"])}
                for a in rows]

    def changer_statut(self, aid: str, statut: str) -> Optional[dict]:
        if statut not in STATUTS:
            raise ValueError(statut)
        with _lock:
            data = self.load()
            a = data.get(aid)
            if a is None:
                return None
            a["statut"] = statut
            a["statut_le"] = _now()
            self._save(data)
            return {k: v for k, v in a.items() if k != "exercices"}


# Au niveau du module : avec « from __future__ import annotations », FastAPI ne
# retrouve pas un modèle défini dans la fonction et le serveur ne démarre plus.
class Manque(BaseModel):
    question: str = ""
    notion: str
    statut: str


class Envoi(BaseModel):
    matiere: str
    chapitre: Optional[str] = None
    exercice_id: Optional[str] = None
    texte: str = ""
    manques: list[Manque] = []
    sans_fiche: list[str] = []


class Statut(BaseModel):
    statut: str


def build_alertes_router(store: AlertesStore, api_key: str):
    from fastapi import APIRouter, Depends, Header, HTTPException, Query

    router = APIRouter(prefix="/admin/correcteur", tags=["admin-correcteur"])

    def require_key(x_api_key: Optional[str] = Header(default=None)) -> None:
        if not x_api_key or x_api_key != api_key:
            raise HTTPException(401, "Auth S2S requise.")

    @router.post("/alertes", dependencies=[Depends(require_key)])
    def post_alertes(body: Envoi) -> dict:
        if body.matiere not in ("math", "pc", "svt"):
            raise HTTPException(400, "matiere doit être math, pc ou svt.")
        ids = store.enregistrer(body.matiere, body.chapitre, body.exercice_id, body.texte[:20000],
                                [m.__dict__ if not hasattr(m, "model_dump") else m.model_dump() for m in body.manques[:10]],
                                body.sans_fiche[:20])
        return {"alertes": ids}

    @router.get("/alertes", dependencies=[Depends(require_key)])
    def get_alertes(statut: Optional[str] = Query(None), matiere: Optional[str] = Query(None)) -> dict:
        return {"alertes": store.lister(statut, matiere)}

    @router.put("/alertes/{aid}", dependencies=[Depends(require_key)])
    def put_alerte(aid: str, body: Statut) -> dict:
        try:
            a = store.changer_statut(aid, body.statut)
        except ValueError:
            raise HTTPException(400, f"statut doit être {', '.join(STATUTS)}.")
        if a is None:
            raise HTTPException(404, "Alerte inconnue.")
        return a

    return router
