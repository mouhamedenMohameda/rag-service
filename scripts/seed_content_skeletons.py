"""Crée la « case vide » (squelette) de chaque exercice de content/ absent de la base.

load_enonces.py n'écrit que dans un exercice qui existe déjà : un sujet dont la
base n'a pas encore les cases (par exemple un sujet de physique-chimie récent)
donne « exercice introuvable ». Ce script crée exactement les cases dont les
modules de content/ ont besoin, avec l'id du module, et rien d'autre.

Règles :
  - id attendu : bac-<c|d>-<année>-<sn|sc>-<math|pc|svt>-ex<n> ;
  - une entrée existante n'est jamais modifiée ;
  - si la base a déjà cet exercice (même série, matière, année, session et
    numéro) sous un AUTRE id (ids hérités comme « chimie-2002-sn-ex2 »), rien
    n'est créé : un doublon montrerait deux fois l'exercice aux élèves.
    load_enonces.py et load_corrections.py chargent alors le contenu sous
    l'ancien id (anciens_ids) ;
  - squelette identique à celui de seed_skeletons.py ; sauvegarde avant écriture.

    python scripts/seed_content_skeletons.py            # simulation
    python scripts/seed_content_skeletons.py --apply
    python scripts/seed_content_skeletons.py pc_2025 --apply   # un seul module
"""
from __future__ import annotations

import argparse
import importlib
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "content"))
sys.path.insert(0, str(ROOT / "scripts"))

from admin_api import AdminStore  # noqa: E402
from seed_skeletons import MATIERES, SESSIONS, build_skeleton, composite_key  # noqa: E402

ID_RE = re.compile(r"^bac-([cd])-(\d{4})-(sn|sc)-(math|pc|svt)-ex(\d+)$")


def content_ids(modules: list[str] | None = None) -> list[str]:
    """Ids des ENONCES des modules de content/ (tous, ou ceux nommés)."""
    names = modules or [p.stem for p in sorted((ROOT / "content").glob("*.py")) if not p.stem.startswith("_")]
    out: list[str] = []
    for name in names:
        m = importlib.import_module(name)
        for eid in getattr(m, "ENONCES", {}):
            if eid not in out:
                out.append(eid)
    return out


def _squelette(eid: str) -> dict | None:
    """Squelette qu'aurait l'exercice ``eid`` (None si l'id est hors format)."""
    mt = ID_RE.match(eid)
    if not mt:
        return None
    f, annee, sess, mat, num = mt.group(1).upper(), int(mt.group(2)), mt.group(3), mt.group(4), int(mt.group(5))
    sessions = {code: name for name, code in SESSIONS}
    return build_skeleton(f, annee, sessions[sess], sess, mat, dict(MATIERES)[mat], num)


def anciens_ids(data: list[dict], ids) -> dict[str, str]:
    """Id du module → id déjà en base pour le MÊME exercice (série, matière,
    année, session, numéro), quand l'id du module n'y est pas.

    Exemple : la base du serveur a la physique-chimie C 2002-2013 sous des ids
    hérités (« chimie-2002-sn-ex2 »). Le contenu vérifié de content/ se charge
    alors sous cet ancien id : ni doublon, ni année entière bloquée."""
    present = {e.get("id") for e in data}
    by_key: dict[tuple, str] = {}
    for e in data:
        by_key.setdefault(composite_key(e), e.get("id"))
    out: dict[str, str] = {}
    for eid in ids:
        if eid in present:
            continue
        sk = _squelette(eid)
        other = by_key.get(composite_key(sk)) if sk else None
        if other:
            out[eid] = other
    return out


def plan(data: list[dict], ids: list[str]) -> tuple[list[dict], list[str]]:
    """(squelettes à créer, erreurs). Ne modifie pas ``data``."""
    by_id = {e.get("id") for e in data}
    by_key: dict[tuple, str] = {}
    for e in data:
        by_key.setdefault(composite_key(e), e.get("id"))
    labels = dict(MATIERES)
    sessions = {code: name for name, code in SESSIONS}
    to_add, errors = [], []
    for eid in ids:
        if eid in by_id:
            continue
        mt = ID_RE.match(eid)
        if not mt:
            errors.append(f"{eid} : id hors format, squelette non créé")
            continue
        f, annee, sess, mat, num = mt.group(1).upper(), int(mt.group(2)), mt.group(3), mt.group(4), int(mt.group(5))
        sk = build_skeleton(f, annee, sessions[sess], sess, mat, labels[mat], num)
        if by_key.get(composite_key(sk)):
            # Déjà en base sous un autre id : load_enonces / load_corrections
            # écrivent sous cet id-là (anciens_ids), sans créer de doublon.
            continue
        to_add.append(sk)
        by_key[composite_key(sk)] = eid
    return to_add, errors


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("modules", nargs="*", help="modules de content/ (défaut : tous)")
    ap.add_argument("--apply", action="store_true", help="écrire (sinon simulation)")
    a = ap.parse_args()

    json_path = Path(os.environ.get("RAG_JSON_BAC", ROOT / "json_bac.json")).resolve()
    store = AdminStore(json_path=json_path, backup_dir=json_path.parent / "json_backups")
    data = store.load()
    to_add, errors = plan(data, content_ids(a.modules or None))
    for s in to_add:
        print(f"  + {s['id']}")
    for eid, other in anciens_ids(data, content_ids(a.modules or None)).items():
        print(f"  = {eid} : déjà en base sous « {other} », chargé sous cet id (pas de doublon)")
    for err in errors:
        print(f"  ✗ {err}")
    if not a.apply:
        print(f"\nSimulation : {len(to_add)} squelette(s) à créer, {len(errors)} erreur(s). Rien n'est écrit.")
        return 1 if errors else 0
    if to_add:
        store.save(data + to_add)
    print(f"\nÉcrit : {len(to_add)} squelette(s), {len(errors)} erreur(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
