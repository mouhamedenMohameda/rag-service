"""Mots-clés par chapitre de maths (séries C et D) — sans IA.

Sert à reconnaître le chapitre d'un exercice qui n'est PAS dans les annales
(sujet de prof, exercice de livre) et le chapitre d'une question écrite
(« pgcd », « urne », « y'' »…). Les voisins TF-IDF ne suffisent pas pour ça :
ils votent pour les chapitres des annales qui partagent du vocabulaire général.

Chaque entrée : motif (regex sur le texte normalisé ASCII minuscule) → poids.
Le chapitre ``None`` marque un vocabulaire de maths sans chapitre au catalogue
(géométrie dans l'espace) : il sert seulement à savoir que la question parle
de maths, pour ne pas proposer un chapitre de PC ou de SVT.
"""
from __future__ import annotations

import re
import unicodedata
from typing import Optional

MATH: dict[Optional[str], list[tuple[str, float]]] = {
    "Arithmétique": [
        (r"\bpgcd\b", 3), (r"\bppcm\b", 3), (r"\beuclide\b", 2), (r"\bbezout\b", 3),
        (r"\bgauss\b", 2), (r"\bcongru", 3), (r"\bmodulo\b", 3), (r"\[\s*\d+\s*\]", 1.5),
        (r"\bdiophant", 3), (r"\bdivisib", 2), (r"\bdiviseurs?\b", 1.5), (r"\bpremiers? entre eux\b", 3),
        (r"\bnombres? premiers?\b", 2), (r"\bfermat\b", 2.5), (r"\bbase \d+\b", 2.5),
        (r"\bentiers? relatifs\b", 1), (r"\bz\s*\^?\s*2\b|\bz\s*x\s*z\b", 1.5), (r"\barithmetique\b", 3),
    ],
    "Suites numériques": [
        (r"\bsuites?\b", 2.5), (r"\bu\s*_?\s*\{?\s*n\s*\+\s*1", 3), (r"\bu\s*_?\s*n\b", 1.5),
        (r"\bu\s*_?\s*0\b", 1.5), (r"\bgeometrique\b", 2), (r"\barithmetique de raison\b", 3),
        (r"\braison\b", 2), (r"\brecurrence\b", 2), (r"\bconvergen", 1.5), (r"\badjacentes\b", 3),
        (r"\bmonotone\b", 1),
    ],
    "Probabilités": [
        (r"\bprobabilit", 3), (r"\burne\b", 3), (r"\bboules?\b", 2.5), (r"\btirages?\b", 2),
        (r"\btire\b|\btirons\b", 1.5), (r"\bvariable aleatoire\b", 3), (r"\bloi binomiale\b", 3),
        (r"\besperance\b", 2), (r"\bvariance\b", 1.5), (r"\becart[- ]type\b", 1.5), (r"\bdes?\b.*\bfaces?\b", 1),
        (r"\bjetons?\b", 2), (r"\bevenements?\b", 1.5), (r"\bdenombr", 2), (r"\bcombinaison", 1),
        (r"\bavec remise\b|\bsans remise\b", 2.5), (r"\bindependant", 1), (r"\bbernoulli\b", 3),
    ],
    "Équations différentielles": [
        (r"\bequations? differentielles?\b", 4), (r"\by\s*''", 3), (r"\by\s*'\s*[+-]", 3),
        (r"\by\s*'\s*=", 3), (r"\bf\s*''\s*\+", 2), (r"\bsolution generale\b", 1.5),
        (r"\bequation caracteristique\b", 3),
    ],
    "Intégration et Primitives": [
        (r"\bintegrales?\b", 2.5), (r"\bintegration\b", 2.5), (r"\bprimitives?\b", 2.5),
        (r"\bpar parties\b", 3), (r"\bint\s*_", 2), (r"\\int\b", 2), (r"\bdx\b|\bdt\b", 1.5),
        (r"\baire du domaine\b|\baire de la partie\b", 2), (r"\bvaleur moyenne\b", 2),
        (r"\bvolume du solide\b", 2),
    ],
    "Fonctions Logarithmes et Exponentielles": [
        (r"\bln\b|\blogarithm", 3), (r"\be\s*\^", 2.5), (r"\bexponentiel", 3), (r"\be\^\{?-?x", 2),
        (r"\btableau de variations?\b", 1), (r"\basymptote", 1), (r"\bcourbe\b", 0.5),
    ],
    "Fonctions numériques (Limites et Continuité)": [
        (r"\bcontinuite\b|\bcontinue\b", 2.5), (r"\bvaleurs intermediaires\b", 4), (r"\bbijection\b", 2),
        (r"\bunique solution\b|\badmet une unique\b", 2), (r"\balpha\b", 1), (r"\blimites?\b", 1),
        (r"\bprolongement\b", 2.5), (r"\bderivabilite\b|\bderivable\b", 1), (r"\bfonction reciproque\b", 2),
        (r"\btaux d'accroissement\b", 1.5), (r"\basymptote", 1), (r"\btableau de variations?\b", 1),
    ],
    "Nombres complexes": [
        (r"\bcomplexes?\b", 2.5), (r"\baffixes?\b", 2.5), (r"\bforme exponentielle\b", 3),
        (r"\bforme trigonometrique\b", 3), (r"\bforme algebrique\b", 3), (r"\bmodule\b", 1.5),
        (r"\bargument\b", 1.5), (r"\bconjugue\b", 2), (r"\bdans c\b|\bdans \\?mathbb\{?c", 3),
        (r"\bz\s*\^\s*[23]", 2), (r"\bracines? n", 2), (r"\bmoivre\b", 3), (r"\bi\s*\^\s*2\b", 1.5),
    ],
    "Similitudes planes directes": [
        (r"\bsimilitude", 4), (r"\brotation\b", 2), (r"\bhomothetie\b", 2), (r"\btranslation\b", 1.5),
        (r"\bcentre\b.*\brapport\b|\brapport\b.*\bangle\b", 2), (r"\bisometrie", 2),
        (r"\breflexion\b|\bsymetrie axiale\b", 1.5), (r"\bz\s*'\s*=\s*a\s*z", 3), (r"\bbarycentre\b", 0.5),
    ],
    "Coniques": [
        (r"\bconiques?\b", 4), (r"\bellipse\b", 3), (r"\bhyperbole\b", 3), (r"\bparabole\b", 3),
        (r"\bfoyers?\b", 2), (r"\bdirectrice\b", 3), (r"\bexcentricite\b", 3), (r"\bsommets?\b", 1),
    ],
    "Statistiques double": [
        (r"\bnuage de points\b", 4), (r"\bpoint moyen\b", 3), (r"\bcovariance\b", 3),
        (r"\bcoefficient de correlation\b|\bcorrelation lineaire\b", 4), (r"\bregression\b", 3),
        (r"\bmoindres carres\b", 3), (r"\bajustement\b", 2), (r"\bseries? statistiques?\b", 3),
    ],
    None: [  # maths sans chapitre au catalogue : géométrie dans l'espace, produit scalaire…
        (r"\bproduit scalaire\b", 3), (r"\bproduit vectoriel\b", 3), (r"\bdans l'?espace\b", 3),
        (r"\brepresentation parametrique\b", 3), (r"\bequation cartesienne\b", 3),
        (r"\bvecteur normal\b", 3), (r"\btetraedre\b", 3), (r"\bplan\b.*\bdroite\b|\bdroite\b.*\bplan\b", 1.5),
        (r"\bspheres?\b", 2), (r"\bprojete orthogonal\b", 2),
    ],
}

_COMPILED = {c: [(re.compile(p), w) for p, w in pats] for c, pats in MATH.items()}


def norm(text: str) -> str:
    t = unicodedata.normalize("NFKD", text or "").encode("ascii", "ignore").decode().lower()
    t = t.replace("’", "'").replace("\\prime", "'")
    return re.sub(r"\s+", " ", t)


def score_math(text: str) -> dict[Optional[str], float]:
    """Points par chapitre de maths (0 si aucun mot-clé). Chaque motif compte une fois."""
    t = norm(text)
    out: dict[Optional[str], float] = {}
    for c, pats in _COMPILED.items():
        s = sum(w for rx, w in pats if rx.search(t))
        if s:
            out[c] = s
    return out


def best_math_chapter(text: str, min_points: float = 3.0) -> list[tuple[Optional[str], float]]:
    """Chapitres classés par part des points, seulement si le texte parle assez de maths."""
    sc = score_math(text)
    tot = sum(sc.values())
    if tot < min_points:
        return []
    return sorted(((c, s / tot) for c, s in sc.items()), key=lambda x: -x[1])
