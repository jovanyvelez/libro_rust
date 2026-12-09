#!/usr/bin/env python3
"""Comprueba enlaces internos y anclas del sitio generado.

Incluye enlaces en línea, enlaces de referencia (`[texto][etiqueta]`) y
referencias abreviadas (`[etiqueta]`). Uso:
    python3 scripts/check_links.py [book]
"""

from __future__ import annotations

import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import verify_unit as vu  # noqa: E402

LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
REF_DEF_RE = re.compile(r"^\[([^\]]+)\]:\s*(\S+)(?:\s+.*)?$", re.MULTILINE)
REF_USE_RE = re.compile(r"(?<!!)\[([^\]]*)\]\[([^\]]*)\]")
SHORTCUT_RE = re.compile(r"(?<!!)\[([^\]]+)\](?![\(\[:])")
IMG_RE = re.compile(r"!\[[^\]]*\]\(([^)\s]+)")
IMG_TAG_RE = re.compile(r"<img\b[^>]*\bsrc=\"([^\"]+)\"", re.IGNORECASE)


class IdParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: set[str] = set()

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        for key, value in attrs:
            if key == "id" and value:
                self.ids.add(value)


def page_for_source(path: Path, src_dir: Path) -> str:
    rel = path.relative_to(src_dir).as_posix()
    if rel == "title-page.md":
        return "title-page.html"
    if rel == "404.md":
        return "404.html"
    return rel.removesuffix(".md") + ".html"


def collect_ids(book_dir: Path) -> dict[str, set[str]]:
    ids: dict[str, set[str]] = {}
    for html in book_dir.glob("*.html"):
        parser = IdParser()
        parser.feed(html.read_text(encoding="utf-8", errors="replace"))
        ids[html.name] = parser.ids
    return ids


def resolve_target(source: Path, src_dir: Path, target: str) -> tuple[str, str] | None:
    if target.startswith(("http://", "https://", "mailto:", "//", "javascript:")):
        return None
    parts = urlsplit(target)
    path = unquote(parts.path)
    anchor = unquote(parts.fragment)
    if not path:
        return page_for_source(source, src_dir), anchor
    if path.startswith("../"):
        return None
    if path.endswith(".md"):
        path = path[:-3] + ".html"
    if not path.endswith(".html"):
        return None
    if "/" in path:
        return None
    if path == "title-page.html":
        path = "index.html"
    return path, anchor


def references(text: str) -> tuple[dict[str, str], str]:
    text = vu.strip_code(text)
    refs: dict[str, str] = {}
    for label, target in REF_DEF_RE.findall(text):
        refs[label.strip().lower()] = target.strip().strip("<>")
    # Elimina definiciones para que no se interpreten como usos abreviados.
    text = REF_DEF_RE.sub("", text)
    return refs, text


def main() -> int:
    book_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "book"
    src_dir = ROOT / "src"
    if not book_dir.exists():
        print(f"No existe el sitio construido: {book_dir}", file=sys.stderr)
        return 2

    ids = collect_ids(book_dir)
    errors: list[str] = []
    checked = 0

    for md in sorted(src_dir.glob("*.md")):
        text = md.read_text(encoding="utf-8")
        refs, prose = references(text)
        targets = LINK_RE.findall(prose)
        targets += IMG_RE.findall(prose) + IMG_TAG_RE.findall(prose)

        for text_label, label in REF_USE_RE.findall(prose):
            key = (label or text_label).strip().lower()
            if key in refs:
                targets.append(refs[key])

        for label in SHORTCUT_RE.findall(prose):
            key = label.strip().lower()
            if key in refs:
                targets.append(refs[key])

        for target in targets:
            resolved = resolve_target(md, src_dir, target)
            if resolved is None:
                continue
            page, anchor = resolved
            checked += 1
            if page not in ids:
                errors.append(f"{md.name}: falta la página {page} (enlace {target!r})")
                continue
            if anchor and anchor not in ids[page]:
                errors.append(
                    f"{md.name}: ancla inexistente #{anchor} en {page} (enlace {target!r})"
                )

    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        print(f"\n{len(errors)} enlace(s) roto(s) de {checked} comprobados.")
        return 1

    print(f"OK: {checked} enlaces internos comprobados; no se encontraron anclas rotas.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
