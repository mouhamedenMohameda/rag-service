#!/usr/bin/env python3
"""Ranger les annales de maths (PDF) sous des noms fixes.

À lancer sur le Mac, depuis le dossier rag-service :

    python3 scripts/ranger_annales_maths.py            # montre ce qui serait copié
    python3 scripts/ranger_annales_maths.py --copier   # copie pour de vrai

Lit les PDF de ~/Documents/Bac/drive_archive/annals/Sujets corrigés math
(l'archive qui a servi à retaper les exercices ; sujets dans « bac c » et
« bac d », corrigés dans « les corrigee » ; le dossier se change avec --source),
devine pour chacun la série, l'année, la session et s'il s'agit du sujet ou du
corrigé (annales_maths.classify_source_name), puis le COPIE dans
~/Documents/Bac/drive_archive/annales_maths/<C|D>/ :

    MATH_C_2019_sn_sujet.pdf, MATH_D_2021_sc_corrige.pdf, MATH_C_recueil_2016-2025.pdf…

Rien n'est effacé ni déplacé, et un fichier déjà rangé n'est jamais écrasé.
Les fichiers au nom illisible (série, année ou session absente) sont listés
« écartés » : les renommer à la main, ou les ranger directement dans
annales_maths/ sous un nom fixe. Les PDF de moins de 5 Ko et les copies
identiques sont ignorés.

Ensuite, envoyer le dossier sur le serveur (DEPLOY.md, « Annales de maths ») :

    rsync -avh ~/Documents/Bac/drive_archive/annales_maths/ \\
      root@5.189.153.144:/opt/rag-service/pdfs/annales_maths/
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from annales_maths import EXAM_RE, RECUEIL_RE, classify_source_name  # noqa: E402
from ranger_annales_svt import main as ranger  # noqa: E402

HOME = Path.home()
DEFAULT_SOURCES = [HOME / "Documents/Bac/drive_archive/annals/Sujets corrigés math"]
DEFAULT_DEST = HOME / "Documents/Bac/drive_archive/annales_maths"


if __name__ == "__main__":
    sys.exit(ranger(__doc__, classify_source_name, EXAM_RE, RECUEIL_RE, DEFAULT_SOURCES, DEFAULT_DEST))
