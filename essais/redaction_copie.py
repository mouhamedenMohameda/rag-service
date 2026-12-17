"""
Essai de rédaction « copie de bac » sur 10 corrigés des annales.

Ces corrigés ne remplacent rien : ils servent à comparer avec les corrigés
actuels (content/) avant de décider d'étendre la rédaction aux autres.
Mêmes résultats que les corrigés actuels ; seule la rédaction change :
  1. ce qu'on cherche et la méthode ;
  2. les hypothèses, et le théorème cité avec son énoncé la première fois ;
  3. le calcul, une étape par ligne ;
  4. des phrases de liaison (or, donc, d'où) ;
  5. une phrase de conclusion qui répond à la question.

Vérification : python essais/verifier_essai.py
"""

from pathlib import Path

# Un fichier par exercice : content/corriges_copie/<id>.md
REDACTION: dict[str, str] = {
    f.stem: f.read_text(encoding="utf-8").strip() + "\n"
    for f in sorted((Path(__file__).resolve().parent.parent / "content" / "corriges_copie").glob("*.md"))
}
