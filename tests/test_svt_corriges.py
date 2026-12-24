"""Corrigés de SVT (content/svt_corriges) : format, rattachement aux questions
des sujets vérifiés, réponses servies.

Lancer depuis rag-service/ :  python -m pytest -q tests/test_svt_corriges.py
"""
import re
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import question_bank as qb  # noqa: E402
import svt_sujets  # noqa: E402

CDIR = svt_sujets.CORRIGES_DIR


def _files():
    return sorted(CDIR.glob("SVT_*.md"))


def _sujet(nom):
    return svt_sujets.parse(svt_sujets.DEFAULT_DIR / f"{nom}.md")


@pytest.mark.parametrize("path", _files(), ids=lambda p: p.stem)
def test_corrige_rattache_au_sujet(path):
    c = svt_sujets.parse_corrige(path)
    s = _sujet(c["nom"])
    exos = {e["numero"]: e for e in s["exercices"]}
    assert set(c["exercices"]) <= set(exos), "exercice absent du sujet"
    for num, ce in c["exercices"].items():
        _, sqs = qb.split_student(exos[num]["enonce"])
        keys = {q.key for q in sqs if q.kind == "q" and q.key}
        if not keys:
            # sujet sans question numérotée (« Analysez et interprétez ces expériences ») :
            # le corrigé n'est servi qu'entier, avec l'exercice ; pas de numéro en gras
            assert not qb.split_marked(ce["texte"])[1], f"exercice {num} : numéros sans question"
            continue
        pre, ans = qb.split_marked(ce["texte"])
        # seul texte permis avant le premier numéro : la réponse d'une partie du sujet
        # sans question numérotée (« I- … Dégagez les conclusions… » → « **I.** … »)
        parts = {q.key for q in sqs if q.kind == "part"} - {k.split(".")[0] for k in keys}
        m = re.match(r"\*\*([IVX]+|[A-D])\.\*\*", pre.strip())
        assert not pre.strip() or (m and m.group(1) in parts), f"exercice {num} : texte avant le premier numéro"
        assert ans, f"exercice {num} : aucune réponse numérotée"
        for k, t in ans:
            assert t.strip(), f"exercice {num} {k} : réponse vide"
            # clé du sujet, ou sous-question qu'il ne découpe pas (« 2-À quelle date : a- … »)
            # (ou numéro présent dans le sujet que le découpage ne reconnaît pas : « 5- faites… »)
            last = k.split(".")[-1]
            in_text = bool(re.search(rf"(?m)^\s*{re.escape(last)}\s*[-.)]", exos[num]["enonce"]))
            assert k in keys or any(k.startswith(p + ".") for p in keys) or in_text, \
                f"exercice {num} : {k} absent du sujet {sorted(keys)}"
        assert "[?]" not in ce["texte"] or ce["source"] != "redige"


@pytest.mark.parametrize("path", _files(), ids=lambda p: p.stem)
def test_reponses_servies(path):
    c = svt_sujets.parse_corrige(path)
    rows = [r for r in svt_sujets.rows() if r["id"].startswith(svt_sujets.exercise_id(
        *(lambda n: (n.group(1), int(n.group(2)), n.group(3)))(svt_sujets._NAME_RX.match(c["nom"])), 0)[:-1])]
    bank = qb.QuestionBank(rows)
    for r in rows:
        if r["exercice_numero"] not in c["exercices"]:
            continue
        items = [it for be in bank.exercises if be.exo is r for it in be.questions]
        done = {it.key for it in items if not it.no_answer}
        # la plupart des questions ont leur réponse ; les autres sont des questions-titres
        # (« 2- … : a- b- ») ou des propositions de QCM (« a- … ») dont la question a la réponse
        covered = [it for it in items if it.key in done or it.key.rsplit(".", 1)[0] in done
                   or any(k.startswith(it.key + ".") for k in done)]
        # un corrigé rédigé peut laisser sans réponse ce que le sujet ne permet pas
        # de trancher (figure illisible…) : liste dans l'en-tête « sans_reponse: »
        assert len(covered) >= 0.4 * len(items), (r["id"], len(covered), len(items))
        if not items:
            continue  # exercice sans question numérotée : corrigé servi entier (row["correction"])
        res = qb.match_questions(r["ennonce_complet"], r["filiere_id"], "svt", bank=bank)
        served = [q for q in res["questions"] if q["match"]]
        assert served, r["id"]
        for q in served:
            assert q["match"]["id"] == r["id"] and q["match"]["answer"].strip()
            assert q["match"]["officielle"] is (c["exercices"][r["exercice_numero"]]["source"] == "officiel")


def test_formats_refuses(tmp_path):
    p = tmp_path / "SVT_D_2015_sn.md"
    for head in ("sujet: SVT_D_2016_sn\\nsource: officiel\\nfichier: SVT_D_2015_sn_corrige.pdf",
                 "sujet: SVT_D_2015_sn\\nsource: officielle\\nfichier: SVT_D_2015_sn_corrige.pdf",
                 "sujet: SVT_D_2015_sn\\nsource: redige\\nfichier: SVT_D_2015_sn_corrige.pdf",
                 "sujet: SVT_D_2015_sn\\nsource: officiel\\nfichier: autre.pdf",
                 # recueil : hors des années couvertes, autre série, ou donné comme officiel
                 "sujet: SVT_D_2015_sn\\nsource: non_officiel\\nfichier: SVT_D_recueil_2000-2010_corrige_nonofficiel.pdf",
                 "sujet: SVT_D_2015_sn\\nsource: non_officiel\\nfichier: SVT_C_recueil_2010-2020_corrige_nonofficiel.pdf",
                 "sujet: SVT_D_2015_sn\\nsource: officiel\\nfichier: SVT_D_recueil_2010-2020_corrige_nonofficiel.pdf"):
        p.write_text("---\n" + head.replace("\\n", "\n") + "\n---\n## Exercice 1\n**1.** Une réponse assez longue.\n",
                     encoding="utf-8")
        with pytest.raises(svt_sujets.SujetError):
            svt_sujets.parse_corrige(p)
    p.write_text("---\nsujet: SVT_D_2015_sn\nsource: redige\nfichier:\n---\n## Exercice 1 [officiel]\n"
                 "**1.** Une réponse assez longue.\n", encoding="utf-8")
    with pytest.raises(svt_sujets.SujetError):
        svt_sujets.parse_corrige(p)
    p.write_text("---\nsujet: SVT_D_2015_sn\nsource: officiel\nfichier: SVT_D_2015_sn_corrige.pdf\n---\n"
                 "## Exercice 1\n**1.** Une réponse assez longue.\n## Exercice 2 [redige]\n**1.** Autre réponse rédigée.\n",
                 encoding="utf-8")
    c = svt_sujets.parse_corrige(p)
    assert c["exercices"][1]["source"] == "officiel" and c["exercices"][2]["source"] == "redige"
    p.write_text("---\nsujet: SVT_D_2015_sn\nsource: non_officiel\nfichier: SVT_D_recueil_2010-2020_corrige_nonofficiel.pdf\n"
                 "---\n## Exercice 1\n**1.** Une réponse assez longue.\n", encoding="utf-8")
    assert svt_sujets.parse_corrige(p)["source"] == "non_officiel"


def test_question_a_sous_questions_non_decoupees():
    r = {"id": "bac-d-2015-sn-svt-ex9", "matiere_id": "svt", "filiere_id": "D", "annee": 2015, "session": "normale",
         "exercice_numero": 9, "validated_by_admin": True, "verifie_pdf": True, "chapitre": "Immunologie",
         "ennonce_complet": "1-Identifiez les hormones X et Y. (0.5pt)\n2-À quelle date approximative:\n"
                            "a- l'ovulation s'est-elle produite ?\nb- la menstruation est-elle apparue ?",
         "correction": "**1.** X : progestérone.\n\n**2. a)** Vers le 2 mai.\n\n**b)** Vers le 16 mai.",
         "correction_officielle": True}
    b = qb.QuestionBank([r])
    got = {it.key: it.answer for it in b.items}
    assert got["1"].startswith("X : progestérone")
    assert "**a)** Vers le 2 mai." in got["2"] and "**b)** Vers le 16 mai." in got["2"]
