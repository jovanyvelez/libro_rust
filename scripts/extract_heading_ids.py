#!/usr/bin/env python3
"""Extrae los identificadores de encabezado del sitio inglés de referencia.

El resultado se guarda en `data/heading-ids.json` y es la fuente que usa
`heading_ids.py` para conservar las anclas originales en la edición española.

Uso:
    python3 scripts/extract_heading_ids.py reference/book-en data/heading-ids.json
"""

from __future__ import annotations

import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path


class MainHeadingParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.in_main = 0
        self.current: dict | None = None
        self.headings: list[dict] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "main":
            self.in_main += 1
            return
        if self.in_main and re.fullmatch(r"h[1-6]", tag):
            attrs_dict = dict(attrs)
            self.current = {
                "level": int(tag[1]),
                "id": attrs_dict.get("id"),
                "text": "",
            }
            self.headings.append(self.current)

    def handle_endtag(self, tag: str) -> None:
        if tag == "main":
            self.in_main = max(0, self.in_main - 1)
            return
        if self.current is not None and tag == f"h{self.current['level']}":
            self.current = None

    def handle_data(self, data: str) -> None:
        if self.current is not None:
            self.current["text"] += data


def page_for(md_name: str) -> str | None:
    if md_name == "SUMMARY.md":
        return None
    if md_name == "title-page.md":
        return "index.html"
    return md_name.removesuffix(".md") + ".html"


def main() -> int:
    if len(sys.argv) != 3:
        print(__doc__, file=sys.stderr)
        return 2

    book_dir = Path(sys.argv[1])
    out_path = Path(sys.argv[2])
    src_dir = Path("src")
    pages: dict[str, list[dict]] = {}
    missing: list[str] = []

    for md in sorted(src_dir.glob("*.md")):
        html_name = page_for(md.name)
        if html_name is None:
            continue
        html_path = book_dir / html_name
        if not html_path.exists():
            missing.append(f"{md.name} -> {html_name}")
            continue
        parser = MainHeadingParser()
        parser.feed(html_path.read_text(encoding="utf-8"))
        pages[md.name] = parser.headings

    if missing:
        print("Faltan páginas construidas:", file=sys.stderr)
        for item in missing:
            print(f"  - {item}", file=sys.stderr)
        return 1

    data = {
        "source_revision": "c976903459e37407cfa6964530ea3469957b3549",
        "generated_from": str(book_dir),
        "note": "Identificadores del HTML inglés; no editar a mano.",
        "pages": pages,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    total = sum(len(v) for v in pages.values())
    print(f"Guardados {total} encabezados de {len(pages)} páginas en {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
