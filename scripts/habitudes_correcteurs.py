#!/usr/bin/env python3
"""Habitudes des correcteurs du bac mauritanien, mesurées sur les corrigés
officiels et ceux des enseignants (jamais sur les corrigés rédigés par BacUp).

    python3 scripts/habitudes_correcteurs.py              # tableaux Markdown (docs/habitudes-correcteurs.md)
    python3 scripts/habitudes_correcteurs.py --json       # chiffres en JSON
    python3 scripts/habitudes_correcteurs.py --exemples T # réponses d'un type (maths ou svt) pour relire

Sources retenues :
- maths : corrigés officiels de l'IPN, série C 2001-2010 (recueil « Annales du
  Baccalauréat National, Mathématiques séries C & TMGM », IPN 2012-2013),
  transcrits dans content/corrections_c_2001_2009.py et corrections_c_2010_s*.py.
  Les compléments rédigés (signalés dans la note de l'exercice) restent dans le
  texte : ils sont courts et écrits dans le même style ; les exemples cités par la
  doc viennent de questions que le corrigé officiel traite lui-même.
- SVT : content/svt_corriges, exercices marqués officiel (ministère) ou
  non_officiel (enseignants) ; les exercices « redige » sont exclus.
"""
from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "content"))

import question_bank as qb  # noqa: E402
import svt_sujets  # noqa: E402
from methode_correcteur import question_type_matiere  # noqa: E402

_MATHS_ID = re.compile(r"^bac-c-20(0[1-9]|10)-s[nc]-math-ex\d+$")


_IPN_PC: dict[str, bool] = {}


def _pc_origines() -> dict[str, bool]:
    """eid → vrai si le corrigé de PC vient des annales de l'IPN (d'après le
    commentaire qui précède son ``_add`` dans content/pc_corriges_AAAA.py)."""
    if not _IPN_PC:
        for f in sorted((ROOT / "content").glob("pc_corriges_20*.py")):
            comment: list[str] = []
            for line in f.read_text(encoding="utf-8").splitlines():
                if line.startswith("# ═"):
                    comment = []
                elif line.startswith("#"):
                    comment.append(line)
                m = re.match(r'_add\(\s*"([^"]+)"', line)
                if m:
                    _IPN_PC[m.group(1)] = "IPN" in " ".join(comment)
    return _IPN_PC


def pc_pairs() -> list[dict]:
    """Corrigés de PC transcrits (content/pc_corriges_AAAA.py) : IPN = officiel,
    fichiers d'enseignants = non_officiel ; corrigés BacUp et compléments exclus."""
    import importlib

    out = []
    ipn = _pc_origines()
    for f in sorted((ROOT / "content").glob("pc_corriges_20*.py")):
        mod = importlib.import_module(f.stem)
        enon = getattr(mod, "ENONCES", {})
        for eid, v in mod.CORRECTIONS.items():
            if (v.get("note") or "").startswith("Corrigé BacUp") or eid not in ipn:
                continue
            src = "officiel" if ipn[eid] else "non_officiel"
            _, ps = qb.annale_pairs(v["enonce"], v["correction"])
            for key, q, a in ps:
                if "Complément BacUp" in a or not a.strip():
                    continue
                out.append({"id": eid, "key": key, "q": q, "a": a, "source": src,
                            "type": qb.question_type(q),
                            "chapitre": (enon.get(eid) or {}).get("chapitre") or ""})
    return out


def maths_pairs() -> list[dict]:
    out = []
    for e in qb.load_content_exercises():
        if e["matiere_id"] != "math" or not _MATHS_ID.match(e["id"]):
            continue
        _, ps = qb.annale_pairs(e["ennonce_complet"], e["correction"])
        for key, q, a in ps:
            out.append({"id": e["id"], "key": key, "q": q, "a": a, "source": "officiel",
                        "type": question_type_matiere(q, "math"), "chapitre": qb.chapter_of(e) or ""})
    return out


_SANS_NOTE = re.compile(r"^_Correction\b.*$", re.M)
_POINTS = re.compile(r"\(\s*(\d+(?:[.,]\s*\d+)?)\s*p(?:ts?|oints?)?\s*\)", re.I)


def points(question: str) -> float | None:
    """Barème de la question quand le sujet l'imprime une seule fois (« (0,5 pt) »)."""
    m = _POINTS.findall(question or "")
    return float(m[0].replace(" ", "").replace(",", ".")) if len(m) == 1 else None


def longueur_par_bareme(pairs: list[dict]) -> dict:
    d: dict = defaultdict(list)
    for p in pairs:
        pts = points(p["q"])
        if pts in (0.25, 0.5, 0.75, 1.0, 1.5, 2.0):
            d[(p["source"], pts)].append(_words(p["a"]))
    return {f"{src} {pts:g} pt": {"n": len(w), "mots_median": int(statistics.median(w))}
            for (src, pts), w in sorted(d.items())}


def svt_pairs() -> list[dict]:
    out = []
    for e in svt_sujets.rows():
        src = e.get("correction_source")
        if src not in ("officiel", "non_officiel") or not e["correction"].strip():
            continue
        answers = dict(qb.split_marked(e["correction"])[1])
        _, sqs = qb.split_student(e["ennonce_complet"])
        for q in sqs:
            if q.kind != "q" or not q.key or not answers.get(q.key, "").strip():
                continue
            a = _SANS_NOTE.sub("", answers[q.key]).strip()  # notes « _Correction : …_ » ajoutées par BacUp
            if not a:
                continue
            out.append({"id": e["id"], "key": q.key, "q": q.text, "a": a, "source": src,
                        "type": question_type_matiere(q.text, "svt"), "chapitre": e.get("chapitre") or ""})
    return out


# Mots et tournures relevés (sur le texte sans accents, sans LaTeX).
MARQUEURS = {
    "donc": r"\bdonc\b",
    "d'où": r"\bd.ou\b",
    "⟹ (implique)": r"\\(?:Rightarrow|Longrightarrow|implies)|⟹|⇒",
    "⟺ (équivaut)": r"\\(?:iff|Leftrightarrow|Longleftrightarrow)|⟺|⇔",
    "or": r"(?:^|[.;:] )or\b|\bor,",
    "car / puisque": r"\bcar\b|\bpuisque\b",
    "comme": r"(?:^|[.;:] )comme\b",
    "on a": r"\bon a\b",
    "d'après": r"\bd.apres\b",
    "soit / c'est-à-dire": r"\bsoit\b|c.est.a.dire",
    "alors": r"\balors\b",
    "on pose": r"\bon pose\b",
    "ainsi": r"\bainsi\b",
    "on constate / on observe": r"\bon (constate|observe|remarque)\b",
    "conclusion": r"\bconclusion\b|\ben conclusion\b",
    "« X : Y » (deux-points)": r"\S : \S",
    "flèche →": r"→|(?-i:\\rightarrow)\b",
}
_MRX = {k: re.compile(v, re.I | re.M) for k, v in MARQUEURS.items()}

# Théorèmes et justifications nommées (maths).
THEOREMES = {
    "continue et strictement monotone → bijection": r"strictement (de|crois|monoton)[^.]{0,80}bijection|bijection[^.]{0,80}strictement",
    "valeurs intermédiaires": r"valeurs intermediaires",
    "gendarmes / encadrement": r"gendarmes|encadrement",
    "récurrence": r"recurrence",
    "intégration par parties": r"on pose u|integration par parties|\bipp\b",
    "inégalité des accroissements finis": r"accroissements finis",
    "barycentre": r"barycentre",
    "similitude (rapport, angle, centre)": r"similitude",
    "point fixe / centre": r"point fixe|\bcentre\b",
    "unicité (∃!)": r"\\exists\s*!|∃\s*!|unique",
}
_TRX = {k: re.compile(v, re.I) for k, v in THEOREMES.items()}


def _plain(s: str) -> str:
    return qb.strip_accents(s)


def _words(s: str) -> int:
    s = re.sub(r"\$\$.*?\$\$|\$[^$]*\$", " X ", s, flags=re.S)
    return len(re.findall(r"\w+", s))


def _fin(a: str) -> str:
    """Forme de la dernière phrase (conclusion)."""
    last = [l for l in a.strip().splitlines() if l.strip()][-1:] or [""]
    t = _plain(re.sub(r"\*\*[^*]*\*\*", "", last[0])).strip()
    if re.match(r"^(donc|d.ou|ainsi|alors|par suite|en conclusion|conclusion)\b", t):
        return "Donc / D'où …"
    if re.search(r"s\s*=\s*\\?\{|\\left\\\{", last[0]):
        return "S = {…}"
    if "|" in last[0]:
        return "tableau"
    if re.search(r"\\Rightarrow|\\iff", last[0]):
        return "chaîne ⟹ jusqu'au résultat"
    return "autre"


def stats(pairs: list[dict]) -> dict:
    by_type: dict[str, list[dict]] = defaultdict(list)
    for p in pairs:
        by_type[p["type"]].append(p)
    words_all = sum(_words(p["a"]) for p in pairs) or 1
    marq = {k: 0 for k in MARQUEURS}
    marq_q = {k: 0 for k in MARQUEURS}  # nombre de réponses qui l'emploient
    for p in pairs:
        t = _plain(p["a"])
        for k, rx in _MRX.items():
            n = len(rx.findall(t)) if k not in ("⟹ (implique)", "⟺ (équivaut)", "flèche →") else len(rx.findall(p["a"]))
            marq[k] += n
            marq_q[k] += 1 if n else 0
    theo = {k: sum(1 for p in pairs if rx.search(_plain(p["a"]))) for k, rx in _TRX.items()}
    types = {}
    for t, ps in sorted(by_type.items(), key=lambda kv: -len(kv[1])):
        w = [_words(p["a"]) for p in ps]
        fins = Counter(_fin(p["a"]) for p in ps)
        types[t] = {
            "n": len(ps),
            "mots_median": int(statistics.median(w)) if w else 0,
            "mots_p90": int(sorted(w)[int(0.9 * (len(w) - 1))]) if w else 0,
            "lignes_median": int(statistics.median([len([l for l in p["a"].splitlines() if l.strip()]) for p in ps])),
            "fin": dict(fins.most_common(3)),
            "car_puisque": round(100 * sum(1 for p in ps if _MRX["car / puisque"].search(_plain(p["a"]))) / len(ps)),
            "tableau": round(100 * sum(1 for p in ps if re.search(r"^\|", p["a"], re.M)) / len(ps)),
        }
    return {
        "reponses": len(pairs),
        "exercices": len({p["id"] for p in pairs}),
        "sources": dict(Counter(p["source"] for p in pairs)),
        "marqueurs_pour_1000_mots": {k: round(1000 * v / words_all, 1) for k, v in marq.items()},
        "marqueurs_pct_reponses": {k: round(100 * v / len(pairs)) for k, v in marq_q.items()} if pairs else {},
        "theoremes_pct_reponses": {k: round(100 * v / len(pairs)) for k, v in theo.items()} if pairs else {},
        "types": types,
    }


def markdown(name: str, s: dict) -> str:
    out = [f"### {name} : {s['reponses']} réponses, {s['exercices']} exercices ({', '.join(f'{k} {v}' for k, v in s['sources'].items())})", ""]
    out += ["| Type | Réponses | Mots (médiane / 90 %) | Lignes (médiane) | « car »/« puisque » | Tableau | Fin la plus fréquente |",
            "|---|---|---|---|---|---|---|"]
    for t, d in s["types"].items():
        fin = ", ".join(f"{k} {round(100 * v / d['n'])} %" for k, v in d["fin"].items())
        out.append(f"| {t} | {d['n']} | {d['mots_median']} / {d['mots_p90']} | {d['lignes_median']} | {d['car_puisque']} % | {d['tableau']} % | {fin} |")
    out += ["", "| Mot de liaison | Pour 1000 mots | % des réponses |", "|---|---|---|"]
    for k, v in sorted(s["marqueurs_pour_1000_mots"].items(), key=lambda kv: -kv[1]):
        out.append(f"| {k} | {v} | {s['marqueurs_pct_reponses'][k]} % |")
    return "\n".join(out) + "\n"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--exemples", metavar="TYPE")
    ap.add_argument("--matiere", default="math", choices=["math", "svt", "pc"])
    a = ap.parse_args()
    m, s_ = maths_pairs(), svt_pairs()
    if a.exemples:
        for p in {"math": m, "svt": s_, "pc": pc_pairs()}[a.matiere]:
            if p["type"] == a.exemples:
                print(f"--- {p['id']} {p['key']} ({p['source']})\nQ: {p['q'][:300]}\nR: {p['a'][:600]}\n")
        return
    sm, ss = stats(m), stats(s_)
    ss["longueur_par_bareme"] = longueur_par_bareme(s_)
    p_ = pc_pairs()
    sp = stats(p_)
    sp["longueur_par_bareme"] = longueur_par_bareme(p_)
    if a.json:
        print(json.dumps({"maths": sm, "svt": ss, "pc": sp}, ensure_ascii=False, indent=1))
        return
    print(markdown("Maths (officiel IPN, C 2001-2010)", sm))
    print("| Justification nommée (maths) | % des réponses |\n|---|---|")
    for k, v in sorted(sm["theoremes_pct_reponses"].items(), key=lambda kv: -kv[1]):
        print(f"| {k} | {v} % |")
    print()
    print(markdown("SVT (officiel ministère + enseignants)", ss))
    print("| Barème de la question (SVT) | Réponses | Mots (médiane) |\n|---|---|---|")
    for k, v in ss["longueur_par_bareme"].items():
        print(f"| {k} | {v['n']} | {v['mots_median']} |")
    print()
    print(markdown("Physique-chimie (officiel IPN + enseignants)", sp))
    print("| Barème de la question (PC) | Réponses | Mots (médiane) |\n|---|---|---|")
    for k, v in sp["longueur_par_bareme"].items():
        print(f"| {k} | {v['n']} | {v['mots_median']} |")


if __name__ == "__main__":
    main()
