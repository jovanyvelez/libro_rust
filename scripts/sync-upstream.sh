#!/usr/bin/env bash
# Prepara una rama de sincronización con rust-lang/book.
# No publica ni hace push. Resuelve los conflictos manualmente.
set -euo pipefail
cd "$(dirname "$0")/.."

if ! git remote get-url upstream >/dev/null 2>&1; then
  git remote add upstream https://github.com/rust-lang/book.git
fi

git fetch upstream
branch="sync/upstream-$(date +%Y-%m-%d)"
git switch -c "$branch"
git merge upstream/main

echo "Rama $branch preparada. Resuelve conflictos, actualiza reference/src y ejecuta:"
echo "  ./scripts/verify.sh"
echo "  ./scripts/build-classic.sh"
echo "  npm run test:interactive"
