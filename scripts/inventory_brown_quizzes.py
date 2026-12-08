#!/usr/bin/env python3
"""Inventaría el banco de cuestionarios de Brown University.

Uso:
    python3 scripts/inventory_brown_quizzes.py --source /ruta/a/rust-book \
        --output data/brown-quiz-inventory.json

El inventario es de solo lectura sobre el repositorio fuente. No copia ni
traduce preguntas.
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


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git(source: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(source), *args],
        check=True,
        text=True,
        capture_output=True,
    ).stdout.strip()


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

    files = []
    totals = Counter()
    type_totals = Counter()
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
        source_chapters = sorted(
            name for name, refs in markers.items() if path.name in refs
        )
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
                "our_source": [
                    name for name in source_chapters if (ROOT / "src" / name).exists()
                ],
                "question_ids": [question.get("id") for question in questions],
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
    licenses = {
        path.name: sha256(path) for path in license_paths if path.is_file()
    }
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
            "supported": ["MultipleChoice de una sola respuesta"],
            "unsupported": [
                "MultipleChoice con varias respuestas",
                "Tracing",
                "ShortAnswer",
            ],
            "source": "interactive.js y el esquema de `interactive/manifest.json`",
        },
        "chapters": dict(sorted(by_chapter.items())),
        "placements": placements,
        "files": files,
        "integration": {
            "status": "parcial",
            "integrated": {
                "brown-ch03-01-mut": {
                    "source": "ch03-01-variables-and-mutability-sec1-variables.toml",
                    "source_id": "dcf53c67-b3c9-4c54-8da0-90749cc669e8",
                    "page": "ch03-01-variables-and-mutability.html",
                    "type": "ShortAnswer",
                },
                "brown-ch04-01-move-tracing": {
                    "source": "ch04-01-ownership-sec2-moves.toml",
                    "source_id": "94425a4e-043e-47f8-9fba-c5b09fb60aa3",
                    "page": "ch04-01-what-is-ownership.html",
                    "type": "Tracing",
                },
                "brown-ch04-02-round-all": {
                    "source": "ch04-05-ownership-recap.toml",
                    "source_id": "1ec0098c-c5dc-46de-a889-b6659c0af757",
                    "page": "ch04-02-references-and-borrowing.html",
                    "type": "MultipleChoice",
                },
            },
            "pending": totals["questions"] - 3,
            "reason": (
                f"Quedan {totals['questions'] - 3} preguntas por traducir y validar; "
                "el primer lote usa los tres tipos y conserva la trazabilidad."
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
        f"{report['totals']['by_type']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
