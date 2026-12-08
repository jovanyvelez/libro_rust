#!/usr/bin/env python3
"""Inyecta los identificadores de encabezado originales en el Markdown español.

La estrategia de la edición española es conservar las anclas inglesas para que
todos los enlaces internos y externos sigan funcionando. El texto visible de los
encabezados se traduce; al final de cada línea se añade `{#id-original}`.

El script es idempotente: si un encabezado ya tiene un `{#...}`, lo reemplaza.

Uso:
    python3 scripts/heading_ids.py [--check]
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "heading-ids.json"
SRC = ROOT / "src"

FENCE_RE = re.compile(r"^\s{0,3}(`{3,}|~{3,})")
ATX_RE = re.compile(r"^(\s{0,3})(#{1,6})\s+(.*?)(\s+#+\s*)?$")
QUOTE_ATX_RE = re.compile(r"^(\s{0,3}>\s?)(#{1,6})\s+(.*?)(\s+#+\s*)?$")
EXPLICIT_ID_RE = re.compile(r"\s*\{#[^}]*\}\s*$")
BLOCKQUOTE_PREFIX_RE = re.compile(r"^(?:\s{0,3}>\s?)+")


def dequote(line: str) -> str:
    """Quita los prefijos de cita para analizar bloques de código citados."""
    return BLOCKQUOTE_PREFIX_RE.sub("", line)


def split_lines(text: str) -> list[str]:
    return text.splitlines(keepends=False)


def rewrite_markdown(text: str, ids: list[dict], path: str) -> tuple[str, list[str]]:
    lines = split_lines(text)
    out: list[str] = []
    found: list[dict] = []
    fence: str | None = None
    in_html_comment = False

    for line in lines:
        stripped = line.lstrip()
        if in_html_comment:
            out.append(line)
            if "-->" in line:
                in_html_comment = False
            continue
        if stripped.startswith("<!--") and "-->" not in stripped:
            in_html_comment = True
            out.append(line)
            continue

        fence_match = FENCE_RE.match(dequote(line))
        if fence_match:
            marker = fence_match.group(1)
            if fence is None:
                fence = marker[0] * len(marker)
            elif marker[0] == fence[0] and len(marker) >= len(fence):
                fence = None
            out.append(line)
            continue

        if fence is not None:
            out.append(line)
            continue

        match = QUOTE_ATX_RE.match(line) or ATX_RE.match(line)
        if not match:
            out.append(line)
            continue

        prefix, hashes, body, _closing = match.groups()
        body = EXPLICIT_ID_RE.sub("", body).rstrip()
        found.append({"level": len(hashes), "text": body})
        out.append(f"{prefix}{hashes} {body} {{#{ids[len(found) - 1]['id']}}}")

    errors: list[str] = []
    if len(found) != len(ids):
        errors.append(
            f"{path}: se encontraron {len(found)} encabezados; "
            f"el original tiene {len(ids)}"
        )
    for index, (spanish, original) in enumerate(zip(found, ids), start=1):
        if spanish["level"] != original["level"]:
            errors.append(
                f"{path}: encabezado #{index} tiene nivel {spanish['level']}; "
                f"el original tiene nivel {original['level']}"
            )
    return "\n".join(out) + ("\n" if text.endswith("\n") else ""), errors


def main() -> int:
    args = [arg for arg in sys.argv[1:] if not arg.startswith("--")]
    check_only = "--check" in sys.argv
    only = set(args) if args else None
    data = json.loads(DATA.read_text(encoding="utf-8"))
    pages: dict[str, list[dict]] = data["pages"]
    all_errors: list[str] = []
    changed = 0

    for md_name, ids in sorted(pages.items()):
        if only is not None and md_name not in only:
            continue
        path = SRC / md_name
        if not path.exists():
            all_errors.append(f"Falta {path}")
            continue
        original = path.read_text(encoding="utf-8")
        rewritten, errors = rewrite_markdown(original, ids, md_name)
        all_errors.extend(errors)
        if rewritten != original:
            changed += 1
            if not check_only:
                path.write_text(rewritten, encoding="utf-8")

    if all_errors:
        print("Errores de estructura de encabezados:", file=sys.stderr)
        for error in all_errors:
            print(f"  - {error}", file=sys.stderr)
        return 1

    if check_only:
        print(f"Encabezados correctos en {len(pages)} páginas ({changed} con cambios pendientes).")
    else:
        print(f"Identificadores aplicados; {changed} archivos actualizados.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
