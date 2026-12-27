"""Valide et publie automatiquement le contenu VÉRIFIÉ d'une série × matière.

    python scripts/validate_and_publish.py --filiere C --matiere math            # simulation
    python scripts/validate_and_publish.py --filiere C --matiere math --apply    # écriture

Décision de l'admin (12/12/2026) : pour Maths C, tout ce qui a été retranscrit
et vérifié sur les annales officielles (modules de content/) est validé et
publié sans relecture manuelle.

Ce qui est validé — uniquement le contenu « SÛR » au sens de progress_report :
  - exercice : énoncé ET correction présents dans content/ et IDENTIQUES à la
    base → validated_by_admin = True (+ trace ``validated_auto``) ;
  - cours : leçon d'une notion de content/ identique à cours.json → validé.
Ce qui est publié : chaque chapitre de la série × matière qui a au moins un
exercice validé. Liste de notions du chapitre : celle déjà fixée par l'admin,
sinon les NOTIONS du module de content/ du chapitre. Un chapitre sans liste
propre n'est pas publié (le registre de notions est trop éclaté pour les élèves).
Rien n'est jamais dé-validé ni dépublié. Sauvegardes dans json_backups/.
"""
from __future__ import annotations

import argparse
import importlib
import os
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "content"))

from admin_api import AdminStore  # noqa: E402
from seed_content_skeletons import anciens_ids  # noqa: E402
from admin_chapters import PublicationsStore, _canon_matiere, _chapters_of, chapter_key  # noqa: E402
from admin_courses import CoursesStore  # noqa: E402


def norm(s):
    return (s or "").strip()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--filiere", required=True, choices=["C", "D"])
    ap.add_argument("--matiere", required=True, choices=["math", "pc", "svt"])
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--json", default=os.environ.get("RAG_JSON_BAC", str(ROOT / "json_bac.json")))
    a = ap.parse_args()

    path = Path(a.json).resolve()
    d = path.parent
    backups = d / "json_backups"
    bac = AdminStore(json_path=path, backup_dir=backups)
    courses_store = CoursesStore(path=d / "cours.json", backup_dir=backups)
    pubs = PublicationsStore(d / "publications.json", backups)
    
    v_en, v_co, v_le, chap_notions = {}, {}, {}, {}
    for p in sorted((ROOT / "content").glob("*.py")):
        if p.stem.startswith("_"):
            continue
        m = importlib.import_module(p.stem)
        for eid, it in getattr(m, "ENONCES", {}).items():
            v_en[eid] = norm(it["enonce"])
        for eid, it in getattr(m, "CORRECTIONS", {}).items():
            if it.get("enonce"):
                v_en[eid] = norm(it["enonce"])
            if it.get("correction"):
                v_co[eid] = norm(it["correction"])
        notions = getattr(m, "NOTIONS", [])
        for n in notions:
            if n.get("lesson"):
                v_le[n["id"]] = norm(n["lesson"])
        ch = getattr(m, "CHAPITRE", None)
        if ch and notions and _canon_matiere(getattr(m, "MATIERE", "")) == a.matiere:
            ids = [n["id"] for n in notions if a.filiere in n.get("series", [a.filiere])]
            chap_notions.setdefault(ch.strip(), []).extend(i for i in ids if i not in chap_notions.get(ch.strip(), []))
        # Chapitres sans cours (physique-chimie, content/pc_chapitres.py) : notions par chapitre.
        chs = getattr(m, "CHAPITRES", None)
        if isinstance(chs, dict) and _canon_matiere(getattr(m, "MATIERE", "")) == a.matiere:
            for c, ns in chs.items():
                ids = [n["id"] for n in ns if a.filiere in n.get("series", [a.filiere])]
                chap_notions.setdefault(c.strip(), []).extend(i for i in ids if i not in chap_notions.get(c.strip(), []))

    data = bac.load()
    # Contenu vérifié chargé sous un id hérité (« chimie-2002-sn-ex2 ») : on le
    # compare au contenu de son id de module (voir seed_content_skeletons.anciens_ids).
    module_de = {old: new for new, old in anciens_ids(data, v_en).items()}
    stamp = datetime.now().isoformat(timespec="seconds")
    newly, already = [], 0
    for e in data:
        if e.get("filiere_id") != a.filiere or _canon_matiere(e.get("matiere_id") or "") != a.matiere:
            continue
        eid = e.get("id")
        eid = eid if eid in v_en else module_de.get(eid, eid)
        sure = (eid in v_en and v_en[eid] == norm(e.get("ennonce_complet"))
                and eid in v_co and v_co[eid] == norm(e.get("correction")))
        if not sure:
            continue
        if e.get("validated_by_admin"):
            already += 1
            continue
        newly.append(e)

    # Chapitres à publier : ceux qui auront au moins un exercice validé
    new_ids = {e.get("id") for e in newly}

    def valid_after(e):
        return bool(e.get("validated_by_admin")) or e.get("id") in new_ids

    scope = [e for e in data if e.get("filiere_id") == a.filiere
             and _canon_matiere(e.get("matiere_id") or "") == a.matiere]
    chapters = sorted({c for e in scope if valid_after(e) for c in _chapters_of(e)})
    current = pubs.load()
    plan, skipped_ch = [], []
    for ch in chapters:
        cur = current.get(chapter_key(a.filiere, a.matiere, ch)) or {}
        nids = cur.get("notion_ids")
        how = "liste admin gardée"
        if nids is None:
            nids = chap_notions.get(ch)
            how = "notions du module content/"
        if not nids:
            # Pas de liste de notions propre (registre trop éclaté) : on ne publie
            # pas ce chapitre ; ses exercices restent visibles via leur chapitre
            # principal s'il est publié.
            how = "PAS DE LISTE DE NOTIONS → non publié"
        n_valid = sum(1 for e in scope if valid_after(e) and ch in _chapters_of(e))
        if nids:
            plan.append((ch, cur.get("status", "draft"), nids, how, n_valid))
        else:
            skipped_ch.append((ch, n_valid))

    courses = courses_store.load()
    lessons = [nid for nid, c in courses.items()
               if not c.get("validated_by_admin") and nid in v_le and norm(c.get("content")) == v_le[nid]
               and any(nid in (p[2] or []) for p in plan)]

    print(f"Série {a.filiere} × {a.matiere}")
    print(f"Exercices sûrs à valider : {len(newly)} (déjà validés : {already})")
    print(f"Cours sûrs à valider : {len(lessons)}")
    print("Chapitres :")
    for ch, st, nids, how, n in plan:
        print(f"  {'publié ' if st == 'published' else 'PUBLIER'}  {ch:50} {n:3} exercices validés, "
              f"{len(nids or [])} notions ({how})")
    for ch, n in skipped_ch:
        print(f"  attente  {ch:50} {n:3} exercices validés, pas encore de liste de notions")
    if not a.apply:
        print("\nSimulation : rien n'est écrit. Relance avec --apply.")
        return 0

    for e in newly:
        e["validated_by_admin"] = True
        e["validated_auto"] = f"contenu vérifié (content/) — {stamp}"
    if newly:
        bac.save(data)
    for nid in lessons:
        courses[nid]["validated_by_admin"] = True
        courses[nid]["validated_auto"] = stamp
    if lessons:
        courses_store.save(courses)
    for ch, st, nids, how, n in plan:
        fields = {"status": "published"}
        if st != "published":
            fields["published_at"] = stamp
        if nids is not None:
            fields["notion_ids"] = nids
        pubs.upsert(a.filiere, a.matiere, ch, **fields)
    print(f"\nÉcrit : {len(newly)} exercices et {len(lessons)} cours validés, {len(plan)} chapitre(s) publiés.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
