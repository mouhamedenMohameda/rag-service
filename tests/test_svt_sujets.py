"""SVT vérifiée contre ses PDF (svt_sujets.py) : fichiers, banque de questions,
badge sans réponse, recherche écrite.

Lancer depuis rag-service/ :  python -m pytest -q tests/test_svt_sujets.py
"""
import json
import shutil
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import catalog_search  # noqa: E402
import question_bank as qb  # noqa: E402
import scan_match  # noqa: E402
import svt_sujets  # noqa: E402
from questions_offline import ocr_noise  # noqa: E402

DIR = svt_sujets.DEFAULT_DIR


def _files():
    return sorted(DIR.glob("SVT_*.md"))


# ─── Fichiers ───────────────────────────────────────────────────────────────

def test_dossier_non_vide():
    assert _files(), "content/svt_sujets/ doit contenir au moins une épreuve"


@pytest.mark.parametrize("path", _files(), ids=lambda p: p.stem)
def test_epreuve_lisible_et_verifiee(path):
    s = svt_sujets.parse(path)
    fiche = svt_sujets.load_verification(DIR).get(s["nom"])
    assert svt_sujets.verified(fiche), f"{s['nom']} : fiche de vérification incomplète"
    assert fiche["pdf"] == s["fichier"]
    assert 0.5 <= fiche["accord_ocr"] <= 1.0
    # mots de la transcription retrouvés dans la lecture OCR indépendante ; le
    # reste est relu à la main et listé dans « ecarts_relus »
    assert fiche.get("mots_retrouves_ocr", 0) >= 0.95, fiche.get("mots_retrouves_ocr")
    for e in s["exercices"]:
        assert e["chapitres"], f"{s['nom']} exercice {e['numero']} : chapitre manquant"
        _, qs = qb.split_student(e["enonce"])
        assert any(q.kind == "q" for q in qs), f"{s['nom']} exercice {e['numero']} : aucune question découpée"


def test_fiches_sans_epreuve():
    noms = {p.stem for p in _files()}
    assert set(svt_sujets.load_verification(DIR)) <= noms


def test_ids_uniques_et_format():
    rows = svt_sujets.rows()
    ids = [r["id"] for r in rows]
    assert len(ids) == len(set(ids))
    for r in rows:
        assert qb._ID_RX.match(r["id"]), r["id"]
        assert r["matiere_id"] == "svt" and r["verifie_pdf"]
        # Corrigé (content/svt_corriges) ou rien ; « officielle » seulement s'il est transcrit de l'officiel
        if r["correction"]:
            assert r["correction_source"] in svt_sujets.SOURCES
        else:
            assert r["correction_source"] is None
        assert r["correction_officielle"] is (r["correction_source"] == "officiel")


def test_sans_fiche_pas_charge(tmp_path):
    src = _files()[0]
    shutil.copy(src, tmp_path / src.name)
    assert svt_sujets.rows(tmp_path) == []
    fiches = svt_sujets.load_verification(DIR)
    (tmp_path / "verification.json").write_text(json.dumps({src.stem: fiches[src.stem]}), encoding="utf-8")
    assert svt_sujets.rows(tmp_path)
    incomplete = dict(fiches[src.stem], tableaux_relus=False)
    (tmp_path / "verification.json").write_text(json.dumps({src.stem: incomplete}), encoding="utf-8")
    assert svt_sujets.rows(tmp_path) == []


def test_erreurs_de_format(tmp_path):
    bad = tmp_path / "SVT_D_2019_sn.md"
    bad.write_text("---\nfichier: SVT_D_2019_sn_sujet.pdf\nserie: D\nannee: 2019\nsession: sn\n---\n"
                   "## Exercice 2 — Neurophysiologie\n" + "x " * 40, encoding="utf-8")
    with pytest.raises(svt_sujets.SujetError):
        svt_sujets.parse(bad)
    bad.write_text("---\nfichier: SVT_D_2019_sn_sujet.pdf\nserie: D\nannee: 2019\nsession: sn\n---\n"
                   "## Exercice 1 — Botanique\n" + "x " * 40, encoding="utf-8")
    with pytest.raises(svt_sujets.SujetError):
        svt_sujets.parse(bad)


# ─── Découpage des numéros des sujets de SVT ───────────────────────────────

def test_numeros_colles():
    _, qs = qb.split_student(
        "Exercice 3\nA- Les figures 1, 2 et 3 illustrent un phénomène.\n1-De quel phénomène s'agit-il ?\n"
        "2-Donnez les noms des éléments.\n4-Des ovules sont fécondés in vitro.\na-Décrivez l'état de l'utérus.\n"
        "b-Peut-on prévoir le sexe ?\nB- Afin de préciser la relation entre deux hormones X et Y :\n"
        "1- Identifiez l'hormone X.\n")
    assert [q.key for q in qs if q.kind == "q"] == ["A.1", "A.2", "A.4", "A.4.a", "A.4.b", "B.1"]


def test_numeros_a_plusieurs_niveaux_colles():
    # « 1.1.Interprétez », « 1.2.A quel moment », et leur lecture photo « 1-1Interpretez »
    for t in ("1.1.Interprétez ce phénomène.\n1.2.A quel moment ?\n1.3.Où se situe-t-il ?\n",
              "1-1Interpretez ce phenomene.\n1-2A quel moment ?\n1-3Ou se situe-t-il ?\n"):
        _, qs = qb.split_student(t)
        assert [q.key for q in qs if q.kind == "q"] == ["1.1", "1.2", "1.3"]
    # « 1.Pourquoi… », « 3.1.le rôle… », « 3.1.L'amniocentèse… » et la lecture photo « 3-1le rôle »
    for t in ("1.Pourquoi ?\n2.Donnez la séquence.\n3.1.le rôle de la cellule.\n3.2.L'origine ?\n",
              "1.Pourquoi ?\n2.Donnez la sequence.\n3-1le role de la cellule.\n3-2L'origine ?\n"):
        _, qs = qb.split_student(t)
        assert [q.key for q in qs if q.kind == "q"] == ["1", "2", "3.1", "3.2"]
    # Mesures collées en tête de ligne : pas des numéros
    for t in ("2.5cm de long.", "1-2cos x = 0", "3.2kg de glucose."):
        _, qs = qb.split_student(t)
        assert not [q for q in qs if q.key], t


# ─── Banque de questions : badge, réponse du corrigé quand il y en a une ──

@pytest.fixture(scope="module")
def bank():
    others = [e for e in qb.load_content_exercises() if e["matiere_id"] != "svt"]
    return qb.QuestionBank(svt_sujets.rows() + others)


def test_svt_non_verifiee_jamais_dans_la_banque():
    r = dict(svt_sujets.rows()[0])
    r.pop("verifie_pdf")
    r["correction"] = "1) Réponse quelconque."
    b = qb.QuestionBank([r])
    assert b.exercises == []
    # json_bac.json : sa SVT est retirée, la SVT vérifiée ajoutée
    merged = svt_sujets.with_verified_svt([r, {"id": "x", "matiere_id": "math"}])
    assert all(e.get("verifie_pdf") for e in merged if e["matiere_id"] == "svt")
    assert any(e["id"] == "x" for e in merged)


@pytest.mark.parametrize("noise", [False, True])
def test_reconnue_sans_reponse(bank, noise):
    for r in svt_sujets.rows():
        text = ocr_noise(r["ennonce_complet"]) if noise else r["ennonce_complet"]
        res = qb.match_questions(text, r["filiere_id"], "svt", bank=bank)
        qs = [q for q in res["questions"] if q["key"] and not q["key"].isalpha()]
        assert res["definitions"] == [] and res["principes"] and isinstance(res["methode"], list)
        answered = {it.key for be in bank.exercises if be.exo["id"] == r["id"]
                    for it in be.questions if not it.no_answer}
        for q in res["questions"]:
            if q["match"] is not None:
                # une réponse seulement si le corrigé de cet exercice en a une
                assert q["match"]["id"] == r["id"] and q["match"]["key"] in answered, (r["id"], q)
            if q["tombee"]:
                assert q["tombee"]["id"] == r["id"], (r["id"], q)
        found = sum(1 for q in qs if q["tombee"])
        assert found >= 0.8 * len(qs), (r["id"], found, len(qs))


def test_autre_serie_ou_matiere(bank):
    r = svt_sujets.rows()[0]
    autre = "C" if r["filiere_id"] == "D" else "D"
    res = qb.match_questions(r["ennonce_complet"], autre, "svt", bank=bank)
    assert not any(q["tombee"] for q in res["questions"])
    res = qb.match_questions(r["ennonce_complet"], r["filiere_id"], "math", bank=bank)
    assert not any(q["tombee"] for q in res["questions"])


def test_question_seule_sans_contexte(bank):
    """Une consigne générique seule (« Justifiez. ») ne se rattache à rien."""
    res = qb.match_questions("1- Citez l'origine de l'histamine.", "D", "svt", bank=bank)
    assert not any(q["tombee"] for q in res["questions"]) or all(
        q["tombee"]["id"].startswith("bac-d-") for q in res["questions"] if q["tombee"])


# ─── Recherche écrite ──────────────────────────────────────────────────────

def test_recherche_svt():
    rows = svt_sujets.rows()
    r = rows[0]
    out = catalog_search.search(
        svt_sujets.with_verified_svt([]), scan_match.ExerciseIndex([]),
        f"svt {r['chapitre']} {r['annee']}",
        default_filiere=r["filiere_id"],
        is_published=lambda f, m, c: m == "svt",
        chapters_of=lambda e: set([e.get("chapitre") or ""] + list(e.get("chapitres") or [])) - {""},
        canon_matiere=qb.canon_matiere, registry={},
        extra_index=scan_match.ExerciseIndex(rows),
    )
    ids = [x["id"] for x in out["results"]]
    assert r["id"] in ids
    by_id = {x["id"]: x for x in rows}
    for x in out["results"]:
        assert x["enonce"] == ""
        assert (x["correction"] is None) == (not by_id[x["id"]]["correction"])


def test_numero_illisible_sur_le_scan():
    # « [?]- » marque un numéro de question coupé sur le scan : chaque ligne reste une question
    _, qs = qb.split_student("A- On excite deux fibres.\n[?]-Tracer les courbes. (1pt)\n[?]-Définir la rhéobase. (1pt)\n"
                             "[?]-A = 18mm ; S2-B = 36mm.\n[?]u temps t2, on applique.")
    assert [q.key for q in qs if q.kind == "q"] == ["A.?", "A.?"]


def test_numero_illisible_suivi_d_une_majuscule_seule():
    _, qs = qb.split_student("Texte.\n[?]-A votre avis, quel est le phénomène ? (1pt)\n[?]-uelles sont les cellules ? (1pt)")
    assert [q.key for q in qs if q.kind == "q"] == ["?", "?"]
