"""Classe les exercices SANS chapitre, par vote de leurs voisins les plus proches.

    python scripts/suggest_chapters.py                 # simulation (rapport)
    python scripts/suggest_chapters.py --apply         # écriture

Méthode (sans IA, gratuite) : similarité TF-IDF (scan_match) avec les exercices
de la même matière qui ont déjà un chapitre ; vote pondéré des 8 plus proches.
Un chapitre n'est attribué que si le vote est net (part >= --min-share, 0,7 par
défaut : ~90 % de bons chapitres en test leave-one-out, et
similarité du meilleur voisin >= --min-sim).

Règles :
  - un exercice validé par l'admin n'est jamais modifié ;
  - l'exercice reste en brouillon (non validé) : il n'apparaît donc pas aux
    élèves, mais il apparaît dans l'atelier du chapitre, où l'admin vérifie ;
  - ``chapitre_auto = {score, part}`` garde la trace du classement automatique ;
  - sauvegarde automatique dans json_backups/ avant écriture.
"""
from __future__ import annotations

import argparse
import os
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import scan_match  # noqa: E402
from admin_api import AdminStore  # noqa: E402

PC = {"pc", "physique", "chimie"}


def canon(m: str) -> str:
    return "pc" if m in PC else m


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--min-share", type=float, default=0.7)
    ap.add_argument("--min-sim", type=float, default=0.15)
    ap.add_argument("--json", default=os.environ.get("RAG_JSON_BAC", str(ROOT / "json_bac.json")))
    a = ap.parse_args()

    path = Path(a.json).resolve()
    store = AdminStore(json_path=path, backup_dir=path.parent / "json_backups")
    data = store.load()

    labelled = [e for e in data if (e.get("chapitre") or "").strip() and not e.get("is_skeleton")]
    index = scan_match.ExerciseIndex(labelled)
    todo = [e for e in data if not (e.get("chapitre") or "").strip()
            and not e.get("is_skeleton") and len((e.get("ennonce_complet") or "").strip()) >= 40]

    done, skipped = [], Counter()
    for e in todo:
        if e.get("validated_by_admin"):
            skipped["validé (non touché)"] += 1
            continue
        m = canon(e.get("matiere_id") or "")
        q = scan_match.tokens(e.get("ennonce_complet") or "")
        if not q:
            skipped["énoncé illisible"] += 1
            continue
        qv = index._weigh(Counter(q))
        neigh = []
        for x, v in zip(index.items, index.vecs):
            if canon(x.get("matiere_id") or "") != m:
                continue
            s = sum(w * v.get(f, 0.0) for f, w in qv.items())
            if s > 0:
                neigh.append((s, x))
        neigh.sort(key=lambda t: -t[0])
        neigh = neigh[:8]
        votes: dict[str, float] = defaultdict(float)
        for s, x in neigh:
            votes[x["chapitre"].strip()] += s
        total = sum(votes.values())
        if not neigh or not total:
            skipped["aucun voisin"] += 1
            continue
        ch, v = max(votes.items(), key=lambda t: t[1])
        share = v / total
        if share < a.min_share or neigh[0][0] < a.min_sim:
            skipped["vote pas assez net"] += 1
            continue
        done.append((e, ch, round(neigh[0][0], 3), round(share, 2)))

    by = Counter((canon(e.get("matiere_id") or ""), e.get("filiere_id"), ch) for e, ch, _, _ in done)
    print(f"Exercices sans chapitre (avec énoncé) : {len(todo)}")
    print(f"Classés : {len(done)}")
    for (m, f, ch), n in sorted(by.items()):
        print(f"  {m:4} {f}  {ch:55} {n}")
    for k, n in skipped.items():
        print(f"Non classés — {k} : {n}")

    if not a.apply:
        print("\nSimulation : rien n'est écrit. Relance avec --apply.")
        return 0
    for e, ch, s, share in done:
        e["chapitre"] = ch
        e["chapitre_auto"] = {"score": s, "part": share}
    store.save(data)
    print(f"\nÉcrit : {len(done)} exercices classés (brouillon, à vérifier dans l'atelier).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
