"""Charge les chapitres « sans cours » (physique-chimie) dans les données.

Les modules de content/ qui définissent ``CHAPITRES = {chapitre: [notions]}``
(aujourd'hui content/pc_chapitres.py) donnent, par chapitre, les notions sous
lesquelles les exercices vérifiés sont montrés aux élèves. Il n'y a pas de cours
(contrairement à load_chapter_content.py, qui exige un cours par notion).

Par défaut : SIMULATION (rien n'est écrit). --apply pour écrire ; chaque
fichier modifié est sauvegardé avant dans json_backups/.

Ce que fait --apply :
  1. notions_registry.json : crée les notions absentes, met à jour libellé et
     mots-clés des notions du module.
  2. publications.json : fixe la liste de notions de chaque chapitre, pour
     chaque série qui a des exercices de ce chapitre, si elle n'est pas encore
     fixée ou si elle ne contient que des notions du module (liste faite par
     ce script, pas par l'admin). Une liste choisie par l'admin n'est jamais
     touchée (--force-lists pour la remplacer). Le statut n'est pas modifié :
     la publication se fait avec validate_and_publish.py.
  3. Exercices VÉRIFIÉS (énoncé dans un module de content/) : les notions du
     chapitre sont recalculées à partir de l'énoncé et de la correction
     vérifiés (mots-clés) ; les autres notions de l'exercice sont gardées.
     Les exercices non vérifiés ne sont pas touchés.

Usage (depuis rag-service/) :
  python scripts/load_chapitres_sans_cours.py            # simulation
  python scripts/load_chapitres_sans_cours.py --apply
"""
from __future__ import annotations

import argparse
import importlib
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "content"))

from admin_api import AdminStore  # noqa: E402
from admin_chapters import (  # noqa: E402
    PublicationsStore,
    RegistryStore,
    _canon_matiere,
    _chapters_of,
)

FILIERES = ("C", "D")


def chapter_modules() -> list:
    out = []
    for p in sorted((ROOT / "content").glob("*.py")):
        if p.stem.startswith("_"):
            continue
        m = importlib.import_module(p.stem)
        if isinstance(getattr(m, "CHAPITRES", None), dict):
            out.append(m)
    return out


def verified_texts() -> dict[str, str]:
    """id d'exercice → énoncé + correction vérifiés (modules de content/)."""
    texts: dict[str, list[str]] = {}
    for p in sorted((ROOT / "content").glob("*.py")):
        if p.stem.startswith("_"):
            continue
        m = importlib.import_module(p.stem)
        for eid, it in getattr(m, "ENONCES", {}).items():
            texts.setdefault(eid, []).insert(0, it.get("enonce") or "")
        for eid, it in getattr(m, "CORRECTIONS", {}).items():
            if it.get("correction"):
                texts.setdefault(eid, []).append(it["correction"])
    return {k: "\n".join(v) for k, v in texts.items()}


def plan(data: list[dict], registry: dict, pubs: dict, modules: list, texts: dict[str, str],
         force_lists: bool = False) -> dict:
    """Calcule les changements (sans rien écrire). Modifie ``data`` et ``registry`` en place."""
    from admin_chapters import chapter_key

    reg_new, reg_upd, lists, tagged = [], [], [], []
    for mod in modules:
        m = _canon_matiere(mod.MATIERE)
        own_ids = {n["id"] for ns in mod.CHAPITRES.values() for n in ns}
        # 1. registre
        for ch, notions in mod.CHAPITRES.items():
            for n in notions:
                cur = registry.get(n["id"])
                if cur is None:
                    registry[n["id"]] = {"label": n["label"], "matiere_id": m, "aliases": [],
                                         "chapitre": ch, "keywords": list(n["keywords"])}
                    reg_new.append(n["id"])
                elif cur.get("label") != n["label"] or cur.get("keywords") != n["keywords"]:
                    cur["label"], cur["keywords"] = n["label"], list(n["keywords"])
                    reg_upd.append(n["id"])
        # 2. listes de notions des chapitres
        scope = [e for e in data if _canon_matiere(e.get("matiere_id") or "") == m]
        for ch in mod.CHAPITRES:
            for f in FILIERES:
                if not any(e.get("filiere_id") == f and ch in _chapters_of(e) for e in scope):
                    continue
                wanted = [n["id"] for n in mod.notions_of(ch, f)]
                cur = pubs.get(chapter_key(f, m, ch)) or {}
                have = cur.get("notion_ids")
                ours = have is None or set(have) <= own_ids
                if have != wanted and (ours or force_lists):
                    lists.append((f, m, ch, wanted))
        # 3. notions des exercices vérifiés
        for e in scope:
            eid = e.get("id")
            if eid not in texts:
                continue
            chs = [c for c in _chapters_of(e) if c in mod.CHAPITRES]
            if not chs:
                continue
            f = e.get("filiere_id")
            canon = {n["id"] for c in chs for n in mod.notions_of(c)}
            detected = []
            for c in chs:
                detected += [i for i in mod.detect(texts[eid], mod.notions_of(c, f)) if i not in detected]
            old = list(e.get("notion_ids") or [])
            new = [i for i in old if i not in canon] + detected
            if new != old:
                e["notion_ids"] = new
                tagged.append((eid, detected))
    return {"reg_new": reg_new, "reg_upd": reg_upd, "lists": lists, "tagged": tagged}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true", help="écrire (sinon simulation)")
    ap.add_argument("--force-lists", action="store_true",
                    help="remplacer aussi une liste de notions choisie par l'admin")
    ap.add_argument("--json", default=os.environ.get("RAG_JSON_BAC", str(ROOT / "json_bac.json")))
    a = ap.parse_args()

    path = Path(a.json).resolve()
    d = path.parent
    backups = d / "json_backups"
    bac = AdminStore(json_path=path, backup_dir=backups)
    reg_store = RegistryStore(d / "notions_registry.json", backups)
    pub_store = PublicationsStore(d / "publications.json", backups)

    modules = chapter_modules()
    data, registry = bac.load(), reg_store.load()
    p = plan(data, registry, pub_store.load(), modules, verified_texts(), a.force_lists)

    print(f"Notions : {len(p['reg_new'])} à créer, {len(p['reg_upd'])} à mettre à jour")
    print(f"Listes de notions de chapitre : {len(p['lists'])}")
    for f, m, ch, ids in p["lists"]:
        print(f"  {f} × {m} × {ch} : {len(ids)} notions")
    print(f"Exercices vérifiés rangés sous leurs notions : {len(p['tagged'])}")
    empty = [eid for eid, det in p["tagged"] if not det]
    if empty:
        print(f"  ⚠ sans notion de chapitre : {', '.join(empty)}")
    if not a.apply:
        print("\nSimulation : rien n'est écrit. Relance avec --apply.")
        return 0
    if p["reg_new"] or p["reg_upd"]:
        reg_store.save(registry)
    for f, m, ch, ids in p["lists"]:
        pub_store.upsert(f, m, ch, notion_ids=ids)
    if p["tagged"]:
        bac.save(data)
    print("\nÉcrit.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
