#!/usr/bin/env bash
# Compila y ejecuta las pruebas de los ejemplos de código del libro.
# Requiere la toolchain 1.99, igual que el resto del proyecto.
set -euo pipefail
cd "$(dirname "$0")/.."

cargo build --manifest-path packages/trpl/Cargo.toml
rustup run 1.99 mdbook test --library-path packages/trpl/target/debug/deps

echo "Ejemplos verificados con mdbook test."
