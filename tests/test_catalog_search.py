"""Tests de la recherche élève par question écrite (/catalog/search), sur une COPIE des données.

Lancer depuis rag-service/ :  python tests/test_catalog_search.py
"""
import sys, json, tempfile, shutil
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT)); sys.path.insert(0, str(ROOT / "tests"))
from test_admin_chapters import make_client, H, BODY
from catalog_search import parse_query
assert parse_query("exercice nombres complexes bac C 2019")["filiere"] == "C"
assert parse_query("bac D 2019 session complémentaire")["session"] == "Complémentaire"
with tempfile.TemporaryDirectory() as d:
    tmp = Path(d); cl = make_client(tmp)
    q = lambda s, f="D": cl.post("/catalog/search", json={"query": s, "filiere": f}, headers=H).json()
    assert cl.post("/catalog/search", json={"query": "x y"}).status_code == 401
    r = q("exercice nombres complexes")
    print("avant publication:", len(r["results"]), "pending", r["pending_total"], r["chapters_detected"])
    assert r["results"] == [] and r["pending_total"] > 0
    # publier D × complexes, valider 2 exercices
    det = cl.get("/admin/chapters/detail", params={"filiere":"D","matiere":"math","chapitre":"Nombres complexes"}, headers=H).json()
    nids = [n["notion_id"] for n in det["notions"]][:5]
    cl.put("/admin/chapters/notions", json={**BODY, "notion_ids": nids}, headers=H)
    cl.post("/admin/chapters/publish", json={**BODY, "published": True}, headers=H)
    data = json.load(open(tmp/"json_bac.json"))
    ids = [e["id"] for e in data if e.get("filiere_id")=="D" and e.get("chapitre")=="Nombres complexes"][:2]
    for e in data:
        if e["id"] in ids: e["validated_by_admin"] = True
    json.dump(data, open(tmp/"json_bac.json","w"), ensure_ascii=False)
    r = q("exercice nombres complexes")
    print("après:", [x["source"] for x in r["results"]], "pending", r["pending_total"])
    assert {x["id"] for x in r["results"]} == set(ids)
    assert all(x["chapitre"]=="Nombres complexes" for x in r["results"])
    r = q("complexe bac C")
    assert r["filters"]["filiere"]=="C" and r["results"]==[], r
    r = q("suites numériques")
    assert r["results"]==[] and r["chapters_detected"][:1]==["Suites numériques"], r["chapters_detected"]
    r = q("logarithme")
    print("log →", r["chapters_detected"])
    y = data[[e["id"] for e in data].index(ids[0])]["annee"]
    r = q(f"bac D {y} maths")
    assert ids[0] in [x["id"] for x in r["results"]], r
print("OK — tests recherche")
