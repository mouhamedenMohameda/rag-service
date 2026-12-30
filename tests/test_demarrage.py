"""Le serveur complet démarre et répond : une erreur au montage d'une route
(lifespan de server.py) met en panne toutes les annales, pas seulement la route."""
import json

import pytest

pytest.importorskip("chromadb")
from fastapi.testclient import TestClient

CLE = {"X-Api-Key": "cle-test"}


@pytest.fixture()
def client(tmp_path, monkeypatch):
    (tmp_path / "json_bac.json").write_text("[]", encoding="utf-8")
    (tmp_path / "notions_registry.json").write_text(json.dumps({}), encoding="utf-8")
    for k, v in {
        "RAG_S2S_KEY": CLE["X-Api-Key"],
        "OPENAI_API_KEY": "sk-test",
        "RAG_CHROMA_DIR": str(tmp_path / "chroma"),
        "RAG_PDF_ROOT": str(tmp_path / "pdfs"),
        "RAG_JSON_BAC": str(tmp_path / "json_bac.json"),
    }.items():
        monkeypatch.setenv(k, v)
    import server

    with TestClient(server.app) as c:
        yield c


def test_le_serveur_demarre_et_repond(client):
    assert client.get("/health").json()["ok"] is True
    for route in ("annales", "annales-pc", "annales-svt", "annales-maths"):
        assert client.get(f"/catalog/{route}?filiere=C", headers=CLE).status_code == 200, route
    # Le corps JSON est bien lu comme un corps, pas comme un paramètre d'adresse.
    r = client.put("/admin/correcteur/reglages", headers=CLE, json={"fiches_cours": True})
    assert r.status_code == 200 and r.json() == {"fiches_cours": True}
    r = client.post("/admin/correcteur/alertes", headers=CLE, json={"matiere": "math"})
    assert r.status_code == 200 and r.json() == {"alertes": []}
