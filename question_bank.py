"""Banque des questions du bac : chaque question d'annale avec la réponse de son corrigé.

But : quand un élève envoie un exercice qui n'est PAS reconnu en entier (aucun
corrigé d'exercice servi tel quel), retrouver quand même, question par
question, celles qui sont déjà tombées au bac, pour que l'IA reprenne la
réponse du corrigé (même résultat, même formulation, même longueur) au lieu de
rédiger la sienne.

Découpage :
  - annales : énoncé et correction marqués « **1.1.** », « **2. a)** »,
    « **b)** » (qui hérite du numéro parent) ; on garde les couples
    (clé, question, réponse) dont la clé est dans les deux textes ;
  - texte de l'élève (photo lue ou texte tapé) : numéros en début de ligne
    (« 1. », « 1.1 », « 1-2) », « 2° a) », « b) »…). Sans numéro, tout le texte
    est UNE question.

Reconnaissance STRICTE (une fausse réponse est pire que rien) :
  - questions de cours pures (définir, énoncer, qu'appelle-t-on… sans calcul ni
    donnée) : reconnues sur le concept (mêmes mots de contenu) ;
  - toutes les autres : la question doit avoir les mêmes mots, les mêmes
    formules et les mêmes nombres que la question d'annale, ET les données de
    l'élève (nombres et formules de tout son texte) doivent toutes se trouver
    dans l'énoncé de l'annale, avec assez de données en commun pour que ce soit
    bien le même exercice. Une question dont les données chiffrées diffèrent
    n'est pas « la même » : elle n'est pas reconnue ;
  - si plusieurs questions d'annale conviennent avec des réponses différentes,
    on ne choisit pas (aucune réponse).
  Mesure (leave-one-exercise-out) : scripts/questions_offline.py --eval.

Visibilité (comme /catalog/analyze) : seuls les exercices validés par l'admin,
avec une correction, d'un chapitre publié pour la série de l'élève (et de la
même série) peuvent fournir une réponse. Maths et physique-chimie (pas SVT).

L'index est reconstruit quand json_bac.json change (comme scan_match.get_index).
"""
from __future__ import annotations

import math
import re
import sys
import threading
import unicodedata
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Iterable, Optional

import exercise_match

_ROOT = Path(__file__).resolve().parent
try:  # content/ est un dossier de modules (sans __init__) : import direct si possible
    from content.definitions_bac import find_definitions  # type: ignore
except ImportError:  # pragma: no cover - lancé depuis un autre dossier
    sys.path.insert(0, str(_ROOT / "content"))
    from definitions_bac import find_definitions  # type: ignore  # noqa: E402

# ─── Types de questions (catalogue docs/types-de-questions-bac.md) ───────────

QUESTION_TYPES = (
    "definir", "nommer", "equation", "calculer", "montrer", "deduire", "justifier",
    "identifier_courbe", "preciser_nature", "comparer", "tracer", "variations",
    "resoudre", "qcm", "discussion", "proba", "autre",
)

# Ordre = priorité (le premier qui correspond l'emporte), sur le texte sans accents.
TYPE_RULES: list[tuple[str, str]] = [
    ("qcm", r"\(a\).*\(b\)|reponse\(s\) exacte|vrai ou faux|repondre par vrai"),
    ("definir", r"\bdefinir\b|qu.appelle.t.on|donner (sa|la) definition|apres avoir donne sa definition"
                r"|que signifie|\benoncer\b|rappeler l.enonce|qu.est.ce qu"),
    ("identifier_courbe", r"courbe.*correspond|associer.*courbe|identifier (la|les) courbe|quelle courbe"),
    ("nommer", r"\bnomm|donner le nom|\bnom (systematique|de)\b|identifier le compose|quel est le nom"),
    ("equation", r"ecrire (l.equation|la reaction|l.expression de la reaction)|equation.bilan"
                 r"|equation de (la )?reaction|demi.equation"),
    ("discussion", r"\bdiscut"),
    ("montrer", r"\bmontrer\b|\bdemontrer\b|\bprouver\b|\betablir\b|\bverifier\b"),
    ("justifier", r"\bjustifi|\bexpliqu|\bpourquoi\b|\binterpret|\bcomment expliqu"),
    ("deduire", r"en deduire|\bdeduire\b"),
    ("proba", r"loi de probabilit|esperance|variance"),
    ("calculer", r"\bcalcul|\bdetermin|\btrouver\b|quelle (est la )?(valeur|masse|quantite|concentration|vitesse|duree)"
                 r"|\bexprimer\b|\bevaluer\b|\blimite|d.apres (la|le) (courbe|graphe|figure|document)|\blire\b|par lecture"),
    ("variations", r"tableau de variation|sens de variation|\bvariations\b|etudier les variations"),
    ("tracer", r"\btracer|\bconstrui|\brepresent|\bplacer\b|faire (une|la) figure|\bschematis|\bdessin"),
    ("comparer", r"\bcompar"),
    ("preciser_nature", r"\bnature\b|\bpreciser\b|\bcaracteris|\belements caracteristiques"),
    ("resoudre", r"\bresoudre\b|\bresolution\b"),
    ("proba", r"\bprobabilit"),
]
_TYPE_RX = [(n, re.compile(rx)) for n, rx in TYPE_RULES]

# Une question « de cours pure » ne demande ni calcul ni lecture de données.
_CALC_RX = re.compile(
    r"\bcalcul|\bdetermin|\bdedui|\bvaleur|\bexprimer\b|\btrouver\b|\bmontrer\b|\bverifier\b"
    r"|\bgraphiq|\bcourbe|\bici\b|\bcette\b|\bpour cette|\bdu (melange|circuit|systeme)\b"
    r"|\bpuis\b|\bexpression\b|\bcomment varie")


# Réponse de cours qui s'appuie sur les données de son exercice (« Ici x = n(I₂)… ») :
# elle n'est reprise que si l'exercice est le même (chemin « données »).
_ANSWER_DATA_RX = re.compile(r"\bici\b|d.apres (la|le) (courbe|graphe|tableau|figure)|\ba\.n\b|on lit")


def strip_accents(s: str) -> str:
    return "".join(ch for ch in unicodedata.normalize("NFD", (s or "").lower())
                   if unicodedata.category(ch) != "Mn")


def question_type(text: str) -> str:
    q = strip_accents(text)
    for name, rx in _TYPE_RX:
        if rx.search(q):
            return name
    return "autre"


# ─── Découpage des annales (marques en gras) ─────────────────────────────────

_BOLD_LAB = re.compile(r"\*\*\s*((?:\d+(?:[.\-]\d+)*[.°)]?\s*(?:[a-z]\))?)|(?:[a-z]\)))\s*\*\*")


def _norm_label(lab: str, parent: Optional[str]) -> tuple[Optional[str], Optional[str]]:
    lab = lab.strip().replace("°", ".").replace("-", ".")
    m = re.match(r"^(\d+(?:\.\d+)*)\.?\)?\s*([a-z]\))?$", lab)
    if m:
        num, sub = m.group(1), m.group(2)
        return (num + ("." + sub[0] if sub else "")), num
    m = re.match(r"^([a-z])\)$", lab)
    if m and parent:
        return parent + "." + m.group(1), parent
    return None, parent


def split_marked(text: str) -> tuple[str, list[tuple[str, str]]]:
    """Texte d'annale → (préambule, [(clé, segment)]) d'après les marques en gras."""
    text = text or ""
    pos: list[tuple[int, int, str]] = []
    parent: Optional[str] = None
    for m in _BOLD_LAB.finditer(text):
        key, parent = _norm_label(m.group(1), parent)
        if key:
            pos.append((m.start(), m.end(), key))
    out = []
    for i, (s, e, k) in enumerate(pos):
        end = pos[i + 1][0] if i + 1 < len(pos) else len(text)
        out.append((k, text[e:end].strip()))
    pre = text[: pos[0][0]] if pos else text
    return pre.strip(), out


def annale_pairs(enonce: str, correction: str) -> tuple[str, list[tuple[str, str, str]]]:
    """(préambule, [(clé, question, réponse)]) : clés présentes dans l'énoncé ET la correction.

    L'énoncé est découpé comme le texte d'un élève (numéros en gras ET numéros
    écrits « b) » sans gras) ; la correction, d'après ses numéros en gras."""
    pre, sqs = split_student(enonce)
    qs = [(q.key, q.text) for q in sqs if q.key]
    _, ans = split_marked(correction)
    ad: dict[str, str] = {}
    for k, t in ans:
        ad.setdefault(k, t)
    out = []
    seen = set()
    for k, t in qs:
        if k in ad and t and ad[k] and k not in seen:
            seen.add(k)
            out.append((k, t, ad[k]))
    return pre, out


# ─── Découpage du texte d'un élève ───────────────────────────────────────────

_VERBS = (
    "calculer|determiner|montrer|demontrer|verifier|etablir|en|deduire|donner|ecrire|definir|enoncer|"
    "nommer|justifier|expliquer|tracer|construire|representer|placer|preciser|comparer|resoudre|"
    "etudier|dresser|exprimer|trouver|identifier|indiquer|quel|quelle|quels|quelles|qu|que|soit|"
    "on|la|le|les|l|un|une|discuter|interpreter|completer|recopier|repondre|choisir|associer|"
    "lire|caracteriser|reconnaitre|retrouver|evaluer|proposer|faire|dire|citer|rappeler|par|a|b|c"
)
_DEG_RX = re.compile(r"\$?\s*(\d{1,2})\s*\^\s*\{?\s*\\(?:circ|degree)\s*\}?\s*\$?")
_LABEL_LINE = re.compile(
    r"^[ \t>#*_\-•]*(?:Q(?:uestion)?\s*)?"
    r"(?P<num>[1-9]\d?(?:\s*[.\-]\s*[1-9]\d?){0,3})"
    r"(?P<sep>\s*(?:°|º)?\s*[.)\-:/]?\s*(?:°|º)?)"
    r"(?:\s*(?P<sub>[a-h])\s*[)/])?"
    r"[ \t*_]+(?P<next>\S+)",
    re.M,
)
_SUB_LINE = re.compile(r"^[ \t>#*_\-•]*(?P<sub>[a-h])\s*[)/][ \t*_]+(?P<next>\S+)", re.M)
_LABEL_INLINE = re.compile(
    r"(?<=[.;:?!])[ \t]+(?P<num>[1-9]\d?(?:\s*[.\-]\s*[1-9]\d?){1,3}|[1-9]\d?\s*[)°])"
    r"(?P<sep>\s*[.)]?)(?:\s*(?P<sub>[a-h])\s*\))?[ \t]+(?P<next>\S+)")


def _next_ok(word: str) -> bool:
    w = word.strip("*_$(«\"'")
    if not w:
        return False
    if w[0].isupper():
        return True
    return re.match(rf"^(?:{_VERBS})\b", strip_accents(w)) is not None


@dataclass
class StudentQuestion:
    label: str          # tel qu'écrit (« 1.2 », « 2° a) »)
    key: str            # normalisé (« 1.2 », « 2.a »)
    text: str


def split_student(text: str) -> tuple[str, list[StudentQuestion]]:
    """Texte de l'élève → (préambule, questions). Sans numéro : une seule question."""
    raw = (text or "").replace("\r", "")
    t = raw.replace("**", "  ")
    t = _DEG_RX.sub(lambda m: f"{m.group(1)}° " + " " * max(0, len(m.group(0)) - len(m.group(1)) - 2), t)
    hits: list[tuple[int, int, str, Optional[str]]] = []  # (début, fin du label, num, sub)
    # Numéros en gras (« **1.1.** », « **b)** ») : toujours des numéros.
    for m in _BOLD_LAB.finditer(raw):
        lab = m.group(1).strip().replace("°", ".").replace("-", ".")
        mm = re.match(r"^(\d+(?:\.\d+)*)\.?\)?\s*(?:([a-z])\))?$", lab) or re.match(r"^()([a-z])\)$", lab)
        if mm:
            hits.append((m.start(), m.end(), mm.group(1), mm.group(2)))
    for rx in (_LABEL_LINE, _LABEL_INLINE):
        for m in rx.finditer(t):
            num = re.sub(r"\s+", "", m.group("num")).replace("-", ".").rstrip(")°")
            sep = m.group("sep") or ""
            multi = "." in num
            if not multi and not re.search(r"[.)°º:/\-]", sep) and not m.group("sub"):
                continue  # « 2 moles… » n'est pas un numéro
            if not _next_ok(m.group("next")):
                continue
            if not multi and "." in sep and re.match(r"\d", m.group("next")):
                continue
            hits.append((m.start("num"), m.start("next"), num, m.group("sub")))
    for m in _SUB_LINE.finditer(t):
        if _next_ok(m.group("next")):
            hits.append((m.start("sub"), m.start("next"), "", m.group("sub")))
    hits.sort()
    # positions uniques
    dedup: list[tuple[int, int, str, Optional[str]]] = []
    for h in hits:
        if dedup and h[0] < dedup[-1][1]:
            continue
        dedup.append(h)
    if not dedup:
        return "", [StudentQuestion(label="", key="", text=raw.strip())]
    out: list[StudentQuestion] = []
    parent: Optional[str] = None
    for i, (s, e, num, sub) in enumerate(dedup):
        end = dedup[i + 1][0] if i + 1 < len(dedup) else len(t)
        if num:
            parent = num
            key = num + (f".{sub}" if sub else "")
        else:
            key = f"{parent}.{sub}" if parent else (sub or "")
        label = re.sub(r"\s+", " ", t[s:e]).strip(" *_")
        out.append(StudentQuestion(label=label, key=key, text=raw[e:end].strip()))
    pre = raw[: dedup[0][0]].strip()
    return pre, out


# ─── Traits : mots, formules, nombres ────────────────────────────────────────

_STOP = set("""
les des une un le la et en du de dans pour par que qui sur au aux est sont on
tout tous toute toutes son ses sa leur leurs avec cette ces ce cet il elle ils
pas plus ou soit soient alors puis tel telle tels telles donc ainsi comme
entre lorsque quand chaque meme aussi ici celle celui ceux
pts pt point points
""".split())
_HEADER = re.compile(r"(?i)exercice\s*n?°?\s*\d+|\(\s*\d+(?:[.,]\d+)?\s*(?:pt|pts|points?)\s*\)|\d+(?:[.,]\d+)?\s*(?:pt|pts|points?)\b")


_ANGLE = re.compile(r"(\d+(?:[.,]\d+)?)\s*(?:\^\s*\{?\s*\\(?:circ|degree)\s*\}?|°|º)")


def _clean(text: str) -> str:
    """Sans barème ni titre ; les degrés (« 60° », « 60^\\circ ») restent des nombres
    (les numéros de questions sont déjà retirés par le découpage)."""
    t = _HEADER.sub(" ", text or "")
    t = t.replace("**", " ")
    t = _ANGLE.sub(r"\1 degres ", t)
    return t


def content_words(text: str) -> list[str]:
    """Mots de contenu hors formules (sans accents, ≥ 3 lettres, hors mots vides)."""
    w = exercise_match._words(_clean(text))
    return [x for x in w if len(x) >= 3 and x not in _STOP]


def _num_canon(s: str) -> Optional[str]:
    try:
        v = float(s)
    except ValueError:
        return None
    return f"{v:.6g}"


_SCI = re.compile(r"(\d+(?:\.\d+)?)\s*(?:\\times|\\cdot|x|\*|\.)?\s*10\s*\^\s*\{?\s*([-−]?\s*\d+)\s*\}?")
_SCI_OCR = re.compile(r"(\d+(?:\.\d+)?)\s*\.\s*10\s*([-−]\d+)\b")


def numbers(text: str) -> set[str]:
    """Valeurs numériques canoniques (1,5·10⁻² = 0,015 ; 0,50 = 0,5)."""
    t = exercise_match._base(_clean(text))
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
    """Nombres qui sont des données (décimaux, ou entiers ≥ 11) : pas 2, 3, 10…"""
    out = set()
    for n in nums:
        try:
            v = float(n)
        except ValueError:
            continue
        if v != int(v) or abs(v) > 10:
            out.add(n)
    return out


def formula_grams(text: str, n: int = 3) -> set[str]:
    """Triplets consécutifs des jetons mathématiques (formules, avec ou sans $)."""
    sk = exercise_match.skeleton(_clean(text))
    if len(sk) < n:
        return {" ".join(sk)} if sk else set()
    return {" ".join(sk[i:i + n]) for i in range(len(sk) - n + 1)}


def _segments(text: str) -> list[tuple[str, str]]:
    return [(q.key, q.text) for q in split_student(text)[1]]


def data_text(pre: str, segments: list[tuple[str, str]]) -> str:
    """Le texte d'un exercice sans ses numéros de questions (pour comparer les données)."""
    return "\n".join([pre] + [t for _, t in segments])


# ─── Index ──────────────────────────────────────────────────────────────────

_PC_ALIASES = ("pc", "physique", "chimie")


def canon_matiere(m: str) -> str:
    m = (m or "").strip().lower()
    return "pc" if m in _PC_ALIASES else m


@dataclass
class BankQuestion:
    exo: dict
    key: str
    question: str
    answer: str
    qtype: str
    cours: bool
    words: Counter
    wset: frozenset
    concept: frozenset
    grams: frozenset
    nums: frozenset
    vec: dict = field(default_factory=dict)


@dataclass
class BankExercise:
    exo: dict
    grams: frozenset
    nums: frozenset
    questions: list = field(default_factory=list)


_DEF_VERBS = set("""
definir definition donner rappeler enoncer appelle appeler signifie quoi quest
qu est sens expliquer brievement ce que les terme termes notion
""".split())


def concept_words(text: str) -> frozenset:
    return frozenset(w for w in content_words(text) if w not in _DEF_VERBS)


def is_pure_cours(text: str, qtype: str) -> bool:
    if qtype != "definir":
        return False
    q = strip_accents(_clean(text))
    if _CALC_RX.search(q):
        return False
    if significant(numbers(text)):
        return False
    return len(concept_words(text)) >= 1


class QuestionBank:
    """Couples (question d'annale, réponse du corrigé) des exercices validés avec correction."""

    def __init__(self, exercises: Iterable[dict]):
        self.exercises: list[BankExercise] = []
        self.items: list[BankQuestion] = []
        df: Counter = Counter()
        for e in exercises:
            if not e.get("validated_by_admin"):
                continue
            m = canon_matiere(e.get("matiere_id") or "")
            if m not in ("math", "pc"):
                continue
            enonce = e.get("ennonce_complet") or ""
            corr = e.get("correction") or ""
            if not enonce.strip() or not corr.strip() or e.get("is_skeleton"):
                continue
            pre, pairs = annale_pairs(enonce, corr)
            if not pairs:
                continue
            body = data_text(pre, _segments(enonce))
            be = BankExercise(exo=e, grams=frozenset(formula_grams(body, CONTEXT_N)), nums=frozenset(numbers(body)))
            for key, q, a in pairs:
                qt = question_type(q)
                words = Counter(content_words(q))
                item = BankQuestion(
                    exo=e, key=key, question=q, answer=a, qtype=qt,
                    cours=is_pure_cours(q, qt) and not _ANSWER_DATA_RX.search(strip_accents(a)), words=words, wset=frozenset(words),
                    concept=concept_words(q), grams=frozenset(formula_grams(q)), nums=frozenset(numbers(q)),
                )
                be.questions.append(item)
                self.items.append(item)
                df.update(words.keys())
            self.exercises.append(be)
        n = max(1, len(self.items))
        self.idf = {w: math.log((1 + n) / (1 + k)) + 1.0 for w, k in df.items()}
        for it in self.items:
            it.vec = self._weigh(it.words)
        self._by_exo = {id(be.exo): be for be in self.exercises}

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


# ─── Reconnaissance ─────────────────────────────────────────────────────────

# Seuils (mesurés en leave-one-exercise-out : voir docs/questions-du-bac.md)
COURS_MIN = 0.80        # ressemblance des concepts (Jaccard) pour une question de cours
QUESTION_MIN = 0.90     # ressemblance des mots d'une question à données
CONTEXT_N = 5           # données de l'exercice : suites de 5 jetons de formule consécutifs
CONTEXT_MAX_MISSING = 0  # aucune suite de l'élève absente de l'annale (une donnée changée suffit à refuser)
MIN_EVIDENCE_GRAMS = 12  # données en commun exigées : suites de formule…
MIN_EVIDENCE_NUMS = 2    # … ou nombres « significatifs »
SAME_ANSWER = 0.6        # deux réponses sont « la même » au-delà de ce Jaccard


def _jaccard(a, b) -> float:
    a, b = set(a), set(b)
    if not a and not b:
        return 1.0
    return len(a & b) / max(1, len(a | b))


def _same_answer(a: str, b: str) -> bool:
    if a.strip() == b.strip():
        return True
    return _jaccard(formula_grams(a) | set(content_words(a)), formula_grams(b) | set(content_words(b))) >= SAME_ANSWER


@dataclass
class Candidate:
    item: BankQuestion
    score: float


def _match_one(bank: QuestionBank, sq_text: str, ctx: dict, pool: list[BankQuestion]) -> Optional[Candidate]:
    qtype = question_type(sq_text)
    words = Counter(content_words(sq_text))
    if not words:
        return None
    vec = bank._weigh(words)
    cours = is_pure_cours(sq_text, qtype)
    s_grams = frozenset(formula_grams(sq_text))
    s_nums = frozenset(numbers(sq_text))
    s_concept = concept_words(sq_text)
    cands: list[Candidate] = []
    for it in pool:
        if cours:
            if not it.cours:
                continue
            j = _jaccard(s_concept, it.concept)
            if j < COURS_MIN:
                continue
            cands.append(Candidate(it, round(j, 3)))
            continue
        if it.cours:
            continue
        cos = bank.cosine(vec, it.vec)
        if cos < QUESTION_MIN:
            continue
        # La question elle-même : mêmes mots, mêmes formules, mêmes nombres.
        if set(words) != set(it.wset):
            continue
        if s_nums != it.nums:
            continue
        if _jaccard(s_grams, it.grams) < 0.9:
            continue
        # Les données de l'élève (tout son texte) sont celles de l'annale.
        be = bank.exercise_of(it)
        missing_g = len(ctx["grams"] - be.grams)
        if missing_g > CONTEXT_MAX_MISSING:
            continue
        if not ctx["nums"] <= be.nums:
            continue
        ev_g = len(ctx["grams"] & be.grams)
        ev_n = len(significant(ctx["nums"] & be.nums))
        if ev_g < MIN_EVIDENCE_GRAMS and ev_n < MIN_EVIDENCE_NUMS:
            continue
        cands.append(Candidate(it, round(cos, 3)))
    if not cands:
        return None
    cands.sort(key=lambda c: (-c.score, c.item.exo.get("correction_officielle") is False,
                              -_int(c.item.exo.get("annee"))))
    best = cands[0]
    for c in cands[1:]:
        if not _same_answer(best.item.answer, c.item.answer):
            return None  # deux réponses différentes possibles : on ne choisit pas
    return best


def _int(x) -> int:
    try:
        return int(x)
    except (TypeError, ValueError):
        return 0


def _session(s) -> str:
    s = strip_accents(str(s or ""))
    return "complementaire" if s.startswith("c") or s == "sc" else "normale"


def match_questions(
    text: str,
    filiere: str,
    matiere: Optional[str] = None,
    exclude_ids: Iterable[str] = (),
    *,
    bank: Optional[QuestionBank] = None,
    visible: Optional[Callable[[dict], bool]] = None,
) -> dict:
    """Texte de l'élève → {questions: [{label, type, match}], definitions: [...]}.

    ``visible(exo)`` : règle de visibilité (chapitre publié…) ; par défaut tout
    exercice de la banque est visible. ``bank`` : index (par défaut celui de
    ``set_default_bank``)."""
    f = (filiere or "").strip().upper()
    b = bank or _default["bank"]
    excl = set(exclude_ids or ())
    m = canon_matiere(matiere) if matiere else None
    pool: list[BankQuestion] = []
    if b is not None:
        for it in b.items:
            e = it.exo
            if (e.get("filiere_id") or "").upper() != f:
                continue
            if m and canon_matiere(e.get("matiere_id") or "") != m:
                continue
            if e.get("id") in excl:
                continue
            if visible is not None and not visible(e):
                continue
            pool.append(it)
    pre, sqs = split_student(text)
    body = data_text(pre, [(q.key, q.text) for q in sqs])
    ctx = {"grams": frozenset(formula_grams(body, CONTEXT_N)), "nums": frozenset(numbers(body))}
    out = []
    for sq in sqs:
        qtype = question_type(sq.text)
        cand = _match_one(b, sq.text, ctx, pool) if (b is not None and pool) else None
        match = None
        if cand is not None:
            e = cand.item.exo
            match = {
                "id": e.get("id"),
                "key": cand.item.key,
                "annee": _int(e.get("annee")) or None,
                "session": _session(e.get("session")),
                "serie": (e.get("filiere_id") or "").upper(),
                "exercice_numero": e.get("exercice_numero"),
                "question": cand.item.question,
                "answer": cand.item.answer,
                "officielle": e.get("correction_officielle") is not False,
                "score": cand.score,
            }
        out.append({"label": sq.label, "type": qtype, "match": match})
    defs = [
        {"concept": d["concept"], "definition": d["definition"], "source": d["source"],
         "officielle": bool(d["officielle"])}
        for d in find_definitions(text)
    ]
    return {"questions": out, "definitions": defs}


# ─── Index partagé (serveur) ────────────────────────────────────────────────

_default: dict = {"bank": None}
_cache_lock = threading.Lock()
_cache: dict = {"key": None, "bank": None}


def set_default_bank(bank: Optional[QuestionBank]) -> None:
    _default["bank"] = bank


def get_bank(store) -> QuestionBank:
    """Banque mise en cache tant que json_bac.json n'a pas changé."""
    path = store.json_path
    key = (str(path), path.stat().st_mtime_ns if path.exists() else 0)
    with _cache_lock:
        if _cache["key"] != key or _cache["bank"] is None:
            _cache["bank"] = QuestionBank(store.load())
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


def load_content_exercises(content_dir: Optional[Path] = None) -> list[dict]:
    """Toutes les corrections de content/ au format de json_bac.json, traitées
    comme validées (correction_officielle False pour les corrigés non officiels)."""
    import importlib

    d = Path(content_dir or (_ROOT / "content")).resolve()
    for p in (str(d), str(d.parent)):
        if p not in sys.path:
            sys.path.insert(0, p)
    rows: dict[str, dict] = {}
    for f in sorted(d.glob("*.py")):
        if f.stem.startswith("_") or f.stem == "definitions_bac":
            continue
        try:
            mod = importlib.import_module(f.stem)
        except Exception:  # noqa: BLE001 - un module cassé ne bloque pas les autres
            continue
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
            enonce = v.get("enonce") or en.get("enonce") or ""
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
                "correction_officielle": not non_official(eid, v.get("note", ""), v.get("correction", ""), f.stem),
                "chapitre": en.get("chapitre") or v.get("chapitre") or "",
                "chapitres": en.get("chapitres") or v.get("chapitres") or [],
                "_module": f.stem,
            }
    return list(rows.values())
