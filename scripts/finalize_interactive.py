#!/usr/bin/env python3
"""Finaliza la salida HTML de mdBook, sin dependencias ni cambios en src/."""

from __future__ import annotations

import re
import sys
from pathlib import Path

START = "<!-- trpl-interactive:start -->"
END = "<!-- trpl-interactive:end -->"
LAYER = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
ASSET_TAG = re.compile(
    r'^[ \t]*<(?:link\b[^>]*href|script\b[^>]*src)="[^"]*'
    r'theme/interactive(?:-[a-f0-9]+)?\.(?:css|js)"[^>]*>(?:</script>)?[ \t]*\n?',
    re.M,
)


def finalize(book: Path) -> None:
    if not book.is_dir():
        raise ValueError(f"No existe la salida HTML: {book}")
    has_layers = False
    for path in book.rglob("*.html"):
        text = path.read_text(encoding="utf-8")
        if text.count(START) != text.count(END):
            raise ValueError(f"Marcadores interactivos incompletos en {path}")
        if path.name == "print.html":
            text = LAYER.sub("", text)
        if not any('data-chapter-id=' in block for block in LAYER.findall(text)):
            text = ASSET_TAG.sub("", text)
        else:
            has_layers = True
        path.write_text(text, encoding="utf-8")
    if not has_layers:
        # Solo recursos generados de la capa, nunca archivos fuente del tema.
        for pattern in ("interactive*.css", "interactive*.js"):
            for path in (book / "theme").glob(pattern):
                if re.fullmatch(r"interactive(?:-[a-f0-9]+)?\.(css|js)", path.name):
                    path.unlink()


if __name__ == "__main__":
    finalize(Path(sys.argv[1] if len(sys.argv) > 1 else "book"))
