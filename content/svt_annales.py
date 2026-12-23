"""SVT : exercices des sujets vérifiés, avec leur correction, leurs figures et leur chapitre.

L'énoncé n'est PAS retapé : il vient de ``content/svt_sujets/SVT_*.md``
(transcription déjà vérifiée contre le PDF, voir svt_sujets.py) et est mis en
forme ici (questions en gras, tableaux Markdown, barème par question retiré).
On n'écrit donc à la main que ce qui manque, dans un fichier par épreuve,
``content/svt_exercices/SVT_<C|D>_<année>_<sn|sc>.md`` :

    ## Exercice 4
    @fig 1 p2 668,303,858,420 | Arbre généalogique… | 1-
    @note Corrigé BacUp, non officiel. …
    @calc Eq(12 - 5, 7)
    **1.** …

- ``@fig n pP x0,y0,x1,y1 | légende | repère`` : zone du PDF du sujet (page P,
  pixels à 110 dpi), découpée par ``scripts/decouper_figures_svt.py`` dans
  app/public/static/figures/svt/<id>-docN.jpg. Le repère est le début de la
  ligne d'énoncé AVANT laquelle la figure est placée (vide : à la fin).
  ``pP@bis`` : prise sur un autre scan du même sujet, moins coupé
  (SVT_<…>_sujet_bis.pdf, même dossier).
  ``x0,y0,x1,y1 sauf a,b,c,d;…`` blanchit des zones (réponse manuscrite d'un
  élève sur le scan).
- ``@note`` : source du corrigé et écarts. « non officiel » est obligatoire
  quand aucun corrigé officiel n'existe (la banque s'en sert).
- ``@lire ancien => nouveau`` : rétablit un numéro ou un mot coupé au bord du
  scan (« [?] »), une fois, sans toucher à la transcription vérifiée. À dire
  dans la note.
- ``@calc`` : expression sympy vraie, rejouée par content_check.py (CHECKS).

Un exercice qui a déjà une correction dans un autre module svt_*.py ne doit
pas être repris ici (tests/test_svt_annales.py) : voir DEJA_CORRIGES.

Chargement en brouillon (jamais validé ni publié d'office) :
    python scripts/load_enonces.py svt_annales --apply
    python scripts/load_corrections.py svt_annales --apply
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import svt_sujets  # noqa: E402

DOSSIER = Path(__file__).resolve().parent / "svt_exercices"
FIG = "/static/figures/svt/"

# Corrections antérieures dont l'id ne suit pas le numéro du sujet :
# {exercice du sujet: id sous lequel sa correction existe déjà}. L'id de droite
# est donc pris : l'exercice du sujet qui porte ce numéro (QROC D 2022 et D 2024)
# attend que ces ids soient renumérotés en base.
DEJA_CORRIGES = {
    "bac-d-2022-sn-svt-ex3": "bac-d-2022-sn-svt-ex2",
    "bac-d-2024-sn-svt-ex3": "bac-d-2024-sn-svt-ex2",
    "bac-d-2024-sn-svt-ex4": "bac-d-2024-sn-svt-ex3",
}

_EXO = re.compile(r"^## Exercice (\d+)\s*$", re.M)
_FIG = re.compile(r"^@fig (\w+) p(\d) (\d+),(\d+),(\d+),(\d+)(?: sauf ([\d,;]+))? \| ([^|]+?) \|(?: (.*))?$")
_LEGENDE = re.compile(r"^\((?:Document|Pédigrée)\b.*\)$")
_POINTS = re.compile(r"\s*\(\s*\d+(?:[.,]\d+)?\s*(?:pts?|points?)\s*\)")


def _tableau(ligne: str) -> str:
    # « ; ; » = case vide : on coupe sur chaque point-virgule isolé.
    rows = [[c.strip() for c in re.split(r"(?:^|(?<=\s));(?=\s|$)", r.strip())] for r in
            re.split(r"\s/\s", " " + ligne.split(":", 1)[1].strip() + " ")]
    titre = ""
    if len(rows) > 2 and len(rows[0]) == 1 and len(rows[1]) > 1:
        titre, rows = rows[0][0], rows[1:]
    n = max(len(r) for r in rows)
    if len(rows[0]) == n - 1 and rows[0][0]:
        rows[0].insert(1, "")
    if re.match(r"Expérience 1$", rows[0][0]):
        rows.insert(0, [""] * n)
    rows = [r + [""] * (n - len(r)) for r in rows]
    out = ["| " + " | ".join(r) + " |" for r in rows]
    out.insert(1, "|" + "---|" * n)
    return (titre + "\n\n" if titre else "") + "\n".join(out)


def mise_en_forme(enonce: str, figures: list[dict]) -> str:
    """Transcription brute → Markdown de l'appli (mêmes mots, mêmes numéros)."""
    lignes = [l.strip() for l in enonce.splitlines() if l.strip()]
    # « A- 1- Définir… » : la partie et sa première question sur deux lignes.
    lignes = [m for l in lignes for m in re.sub(r"^([A-D]\s*-)\s*(?=\d+\s*-)", r"\1\n", l).split("\n")]
    lignes = [l for l in lignes if not re.match(r"^I{1,2}\s*-\s*(Ma[iî]trise|Compétences)", l)]
    restantes = list(figures)
    out: list[str] = []
    for i, l in enumerate(lignes):
        for f in [f for f in restantes if f["avant"] and l.startswith(f["avant"])]:
            out.append(f"![{f['legende']}]({f['url']})")
            restantes.remove(f)
        if figures and _LEGENDE.match(l):
            continue  # description du transcripteur, remplacée par la figure
        if l.startswith("Tableau :"):
            out.append(_tableau(l))
            continue
        titre = i == 0 and re.match(r"^(?:\d\s*-\s*)?((?:QCM|QROC|Exercice)\b.*)$", l)
        if titre:
            out.append(f"**{titre.group(1)}**")
            continue
        l = _POINTS.sub("", l).strip()
        l = re.sub(r"^(\d+)\s*[-.)]\s*([a-h])\s*[-.)]\s*", r"**\1. \2)** ", l)
        l = re.sub(r"^(\d+)-(\d+)\s*-\s*", r"**\1.\2.** ", l)
        l = re.sub(r"^(\d+)\s*[-.)]\s*(?=\D)", r"**\1.** ", l)
        l = re.sub(r"^([a-h])\s*[-.)]\s*", r"\1) ", l)
        l = re.sub(r"^([A-D]|I{1,3})\s*-\s*(?=\S|$)", r"**\1.** ", l).strip()
        l = re.sub(r"^[-–]\s*(?=\S)", "- ", l)
        out.append(l)
    attendues = [f for f in restantes if f["avant"]]
    if attendues:
        raise ValueError(f"repère de figure introuvable : {[f['avant'] for f in attendues]}")
    out += [f"![{f['legende']}]({f['url']})" for f in restantes]
    return re.sub(r"(?m)^(- .*)\n\n(?=- )", r"\1\n", "\n\n".join(out))


def lire(path: Path) -> dict[int, dict]:
    """Un fichier de svt_exercices/ → {numéro: {figures, note, calc, correction}}."""
    texte = path.read_text(encoding="utf-8")
    tetes = list(_EXO.finditer(texte))
    res: dict[int, dict] = {}
    for i, t in enumerate(tetes):
        num = int(t.group(1))
        if num in res:
            raise ValueError(f"{path.name} : exercice {num} en double")
        bloc = texte[t.end(): tetes[i + 1].start() if i + 1 < len(tetes) else len(texte)]
        d: dict = {"figures": [], "note": "", "calc": [], "lire": [], "correction": ""}
        corps = []
        for l in bloc.splitlines():
            if l.startswith("@fig "):
                bis = "@bis " in l
                m = _FIG.match(l.replace("@bis ", " ", 1))
                if not m:
                    raise ValueError(f"{path.name} exercice {num} : ligne @fig illisible : {l}")
                d["figures"].append({"n": m[1], "page": int(m[2]), "bis": bis, "zone": tuple(int(m[k]) for k in range(3, 7)),
                                     "caches": [tuple(int(v) for v in c.split(",")) for c in (m[7] or "").split(";") if c],
                                     "legende": m[8].strip(), "avant": (m[9] or "").strip()})
            elif l.startswith("@note "):
                d["note"] = (d["note"] + " " + l[6:]).strip()
            elif l.startswith("@lire "):
                ancien, sep, nouveau = l[6:].partition(" =>")
                if not sep:
                    raise ValueError(f"{path.name} exercice {num} : ligne @lire sans « => » : {l}")
                d["lire"].append((ancien, nouveau.strip()))
            elif l.startswith("@calc "):
                d["calc"].append(l[6:].strip())
            else:
                corps.append(l)
        d["correction"] = "\n".join(corps).strip()
        res[num] = d
    return res


ENONCES: dict[str, dict] = {}
CORRECTIONS: dict[str, dict] = {}
CHECKS: dict[str, list[str]] = {}
BRUTS: dict[str, str] = {}  # transcription après les @lire, avant mise en forme
FIGURES: list[dict] = []  # {id, pdf, page, zone, fichier} pour le découpage


def _charger() -> None:
    sujets = {r["id"]: r for r in svt_sujets.rows()}
    for p in sorted(DOSSIER.glob("SVT_*.md")):
        _, serie, annee, session = p.stem.split("_")
        for num, d in lire(p).items():
            eid = svt_sujets.exercise_id(serie, int(annee), session, num)
            s = sujets[eid]  # KeyError : pas d'énoncé vérifié, donc pas de correction
            for f in d["figures"]:
                nom = f"{eid}-doc{f['n']}.jpg"
                f["url"] = FIG + nom
                pdf = s["sujet_pdf"].replace(".pdf", "_bis.pdf") if f["bis"] else s["sujet_pdf"]
                FIGURES.append({"id": eid, "pdf": pdf, "page": f["page"], "zone": f["zone"],
                                "caches": f["caches"], "fichier": nom})
            brut = s["ennonce_complet"]
            for ancien, nouveau in d["lire"]:
                if ancien not in brut:
                    raise ValueError(f"{p.name} exercice {num} : @lire introuvable : {ancien}")
                brut = brut.replace(ancien, nouveau, 1)
            BRUTS[eid] = brut
            enonce = mise_en_forme(brut, d["figures"]) + "\n"
            ENONCES[eid] = {"chapitre": s["chapitre"], "chapitres": s["chapitres"][1:], "enonce": enonce,
                            "note": d["note"], "replace_ocr": True}
            CORRECTIONS[eid] = {"enonce": enonce, "correction": d["correction"] + "\n", "note": d["note"]}
            if d["calc"]:
                CHECKS[eid] = d["calc"]


_charger()
