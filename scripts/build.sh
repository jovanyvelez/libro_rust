#!/usr/bin/env bash
# Construye la edición española completa y comprueba los enlaces internos.
set -euo pipefail
cd "$(dirname "$0")/.."

command -v mdbook >/dev/null 2>&1 || {
    echo "Falta mdbook 0.5.1. Consulta README.md." >&2
    exit 1
}

python3 scripts/build_glossary.py
python3 scripts/heading_ids.py
mdbook build
python3 scripts/finalize_interactive.py book
python3 scripts/check_links.py book
python3 scripts/check_anchors.py book
./scripts/build-classic.sh
python3 scripts/finalize_site.py book

echo "Sitio generado en $(pwd)/book"
