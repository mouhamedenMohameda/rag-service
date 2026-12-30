#!/usr/bin/env bash
# Déploie en UNE commande tout le contenu vérifié (énoncés, corrections, figures) :
#   bash /opt/rag-service/scripts/deploy_content.sh
#
# 1. site (APP_DIR, défaut /opt/debloquemoi) : git pull ; s'il y a du nouveau
#    (figures, code) → npm run build + redémarrage du service APP_SERVICE ;
# 2. rag-service : git pull, puis pour chaque module de content/ :
#    load_enonces.py (s'il définit ENONCES) puis load_corrections.py (s'il
#    définit CORRECTIONS), toujours avec le contrôle qualité préalable ;
#    un module déjà chargé est simplement « déjà à jour » (rien n'est réécrit) ;
# 3. validation + publication automatiques du contenu vérifié (AUTO_PUBLISH,
#    défaut « C:math D:math C:pc D:pc ») ;
# 4. redémarrage de rag-service et rapport d'avancement.
# Les exercices validés par l'admin ne sont jamais modifiés.
set -uo pipefail

RS="${RS_DIR:-/opt/rag-service}"
APP="${APP_DIR:-/opt/debloquemoi}"
APP_SERVICE="${APP_SERVICE:-debloquemoi}"
PY="$RS/.venv/bin/python"
fail=${DEPLOY_FAIL:-0}

echo "══ Site ($APP)"
if [ -n "${DEPLOY_RELANCE:-}" ]; then
  echo "  (déjà traité avant la relance)"
elif [ -d "$APP/.git" ]; then
  cd "$APP"
  before=$(git rev-parse HEAD)
  git pull --ff-only -q || { echo "✗ git pull du site impossible"; fail=1; }
  if [ "$(git rev-parse HEAD)" != "$before" ]; then
    echo "  nouveautés → build"
    if npm run build >/tmp/deploy_build.log 2>&1; then
      systemctl restart "$APP_SERVICE" && echo "  ✓ site reconstruit et redémarré ($APP_SERVICE)" \
        || { echo "✗ redémarrage de $APP_SERVICE impossible (APP_SERVICE=… pour changer le nom)"; fail=1; }
    else
      echo "✗ npm run build a échoué (voir /tmp/deploy_build.log) — le site n'a PAS été redémarré"; fail=1
    fi
  else
    echo "  déjà à jour"
  fi
else
  echo "  (dossier introuvable, étape sautée)"
fi

echo "══ Contenu ($RS)"
cd "$RS"
avant=$(git rev-parse HEAD)
git pull --ff-only -q || { echo "✗ git pull de rag-service impossible"; exit 1; }
# Bash continue d'exécuter la version du script qu'il a ouverte AVANT ce git pull.
# Si le pull a changé ce script, on le relance une fois dans sa nouvelle version
# (sinon ses nouvelles étapes, par exemple des squelettes à créer, sont sautées).
if [ -z "${DEPLOY_RELANCE:-}" ] && ! git diff --quiet "$avant" HEAD -- scripts/deploy_content.sh; then
  echo "  script de déploiement mis à jour → relance avec la nouvelle version"
  DEPLOY_RELANCE=1 DEPLOY_FAIL=$fail exec bash "$RS/scripts/deploy_content.sh" "$@"
fi

read -r -a ENO <<<"$($PY - <<'PYEOF'
import importlib, pathlib, sys
sys.path[:0] = ["content", "."]
for p in sorted(pathlib.Path("content").glob("*.py")):
    if p.stem.startswith("_"): continue
    m = importlib.import_module(p.stem)
    if hasattr(m, "ENONCES"): print(p.stem, end=" ")
PYEOF
)"
read -r -a COR <<<"$($PY - <<'PYEOF'
import importlib, pathlib, sys
sys.path[:0] = ["content", "."]
for p in sorted(pathlib.Path("content").glob("*.py")):
    if p.stem.startswith("_"): continue
    m = importlib.import_module(p.stem)
    if hasattr(m, "CORRECTIONS"): print(p.stem, end=" ")
PYEOF
)"

# Crée les squelettes manquants (sessions récentes) pour que load_enonces trouve les exercices.
# seed_skeletons ne touche jamais une entrée existante.
"$PY" scripts/seed_skeletons.py --from-year 2023 --to-year 2026 --only filiere=D,matiere=math >/dev/null 2>&1 \
  && echo "  squelettes D 2023-2026 : ok" || echo "  (squelettes : échec, voir seed_skeletons.py)"
# C 2020 complémentaire : 4 exercices seulement (le sujet n'a pas d'exercice 5).
"$PY" scripts/seed_skeletons.py --from-year 2020 --to-year 2020 --exos 4 --only filiere=C,matiere=math >/dev/null 2>&1 \
  && echo "  squelettes C 2020 : ok" || echo "  (squelettes C 2020 : échec)"
# Annales anciennes : D 2005-2009 (3 ou 4 exercices selon l'année) et C 2000.
"$PY" scripts/seed_skeletons.py --from-year 2005 --to-year 2009 --only filiere=D,matiere=math >/dev/null 2>&1 \
  && echo "  squelettes D 2005-2009 : ok" || echo "  (squelettes D 2005-2009 : échec)"
"$PY" scripts/seed_skeletons.py --from-year 2000 --to-year 2000 --only filiere=C,matiere=math >/dev/null 2>&1 \
  && echo "  squelettes C 2000 : ok" || echo "  (squelettes C 2000 : échec)"

# Cases manquantes de tous les exercices de content/ (physique-chimie comprise),
# avec l'id exact du module : sans elles, load_enonces dit « exercice introuvable ».
out=$("$PY" scripts/seed_content_skeletons.py --apply 2>&1); rc=$?
if [ $rc -ne 0 ]; then
  echo "✗ squelettes du contenu :"; grep -E "✗|rror" <<<"$out" | head -20; fail=1
else
  echo "  squelettes du contenu : $(grep -c '^  + ' <<<"$out") créé(s)"
fi

# Affiche les lignes d'erreur d'un chargement (30 au plus, et combien il en reste).
liste_erreurs() {
  local lignes n
  lignes=$(grep -E "✗|Arrêt|erreur" <<<"$1")
  n=$(grep -c . <<<"$lignes")
  head -30 <<<"$lignes"
  [ "$n" -gt 30 ] && echo "  … et $((n - 30)) ligne(s) de plus (relance le script de chargement à la main pour tout voir)"
  return 0
}

for m in "${ENO[@]}"; do
  out=$("$PY" scripts/load_enonces.py "$m" --apply 2>&1); rc=$?
  new=$(grep -c "^  + " <<<"$out")
  if [ $rc -ne 0 ] || grep -q "✗\|Arrêt" <<<"$out"; then
    echo "✗ énoncés $m :"; liste_erreurs "$out"; fail=1
  else
    echo "  énoncés    $m : $new nouveau(x)"
  fi
done
for m in "${COR[@]}"; do
  out=$("$PY" scripts/load_corrections.py "$m" --apply 2>&1); rc=$?
  new=$(grep -c "^  + " <<<"$out")
  if [ $rc -ne 0 ] || grep -q "✗\|Arrêt" <<<"$out"; then
    echo "✗ corrections $m :"; liste_erreurs "$out"; fail=1
  else
    echo "  corrections $m : $new nouvelle(s)"
  fi
done

# Chapitres décrits par un module de content/ (NOTIONS + CHAPITRE) dont des
# notions manquent encore au registre : notions, cours (brouillon), liste du
# chapitre et notions vérifiées des exercices. Un module déjà chargé est sauté.
read -r -a CHAPS <<<"$($PY - <<'PYEOF'
import importlib, json, os, pathlib, sys
sys.path[:0] = ["content", "."]
try:
    d = pathlib.Path(os.environ.get("RAG_JSON_BAC", "json_bac.json")).resolve().parent
    reg = json.load(open(d / "notions_registry.json", encoding="utf-8"))
except Exception:
    reg = {}
for p in sorted(pathlib.Path("content").glob("*.py")):
    if p.stem.startswith("_"): continue
    m = importlib.import_module(p.stem)
    ns = getattr(m, "NOTIONS", None)
    if ns and getattr(m, "CHAPITRE", None) and any(n["id"] not in reg for n in ns):
        print(p.stem, end=" ")
PYEOF
)"
for m in "${CHAPS[@]}"; do
  out=$("$PY" scripts/load_chapter_content.py "$m" --tag --apply 2>&1); rc=$?
  if [ $rc -ne 0 ] || grep -q "✗" <<<"$out"; then
    echo "✗ chapitre $m :"; grep -E "✗|erreur" <<<"$out" | head -20; fail=1
  else
    echo "  chapitre   $m : notions + cours chargés"
  fi
done

# Chapitres sans cours (physique-chimie) : notions des chapitres et des
# exercices vérifiés (content/pc_chapitres.py). Idempotent.
out=$("$PY" scripts/load_chapitres_sans_cours.py --apply 2>&1) \
  && echo "  chapitres PC : $(grep -E '^(Notions|Listes|Exercices)' <<<"$out" | tr '\n' ' ')" \
  || { echo "✗ chapitres PC :"; tail -5 <<<"$out"; fail=1; }

# Validation + publication automatiques du contenu vérifié (décision admin
# 12/12/2026 : Maths C puis Maths D ; 17/12/2026 : physique-chimie C et D).
# Ajouter d'autres « série:matière » dans AUTO_PUBLISH.
for scope in ${AUTO_PUBLISH:-C:math D:math C:pc D:pc}; do
  f=${scope%%:*}; m=${scope##*:}
  out=$("$PY" scripts/validate_and_publish.py --filiere "$f" --matiere "$m" --apply 2>&1) \
    && echo "  publication $f × $m : $(tail -1 <<<"$out")" \
    || { echo "✗ publication $f × $m :"; tail -5 <<<"$out"; fail=1; }
done

# « systemctl restart » réussit même si le serveur plante juste après : on attend
# que /health réponde (l'index se construit au démarrage) avant de dire « ok ».
HEALTH_URL="${RAG_HEALTH_URL:-http://127.0.0.1:8001/health}"
if systemctl restart rag-service; then
  ok=0
  for _ in $(seq 1 45); do
    curl -fsS -m 5 -o /dev/null "$HEALTH_URL" 2>/dev/null && { ok=1; break; }
    sleep 2
  done
  if [ $ok -eq 1 ]; then
    echo "  ✓ rag-service redémarré et il répond"
  else
    echo "✗ rag-service ne répond pas après son redémarrage : les annales sont en panne. Dernières lignes :"
    journalctl -u rag-service -n 15 -o cat --no-pager; fail=1
  fi
else
  echo "✗ redémarrage rag-service impossible"; fail=1
fi

echo
"$PY" scripts/progress_report.py --short | tail -14
[ $fail -eq 0 ] && echo "✓ Déploiement terminé sans erreur." || echo "⚠ Déploiement terminé AVEC des erreurs (voir ✗ ci-dessus)."
exit $fail
