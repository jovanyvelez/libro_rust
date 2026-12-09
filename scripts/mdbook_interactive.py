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

import html
import json
import os
import re
import sys
from pathlib import Path
from finalize_interactive import START, END

ROOT = Path(__file__).resolve().parent.parent
INTERACTIVE = ROOT / "interactive"
MANIFEST = INTERACTIVE / "manifest.json"
COVER = INTERACTIVE / "portada.html"
SITE_DATA = ROOT / "data" / "site.json"
PLACEMENT = re.compile(r"<!-- trpl-before: ([\w-]+) -->\s*(.*?)\s*<!-- /trpl-before -->", re.S)


def marked(html: str) -> str:
    return f"\n\n{START}\n{html}\n{END}\n\n"


def separate_pre(html: str) -> str:
    """Separa los bloques <pre> para que mdBook no los interprete como HTML roto."""
    return re.sub(r"<pre\b.*?</pre>", lambda match: f"\n\n{match.group(0)}\n\n", html, flags=re.S)


def insert_fragment(content: str, fragment: str, wrapper: str | None) -> str:
    for anchor, html in PLACEMENT.findall(fragment):
        heading = re.compile(rf"^#{{1,6}} .+ \{{#{re.escape(anchor)}\}}[ \t]*$", re.M)
        matches = list(heading.finditer(content))
        if len(matches) != 1:
            raise ValueError(f"Se esperaba un encabezado único #{anchor}")
        position = matches[0].start()
        block = f'<div class="interactive-only">\n{html}\n</div>' if wrapper else html
        content = content[:position] + marked(block) + content[position:]
    return content.rstrip() + marked(PLACEMENT.sub("", fragment).strip())


def insert_activities(content: str, fragment: str) -> str:
    return insert_fragment(content, fragment, wrapper="interactive")


def insert_notices(content: str, fragment: str) -> str:
    # Los avisos no se envuelven en .interactive-only: son navegación editorial
    # visible también en la lectura clásica.
    return insert_fragment(content, fragment, wrapper=None)


def enabled() -> bool:
    value = os.environ.get("TRPL_INTERACTIVE", "1").strip().lower()
    return value not in {"0", "false", "no", "off"}


def rust_version() -> str:
    plain = ROOT / "rust-toolchain"
    if plain.is_file():
        return plain.read_text(encoding="utf-8").strip()
    toml = ROOT / "rust-toolchain.toml"
    match = re.search(r'channel\s*=\s*"([^"]+)"', toml.read_text(encoding="utf-8"))
    if not match:
        raise ValueError("No se pudo leer la versión de Rust de rust-toolchain.toml")
    return match.group(1)


def rust_edition() -> str:
    config = (ROOT / "book.toml").read_text(encoding="utf-8")
    section = re.search(r"^\[rust\]\s*$(.*?)(?=^\[|\Z)", config, re.M | re.S)
    if not section:
        raise ValueError("Falta la sección [rust] en book.toml")
    match = re.search(r'^edition\s*=\s*"([^"]+)"', section.group(1), re.M)
    if not match:
        raise ValueError("Falta rust.edition en book.toml")
    return match.group(1)


def render_cover(manifest: dict) -> str:
    """Sustituye los datos de la portada por valores tomados del proyecto."""
    site = json.loads(SITE_DATA.read_text(encoding="utf-8"))
    values = {
        "rust_version": rust_version(),
        "rust_edition": rust_edition(),
        "source_revision_short": str(manifest.get("source_revision", ""))[:7],
        "public_url": site["public_url"],
        "repository_url": site["repository_url"],
        "upstream_url": site["upstream_url"],
        "brown_url": site["brown_url"],
    }
    cover = COVER.read_text(encoding="utf-8")
    for key, value in values.items():
        cover = cover.replace("{{" + key + "}}", html.escape(value, quote=True))
    return cover


def drop_cover(items: list) -> list:
    """La portada nueva solo existe en la edición con capa interactiva."""
    kept = []
    for item in items:
        chapter = item.get("Chapter")
        if chapter and source_name(chapter) == "index.md":
            continue
        if chapter:
            chapter["sub_items"] = drop_cover(chapter.get("sub_items", []))
        kept.append(item)
    return kept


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
    notices: dict[str, list[str]] = manifest.get("notices", {})
    data = json.load(sys.stdin)
    if isinstance(data, list):
        _context, book = data
    else:
        book = data.get("book", data)

    if not enabled():
        book["items"] = drop_cover(book.get("items", []))

        def add_notices(items: list) -> int:
            for item in items:
                chapter = item.get("Chapter")
                if not chapter:
                    continue
                name = source_name(chapter)
                files = notices.get(name)
                if files:
                    chunks = []
                    for relative in files:
                        path = INTERACTIVE / relative
                        if not path.exists():
                            print(f"Falta el aviso interactivo: {path}", file=sys.stderr)
                            return 1
                        chunks.append(path.read_text(encoding="utf-8").rstrip())
                    chapter["content"] = insert_notices(
                        chapter["content"], separate_pre("\n\n".join(chunks))
                    )
                nested = chapter.get("sub_items", [])
                if nested and add_notices(nested) != 0:
                    return 1
            return 0

        if add_notices(book.get("items", [])) != 0:
            return 1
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
            if name == "index.md":
                chapter["content"] = render_cover(manifest)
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
                    chapter["content"] = insert_activities(
                        chapter["content"], separate_pre("\n\n".join(chunks))
                    )
                except ValueError as error:
                    print(f"{name}: {error}", file=sys.stderr)
                    return 1
            notice_files = notices.get(name)
            if notice_files:
                chunks = []
                for relative in notice_files:
                    path = INTERACTIVE / relative
                    if not path.exists():
                        print(f"Falta el aviso interactivo: {path}", file=sys.stderr)
                        return 1
                    chunks.append(path.read_text(encoding="utf-8").rstrip())
                try:
                    chapter["content"] = insert_notices(
                        chapter["content"], separate_pre("\n\n".join(chunks))
                    )
                except ValueError as error:
                    print(f"{name}: {error}", file=sys.stderr)
                    return 1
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
