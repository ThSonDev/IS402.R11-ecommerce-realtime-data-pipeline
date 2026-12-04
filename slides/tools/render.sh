#!/bin/bash
# build deck v2 + export PNG/PDF with PowerPoint. Run from repo root. Optional arg: slide range, e.g. 13-25
set -e
officecli close slides/IS402-R11-megasale.pptx >/dev/null 2>&1 || true
python -I slides/tools/build.py "$@"
powershell -NoProfile -File "$(cygpath -aw slides/tools/export.ps1)" -Pptx "$(cygpath -aw slides/IS402-R11-megasale.pptx)" -PngDir "$(cygpath -aw slides/png)" -Pdf "$(cygpath -aw slides/IS402-R11-megasale.pdf)"
