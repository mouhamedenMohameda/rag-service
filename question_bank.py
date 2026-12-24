"""Banque des questions du bac : chaque question d'annale avec la réponse de son corrigé.

But : quand un élève envoie un exercice, une partie ou une seule question (photo
ou texte tapé), retrouver, question par question, celles qui sont déjà tombées
au bac, pour que l'IA reprenne la réponse du corrigé (même résultat, même
formulation, même longueur) au lieu de rédiger la sienne.

Découpage (annales et textes d'élèves, même code) :
  - numéros « 1. », « 1.1 », « 1-2) », « 2° a) », « b) » (hérite du numéro
    parent), en gras ou non, en début de ligne ou après une fin de phrase ;
  - parties « I. », « II) », « Partie A », « **A.** » : les clés sont préfixées
    par la partie (« II.2.b »), jamais de collision entre I.2.b et II.2.b ;
  - lignes de tableau de QCM « | 1 | … | A | B | C | » : une question chacune ;
  - en-têtes (« Exercice 2 — », barèmes) retirés ; « (fig. 1). » n'est pas un
    numéro. Sans numéro, tout le texte est UNE question.

Reconnaissance, question par question (une fausse réponse est pire que rien) :
  1. la question de l'élève a le même texte que la question d'annale : mêmes
     mots (à l'accent et aux $ près), mêmes nombres, mêmes formules ;
  2. le texte de l'élève vient bien de cet exercice : tout ce qu'il a fourni
     (préambule, partie, autres questions) se retrouve dans l'énoncé d'annale
     (au plus 2 données chiffrées changées), et il contient assez de texte
     propre à l'exercice (suites de 3 mots/jetons présentes dans au plus 3
     exercices de la banque). Une ligne générique sans données ne se rattache
     donc qu'à un exercice dont le contexte est fourni ;
  3. donnée changée : seules les questions qui en dépendent sont refusées (la
     valeur d'origine est dans leur question ou leur réponse, ou elles
     utilisent un résultat qui en dépend) ; un changement de formule dans le
     préambule ne laisse que définitions, noms et équations de réaction ;
  4. deux exercices différents conviennent avec des réponses différentes et
     un contexte aussi fort : on ne choisit pas (aucune réponse).
  Mesures : scripts/questions_offline.py --eval.

Visibilité (comme /catalog/analyze) : seuls les exercices validés par l'admin,
avec une correction, d'un chapitre publié pour la série de l'élève (et de la
même série) peuvent fournir une réponse. Maths et physique-chimie.

SVT : seulement les sujets vérifiés contre leur PDF (svt_sujets.py, champ
``verifie_pdf``), sans corrigé : la question est reconnue (``tombee``, pour le
badge) mais aucune réponse n'est servie (``match`` reste ``None``). Même chose
pour les épreuves de PC vérifiées sans corrigé (pc_sujets.py).

L'index est reconstruit quand json_bac.json change (comme scan_match.get_index).
"""
from __future__ import annotations

import math
import re
import sys
import threading
import unicodedata
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from difflib import SequenceMatcher
from pathlib import Path
from typing import Callable, Iterable, Optional

import exercise_match

_ROOT = Path(__file__).resolve().parent
try:  # content/ est un dossier de modules (sans __init__) : import direct si possible
    from content.definitions_bac import find_definitions  # type: ignore
    from content.methode_correcteur import methode_lines, principes, question_type_matiere  # type: ignore
except ImportError:  # pragma: no cover - lancé depuis un autre dossier
    sys.path.insert(0, str(_ROOT / "content"))
    from definitions_bac import find_definitions  # type: ignore  # noqa: E402
    from methode_correcteur import methode_lines, principes, question_type_matiere  # type: ignore  # noqa: E402

# ─── Types de questions (catalogue docs/types-de-questions-bac.md) ───────────

QUESTION_TYPES = (
    "definir", "nommer", "equation", "calculer", "montrer", "deduire", "justifier",
    "identifier_courbe", "preciser_nature", "comparer", "tracer", "variations",
    "resoudre", "qcm", "discussion", "proba", "autre",
)

# Ordre = priorité (le premier qui correspond l'emporte), sur le texte sans accents.
TYPE_RULES: list[tuple[str, str]] = [
    ("qcm", r"\(a\).*\(b\)|reponse\(s\) exacte|vrai ou faux|repondre par vrai|^\s*\|"),
    ("definir", r"\bdefinir\b|qu.appelle.t.on|donner (sa|la) definition|apres avoir donne sa definition"
                r"|que signifie|\benoncer\b|rappeler l.enonce|qu.est.ce qu"),
    ("identifier_courbe", r"courbe \(?\d\)? correspond|courbe.{0,40}correspond|associer.{0,40}courbe"
                          r"|identifier (la|les|chaque) courbe|quelle (est la )?courbe|laquelle des courbes"),
    ("nommer", r"\bnomm|donner le nom|\bnom (systematique|de)\b|identifier le compose|quel est le nom"
               r"|quel nom"),
    ("equation", r"ecrire (l.equation|la reaction|l.expression de la reaction)|equation.bilan"
                 r"|equation de (la )?reaction|demi.equation"),
    ("discussion", r"\bdiscut"),
    ("montrer", r"\bmontrer\b|\bdemontrer\b|\bprouver\b|\betablir\b|\bverifier\b"),
    ("justifier", r"\bjustifi|\bexpliqu|\bpourquoi\b|\binterpret|\bcomment expliqu"),
    ("deduire", r"en deduire|\bdeduire\b"),
    ("proba", r"loi de probabilit|esperance|variance|\bprobabilit"),
    ("calculer", r"\bcalcul|\bdetermin|\btrouver\b|quelle (est la )?(valeur|masse|quantite|concentration|vitesse|duree)"
                 r"|\bexprimer\b|\bevaluer\b|\blimite|d.apres (la|le) (courbe|graphe|figure|document)|\blire\b|par lecture"),
    ("variations", r"tableau de variation|sens de variation|\bvariations\b|etudier les variations"),
    ("tracer", r"\btracer|\bconstrui|\brepresent|\bplacer\b|faire (une|la) figure|\bschematis|\bdessin"),
    ("comparer", r"\bcompar"),
    ("preciser_nature", r"\bnature\b|\bpreciser\b|\bcaracteris|\belements caracteristiques"),
    ("resoudre", r"\bresoudre\b|\bresolution\b"),
]
_TYPE_RX = [(n, re.compile(rx)) for n, rx in TYPE_RULES]

# Une consigne commence par un verbe d'action, pose une question, ou a un type.
_INSTR_START = re.compile(
    r"^\W*(donner|indiquer|citer|completer|recopier|ecrire|dire|proposer|faire|reproduire|schematiser|enoncer|"
    r"rappeler|repondre|choisir|associer|lire|reconnaitre|retrouver|etudier|dresser|placer|construire|tracer|"
    r"utiliser|appliquer|en utilisant|a l.aide|representer|preciser|identifier|ecrire|nommer|etablir)\b")


def strip_accents(s: str) -> str:
    return "".join(ch for ch in unicodedata.normalize("NFD", (s or "").lower())
                   if unicodedata.category(ch) != "Mn")


def question_type(text: str) -> str:
    if (text or "").count(" | ") >= 2:
        return "qcm"  # ligne d'un tableau de QCM : « énoncé | A | B | C »
    q = strip_accents(text)
    for name, rx in _TYPE_RX:
        if rx.search(q):
            return name
    return "autre"


def is_instruction(text: str) -> bool:
    """Une consigne (question à corriger), pas une phrase d'énoncé numérotée."""
    if question_type(text) != "autre" or "?" in (text or ""):
        return True
    return bool(_INSTR_START.search(strip_accents(text)))


# ─── Découpage (annales et textes d'élèves) ─────────────────────────────────

_ROMAN = r"(?:I{1,3}|IV|V|VI)"
# En-têtes : « Exercice 2 — », « QCM (2,5 points) », barèmes, « Bac D 2024 ».
_HEADER = re.compile(
    r"(?i)\b(?:exercice|probl[eè]me|qcm)\s*(?:n\s*°?\s*)?\d*\s*(?:\(\s*\d+(?:[.,]\d+)?\s*(?:pt|pts|points?)\s*\))?"
    r"\s*[—–:\-]?|\(\s*\d+(?:[.,]\d+)?\s*(?:pt|pts|points?)\s*\)|\b\d+(?:[.,]\d+)?\s*(?:pt|pts|points?)\b"
    r"|\bbac\s*(?:[cd]\s*)?(?:19|20)\d\d\b|\bsession\s+(?:normale|compl[ée]mentaire)\s*(?:(?:19|20)\d\d)?")
_HEADER_LINE = re.compile(
    r"(?im)^[ \t>#*_]*(?:exercice|probl[eè]me)\s*(?:n\s*°?\s*)?\d*\s*(?:\(\s*\d+(?:[.,]\d+)?\s*(?:pt|pts|points?)\s*\))?"
    r"[ \t*_]*[—–:\-.]?[ \t*_]*")

_LAB_BODY = re.compile(
    rf"^\s*(?:(?:partie|PARTIE|Partie)\s+(?P<pp>[A-D]|{_ROMAN})\b\s*[.)\-:]?|(?P<pr>{_ROMAN})\s*[.)\-]|(?P<pl>[A-D])\s*[.)])?"
    r"\s*(?:(?P<num>\d{1,2}(?:\s*[.\-]\s*\d{1,2}){0,3})\s*[.)°º/\-]{0,2}\s*)?"
    r"(?:(?P<sub>[a-h])\s*\))?\s*[.:]?\s*$")
_BOLD = re.compile(r"\*\*([^*\n]{1,40}?)\*\*")
_BOLD_WITH_TEXT = re.compile(
    rf"\*\*(\s*(?:{_ROMAN}\s*[.)]\s*)?\d{{1,2}}(?:[.\-]\d{{1,2}})*\s*[.)°]\s*(?:[a-h]\)\s*)?)((?![a-h]\))(?![\d.])\S[^*\n]*?)\*\*")


def _parse_label(s: str) -> Optional[tuple[str, str, str]]:
    """Contenu d'un numéro (« II. 1° a) », « Partie A », « 2. ») → (partie, numéro, lettre)."""
    m = _LAB_BODY.match(s.replace("°", ".").replace("º", "."))
    if not m:
        return None
    part = m.group("pp") or m.group("pr") or m.group("pl") or ""
    num = re.sub(r"\s+", "", m.group("num") or "").replace("-", ".").strip(".")
    sub = m.group("sub") or ""
    if not (part or num or sub):
        return None
    return part, num, sub


_VERBS = (
    "calculer|determiner|montrer|demontrer|verifier|etablir|en|deduire|donner|ecrire|definir|enoncer|"
    "nommer|justifier|expliquer|tracer|construire|representer|placer|preciser|comparer|resoudre|"
    "etudier|dresser|exprimer|trouver|identifier|indiquer|quel|quelle|quels|quelles|qu|que|soit|"
    "on|la|le|les|l|un|une|discuter|interpreter|completer|recopier|repondre|choisir|associer|"
    "lire|caracteriser|reconnaitre|retrouver|evaluer|proposer|faire|dire|citer|rappeler|par|a|b|c|"
    "pour|dans|sachant|si|lorsque|il|cette|ce|ces|apres|avec|sur|a|au|aux|des|du|de|d|l"
)
_DEG_RX = re.compile(r"\$?\s*(\d{1,2})\s*\^\s*\{?\s*\\(?:circ|degree)\s*\}?\s*\$?")
_PART_LINE = re.compile(
    rf"^[ \t>#*_\-•]*(?:(?:Partie|PARTIE|partie)\s+(?P<pp>[A-D]|{_ROMAN})\b\s*[.)\-:]?|(?P<pr>{_ROMAN})\s*[.)\-–]"
    r"|(?P<pl>[A-D])\s*[.)](?=[ \t*_]*(?:\d{1,2}\s*[.)°º]|$|(?:On|Soit|Dans|Le|La|Les|L'|Un|Une|Pour|Chez|[ÉE]tude|[ÉE]tant|Sur)\b))"
    # « A- Les figures… », « B-Afin de… » (sujets de SVT) : lettre, tiret, majuscule.
    r"|(?P<ph>[A-D])[ \t]*[-–][ \t]*(?=[A-ZÀ-ÖØ-Þ]))"
    r"[ \t*_]*", re.M)
_LABEL_LINE = re.compile(
    r"^[ \t>#*_\-•]*(?:Q(?:uestion)?\s*)?"
    r"(?P<num>[1-9]\d?(?:\s*[.\-]\s*[1-9]\d?){0,3})"
    r"(?P<sep>\s*(?:°|º)?\s*[.)\-–:/]?\s*(?:°|º)?)"
    r"(?:\s*[.\-]?\s*(?P<sub>[a-h])\s*[)/])?"
    r"[ \t*_]+(?P<next>\S+)",
    re.M,
)
_SUB_LINE = re.compile(r"^[ \t>#*_\-•]*(?P<sub>[a-h])\s*[)/][ \t*_]+(?P<next>\S+)", re.M)
# Numéros collés à la consigne, courants en SVT : « 1-Le croisement… », « 7 -Que… », « 1.Pourquoi… », « a-Que concluez-vous ? »
# (tiret puis majuscule, en début de ligne).
_LABEL_TIGHT = re.compile(r"^[ \t>#*_•]*(?P<num>[1-9]\d?)[ \t]?(?P<sep>-|\.(?=[A-ZÀ-ÖØ-Þ][a-zà-ÿ’']))(?:(?P<sub>[a-h])-[ \t]*)?(?P<next>[A-ZÀ-ÖØ-Þ]\S*)", re.M)
# « 1.1.Interprétez… », « 1-4Comment… », « 3.1.le rôle… » (lu « 3-1le rôle » sur photo) :
# numéro à plusieurs niveaux collé à la consigne.
_LABEL_TIGHT_MULTI = re.compile(
    r"^[ \t>#*_•]*(?P<num>[1-9]\d?(?:[.\-][1-9]\d?){1,2})(?P<sep>[.\-]?)(?P<sub>(?!))?(?P<next>[A-ZÀ-ÖØ-Þ](?:[a-zà-ÿ’']\S*|(?=[ \t]+[a-zà-ÿ]))|(?<=[.\-])[a-zà-ÿ]{2,}\S*|(?<=\d)(?:le|la|les|un|une|des|du|en|on|il|ils|elle|elles|ce|ces|cette|quel|quelle|quels|quelles)(?=[ \t]))", re.M)
_SUB_TIGHT = re.compile(r"^[ \t>#*_•]*(?P<sub>[a-h])[ \t]*-[ \t]*(?P<next>[A-ZÀ-ÖØ-Þ]\S*)", re.M)
_LABEL_INLINE = re.compile(
    r"(?<=[.;:?!])[ \t]+(?P<num>[1-9]\d?(?:\s*[.\-]\s*[1-9]\d?){1,3}|[1-9]\d?\s*[)°])"
    r"(?P<sep>\s*[.)]?)(?:\s*(?P<sub>[a-h])\s*\))?[ \t]+(?P<next>\S+)")
_TABLE_ROW = re.compile(r"^[ \t]*\|\s*(?P<num>[1-9]\d?)\s*[.)]?\s*\|(?P<rest>.*)$", re.M)
_REF_BEFORE = re.compile(r"(?i)(?:fig(?:ure)?|doc(?:ument)?|tableau|annexe|page|p|courbe|graphe|sch[ée]ma|voir)\s*\.?\s*$")


def _next_ok(word: str, line_start: bool = False) -> bool:
    if line_start and word[:1] in ("$", "\\"):
        return True  # « a) $\lim f(x) = …$ »
    w = word.strip("*_$(«\"'")
    if not w:
        return False
    if w[0].isupper():
        return True
    return re.match(rf"^(?:{_VERBS})\b", strip_accents(w)) is not None


def _open_paren(t: str, pos: int) -> bool:
    """Le point ``pos`` est-il entre parenthèses (« (fig. 1). ») sur sa ligne ?"""
    line_start = t.rfind("\n", 0, pos) + 1
    seg = t[line_start:pos]
    return seg.count("(") > seg.count(")")


@dataclass
class StudentQuestion:
    label: str          # tel qu'écrit (« 1.2 », « II. 2° a) »)
    key: str            # normalisé (« 1.2 », « II.2.a »)
    text: str
    kind: str = "q"     # q : question numérotée ; part : en-tête de partie (« II. Soit f… »)


def _blank(m: re.Match) -> str:
    return " " * len(m.group(0))


# Transcription d'un scan dont le numéro de question est coupé : « [?]-Tracer… ».
_LABEL_UNREADABLE = re.compile(r"^[ \t]*\[\?\][ \t]*[.\-–)][ \t]*(?P<next>[A-Za-zÀ-ÖØ-öø-ÿ](?:[a-zà-ÿ'’]|[ \t]+[a-zà-ÿ]))", re.M)


def split_student(text: str) -> tuple[str, list[StudentQuestion]]:
    """Texte (élève ou annale) → (préambule, questions). Sans numéro : une seule question."""
    raw = (text or "").replace("\r", "")
    # QCM « **1. Réponses A et C.** » : numéro + texte dans le même gras.
    raw = _BOLD_WITH_TEXT.sub(lambda m: f"**{m.group(1).rstrip()}** {m.group(2)}  ", raw)
    t = raw.replace("**", "  ")
    t = _HEADER_LINE.sub(_blank, t)
    t = _DEG_RX.sub(lambda m: f"{m.group(1)}° " + " " * max(0, len(m.group(0)) - len(m.group(1)) - 2), t)
    # (début, fin du numéro, partie, numéro, lettre, fin imposée)
    hits: list[tuple[int, int, str, str, str, Optional[int]]] = []
    for m in _BOLD.finditer(raw):
        lab = _parse_label(m.group(1))
        if lab:
            end = m.end()
            after = re.match(r"\s*[).](?=\s)", raw[end:end + 3]) if lab[1] else None
            hits.append((m.start(), end + (after.end() if after else 0), *lab, None))
    for m in _PART_LINE.finditer(t):
        part = m.group("pp") or m.group("pr") or m.group("pl") or m.group("ph")
        rest = t[m.end(): m.end() + 30]
        if not (rest.strip() == "" or rest[:1] == "\n" or _next_ok(rest.split()[0] if rest.split() else "")
                or re.match(r"\d", rest.strip())):
            continue
        nm = re.match(r"(\d{1,2}(?:\s*[.\-]\s*\d{1,2}){0,3})\s*[.)°º]{0,2}\s*(?:([a-h])\s*[)/])?[ \t*_]+(?=\S)",
                      t[m.end():])
        if nm:  # « A. 1° Déterminer… », « II. 1. a) Calculer… »
            num = re.sub(r"\s+", "", nm.group(1)).replace("-", ".")
            hits.append((m.start(), m.end() + nm.end(), part, num, nm.group(2) or "", None))
        else:
            hits.append((m.start(), m.end(), part, "", "", None))
    for rx in (_LABEL_LINE, _LABEL_INLINE, _LABEL_TIGHT, _LABEL_TIGHT_MULTI):
        for m in rx.finditer(t):
            num = re.sub(r"\s+", "", m.group("num")).replace("-", ".").rstrip(")°")
            sep = m.group("sep") or ""
            multi = "." in num
            if not multi and not re.search(r"[.)°º:/\-–]", sep) and not m.group("sub"):
                continue  # « 2 moles… » n'est pas un numéro
            if not _next_ok(m.group("next"), rx is not _LABEL_INLINE):
                continue
            if not multi and "." in sep and re.match(r"\d", m.group("next")):
                continue
            if rx is _LABEL_INLINE:
                if _open_paren(t, m.start("num")) or _REF_BEFORE.search(t[max(0, m.start("num") - 12): m.start("num")]):
                    continue  # « (fig. 1). », « voir doc. 2) »
            hits.append((m.start("num"), m.start("next"), "", num, m.group("sub") or "", None))
    for m in _LABEL_UNREADABLE.finditer(t):  # sujet SVT : numéro illisible sur le scan, noté « [?]- »
        hits.append((m.start(), m.start("next"), "", "?", "", None))
    for m in list(_SUB_LINE.finditer(t)) + list(_SUB_TIGHT.finditer(t)):
        if _next_ok(m.group("next"), True):
            hits.append((m.start("sub"), m.start("next"), "", "", m.group("sub"), None))
    for m in _TABLE_ROW.finditer(t):
        rest = m.group("rest")
        if not re.search(r"[^\s|\-:]", rest):
            continue
        hits.append((m.start(), m.start("rest"), "", m.group("num"), "", m.end()))
    hits.sort(key=lambda h: (h[0], -(h[1] - h[0])))
    dedup: list[tuple[int, int, str, str, str, Optional[int]]] = []
    for h in hits:
        if dedup and h[0] < dedup[-1][1]:
            continue
        dedup.append(h)
    if not dedup:
        return "", [StudentQuestion(label="", key="", text=raw.strip())]
    out: list[StudentQuestion] = []
    part = ""
    parent = ""
    for i, (s, e, pt, num, sub, lim) in enumerate(dedup):
        end = dedup[i + 1][0] if i + 1 < len(dedup) else len(t)
        if lim is not None:
            end = min(end, lim)
        if pt:
            part, parent = pt, ""
        if num:
            parent = num
            key = num + (f".{sub}" if sub else "")
        elif sub:
            key = f"{parent}.{sub}" if parent else sub
        else:
            key = ""
        full = ".".join(x for x in (part, key) if x)
        label = re.sub(r"\s+", " ", t[s:e]).strip(" *_|")
        body = raw[e:end]
        if lim is not None:
            body = " | ".join(c.strip() for c in body.split("|") if c.strip())
        body = body.strip()
        kind = "q" if (num or sub) else "part"
        out.append(StudentQuestion(label=label, key=full, text=body, kind=kind))
        if lim is not None and i + 1 < len(dedup) and dedup[i + 1][0] > lim:
            tail = raw[lim: dedup[i + 1][0]].strip()
            if tail:
                out.append(StudentQuestion(label="", key="", text=tail, kind="free"))
        elif lim is not None and i + 1 == len(dedup):
            tail = raw[lim:].strip()
            if tail:
                out.append(StudentQuestion(label="", key="", text=tail, kind="free"))
    pre = raw[: dedup[0][0]].strip()
    return pre, out


def _fix_bold_text_labels(text: str) -> str:
    return _BOLD_WITH_TEXT.sub(lambda m: f"**{m.group(1).rstrip()}** {m.group(2)}  ", text or "")


def split_marked(text: str) -> tuple[str, list[tuple[str, str]]]:
    """Correction d'annale → (préambule, [(clé, segment)]) d'après les numéros en gras."""
    text = _fix_bold_text_labels(text)
    pos: list[tuple[int, int, str]] = []
    part = ""
    parent = ""
    for m in _BOLD.finditer(text):
        lab = _parse_label(m.group(1))
        if not lab:
            continue
        pt, num, sub = lab
        if pt:
            part, parent = pt, ""
        if num:
            parent = num
            key = num + (f".{sub}" if sub else "")
        elif sub:
            key = f"{parent}.{sub}" if parent else sub
        else:
            continue  # « **Partie A** » seul : pas une réponse
        pos.append((m.start(), m.end(), ".".join(x for x in (part, key) if x)))
    out = []
    for i, (s, e, k) in enumerate(pos):
        end = pos[i + 1][0] if i + 1 < len(pos) else len(text)
        out.append((k, text[e:end].strip()))
    pre = text[: pos[0][0]] if pos else text
    return pre.strip(), out


def annale_pairs(enonce: str, correction: str) -> tuple[str, list[tuple[str, str, str]]]:
    """(préambule, [(clé, question, réponse)]) : clés présentes dans l'énoncé ET la
    correction, consignes seulement (pas les phrases d'énoncé numérotées)."""
    pre, sqs = split_student(enonce)
    _, ans = split_marked(correction)
    ad: dict[str, str] = {}
    for k, t in ans:
        ad.setdefault(k, t)
    out = []
    seen = set()
    for q in sqs:
        k, t = q.key, q.text
        if q.kind != "q" or not k or k in seen or k not in ad or not t or not ad[k]:
            continue
        if not is_instruction(t) and not _is_table_qcm(enonce, t):
            continue
        seen.add(k)
        out.append((k, t, ad[k]))
    return pre, out


def _is_table_qcm(enonce: str, row_text: str) -> bool:
    return bool(re.search(r"(?i)r[ée]ponse\s*a\b|\|\s*a\s*\|", enonce)) and len(row_text) > 3


# ─── Jetons : mots, nombres, formules (avec ou sans $, accents ou non) ──────

_ANGLE = re.compile(r"(\d+(?:[.,]\d+)?)\s*(?:\^\s*\{?\s*\\(?:circ|degree)\s*\}?|°|º)")
_TOK = re.compile(r"\\[A-Za-z]+|\d+(?:\.\d+)?|[^\W\d_]+|[-+*/=<>^_()\[\]!]")
_FUNC_CMDS = {"\\lim", "\\ln", "\\log", "\\exp", "\\sin", "\\cos", "\\tan", "\\min", "\\max", "\\sup", "\\inf",
              "\\arctan", "\\det"}
_SKIP_CMDS = {"\\text", "\\mathrm", "\\displaystyle", "\\left", "\\right", "\\limits", "\\begin", "\\end",
              "\\cases", "\\quad", "\\qquad", "\\cdot", "\\times", "\\dots", "\\ldots", "\\cdots", "\\textbf",
              "\\mbox", "\\hspace", "\\big", "\\Big", "\\array", "\\tag"}
_NOISE_TOK = {"*", "!", "_"}


_BAR = re.compile(r"\\(?:overline|bar)(?![a-zA-Z])")


def _prep(text: str) -> str:
    t = unicodedata.normalize("NFKC", text or "")
    t = _BAR.sub(r" \\cbar ", t)  # p(Ā) ≠ p(A) : la barre compte
    t = t.replace("**", " ")
    t = _HEADER.sub(" ", t)
    t = _ANGLE.sub(r"\1 degres ", t)
    t = exercise_match._base(t)
    t = t.replace("$", " ").replace("\\{", " ").replace("\\}", " ")
    t = re.sub(r"\\[()\[\]]", " ", t)
    t = re.sub(r"[{}|&]", " ", t)
    return t


def _num_canon(s: str) -> Optional[str]:
    try:
        v = float(s)
    except ValueError:
        return None
    return f"{v:.6g}"


def tokens(text: str) -> list[str]:
    """Jetons comparables : mots sans accents (minuscules), lettres seules (casse
    gardée : ce sont des variables), nombres canoniques (0,50 = 0.5), opérateurs
    et commandes LaTeX. Les $ et la mise en forme ne comptent pas."""
    out: list[str] = []
    for m in _TOK.finditer(_prep(text)):
        tok = m.group(0)
        c = tok[0]
        if c == "\\":
            if tok in _SKIP_CMDS:
                continue
            out.append(tok[1:] if tok in _FUNC_CMDS else tok)
        elif c.isdigit():
            out.append(_num_canon(tok) or tok)
        elif c.isalpha():
            a = unicodedata.normalize("NFKD", tok).encode("ascii", "ignore").decode()
            if not a:
                continue
            out.append(a if len(a) == 1 else a.lower())
        elif tok not in _NOISE_TOK:
            out.append(tok)
    return out


def _is_num(tok: str) -> bool:
    return tok[:1].isdigit()


def _sig(tok: str) -> bool:
    """Nombre « donnée » : décimal ou entier > 10 (pas 2, 3, 10…)."""
    try:
        v = float(tok)
    except ValueError:
        return False
    return v != int(v) or abs(v) > 10


def _formula_tok(tok: str) -> bool:
    return len(tok) == 1 or tok[0] == "\\" or _is_num(tok)


_STOP = set("""
les des une un le la et en du de dans pour par que qui sur au aux est sont on
tout tous toute toutes son ses sa leur leurs avec cette ces ce cet il elle ils
pas plus ou soit soient alors puis tel telle tels telles donc ainsi comme
entre lorsque quand chaque meme aussi ici celle celui ceux qu
""".split())


def content_words(text: str) -> list[str]:
    return [w for w in tokens(text) if len(w) >= 3 and w.isalpha() and w not in _STOP]


_SCI = re.compile(r"(\d+(?:\.\d+)?)\s*(?:\\times|\\cdot|x|\*|\.)?\s*10\s*\^\s*\{?\s*([-−]?\s*\d+)\s*\}?")
_SCI_OCR = re.compile(r"(\d+(?:\.\d+)?)\s*\.\s*10\s*([-−]\d+)\b")


def numbers(text: str) -> set[str]:
    """Valeurs numériques canoniques (1,5·10⁻² = 0,015 ; 0,50 = 0,5)."""
    t = exercise_match._base(_HEADER.sub(" ", (text or "").replace("**", " ")))
    t = _ANGLE.sub(r"\1 ", t)
    t = exercise_match._strip_markers(t)
    out: set[str] = set()

    def sci(m: re.Match) -> str:
        try:
            v = float(m.group(1)) * 10 ** int(m.group(2).replace("−", "-").replace(" ", ""))
        except (ValueError, OverflowError):
            return " "
        out.add(f"{v:.6g}")
        return " "

    t = _SCI.sub(sci, t)
    t = _SCI_OCR.sub(sci, t)
    t = re.sub(r"[_^]\s*\{[^{}]*\}|[_^]\s*\w", " ", t)  # indices et exposants restants (x_1, e^{2x})
    for m in re.finditer(r"(?<![\w.])\d+(?:\.\d+)?", t):
        c = _num_canon(m.group(0))
        if c is not None:
            out.add(c)
    return out


def significant(nums: Iterable[str]) -> set[str]:
    return {n for n in nums if _sig(n)}


SHINGLE_N = 5  # suites de jetons pour mesurer ce qui est propre à un exercice


def _shingles(toks: list[str], n: int = SHINGLE_N) -> set[str]:
    if len(toks) < n:
        return {" ".join(toks)} if toks else set()
    return {" ".join(toks[i:i + n]) for i in range(len(toks) - n + 1)}


# ─── Index ──────────────────────────────────────────────────────────────────

_PC_ALIASES = ("pc", "physique", "chimie")


def canon_matiere(m: str) -> str:
    m = (m or "").strip().lower()
    return "pc" if m in _PC_ALIASES else m


COVER_N = 4  # une suite de 4 jetons de l'élève présente dans l'annale « couvre » ses jetons


@dataclass
class BankQuestion:
    exo: dict
    key: str
    question: str
    answer: str
    qtype: str
    toks: list
    words: Counter
    seg: int                     # rang du segment dans l'exercice
    order: int                   # rang parmi les questions de l'exercice
    q_sig: frozenset             # nombres « données » de la question
    a_sig: frozenset             # … de la réponse
    vec: dict = field(default_factory=dict)
    no_answer: bool = False      # SVT vérifiée sans réponse au corrigé : badge seulement


@dataclass
class BankExercise:
    exo: dict
    toks: list                   # jetons de tout l'énoncé, segment par segment
    seg_of: list                 # segment de chaque jeton (-1 : préambule)
    grams: dict                  # suite de COVER_N jetons → positions
    ctx3: dict                   # suite de 3 jetons → positions (retrouver la valeur d'origine)
    shingles: frozenset
    chapitre: str = ""
    questions: list = field(default_factory=list)
    seg_question: dict = field(default_factory=dict)  # segment → BankQuestion


def _segments_of(text: str) -> list[tuple[int, str]]:
    pre, sqs = split_student(text)
    out = [(-1, pre)] if pre else []
    out += [(i, q.text) for i, q in enumerate(sqs)]
    return out


class QuestionBank:
    """Couples (question d'annale, réponse du corrigé) des exercices validés avec correction."""

    def __init__(self, exercises: Iterable[dict]):
        self.exercises: list[BankExercise] = []
        self.items: list[BankQuestion] = []
        df: Counter = Counter()
        wdf: Counter = Counter()
        for e in exercises:
            if not e.get("validated_by_admin"):
                continue
            m = canon_matiere(e.get("matiere_id") or "")
            # SVT vérifiée, et PC vérifiée contre son PDF sans corrigé vérifié
            # (pc_sujets.py) : reconnue (badge), aucune réponse servie.
            no_answer = m == "svt" or (m == "pc" and bool(e.get("verifie_pdf"))
                                       and not (e.get("correction") or "").strip())
            if m not in ("math", "pc") and not (no_answer and e.get("verifie_pdf")):
                continue
            enonce = e.get("ennonce_complet") or ""
            corr = e.get("correction") or ""
            if not enonce.strip() or (not no_answer and not corr.strip()) or e.get("is_skeleton"):
                continue
            _, sqs = split_student(enonce)
            if no_answer:
                # SVT vérifiée : toutes ses questions entrent (badge) ; la réponse
                # vient du corrigé (content/svt_corriges) quand il en a une.
                ad: dict[str, str] = {}
                for k, t in (split_marked(corr)[1] if corr.strip() else []):
                    ad.setdefault(k, t)
                def _answer(k: str) -> str:
                    # Question à sous-questions que le sujet ne découpe pas
                    # (« 2-À quelle date : a- … b- … ») : réponses des sous-questions.
                    if ad.get(k):
                        return ad[k]
                    subs = [(c, t) for c, t in ad.items() if c.startswith(k + ".") and t]
                    if not subs or any(q2.key in dict(subs) for q2 in sqs):
                        return ""
                    return "\n\n".join(f"**{c[len(k) + 1:]})** {t}" for c, t in subs)
                pairs = [(q.key, q.text, _answer(q.key)) for q in sqs
                         if q.kind == "q" and q.key and q.text.strip()]
            else:
                _pre, pairs = annale_pairs(enonce, corr)
            if not pairs:
                continue
            toks: list[str] = []
            seg_of: list[int] = []
            shing: set[str] = set()
            for si, txt in _segments_of(enonce):
                tk = tokens(txt)
                toks += tk
                seg_of += [si] * len(tk)
                shing |= _shingles(tk)
            grams: dict = defaultdict(list)
            ctx3: dict = defaultdict(list)
            for i in range(len(toks)):
                if i + COVER_N <= len(toks) and seg_of[i] == seg_of[i + COVER_N - 1]:
                    grams[" ".join(toks[i:i + COVER_N])].append(i)
                if i + 3 <= len(toks) and seg_of[i] == seg_of[i + 2]:
                    ctx3[" ".join(toks[i:i + 3])].append(i)
            be = BankExercise(exo=e, toks=toks, seg_of=seg_of, grams=dict(grams), ctx3=dict(ctx3),
                              shingles=frozenset(shing), chapitre=chapter_of(e))
            seg_by_key = {q.key: i for i, q in enumerate(sqs) if q.kind == "q"}
            for order, (key, q, a) in enumerate(pairs):
                words = Counter(content_words(q))
                item = BankQuestion(
                    exo=e, key=key, question=q, answer=a, qtype=question_type(q), toks=tokens(q), words=words,
                    seg=seg_by_key.get(key, -2), order=order, q_sig=frozenset(significant(numbers(q))),
                    a_sig=frozenset(significant(numbers(a))), no_answer=no_answer and not a.strip(),
                )
                be.questions.append(item)
                be.seg_question[item.seg] = item
                self.items.append(item)
                wdf.update(words.keys())
            self.exercises.append(be)
        # Sujets repris (C et D, ou une autre année, même texte) : un seul « sujet »
        # pour mesurer ce qui est propre à un exercice.
        self.group = self._groups()
        gsh: dict[int, set] = defaultdict(set)
        self.members: dict[int, list[dict]] = defaultdict(list)
        for be in self.exercises:
            gsh[self.group[id(be.exo)]] |= be.shingles
            self.members[self.group[id(be.exo)]].append(be.exo)
        for sh in gsh.values():
            df.update(sh)
        self.group_shingles = dict(gsh)
        self.df = df
        n = max(1, len(self.items))
        self.idf = {w: math.log((1 + n) / (1 + k)) + 1.0 for w, k in wdf.items()}
        self._by_word: dict[str, list[BankQuestion]] = defaultdict(list)
        self._few_words = [it for it in self.items if len(it.words) < 2]
        for it in self.items:
            it.vec = self._weigh(it.words)
            for w in it.words:
                self._by_word[w].append(it)
        self._by_exo = {id(be.exo): be for be in self.exercises}

    def _groups(self) -> dict[int, int]:
        """Exercices quasi identiques (Jaccard des suites ≥ 0,5) : même groupe."""
        parent = list(range(len(self.exercises)))

        def find(i: int) -> int:
            while parent[i] != i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i

        inv: dict[str, list[int]] = defaultdict(list)
        for i, be in enumerate(self.exercises):
            for sh in be.shingles:
                inv[sh].append(i)
        shared: Counter = Counter()
        for lst in inv.values():
            if 1 < len(lst) <= 8:
                for x in range(len(lst)):
                    for y in range(x + 1, len(lst)):
                        shared[(lst[x], lst[y])] += 1
        for (i, j), k in shared.items():
            a, b = self.exercises[i].shingles, self.exercises[j].shingles
            if k * 3 >= min(len(a), len(b)) and _jaccard(a, b) >= 0.5:
                parent[find(i)] = find(j)
        return {id(be.exo): find(i) for i, be in enumerate(self.exercises)}

    def same_group(self, a: dict, b: dict) -> bool:
        return self.group.get(id(a)) == self.group.get(id(b))

    def _weigh(self, c: Counter) -> dict:
        v = {w: (1 + math.log(k)) * self.idf.get(w, 1.0) for w, k in c.items()}
        norm = math.sqrt(sum(x * x for x in v.values())) or 1.0
        return {w: x / norm for w, x in v.items()}

    def cosine(self, a: dict, b: dict) -> float:
        if len(a) > len(b):
            a, b = b, a
        return sum(x * b.get(w, 0.0) for w, x in a.items())

    def exercise_of(self, it: BankQuestion) -> BankExercise:
        return self._by_exo[id(it.exo)]

    def rare(self, shingle: str, gone: Optional[list] = None) -> bool:
        """Suite propre à un seul sujet. ``gone`` : jeux de suites des sujets retirés
        (``exclude_ids``), comme si la banque était construite sans eux."""
        k = self.df.get(shingle, 0)
        if gone:
            k -= sum(1 for g in gone if shingle in g)
        return 0 < k <= RARE_DF

    def excluded_groups(self, excl: set) -> list:
        """Suites des sujets dont tous les exercices sont exclus."""
        out = []
        for g, mem in self.members.items():
            if all(e.get("id") in excl for e in mem):
                out.append(self.group_shingles[g])
        return out


# ─── Reconnaissance ─────────────────────────────────────────────────────────

# Seuils (mesurés : scripts/questions_offline.py --eval, voir docs/questions-du-bac.md)
QUESTION_PREFILTER = 0.75   # cosinus des mots de contenu (tri rapide)
QUESTION_MIN = 0.90         # ressemblance des jetons de la question (SequenceMatcher)
RARE_DF = 1                 # suite « propre » : présente dans un seul sujet (C et D d'un même sujet = 1)
EVIDENCE_MIN = 1            # suites propres à l'exercice exigées dans le contexte fourni par l'élève…
EVIDENCE_DATA = 1           # … ou suites propres contenant une donnée chiffrée dans la question même…
EVIDENCE_QUESTION = 10      # … ou suites propres dans la question même (longue question particulière)
MAX_CHANGED = 2             # données chiffrées changées tolérées (les questions qui en dépendent sont refusées)
MAX_EXTRA_WORDS = 3         # mots de l'élève absents de l'annale tolérés (+ 8 % du texte)
EXTRA_WORDS_REL = 0.08
SAME_ANSWER = 0.6           # deux réponses sont « la même » au-delà de ce Jaccard
SAFE_TYPES = ("definir", "nommer", "equation")  # ne dépendent pas d'une formule du préambule


def _jaccard(a, b) -> float:
    a, b = set(a), set(b)
    if not a and not b:
        return 1.0
    return len(a & b) / max(1, len(a | b))


def _same_answer(a: str, b: str) -> bool:
    if a.strip() == b.strip():
        return True
    ta, tb = tokens(a), tokens(b)
    return _jaccard(_shingles(ta), _shingles(tb)) >= SAME_ANSWER or _jaccard(ta, tb) >= 0.8


def _items_same_answer(a: "BankQuestion", b: "BankQuestion") -> bool:
    """Deux questions de la banque ont-elles la même réponse ? Sans corrigé (SVT),
    seule la question elle-même : deux exercices différents ne se confondent pas."""
    if a.no_answer or b.no_answer:
        return a is b
    return _same_answer(a.answer, b.answer)


def same_question(a: list[str], b: list[str]) -> float:
    """Ressemblance de deux questions (0 si un nombre, une lettre ou une formule diffère)."""
    if not a or not b:
        return 0.0
    sm = SequenceMatcher(None, a, b, autojunk=False)
    diff_words = 0
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            continue
        for tok in a[i1:i2] + b[j1:j2]:
            if _formula_tok(tok) or tok in "-+=<>^()[]/":
                return 0.0
            diff_words += 1
    if diff_words > max(1, 0.08 * max(len(a), len(b))):
        return 0.0
    return sm.ratio()


@dataclass
class _Student:
    segs: list            # [(rang, StudentQuestion|None, jetons)]
    toks: list
    seg_of: list
    shingles: frozenset


def _student(text: str) -> tuple[list[StudentQuestion], _Student]:
    pre, sqs = split_student(text)
    segs = []
    toks: list[str] = []
    seg_of: list[int] = []
    shing: set[str] = set()
    if pre:
        tk = tokens(pre)
        segs.append((-1, None, tk))
        toks += tk
        seg_of += [-1] * len(tk)
        shing |= _shingles(tk)
    for i, q in enumerate(sqs):
        tk = tokens(q.text)
        segs.append((i, q, tk))
        toks += tk
        seg_of += [i] * len(tk)
        shing |= _shingles(tk)
    return sqs, _Student(segs=segs, toks=toks, seg_of=seg_of, shingles=frozenset(shing))


@dataclass
class _ExoFit:
    ok: bool
    evidence: int = 0
    extra_words: int = 0
    tainted: frozenset = frozenset()   # clés refusées (dépendent d'une donnée changée)
    changes: int = 0
    by_seg: dict = field(default_factory=dict)
    old_values: frozenset = frozenset()  # valeurs de l'annale remplacées par l'élève  # segment de l'élève → [suites propres, dont avec donnée]


def _evidence(bank: QuestionBank, be: BankExercise, st: _Student, gone=None) -> dict:
    """Suites de 3 jetons propres à l'exercice (présentes dans ≤ RARE_DF exercices),
    par segment de l'élève : {segment: (toutes, avec une donnée chiffrée)}."""
    out: dict[int, list[int]] = {}
    for si, _sq, tk in st.segs:
        a = d = 0
        for s in _shingles(tk):
            if s in be.shingles and bank.rare(s, gone):
                a += 1
                if any(_sig(x) for x in s.split(" ")):
                    d += 1
        out[si] = [a, d]
    return out


def _fit_exercise(bank: QuestionBank, be: BankExercise, st: _Student, gone=None) -> _ExoFit:
    """Le texte de l'élève vient-il de cet exercice ? Données changées → questions refusées."""
    ev = _evidence(bank, be, st, gone)
    total = sum(a for a, _ in ev.values())
    if total < 2:
        return _ExoFit(False, total)
    toks, seg_of = st.toks, st.seg_of
    n = len(toks)
    sm = SequenceMatcher(None, toks, be.toks, autojunk=False)
    blocks = [b for b in sm.get_matching_blocks() if b.size >= 3 or (b.size and b.size == n)]
    covered = [False] * n
    for b in blocks:
        for k in range(b.a, b.a + b.size):
            covered[k] = True
    # segment court (< 3 jetons) présent tel quel
    for si in set(seg_of):
        idx = [k for k in range(n) if seg_of[k] == si]
        if idx and len(idx) < 3 and _contains(be.toks, toks[idx[0]: idx[-1] + 1]):
            for k in idx:
                covered[k] = True
    extra_words = 0
    words_total = 0
    runs: list[list[int]] = []
    for k in range(n):
        tok = toks[k]
        if len(tok) >= 3 and tok.isalpha():
            words_total += 1
        if covered[k]:
            continue
        if runs and runs[-1][-1] == k - 1 and seg_of[k] == seg_of[k - 1]:
            runs[-1].append(k)
        else:
            runs.append([k])
    changes: list[tuple[list[int], int, Optional[list[str]]]] = []
    for r in runs:
        rt = [toks[k] for k in r]
        if not any(_formula_tok(t) for t in rt):
            extra_words += sum(1 for t in rt if len(t) >= 3 and t not in _STOP)
            continue
        # endroit dans l'annale : entre le bloc qui précède et celui qui suit
        prev = max((b for b in blocks if b.a + b.size <= r[0]), key=lambda b: b.a, default=None)
        nxt = min((b for b in blocks if b.a > r[-1]), key=lambda b: b.a, default=None)
        lo = prev.b + prev.size if prev else 0
        hi = nxt.b if nxt else len(be.toks)
        gap = be.toks[lo:hi] if 0 <= hi - lo <= len(r) + 4 else None
        pos = lo if prev else (hi if nxt else -1)
        changes.append((r, pos, gap))
        extra_words += sum(1 for t in rt if len(t) >= 3 and t.isalpha() and t not in _STOP)
    if extra_words > MAX_EXTRA_WORDS + EXTRA_WORDS_REL * words_total:
        return _ExoFit(False, total, extra_words)
    if len(changes) > MAX_CHANGED:
        return _ExoFit(False, total, extra_words, changes=len(changes))
    tainted: set[str] = set()
    for r, pos, gap in changes:
        tainted |= _taint(be, [toks[k] for k in r], pos, gap)
    seen_pre, missing_pre = _preamble_cover(be, blocks)
    if seen_pre >= 5 and missing_pre > MAX_EXTRA_WORDS:
        # Préambule de l'élève = début seulement de celui de l'annale (autre
        # sujet qui commence pareil) : une question sans donnée propre
        # (« Déterminer le centre de cette rotation ») ne se rattache pas.
        tainted |= {it.key for it in be.questions if not it.q_sig}
    if changes or extra_words or missing_pre > MAX_EXTRA_WORDS:
        # Une figure dépend de toutes les données : texte en plus, donnée
        # changée ou préambule de l'annale absent, la figure de l'annale
        # n'est pas forcément celle de l'élève.
        tainted |= {it.key for it in be.questions if it.qtype == "tracer"}
    old_values = frozenset(
        re.sub(r"\{,\}", ",", t) for _r, _p, gap in changes for t in (gap or [])
        if any(ch.isdigit() for ch in t)
    )
    return _ExoFit(True, total, extra_words, frozenset(tainted), len(changes), ev, old_values)


def _preamble_cover(be: BankExercise, blocks) -> tuple[int, int]:
    """Mots du préambule de l'annale (avant la 1re question) retrouvés / absents
    dans le texte de l'élève."""
    seen = [False] * len(be.toks)
    for bl in blocks:
        for k in range(bl.b, bl.b + bl.size):
            seen[k] = True
    got = miss = 0
    for k, t in enumerate(be.toks):
        if be.seg_of[k] == -1 and len(t) >= 3 and t.isalpha() and t not in _STOP:
            if seen[k]:
                got += 1
            else:
                miss += 1
    return got, miss


def _contains(hay: list[str], needle: list[str]) -> bool:
    if not needle:
        return True
    m = len(needle)
    first = needle[0]
    for i in range(len(hay) - m + 1):
        if hay[i] == first and hay[i:i + m] == needle:
            return True
    return False


def _taint(be: BankExercise, new: list[str], pos: int, gap: Optional[list[str]]) -> set[str]:
    """Questions qui dépendent d'une donnée changée : ``new`` (jetons de l'élève)
    remplace ``gap`` (jetons de l'annale, None si inconnu) à la position ``pos``."""
    new_vals = {t for t in new if _sig(t)}
    seg = be.seg_of[min(pos, len(be.seg_of) - 1)] if 0 <= pos and be.seg_of else None
    orig = {t for t in (gap or []) if _sig(t)}
    formula = gap is None or any(_formula_tok(t) and not _sig(t) for t in gap + new) or not (orig or new_vals)
    qs = be.questions
    start_item = be.seg_question.get(seg) if seg is not None else None
    out: set[str] = set()
    if start_item is not None:
        out.add(start_item.key)
    if formula:
        # Formule ou petit entier changé, ou valeur d'origine inconnue : tout ce
        # qui suit en dépend peut-être, sauf définitions, noms et équations.
        if start_item is not None:
            after = start_item.order
        elif seg is None or seg < 0:
            after = -1
        else:
            after = _order_after(be, seg)
        for it in qs:
            if it.order >= after and not (it.qtype in SAFE_TYPES and not it.a_sig):
                out.add(it.key)
        return out
    # Valeur changée : la question qui la contient, celles dont la question ou la
    # réponse l'utilise, puis de proche en proche celles qui utilisent ces résultats.
    taint = set(orig) | new_vals
    if start_item is not None:
        taint |= start_item.a_sig
    prev_tainted = False
    for it in qs:
        hit = bool((it.a_sig | it.q_sig) & taint) or it.key in out
        if not hit and prev_tainted and it.qtype == "deduire":
            hit = True
        if hit:
            out.add(it.key)
            taint |= it.a_sig
        prev_tainted = hit
    return out


def _order_after(be: BankExercise, seg: int) -> int:
    """Rang de la première question après le segment ``seg`` (en-tête de partie)."""
    for it in be.questions:
        if it.seg > seg:
            return it.order
    return len(be.questions)


def _enough_context(fit: _ExoFit, si: int) -> bool:
    """Assez de texte propre à l'exercice : dans le contexte fourni (préambule,
    autres questions), ou des données chiffrées propres dans la question même,
    ou une question longue et très particulière (QCM)."""
    ctx = sum(a for s, (a, _d) in fit.by_seg.items() if s != si)
    a, d = fit.by_seg.get(si, [0, 0])
    return ctx >= EVIDENCE_MIN or d >= EVIDENCE_DATA or a >= EVIDENCE_QUESTION


@dataclass
class Candidate:
    item: BankQuestion
    score: float
    fit: _ExoFit


def _candidates_for(bank: QuestionBank, sq_toks: list[str], pool_ids: set) -> list[tuple[BankQuestion, float]]:
    words = Counter(w for w in sq_toks if len(w) >= 3 and w.isalpha() and w not in _STOP)
    if len(words) < 2:
        # question presque sans mots (« Pour tout n, on a v_n = … ») : comparaison directe
        out = []
        for it in bank._few_words:
            if id(it.exo) in pool_ids:
                s = same_question(sq_toks, it.toks)
                if s >= QUESTION_MIN:
                    out.append((it, s))
        if not words:
            return out
        seen_few = {id(it) for it, _ in out}
    else:
        out, seen_few = [], set()
    vec = bank._weigh(words)
    seen: set[int] = set(seen_few)
    for w in words:
        for it in bank._by_word.get(w, ()):
            if id(it) in seen or id(it.exo) not in pool_ids:
                continue
            seen.add(id(it))
            if bank.cosine(vec, it.vec) < QUESTION_PREFILTER:
                continue
            s = same_question(sq_toks, it.toks)
            if s >= QUESTION_MIN:
                out.append((it, s))
    return out


def _key_fits(key: str, skey: str) -> bool:
    return bool(skey) and (key == skey or key.endswith("." + skey))


def _pick(cands: list[Candidate], bank: QuestionBank, skey: str = "") -> Optional[Candidate]:
    if not cands:
        return None
    # Même texte pour deux questions d'un exercice (QCM…) : le numéro de l'élève départage.
    by_exo: dict[int, list[Candidate]] = defaultdict(list)
    for c in cands:
        by_exo[id(c.item.exo)].append(c)
    kept: list[Candidate] = []
    for lst in by_exo.values():
        if len(lst) > 1 and any(not _items_same_answer(lst[0].item, c.item) for c in lst[1:]):
            lst = [c for c in lst if _key_fits(c.item.key, skey)]
            if len(lst) != 1:
                continue
        kept.extend(lst)
    cands = kept
    if not cands:
        return None
    cands.sort(key=lambda c: (-c.fit.evidence, c.fit.extra_words, -c.score,
                              c.item.exo.get("correction_officielle") is False, -_int(c.item.exo.get("annee"))))
    best = cands[0]
    for c in cands[1:]:
        if c.item.exo is best.item.exo or _items_same_answer(best.item, c.item):
            continue
        if bank.same_group(best.item.exo, c.item.exo):
            continue  # même sujet (C et D, ou repris) : on garde le meilleur
        if c.fit.evidence * 2 > best.fit.evidence:
            return None  # deux exercices différents conviennent : on ne choisit pas
    # Préférer le corrigé officiel d'un même sujet à contexte égal.
    for c in cands[1:]:
        if (c.fit.evidence == best.fit.evidence and best.item.exo.get("correction_officielle") is False
                and c.item.exo.get("correction_officielle") is not False
                and _items_same_answer(best.item, c.item)):
            return c
    return best


def _int(x) -> int:
    try:
        return int(x)
    except (TypeError, ValueError):
        return 0


def _session(s) -> str:
    s = strip_accents(str(s or ""))
    return "complementaire" if s.startswith("c") or s == "sc" else "normale"


# ─── Chapitres ──────────────────────────────────────────────────────────────

def chapter_of(e: dict) -> str:
    """Chapitre d'un exercice : champ chapitre (ou 1er de chapitres), sinon le lexique."""
    c = (e.get("chapitre") or "").strip()
    if not c and e.get("chapitres"):
        c = str(e["chapitres"][0]).strip()
    if c:
        return c
    return detect_chapter(e.get("ennonce_complet") or "", canon_matiere(e.get("matiere_id") or ""))


def detect_chapter(text: str, matiere: Optional[str]) -> str:
    """Chapitre d'un texte sans IA : lexique des maths, mots-clés des notions de PC."""
    best = ("", 0.0)
    if matiere in (None, "math"):
        try:
            import chapter_lexicon
            r = chapter_lexicon.best_math_chapter(text)
            if r and r[0][0]:
                best = (r[0][0], r[0][1] * 10)
        except Exception:  # noqa: BLE001
            pass
    if matiere in (None, "pc"):
        try:
            sys.path.insert(0, str(_ROOT / "content")) if str(_ROOT / "content") not in sys.path else None
            import pc_chapitres
            low = (text or "").lower()
            for chap, notions in pc_chapitres.CHAPITRES.items():
                hits = len(pc_chapitres.detect(low, notions))
                if hits and hits > best[1] / 3 and (matiere == "pc" or hits >= 2):
                    if hits * 3 > best[1]:
                        best = (chap, hits * 3)
        except Exception:  # noqa: BLE001
            pass
    return best[0]


# ─── Entrée principale ──────────────────────────────────────────────────────

_FORMULA_DIGITS = re.compile(r"(?<=[A-Za-z)\]])[0-9]+|[_^]\{?[0-9+\-]+\}?")
_ANSWER_VALUE = re.compile(
    r"[0-9]\s*(?:[.,]|\{,\})\s*[0-9]|[0-9]{2,}|[=<>×*/+]\s*-?\s*[0-9]|[0-9]\s*(?:[×*/+]|\\times|\\cdot)|\\d?frac\s*\{\s*-?[0-9]|\}\s*\{\s*[0-9]"
)


def _numeric_answer(answer: str) -> bool:
    """La réponse contient-elle une valeur chiffrée (hors indices de formules
    chimiques comme H2O, CO_2, x^2) ? Une telle réponse dépend des données."""
    a = re.sub(r"\\ce\{[^}]*\}", " ", answer or "")
    a = _FORMULA_DIGITS.sub(" ", a)
    # Une valeur : nombre à virgule, à 2 chiffres ou plus, ou pris dans un calcul
    # (=, ×, /, puissance de 10). « 4 atomes de carbone » n'en est pas une.
    return bool(_ANSWER_VALUE.search(a))


def _mentions(answer: str, values) -> bool:
    """Une valeur de l'annale changée par l'élève figure-t-elle dans la réponse ?"""
    a = re.sub(r"\{,\}", ",", answer or "")
    for v in values:
        for num in re.findall(r"[0-9]+(?:[.,][0-9]+)?", v):
            if re.search(r"(?<![0-9.,])" + re.escape(num) + r"(?![0-9])", a):
                return True
    return False


def match_questions(
    text: str,
    filiere: str,
    matiere: Optional[str] = None,
    exclude_ids: Iterable[str] = (),
    *,
    bank: Optional[QuestionBank] = None,
    visible: Optional[Callable[[dict], bool]] = None,
) -> dict:
    """Texte de l'élève → {questions: [{label, key, type, match, tombee}], definitions, chapitre, methode, principes}.

    ``tombee`` : où la question est déjà tombée (annale, année, session, série,
    exercice, question, donnees_identiques), sans réponse ; présent aussi quand
    la réponse n'est pas servie (donnée changée et réponse chiffrée). ``None``
    si la question n'est pas reconnue.

    ``visible(exo)`` : règle de visibilité (chapitre publié…) ; par défaut tout
    exercice de la banque est visible. ``bank`` : index (par défaut celui de
    ``set_default_bank``). ``exclude_ids`` retire aussi les définitions tirées
    de ces exercices."""
    f = (filiere or "").strip().upper()
    b = bank or _default["bank"]
    excl = set(exclude_ids or ())
    m = canon_matiere(matiere) if matiere else None
    pool_ids: set[int] = set()
    if b is not None:
        for be in b.exercises:
            e = be.exo
            if (e.get("filiere_id") or "").upper() != f:
                continue
            if m and canon_matiere(e.get("matiere_id") or "") != m:
                continue
            if e.get("id") in excl:
                continue
            if visible is not None and not visible(e):
                continue
            pool_ids.add(id(e))
    sqs, st = _student(text)
    gone = b.excluded_groups(excl) if (b is not None and excl) else None
    fits: dict[int, _ExoFit] = {}
    out = []
    chapters: Counter = Counter()
    for si, sq, tk in st.segs:
        if sq is None or sq.kind == "free":
            continue
        qtype = question_type_matiere(sq.text, m) if m == "svt" else question_type(sq.text)
        match = None
        tombee = None
        if b is not None and pool_ids and sq.kind == "q":
            cands: list[Candidate] = []
            for it, score in _candidates_for(b, tk, pool_ids):
                be = b.exercise_of(it)
                fit = fits.get(id(be))
                if fit is None:
                    fit = fits[id(be)] = _fit_exercise(b, be, st, gone)
                if not fit.ok or it.key in fit.tainted or not _enough_context(fit, si):
                    continue
                cands.append(Candidate(it, round(score, 3), fit))
            best = _pick(cands, b, sq.key)
            if best is not None:
                # Où la question est tombée (sans la réponse) : sert au badge
                # « tombée au bac », même quand la réponse n'est pas servie.
                e = best.item.exo
                tombee = {
                    "id": e.get("id"),
                    "key": best.item.key,
                    "annee": _int(e.get("annee")) or None,
                    "session": _session(e.get("session")),
                    "serie": (e.get("filiere_id") or "").upper(),
                    "exercice_numero": e.get("exercice_numero"),
                    "donnees_identiques": best.fit.changes == 0,
                }
                if e.get("exercice_titre"):
                    tombee["exercice_titre"] = e["exercice_titre"]  # « QROC », « Exercice 1 des compétences… »
            if best is not None and best.item.no_answer:
                # SVT : énoncé vérifié, pas de corrigé. Le badge seulement.
                chapters[b.exercise_of(best.item).chapitre] += 1
                best = None
            if best is not None and best.fit.changes and (
                _numeric_answer(best.item.answer)
                or _mentions(best.item.answer, best.fit.old_values)
            ):
                # Donnée de l'élève différente de l'annale : une réponse chiffrée
                # de l'annale serait fausse pour lui. On ne la sert pas ; l'IA
                # rédige au style du correcteur avec ses données.
                best = None
            if best is not None:
                e = best.item.exo
                chapters[b.exercise_of(best.item).chapitre] += 1
                match = {
                    "id": e.get("id"),
                    "key": best.item.key,
                    "annee": _int(e.get("annee")) or None,
                    "session": _session(e.get("session")),
                    "serie": (e.get("filiere_id") or "").upper(),
                    "exercice_numero": e.get("exercice_numero"),
                    "question": best.item.question,
                    "answer": best.item.answer,
                    "officielle": e.get("correction_officielle") is not False,
                    "score": best.score,
                    "donnees_identiques": best.fit.changes == 0,
                }
        out.append({"label": sq.label, "key": sq.key, "type": qtype, "match": match, "tombee": tombee})
    chapitre = chapters.most_common(1)[0][0] if chapters else detect_chapter(text, m)
    types = [q["type"] for q in out]
    if m == "svt":
        # Définitions tirées des corrigés de maths et de PC : pas pour la SVT. La
        # méthode est celle des corrigés de SVT (docs/habitudes-correcteurs.md).
        return {"questions": out, "definitions": [], "chapitre": chapitre or None,
                "methode": methode_lines(types, chapitre, m), "principes": principes(m)}
    defs = [
        {"concept": d["concept"], "definition": d["definition"], "source": d["source"],
         "officielle": bool(d["officielle"])}
        for d in find_definitions(text, exclude=excl)
    ]
    return {"questions": out, "definitions": defs, "chapitre": chapitre or None,
            "methode": methode_lines(types, chapitre, m, texte=text), "principes": principes(m)}


# ─── Index partagé (serveur) ────────────────────────────────────────────────

_default: dict = {"bank": None}
_cache_lock = threading.Lock()
_cache: dict = {"key": None, "bank": None}


def set_default_bank(bank: Optional[QuestionBank]) -> None:
    _default["bank"] = bank


def get_bank(store) -> QuestionBank:
    """Banque mise en cache tant que json_bac.json et les sujets vérifiés (SVT, PC)
    n'ont pas changé. La SVT de json_bac.json (non vérifiée) n'y entre jamais ; la
    PC des épreuves de pc_sujets.py y est remplacée par les énoncés vérifiés."""
    import pc_sujets
    import svt_sujets

    path = store.json_path
    key = (str(path), path.stat().st_mtime_ns if path.exists() else 0, svt_sujets.signature(),
           pc_sujets.signature())
    with _cache_lock:
        if _cache["key"] != key or _cache["bank"] is None:
            _cache["bank"] = QuestionBank(pc_sujets.with_verified_pc(svt_sujets.with_verified_svt(store.load())))
            _cache["key"] = key
        return _cache["bank"]


# ─── Exercices de content/ (hors ligne, tests, mesures) ─────────────────────

_ID_RX = re.compile(r"^bac-([cd])-(\d{4})-(s[nc])-(math|pc|svt)-ex(\d+)$")
_NON_OFFICIEL_RX = re.compile(r"non officiel|sans corrig[ée] officiel", re.I)


def non_official(eid: str, note: str = "", correction: str = "", module: str = "") -> bool:
    """D 2026, C 2023 session normale et tout exercice marqué non officiel."""
    m = _ID_RX.match(eid)
    if m:
        fil, an, sess = m.group(1), int(m.group(2)), m.group(3)
        if (fil == "d" and an == 2026) or (fil == "c" and an == 2023 and sess == "sn"):
            return True
    if module == "pc_corriges_bacup":
        return True
    return bool(_NON_OFFICIEL_RX.search(note or "") or _NON_OFFICIEL_RX.search((correction or "")[:400]))


_SKIP_MODULES = ("definitions_bac", "methode_correcteur")


def load_content_exercises(content_dir: Optional[Path] = None) -> list[dict]:
    """Toutes les corrections de content/ au format de json_bac.json, traitées
    comme validées (correction_officielle False pour les corrigés non officiels).
    Le chapitre vient des ENONCES de content/ (tous modules confondus)."""
    import importlib

    d = Path(content_dir or (_ROOT / "content")).resolve()
    for p in (str(d), str(d.parent)):
        if p not in sys.path:
            sys.path.insert(0, p)
    mods = []
    all_enonces: dict[str, dict] = {}
    for f in sorted(d.glob("*.py")):
        if f.stem.startswith("_") or f.stem in _SKIP_MODULES:
            continue
        try:
            mod = importlib.import_module(f.stem)
        except Exception:  # noqa: BLE001 - un module cassé ne bloque pas les autres
            continue
        mods.append((f.stem, mod))
        en = getattr(mod, "ENONCES", None)
        if isinstance(en, dict):
            for eid, v in en.items():
                if isinstance(v, dict):
                    cur = all_enonces.setdefault(eid, {})
                    for k in ("chapitre", "chapitres", "enonce"):
                        if v.get(k) and not cur.get(k):
                            cur[k] = v[k]
    rows: dict[str, dict] = {}
    for stem, mod in mods:
        corr = getattr(mod, "CORRECTIONS", None)
        enon = getattr(mod, "ENONCES", None) or {}
        if not isinstance(corr, dict):
            continue
        for eid, v in corr.items():
            if not isinstance(v, dict):
                continue
            m = _ID_RX.match(eid)
            if not m:
                continue
            en = enon.get(eid) or {}
            ga = all_enonces.get(eid) or {}
            enonce = v.get("enonce") or en.get("enonce") or ga.get("enonce") or ""
            rows[eid] = {
                "id": eid,
                "filiere_id": m.group(1).upper(),
                "matiere_id": m.group(4),
                "annee": int(m.group(2)),
                "session": "normale" if m.group(3) == "sn" else "complementaire",
                "exercice_numero": int(m.group(5)),
                "ennonce_complet": enonce,
                "correction": v.get("correction") or "",
                "validated_by_admin": True,
                "correction_officielle": not non_official(eid, v.get("note", ""), v.get("correction", ""), stem),
                "chapitre": en.get("chapitre") or v.get("chapitre") or ga.get("chapitre") or "",
                "chapitres": en.get("chapitres") or v.get("chapitres") or ga.get("chapitres") or [],
                "_module": stem,
            }
    return list(rows.values())
