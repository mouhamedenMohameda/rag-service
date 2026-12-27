"""Remplit des exercices « cases vides » (sans énoncé) à partir d'un module de
content/ qui définit ``ENONCES = {id: {chapitre, chapitres, enonce, note}}``.

    python scripts/load_enonces.py enonces_d_2010_2014            # simulation
    python scripts/load_enonces.py enonces_d_2010_2014 --apply    # écriture

Le contrôle qualité (content_check.py) tourne d'abord ; --apply est refusé s'il
trouve une erreur (--skip-check pour passer outre, déconseillé).

Règles :
  - l'exercice doit déjà exister en base (id du squelette) ;
  - un exercice validé par l'admin n'est jamais modifié ;
  - un énoncé déjà présent n'est pas remplacé (sauf --force), sauf si l'exercice
    est encore marqué « squelette » ou que l'entrée porte ``replace_ocr: True``
    (texte OCR jamais vérifié) ; l'ancien texte est gardé dans ``ennonce_ocr`` ;
  - il est aussi remplacé s'il est EXACTEMENT une version antérieure de cet
    énoncé vérifié, listée dans ``anciens`` (retouche de forme faite dans
    content/ après un premier chargement) : une retouche de l'admin, elle, n'est
    jamais écrasée ;
  - tout reste en brouillon (validated_by_admin = False) ;
  - le chapitre doit déjà exister pour la même matière, ou faire partie du
    catalogue relu d'une matière sans cours (content/pc_chapitres.py) ;
  - sauvegarde automatique dans json_backups/ avant écriture.
"""
from __future__ import annotations

import argparse
import importlib
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "content"))

from admin_api import AdminStore  # noqa: E402
from seed_content_skeletons import anciens_ids  # noqa: E402


def catalogue_chapitres() -> dict[str, set]:
    """{matière: chapitres} des modules de content/ qui définissent MATIERE + CHAPITRES."""
    out: dict[str, set] = {}
    for p in sorted((ROOT / "content").glob("*.py")):
        if p.stem.startswith("_"):
            continue
        m = importlib.import_module(p.stem)
        if isinstance(getattr(m, "CHAPITRES", None), dict) and getattr(m, "MATIERE", None):
            out.setdefault(m.MATIERE, set()).update(m.CHAPITRES)
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("content", help="module de content/ avec ENONCES = {id: {...}}")
    ap.add_argument("--apply", action="store_true", help="écrire (sinon simulation)")
    ap.add_argument("--force", action="store_true", help="remplacer un énoncé déjà présent (exercice non validé)")
    ap.add_argument("--skip-check", action="store_true",
                    help="ne pas bloquer --apply sur les erreurs du contrôle qualité (déconseillé)")
    args = ap.parse_args()

    module = importlib.import_module(args.content)
    enonces: dict[str, dict] = module.ENONCES

    # Contrôle qualité (LaTeX/KaTeX, orthographe, questions, calculs, CHECKS) avant tout.
    from content_check import check_module  # noqa: E402
    qrep, st = check_module(module)
    print(f"Contrôle qualité : {st['textes']} textes, {st['formules']} formules, "
          f"{st['controles_math']} contrôles math — {len(qrep.errors)} erreur(s), {len(qrep.warnings)} avertissement(s)")
    for e in qrep.errors[:20]:
        print(f"  ✗ {e}")
    for w in qrep.warnings[:10]:
        print(f"  ⚠ {w}")
    if qrep.errors and args.apply and not args.skip_check:
        print("Arrêt : corrige les erreurs ci-dessus avant --apply (détail : python scripts/check_content.py).")
        return 1
    print()
    json_path = Path(os.environ.get("RAG_JSON_BAC", ROOT / "json_bac.json")).resolve()
    store = AdminStore(json_path=json_path, backup_dir=json_path.parent / "json_backups")
    data = store.load()
    by_id = {e["id"]: e for e in data}
    # Exercice déjà en base sous un id hérité (« chimie-2002-sn-ex2 ») : on écrit
    # sous cet id, au lieu de s'arrêter sur « exercice introuvable ».
    anciens = anciens_ids(data, enonces)
    known: dict[str, set] = {}
    for e in data:
        if e.get("chapitre"):
            known.setdefault(e.get("matiere_id"), set()).add(e["chapitre"])
    in_base = {m: set(v) for m, v in known.items()}
    # Chapitres du catalogue d'une matière sans cours (content/pc_chapitres.py :
    # MATIERE + CHAPITRES) : liste fermée et relue, acceptée même si aucun
    # exercice de la base ne porte encore ce chapitre.
    for m, chs in catalogue_chapitres().items():
        known.setdefault(m, set()).update(chs)

    print(f"== {args.content} — {len(enonces)} énoncé(s) — "
          f"{'ÉCRITURE' if args.apply else 'SIMULATION (ajoute --apply pour écrire)'}\n")
    changes = errors = 0
    now = time.strftime("%Y-%m-%dT%H:%M:%S")
    for eid, item in enonces.items():
        e = by_id.get(eid) or by_id.get(anciens.get(eid, ""))
        if e is None:
            print(f"  ✗ {eid} : exercice introuvable"); errors += 1; continue
        herite = eid in anciens
        if herite:
            eid = f"{eid} (en base : {anciens[eid]})"
        mat = e.get("matiere_id")
        bad = [c for c in [item["chapitre"], *item.get("chapitres", [])] if c not in known.get(mat, set())]
        if bad:
            print(f"  ✗ {eid} : chapitre inconnu {bad}"); errors += 1; continue
        nouveaux = [c for c in [item["chapitre"], *item.get("chapitres", [])] if c not in in_base.get(mat, set())]
        if e.get("validated_by_admin"):
            print(f"  · {eid} : validé par l'admin, non modifié"); continue
        cur = (e.get("ennonce_complet") or "").strip()
        if cur == item["enonce"].strip() and e.get("chapitre") == item["chapitre"]:
            print(f"  = {eid} : déjà à jour"); continue
        has_text = len(cur) >= 40
        # replace_ocr : une seule fois (tant que le texte OCR n'a pas été mis de côté),
        # pour ne jamais écraser une correction faite ensuite par l'admin.
        # Déjà chargé une fois depuis content/ (repère posé à l'écriture ; pour les
        # chargements plus anciens, la note du module recopiée dans note_admin) :
        # un texte différent est alors une retouche de l'admin, à garder.
        deja_charge = bool(e.get("enonce_source")) or (
            bool(item.get("note")) and (e.get("note_admin") or "").startswith(item["note"]))
        # Id hérité : son texte vient de l'ancienne extraction (OCR), jamais d'un
        # énoncé vérifié ; il est remplacé une fois et gardé dans ennonce_ocr.
        ocr_once = (item.get("replace_ocr") or herite) and not e.get("ennonce_ocr") and not deja_charge
        # Version antérieure de ce même énoncé vérifié, encore telle quelle en base.
        ancien = bool(cur) and cur in {a.strip() for a in item.get("anciens", [])}
        if has_text and not e.get("is_skeleton") and not (args.force or ocr_once or ancien):
            print(f"  · {eid} : énoncé déjà présent (--force pour remplacer)"); continue
        if has_text and not ancien and not e.get("ennonce_ocr"):
            e["ennonce_ocr"] = e["ennonce_complet"]
        e["ennonce_complet"] = item["enonce"].strip() + "\n"
        e["chapitre"] = item["chapitre"]
        # Convention de la base : « chapitres » contient le chapitre principal en tête.
        e["chapitres"] = list(dict.fromkeys([item["chapitre"], *item.get("chapitres", [])]))
        e["is_skeleton"] = False
        e["validated_by_admin"] = False
        e["enonce_source"] = args.content  # repère : énoncé vérifié chargé depuis content/
        if item.get("note"):
            e["note_admin"] = item["note"]
        e["updated_at"] = now
        changes += 1
        extra = f" (+ {', '.join(item['chapitres'])})" if item.get("chapitres") else ""
        print(f"  + {eid} : {item['chapitre']}{extra}" + (" ⚠ note" if item.get("note") else "")
              + (" (remplace une version antérieure)" if ancien else "")
              + (f" (nouveau chapitre dans la base : {', '.join(nouveaux)})" if nouveaux else ""))
        in_base.setdefault(mat, set()).update(nouveaux)

    if errors:
        print(f"\n{errors} erreur(s) : rien n'a été écrit.")
        return 1
    if not args.apply:
        print(f"\nSimulation : {changes} exercice(s) à remplir, rien n'a été écrit.")
        return 0
    if changes:
        store.save(data)
    print(f"\nÉcrit : {changes} énoncé(s) en brouillon. Sauvegarde dans json_backups/.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
