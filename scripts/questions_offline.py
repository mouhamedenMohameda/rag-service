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
import unicodedata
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


def ocr_noise(text: str) -> str:
    """Bruit de lecture de photo : $ supprimés, \\text{} et {,} aplatis, accents
    perdus, « 1.1. » → « 1-1 », « 2. a) » → « 2-a) », espaces autour de « = »."""
    t = text.replace("**", "")
    t = re.sub(r"\\text\{([^{}]*)\}", r"\1", t)
    t = t.replace("{,}", ",").replace("$", "")
    t = re.sub(r"(?m)^(\s*)(\d)\.(\d)\.?", r"\1\2-\3", t)
    t = re.sub(r"(?m)^(\s*)(\d)\.\s*([a-h]\))", r"\1\2-\3", t)
    t = re.sub(r"\s*=\s*", " = ", t)
    t = "".join(ch for ch in unicodedata.normalize("NFD", t) if unicodedata.category(ch) != "Mn")
    return t


_NUM_RX = re.compile(r"(?<![\w.,{^_])(\d+(?:[.,]\d+)?)(?![\w}°])")


def change_value(text: str, value: str, rng: random.Random) -> str | None:
    """Change la première occurrence de la donnée ``value`` (nombre canonique) dans ``text``."""
    for m in _NUM_RX.finditer(text):
        c = qb._num_canon(m.group(1).replace(",", "."))
        if c != value:
            continue
        before = text[max(0, m.start() - 12): m.start()].lower()
        if re.search(r"(pt|point|exercice)", text[m.end(): m.end() + 8].lower() + before):
            continue
        line_before = text[text.rfind("\n", 0, m.start()) + 1: m.start()]
        if not line_before.strip(" \t|*#") or re.match(r"[.)°]\s", text[m.end(): m.end() + 2]):
            continue  # numéro de question, pas une donnée
        s = m.group(1)
        d = s[-1]
        new = str((int(d) + rng.randint(1, 8)) % 10)
        if new == d:
            continue
        return text[: m.end(1) - 1] + new + text[m.end(1):]
    return None


def _forms(be: qb.BankExercise):
    """Pour chaque question d'un exercice : formes b (question + préambules),
    c (ligne seule), p (début de l'énoncé jusqu'à la question)."""
    en = be.exo["ennonce_complet"]
    pre, sqs = qb.split_student(en)
    by_key = {q.key: q for q in sqs}
    pre_txt = _plain(pre)
    out = {}
    raw = _plain(en)
    for it in be.questions:
        q = by_key.get(it.key)
        if q is None:
            continue
        parts = []
        segs = it.key.split(".")
        # en-tête de partie (« II. Soit f… ») et question parente (« 3. » avant « 3.4. »)
        for j in range(1, len(segs)):
            k = ".".join(segs[:j])
            p = by_key.get(k)
            if p is not None and p.text and p is not q:
                parts.append(f"{p.label} {_plain(p.text)}")
        line = f"| {q.label} | {_plain(q.text)} |" if " | " in q.text else f"{q.label} {_plain(q.text)}"
        b = "\n\n".join(x for x in [pre_txt] + parts + [line] if x.strip())
        pos = raw.find(_plain(q.text)[:80])
        p_txt = raw[: pos + len(_plain(q.text))] if pos >= 0 else None
        out[it.key] = {"b": b, "c": line, "p": p_txt, "item": it}
    return out


def evaluate(sample: int = 0, years: tuple[int, int] = (0, 9999)) -> int:
    rng = random.Random(1)
    exos = qb.load_content_exercises()
    full = qb.QuestionBank(exos)
    by_id = {be.exo["id"]: be for be in full.exercises}
    exo_list = [be for be in full.exercises]
    exo_list = [be for be in exo_list if years[0] <= be.exo["annee"] <= years[1]]
    if sample:
        exo_list = exo_list[::sample]

    def dups(be):
        y = be.exo["annee"]
        return {o.exo["id"] for o in full.exercises if o is not be and full.same_group(o.exo, be.exo)}

    def good(m, be, it, dset):
        if not m:
            return False
        if m["id"] == be.exo["id"]:
            return m["key"] == it.key
        return m["id"] in dset and qb._same_answer(m["answer"], it.answer)

    st = {f: Counter() for f in ("a", "b", "c", "d", "p", "e", "ep", "Hb", "Hc", "Hd")}
    fails = {f: [] for f in st}

    def run(text, be, excl=()):
        return qb.match_questions(text, be.exo["filiere_id"], None, excl, bank=full)

    def target(out, it, form_text):
        """La sortie pour la question cible : la dernière question numérotée."""
        qs = [q for q in out["questions"] if q["label"] or len(out["questions"]) == 1]
        return qs[-1]["match"] if qs else None

    for be in exo_list:
        dset = dups(be)
        excl = [be.exo["id"]] + sorted(dset)
        forms = _forms(be)
        # a) exercice entier
        out = run(_plain(be.exo["ennonce_complet"]), be)
        got = {q["match"]["key"]: q["match"] for q in out["questions"] if q["match"] and q["match"]["id"] == be.exo["id"]}
        for it in be.questions:
            m = got.get(it.key)
            st["a"]["n"] += 1
            if m:
                st["a"]["bonne"] += 1
        for q in out["questions"]:
            m = q["match"]
            if m and not (m["id"] == be.exo["id"] and m["key"] in {i.key for i in be.questions}) and m["id"] not in dset:
                st["a"]["fausse"] += 1
                fails["a"].append((be.exo["id"], q["label"], m["id"], m["key"]))
        for key, fm in forms.items():
            it = fm["item"]
            for f, txt in (("b", fm["b"]), ("c", fm["c"]), ("d", ocr_noise(fm["b"])), ("p", fm["p"])):
                if not txt:
                    continue
                out = run(txt, be)
                ms = [q["match"] for q in out["questions"] if q["match"]]
                m = ms[-1] if ms else None
                st[f]["n"] += 1
                if f == "c" and it.q_sig:
                    st[f]["n_donnees"] += 1
                if any(good(x, be, it, dset) for x in ms[-1:]):
                    st[f]["bonne"] += 1
                    if f == "c" and it.q_sig:
                        st[f]["bonne_donnees"] += 1
                    st[f][f"bonne_{it.qtype}"] += 1
                elif m is None:
                    fails[f].append(("rien", be.exo["id"], key, it.qtype))
                for x in ms:
                    if x["id"] != be.exo["id"] and not (x["id"] in dset and qb._same_answer(x["answer"], it.answer)):
                        if x["id"] in dset:
                            continue
                        st[f]["fausse"] += 1
                        fails[f].append(("FAUSSE", be.exo["id"], key, x["id"], x["key"]))
                    elif x["id"] == be.exo["id"]:
                        it2 = next((i for i in be.questions if i.key == x["key"]), None)
                        if f in ("b", "c", "d") and x is ms[-1] and x["key"] != key:
                            st[f]["fausse"] += 1
                            fails[f].append(("DECALEE", be.exo["id"], key, x["key"]))
                st[f][f"n_{it.qtype}"] += 1
                # leave-one-out (exercice et ses doublons retirés)
                if f in ("b", "c", "d"):
                    out = run(txt, be, excl)
                    st["H" + f]["n"] += 1
                    hm = [q["match"] for q in out["questions"] if q["match"]]
                    if hm:
                        st["H" + f]["fausse"] += 1
                        fails["H" + f].append((be.exo["id"], key, hm[-1]["id"], hm[-1]["key"]))
            # e) donnée changée (présente dans la réponse de référence)
            vals = sorted(it.a_sig & qb.numbers(fm["b"]) - it.q_sig)
            if vals:
                txt = change_value(fm["b"], vals[0], rng)
                if txt and txt != fm["b"]:
                    out = run(txt, be)
                    st["e"]["n"] += 1
                    ms = [q["match"] for q in out["questions"] if q["match"]]
                    if ms and ms[-1]["id"] in {be.exo["id"]} | dset and ms[-1]["key"] == key:
                        st["e"]["fausse"] += 1
                        fails["e"].append((be.exo["id"], key, vals[0]))
            vals = sorted(it.a_sig & qb.numbers(fm["p"] or "") - it.q_sig)
            if vals and fm["p"]:
                txt = change_value(fm["p"], vals[0], rng)
                if txt and txt != fm["p"]:
                    out = run(txt, be)
                    st["ep"]["n"] += 1
                    ms = [q["match"] for q in out["questions"] if q["match"]]
                    if any(x["id"] == be.exo["id"] and x["key"] == key for x in ms):
                        st["ep"]["fausse"] += 1
                        fails["ep"].append((be.exo["id"], key, vals[0]))
                    # questions du début non concernées par la donnée : encore reconnues ?
                    other = [i for i in be.questions if i.order < it.order and vals[0] not in (i.a_sig | i.q_sig)]
                    st["ep"]["autres_n"] += len(other)
                    st["ep"]["autres_reconnues"] += sum(
                        1 for i in other if any(x["id"] == be.exo["id"] and x["key"] == i.key for x in ms))
    print("forme   questions  bonne      fausse")
    names = {"a": "a exercice entier", "b": "b question + préambules", "c": "c ligne seule",
             "d": "d OCR bruité (b)", "p": "p début jusqu'à la question", "e": "e donnée changée (b)",
             "ep": "ep donnée changée (p)", "Hb": "Hb leave-one-out (b)", "Hc": "Hc leave-one-out (c)",
             "Hd": "Hd leave-one-out (d)"}
    for f, c in st.items():
        n = c["n"] or 1
        print(f"{names[f]:30} {c['n']:5}  {c['bonne']:5} ({100 * c['bonne'] / n:4.1f} %)  {c['fausse']:4} ({100 * c['fausse'] / n:.1f} %)")
    c = st["c"]
    if c["n_donnees"]:
        print(f"c, lignes avec une donnée chiffrée : {c['bonne_donnees']}/{c['n_donnees']} "
              f"({100 * c['bonne_donnees'] / c['n_donnees']:.1f} %)")
    c = st["ep"]
    if c["autres_n"]:
        print(f"ep : questions du début indépendantes de la donnée encore reconnues : "
              f"{c['autres_reconnues']}/{c['autres_n']} ({100 * c['autres_reconnues'] / c['autres_n']:.1f} %)")
    print("\nPar type (forme b) :")
    for k in sorted(k for k in st["b"] if k.startswith("n_")):
        t = k[2:]
        print(f"  {t:18} {st['b']['bonne_' + t]:4}/{st['b'][k]:4}   c : {st['c']['bonne_' + t]:4}   d : {st['d']['bonne_' + t]:4}")
    for f in st:
        bad = [x for x in fails[f] if x[0] in ("FAUSSE", "DECALEE") or f in ("e", "ep", "Hb", "Hc", "Hd", "a")]
        if bad:
            print(f"\nFausses reconnaissances {f} :")
            for r in bad[:40]:
                print("  ", r)
    if "--verbose" in sys.argv:
        for f in ("b", "c", "d"):
            print(f"\nNon reconnues {f} (extrait) :")
            for r in [x for x in fails[f] if x[0] == "rien"][:60]:
                print("  ", r)
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--filiere", choices=["C", "D", "c", "d"])
    ap.add_argument("--text-file")
    ap.add_argument("--exclude", default="")
    ap.add_argument("--matiere", choices=["math", "pc"])
    ap.add_argument("--eval", action="store_true", help="mesures par forme (voir evaluate)")
    ap.add_argument("--sample", type=int, default=0, help="--eval sur un exercice sur N")
    ap.add_argument("--verbose", action="store_true")
    ap.add_argument("--annees", default="", help="--eval sur ces années, ex. 2022-2026")
    args = ap.parse_args()
    if args.eval:
        yrs = tuple(int(x) for x in args.annees.split("-")) if args.annees else (0, 9999)
        return evaluate(args.sample, yrs if len(yrs) == 2 else (yrs[0], yrs[0]))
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
