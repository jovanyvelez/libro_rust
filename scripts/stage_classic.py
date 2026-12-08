#!/usr/bin/env python3
"""Copia la variante clásica al subdirectorio /clasico/ del sitio publicado.

No toca `src/` ni `main`. El sitio con la capa interactiva sigue siendo la raíz
de `book/`; esta copia permite conservar una edición estrictamente clásica en
una URL estable.
"""

from __future__ import annotations

import shutil
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = tomllib.loads((ROOT / "book.toml").read_text(encoding="utf-8"))
SITE_URL = CONFIG["output"]["html"]["site-url"].rstrip("/")
CLASSIC_URL = SITE_URL + "/clasico/"


def stage(source: Path, destination: Path) -> None:
    if not (source / "index.html").is_file():
        raise ValueError(f"No existe la salida clásica: {source}")
    if destination.exists():
        shutil.rmtree(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(source, destination)

    # mdBook usa la URL absoluta del sitio en la página 404. Al publicar la
    # variante clásica bajo /clasico/, debe apuntar a esa misma ubicación.
    for html in destination.rglob("*.html"):
        text = html.read_text(encoding="utf-8")
        updated = text.replace(f'"{SITE_URL}/', f'"{CLASSIC_URL}')
        if updated != text:
            html.write_text(updated, encoding="utf-8")


def main() -> int:
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "book-classic"
    destination = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "book" / "clasico"
    try:
        stage(source, destination)
    except (OSError, ValueError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(f"Edición clásica publicada en {destination} ({CLASSIC_URL})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
