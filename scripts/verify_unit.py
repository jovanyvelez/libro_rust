#!/usr/bin/env python3
"""Verifica que una unidad traducida conserve la estructura del original.

Comprueba, entre otras cosas:

- Bloques de código idénticos (contenido, cercas y atributos).
- Directivas `{{#include}}` y `{{#rustdoc_include}}` idénticas.
- Etiquetas `<Listing>` con el mismo número y archivo; solo puede cambiar la leyenda.
- Encabezados con el mismo número y nivel.
- Destinos de enlaces e imágenes sin cambios.
- Notas `> Note:` convertidas en `> Nota:`.
- Posibles párrafos que hayan quedado en inglés.

Uso:
    python3 scripts/verify_unit.py ch04-01-what-is-ownership.md
    python3 scripts/verify_unit.py reference/src/x.md src/x.md
"""

from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FENCE_RE = re.compile(r"^(\s{0,3}(?:>\s?)*)(`{3,}|~{3,})(.*)$")
BLOCKQUOTE_PREFIX_RE = re.compile(r"^(?:\s{0,3}>\s?)+")
HEADING_RE = re.compile(r"^(?:\s{0,3}>\s?)?(#{1,6})\s+(.*?)(?:\s+\{#.*?\})?\s*$")
LINK_RE = re.compile(r"(?<!!)\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
IMAGE_MD_RE = re.compile(r"!\[[^\]]*\]\(([^)\s]+)")
IMG_TAG_RE = re.compile(r"<img\b[^>]*\bsrc=\"([^\"]+)\"", re.IGNORECASE)
LISTING_RE = re.compile(r"<Listing\b([^>]*)>")
ATTR_RE = re.compile(r"([\w-]+)\s*=\s*(?:\"([^\"]*)\"|'([^']*)')")
DIRECTIVE_RE = re.compile(r"\{\{#[^}]+\}\}")
INLINE_CODE_RE = re.compile(r"(?<!`)`([^`]+)`(?!`)", re.DOTALL)
ENGLISH_STOPWORDS = {
    "the", "and", "that", "this", "with", "for", "from", "you", "your", "are",
    "is", "was", "were", "will", "can", "have", "has", "not", "but", "when",
    "what", "which", "how", "why", "where", "there", "their", "they", "them",
    "use", "using", "used", "into", "about", "because", "would", "should",
    "could", "these", "those", "then", "than", "also", "only", "more", "most",
    "some", "such", "each", "other", "first", "one", "two", "it", "its", "as",
    "at", "on", "in", "of", "to", "a", "an", "be", "by", "or", "if", "we",
    "our", "us", "do", "does", "did", "so", "no", "all", "any", "may", "might",
}
SPANISH_HINTS = set(
    "el la los las un una unos unas de del que en y o pero por para con sin "
    "sobre entre cuando como donde si no se es son está están puede pueden "
    "debes debe tienes tiene vamos veamos esto esta este estos estas".split()
)


def dequote(line: str) -> str:
    return BLOCKQUOTE_PREFIX_RE.sub("", line)


def extract_code_blocks(text: str) -> list[tuple[str, str]]:
    """Devuelve (info, contenido) de cada bloque cercado, conservando prefijos."""
    blocks: list[tuple[str, str]] = []
    current: list[str] | None = None
    info = ""
    fence_char = ""
    fence_len = 0

    for line in text.splitlines():
        match = FENCE_RE.match(dequote(line))
        if match and current is None:
            marker = match.group(2)
            info = match.group(3).strip()
            fence_char = marker[0]
            fence_len = len(marker)
            current = [line]
            continue
        if current is not None:
            current.append(line)
            if match:
                marker = match.group(2)
                if marker[0] == fence_char and len(marker) >= fence_len and not match.group(3).strip():
                    blocks.append((info, "\n".join(current)))
                    current = None
    if current is not None:
        blocks.append((info, "\n".join(current)))
    return blocks


def strip_code(text: str) -> str:
    """Sustituye los bloques de código por marcadores para analizar la prosa."""
    out: list[str] = []
    current: list[str] | None = None
    for line in text.splitlines():
        match = FENCE_RE.match(dequote(line))
        if match and current is None:
            current = [line]
            out.append("[[CODE]]")
            continue
        if current is not None:
            if match and not match.group(3).strip():
                current = None
            continue
        out.append(line)
    return "\n".join(out)


def headings(text: str) -> list[tuple[int, str]]:
    result = []
    prose = strip_code(text)
    for line in prose.splitlines():
        match = HEADING_RE.match(line)
        if match:
            body = re.sub(r"\s*\{#[^}]*\}\s*$", "", match.group(2)).strip()
            result.append((len(match.group(1)), body))
    return result


def listing_attrs(text: str) -> list[dict[str, str]]:
    result = []
    for match in LISTING_RE.finditer(text):
        attrs = {}
        for attr in ATTR_RE.finditer(match.group(1)):
            attrs[attr.group(1)] = attr.group(2) if attr.group(2) is not None else attr.group(3)
        result.append(attrs)
    return result


def link_targets(text: str) -> list[str]:
    prose = strip_code(text)
    return LINK_RE.findall(prose)


def inline_code(text: str) -> list[str]:
    prose = strip_code(text)
    prose = re.sub(r"<!--.*?-->", "", prose, flags=re.DOTALL)
    return [re.sub(r"\s+", " ", token).strip() for token in INLINE_CODE_RE.findall(prose)]


def image_targets(text: str) -> list[str]:
    prose = strip_code(text)
    return IMAGE_MD_RE.findall(prose) + IMG_TAG_RE.findall(prose)


def prose_blocks(text: str) -> list[str]:
    prose = strip_code(text)
    blocks: list[str] = []
    current: list[str] = []
    for line in prose.splitlines():
        if line.strip() == "":
            if current:
                blocks.append("\n".join(current))
                current = []
        else:
            current.append(line)
    if current:
        blocks.append("\n".join(current))
    return blocks


def english_leaks(text: str) -> list[str]:
    leaks = []
    text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)
    for block in prose_blocks(text):
        if block.lstrip().startswith(("```", "<Listing", "</Listing>", "|", "<!--", "#")):
            continue
        if re.match(r"^\[[^\]]+\]:\s", block.lstrip()):
            continue
        cleaned = re.sub(r"<!--.*?-->", "", block, flags=re.DOTALL)
        cleaned = re.sub(r"`[^`]*`", "", cleaned)
        cleaned = re.sub(r"<(?:[^>]*)>", "", cleaned)
        words = re.findall(r"[A-Za-z]+", cleaned.lower())
        if len(words) < 8:
            continue
        english = sum(1 for word in words if word in ENGLISH_STOPWORDS)
        spanish = sum(1 for word in words if word in SPANISH_HINTS)
        if english >= 4 and english > spanish * 2:
            leaks.append(block.splitlines()[0][:120])
    return leaks


def main() -> int:
    if len(sys.argv) == 2:
        name = sys.argv[1]
        en = ROOT / "reference" / "src" / name
        es = ROOT / "src" / name
    elif len(sys.argv) == 3:
        en = Path(sys.argv[1])
        es = Path(sys.argv[2])
    else:
        print(__doc__, file=sys.stderr)
        return 2

    if not en.exists():
        print(f"No existe el original: {en}", file=sys.stderr)
        return 2
    if not es.exists():
        print(f"No existe la traducción: {es}", file=sys.stderr)
        return 2

    en_text = en.read_text(encoding="utf-8")
    es_text = es.read_text(encoding="utf-8")
    errors: list[str] = []
    warnings: list[str] = []

    en_code = extract_code_blocks(en_text)
    es_code = extract_code_blocks(es_text)
    if en_code != es_code:
        errors.append(
            f"Los bloques de código difieren: original={len(en_code)}, traducción={len(es_code)}"
        )
        for index, (a, b) in enumerate(zip(en_code, es_code), start=1):
            if a != b:
                errors.append(
                    f"  primer bloque distinto: #{index} "
                    f"(info: {a[0]!r} vs {b[0]!r})"
                )
                break

    en_dirs = DIRECTIVE_RE.findall(en_text)
    es_dirs = DIRECTIVE_RE.findall(es_text)
    if en_dirs != es_dirs:
        errors.append(f"Las directivas de inclusión difieren ({len(en_dirs)} vs {len(es_dirs)}).")

    en_list = listing_attrs(en_text)
    es_list = listing_attrs(es_text)
    if len(en_list) != len(es_list):
        errors.append(f"El número de listados difiere: {len(en_list)} vs {len(es_list)}.")
    for index, (a, b) in enumerate(zip(en_list, es_list), start=1):
        for key in ("number", "file-name"):
            if a.get(key) != b.get(key):
                errors.append(
                    f"El listado #{index} cambia `{key}`: {a.get(key)!r} vs {b.get(key)!r}"
                )
        if a.get("caption") == b.get("caption") and a.get("caption"):
            warnings.append(
                f"La leyenda del listado {a.get('number', index)} no parece traducida."
            )

    en_heads = headings(en_text)
    es_heads = headings(es_text)
    if len(en_heads) != len(es_heads):
        errors.append(f"El número de encabezados difiere: {len(en_heads)} vs {len(es_heads)}.")
    for index, (a, b) in enumerate(zip(en_heads, es_heads), start=1):
        if a[0] != b[0]:
            errors.append(
                f"El encabezado #{index} cambia de nivel: {a[0]} vs {b[0]} ({b[1][:60]!r})."
            )

    en_links = link_targets(en_text)
    es_links = link_targets(es_text)
    if es.name == "SUMMARY.md":
        missing = Counter(en_links) - Counter(es_links)
        if missing:
            errors.append(f"Faltan destinos de enlaces en SUMMARY.md: {list(missing)[:5]}")
    elif Counter(en_links) != Counter(es_links):
        errors.append("Los destinos de los enlaces difieren.")
        missing = Counter(en_links) - Counter(es_links)
        extra = Counter(es_links) - Counter(en_links)
        if missing:
            errors.append(f"  faltan: {list(missing)[:5]}")
        if extra:
            errors.append(f"  sobran: {list(extra)[:5]}")

    en_images = image_targets(en_text)
    es_images = image_targets(es_text)
    if Counter(en_images) != Counter(es_images):
        errors.append("Los destinos de las imágenes difieren.")

    en_inline = inline_code(en_text)
    es_inline = inline_code(es_text)
    missing_inline = Counter(en_inline) - Counter(es_inline)
    extra_inline = Counter(es_inline) - Counter(en_inline)
    if missing_inline:
        errors.append(
            "Faltan fragmentos de código en línea del original: "
            f"{list(missing_inline)[:10]}"
        )
    if extra_inline:
        warnings.append(
            "Hay fragmentos de código en línea nuevos (revisar): "
            f"{list(extra_inline)[:10]}"
        )

    en_notes = len(re.findall(r"^>\s*Note:\s", en_text, re.MULTILINE))
    es_notes = len(re.findall(r"^>\s*Nota:\s", es_text, re.MULTILINE))
    if en_notes != es_notes:
        errors.append(f"Las notas difieren: {en_notes} «Note:» vs {es_notes} «Nota:».")
    if re.search(r"^>\s*Note:\s", es_text, re.MULTILINE):
        errors.append("Quedan notas con el prefijo inglés «Note:».")
    if re.search(r"^>.*<!--\s*$", es_text, re.MULTILINE):
        errors.append("Hay un comentario HTML dividido dentro de una cita; déjalo en una sola línea.")

    if re.search(r"(?<![`\w])Listing\s+\d", strip_code(es_text)):
        warnings.append("Hay referencias a «Listing» sin traducir; se espera «listado».")

    for leak in english_leaks(es_text):
        warnings.append(f"Posible párrafo en inglés: {leak!r}")

    for error in errors:
        print(f"ERROR: {error}")
    for warning in warnings:
        print(f"AVISO: {warning}")
    if errors:
        print(f"\n{len(errors)} error(es), {len(warnings)} aviso(s).")
        return 1
    print(f"OK: {es.name} conserva la estructura ({len(warnings)} aviso(s)).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
