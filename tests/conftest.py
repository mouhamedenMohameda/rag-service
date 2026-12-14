"""Ces deux fichiers de tests lisent les données de production (json_bac.json,
cours.json…), qui vivent sur le serveur et ne sont pas dans le dépôt.
Sans elles (par exemple dans la CI GitHub), on ne les collecte pas."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_DONNEES = ("json_bac.json", "notions_registry.json", "notions_map.json", "cours.json")

collect_ignore = []
if not all((ROOT / nom).exists() for nom in _DONNEES):
    collect_ignore = ["test_admin_chapters.py", "test_catalog_search.py"]
