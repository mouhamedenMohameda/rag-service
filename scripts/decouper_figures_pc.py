"""Découpe les figures des sujets de physique-chimie (lignes @fig de content/pc_corriges/).

    python3 scripts/decouper_figures_pc.py            # figures absentes seulement
    python3 scripts/decouper_figures_pc.py --tout     # refaire toutes celles du module

Lit drive_archive/annales_pc/<C|D>/, écrit app/public/static/figures/pc/.
Demande pdftoppm (poppler) et Pillow. Zones en pixels à 110 dpi ; découpe à 220 dpi.
"""
from __future__ import annotations

import argparse
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "content")]


def main() -> int:
    from PIL import Image, ImageOps

    import pc_annales

    ap = argparse.ArgumentParser()
    ap.add_argument("--tout", action="store_true")
    ap.add_argument("--pdf", default=str(ROOT.parent / "drive_archive" / "annales_pc"))
    ap.add_argument("--sortie", default=str(ROOT.parent / "app" / "public" / "static" / "figures" / "pc"))
    a = ap.parse_args()
    sortie = Path(a.sortie)
    todo = [f for f in pc_annales.FIGURES if a.tout or not (sortie / f["fichier"]).exists()]
    pages = sorted({(f["pdf"], f["page"]) for f in todo})
    with tempfile.TemporaryDirectory() as tmp:
        def rendre(pp):
            pdf, page = pp
            base = Path(tmp) / f"{pdf[:-4]}-{page}"
            subprocess.run(["pdftoppm", "-r", "220", "-f", str(page), "-l", str(page), "-singlefile", "-png",
                            str(Path(a.pdf) / pdf.split("_")[1] / pdf), str(base)], check=True)
        with ThreadPoolExecutor(3) as ex:
            list(ex.map(rendre, pages))
        for f in todo:
            im = Image.open(Path(tmp) / f"{f['pdf'][:-4]}-{f['page']}.png").convert("L")
            for c in f["caches"]:
                im.paste(255, [2 * v for v in c])
            im = ImageOps.autocontrast(im.crop([2 * v for v in f["zone"]]), cutoff=1)
            im.save(sortie / f["fichier"], quality=82, optimize=True)
            print("+", f["fichier"], im.size)
    print(f"{len(todo)} figure(s) découpée(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
