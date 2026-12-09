#!/usr/bin/env python3
"""Comprueba que las anclas del sitio español coincidan con las del original.

Uso:
    python3 scripts/check_anchors.py [book]
"""

from __future__ import annotations

import json
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class MainHeadingParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.in_main = 0
        self.ids: list[str | None] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "main":
            self.in_main += 1
        elif self.in_main and tag in {"h1", "h2", "h3", "h4", "h5", "h6"}:
            self.ids.append(dict(attrs).get("id"))

    def handle_endtag(self, tag: str) -> None:
        if tag == "main":
            self.in_main = max(0, self.in_main - 1)


def page_for(md_name: str) -> str:
    if md_name == "title-page.md":
        return "title-page.html"
    return md_name.removesuffix(".md") + ".html"


def main() -> int:
    book = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "book"
    data = json.loads((ROOT / "data" / "heading-ids.json").read_text(encoding="utf-8"))
    errors: list[str] = []
    checked = 0

    for md_name, headings in data["pages"].items():
        html = book / page_for(md_name)
        if not html.exists():
            errors.append(f"{md_name}: falta {html.name}")
            continue
        parser = MainHeadingParser()
        parser.feed(html.read_text(encoding="utf-8"))
        expected = [h["id"] for h in headings]
        if parser.ids != expected:
            errors.append(
                f"{md_name}: las anclas no coinciden "
                f"(esperadas {len(expected)}, encontradas {len(parser.ids)})"
            )
            for index, (a, b) in enumerate(zip(expected, parser.ids), start=1):
                if a != b:
                    errors.append(f"  encabezado #{index}: {a!r} != {b!r}")
                    break
        checked += 1

    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        print(f"\n{len(errors)} problema(s) de anclas en {checked} páginas.")
        return 1
    print(f"OK: anclas originales conservadas en {checked} páginas.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
