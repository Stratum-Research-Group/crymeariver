#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../paper"
pdflatex -interaction=nonstopmode crymeariver.tex
bibtex crymeariver
pdflatex -interaction=nonstopmode crymeariver.tex
pdflatex -interaction=nonstopmode crymeariver.tex
echo "[OK] Built paper/crymeariver.pdf"
