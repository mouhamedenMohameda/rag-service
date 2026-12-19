#!/usr/bin/env python3
"""Ranger les annales de SVT (PDF) sous des noms fixes.

À lancer sur le Mac, depuis le dossier rag-service :

    python3 scripts/ranger_annales_svt.py            # montre ce qui serait copié
    python3 scripts/ranger_annales_svt.py --copier   # copie pour de vrai

Lit les PDF de ~/Documents/Bac/drive_archive/annals/Science naturelle (sujets
dans « bac c » et « bac d », corrigés dans « les corrigee », PDF de Telegram
dans « telegram-a-verifier » ; le dossier se change avec --source), devine pour
chacun la série, l'année, la session et s'il s'agit du sujet ou du corrigé
(annales_svt.classify_source_name), puis le COPIE dans
~/Documents/Bac/drive_archive/annales_svt/<C|D>/ :

    SVT_D_2019_sn_sujet.pdf, SVT_D_2024_sn_corrige_nonofficiel.pdf,
    SVT_D_2025_sn_sujet_ressaisi.pdf, SVT_D_recueil_2000-2010_corrige_nonofficiel.pdf…

Rien n'est effacé ni déplacé, et un fichier déjà rangé n'est jamais écrasé.
Sont écartés, avec la raison affichée : les pages blanches (corrigés D 2012,
2013 et 2020 sn), le cahier commercial C 2010-2020, le corrigé de physique rangé
par erreur, le sujet C 2024 sc retapé (figure fausse), les PDF de moins de 5 Ko
et les copies identiques.

Ensuite, envoyer le dossier sur le serveur (DEPLOY.md, « Annales de SVT ») :

    rsync -avh ~/Documents/Bac/drive_archive/annales_svt/ \\
      root@5.189.153.144:/opt/rag-service/pdfs/annales_svt/
"""
from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from annales_pdf import MIN_BYTES  # noqa: E402
from annales_svt import EXAM_RE, RECUEIL_RE, classify_source_name  # noqa: E402
from ranger_annales_pc import is_pdf, plan, table  # noqa: E402

HOME = Path.home()
DEFAULT_SOURCES = [HOME / "Documents/Bac/drive_archive/annals/Science naturelle"]
DEFAULT_DEST = HOME / "Documents/Bac/drive_archive/annales_svt"


def collect(sources: list[Path], dest: Path, classify=classify_source_name) -> tuple[dict, list[tuple[Path, str]]]:
    """{clé (Exam|Recueil): [chemins]} et la liste des fichiers écartés avec la raison.

    ``classify`` : le classement de la matière (annales_svt ou annales_maths).
    """
    found: dict = {}
    skipped: list[tuple[Path, str]] = []
    for src in sources:
        if not src.is_dir():
            continue
        for p in sorted(src.rglob("*")):
            if not p.is_file() or not p.name.lower().endswith(".pdf"):
                continue
            if dest in p.parents:
                continue
            parents = [x.name for x in p.parents][:4]
            key, why = classify(p.name, parents)
            if key is None:
                skipped.append((p, why or "nom illisible (série, année ou session) : à renommer à la main"))
                continue
            if p.stat().st_size < MIN_BYTES:
                skipped.append((p, "vide"))
                continue
            if not is_pdf(p):
                skipped.append((p, "pas un vrai PDF"))
                continue
            found.setdefault(key, []).append(p)
    return found, skipped


def main(
    doc: str = __doc__,
    classify=classify_source_name,
    exam_re=EXAM_RE,
    recueil_re=RECUEIL_RE,
    default_sources: list[Path] = DEFAULT_SOURCES,
    default_dest: Path = DEFAULT_DEST,
) -> int:
    ap = argparse.ArgumentParser(description=doc, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--copier", action="store_true", help="copier pour de vrai (sinon : seulement montrer)")
    ap.add_argument("--source", action="append", type=Path, help="dossier à lire (plusieurs possibles)")
    ap.add_argument("--dest", type=Path, default=default_dest)
    args = ap.parse_args()
    sources = args.source or default_sources
    dest = args.dest.expanduser()

    found, skipped = collect([s.expanduser() for s in sources], dest, classify)
    todo = plan(found, dest)
    for src, dst in todo:
        print(f"{'copie' if args.copier else 'à copier'} : {src}  →  {dst.parent.name}/{dst.name}")
        if args.copier:
            dst.parent.mkdir(parents=True, exist_ok=True)
            if not dst.exists():  # jamais d'écrasement
                shutil.copy2(src, dst)
    for p, why in skipped:
        print(f"écarté ({why}) : {p}")
    print(f"\n{len(todo)} fichier(s) {'copiés' if args.copier else 'à copier'} dans {dest}")
    print(table(dest, [] if args.copier else todo, exam_re, recueil_re))
    if not args.copier and todo:
        print("\nRien n'a été copié. Relance avec --copier pour le faire.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
