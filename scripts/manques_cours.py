#!/usr/bin/env python3
"""Notions des annales absentes ou trop peu traitées dans les cours BacUp, sans IA.

    python3 scripts/manques_cours.py --cours DOSSIER_SOURCES [--out DOSSIER] [--json]

DOSSIER_SOURCES : les sources LaTeX des 30 cours BacUp de la section « Cours »
(un dossier par cours : suites/, pc-newton/, svt-genetique/…, chacun avec ses
fichiers .tex). Ce sont les sources des PDF servis par le site
(public/static/cours/*-bacup.pdf).

Pont questions → notions : les savoir-faire de ``savoir_faire/<matiere>.json``,
rattachés à chaque question d'annale par ``savoir_faire.link_questions``,
exactement comme l'admin (motifs, questions relues, héritage). Les corrections
faites dans l'admin (savoir_faire_edits.json, sur le serveur) ne sont pas lues :
le relevé part de la taxonomie du dépôt.

Couverture d'un savoir-faire dans le cours de son chapitre : on cherche ses
motifs (les mêmes expressions qui reconnaissent les questions) dans le texte du
cours, découpé en zones :

  - zones d'enseignement : titre de notion, texte du cours, « À retenir »,
    « Méthode » ;
  - zones d'exemple : « Au bac » (énoncé), « Correction », « Attention »
    (piège), introduction et fin du cours.

Statut (critère affiché dans le rapport) :
  - couverte : une notion du cours porte son nom (motif dans un titre de
    notion), ou au moins deux blocs d'enseignement en parlent, ou un seul bloc
    pour un savoir-faire demandé par moins de SEUIL_FREQUENT questions. Les blocs
    se comptent dans une même notion du cours : des mentions éparpillées dans
    plusieurs notions ne suffisent pas ;
  - dans un autre cours : pas couverte dans son chapitre, mais couverte (même
    critère) dans un autre cours BacUp de la matière ;
  - absente : aucun motif nulle part dans le cours du chapitre ;
  - trop peu traitée : sinon (le motif n'apparaît que dans des exemples, ou
    dans un seul bloc d'enseignement pour au moins SEUIL_FREQUENT questions).

Un chapitre de la taxonomie sans cours BacUp donne une seule ligne « cours
absent » avec son nombre de questions, sans détail par savoir-faire.
Les questions qu'aucun savoir-faire ne reconnaît sont listées à part : leur
notion n'a pas pu être identifiée, ce n'est pas forcément un manque.

Aucun appel réseau ni IA.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import types
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "content"))


def _stub_web_modules() -> None:
    """savoir_faire importe fastapi et pydantic pour ses routes ; ce script n'en
    a pas besoin. Sans ces paquets, on pose des modules vides."""
    try:
        import fastapi  # noqa: F401
        import pydantic  # noqa: F401
        return
    except ImportError:
        pass

    def _f(*a, **k):
        return None

    class _Base:
        def __init__(self, *a, **k):
            pass

    fa = types.ModuleType("fastapi")
    for n in ("APIRouter", "HTTPException"):
        setattr(fa, n, type(n, (Exception if n == "HTTPException" else object,), {"__init__": lambda s, *a, **k: None}))
    for n in ("Depends", "Header", "Query"):
        setattr(fa, n, _f)
    pd = types.ModuleType("pydantic")
    pd.BaseModel = _Base
    pd.Field = _f
    sys.modules.setdefault("fastapi", fa)
    sys.modules.setdefault("pydantic", pd)


_stub_web_modules()

import question_bank as qb  # noqa: E402
import savoir_faire as sf  # noqa: E402

VERDICTS = ROOT / "savoir_faire" / "couverture_cours.json"
SEUIL_FREQUENT = 15  # questions : au-delà, une seule mention dans le cours est « trop peu »

# Chapitre de la taxonomie → dossiers de cours BacUp qui le traitent.
# « etude » (étude de fonctions) sert aux deux chapitres de fonctions.
COURS_DU_CHAPITRE: dict[str, dict[str, list[str]]] = {
    "math": {
        "Nombres complexes": ["complexes"],
        "Suites numériques": ["suites"],
        "Fonctions numériques (Limites et Continuité)": ["limites", "etude"],
        "Fonctions Logarithmes et Exponentielles": ["logexp", "etude"],
        "Intégration et Primitives": ["integration"],
        "Équations différentielles": ["equadiff"],
        "Arithmétique": ["arithmetique"],
        "Similitudes planes directes": ["similitudes"],
        "Coniques": ["coniques"],
        "Probabilités": ["probabilites"],
        "Statistiques double": ["stats"],
        "Géométrie (hors chapitre)": ["espace", "similitudes", "complexes"],
    },
    "pc": {
        "Cinématique et lois de Newton": ["pc-newton"],
        "Mouvements dans des champs uniformes": ["pc-champs"],
        "Gravitation et Satellites": ["pc-gravitation"],
        "Radioactivité et réactions nucléaires": ["pc-nucleaire"],
        "Induction et auto-induction électromagnétique": ["pc-induction"],
        "Champ magnétique": ["pc-induction"],
        "Circuits RLC (Régime transitoire et sinusoïdal)": ["pc-rlc"],
        "Oscillations mécaniques": ["pc-oscillations"],
        "Ondes mécaniques": ["pc-ondes"],
        "Ondes et Lumière": ["pc-lumiere"],
        "Effet photoélectrique (Dualité onde-corpuscule)": ["pc-lumiere"],
        "Cinétique chimique": ["pc-cinetique"],
        "Équilibres chimiques et pH des solutions aqueuses": ["pc-acides-bases"],
        "Chimie Organique": ["pc-organique"],
    },
    "svt": {
        "Génétique classique et humaine": ["svt-genetique"],
        "Reproduction humaine et endocrinologie": ["svt-reproduction"],
        "Neurophysiologie": ["svt-neurophysiologie"],
        "Immunologie": ["svt-immunologie"],
        "Régulation du milieu intérieur": ["svt-regulation"],
        "Géologie": [],
        # Méthodes d'analyse de documents : transversales, cherchées dans tous les cours SVT.
        "Méthodes (tous chapitres)": ["*"],
    },
}
PREFIXE = {"math": "", "pc": "pc-", "svt": "svt-"}
MATIERE_NOM = {"math": "Maths", "pc": "Physique-chimie", "svt": "SVT"}

ENSEIGNEMENT = {"titre", "texte", "asavoir", "methode"}
ZONES_NOM = {"titre": "titre de notion", "texte": "texte du cours", "asavoir": "À retenir",
             "methode": "Méthode", "aubac": "Au bac", "correction": "Correction",
             "piege": "Attention", "exocours": "exercice de cours", "intro": "introduction", "fin": "fin du cours", "exemple": "exemple"}


# ─── Cours LaTeX → blocs (zone, notion, texte normalisé) ─────────────────────

@dataclass
class Bloc:
    cours: str
    notion: str
    zone: str
    texte: str


_ENV = {"asavoir", "methode", "aubac", "correction", "piege", "exocours"}
_BEGIN = re.compile(r"\\begin\{(\w+)\}")
_END = re.compile(r"\\end\{(\w+)\}")
_NOTION = re.compile(r"\\notion\{[^}]*\}\{((?:[^{}]|\{[^{}]*\})*)\}")
_DROP = [
    re.compile(r"(?<!\\)%.*"),
    re.compile(r"\\(label|ref|badge|badgeo|includegraphics|input|vspace|hspace)(\[[^\]]*\])?\{[^}]*\}"),
    re.compile(r"\\begin\{(tikzpicture|axis|scope)\}.*?\\end\{\1\}", re.S),
]


def _detex(t: str) -> str:
    for rx in _DROP:
        t = rx.sub(" ", t)
    t = re.sub(r"\\(begin|end)\{\w+\}(\[[^\]]*\])?(\{[^}]*\})?", " ", t)
    t = re.sub(r"\\(textbf|emph|textit|underline|og|fg)\b", " ", t)
    return sf.normalize(t)


def lire_cours(dossier: Path) -> list[Bloc]:
    """Blocs d'un cours, dans l'ordre : intro, parties, fin."""
    nom = dossier.name
    fichiers = sorted(dossier.glob("*.tex"), key=lambda p: (p.stem != "intro", p.stem == "fin", p.stem))
    blocs: list[Bloc] = []
    for f in fichiers:
        if f.stem == "cours":
            continue  # couverture et \input
        zone_fichier = "intro" if f.stem == "intro" else "fin" if f.stem == "fin" else "texte"
        src = f.read_text(encoding="utf-8")
        for rx in _DROP[2:]:
            src = rx.sub(" ", src)
        notion = ""
        pile: list[str] = []
        buf: list[str] = []

        def vider(zone: str) -> None:
            if buf:
                txt = _detex("\n".join(buf))
                if txt:
                    blocs.append(Bloc(nom, notion, zone, txt))
                buf.clear()

        for ligne in src.splitlines():
            m = _NOTION.search(ligne)
            if m:
                vider(pile[-1] if pile else zone_fichier)
                notion = sf.normalize(re.sub(r"\\\w+", " ", m.group(1)))
                blocs.append(Bloc(nom, notion, "titre", notion))
                continue
            for b in _BEGIN.finditer(ligne):
                if b.group(1) in _ENV:
                    vider(pile[-1] if pile else zone_fichier)
                    pile.append(b.group(1))
            if re.search(r"\\exemple\{", ligne):
                vider(pile[-1] if pile else zone_fichier)
                buf.append(ligne)
                vider("exemple")
                continue
            buf.append(ligne)
            for e in _END.finditer(ligne):
                if e.group(1) in _ENV and pile and pile[-1] == e.group(1):
                    vider(pile.pop())
            if not ligne.strip():
                vider(pile[-1] if pile else zone_fichier)
        vider(pile[-1] if pile else zone_fichier)
    return blocs


# ─── Relevé ──────────────────────────────────────────────────────────────────

@dataclass
class Ligne:
    skill: sf.Skill
    questions: list = field(default_factory=list)  # QuestionLink
    directes: int = 0
    statut: str = ""
    zones: Counter = field(default_factory=Counter)
    blocs_ens: int = 0
    ailleurs: list = field(default_factory=list)
    notions_cours: list = field(default_factory=list)
    verdict: dict = field(default_factory=dict)  # relu à la main (couverture_cours.json)
    auto: str = ""  # statut calculé par les motifs, avant le verdict


def charger_banque() -> qb.QuestionBank:
    import pc_sujets
    import svt_sujets

    return qb.QuestionBank(pc_sujets.with_verified_pc(svt_sujets.with_verified_svt(qb.load_content_exercises())))


def couverture(skill: sf.Skill, blocs: list[Bloc]) -> tuple[Counter, int, list[str]]:
    """(zones touchées, plus grand nombre de blocs d'enseignement dans UNE notion, notions touchées).

    On compte notion par notion : des mentions éparpillées (un mot « mutation » en
    immunologie, un autre en régulation) ne font pas une notion enseignée."""
    zones: Counter = Counter()
    par_notion: Counter = Counter()
    titres: set = set()
    for b in blocs:
        if skill.motifs and skill.matches(b.texte):
            zones[b.zone] += 1
            if b.zone in ENSEIGNEMENT:
                cle = (b.cours, b.notion)
                par_notion[cle] += 1
                if b.zone == "titre":
                    titres.add(cle)
    notions = [n for (_, n), _ in par_notion.most_common()]
    meilleur = max(par_notion.values(), default=0)
    if titres:
        zones["titre"] = len(titres)
    return zones, meilleur, notions


def suffisant(zones: Counter, blocs_ens: int, n_questions: int) -> bool:
    """Notion dédiée (titre de notion), ou au moins deux blocs d'enseignement dans une
    même notion, ou un seul bloc pour un savoir-faire peu demandé."""
    return bool(zones.get("titre")) or blocs_ens >= 2 or (blocs_ens == 1 and n_questions < SEUIL_FREQUENT)


def releve(matiere: str, bank: qb.QuestionBank, cours: dict[str, list[Bloc]]) -> dict:
    tax = sf.Taxonomy(sf.load_base(matiere))
    verdicts = (json.loads(VERDICTS.read_text(encoding="utf-8"))["verdicts"] if VERDICTS.exists() else {})
    links = sf.link_questions(bank, tax)
    mapping = COURS_DU_CHAPITRE[matiere]
    tous = [d for d in cours if d.startswith(PREFIXE[matiere]) and
            (matiere != "math" or not d.startswith(("pc-", "svt-")))]

    par_skill: dict[str, Ligne] = {}
    sans: dict[str, list] = defaultdict(list)
    for q in links:
        if not q.skills:
            sans[q.exo.get("chapitre") or "(chapitre inconnu)"].append(q)
        for sid in q.skills:
            s = tax.skills.get(sid)
            if not s:
                continue
            ln = par_skill.setdefault(sid, Ligne(s))
            ln.questions.append(q)
            if q.source in ("motifs", "admin"):
                ln.directes += 1

    cours_absent: dict[str, dict] = {}
    lignes: list[Ligne] = []
    for sid, ln in par_skill.items():
        s = ln.skill
        dossiers = mapping.get(s.chapitre)
        if dossiers == ["*"]:
            dossiers = tous
        if not dossiers:
            ca = cours_absent.setdefault(s.chapitre, {"questions": 0, "savoir_faire": []})
            ca["questions"] += len(ln.questions)
            ca["savoir_faire"].append((s.label, len(ln.questions)))
            continue
        if s.generique:
            continue  # « Analyser un document » : pas une notion de cours
        blocs = [b for d in dossiers for b in cours.get(d, [])]
        ln.zones, ln.blocs_ens, ln.notions_cours = couverture(s, blocs)
        if suffisant(ln.zones, ln.blocs_ens, len(ln.questions)):
            ln.statut = "couverte"
        else:
            for d in tous:
                if d in dossiers:
                    continue
                z, e, _ = couverture(s, cours[d])
                if suffisant(z, e, len(ln.questions)):
                    ln.ailleurs.append(d)
            if ln.ailleurs:
                ln.statut = "dans un autre cours"
            elif not ln.zones:
                ln.statut = "absente"
            else:
                ln.statut = "trop peu traitée"
        ln.auto = ln.statut
        v = verdicts.get(sid)
        if v:
            ln.verdict = v
            ln.statut = v["statut"]
        lignes.append(ln)

    # Savoir-faire de la taxonomie qu'aucune question n'utilise : pas comptés.
    fines = (json.loads(VERDICTS.read_text(encoding="utf-8")).get("notions_fines", {}).get(matiere, [])
             if VERDICTS.exists() else [])
    return {"matiere": matiere, "tax": tax, "links": links, "lignes": lignes, "sans": sans,
            "cours_absent": cours_absent, "fines": fines}


# ─── Rapport ─────────────────────────────────────────────────────────────────

def _court(t: str, n: int = 140) -> str:
    t = re.sub(r"\s+", " ", (t or "").replace("**", "")).strip()
    return t if len(t) <= n else t[: n - 1].rstrip() + "…"


def _exemples(qs: list, n: int = 3) -> list[str]:
    vus, out = set(), []
    for q in sorted(qs, key=lambda q: (q.source not in ("motifs", "admin"), -int(q.exo.get("annee") or 0))):
        eid = q.exo.get("id")
        if eid in vus:
            continue
        vus.add(eid)
        out.append(f"`{eid}` q. {q.key} : {_court(q.question)}")
        if len(out) >= n:
            break
    return out


def _sujets(qs: list) -> int:
    return len({sf.sujet_of(str(q.exo.get("id") or "")) for q in qs})


def _preuve(l: Ligne) -> str:
    if l.verdict:
        ou = f" Où : {', '.join(l.verdict['ou'])}." if l.verdict.get("ou") else ""
        return f"Relu à la main : {l.verdict['note']}{ou}"
    zones = ", ".join(f"{ZONES_NOM.get(z, z)} ×{n}" for z, n in l.zones.most_common())
    if not zones:
        return "Signal automatique, pas encore relu : aucun motif dans le cours."
    pourquoi = ("seulement dans des exemples" if l.blocs_ens == 0
                else f"au plus un bloc d'enseignement par notion pour {len(l.questions)} questions")
    return f"Signal automatique, pas encore relu : {zones} ({pourquoi})."


def rapport_md(r: dict) -> str:
    m = r["matiere"]
    links = r["links"]
    lignes = r["lignes"]
    par = defaultdict(list)
    for l in lignes:
        par[l.statut].append(l)
    for v in par.values():
        v.sort(key=lambda l: -len(l.questions))
    ecartes = [l for l in lignes if l.verdict and l.auto != "couverte"
               and l.statut in ("couverte", "dans un autre cours", "hors programme")]
    o: list[str] = [f"## {MATIERE_NOM[m]}", ""]
    o.append(f"{len(links)} questions d'annales dans {len({q.exo.get('id') for q in links})} exercices, "
             f"rattachées à {len(lignes)} savoir-faire qui ont un cours. "
             f"Absents : {len(par['absente'])}. Trop peu traités : {len(par['trop peu traitée'])}. "
             f"Couverts : {len(par['couverte']) + len(par['dans un autre cours'])}"
             f" (dont {len(par['dans un autre cours'])} dans le cours d'un autre chapitre). "
             f"Hors programme : {len(par['hors programme'])}.")
    o.append("")
    if r["cours_absent"]:
        o.append("### Cours absent")
        o.append("")
        for ch, ca in sorted(r["cours_absent"].items(), key=lambda kv: -kv[1]["questions"]):
            sfs = ", ".join(f"{lab} ({n})" for lab, n in sorted(ca["savoir_faire"], key=lambda x: -x[1]))
            o.append(f"- **{ch}** : {ca['questions']} questions, aucun cours BacUp. Savoir-faire : {sfs}.")
        o.append("")
    for titre, cle, nex in (("Notions absentes", "absente", 3), ("Notions trop peu traitées", "trop peu traitée", 2)):
        o.append(f"### {titre}")
        o.append("")
        if not par[cle]:
            o.append("Aucune.")
        for l in par[cle]:
            s = l.skill
            o.append(f"- **{s.label}** ({s.chapitre}) : {len(l.questions)} questions, {_sujets(l.questions)} sujets. "
                     f"{_preuve(l)}")
            for e in _exemples(l.questions, nex):
                o.append(f"  - {e}")
        o.append("")
    if r.get("fines"):
        o.append("### Notions plus fines absentes (relues)")
        o.append("")
        for f in r["fines"]:
            o.append(f"- **{f['notion']}** ({f['chapitre']}) : {f['questions']} questions, {f['sujets']} sujets. "
                     f"{f['note']} Exemples : {', '.join(f['exemples'])}.")
        o.append("")
    if ecartes:
        o.append("### Signaux écartés après relecture")
        o.append("")
        for l in ecartes:
            o.append(f"- {l.skill.label} ({l.skill.chapitre}) : signalée « {l.auto} », en fait "
                     f"« {l.statut} ». {l.verdict['note']}")
        o.append("")
    autre = [l for l in par["dans un autre cours"]]
    if autre:
        o.append("### Couvertes dans le cours d'un autre chapitre")
        o.append("")
        o.append("Pas un manque, mais le correcteur devra aussi lire ce cours-là.")
        o.append("")
        for l in autre:
            ou = ", ".join(l.verdict.get("ou") or []) if l.verdict else ", ".join(l.ailleurs)
            o.append(f"- {l.skill.label} ({l.skill.chapitre}) : {len(l.questions)} questions, cours {ou}.")
        o.append("")
    o.append("### Savoir-faire couverts")
    o.append("")
    for l in sorted(par["couverte"], key=lambda l: (l.skill.chapitre, -len(l.questions))):
        how = "relu à la main" if l.verdict else (
            "notion dédiée" if l.zones.get("titre") else f"{l.blocs_ens} blocs d'enseignement")
        o.append(f"- {l.skill.label} ({l.skill.chapitre}) : {len(l.questions)} questions, {how}.")
    o.append("")
    return "\n".join(o)


def rapport_json(r: dict) -> dict:
    def q(qs):
        return [{"exo": x.exo.get("id"), "question": x.key, "source": x.source} for x in qs]

    return {
        "matiere": r["matiere"],
        "cours_absent": {ch: {"questions": ca["questions"], "savoir_faire": [a for a, _ in ca["savoir_faire"]]}
                         for ch, ca in r["cours_absent"].items()},
        "savoir_faire": [{"id": l.skill.id, "label": l.skill.label, "chapitre": l.skill.chapitre,
                          "statut": l.statut, "statut_auto": l.auto, "verdict": l.verdict or None, "questions": len(l.questions), "directes": l.directes,
                          "zones": dict(l.zones), "blocs_enseignement": l.blocs_ens,
                          "ailleurs": l.ailleurs, "liste": q(l.questions)} for l in r["lignes"]],
        "sans_savoir_faire": {ch: q(qs) for ch, qs in r["sans"].items()},
        "notions_fines": r.get("fines", []),
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--cours", required=True, type=Path, help="dossier des sources LaTeX des cours BacUp")
    ap.add_argument("--out", type=Path, help="dossier où écrire manques-cours.md et manques-cours.json")
    ap.add_argument("--matiere", choices=["math", "pc", "svt"], action="append")
    a = ap.parse_args(argv)
    cours = {d.name: lire_cours(d) for d in sorted(a.cours.iterdir())
             if d.is_dir() and any(d.glob("partie*.tex"))}
    if not cours:
        print(f"Aucun cours trouvé dans {a.cours}", file=sys.stderr)
        return 1
    bank = charger_banque()
    res = [releve(m, bank, cours) for m in (a.matiere or ["math", "svt", "pc"])]
    md = "# Notions des annales absentes ou trop peu traitées dans les cours BacUp\n\n" \
         "Relevé sans IA (scripts/manques_cours.py). Critères en tête du script.\n\n" + \
         "\n".join(rapport_md(r) for r in res)
    if a.out:
        a.out.mkdir(parents=True, exist_ok=True)
        (a.out / "manques-cours.md").write_text(md, encoding="utf-8")
        (a.out / "manques-cours.json").write_text(
            json.dumps([rapport_json(r) for r in res], ensure_ascii=False, indent=1), encoding="utf-8")
    else:
        print(md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
