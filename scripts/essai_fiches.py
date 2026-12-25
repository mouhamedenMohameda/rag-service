#!/usr/bin/env python3
"""Essai de l'étape 2, sans IA : fiches choisies pour 10 exercices d'annales par matière.

    python3 scripts/essai_fiches.py [--n 10] [--md FICHIER]

Les exercices sont pris à intervalles réguliers dans la banque (toutes années et
chapitres). Pour chacun : fiches choisies, tokens, savoir-faire sans fiche, et
deux contrôles automatiques (budget tenu ; au moins une fiche du cours du
chapitre de l'exercice). La justesse du choix se relit à la main.
"""
from __future__ import annotations

import argparse
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import manques_cours as mc  # noqa: E402  (modules web vides si absents)
import fiches_cours as fc  # noqa: E402

sf = mc.sf


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=10)
    ap.add_argument("--md", type=Path)
    a = ap.parse_args(argv)
    bank = mc.charger_banque()
    out = ["# Essai : fiches choisies pour des exercices d'annales", ""]
    bilan = Counter()
    for m in ("math", "svt", "pc"):
        tax = sf.Taxonomy(sf.load_base(m))
        links = sf.link_questions(bank, tax)
        par_exo: dict[str, list] = {}
        for q in links:
            par_exo.setdefault(q.exo["id"], []).append(q)
        ids = sorted(i for i, qs in par_exo.items() if qs[0].exo.get("chapitre"))
        pas = max(1, len(ids) // a.n)
        choisis = ids[pas // 2::pas][: a.n]
        out += [f"## {mc.MATIERE_NOM[m]}", ""]
        for eid in choisis:
            qs = par_exo[eid]
            ch = qs[0].exo.get("chapitre") or ""
            c = fc.choisir(m, [q.question for q in qs], ch)
            dossiers = mc.COURS_DU_CHAPITRE[m].get(ch) or []
            budget_ok = c.tokens <= fc.BUDGET
            chap_ok = (not dossiers) or dossiers == ["*"] or any(f["cours"] in dossiers for f in c.fiches)
            bilan[(m, "budget")] += budget_ok
            bilan[(m, "chapitre")] += chap_ok
            bilan[(m, "n")] += 1
            fiches = " ; ".join(f"{f['cours']} n{f['ref'].split('#')[1]} « {f['titre']} » ({f['tokens']})" for f in c.fiches) or "aucune"
            sans = ", ".join(tax.skills[s].label for s in c.sans_fiche) if c.sans_fiche else ""
            out.append(f"- `{eid}` ({ch}, {len(qs)} questions) : {fiches}. Total {c.tokens} tokens."
                       + ("" if budget_ok else " BUDGET DÉPASSÉ.") + ("" if chap_ok else " AUCUNE FICHE DU CHAPITRE.")
                       + (f" Sans fiche : {sans}." if sans else ""))
        out.append("")
    out.append("## Contrôles automatiques")
    out.append("")
    for m in ("math", "svt", "pc"):
        n = bilan[(m, "n")]
        out.append(f"- {mc.MATIERE_NOM[m]} : budget tenu {bilan[(m, 'budget')]}/{n}, "
                   f"fiche du chapitre {bilan[(m, 'chapitre')]}/{n}.")
    md = "\n".join(out) + "\n"
    if a.md:
        a.md.write_text(md, encoding="utf-8")
    print(md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
