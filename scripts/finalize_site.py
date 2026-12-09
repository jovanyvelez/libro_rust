#!/usr/bin/env python3
"""Finaliza metadatos, selector de edición y mapa del sitio.

Se ejecuta **después** de mdBook y de copiar la variante clásica a `book/clasico/`.
No modifica `src/`, `interactive/` ni la estructura de capítulos. Es idempotente.
"""

from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import re
import shutil
import sys
import xml.sax.saxutils as sax
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE_FILE = ROOT / "data" / "site.json"
OG_SOURCE = ROOT / "theme" / "og-cover.png"
SITE = json.loads(SITE_FILE.read_text(encoding="utf-8"))
PUBLIC = SITE["public_url"].rstrip("/") + "/"
SITE_NAME = SITE["site_name"]
LOCALE = SITE["locale"]

TITLE_RE = re.compile(r"<title>(.*?)</title>", re.S)
DESC_RE = re.compile(r'<meta name="description" content="[^"]*">')
ROBOTS_RE = re.compile(r'<meta name="robots" content="[^"]*">')
REMOVE_HEAD_RE = re.compile(
    r"\n?[ \t]*(?:"
    r'<link rel="canonical"[^>]*>|'
    r'<link rel="alternate"[^>]*>|'
    r'<meta property="og:[^"]*"[^>]*>|'
    r'<meta name="twitter:[^"]*"[^>]*>|'
    r'<meta name="trpl-edition"[^>]*>'
    r")[ \t]*\n?",
    re.I,
)
SWITCHER_RE = re.compile(
    r"\n?[ \t]*<nav class=\"trpl-edition-switcher\".*?</nav>[ \t]*\n?",
    re.S,
)
SIDEBAR_RE = re.compile(r'(<nav id="mdbook-sidebar"[^>]*>)', re.S)
DOCS_LINK_RE = re.compile(r'href="\.\./(reference|std|nomicon|unstable-book)/([^"]+)"')


def rewrite_docs_links(text: str) -> str:
    """Los enlaces del libro oficial a ../std y ../reference no existen bajo /libro_rust/."""
    return DOCS_LINK_RE.sub(r'href="https://doc.rust-lang.org/\1/\2"', text)


def page_url(rel: str, classic: bool, index: bool) -> str:
    prefix = "clasico/" if classic else ""
    if index:
        return PUBLIC + prefix
    return PUBLIC + prefix + rel


def counterpart_url(rel: str, classic: bool, index: bool) -> str:
    if classic:
        return page_url(rel, False, index)
    return page_url(rel, True, index)


def page_title(raw: str, index: bool) -> str:
    if index:
        return "El lenguaje de programación Rust"
    title = re.sub(r"\s+-\s+El lenguaje de programación Rust\s*$", "", html.unescape(raw)).strip()
    return title or "El lenguaje de programación Rust"


def description_for(title: str, rel: str, classic: bool, index: bool, activities: bool) -> str:
    if index:
        if classic:
            return (
                "Edición clásica en español de El lenguaje de programación Rust: "
                "el libro oficial para leer de principio a fin, con navegación y búsqueda."
            )
        return (
            "Edición comunitaria en español de El lenguaje de programación Rust. "
            "Elige la edición clásica, fiel al libro oficial, o la edición interactiva "
            "con actividades, visualizaciones y progreso local."
        )
    if classic:
        return (
            f"«{title}» en la edición clásica en español de El lenguaje de programación Rust. "
            "Traducción fiel del libro oficial, con navegación, búsqueda y ejemplos originales."
        )
    if activities:
        return (
            f"«{title}» en la edición interactiva en español de El lenguaje de programación Rust. "
            "Incluye actividades, análisis de código y retroalimentación pedagógica."
        )
    return (
        f"«{title}» en la edición interactiva en español de El lenguaje de programación Rust. "
        "Explicaciones claras y ejemplos originales, con actividades opcionales."
    )


def document_title(title: str, classic: bool, index: bool) -> str:
    if index:
        if classic:
            return "El lenguaje de programación Rust — Edición clásica en español"
        return "El lenguaje de programación Rust — Edición comunitaria en español"
    suffix = "Edición clásica" if classic else "Edición interactiva"
    return f"{title} · {suffix}"


def switcher(classic: bool, classic_href: str, interactive_href: str) -> str:
    current_classic = ' aria-current="page"' if classic else ""
    current_interactive = ' aria-current="page"' if not classic else ""
    classic_title = "Edición actual: clásica" if classic else "Abrir esta página en la edición clásica"
    interactive_title = (
        "Edición actual: interactiva" if not classic else "Abrir esta página en la edición interactiva"
    )
    return f"""
<nav class="trpl-edition-switcher" aria-label="Edición del libro" data-edition-switcher>
  <p class="trpl-edition-switcher-label">Edición</p>
  <div class="trpl-edition-switcher-links">
    <a href="{html.escape(classic_href, quote=True)}" data-edition-link="classic" title="{classic_title}"{current_classic}>Clásica</a>
    <a href="{html.escape(interactive_href, quote=True)}" data-edition-link="interactive" title="{interactive_title}"{current_interactive}>Interactiva</a>
  </div>
</nav>
"""


def meta_block(
    title: str,
    description: str,
    canonical: str,
    alternate: str,
    classic: bool,
    index: bool,
) -> str:
    tags = [
        f'<meta name="description" content="{html.escape(description, quote=True)}">',
        f'<meta name="trpl-edition" content="{"classic" if classic else "interactive"}">',
        f'<link rel="canonical" href="{html.escape(canonical, quote=True)}">',
        f'<link rel="alternate" type="text/html" href="{html.escape(alternate, quote=True)}" '
        f'title="{"Edición interactiva" if classic else "Edición clásica"}">',
        f'<meta property="og:type" content="{"website" if index else "article"}">',
        f'<meta property="og:site_name" content="{html.escape(SITE_NAME, quote=True)}">',
        f'<meta property="og:title" content="{html.escape(title, quote=True)}">',
        f'<meta property="og:description" content="{html.escape(description, quote=True)}">',
        f'<meta property="og:url" content="{html.escape(canonical, quote=True)}">',
        f'<meta property="og:locale" content="{html.escape(LOCALE, quote=True)}">',
    ]
    if OG_SOURCE.is_file():
        image = PUBLIC + "og-cover.png"
        tags.extend(
            [
                f'<meta property="og:image" content="{html.escape(image, quote=True)}">',
                '<meta property="og:image:width" content="1200">',
                '<meta property="og:image:height" content="630">',
                '<meta property="og:image:alt" content="El lenguaje de programación Rust — edición comunitaria en español">',
            ]
        )
    tags.append('<meta name="twitter:card" content="summary_large_image">')
    return "\n".join(tags) + "\n"


def finalize_page(path: Path, book: Path) -> str | None:
    rel = path.relative_to(book).as_posix()
    text = rewrite_docs_links(path.read_text(encoding="utf-8"))
    if rel in {"print.html", "404.html", "toc.html"} or rel.endswith("/print.html") or rel.endswith("/404.html"):
        if rel.endswith("404.html"):
            text = ROBOTS_RE.sub("", text)
            text = text.replace("</head>", '<meta name="robots" content="noindex">\n</head>', 1)
        path.write_text(text, encoding="utf-8")
        return None

    classic = rel.startswith("clasico/")
    page_rel = rel[len("clasico/") :] if classic else rel
    index = page_rel == "index.html"
    match = TITLE_RE.search(text)
    raw_title = match.group(1) if match else "El lenguaje de programación Rust"
    title = page_title(raw_title, index)
    activities = "data-chapter-id=" in text
    description = description_for(title, page_rel, classic, index, activities)
    canonical = page_url(page_rel, classic, index)
    alternate = counterpart_url(page_rel, classic, index)
    # En la variante clásica, title-page.html duplica la página de título que ya
    # se publica en /clasico/. El canónico evita competir consigo misma.
    if classic and page_rel == "title-page.html":
        canonical = page_url("index.html", True, True)
    doc_title = document_title(title, classic, index)

    text = REMOVE_HEAD_RE.sub("", text)
    if match:
        text = text[: match.start()] + f"<title>{html.escape(doc_title)}</title>" + text[match.end() :]
    else:
        text = text.replace("</head>", f"<title>{html.escape(doc_title)}</title>\n</head>", 1)
    meta = meta_block(doc_title, description, canonical, alternate, classic, index)
    if DESC_RE.search(text):
        text = DESC_RE.sub(meta, text, count=1)
    else:
        text = text.replace("</head>", meta + "</head>", 1)

    counterpart = book / (("" if classic else "clasico/") + page_rel)
    if not counterpart.is_file():
        raise ValueError(f"Falta la página equivalente para el selector: {counterpart}")

    text = SWITCHER_RE.sub("", text)
    current = page_rel
    if classic:
        classic_href, interactive_href = current, "../" + current
    else:
        classic_href, interactive_href = "clasico/" + current, current
    sidebar = SIDEBAR_RE.search(text)
    if sidebar:
        opening = sidebar.group(1).replace('class="sidebar"', 'class="sidebar has-edition-switcher"')
        text = (
            text[: sidebar.start()]
            + opening
            + switcher(classic, classic_href, interactive_href)
            + text[sidebar.end() :]
        )
    path.write_text(text, encoding="utf-8")
    return canonical


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("book", nargs="?", type=Path, default=ROOT / "book")
    args = parser.parse_args()
    book = args.book
    if not book.is_dir():
        print(f"ERROR: no existe la salida HTML {book}", file=sys.stderr)
        return 1

    if OG_SOURCE.is_file():
        shutil.copyfile(OG_SOURCE, book / "og-cover.png")

    urls: list[tuple[str, Path]] = []
    seen: set[str] = set()
    for path in sorted(book.rglob("*.html")):
        canonical = finalize_page(path, book)
        if canonical and canonical not in seen:
            seen.add(canonical)
            urls.append((canonical, path))

    today = dt.datetime.now(dt.timezone.utc).date().isoformat()
    entries = []
    for canonical, path in urls:
        lastmod = dt.datetime.fromtimestamp(path.stat().st_mtime, dt.timezone.utc).date().isoformat()
        entries.append(
            "  <url>\n"
            f"    <loc>{sax.escape(canonical)}</loc>\n"
            f"    <lastmod>{lastmod}</lastmod>\n"
            "  </url>"
        )
    sitemap = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(entries)
        + "\n</urlset>\n"
    )
    (book / "sitemap.xml").write_text(sitemap, encoding="utf-8")
    (book / "robots.txt").write_text(
        "User-agent: *\nAllow: /\n\nSitemap: " + PUBLIC + "sitemap.xml\n", encoding="utf-8"
    )
    print(f"Metadatos y selector de edición aplicados a {len(urls)} páginas.")
    print(f"Sitemap: {len(urls)} URL; fecha de referencia {today}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
