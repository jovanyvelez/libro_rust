#!/usr/bin/env python3
"""Finaliza la salida HTML de mdBook, sin dependencias ni cambios en src/."""

from __future__ import annotations

import re
import sys
from pathlib import Path

START = "<!-- trpl-interactive:start -->"
END = "<!-- trpl-interactive:end -->"
COVER_START = "<!-- trpl-cover:start -->"
COVER_END = "<!-- trpl-cover:end -->"
LAYER = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
COVER = re.compile(re.escape(COVER_START) + r".*?" + re.escape(COVER_END), re.S)
CSS_TAG = re.compile(
    r'^[ \t]*<link\b[^>]*href="[^"]*'
    r'theme/interactive(?:-[a-f0-9]+)?\.css"[^>]*>[ \t]*\n?',
    re.M,
)
JS_TAG = re.compile(
    r'^[ \t]*<script\b[^>]*src="[^"]*'
    r'theme/interactive(?:-[a-f0-9]+)?\.js"[^>]*></script>[ \t]*\n?',
    re.M,
)


def mark_edition(text: str, edition: str) -> str:
    if "data-trpl-edition=" in text:
        return re.sub(
            r'data-trpl-edition="[^"]*"',
            f'data-trpl-edition="{edition}"',
            text,
            count=1,
        )
    return re.sub(r"<html\b([^>]*)>", rf'<html\1 data-trpl-edition="{edition}">', text, count=1, flags=re.I)


def finalize(book: Path, edition: str = "interactive") -> None:
    if not book.is_dir():
        raise ValueError(f"No existe la salida HTML: {book}")
    if edition not in {"interactive", "classic"}:
        raise ValueError(f"Edición desconocida: {edition}")
    has_css_users = False
    has_js_users = False
    for path in book.rglob("*.html"):
        text = path.read_text(encoding="utf-8")
        if text.count(START) != text.count(END):
            raise ValueError(f"Marcadores interactivos incompletos en {path}")
        if text.count(COVER_START) != text.count(COVER_END):
            raise ValueError(f"Marcadores de portada incompletos en {path}")
        is_cover = COVER_START in text
        blocks = LAYER.findall(text)
        has_layer = any("data-chapter-id=" in block for block in blocks)
        has_notice = any("trpl-notice" in block for block in blocks)
        if path.name == "print.html":
            text = LAYER.sub("", text)
            text = COVER.sub("", text)
            is_cover = False
            has_layer = False
            has_notice = False
        if is_cover or has_layer or has_notice:
            has_css_users = True
        else:
            text = CSS_TAG.sub("", text)
        if has_layer or has_notice:
            has_js_users = True
        else:
            text = JS_TAG.sub("", text)
        path.write_text(mark_edition(text, edition), encoding="utf-8")
    # Solo recursos generados de la capa, nunca archivos fuente del tema.
    for pattern, keep in (("interactive*.css", has_css_users), ("interactive*.js", has_js_users)):
        if keep:
            continue
        for path in (book / "theme").glob(pattern):
            if re.fullmatch(r"interactive(?:-[a-f0-9]+)?\.(css|js)", path.name):
                path.unlink()


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "--classic":
        finalize(Path(sys.argv[2] if len(sys.argv) > 2 else "book-classic"), "classic")
    else:
        finalize(Path(sys.argv[1] if len(sys.argv) > 1 else "book"))
