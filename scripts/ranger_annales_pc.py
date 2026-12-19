#!/usr/bin/env python3
"""Ranger les annales de physique-chimie (PDF) sous des noms fixes.

À lancer sur le Mac, depuis le dossier rag-service :

    python3 scripts/ranger_annales_pc.py            # montre ce qui serait copié
    python3 scripts/ranger_annales_pc.py --copier   # copie pour de vrai

Lit les PDF de ~/Downloads et de ~/Documents/Bac/drive_archive/annals
(les dossiers se changent avec --source), devine pour chacun la série, l'année,
la session et s'il s'agit du sujet ou du corrigé (annales_pc.classify_source_name),
puis le COPIE dans ~/Documents/Bac/drive_archive/annales_pc/<C|D>/ :

    PC_C_2019_sn_sujet.pdf, PC_C_2019_sc_corrige.pdf, PC_D_recueil_2005-2014_corrige.pdf…

Rien n'est effacé ni déplacé, et un fichier déjà rangé n'est jamais écrasé.
Les PDF vides (moins de 5 Ko, Telegram en contient plusieurs) et les copies
identiques sont ignorés. Deux corrigés différents d'une même épreuve gardent
tous les deux leur place (…_corrige.pdf, …_corrige_2.pdf, le plus lourd d'abord).

À la fin : le tableau année × session × sujet/corrigé de chaque série et la
liste de ce qui manque. Ensuite, le rsync de DEPLOY.md envoie le dossier
annales_pc sur le serveur avec le reste de drive_archive.
"""
from __future__ import annotations

import argparse
import hashlib
import shutil
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from annales_pc import (  # noqa: E402
    EXAM_RE,
    FILIERES,
    MIN_BYTES,
    RECUEIL_RE,
    Exam,
    Recueil,
    classify_source_name,
    filiere_of_folder,
    is_pc_folder,
)

HOME = Path.home()
DEFAULT_SOURCES = [HOME / "Downloads", HOME / "Documents/Bac/drive_archive/annals"]
DEFAULT_DEST = HOME / "Documents/Bac/drive_archive/annales_pc"


def sha(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def is_pdf(p: Path) -> bool:
    with p.open("rb") as f:
        return f.read(5) == b"%PDF-"


def collect(sources: list[Path], dest: Path) -> tuple[dict, list[tuple[Path, str]]]:
    """{clé (Exam|Recueil): [chemins]} et la liste des fichiers écartés avec la raison."""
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
            key = classify_source_name(p.name, filiere_of_folder(parents), is_pc_folder(parents))
            if key is None:
                continue  # pas de la physique-chimie, ou nom illisible : on n'en parle pas
            size = p.stat().st_size
            if size < MIN_BYTES:
                skipped.append((p, "vide"))
                continue
            if not is_pdf(p):
                skipped.append((p, "pas un vrai PDF"))
                continue
            found.setdefault(key, []).append(p)
    return found, skipped


def plan(found: dict, dest: Path) -> list[tuple[Path, Path]]:
    """(source, destination) à copier : copies identiques retirées, le plus lourd en premier."""
    todo: list[tuple[Path, Path]] = []
    for key, paths in found.items():
        uniques: dict[str, Path] = {}
        for p in sorted(paths, key=lambda x: -x.stat().st_size):
            uniques.setdefault(sha(p), p)
        folder = dest / key.filiere
        existing = {sha(q) for q in folder.glob(key.canonical(1)[:-4] + "*.pdf")} if folder.is_dir() else set()
        n = 1
        for digest, p in uniques.items():
            if digest in existing:
                continue
            while (folder / key.canonical(n)).exists():
                n += 1
            todo.append((p, folder / key.canonical(n)))
            n += 1
    return sorted(todo, key=lambda t: t[1].name)


def table(dest: Path, todo: list[tuple[Path, Path]], exam_re=EXAM_RE, recueil_re=RECUEIL_RE) -> str:
    """Tableau par série : année, session, sujet, corrigé (après copie)."""
    names: dict[str, set[str]] = {f: set() for f in FILIERES}
    for f in FILIERES:
        if (dest / f).is_dir():
            names[f] |= {unicodedata.normalize("NFC", q.name) for q in (dest / f).iterdir()}
    for _, d in todo:
        names[d.parent.name].add(d.name)
    lines = []
    for f in FILIERES:
        cells: dict[tuple[int, str], dict[str, int]] = {}
        recueils = []
        for n in names[f]:
            m = exam_re.match(n)
            if m:
                c = cells.setdefault((int(m.group(2)), m.group(3)), {"sujet": 0, "corrige": 0})
                c[m.group(4)] += 1
            elif recueil_re.match(n):
                recueils.append(n)
        lines.append(f"\nSérie {f}")
        lines.append("  année  session        sujet  corrigé")
        manque = []
        years = sorted({y for y, _ in cells})
        for y in range(min(years), max(years) + 1) if years else []:
            for code, label in (("sn", "normale"), ("sc", "complémentaire")):
                c = cells.get((y, code), {"sujet": 0, "corrige": 0})
                s = "oui" if c["sujet"] else "—"
                k = f"oui ({c['corrige']})" if c["corrige"] > 1 else ("oui" if c["corrige"] else "—")
                lines.append(f"  {y}   {label:<14} {s:<6} {k}")
                if not c["sujet"]:
                    manque.append(f"sujet {y} {label}")
                if not c["corrige"]:
                    manque.append(f"corrigé {y} {label}")
        for r in sorted(recueils):
            lines.append(f"  recueil : {r}")
        lines.append("  manque : " + (", ".join(manque) if manque else "rien"))
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--copier", action="store_true", help="copier pour de vrai (sinon : seulement montrer)")
    ap.add_argument("--source", action="append", type=Path, help="dossier à lire (plusieurs possibles)")
    ap.add_argument("--dest", type=Path, default=DEFAULT_DEST)
    args = ap.parse_args()
    sources = args.source or DEFAULT_SOURCES
    dest = args.dest.expanduser()

    found, skipped = collect([s.expanduser() for s in sources], dest)
    todo = plan(found, dest)
    for src, dst in todo:
        print(f"{'copie' if args.copier else 'à copier'} : {src}  →  {dst.parent.name}/{dst.name}")
        if args.copier:
            dst.parent.mkdir(parents=True, exist_ok=True)
            if not dst.exists():  # jamais d'écrasement
                shutil.copy2(src, dst)
    for p, why in skipped:
        print(f"ignoré ({why}) : {p}")
    print(f"\n{len(todo)} fichier(s) {'copiés' if args.copier else 'à copier'} dans {dest}")
    print(table(dest, [] if args.copier else todo))
    if not args.copier and todo:
        print("\nRien n'a été copié. Relance avec --copier pour le faire.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
