#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
PYTHON=${PYTHON:-python3}
"$PYTHON" -c 'import sys; sys.exit(0 if sys.version_info >= (3,10) else "Install Python >= 3.10")'
printf '1/3  Verify demo gates and replay
'
"$PYTHON" -m unittest discover -s tests -v
printf '2/3  Render offline capture deck and release fixture
'
"$PYTHON" demo.py render
printf '3/3  Produce clean rehearsal transcript
'
"$PYTHON" demo.py all > out/rehearsal.txt
printf 'Ready: %s/out/demo.html
' "$PWD"
