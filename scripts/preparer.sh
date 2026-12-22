#!/bin/bash
# Prépare l'environnement de la skill Sour Gummy Funny.
# Ne touche qu'à un dossier dédié (~/sour-gummy-outils) : rien d'installé dans le Python général du Mac.
# À lancer seulement après l'accord de la personne.
set -e
DOSSIER="$HOME/sour-gummy-outils"
PY="$DOSSIER/venv/bin/python"

if [ -x "$PY" ] && "$PY" -c "import fontTools" 2>/dev/null; then
  echo "Environnement déjà prêt : $PY"
  exit 0
fi

command -v python3 >/dev/null || { echo "Python 3 manque : l'installer d'abord (python.org)."; exit 1; }
mkdir -p "$DOSSIER"
python3 -m venv "$DOSSIER/venv"
"$DOSSIER/venv/bin/pip" install --quiet fonttools
echo "Environnement prêt : $PY"
