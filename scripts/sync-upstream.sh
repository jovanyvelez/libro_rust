#!/usr/bin/env bash
# Sincroniza el espejo `main` con el repositorio oficial y lo fusiona en `es`.
set -euo pipefail
cd "$(dirname "$0")/.."

git fetch origin
git switch main
git merge --ff-only origin/main
git switch es
git merge main

echo "Sincronización completada. Resuelve los conflictos y ejecuta ./scripts/verify.sh."
