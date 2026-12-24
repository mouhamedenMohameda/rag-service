# Déploiement rag-service

## Pré-requis

- Python 3.10+ sur le VPS
- Clé OpenAI : https://platform.openai.com/api-keys
- Les PDFs sources doivent être présents sur le VPS (rsync depuis ton Mac, ou git LFS, ou un autre mécanisme).

## 1. Setup local du service sur le VPS

```bash
# Cloner le repo (à pousser sur GitHub d'abord)
ssh root@5.189.153.144
cd /opt
git clone https://github.com/mouhamedenMohameda/rag-service.git
cd rag-service

# Venv + deps
python3 -m venv .venv
.venv/bin/pip install --upgrade pip
.venv/bin/pip install -r requirements.txt

# Configurer .env
cp .env.example .env
# Édite .env :
#   OPENAI_API_KEY=sk-proj-...
#   RAG_S2S_KEY=<générer>   (python -c "import secrets; print(secrets.token_urlsafe(32))")
#   RAG_CHROMA_DIR=/opt/rag-service/data/chroma
#   RAG_PDF_ROOT=/opt/rag-service/pdfs
chmod 600 .env

# Préparer le dossier PDFs (copier depuis ton Mac)
mkdir -p /opt/rag-service/pdfs
# Sur ton Mac :
#   rsync -avh --include='*.pdf' --include='*/' --exclude='*' \
#     '/Users/mohameda/Documents/Bac/drive_archive/' \
#     root@5.189.153.144:/opt/rag-service/pdfs/
```

## 2. Indexation initiale (one-shot, ~5-15 min selon volume)

```bash
cd /opt/rag-service
source .venv/bin/activate
python ingest.py            # toutes les matières
# ou
python ingest.py --subject svt
# ou
python ingest.py --dry-run  # vérifie sans appel API
```

Vérifie le résultat :
```bash
.venv/bin/python -c "
import chromadb
c = chromadb.PersistentClient(path='./data/chroma').get_collection('bac_corpus')
print('Total chunks:', c.count())
for s in ['math','physique','chimie','svt']:
    r = c.get(where={'subject': s}, limit=1)
    print(f'  {s}:', len(c.get(where={\"subject\": s}).get(\"ids\", [])))
"
```

## 3. Service systemd

```bash
cp /opt/rag-service/rag-service.service /etc/systemd/system/
systemctl daemon-reload
systemctl enable rag-service
systemctl start rag-service
systemctl status rag-service --no-pager | head -8

# Tester l'endpoint health
curl -s http://127.0.0.1:8001/health
# Attendu : {"ok":true,"chunks":<N>}

# Tester /search avec la clé S2S
RAG_KEY=$(grep RAG_S2S_KEY /opt/rag-service/.env | cut -d= -f2-)
curl -s -X POST http://127.0.0.1:8001/search \
  -H "Content-Type: application/json" \
  -H "X-Api-Key: $RAG_KEY" \
  -d '{"subject":"svt","query":"qu est-ce que le linkage partiel","top_k":3}' | python3 -m json.tool
```

## 4. Configurer Débloque-moi pour appeler le RAG

Dans `/opt/debloquemoi/.env.local` ajouter :
```
RAG_SERVICE_URL=http://127.0.0.1:8001
RAG_S2S_KEY=<la même clé que dans /opt/rag-service/.env>
```

Puis :
```bash
cd /opt/debloquemoi
systemctl restart debloquemoi
journalctl -u debloquemoi -n 30 --no-pager
```

## 5. Mise à jour d'un PDF / réindexation

- Ajouter un nouveau PDF sous `/opt/rag-service/pdfs/` (au bon emplacement par matière)
- `cd /opt/rag-service && source .venv/bin/activate && python ingest.py`
  - Les PDFs déjà indexés sont sautés (fingerprint taille+mtime)
  - Un PDF modifié est ré-indexé (upsert)
- `systemctl restart rag-service` (recharge le compte de chunks)

Pour repartir de zéro : `python ingest.py --reset`.

## 6. Reconnaissance « même exercice » (réutilisation des corrections)

Empreintes stockées dans `<dossier de json_bac.json>/exercise_index/` (aucun texte d'élève, seulement des hachés) ; journal des décisions dans `exercise_index/match_log.jsonl`.

Variables d'environnement (`.env`) :
- `ANNALES_STRICT_MATCH=log` (défaut) : la vérification stricte des annales note seulement son verdict. `on` : une photo qui n'a pas les mêmes formules, les mêmes questions et un texte à 85 % n'est plus reconnue comme l'annale.
- `MATCH_LOG_TEXT=1` (facultatif, pendant l'essai seulement) : écrit aussi l'énoncé dans le journal pour pouvoir relire les correspondances. À retirer et à effacer après l'essai.

Bilan pendant l'essai :
```bash
curl -s -H "X-Api-Key: $RAG_S2S_KEY" http://127.0.0.1:8001/exercises-stats
```
`resolve:match` = exercices reconnus ; `would_serve` = corrections qui auraient été réutilisées ; `annale:refus` = annales que la vérification stricte refuserait.

Oublier un exercice (sa correction ne sera plus réutilisée) :
```bash
curl -s -X DELETE -H "X-Api-Key: $RAG_S2S_KEY" http://127.0.0.1:8001/exercises/<id>
```

## 7. Annales de physique-chimie en PDF (sujets et corrigés)

Le site les montre dans « Mes annales » (`/bac`), série par série, année par
année, session par session. Le rag-service lit le dossier
`$RAG_PDF_ROOT/annales_pc/<C|D>/` (ou `RAG_ANNALES_PC_DIR`) à chaque requête :
un PDF ajouté apparaît tout de suite, sans redémarrage ni réindexation. Ce
dossier n'est pas indexé par `ingest.py` (les mêmes PDF sont déjà indexés sous
leurs noms d'origine).

Sur le Mac, depuis le dossier rag-service :

```bash
# 1. voir ce qui serait rangé (lit ~/Downloads et drive_archive/annals)
python3 scripts/ranger_annales_pc.py
# 2. copier pour de vrai dans drive_archive/annales_pc (rien n'est effacé ni écrasé)
python3 scripts/ranger_annales_pc.py --copier
# 3. envoyer sur le serveur
rsync -avh '/Users/mohameda/Documents/Bac/drive_archive/annales_pc/' \
  root@5.189.153.144:/opt/rag-service/pdfs/annales_pc/
```

Noms rangés : `PC_C_2019_sn_sujet.pdf`, `PC_C_2019_sc_corrige.pdf`,
`PC_C_2019_sc_corrige_2.pdf` (second corrigé), `PC_D_recueil_2005-2014_corrige.pdf`.
Un fichier mal reconnu se renomme à la main dans `annales_pc/` en suivant ce modèle.

## 7 bis. Annales de SVT en PDF (sujets et corrigés)

Même circuit que la physique-chimie : le rag-service lit
`$RAG_PDF_ROOT/annales_svt/<C|D>/` (ou `RAG_ANNALES_SVT_DIR`) à chaque requête
(`/catalog/annales-svt`), sans redémarrage ni réindexation une fois la route
déployée.

Sur le Mac, depuis le dossier rag-service :

```bash
# 1. voir ce qui serait rangé (lit drive_archive/annals/Science naturelle, Telegram compris)
python3 scripts/ranger_annales_svt.py
# 2. copier pour de vrai dans drive_archive/annales_svt (rien n'est effacé ni écrasé)
python3 scripts/ranger_annales_svt.py --copier
# 3. envoyer sur le serveur
rsync -avh '/Users/mohameda/Documents/Bac/drive_archive/annales_svt/' \
  root@5.189.153.144:/opt/rag-service/pdfs/annales_svt/
```

Noms rangés : `SVT_D_2019_sn_sujet.pdf`, `SVT_D_2023_sn_corrige.pdf` (corrigé
à l'apparence officielle), `SVT_D_2024_sn_corrige_nonofficiel.pdf` (tout autre
corrigé), `SVT_D_2025_sn_sujet_ressaisi.pdf` (sujet retapé venu de Telegram),
`SVT_D_recueil_2000-2010_corrige_nonofficiel.pdf`. L'élève voit « non officiel »
ou « ressaisi » sur le bouton. Le script écarte, en disant pourquoi : les
corrigés D 2012, 2013 et 2020 sn (pages blanches), le cahier commercial C
2010-2020, le corrigé de physique rangé par erreur et le sujet C 2024 sc retapé
(figure de l'exercice 3 fausse). Pour publier plus tard un de ces fichiers, le
renommer à la main dans `annales_svt/` en suivant ce modèle.

### Exercices de SVT corrigés (brouillons)

Un fichier par épreuve dans `content/svt_exercices/`, lu par `content/svt_annales.py`.
L'énoncé n'est pas retapé : il vient de `content/svt_sujets/` (déjà vérifié). On
n'écrit que la correction, la note (`@note`), les calculs à revérifier (`@calc`)
et les zones de figures (`@fig`). Pour ajouter une épreuve :

```bash
# découper les nouvelles figures dans app/public/static/figures/svt (dépôt de l'appli)
python3 scripts/decouper_figures_svt.py
python scripts/check_content.py svt_annales
python -m pytest -q tests/test_svt_annales.py
```

`deploy_content.sh` les charge en brouillon. La SVT n'est pas dans
`AUTO_PUBLISH` : un professeur relit, puis l'admin valide. Les figures doivent
être en ligne (dépôt de l'appli) avant la validation.

## 7 ter. Annales de maths en PDF (sujets et corrigés)

Même circuit : l'archive « Sujets corrigés math » du Mac (celle qui a servi à
retaper les exercices) est rangée dans `$RAG_PDF_ROOT/annales_maths/<C|D>/`
(ou `RAG_ANNALES_MATHS_DIR`) et servie par `/catalog/annales-maths`. Le site
et l'appli la montrent à la place des exercices retapés.

```bash
python3 scripts/ranger_annales_maths.py            # voir ce qui serait rangé
python3 scripts/ranger_annales_maths.py --copier   # copier pour de vrai
rsync -avh '/Users/mohameda/Documents/Bac/drive_archive/annales_maths/' \
  root@5.189.153.144:/opt/rag-service/pdfs/annales_maths/
```

Noms rangés : `MATH_C_2019_sn_sujet.pdf`, `MATH_D_2021_sc_corrige.pdf`,
`MATH_C_recueil_2016-2025.pdf`. Un fichier listé « écarté » (série, année ou
session absente du nom) se renomme à la main dans `annales_maths/` en suivant
ce modèle.
