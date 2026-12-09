#!/usr/bin/env python3
"""Inventaría el banco de cuestionarios de Brown University.

Uso:
    python3 scripts/inventory_brown_quizzes.py --source /ruta/a/rust-book \
        --output data/brown-quiz-inventory.json

El inventario es de solo lectura sobre el repositorio fuente. No copia ni
traduce preguntas. La integración se detecta en `interactive/*.html` por el
atributo `data-source`, de modo que el JSON siempre refleja lo publicado.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import tomllib
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MARKER = re.compile(r"\{\{#quiz\s+([^}]+?)\s*\}\}")
CODE = re.compile(r"```([^\n]*)\n(.*?)```", re.S)
SOURCE = re.compile(
    r'<div class="trpl-quiz" data-quiz-id="([^"]+)"[^>]*'
    r'data-source="brown:cognitive-engineering-lab/rust-book@([0-9a-f]+):'
    r'quizzes/([^:"]+):([0-9a-f-]{36})"',
    re.S,
)

# Archivos de Brown que no comparten nombre con nuestra secuencia pero sí tema.
TOPIC_MAP = {
    "ch04-04-slices.toml": ["ch04-03-slices.md"],
    "ch04-05-ownership-recap.toml": [
        "ch04-02-references-and-borrowing.md",
        "ch04-03-slices.md",
    ],
}

# Archivos que no tienen una sección equivalente en el libro oficial.
EXCLUDED_FILES = {
    "ch04-03-fixing-ownership-errors-sec1-idioms.toml": (
        "Sección añadida por Brown sobre cómo corregir errores de propiedad; "
        "no existe en la secuencia del libro oficial."
    ),
    "ch04-03-fixing-ownership-errors-sec2-safety.toml": (
        "Sección añadida por Brown sobre seguridad y comportamiento indefinido; "
        "no existe en la secuencia del libro oficial."
    ),
    "ch06-04-inventory.toml": "Repaso final añadido por Brown; no existe en el libro oficial.",
    "ch08-04-inventory.toml": "Repaso final añadido por Brown; no existe en el libro oficial.",
    "ch10-04-inventory.toml": "Repaso final añadido por Brown; no existe en el libro oficial.",
    "ch17-04-inventory.toml": "Repaso final añadido por Brown; no existe en el libro oficial.",
    "ch17-05-design-challenge-dispatch.toml": "Desafío de diseño propio de Brown; no existe en el libro oficial.",
    "ch17-05-design-challenge-intermediates.toml": "Desafío de diseño propio de Brown; no existe en el libro oficial.",
    "ch17-05-design-challenge-references.toml": "Desafío de diseño propio de Brown; no existe en el libro oficial.",
    "ch17-05-design-challenge-trait-trees.toml": "Desafío de diseño propio de Brown; no existe en el libro oficial.",
    "example-quiz.toml": "Archivo de demostración del banco; no forma parte del libro.",
}

# Preguntas que ya cubre una actividad propia con mayor precisión.
DUPLICATE_IDS = {
    "5d774a01-8604-4386-8d81-498496ccd96c": (
        "La actividad propia ch04-01-stack-heap cubre el mismo concepto con un "
        "modelo explícito de pila y montículo."
    ),
}

PENDING = (
    "Pendiente de traducción, adaptación contextual y validación en un lote posterior; "
    "no se incorpora en esta consolidación."
)
NO_LAYER = (
    "El capítulo todavía no tiene capa interactiva. Añadirla sería una expansión "
    "funcional nueva, fuera del alcance de esta consolidación."
)
AQUASCOPE = (
    "La pregunta depende de bloques o permisos de Aquascope. El motor local no "
    "reproduce esa interfaz y no se sustituye por una versión pedagógicamente inferior."
)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git(source: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(source), *args],
        check=True,
        text=True,
        capture_output=True,
    ).stdout.strip()


def integrated_sources() -> dict[tuple[str, str], dict[str, str]]:
    """Lee los data-source de la capa interactiva, sin depender del sitio construido."""
    manifest = json.loads((ROOT / "interactive" / "manifest.json").read_text(encoding="utf-8"))
    page_by_file = {}
    for source, files in manifest["chapters"].items():
        page = Path(source).stem + ".html"
        for relative in files:
            page_by_file[relative] = page
    result: dict[tuple[str, str], dict[str, str]] = {}
    for path in sorted((ROOT / "interactive").glob("ch*.html")):
        text = path.read_text(encoding="utf-8")
        for local_id, revision, source_file, source_id in SOURCE.findall(text):
            result[(source_file, source_id)] = {
                "local_id": local_id,
                "revision": revision,
                "page": page_by_file.get(path.name, path.name),
                "type": "",
            }
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=Path("/tmp/opencode/brown-book"))
    parser.add_argument("--output", type=Path, default=ROOT / "data" / "brown-quiz-inventory.json")
    args = parser.parse_args()
    source = args.source
    quizzes = source / "quizzes"
    src = source / "src"
    if not quizzes.is_dir() or not src.is_dir():
        raise SystemExit(f"No parece un clon del libro de Brown: {source}")

    markers: dict[str, list[str]] = {}
    placements = []
    for md in sorted(src.glob("*.md")):
        heading = None
        for number, line in enumerate(md.read_text(encoding="utf-8").splitlines(), start=1):
            if re.match(r"^#{1,6}\s", line):
                heading = line.lstrip("#").strip()
            for raw in MARKER.findall(line):
                name = Path(raw).name
                markers.setdefault(md.name, []).append(name)
                placements.append(
                    {
                        "quiz": name,
                        "source_chapter": md.name,
                        "heading": heading,
                        "line": number,
                    }
                )

    integrated = integrated_sources()
    files = []
    totals = Counter()
    type_totals = Counter()
    integrated_totals = Counter()
    status_totals = Counter()
    integrated_by_chapter: Counter[str] = Counter()
    chapter_totals: Counter[str] = Counter()
    details: list[dict] = []

    for path in sorted(quizzes.glob("*.toml")):
        data = tomllib.loads(path.read_text(encoding="utf-8"))
        questions = data.get("questions", [])
        types = Counter(question.get("type", "?") for question in questions)
        multi = sum(
            question.get("type") == "MultipleChoice"
            and isinstance(question.get("answer", {}).get("answer"), list)
            for question in questions
        )
        aquascope = sum("aquascope" in json.dumps(question) for question in questions)
        perm = sum("@Perm" in json.dumps(question) for question in questions)
        words = 0

        def count_words(value: object) -> None:
            nonlocal words
            if isinstance(value, str):
                words += len(value.split())
            elif isinstance(value, list):
                for item in value:
                    count_words(item)
            elif isinstance(value, dict):
                for item in value.values():
                    count_words(item)

        for question in questions:
            count_words(question.get("prompt"))
            count_words(question.get("answer"))
            count_words(question.get("context"))

        source_chapters = sorted(name for name, refs in markers.items() if path.name in refs)
        our_source = [name for name in source_chapters if (ROOT / "src" / name).exists()]
        for name in TOPIC_MAP.get(path.name, []):
            if name not in our_source:
                our_source.append(name)
        chapter = path.name.split("-sec", 1)[0].split(".toml", 1)[0]
        chapter = chapter.split("-", 1)[0] if chapter.startswith("ch") else chapter
        chapter_totals[chapter] += len(questions)

        question_rows = []
        for question in questions:
            question_id = question.get("id", "")
            question_type = question.get("type", "?")
            is_multi = question_type == "MultipleChoice" and isinstance(
                question.get("answer", {}).get("answer"), list
            )
            is_aquascope = "aquascope" in json.dumps(question)
            is_perm = "@Perm" in json.dumps(question)
            local = integrated.get((path.name, question_id))
            if local:
                disposition = "integrated"
                reason = ""
                integrated_totals[question_type] += 1
                integrated_by_chapter[chapter] += 1
            elif question_id in DUPLICATE_IDS:
                disposition = "duplicate"
                reason = DUPLICATE_IDS[question_id]
            elif is_aquascope or is_perm:
                disposition = "excluded"
                reason = AQUASCOPE
            elif path.name in EXCLUDED_FILES:
                disposition = "excluded"
                reason = EXCLUDED_FILES[path.name]
            elif not our_source:
                disposition = "excluded"
                reason = NO_LAYER
            else:
                disposition = "pending"
                reason = PENDING
            status_totals[disposition] += 1
            row = {
                "id": question_id,
                "file": path.name,
                "type": question_type,
                "multi_select": is_multi,
                "aquascope": is_aquascope,
                "brown_permission_syntax": is_perm,
                "disposition": disposition,
                "reason": reason,
                "our_source": our_source,
                "local_id": local["local_id"] if local else None,
                "page": (local["page"] if local else None),
            }
            question_rows.append(row)
            details.append(row)

        files.append(
            {
                "file": path.name,
                "sha256": sha256(path),
                "questions": len(questions),
                "types": dict(types),
                "multi_select": multi,
                "aquascope": aquascope,
                "brown_permission_syntax": perm,
                "words": words,
                "source_chapters": source_chapters,
                "our_source": our_source,
                "question_ids": [question.get("id") for question in questions],
                "questions_detail": question_rows,
            }
        )
        totals["files"] += 1
        totals["questions"] += len(questions)
        totals["multi_select"] += multi
        totals["aquascope"] += aquascope
        totals["brown_permission_syntax"] += perm
        totals["words"] += words
        type_totals.update(types)

    by_chapter: dict[str, dict[str, int]] = {}
    for item in files:
        chapter = item["file"].split("-sec", 1)[0].split(".toml", 1)[0]
        chapter = chapter.split("-", 1)[0] if chapter.startswith("ch") else chapter
        row = by_chapter.setdefault(chapter, {"files": 0, "questions": 0})
        row["files"] += 1
        row["questions"] += item["questions"]

    license_paths = [source / "LICENSE-MIT", source / "LICENSE-APACHE"]
    licenses = {path.name: sha256(path) for path in license_paths if path.is_file()}
    report = {
        "source": {
            "repository": "https://github.com/cognitive-engineering-lab/rust-book",
            "revision": git(source, "rev-parse", "HEAD"),
            "commit_date": git(source, "show", "-s", "--format=%cI", "HEAD"),
            "quiz_files": len(files),
            "markers": sum(len(v) for v in markers.values()),
        },
        "licenses": licenses,
        "license_note": (
            "El repositorio fuente usa la licencia dual MIT/Apache-2.0 del libro "
            "original. Se debe conservar el aviso y atribuir al Cognitive Engineering Lab."
        ),
        "totals": {
            **dict(totals),
            "by_type": dict(type_totals),
        },
        "current_engine": {
            "supported": [
                "MultipleChoice de una sola respuesta",
                "MultipleChoice de varias respuestas",
                "Tracing con resultado compilable o línea de error",
                "ShortAnswer",
            ],
            "unsupported": ["Bloques interactivos de Aquascope"],
            "source": "interactive.js y el esquema de interactive/manifest.json",
        },
        "chapters": dict(sorted(by_chapter.items())),
        "placements": placements,
        "files": files,
        "questions": details,
        "integration": {
            "status": "parcial",
            "integrated_count": len(integrated),
            "by_type": dict(integrated_totals),
            "by_chapter": {
                chapter: {
                    "integrated": integrated_by_chapter[chapter],
                    "total": chapter_totals[chapter],
                }
                for chapter in sorted(chapter_totals)
            },
            "statuses": dict(status_totals),
            "integrated": {
                local["local_id"]: {
                    "source": source_file,
                    "source_id": source_id,
                    "page": local["page"],
                    "type": next(
                        (
                            row["type"]
                            for row in details
                            if row["local_id"] == local["local_id"]
                        ),
                        "?",
                    ),
                }
                for (source_file, source_id), local in sorted(
                    integrated.items(), key=lambda item: item[1]["local_id"]
                )
            },
            "pending": status_totals["pending"],
            "excluded": status_totals["excluded"],
            "duplicate": status_totals["duplicate"],
            "reason": (
                "Cobertura verificable y parcial: se incorporaron todos los "
                "cuestionarios pertinentes del capítulo 3 y una selección de los "
                "capítulos 4 y 10. El resto queda pendiente o excluido con motivo."
            ),
        },
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"Inventario escrito en {args.output}")
    print(
        f"{report['totals']['files']} archivos, "
        f"{report['totals']['questions']} preguntas, "
        f"{report['totals']['by_type']}, integradas {report['integration']['integrated_count']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
