#!/usr/bin/env python3
"""Comptage des types de questions du bac (maths et physique-chimie) dans content/.

    python3 scripts/types_questions.py            # tableau : type, PC, maths, longueur des réponses
    python3 scripts/types_questions.py --json     # idem en JSON, avec 3 exemples par type

Découpage question → réponse et classement : question_bank.py (annale_pairs,
question_type ; les types sont ceux de docs/types-de-questions-bac.md). Toutes
les corrections de content/ sont prises, SVT exclue.
"""
from __future__ import annotations

import argparse
import json
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import question_bank as qb  # noqa: E402


def pairs() -> list[dict]:
    out = []
    for e in qb.load_content_exercises():
        if e["matiere_id"] not in ("math", "pc"):
            continue
        _, ps = qb.annale_pairs(e["ennonce_complet"], e["correction"])
        for key, q, a in ps:
            out.append({"id": e["id"], "matiere": e["matiere_id"], "key": key, "q": q, "a": a,
                        "officielle": e["correction_officielle"], "type": qb.question_type(q)})
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    P = pairs()
    cnt: Counter = Counter()
    lens: dict[str, list[int]] = defaultdict(list)
    ex: dict[str, list[dict]] = defaultdict(list)
    for p in P:
        cnt[(p["type"], p["matiere"])] += 1
        lens[p["type"]].append(len(p["a"]))
        if len(ex[p["type"]]) < 3:
            ex[p["type"]].append({"id": p["id"], "key": p["key"], "q": p["q"][:200], "a": p["a"][:300]})
    types = sorted({t for t, _ in cnt}, key=lambda t: -(cnt[(t, "pc")] + cnt[(t, "math")]))
    if args.json:
        json.dump({
            "exercices": len({p["id"] for p in P}), "couples": len(P),
            "types": {t: {"pc": cnt[(t, "pc")], "math": cnt[(t, "math")],
                          "mediane_reponse": statistics.median(lens[t]), "exemples": ex[t]} for t in types},
        }, sys.stdout, ensure_ascii=False, indent=1)
        print()
        return 0
    print(f"{len({p['id'] for p in P})} exercices, {len(P)} couples question → réponse\n")
    print(f"{'type':18} {'PC':>5} {'maths':>6}  médiane réponse")
    for t in types:
        print(f"{t:18} {cnt[(t, 'pc')]:5} {cnt[(t, 'math')]:6}  {statistics.median(lens[t]):.0f} car.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
