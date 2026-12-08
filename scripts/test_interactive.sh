#!/usr/bin/env bash
# Valida la capa interactiva (estructura, preguntas, respuestas y enlaces).
set -euo pipefail
cd "$(dirname "$0")/.."
python3 scripts/check_interactive.py book
