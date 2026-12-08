#!/usr/bin/env python3
"""Audita terminología y restos de inglés en los archivos traducidos.

Uso:
    python3 scripts/audit_terminology.py [archivo...]
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import verify_unit as vu  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
STATUS = ROOT / "data" / "status.json"

RULES: list[tuple[re.Pattern[str], str]] = [
    (re.compile(r"\bordenador(es)?\b", re.I), "usa «computadora»"),
    (re.compile(r"\bfichero(s)?\b", re.I), "usa «archivo»"),
    (re.compile(r"\bvosotros\b", re.I), "usa «tú» / «ustedes» según el contexto, nunca «vosotros»"),
    (re.compile(r"\busted(es)?\b", re.I), "usa «tú»"),
    (re.compile(r"\balocaci[oó]n\b|\bdesalocaci[oó]n\b", re.I), "usa «asignación/liberación de memoria»"),
    (re.compile(r"\brebanada(s)?\b", re.I), "el término aprobado es «slice»"),
    (re.compile(r"\brasgo(s)?\b", re.I), "el término aprobado es «trait»"),
    (re.compile(r"\bpunto flotante\b", re.I), "usa «coma flotante»"),
    (re.compile(r"\bdesreferenciamiento\b", re.I), "usa «desreferenciación»"),
    (re.compile(r"\bListing\s+\d", re.I), "usa «listado»"),
    (re.compile(r"\bFigure\s+\d", re.I), "usa «figura»"),
    (re.compile(r"\bTable\s+[A-Z]-\d", re.I), "usa «tabla»"),
    (re.compile(r"\bChapter\s+\d", re.I), "usa «capítulo»"),
    (re.compile(r"Filename:"), "usa «Archivo:»"),
    (re.compile(r"^>\s*Note:", re.M), "usa «> Nota:»"),
    (re.compile(r"\bp\. ej\.", re.I), "usa «por ejemplo»"),
    (re.compile(r"\blink(s)?\b", re.I), "usa «enlace»"),
    (re.compile(r"\bemail\b", re.I), "usa «correo electrónico»"),
    (re.compile(r"\bperformance\b", re.I), "usa «rendimiento»"),
    (re.compile(r"\bboilerplate\b", re.I), "usa «código repetitivo»"),
    (re.compile(r"\bunder the hood\b", re.I), "usa «internamente»"),
    (re.compile(r"\btrade-?off(s)?\b", re.I), "usa «compromiso»"),
]

def strip_code(text: str) -> str:
    return vu.strip_code(text)


def main() -> int:
    if len(sys.argv) > 1:
        files = [Path(arg) for arg in sys.argv[1:]]
    else:
        data = json.loads(STATUS.read_text(encoding="utf-8"))
        files = [
            SRC / name
            for name, unit in data["units"].items()
            if unit["status"] in {"translated", "reviewed", "verified"}
            and not name.startswith("appendix-08")
            and (SRC / name).exists()
        ]

    findings = 0
    for path in sorted(files):
        if not path.exists():
            continue
        text = strip_code(path.read_text(encoding="utf-8"))
        text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)
        text = re.sub(r"\]\([^)]*\)", "]", text)
        text = re.sub(r"\]\[[^\]]*\]", "]", text)
        for line_no, raw_line in enumerate(text.splitlines(), start=1):
            line = re.sub(r"`[^`]*`", "", raw_line)
            line = re.sub(r"<[^>]+>", "", line)
            line = re.sub(r"\{#[^}]*\}", "", line)
            if line.lstrip().startswith(("[", "<Listing", "</Listing>")):
                continue
            for pattern, message in RULES:
                if pattern.search(line):
                    print(f"{path.relative_to(ROOT)}:{line_no}: {message}: {line.strip()[:140]}")
                    findings += 1

    if findings:
        print(f"\n{findings} posible(s) incidencia(s) terminológica(s).")
        return 1
    print("Auditoría terminológica: sin incidencias.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
