"""Fiches courtes des cours BacUp, choisies pour un exercice (sans IA).

Étape 2 du correcteur qui suit la section « Cours » : pour un exercice, on donne
au correcteur seulement les fiches des notions utiles, en version courte
(« À retenir » et « Méthode » du cours, sans exemples ni corrections), dans un
budget d'environ 800 tokens.

Données : ``content/fiches_cours.json``, construit depuis les sources LaTeX des
30 cours BacUp (les PDF de la section « Cours ») par

    python3 fiches_cours.py build DOSSIER_SOURCES

Il contient, par cours, ses notions (titre, À retenir, Méthode), et pour chaque
savoir-faire des annales (savoir_faire/<matiere>.json) les notions du cours qui
l'enseignent : celles dont le titre porte le savoir-faire, sinon celles qui en
parlent dans au moins deux blocs d'enseignement ; les verdicts relus de
savoir_faire/couverture_cours.json passent devant.

Choix pour un exercice (``choisir``) : chaque question est rattachée à ses
savoir-faire par les motifs (comme l'admin) ; on prend ensuite, tant que le budget
tient, la notion qui couvre le plus de questions pas encore couvertes, en
préférant les cours du chapitre de l'exercice. En PC et SVT, une notion d'un
autre chapitre doit servir à au moins deux questions. Un savoir-faire sans
notion est renvoyé dans ``sans_fiche`` (manque de cours, pour les alertes).
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable, Optional

_ROOT = Path(__file__).resolve().parent
FICHES = _ROOT / "content" / "fiches_cours.json"
BUDGET = 800  # tokens
# Dossier des sources LaTeX → PDF servi par la section « Cours » du site (public/static/cours/).
COURS_PDF = {
    "arithmetique": "arithmetique-bacup.pdf",
    "complexes": "nombres-complexes-bacup.pdf",
    "coniques": "coniques-bacup.pdf",
    "equadiff": "equations-differentielles-bacup.pdf",
    "espace": "geometrie-espace-bacup.pdf",
    "etude": "etude-de-fonctions-bacup.pdf",
    "integration": "calcul-integral-bacup.pdf",
    "limites": "limites-continuite-bacup.pdf",
    "logexp": "fonctions-ln-exp-bacup.pdf",
    "pc-acides-bases": "acides-bases-ph-bacup.pdf",
    "pc-champs": "champs-uniformes-particules-bacup.pdf",
    "pc-cinetique": "cinetique-chimique-bacup.pdf",
    "pc-gravitation": "gravitation-satellites-bacup.pdf",
    "pc-induction": "force-laplace-induction-bacup.pdf",
    "pc-lumiere": "lumiere-onde-particule-bacup.pdf",
    "pc-newton": "lois-de-newton-bacup.pdf",
    "pc-nucleaire": "radioactivite-nucleaire-bacup.pdf",
    "pc-ondes": "ondes-mecaniques-bacup.pdf",
    "pc-organique": "chimie-organique-bacup.pdf",
    "pc-oscillations": "oscillations-mecaniques-bacup.pdf",
    "pc-rlc": "circuits-rc-rl-rlc-bacup.pdf",
    "probabilites": "probabilites-bacup.pdf",
    "similitudes": "similitudes-isometries-bacup.pdf",
    "stats": "statistique-deux-variables-bacup.pdf",
    "suites": "suites-numeriques-bacup.pdf",
    "svt-genetique": "genetique-svt-bacup.pdf",
    "svt-immunologie": "immunologie-svt-bacup.pdf",
    "svt-neurophysiologie": "neurophysiologie-svt-bacup.pdf",
    "svt-regulation": "regulation-milieu-interieur-svt-bacup.pdf",
    "svt-reproduction": "reproduction-humaine-svt-bacup.pdf",
}
ANALYSE = {"limites", "etude", "logexp", "suites", "integration", "equadiff"}


def tokens(text: str) -> int:
    """Estimation prudente : 1 token pour 3 caractères (français + LaTeX)."""
    return (len(text) + 2) // 3


# ─── Sources LaTeX → texte court ────────────────────────────────────────────

_MACROS = [
    (r"\\dfrac|\\tfrac", r"\\frac"), (r"\\R\b", r"\\mathbb{R}"), (r"\\C\b", r"\\mathbb{C}"),
    (r"\\N\b", r"\\mathbb{N}"), (r"\\Z\b", r"\\mathbb{Z}"), (r"\\dd\b", r"\\mathrm{d}"),
    (r"\\vect\{", r"\\overrightarrow{"), (r"\\vv\{", r"\\vec{"), (r"\\conj\{", r"\\overline{"),
    (r"\\RE\b", r"\\operatorname{Re}"), (r"\\IM\b", r"\\operatorname{Im}"), (r"\\pp\b", "^{+}"),
    (r"\\displaystyle\s*", ""), (r"\\limits", ""),
]


def _table(m: re.Match) -> str:
    rows = [r.strip() for r in re.split(r"\\\\(?:\[[^\]]*\])?", m.group(4)) if r.strip()]
    return "\n" + "\n".join("- " + " : ".join(c.strip() for c in r.split("&")) for r in rows) + "\n"


_ARG = r"(?:[^{}]|\{[^{}]*\})*"  # argument avec au plus un niveau d'accolades


def _clean(t: str) -> str:
    t = re.sub(r"(?<!\\)%.*", "", t)
    t = re.sub(r"\\(label|badge|badgeo|includegraphics|vspace|hspace|imgsvth?)(\[[^\]]*\])?(\{(?:[^{}]|\{[^{}]*\})*\})+", " ", t)
    t = re.sub(r"\\begin\{(tikzpicture|axis|scope)\}.*?\\end\{\1\}", " ", t, flags=re.S)
    t = re.sub(r"\\begin\{(tabularx?)\}(\{[^{}]*\})?(\{(?:[^{}]|\{[^{}]*\})*\})(.*?)\\end\{\1\}", _table, t, flags=re.S)
    t = re.sub(r"\\(begin|end)\{(center|minipage|multicols)\}(\[[^\]]*\])?(\{[^{}]*\})?", " ", t)
    t = re.sub(r"\\(renewcommand|setlength)\{[^{}]*\}\{[^{}]*\}|\\(toprule|midrule|bottomrule|hline|raggedright|small|footnotesize)\b", " ", t)
    t = re.sub(r"\\(begin|end)\{(itemize|enumerate)\}(\[[^\]]*\])?", "", t)
    t = re.sub(r"\\item\s*", "\n- ", t)
    t = re.sub(r"\\(textbf|emph|textit|underline|text)\{([^{}]*)\}", r"\2", t)
    # Notations de génétique et mise en forme des tableaux des cours de sciences naturelles.
    t = re.sub(r"\\gd\{(%s)\}\{(%s)\}\{(%s)\}\{(%s)\}" % ((_ARG,) * 4), r"$\1//\2\ \3//\4$", t)
    t = re.sub(r"\\gl\{(%s)\}\{(%s)\}" % (_ARG, _ARG), r"$\1//\2$", t)
    t = re.sub(r"\\ph\{(%s)\}" % _ARG, r"$[\1]$", t)
    t = re.sub(r"~?\\ref\{n(\d+)\}", r" \1", t)
    t = re.sub(r"\\(rowcolor|cellcolor)\{[^{}]*\}|\\labelfont\b", " ", t)
    t = re.sub(r"\\textcolor\{[^{}]*\}\{\\rule\{[^{}]*\}\{[^{}]*\}\}", "▬", t)
    t = re.sub(r"\\(gam|textsuperscript)\{(%s)\}" % _ARG, r"\2", t)
    t = t.replace("\\textbackslash", "\\").replace("\\dots", "…")
    t = re.sub(r"\\ce\{([^{}]*)\}", r"\1", t)
    for a, b in _MACROS:
        t = re.sub(a, b, t)
    t = re.sub(r"\\(og|fg|newline|par|smallskip|medskip|noindent|centering)\b", " ", t)
    t = re.sub(r"\\\\(\[[^\]]*\])?", " ", t)
    t = re.sub(r"\\ (?=\S)", " ", t)
    t = re.sub(r"[ \t]+", " ", t)
    t = re.sub(r"\n\s*\n+", "\n", t)
    return t.strip()


_NOTION = re.compile(r"\\notion\{(\d+)\}\{((?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*)\}")
_BOX = re.compile(r"\\begin\{(asavoir|methode)\}(?:\[([^\]]*)\])?(.*?)\\end\{\1\}", re.S)


def _titre(t: str) -> str:
    t = re.sub(r"\\texorpdfstring\{((?:[^{}]|\{[^{}]*\})*)\}\{[^{}]*\}", r"\1", t)
    return _clean(t)


def lire_notions(dossier: Path) -> list[dict]:
    src = "\n".join(p.read_text(encoding="utf-8") for p in sorted(dossier.glob("partie*.tex")))
    pos = [(m.start(), m.end(), int(m.group(1)), _titre(m.group(2))) for m in _NOTION.finditer(src)]
    out = []
    for i, (s, e, n, titre) in enumerate(pos):
        corps = src[e: pos[i + 1][0] if i + 1 < len(pos) else len(src)]
        corps = re.sub(r"^\s*(\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\})+", "", corps)  # badge, sous-titre
        corps = re.split(r"\\partie\{|\\section", corps)[0]
        retenir, methode = [], []
        for b in _BOX.finditer(corps):
            txt = _clean(b.group(3))
            if not txt:
                continue
            if b.group(1) == "asavoir":
                nom = _clean(b.group(2) or "")
                retenir.append(f"{nom} :\n{txt}" if nom else txt)
            else:
                nom = _clean(b.group(2) or "Méthode")
                methode.append(f"{nom} :\n{txt}" if nom else txt)
        # Texte du cours hors encadrés, sans les exemples : on garde les paragraphes qui
        # posent une formule, une notation ou une liste (pas le récit).
        prose = re.sub(r"\\begin\{(aubac|correction|piege|asavoir|methode|exocours|tikzpicture)\}.*?\\end\{\1\}", "\n\n", corps, flags=re.S)
        prose = re.sub(r"\\(exemple|crayon|imgsvth?)(\[[^\]]*\])?(\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\})+", "\n\n", prose)
        paras = [p for p in re.split(r"\n\s*\n", prose) if re.search(r"\$|\\\[|\\item|tabular", p)]
        cours_txt = _clean("\n\n".join(paras))
        if not cours_txt and not retenir and not methode:
            cours_txt = _clean(prose)
        out.append(_ajuster({"n": n, "titre": titre, "cours": cours_txt, "retenir": retenir, "methode": methode},
                            dossier.name))
    return out


def _ajuster(f: dict, cours: str) -> dict:
    """Une fiche doit tenir seule dans le budget : on retire d'abord le texte du cours
    (tableaux d'expériences), puis les derniers points du plus long « À retenir ».
    La méthode reste entière."""
    if tokens(rendre(f, cours)) > BUDGET:
        f["cours"] = ""
    while tokens(rendre(f, cours)) > BUDGET:
        i = max(range(len(f["retenir"])), key=lambda k: len(f["retenir"][k]), default=None)
        if i is None or "\n" not in f["retenir"][i]:
            break
        f["retenir"][i] = f["retenir"][i].rsplit("\n", 1)[0]
    return f


# ─── Savoir-faire → notions ─────────────────────────────────────────────────

def _sf():
    sys.path.insert(0, str(_ROOT / "scripts"))
    import manques_cours  # noqa: F401  (pose fastapi/pydantic vides si absents)
    return manques_cours


def build(sources: Path) -> dict:
    mc = _sf()
    sf = mc.sf
    cours = {d.name: mc.lire_cours(d) for d in sorted(sources.iterdir())
             if d.is_dir() and any(d.glob("partie*.tex"))}
    fiches = {d: lire_notions(sources / d) for d in cours}
    base = json.loads(mc.VERDICTS.read_text(encoding="utf-8")) if mc.VERDICTS.exists() else {}
    verdicts = base.get("verdicts", {})
    data_forcees = base.get("fiches", {})

    def num(d: str, titre_norm: str) -> Optional[int]:
        for f in fiches[d]:
            if sf.normalize(re.sub(r"\\\w+", " ", f["titre"])).startswith(titre_norm[:30]) or \
                    titre_norm.startswith(sf.normalize(re.sub(r"\\\w+", " ", f["titre"]))[:30]):
                return f["n"]
        return None

    liens: dict[str, dict[str, list[dict]]] = {}
    for m in ("math", "pc", "svt"):
        tax = sf.Taxonomy(sf.load_base(m))
        mapping = mc.COURS_DU_CHAPITRE[m]
        tous = [d for d in cours if d.startswith(mc.PREFIXE[m]) and (m != "math" or not d.startswith(("pc-", "svt-")))]
        liens[m] = {}
        for s in tax.skills.values():
            if s.generique:
                continue
            v = verdicts.get(s.id)
            if v is not None and s.id not in data_forcees:
                if v["statut"] in ("absente", "hors programme"):
                    continue
                refs = [{"ref": f"{mm.group(1)}#{mm.group(2)}", "force": 3, "chez_lui": True}
                        for o in v.get("ou") or [] if (mm := re.match(r"(\S+) n(\d+)$", o))]
                if refs:
                    liens[m][s.id] = refs
                continue
            dossiers = mapping.get(s.chapitre) or []
            if dossiers == ["*"]:
                dossiers = tous
            if not dossiers:
                continue
            par: Counter = Counter()
            titres: set = set()
            for d in tous:
                for b in cours[d]:
                    if b.zone in mc.ENSEIGNEMENT and b.notion and s.motifs and s.matches(b.texte):
                        n = num(d, b.notion)
                        if n is None:
                            continue
                        par[(d, n)] += 1
                        if b.zone == "titre":
                            titres.add((d, n))
            forcees = data_forcees.get(s.id)
            if forcees:
                liens[m][s.id] = [{"ref": r, "force": 3, "chez_lui": True} for r in forcees]
                continue
            refs = []
            for (d, n), c in par.most_common():
                force = 3 if (d, n) in titres else 2 if c >= 2 else 1
                chez = d in dossiers
                # Hors du cours de son chapitre, les motifs se trompent souvent (« vitesse »
                # en cinétique, « période » en ondes) : on ne garde que l'analyse, en maths,
                # où les chapitres de fonctions, suites et intégrales se mêlent.
                if not chez and not (m == "math" and d in ANALYSE and set(dossiers) <= ANALYSE):
                    continue
                if force >= 2 or chez:
                    refs.append({"ref": f"{d}#{n}", "force": force, "chez_lui": chez})
            haut = max((r["force"] for r in refs), default=0)
            if haut >= 2:
                # Une notion qui porte le nom du savoir-faire passe devant les mentions.
                refs = [r for r in refs if r["force"] == haut]
            else:  # aucune notion forte : la meilleure du cours de son chapitre seulement
                refs = [r for r in refs if r["chez_lui"]][:1]
            if refs:
                liens[m][s.id] = sorted(refs, key=lambda r: (-r["force"], not r["chez_lui"]))[:5]
    return {"note": "Construit par fiches_cours.py build depuis les sources LaTeX des cours BacUp.",
            "fiches": fiches, "savoir_faire": liens,
            "cours_du_chapitre": {m: {ch: (ds if ds != ["*"] else []) for ch, ds in v.items()}
                                  for m, v in mc.COURS_DU_CHAPITRE.items()}}


# ─── Choix pour un exercice ─────────────────────────────────────────────────

@dataclass
class Choix:
    fiches: list = field(default_factory=list)  # [{"ref", "cours", "titre", "texte", "tokens"}]
    sans_fiche: list = field(default_factory=list)  # savoir-faire demandés sans notion de cours
    texte: str = ""
    tokens: int = 0


_data: Optional[dict] = None


def charger(path: Path = FICHES) -> dict:
    global _data
    if _data is None:
        _data = json.loads(path.read_text(encoding="utf-8"))
    return _data


def rendre(fiche: dict, cours: str, max_tokens: Optional[int] = None) -> str:
    """« Cours — n. Titre », puis À retenir et Méthode, coupés par items si besoin."""
    tete = f"[{cours}, notion {fiche['n']}] {fiche['titre']}"
    parties = ([("Cours", fiche["cours"])] if fiche.get("cours") else []) + \
        [("À retenir", x) for x in fiche["retenir"]] + [("", x) for x in fiche["methode"]]
    lignes = [tete]
    for nom, bloc in parties:
        items = [l for l in bloc.split("\n") if l.strip()]
        if nom:
            items = [f"{nom} :"] + items
        for it in items:
            essai = "\n".join(lignes + [it])
            if max_tokens is not None and tokens(essai) > max_tokens:
                return "\n".join(lignes)
            lignes.append(it)
    return "\n".join(lignes)


_tax: dict = {}


def taxonomie(matiere: str):
    """Taxonomie des savoir-faire du dépôt (motifs compilés une fois par matière)."""
    if matiere not in _tax:
        import savoir_faire as sf
        _tax[matiere] = sf.Taxonomy(sf.load_base(matiere))
    return _tax[matiere]


def notions_du_chapitre(matiere: str, chapitre: Optional[str]) -> list[dict]:
    """Liste fermée des savoir-faire d'un chapitre (id, libellé), pour l'étiquette
    donnée par l'IA à chaque question. Vide sans chapitre."""
    if not chapitre:
        return []
    m = "math" if matiere in ("math", "maths") else matiere
    tax = taxonomie(m)
    return [{"id": s.id, "label": s.label} for s in tax.active()
            if s.chapitre == chapitre and not s.generique]


def notions_valides(matiere: str, chapitre: Optional[str], ids: Iterable[str]) -> list[str]:
    """Garde seulement les identifiants de la liste fermée du chapitre (au plus 2)."""
    permis = {n["id"] for n in notions_du_chapitre(matiere, chapitre)}
    out: list[str] = []
    for i in ids or []:
        if isinstance(i, str) and i in permis and i not in out:
            out.append(i)
    return out[:2]


def choisir(matiere: str, questions: Iterable[str], chapitre: Optional[str] = None,
            budget: int = BUDGET, data: Optional[dict] = None,
            notions: Optional[list] = None) -> Choix:
    """Fiches pour les questions d'un exercice : couvrir le plus de questions possible
    dans le budget, en préférant les cours du chapitre de l'exercice.

    ``notions`` : pour chaque question (même ordre), les savoir-faire choisis par l'IA
    dans la liste fermée du chapitre. Une question sans étiquette valide garde les
    mots-clés."""
    data = data or charger()
    m = "math" if matiere in ("math", "maths") else matiere
    tax = taxonomie(m)
    liens = data["savoir_faire"].get(m, {})
    chez = set(data.get("cours_du_chapitre", {}).get(m, {}).get(chapitre or "", []))
    couvre: dict[str, set] = {}  # ref -> questions qu'elle couvre
    force: dict[str, int] = {}
    rang: dict[str, int] = {}  # place de la notion dans la liste du savoir-faire (0 : la meilleure)
    sans: list[str] = []
    for i, q in enumerate(questions):
        etiquette = notions_valides(m, chapitre, notions[i]) if notions and i < len(notions) else []
        for sid in etiquette or tax.classify(q, chapitre):
            s = tax.skills.get(sid)
            if not s or s.generique:
                continue
            refs = [r for r in liens.get(sid, []) if r["chez_lui"] or r["ref"].split("#")[0] in chez]
            if not refs:
                if sid not in sans:
                    sans.append(sid)
                continue
            for k, r in enumerate(refs):
                rang[r["ref"]] = min(rang.get(r["ref"], 9), k)
                couvre.setdefault(r["ref"], set()).add(i)
                force[r["ref"]] = max(force.get(r["ref"], 0), r["force"])

    def fiche(ref: str):
        d, n = ref.split("#")
        return d, next((x for x in data["fiches"].get(d, []) if x["n"] == int(n)), None)

    if tax.preferer_chapitre and chez:
        # PC, SVT : une fiche d'un autre chapitre vient souvent d'un mot isolé
        # (« tableau » pris pour un tableau d'avancement) : il lui faut deux questions.
        couvre = {r: q for r, q in couvre.items() if r.split("#")[0] in chez or len(q) >= 2}
    out = Choix(sans_fiche=sans)
    faites: set = set()
    restantes = dict(couvre)
    while restantes:
        def score(ref):
            d, _ = ref.split("#")
            gain = len(restantes[ref] - faites)
            return (gain * (1.5 if d in chez else 1.0) + 0.1 * force[ref], -rang[ref],
                    -tokens(rendre(fiche(ref)[1], d)) if fiche(ref)[1] else 0)
        ref = max(restantes, key=score)
        gain = restantes.pop(ref) - faites
        if not gain:
            break
        d, f = fiche(ref)
        if not f:
            continue
        reste = budget - out.tokens - (2 if out.fiches else 0)
        txt = rendre(f, d)
        if tokens(txt) > reste:
            if reste < 150:
                continue  # une fiche plus petite peut encore tenir
            txt = rendre(f, d, reste)  # début de la fiche : cours et premiers points
        out.fiches.append({"ref": ref, "cours": d, "titre": f["titre"], "texte": txt, "tokens": tokens(txt)})
        out.tokens += tokens(txt) + (2 if len(out.fiches) > 1 else 0)
        faites |= gain
    out.texte = "\n\n".join(f["texte"] for f in out.fiches)
    return out


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "build":
        d = build(Path(sys.argv[2]))
        FICHES.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
        n = sum(len(v) for v in d["fiches"].values())
        print(f"{FICHES} : {len(d['fiches'])} cours, {n} notions, "
              + ", ".join(f"{m} {len(v)} savoir-faire liés" for m, v in d["savoir_faire"].items()))
    else:
        print(__doc__)
