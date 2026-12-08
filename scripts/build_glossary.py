#!/usr/bin/env python3
"""Genera el glosario navegable del sitio a partir de GLOSSARY.md.

El archivo `src/appendix-08-glosario.md` es generado; no se edita a mano.
Uso:
    python3 scripts/build_glossary.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "GLOSSARY.md"
TARGET = ROOT / "src" / "appendix-08-glosario.md"

TABLE_HEADER = re.compile(r"^\|\s*Original\s*\|\s*Decisión\s*\|\s*Cat\.\s*\|", re.IGNORECASE)
SECTION_RE = re.compile(r"^##\s+(.+?)\s*$")
ROW_RE = re.compile(r"^\|(.+)\|\s*$")


def split_row(line: str) -> list[str]:
    cells = line.strip().strip("|").split("|")
    return [cell.strip() for cell in cells]


def slugify(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[áàäâ]", "a", text)
    text = re.sub(r"[éèëê]", "e", text)
    text = re.sub(r"[íìïî]", "i", text)
    text = re.sub(r"[óòöô]", "o", text)
    text = re.sub(r"[úùüû]", "u", text)
    text = text.replace("ñ", "n")
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-")


def main() -> int:
    lines = SOURCE.read_text(encoding="utf-8").splitlines()
    sections: list[tuple[str, list[list[str]]]] = []
    current_title: str | None = None
    current_rows: list[list[str]] = []
    in_table = False
    saw_header = False

    for line in lines:
        section = SECTION_RE.match(line)
        if section:
            if current_title and current_rows:
                sections.append((current_title, current_rows))
            current_title = section.group(1).strip()
            current_rows = []
            in_table = False
            saw_header = False
            continue

        if current_title is None:
            continue

        if TABLE_HEADER.match(line):
            in_table = True
            saw_header = True
            continue
        if in_table and re.match(r"^\|[-:\s|]+\|\s*$", line):
            continue
        if in_table:
            row = ROW_RE.match(line)
            if row:
                cells = split_row(line)
                if len(cells) >= 4:
                    current_rows.append(cells[:4])
            else:
                in_table = False
    if current_title and current_rows:
        sections.append((current_title, current_rows))

    if not sections:
        print("No se encontraron secciones con tablas terminológicas.", file=sys.stderr)
        return 1

    # Solo se incluyen las secciones que son glosarios, no las tablas de
    # «términos que no deben confundirse» ni el registro de cambios.
    excluded = ("Términos que no deben confundirse", "Registro de cambios")
    sections = [s for s in sections if not any(x in s[0] for x in excluded)]

    out: list[str] = []
    out.append("# Glosario de la edición en español {#glosario-edicion-espanola}")
    out.append("")
    out.append(
        "> **Recurso adicional de la edición en español.** Este glosario no forma parte "
        "del libro original. Reúne las decisiones terminológicas de la traducción para "
        "que puedas consultar cómo se ha vertido cada concepto y por qué. La fuente de "
        "verdad del proyecto es `GLOSSARY.md`; esta página se genera automáticamente."
    )
    out.append("")
    out.append(
        "Los términos de la **categoría A** no se traducen nunca: son palabras clave, "
        "tipos, funciones, comandos, rutas o APIs. Los de la **categoría B** se conservan "
        "en inglés porque su traducción resultaría artificial o dificultaría el uso del "
        "ecosistema; suelen explicarse la primera vez que aparecen. Los de la **categoría "
        "C** se traducen, con el término inglés entre paréntesis cuando es pedagógicamente "
        "útil. Esta página sigue el orden temático del glosario de trabajo."
    )
    out.append("")
    out.append("## Índice temático")
    out.append("")
    for index, (title, _rows) in enumerate(sections, start=1):
        anchor = f"glosario-{index}-{slugify(title)}"
        out.append(f"- [{title}](#{anchor})")
    out.append("")
    out.append(
        "También puedes usar la búsqueda del sitio (tecla `S` o `/`) para localizar un "
        "término en todo el libro."
    )
    out.append("")

    seen_terms: set[str] = set()
    included_terms = 0
    for index, (title, rows) in enumerate(sections, start=1):
        anchor = f"glosario-{index}-{slugify(title)}"
        out.append(f"## {title} {{#{anchor}}}")
        out.append("")
        out.append("| Inglés | Español | Cat. | Definición y matices |")
        out.append("|---|---|---|---|")
        for cells in rows:
            original, decision, category, definition = cells
            key = original.lower().strip()
            if key in seen_terms:
                continue
            seen_terms.add(key)
            included_terms += 1
            # Evita romper la tabla si una definición contiene una barra.
            definition = definition.replace("|", "\\|")
            original = original.replace("|", "\\|")
            decision = decision.replace("|", "\\|")
            out.append(f"| {original} | {decision} | {category} | {definition} |")
        out.append("")

    out.append("---")
    out.append("")
    out.append(
        "Si detectas una inconsistencia entre esta página y el texto del libro, "
        "consulta el capítulo correspondiente y abre una incidencia en el repositorio "
        "de la edición española. Las decisiones terminológicas se revisan de forma "
        "retrospectiva en todos los capítulos."
    )
    out.append("")

    TARGET.write_text("\n".join(out), encoding="utf-8")
    print(f"Generado {TARGET} con {included_terms} términos únicos en {len(sections)} secciones.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
