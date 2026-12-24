"""PC vérifiée contre ses PDF, énoncés seuls (pc_sujets.py) : fichiers, renvois
vers content/, remplacement de la PC non vérifiée, badge sans réponse.

Lancer depuis rag-service/ :  python -m pytest -q tests/test_pc_sujets.py
"""
import json
import re
import shutil
import sys
from difflib import SequenceMatcher
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import pc_sujets  # noqa: E402
import question_bank as qb  # noqa: E402
from questions_offline import ocr_noise  # noqa: E402

DIR = pc_sujets.DEFAULT_DIR


def _files():
    return sorted(DIR.glob("PC_*.md"))


def test_dossier_non_vide():
    assert _files(), "content/pc_sujets/ doit contenir au moins une épreuve"


@pytest.mark.parametrize("path", _files(), ids=lambda p: p.stem)
def test_epreuve_lisible_et_verifiee(path):
    s = pc_sujets.parse(path)
    fiche = pc_sujets.load_verification(DIR).get(s["nom"])
    assert pc_sujets.verified(fiche), f"{s['nom']} : fiche de vérification incomplète"
    assert fiche["pdf"] == s["fichier"]
    assert 0.5 <= fiche["accord_ocr"] <= 1.0
    # mots de la transcription retrouvés dans la lecture OCR indépendante ; le
    # reste (souvent l'en-tête et les formules, que l'OCR lit mal) est relu à la
    # main sur une capture agrandie et noté dans « ecarts_relus »
    assert fiche.get("mots_retrouves_ocr", 0) >= 0.9, fiche.get("mots_retrouves_ocr")
    done = pc_sujets.content_ids()
    for e in s["exercices"]:
        eid = pc_sujets.exercise_id(s["serie"], s["annee"], s["session"], e["numero"])
        if e["ref"]:
            assert eid in done, f"{eid} : renvoi vers un exercice absent de content/"
            continue
        assert eid not in done, f"{eid} : déjà corrigé dans content/, écrire « ## Exercice N = {eid} »"
        _, qs = qb.split_student(e["enonce"])
        assert any(q.kind == "q" for q in qs), f"{eid} : aucune question découpée"
        assert e["enonce"].count("$") % 2 == 0, f"{eid} : « $ » non fermé"


def _content_enonces() -> dict:
    return {e["id"]: e["ennonce_complet"] for e in qb.load_content_exercises() if e["matiere_id"] == "pc"}


def test_renvois_et_numeros_alignes_sur_content():
    """Un sujet vérifié ne doit pas décaler les numéros : l'exercice N d'une
    épreuve déjà en partie dans content/ n'y est pas un autre exercice."""
    ce = _content_enonces()
    for s in pc_sujets.sujets():
        for e in s["exercices"]:
            eid = pc_sujets.exercise_id(s["serie"], s["annee"], s["session"], e["numero"])
            if e["ref"]:
                assert ce.get(eid, "").strip(), eid
            # les autres exercices de l'épreuve ne recopient pas un exercice de content/
            else:
                for cid, txt in ce.items():
                    if cid.rsplit("-ex", 1)[0] == eid.rsplit("-ex", 1)[0]:
                        a = re.findall(r"\w{4,}", e["enonce"].lower())[:60]
                        b = re.findall(r"\w{4,}", txt.lower())[:60]
                        assert SequenceMatcher(None, a, b).ratio() < 0.6, (eid, cid)


def test_fiches_sans_epreuve():
    assert set(pc_sujets.load_verification(DIR)) <= {p.stem for p in _files()}


def test_ids_uniques_et_format():
    rows = pc_sujets.rows()
    ids = [r["id"] for r in rows]
    assert len(ids) == len(set(ids))
    for r in rows:
        assert qb._ID_RX.match(r["id"]), r["id"]
        assert r["matiere_id"] == "pc" and r["verifie_pdf"] and r["correction"] == ""
        assert r["chapitre"] in pc_sujets.CHAPITRES


def _avec_exercice_libre(path) -> bool:
    """Le fichier garde au moins un exercice non renvoyé vers content/."""
    return any(l.startswith("## Exercice") and " = " not in l
               for l in path.read_text(encoding="utf-8").splitlines())


def test_sans_fiche_pas_charge(tmp_path):
    src = next(p for p in _files() if _avec_exercice_libre(p))
    shutil.copy(src, tmp_path / src.name)
    assert pc_sujets.rows(tmp_path) == []
    fiches = pc_sujets.load_verification(DIR)
    (tmp_path / "verification.json").write_text(json.dumps({src.stem: fiches[src.stem]}), encoding="utf-8")
    assert pc_sujets.rows(tmp_path)
    (tmp_path / "verification.json").write_text(
        json.dumps({src.stem: dict(fiches[src.stem], tableaux_relus=False)}), encoding="utf-8")
    assert pc_sujets.rows(tmp_path) == []


def test_erreurs_de_format(tmp_path):
    head = "---\nfichier: PC_D_2019_sn_sujet.pdf\nserie: D\nannee: 2019\nsession: sn\n---\n"
    bad = tmp_path / "PC_D_2019_sn.md"
    for body in ("## Exercice 2 — Chimie Organique\n" + "x " * 40,            # numérotation
                 "## Exercice 1 — Botanique\n" + "x " * 40,                    # chapitre inconnu
                 "## Exercice 1\n" + "x " * 40,                                # chapitre manquant
                 "## Exercice 1 = bac-d-2018-sn-pc-ex1\n",                     # renvoi d'une autre épreuve
                 "## Exercice 1 — Chimie Organique\nTableau : a | b\n" + "x " * 40):
        bad.write_text(head + body, encoding="utf-8")
        with pytest.raises(pc_sujets.SujetError):
            pc_sujets.parse(bad)


def test_remplace_la_pc_non_verifiee_de_la_meme_epreuve():
    # une épreuve qui garde un exercice sans corrigé dans content/
    s = next(s for s in pc_sujets.sujets() if any(not e["ref"] for e in s["exercices"]))
    sess = "normale" if s["session"] == "sn" else "complementaire"
    base = {"filiere_id": s["serie"], "annee": s["annee"], "session": sess, "matiere_id": "pc",
            "ennonce_complet": "texte OCR", "correction": "1) x", "validated_by_admin": True}
    done = pc_sujets.content_ids()
    ref = next((e for e in s["exercices"] if e["ref"]), None)
    libre = next(e for e in s["exercices"] if not e["ref"])  # un exercice non renvoyé vers content/
    data = [dict(base, id=pc_sujets.exercise_id(s["serie"], s["annee"], s["session"], libre["numero"])),
            dict(base, id="bac-x-ocr-sans-numero"),
            dict(base, id="autre-annee", annee=s["annee"] - 30),
            {"id": "m", "matiere_id": "math", "filiere_id": s["serie"], "annee": s["annee"], "session": sess}]
    if ref:
        data.append(dict(base, id=ref["ref"]))
    out = pc_sujets.with_verified_pc(data)
    ids = [e["id"] for e in out]
    assert "bac-x-ocr-sans-numero" not in ids and "autre-annee" in ids and "m" in ids
    for e in out:
        if e.get("matiere_id") == "pc" and pc_sujets._key(e) == (s["serie"], s["annee"], s["session"]):
            assert e.get("verifie_pdf") or e["id"] in done, e["id"]
    if ref:
        assert ids.count(ref["ref"]) == 1  # l'exercice corrigé de content/ reste celui du serveur
    assert len(ids) == len(set(ids))


@pytest.fixture(scope="module")
def bank():
    others = [e for e in qb.load_content_exercises()]
    return qb.QuestionBank(pc_sujets.rows() + others)


@pytest.mark.parametrize("noise", [False, True])
def test_reconnue_sans_reponse(bank, noise):
    for r in pc_sujets.rows():
        text = ocr_noise(r["ennonce_complet"]) if noise else r["ennonce_complet"]
        res = qb.match_questions(text, r["filiere_id"], "pc", bank=bank)
        qs = [q for q in res["questions"] if q["key"] and not q["key"].isalpha()]
        for q in res["questions"]:
            if q["tombee"] and q["tombee"]["id"] == r["id"]:
                assert q["match"] is None, "pas de réponse sans corrigé vérifié"
        found = sum(1 for q in qs if q["tombee"] and q["tombee"]["id"] == r["id"])
        assert found >= 0.7 * len(qs), (r["id"], found, len(qs))


def test_autre_serie(bank):
    r = pc_sujets.rows()[0]
    autre = "C" if r["filiere_id"] == "D" else "D"
    res = qb.match_questions(r["ennonce_complet"], autre, "pc", bank=bank)
    assert not any(q["tombee"] and q["tombee"]["id"] == r["id"] for q in res["questions"])
