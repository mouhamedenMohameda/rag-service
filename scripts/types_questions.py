#!/usr/bin/env python3
"""Comptage des types de questions du bac (maths et physique-chimie) dans content/.

    python3 scripts/types_questions.py            # tableau : type, PC, maths, longueur des réponses
    python3 scripts/types_questions.py --json     # idem en JSON, avec 3 exemples par type
    python3 scripts/types_questions.py --chapitres  # tableau chapitre × type (Markdown)
    python3 scripts/types_questions.py --paires   # couples type × chapitre de content/methode_correcteur.py, avec leur nombre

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
                        "officielle": e["correction_officielle"], "type": qb.question_type(q),
                        "chapitre": qb.chapter_of(e) or "(sans chapitre)"})
    return out


ABBR = {
    "calculer": "calc", "montrer": "montr", "deduire": "déd", "justifier": "just", "tracer": "trac",
    "variations": "var", "resoudre": "rés", "qcm": "qcm", "proba": "proba", "definir": "déf",
    "nommer": "nom", "equation": "équ", "preciser_nature": "nat", "identifier_courbe": "courbe",
    "comparer": "comp", "discussion": "disc", "autre": "autre",
}


def chapter_table(P: list[dict]) -> str:
    """Tableau Markdown chapitre × type (nombre de couples question → réponse)."""
    cnt = Counter((p["matiere"], p["chapitre"], p["type"]) for p in P)
    tot = Counter((p["matiere"], p["chapitre"]) for p in P)
    types = [t for t in ABBR if any(k[2] == t for k in cnt)]
    head = "| Matière | Chapitre | Total | " + " | ".join(ABBR[t] for t in types) + " |"
    lines = [head, "|" + "---|" * (3 + len(types))]
    for (m, c), n in sorted(tot.items(), key=lambda x: (x[0][0] != "math", -x[1])):
        cells = [str(cnt[(m, c, t)]) if cnt[(m, c, t)] else "" for t in types]
        lines.append(f"| {'maths' if m == 'math' else 'PC'} | {c} | {n} | " + " | ".join(cells) + " |")
    return "\n".join(lines)


def pairs_table(P: list[dict]) -> str:
    """Formes du correcteur par couple type × chapitre (content/methode_correcteur.py),
    avec le nombre de couples question → réponse de la base pour chacun."""
    from content import methode_correcteur as mc

    cnt = Counter((p["type"], mc.chapter_key(p["chapitre"])) for p in P)
    lines = ["| Couple (type × chapitre) | Nombre | Forme attendue | Exemple de corrigé |", "|---|---|---|---|"]
    for (t, k), (forme, ex) in mc.PAIRES.items():
        name, _, rest = forme.partition(" : ")
        lines.append(f"| {name} (`{t}` × {k}) | {cnt[(t, k)]} | {rest} | {ex or '—'} |")
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--chapitres", action="store_true", help="tableau chapitre × type en Markdown")
    ap.add_argument("--paires", action="store_true", help="formes par couple type × chapitre (Markdown)")
    args = ap.parse_args()
    P = pairs()
    if args.chapitres:
        print(chapter_table(P))
        return 0
    if args.paires:
        print(pairs_table(P))
        return 0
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
            "chapitres": {f"{m} | {c}": dict(Counter(p["type"] for p in P if (p["matiere"], p["chapitre"]) == (m, c)))
                          for m, c in sorted({(p["matiere"], p["chapitre"]) for p in P})},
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
