#!/usr/bin/env bash
# Construye la variante estrictamente clásica, sin la capa interactiva.
set -euo pipefail
cd "$(dirname "$0")/.."

python3 scripts/build_glossary.py
python3 scripts/heading_ids.py
TRPL_INTERACTIVE=0 mdbook build -d book-classic
python3 scripts/finalize_interactive.py --classic book-classic
python3 scripts/check_interactive.py --classic book-classic
python3 scripts/check_links.py book-classic
python3 scripts/check_anchors.py book-classic
python3 scripts/stage_classic.py book-classic book/clasico
python3 scripts/check_links.py book/clasico
python3 scripts/check_anchors.py book/clasico
python3 scripts/check_interactive.py --classic book/clasico

echo "Edición clásica generada en $(pwd)/book-classic y publicada en $(pwd)/book/clasico"
