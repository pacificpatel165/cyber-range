#!/usr/bin/env bash
# Install garak in its own Python environment, outside the repo. Safe to run again.
#   bash ai-security/setup.sh
set -euo pipefail
VENV="${GARAK_VENV:-$HOME/.venvs/garak}"
GARAK_VERSION=0.18.0
python3 -c 'import sys; sys.exit(sys.version_info < (3, 11))' || { echo "garak $GARAK_VERSION needs Python 3.11 or newer. You have $(python3 --version)."; exit 1; }
if [ ! -x "$VENV/bin/pip" ]; then
  python3 -m venv "$VENV" || { echo "Install the venv module first:  sudo apt install python3-venv"; exit 1; }
fi
# CPU-only PyTorch first. The default build adds several GB of NVIDIA files this machine cannot use.
"$VENV/bin/pip" install --quiet --upgrade pip
"$VENV/bin/pip" install torch --index-url https://download.pytorch.org/whl/cpu
"$VENV/bin/pip" install "garak==$GARAK_VERSION"
"$VENV/bin/python" -m garak --version
echo
echo "Ready. Use it with:  source $VENV/bin/activate"
