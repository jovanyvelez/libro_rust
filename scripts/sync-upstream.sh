#!/usr/bin/env bash
# Compara dos revisiones oficiales sin fusionarlas con la traducción.
# Solo obtiene objetos Git y muestra el delta; no cambia archivos ni ramas.
set -euo pipefail
cd "$(dirname "$0")/.."

base="${2:-c976903459e37407cfa6964530ea3469957b3549}"
target="${1:-}"
if [[ ! "$base" =~ ^[0-9a-f]{40}$ || ! "$target" =~ ^[0-9a-f]{40}$ ]]; then
  echo "Uso: $0 REVISION_NUEVA_SHA40 [REVISION_BASE_SHA40]" >&2
  echo "Obtiene ambas revisiones oficiales y muestra sus cambios; no hace merge." >&2
  exit 2
fi
git fetch --no-tags https://github.com/rust-lang/book.git "$base" "$target"
git cat-file -e "$base^{commit}"
git cat-file -e "$target^{commit}"
git diff --stat "$base" "$target" --
git diff --name-status "$base" "$target" --
echo "Revisa el delta con: git diff $base $target -- src listings packages theme book.toml"
echo "Aplica cada cambio manualmente sobre la traducción en una rama local."
