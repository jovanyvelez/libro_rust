#!/usr/bin/env bash
# Verificación integral de la edición española.
set -euo pipefail
cd "$(dirname "$0")/.."

python3 scripts/build_glossary.py
python3 scripts/heading_ids.py

python3 - <<'PY'
import json
import subprocess
from pathlib import Path

data = json.loads(Path("data/status.json").read_text(encoding="utf-8"))
done = {"translated", "reviewed", "verified"}
failed = []
for name, unit in data["units"].items():
    if unit["status"] not in done:
        continue
    if not (Path("reference/src") / name).exists():
        continue
    result = subprocess.run(
        ["python3", "scripts/verify_unit.py", name],
        text=True,
        capture_output=True,
    )
    if result.returncode != 0:
        failed.append((name, result.stdout + result.stderr))
if failed:
    for name, output in failed:
        print(f"== {name} ==")
        print(output)
    raise SystemExit(1)
print("Verificación estructural de unidades traducidas: OK")
PY

mdbook build
python3 scripts/finalize_interactive.py book
python3 scripts/check_links.py book
python3 scripts/check_anchors.py book

cargo test --manifest-path packages/mdbook-trpl/Cargo.toml --quiet
python3 scripts/audit_book.py
python3 scripts/audit_terminology.py
python3 scripts/check_interactive.py book
python3 -m unittest discover -s tests -p 'test_*.py'

echo "Verificación completada."
