#!/usr/bin/env bash
# Startet die Blutzucker-Analyse in einem virtuellen Environment (CachyOS/Arch).
#
# Vorbereitung (einmalig), tkinter gibt es nur als Systempaket, nicht per pip:
#     sudo pacman -S tk python-virtualenv   # oder: python -m venv reicht meist
#
# Danach genügt zum Starten:
#     ./start.sh              # lädt automatisch messwerte.tsv
#     ./start.sh andere_datei.tsv
set -euo pipefail
cd "$(dirname "$0")"

if [ ! -d .venv ]; then
    echo "Erstelle virtuelles Environment in .venv ..."
    python -m venv .venv
fi

source .venv/bin/activate
python -m pip install --quiet --upgrade pip
python -m pip install --quiet matplotlib

python blutzucker_analyse.py "$@"
