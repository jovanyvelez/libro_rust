#!/usr/bin/env python3
"""Preprocesador de mdBook para la capa educativa interactiva.

La edición clásica vive en `src/` sin modificaciones. Este preprocesador añade
junto a los conceptos del piloto el HTML de `interactive/`, que permanece
oculto hasta que el lector activa el modo interactivo.

La variable de entorno TRPL_INTERACTIVE=0 permite construir una variante
estrictamente clásica, sin la capa adicional, a partir de la misma fuente.

Uso normal: mdBook lo invoca automáticamente. Para probarlo a mano:

    python3 scripts/mdbook_interactive.py supports html
    python3 scripts/mdbook_interactive.py < input.json > output.json
"""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path
from finalize_interactive import START, END

ROOT = Path(__file__).resolve().parent.parent
INTERACTIVE = ROOT / "interactive"
MANIFEST = INTERACTIVE / "manifest.json"
PLACEMENT = re.compile(r"<!-- trpl-before: ([\w-]+) -->\s*(.*?)\s*<!-- /trpl-before -->", re.S)


def marked(html: str) -> str:
    return f"\n\n{START}\n{html}\n{END}\n\n"


def insert_activities(content: str, fragment: str) -> str:
    for anchor, html in PLACEMENT.findall(fragment):
        heading = re.compile(rf"^#{{1,6}} .+ \{{#{re.escape(anchor)}\}}[ \t]*$", re.M)
        matches = list(heading.finditer(content))
        if len(matches) != 1:
            raise ValueError(f"Se esperaba un encabezado único #{anchor}")
        position = matches[0].start()
        content = content[:position] + marked(f'<div class="interactive-only">\n{html}\n</div>') + content[position:]
    return content.rstrip() + marked(PLACEMENT.sub("", fragment).strip())


def enabled() -> bool:
    value = os.environ.get("TRPL_INTERACTIVE", "1").strip().lower()
    return value not in {"0", "false", "no", "off"}


def source_name(chapter: dict) -> str:
    raw = chapter.get("source_path") or chapter.get("path") or ""
    return Path(str(raw)).name


def main() -> int:
    if len(sys.argv) >= 3 and sys.argv[1] == "supports":
        renderer = sys.argv[2]
        return 0 if renderer in {"html", "markdown"} else 1

    if not MANIFEST.exists():
        print(f"Falta el manifiesto interactivo: {MANIFEST}", file=sys.stderr)
        return 1

    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    chapters: dict[str, list[str]] = manifest.get("chapters", {})
    data = json.load(sys.stdin)
    if isinstance(data, list):
        _context, book = data
    else:
        book = data.get("book", data)

    if not enabled():
        json.dump(book, sys.stdout, ensure_ascii=False)
        return 0

    def process(items: list) -> int:
        for item in items:
            chapter = item.get("Chapter")
            if not chapter:
                continue
            name = source_name(chapter)
            if os.environ.get("TRPL_DEBUG"):
                print(f"chapter source_path={chapter.get('source_path')!r} name={name!r} mapped={name in chapters}", file=sys.stderr)
            files = chapters.get(name)
            if files:
                chunks: list[str] = []
                for relative in files:
                    path = INTERACTIVE / relative
                    if not path.exists():
                        print(f"Falta el contenido interactivo: {path}", file=sys.stderr)
                        return 1
                    chunks.append(path.read_text(encoding="utf-8").rstrip())
                try:
                    chapter["content"] = insert_activities(chapter["content"], "\n\n".join(chunks))
                except ValueError as error:
                    print(f"{name}: {error}", file=sys.stderr)
                    return 1
            if name == "title-page.md":
                notice = (INTERACTIVE / "portada.html").read_text(encoding="utf-8")
                content = chapter.get("content") or ""
                external = re.search(r"^> \*\*🚨.*$", content, re.M)
                if external:
                    content = content[:external.start()] + marked(notice.strip()) + content[external.start():]
                else:
                    content += marked(notice.strip())
                chapter["content"] = content
            nested = chapter.get("sub_items", [])
            if nested:
                result = process(nested)
                if result != 0:
                    return result
        return 0

    result = process(book.get("items", []))
    if result != 0:
        return result

    json.dump(book, sys.stdout, ensure_ascii=False)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
