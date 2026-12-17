#!/usr/bin/env python3
"""Questions du bac, hors ligne : la réponse de /catalog/questions sans serveur.

    python3 scripts/questions_offline.py --filiere C|D --text-file FICHIER \\
        [--exclude id1,id2] [--matiere math|pc]

Imprime sur la sortie standard le JSON exact que renverrait POST
/catalog/questions, avec un index construit depuis content/ : toutes les
corrections de content/ sont traitées comme validées et publiées ;
correction_officielle est fausse pour D 2026, C 2023 session normale et tout
exercice marqué non officiel. ``--exclude`` retire ces exercices de l'index
(cas « question jamais tombée »).

Mesures (leave-one-exercise-out, fausses reconnaissances) :

    python3 scripts/questions_offline.py --eval
"""
from __future__ import annotations

import argparse
import json
import random
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import exercise_match  # noqa: E402
import question_bank as qb  # noqa: E402


def build_bank(exclude=()) -> qb.QuestionBank:
    ex = [e for e in qb.load_content_exercises() if e["id"] not in set(exclude)]
    return qb.QuestionBank(ex)


def answer(filiere: str, text: str, matiere=None, exclude=()) -> dict:
    bank = build_bank(exclude)
    return qb.match_questions(text, filiere, matiere, exclude, bank=bank)


# ─── Mesures ────────────────────────────────────────────────────────────────

def _plain(enonce: str) -> str:
    """Énoncé tel que le lirait une photo : sans les marques en gras."""
    return enonce.replace("**", "")


def _perturb(text: str, rng: random.Random, mode: str = "first") -> str | None:
    """Change UNE donnée chiffrée de l'énoncé (jamais un numéro de question ni le barème).

    mode « first » : la première donnée significative ; « random » : une donnée
    significative au hasard ; « small » : un petit entier dans une formule
    (« x^3 » → « x^4 »)."""
    spots = []
    if mode in ("first", "random"):
        for m in re.finditer(r"(?<![\w.,{])(\d+)(?:([.,])(\d+))?(?![\w}])", text):
            whole = m.group(0)
            try:
                v = float(whole.replace(",", "."))
            except ValueError:
                continue
            if v == int(v) and abs(v) <= 10:
                continue
            after = text[m.end(): m.end() + 8].lower()
            before = text[max(0, m.start() - 12): m.start()].lower()
            if re.match(r"\s*(pt|point)", after) or "exercice" in before:
                continue  # barème ou titre : pas une donnée
            if re.search(r"(^|\n)[ \t*#]*$", text[: m.start()]) or re.match(r"[.)°]\s", text[m.end(): m.end() + 2]):
                continue  # numéro de question
            spots.append((m.end() - 1, m.end(), whole[-1]))
    if mode == "small" or (mode == "first" and not spots):
        for m in re.finditer(r"(?<=[\^+\-*/(=])\s?([2-9])(?![\d.,°)])", text):
            if re.match(r"\s*(pt|point)", text[m.end(): m.end() + 8].lower()):
                continue
            spots.append((m.start(1), m.end(1), m.group(1)))
    if not spots:
        return None
    s, e, d = spots[0] if mode == "first" else rng.choice(spots)
    new = str((int(d) + rng.randint(1, 8)) % 10)
    if mode == "small" and new in ("0", "1"):
        new = str(int(d) % 9 + 2) if int(d) < 9 else "2"
    if new == d:
        return None
    return text[:s] + new + text[e:]


def evaluate() -> int:
    rng = random.Random(1)
    exos = qb.load_content_exercises()
    full = qb.QuestionBank(exos)
    by_id = {be.exo["id"]: be for be in full.exercises}
    same_fp = {}

    def dup(a: str, b: str) -> bool:
        ka = (a, b)
        if ka not in same_fp:
            ea, eb = by_id[a].exo["ennonce_complet"], by_id[b].exo["ennonce_complet"]
            same_fp[ka] = exercise_match.compare(exercise_match.fingerprint(ea), exercise_match.fingerprint(eb))["ok"]
        return same_fp[ka]

    st = Counter({k: 0 for k in (
        "exercices", "questions",
        "A_reconnues", "A_cours", "A_doublon", "A_fausses",          # exercice retiré de l'index
        "B_attendues", "B_bonnes", "B_meme_reponse_autre_cle", "B_fausses",  # exercice entier présent
        "C_essais", "C_bonnes", "C_fausses",                         # début de l'exercice jusqu'à une question
        "D_essais", "D_reconnues_malgre_donnee_changee")})            # une donnée chiffrée changée
    false_list, cours_list = [], []
    for be in full.exercises:
        e = be.exo
        f = e["filiere_id"]
        text = _plain(e["ennonce_complet"])
        nq = len(be.questions)
        st["exercices"] += 1
        st["questions"] += nq
        # A) leave-one-out : l'exercice est retiré de l'index
        out = qb.match_questions(text, f, None, [e["id"]], bank=full)
        for q in out["questions"]:
            m = q["match"]
            if not m:
                continue
            st["A_reconnues"] += 1
            other = full.items  # noqa: F841
            it = next(i for i in by_id[m["id"]].questions if i.key == m["key"])
            if it.cours:
                st["A_cours"] += 1
                cours_list.append((e["id"], q["label"], m["id"], m["key"], m["question"][:70]))
            elif dup(e["id"], m["id"]):
                st["A_doublon"] += 1
            else:
                st["A_fausses"] += 1
                false_list.append((e["id"], q["label"], m["id"], m["key"], m["question"][:70]))
        # B) exercice présent : chaque question retrouve-t-elle la sienne ?
        out = qb.match_questions(text, f, None, (), bank=full)
        keys = {it.key: it for it in be.questions}
        _, sqs = qb.split_student(text)
        for sq, q in zip(sqs, out["questions"]):
            m = q["match"]
            if not m:
                continue
            if m["id"] == e["id"] and m["key"] == sq.key:
                st["B_bonnes"] += 1
            elif m["id"] == e["id"] and qb._same_answer(m["answer"], keys[sq.key].answer if sq.key in keys else ""):
                st["B_meme_reponse_autre_cle"] += 1
            else:
                st["B_fausses"] += 1
                false_list.append(("exercice entier", e["id"], q["label"], m["id"], m["key"]))
        st["B_attendues"] += len(keys)
        # C) une seule question + le préambule (photo d'une partie)
        en = e["ennonce_complet"]
        for it in be.questions[:: max(1, len(be.questions) // 3)][:3]:
            # le début de l'exercice jusqu'à cette question (photo d'une partie)
            pos = en.find(it.question)
            if pos < 0:
                continue
            part = _plain(en[: pos + len(it.question)])
            out = qb.match_questions(part, f, None, (), bank=full)
            ms = [q["match"] for q in out["questions"] if q["match"]]
            st["C_essais"] += 1
            if any(m["id"] == e["id"] and m["key"] == it.key for m in ms):
                st["C_bonnes"] += 1
            elif any(not (m["id"] == e["id"] or dup(e["id"], m["id"])) for m in ms):
                st["C_fausses"] += 1
        # D) une donnée chiffrée changée : plus aucune question à données reconnue
        for mode in ("first", "random", "random", "small", "small"):
            pt = _perturb(text, rng, mode)
            if not pt or pt == text:
                continue
            st["D_essais"] += 1
            out = qb.match_questions(pt, f, None, (), bank=full)
            for q in out["questions"]:
                m = q["match"]
                if not m:
                    continue
                it = next(i for i in by_id[m["id"]].questions if i.key == m["key"])
                if not it.cours:
                    st["D_reconnues_malgre_donnee_changee"] += 1
                    false_list.append(("donnée changée", e["id"], q["label"], m["id"], m["key"]))
    print(json.dumps(st, indent=1, ensure_ascii=False))
    if false_list:
        print("\nFausses reconnaissances (leave-one-out) :")
        for r in false_list:
            print("  ", r)
    if cours_list:
        print("\nQuestions de cours reconnues dans un autre exercice (à relire) :")
        for r in cours_list:
            print("  ", r)
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--filiere", choices=["C", "D", "c", "d"])
    ap.add_argument("--text-file")
    ap.add_argument("--exclude", default="")
    ap.add_argument("--matiere", choices=["math", "pc"])
    ap.add_argument("--eval", action="store_true", help="mesures leave-one-exercise-out")
    args = ap.parse_args()
    if args.eval:
        return evaluate()
    if not args.filiere or not args.text_file:
        ap.error("--filiere et --text-file sont obligatoires")
    text = Path(args.text_file).read_text(encoding="utf-8")
    excl = [x.strip() for x in args.exclude.split(",") if x.strip()]
    out = answer(args.filiere.upper(), text, args.matiere, excl)
    json.dump(out, sys.stdout, ensure_ascii=False, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
