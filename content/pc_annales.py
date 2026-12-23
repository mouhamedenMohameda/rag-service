"""Physique-chimie : exercices des sujets vérifiés, avec leur correction et leurs figures.

Même modèle que la SVT. L'énoncé n'est PAS retapé : il vient de
``content/pc_sujets/PC_*.md`` (transcription vérifiée contre le PDF, voir
pc_sujets.py) et est mis en forme ici (questions en gras, tableaux Markdown,
barème par question retiré). On n'écrit à la main que ce qui manque, dans un
fichier par épreuve, ``content/pc_corriges/PC_<C|D>_<année>_<sn|sc>.md`` :

    ## Exercice 4
    @fig 1 p2 668,303,858,420 | Figure 1 : montage | 1.
    @note Corrigé BacUp, non officiel. …
    @calc Eq(12 - 5, 7)
    **1.** …

- ``@fig n pP x0,y0,x1,y1 | légende | repère`` : zone du PDF du sujet (page P,
  pixels à 110 dpi), découpée par ``scripts/decouper_figures_pc.py`` dans
  app/public/static/figures/pc/<id>-figN.jpg. Le repère est le début de la ligne
  d'énoncé (texte de la transcription) AVANT laquelle la figure est placée
  (vide : à la fin). ``x0,y0,x1,y1 sauf a,b,c,d;…`` blanchit des zones.
- ``@note`` : source du corrigé et écarts. « non officiel » est obligatoire
  (la banque s'en sert). « À faire relire » signale un point à montrer à un
  professeur.
- ``@lire ancien => nouveau`` : rétablit un mot coupé au bord du scan (« [?] »)
  ou un numéro de question fautif, une fois. À dire dans la note.
- ``@calc`` : expression sympy vraie, rejouée par content_check.py (CHECKS).

BROUILLON : ``scripts/validate_and_publish.py`` ignore ce module. Le déploiement
charge donc ces corrections sans les valider ni les publier ; elles attendent
la relecture d'un professeur. Tant qu'il est là, la banque de questions ignore aussi
ces corrections : elle ne sert que l'énoncé vérifié (pc_sujets.py). Pour servir
les corrections relues, retirer BROUILLON et ajouter leurs ids à
``pc_sujets.content_ids``.

    python scripts/load_enonces.py pc_annales --apply
    python scripts/load_corrections.py pc_annales --apply
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import pc_sujets  # noqa: E402

BROUILLON = True
DOSSIER = Path(__file__).resolve().parent / "pc_corriges"
FIG = "/static/figures/pc/"

_EXO = re.compile(r"^## Exercice (\d+)\s*$", re.M)
_FIG = re.compile(r"^@fig (\w+) p(\d) (\d+),(\d+),(\d+),(\d+)(?: sauf ([\d,;]+))? \| ([^|]+?) \|(?: (.*))?$")
_TITRE = re.compile(r"^exercice\s*\d+\s*\(\s*([\d,.]+)\s*pts?\s*\)$", re.I)
_NUM = re.compile(r"^(\d+(?:\.\d+)*)(?:\.+\s*(?=\D)|\s+(?=[A-ZÀ-Ý]))")


def _tableau(ligne: str) -> str:
    # « ; ; » = case vide : on coupe sur chaque point-virgule isolé, et sur « / » isolé hors formule.
    texte = ligne.split(":", 1)[1].strip()
    rows = [[c.strip() for c in re.split(r"(?:^|(?<=\s));(?=\s|$)", r.strip())]
            for r in re.split(r"\s/\s", " " + texte + " ")]
    n = max(len(r) for r in rows)
    rows = [r + [""] * (n - len(r)) for r in rows]
    out = ["| " + " | ".join(r) + " |" for r in rows]
    out.insert(1, "|" + "---|" * n)
    return "\n".join(out)


def _formules(ligne: str) -> str:
    """« 1{,}6.10^{-19} » → « 1{,}6 \\times 10^{-19} » dans les formules."""
    return re.sub(r"\$[^$]+\$", lambda m: re.sub(r"(?<=[\d}])\s*\.\s*10\^", r" \\times 10^", m.group(0)), ligne)


def mise_en_forme(enonce: str, figures: list[dict], numero: int) -> str:
    """Transcription brute → Markdown de l'appli (mêmes mots, mêmes numéros)."""
    lignes = [l.strip() for l in enonce.splitlines() if l.strip()]
    restantes = list(figures)
    out: list[str] = []
    for i, l in enumerate(lignes):
        for f in [f for f in restantes if f["avant"] and l.startswith(f["avant"])]:
            out.append(f"![{f['legende']}]({f['url']})")
            restantes.remove(f)
        l = _formules(l)
        if l.startswith("Tableau :"):
            out.append(_tableau(l))
            continue
        titre = _TITRE.match(l) if i == 0 else None
        if titre:
            pts = titre.group(1).replace(".", ",")
            out.append(f"**Exercice {numero} ({pts} points)**")
            continue
        if re.fullmatch(r"\d+\.?", l):
            out.append(f"**{l.rstrip('.')}.**")
            continue
        l = _NUM.sub(r"**\1.** ", l)
        l = re.sub(r"^[-–]\s*(?=\S)", "- ", l)
        out.append(l)
    attendues = [f["avant"] for f in restantes if f["avant"]]
    if attendues:
        raise ValueError(f"repère de figure introuvable : {attendues}")
    out += [f"![{f['legende']}]({f['url']})" for f in restantes]
    return re.sub(r"(?m)^(- .*)\n\n(?=- )", r"\1\n", "\n\n".join(out))


def lire(path: Path) -> dict[int, dict]:
    """Un fichier de pc_corriges/ → {numéro: {figures, note, calc, lire, correction}}."""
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
                m = _FIG.match(l)
                if not m:
                    raise ValueError(f"{path.name} exercice {num} : ligne @fig illisible : {l}")
                d["figures"].append({"n": m[1], "page": int(m[2]), "zone": tuple(int(m[k]) for k in range(3, 7)),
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
            elif l.startswith("@"):
                raise ValueError(f"{path.name} exercice {num} : ligne @ inconnue : {l}")
            else:
                corps.append(l)
        d["correction"] = "\n".join(corps).strip()
        res[num] = d
    return res


ENONCES: dict[str, dict] = {}
CORRECTIONS: dict[str, dict] = {}
CHECKS: dict[str, list[str]] = {}
BRUTS: dict[str, str] = {}  # transcription après les @lire, avant mise en forme
FIGURES: list[dict] = []  # {id, pdf, page, zone, caches, fichier} pour le découpage


def _charger() -> None:
    sujets = {r["id"]: r for r in pc_sujets.rows()}
    for p in sorted(DOSSIER.glob("PC_*.md")):
        _, serie, annee, session = p.stem.split("_")
        for num, d in lire(p).items():
            eid = pc_sujets.exercise_id(serie, int(annee), session, num)
            s = sujets[eid]  # KeyError : pas d'énoncé vérifié, donc pas de correction
            for f in d["figures"]:
                nom = f"{eid}-fig{f['n']}.jpg"
                f["url"] = FIG + nom
                FIGURES.append({"id": eid, "pdf": s["sujet_pdf"], "page": f["page"], "zone": f["zone"],
                                "caches": f["caches"], "fichier": nom})
            brut = s["ennonce_complet"]
            for ancien, nouveau in d["lire"]:
                if ancien not in brut:
                    raise ValueError(f"{p.name} exercice {num} : @lire introuvable : {ancien}")
                brut = brut.replace(ancien, nouveau, 1)
            BRUTS[eid] = brut
            enonce = mise_en_forme(brut, d["figures"], num) + "\n"
            ENONCES[eid] = {"chapitre": s["chapitre"], "chapitres": s["chapitres"][1:], "enonce": enonce,
                            "note": d["note"], "replace_ocr": True}
            CORRECTIONS[eid] = {"enonce": enonce, "correction": d["correction"] + "\n", "note": d["note"]}
            if d["calc"]:
                CHECKS[eid] = d["calc"]


_charger()
