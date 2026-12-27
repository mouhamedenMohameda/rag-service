"""Chargement de la physique-chimie, rejoué sur une copie de la base du serveur.

La base de test reproduit l'état du serveur au 17/12/2026 (sortie de
deploy_content.sh et relevé des chapitres et des cases fait sur le serveur) : sujets C 2013 et C 2014 complémentaires présents avec leur
texte OCR, aucune case pour C 2015 complémentaire ni pour D 2026, chapitres PC
déjà utilisés par la base (SERVEUR_CHAPITRES_PC). On y rejoue les étapes de
deploy_content.sh pour tous les modules pc_*.py de content/ : un module qui ne
se charge pas du premier coup fait échouer la CI.

Lancer depuis rag-service/ :  python -m pytest tests/test_chargement_pc.py -q
"""
from __future__ import annotations

import importlib
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "content"))
sys.path.insert(0, str(ROOT / "scripts"))

import pc_chapitres as pc  # noqa: E402
from seed_content_skeletons import anciens_ids, plan  # noqa: E402

# Chapitres PC présents dans la base du serveur (exercices non vérifiés compris).
SERVEUR_CHAPITRES_PC = [
    "Chimie Organique", "Cinétique chimique", "Équilibres chimiques et pH des solutions aqueuses",
    "Acides et Bases", "Cinématique et lois de Newton", "Force de Lorentz et effet Hall",
    "Réactions d'estérification et d'hydrolyse", "Ondes mécaniques", "Mécanique de Newton", "Auto-induction",
    "Chimie Organique - Esters", "Gravitation et Satellites", "Induction et auto-induction électromagnétique",
    "Effet photoélectrique (Dualité onde-corpuscule)", "Électricité", "Champ magnétique",
    "Oscillations électriques (RLC)", "Circuits RLC (Régime transitoire et sinusoïdal)", "Solutions tampons",
    "Oscillations mécaniques", "Physique Nucléaire", "Ondes et Lumière", "Mécanique",
    "Radioactivité et réactions nucléaires", "Oscillations électriques", "Lumière",
    "Chimie Organique - Alcools et dérivés", "Chimie Organique - Amines et amides",
    "Mouvements dans des champs uniformes",
]


def test_chapitres_du_contenu_sont_ceux_de_la_base():
    """Le contenu vérifié est rangé sous des chapitres qui existent déjà sur le
    serveur : pas de nouveau chapitre en double dans le catalogue des élèves."""
    assert set(pc.CHAPITRES) <= set(SERVEUR_CHAPITRES_PC), set(pc.CHAPITRES) - set(SERVEUR_CHAPITRES_PC)

# Exercices de content/ que le serveur avait déjà, avec leur texte OCR.
SERVEUR_OCR = [f"bac-c-2013-sc-pc-ex{n}" for n in range(1, 6)] + [f"bac-c-2014-sc-pc-ex{n}" for n in range(1, 6)]

PC_MODULES = sorted(
    p.stem for p in (ROOT / "content").glob("pc_*.py")
    if hasattr(importlib.import_module(p.stem), "ENONCES")
)


def _exo(eid: str, **extra) -> dict:
    f, annee, sess, mat, ex = eid.split("-")[1:]
    return {"id": eid, "filiere_id": f.upper(), "matiere_id": mat, "annee": int(annee),
            "session": "Normale" if sess == "sn" else "Complémentaire",
            "exercice_numero": int(ex[2:]), "ennonce_complet": "", "correction": "",
            "chapitre": "", "validated_by_admin": False, "is_skeleton": False, **extra}


def base_serveur() -> list[dict]:
    data = []
    # Autres exercices PC (non vérifiés) qui donnent à la base ses chapitres.
    for i, ch in enumerate(SERVEUR_CHAPITRES_PC):
        data.append(_exo(f"bac-c-2001-sn-pc-ex{i + 1}", chapitre=ch, chapitres=[ch],
                         ennonce_complet="Texte OCR d'un ancien sujet, jamais vérifié, assez long."))
    # Énoncés déjà chargés depuis pc_cinematique (premier déploiement).
    cin = importlib.import_module("pc_cinematique")
    for eid, it in cin.ENONCES.items():
        data.append(_exo(eid, chapitre=it["chapitre"], chapitres=[it["chapitre"], *it["chapitres"]],
                         ennonce_complet=it["enonce"], ennonce_ocr="ancien texte OCR"))
    for eid in SERVEUR_OCR:
        data.append(_exo(eid, chapitre="Chimie Organique",
                         ennonce_complet=f"Texte OCR brut de {eid}, jamais relu par personne."))
    # Cases du serveur qui portent un autre id (ne doivent pas bloquer les autres).
    data.append(_exo("bac-c-2013-sn-pc-ex4"))
    data.append({**_exo("bac-c-2013-sn-pc-ex1"), "id": "chimie-2013-sn-ex1"})
    return data


def _run(script: str, *args: str, base: Path) -> subprocess.CompletedProcess:
    env = {**os.environ, "RAG_JSON_BAC": str(base)}
    return subprocess.run([sys.executable, str(ROOT / "scripts" / script), *args],
                          cwd=ROOT, env=env, capture_output=True, text=True)


def deployer(base: Path) -> str:
    """Les étapes de deploy_content.sh pour la physique-chimie ; échoue au premier ✗."""
    out = []
    steps = [("seed_content_skeletons.py", "--apply")]
    steps += [("load_enonces.py", m, "--apply") for m in PC_MODULES]
    steps += [("load_corrections.py", m, "--apply") for m in PC_MODULES]
    for script, *args in steps:
        r = _run(script, *args, base=base)
        texte = r.stdout + r.stderr
        lignes = [ligne for ligne in texte.splitlines() if "✗" in ligne or "Arrêt" in ligne]
        assert r.returncode == 0 and not lignes, f"{script} {' '.join(args)} :\n{texte}"
        out.append(texte)
    return "\n".join(out)


def test_premier_deploiement_charge_tout(tmp_path):
    base = tmp_path / "json_bac.json"
    base.write_text(json.dumps(base_serveur(), ensure_ascii=False), encoding="utf-8")
    deployer(base)
    by_id = {e["id"]: e for e in json.loads(base.read_text(encoding="utf-8"))}
    for m in PC_MODULES:
        mod = importlib.import_module(m)
        for eid, it in mod.ENONCES.items():
            e = by_id[eid]
            assert e["ennonce_complet"].strip() == it["enonce"].strip(), eid
            assert e["chapitre"] == it["chapitre"], eid
            assert e["correction"].strip() == mod.CORRECTIONS[eid]["correction"].strip(), eid
            assert e["is_skeleton"] is False and e["validated_by_admin"] is False, eid
    # Le texte OCR est mis de côté, pas perdu.
    assert by_id["bac-c-2013-sc-pc-ex1"]["ennonce_ocr"].startswith("Texte OCR brut")


def test_second_deploiement_ne_change_rien(tmp_path):
    base = tmp_path / "json_bac.json"
    base.write_text(json.dumps(base_serveur(), ensure_ascii=False), encoding="utf-8")
    deployer(base)
    avant = base.read_text(encoding="utf-8")
    out = deployer(base)
    assert "\n  + " not in out
    assert json.loads(base.read_text(encoding="utf-8")) == json.loads(avant)


def test_retouches_et_validation_de_l_admin_jamais_ecrasees(tmp_path):
    base = tmp_path / "json_bac.json"
    base.write_text(json.dumps(base_serveur(), ensure_ascii=False), encoding="utf-8")
    deployer(base)
    data = json.loads(base.read_text(encoding="utf-8"))
    by_id = {e["id"]: e for e in data}
    retouche = "Énoncé retouché par l'admin dans l'interface, à garder tel quel."
    by_id["bac-c-2015-sc-pc-ex2"]["ennonce_complet"] = retouche
    by_id["bac-c-2015-sc-pc-ex2"]["correction"] = ""
    by_id["bac-c-2013-sc-pc-ex3"]["validated_by_admin"] = True
    by_id["bac-c-2013-sc-pc-ex3"]["correction"] = "Correction validée à la main."
    base.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    out = deployer(base)
    by_id = {e["id"]: e for e in json.loads(base.read_text(encoding="utf-8"))}
    assert by_id["bac-c-2015-sc-pc-ex2"]["ennonce_complet"] == retouche
    assert by_id["bac-c-2015-sc-pc-ex2"]["correction"] == ""
    assert "bac-c-2015-sc-pc-ex2 : énoncé retouché dans l'admin" in out
    assert by_id["bac-c-2013-sc-pc-ex3"]["correction"] == "Correction validée à la main."
    assert by_id["bac-c-2013-sc-pc-ex3"]["validated_by_admin"] is True


def test_pas_de_doublon_sous_un_autre_id():
    data = [{**_exo("bac-c-2015-sc-pc-ex3"), "id": "physique-2015-sc-ex3"}]
    to_add, errors = plan(data, ["bac-c-2015-sc-pc-ex3", "bac-c-2015-sc-pc-ex4"])
    assert [s["id"] for s in to_add] == ["bac-c-2015-sc-pc-ex4"]
    assert errors == []
    assert anciens_ids(data, ["bac-c-2015-sc-pc-ex3", "bac-c-2015-sc-pc-ex4"]) == {
        "bac-c-2015-sc-pc-ex3": "physique-2015-sc-ex3"}
    assert to_add[0]["is_skeleton"] is True and to_add[0]["session"] == "Complémentaire"


# Serveur au 27/12/2026 (simulation de seed_content_skeletons.py) : 25 exercices
# C SN de 2002 à 2013 sont en base sous des ids hérités. Deux cas pour 2002.
ANCIEN_OCR = "chimie-2002-sn-ex2"       # texte de l'ancienne extraction, sans correction
ANCIEN_VALIDE = "physique-2002-sn-ex3"  # validé à la main par l'admin


def test_ids_herites_charges_sans_doublon_ni_annee_bloquee(tmp_path):
    data = base_serveur()
    data.append({**_exo("bac-c-2002-sn-pc-ex2", chapitre="Chimie Organique",
                        ennonce_complet="Texte de l'ancienne extraction, jamais relu par personne."),
                 "id": ANCIEN_OCR})
    data.append({**_exo("bac-c-2002-sn-pc-ex3", chapitre="Mécanique", validated_by_admin=True,
                        ennonce_complet="Énoncé validé à la main par l'admin, à garder.",
                        correction="Correction validée à la main."),
                 "id": ANCIEN_VALIDE})
    base = tmp_path / "json_bac.json"
    base.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")

    sortie = []
    for script, *args in [("seed_content_skeletons.py", "--apply"),
                          ("load_enonces.py", "pc_corriges_2002", "--apply"),
                          ("load_corrections.py", "pc_corriges_2002", "--apply")]:
        r = _run(script, *args, base=base)
        texte = r.stdout + r.stderr
        assert r.returncode == 0 and "✗" not in texte, f"{script} {' '.join(args)} :\n{texte}"
        sortie.append(texte)
    assert "déjà en base sous « chimie-2002-sn-ex2 »" in sortie[0]

    by_id = {e["id"]: e for e in json.loads(base.read_text(encoding="utf-8"))}
    # Pas de doublon sous l'id du module.
    assert "bac-c-2002-sn-pc-ex2" not in by_id and "bac-c-2002-sn-pc-ex3" not in by_id
    mod = importlib.import_module("pc_corriges_2002")
    # L'ancien texte est remplacé par l'énoncé vérifié, et gardé à côté.
    e = by_id[ANCIEN_OCR]
    assert e["ennonce_complet"].strip() == mod.ENONCES["bac-c-2002-sn-pc-ex2"]["enonce"].strip()
    assert e["ennonce_ocr"].startswith("Texte de l'ancienne extraction")
    assert e["correction"].strip() == mod.CORRECTIONS["bac-c-2002-sn-pc-ex2"]["correction"].strip()
    # L'exercice validé par l'admin n'est pas touché.
    v = by_id[ANCIEN_VALIDE]
    assert v["ennonce_complet"] == "Énoncé validé à la main par l'admin, à garder."
    assert v["correction"] == "Correction validée à la main." and v["validated_by_admin"] is True
    # Le reste de l'année se charge (avant : « rien n'a été écrit » pour tout le module).
    for eid in mod.ENONCES:
        if eid in ("bac-c-2002-sn-pc-ex2", "bac-c-2002-sn-pc-ex3"):
            continue
        assert by_id[eid]["ennonce_complet"].strip() == mod.ENONCES[eid]["enonce"].strip(), eid

    # Publication : l'exercice chargé sous l'id hérité est reconnu comme vérifié.
    r = _run("validate_and_publish.py", "--filiere", "C", "--matiere", "pc", "--apply", base=base)
    assert r.returncode == 0, r.stdout + r.stderr
    assert {e["id"]: e for e in json.loads(base.read_text(encoding="utf-8"))}[ANCIEN_OCR]["validated_by_admin"] is True

    # Second passage : rien ne change.
    avant = base.read_text(encoding="utf-8")
    for script, *args in [("seed_content_skeletons.py", "--apply"),
                          ("load_enonces.py", "pc_corriges_2002", "--apply"),
                          ("load_corrections.py", "pc_corriges_2002", "--apply")]:
        r = _run(script, *args, base=base)
        assert r.returncode == 0 and "\n  + " not in r.stdout, r.stdout
    assert json.loads(base.read_text(encoding="utf-8")) == json.loads(avant)
