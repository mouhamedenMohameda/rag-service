#!/usr/bin/env python3
"""
Vérifie les corrigés réécrits (essais/redaction_copie.py) contre les corrigés
actuels (content/) :

  1. structure LaTeX et rendu KaTeX de chaque formule (comme content_check) ;
  2. même numérotation des questions, dans le même ordre ;
  3. chaque résultat de l'ancien corrigé se retrouve dans la question
     correspondante du nouveau (dernière formule de chaque question,
     formules encadrées, réponses de QCM en gras) ;
  4. longueur par question, avant et après.

Usage : KATEX_JS=/chemin/katex.js python essais/verifier_essai.py [id …]
Code de sortie 1 si une vérification échoue.
"""
from __future__ import annotations

import importlib
import re
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "content"))
sys.path.insert(0, str(ROOT / "essais"))

import content_check as cc  # noqa: E402
from redaction_copie import REDACTION  # noqa: E402

LABEL = re.compile(r"^\*\*([IVX]+\.\s*)?(\d{1,2}\s*[.°)]*\s*)?([a-h]\s*\))?[^*]{0,22}\*\*", re.M)


def anciens() -> dict[str, str]:
    out: dict[str, str] = {}
    for f in sorted((ROOT / "content").glob("*.py")):
        try:
            mod = importlib.import_module(f.stem)
        except Exception as e:  # noqa: BLE001
            print(f"  (import impossible : {f.name} : {e})")
            continue
        # Corrigé d'origine : ``anciens[0]`` quand content/_copie.py a déjà
        # mis la version rédigée à la place (EN_ATTENTE : exercices mis de côté).
        for d in ("CORRECTIONS", "EN_ATTENTE"):
            for eid, v in (getattr(mod, d, None) or {}).items():
                if isinstance(v, dict) and v.get("anciens"):
                    out[eid] = v["anciens"][0]
                elif isinstance(v, dict) and isinstance(v.get("correction"), str):
                    out[eid] = v["correction"]
    return out


def numero(m: re.Match) -> str | None:
    parts = [g for g in m.groups() if g]
    if not parts:
        return None
    return re.sub(r"\s+", "", "".join(parts))


def questions(text: str) -> list[tuple[str, str]]:
    """Découpe un corrigé en (numéro, texte) ; le préambule a le numéro ''."""
    marks = [(m.start(), numero(m)) for m in LABEL.finditer(text)]
    marks = [(s, n) for s, n in marks if n]
    out = [("", text[: marks[0][0]] if marks else text)]
    for i, (s, n) in enumerate(marks):
        e = marks[i + 1][0] if i + 1 < len(marks) else len(text)
        out.append((n, text[s:e]))
    return out


def norm(tex: str) -> str:
    t = re.sub(r"\\[,;:! ]|\\q?quad|~", "", tex)
    t = re.sub(r"\\(left|right|big|Big|displaystyle|limits)\b", "", t)
    t = t.replace("\\dfrac", "\\frac").replace("\\tfrac", "\\frac")
    t = re.sub(r"\\boxed\{(.*)\}", r"\1", t)
    return re.sub(r"\s+", "", t)


def resultats(seg: str) -> list[str]:
    forms = [norm(s) for s, _ in cc.split_math(seg)[0]]
    forms = [f for f in forms if f]
    res = set()
    if forms:
        # Le résultat est le dernier membre de la dernière formule :
        # « …=0{,}91 » → « 0{,}91 » ; une valeur approchée reste comparée seule.
        last = re.split(r"\\approx", forms[-1].rstrip(".,"))[0]
        if "\\begin" in last:
            res.add(last)
        else:
            res.add(re.split(r"=|\\iff|\\Leftrightarrow", last)[-1])
    res |= {norm(b) for b in re.findall(r"\\boxed\{([^{}]*(?:\{[^{}]*\}[^{}]*)*)\}", seg)}
    res |= {m.strip() for m in re.findall(r"\*\*(Réponse [A-D])\.?\*\*", seg)}
    return sorted(r for r in res if r)


def main() -> int:
    old = anciens()
    echecs = 0
    items: list[tuple[str, str, bool]] = []
    ratios: list[float] = []
    choix = set(sys.argv[1:])
    for eid, new in REDACTION.items():
        if choix and eid not in choix:
            continue
        print(f"\n== {eid}")
        if eid not in old:
            print("  ÉCHEC : corrigé actuel introuvable dans content/")
            echecs += 1
            continue
        rep = cc.Report() if hasattr(cc, "Report") else None
        if rep is not None:
            cc.check_latex_structure(eid, new, rep)
            for e in getattr(rep, "errors", []):
                print(f"  ÉCHEC structure : {e}")
                echecs += 1
        for src, disp in cc.split_math(new)[0]:
            items.append((eid, src, disp))

        qo, qn = questions(old[eid]), questions(new)
        no, nn = [n for n, _ in qo[1:]], [n for n, _ in qn[1:]]
        if no != nn:
            print(f"  ÉCHEC numérotation : avant {no} / après {nn}")
            echecs += 1
            continue
        manque = []
        for (n, so), (_, sn) in zip(qo, qn):
            plat = norm(sn) + " " + sn
            for r in resultats(so):
                if r not in plat:
                    manque.append((n or "préambule", r))
            if n and len(so) > 0:
                ratios.append(len(sn) / len(so))
        for n, r in manque:
            print(f"  À RELIRE {n} : résultat « {r[:70]} » pas retrouvé tel quel")
        print(f"  {len(nn)} questions, {len(old[eid])} → {len(new)} caractères")

    fails, warn = cc.katex_render_all(items)
    if warn:
        print(f"\nATTENTION : {warn}")
        echecs += 1
    for w, s, msg in fails:
        print(f"  ÉCHEC KaTeX {w} : ${s[:60]}$ : {msg}")
        echecs += 1
    print(f"\n{len(items)} formules rendues par KaTeX, {len(fails)} échec(s).")
    if ratios:
        print(f"Longueur par question : ×{statistics.median(ratios):.1f} en médiane "
              f"(de ×{min(ratios):.1f} à ×{max(ratios):.1f}).")
    print("OK" if not echecs else f"{echecs} échec(s)")
    return 1 if echecs else 0


if __name__ == "__main__":
    sys.exit(main())
