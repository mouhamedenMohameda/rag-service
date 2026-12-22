"""Lecture partagée des fichiers JSON du service (annales, cours, registre…).

Avant, chaque demande d'élève relisait et décodait les fichiers entiers
(environ 5 Mo). Ici, l'objet décodé est gardé en mémoire et relu seulement quand
le fichier change sur le disque : espace admin, script ou rsync.

L'objet renvoyé est PARTAGÉ entre toutes les demandes : lecture seule. Les
routes admin, qui modifient puis enregistrent, gardent ``store.load()``.
"""
from __future__ import annotations

import threading
from pathlib import Path
from typing import Any, Callable

_guard = threading.Lock()
_locks: dict[str, threading.Lock] = {}
_cache: dict[str, tuple[tuple, Any]] = {}


def _version(path: Path) -> tuple:
    """Change à chaque enregistrement (écriture atomique = nouvel inode)."""
    try:
        st = path.stat()
    except FileNotFoundError:
        return (0, 0, 0)
    return (st.st_mtime_ns, st.st_size, st.st_ino)


def load_shared(path: Path, load: Callable[[], Any]) -> Any:
    """``load()`` gardé en mémoire tant que ``path`` n'a pas changé.

    Une seule lecture à la fois par fichier : après une modification, les
    demandes simultanées attendent la même lecture. Une erreur n'est pas gardée.
    """
    key = str(path)
    version = _version(path)
    hit = _cache.get(key)
    if hit and hit[0] == version:
        return hit[1]
    with _guard:
        lock = _locks.setdefault(key, threading.Lock())
    with lock:
        # Version relevée AVANT la lecture : si le fichier change pendant la
        # lecture, la demande suivante le relira.
        version = _version(path)
        hit = _cache.get(key)
        if hit and hit[0] == version:
            return hit[1]
        value = load()
        _cache[key] = (version, value)
        return value
