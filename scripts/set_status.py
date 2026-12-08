#!/usr/bin/env python3
"""Actualiza el estado de una unidad y regenera PROGRESS.md.

Uso:
    python3 scripts/set_status.py <archivo.md> <estado> [--translator NOMBRE]
        [--reviewer NOMBRE] [--note TEXTO]
"""

from __future__ import annotations

import argparse
import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STATUS = ROOT / "data" / "status.json"
VALID = {"pending", "in_progress", "translated", "reviewed", "verified", "blocked"}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("file")
    parser.add_argument("status")
    parser.add_argument("--translator")
    parser.add_argument("--reviewer")
    parser.add_argument("--note")
    args = parser.parse_args()

    if args.status not in VALID:
        parser.error(f"Estado no válido: {args.status}")

    data = json.loads(STATUS.read_text(encoding="utf-8"))
    if args.file not in data["units"]:
        parser.error(f"Unidad desconocida: {args.file}")

    unit = data["units"][args.file]
    unit["status"] = args.status
    if args.translator is not None:
        unit["translator"] = args.translator
    if args.reviewer is not None:
        unit["reviewer"] = args.reviewer
    if args.note is not None:
        unit["notes"] = args.note
    data["updated"] = date.today().isoformat()

    STATUS.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    import subprocess

    subprocess.run(["python3", str(ROOT / "scripts" / "progress.py")], check=True)
    print(f"{args.file}: {args.status}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
