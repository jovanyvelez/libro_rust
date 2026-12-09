#!/usr/bin/env python3
"""Valida la capa interactiva y mantiene sincronizados manifiesto, HTML y JS.

Uso:
    python3 scripts/check_interactive.py [book]
"""

from __future__ import annotations

import json
import argparse
import re
import sys
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parent.parent
INTERACTIVE = ROOT / "interactive"
MANIFEST = json.loads((INTERACTIVE / "manifest.json").read_text(encoding="utf-8"))
INVENTORY = json.loads((ROOT / "data" / "brown-quiz-inventory.json").read_text(encoding="utf-8"))
BROWN_REVISION = INVENTORY["source"]["revision"]
BROWN_QUESTIONS = {
    (item["file"], question_id)
    for item in INVENTORY["files"]
    for question_id in item["question_ids"]
}
BROWN_SOURCE = re.compile(
    r"brown:cognitive-engineering-lab/rust-book@([0-9a-f]+):quizzes/([^:]+):([0-9a-f-]{36})"
)
FORBIDDEN_CODE = {
    "\u201c": "comilla tipográfica de apertura",
    "\u201d": "comilla tipográfica de cierre",
    "\u2018": "apóstrofo tipográfico de apertura",
    "\u2019": "apóstrofo tipográfico de cierre",
    "\u2010": "guion Unicode",
    "\u2011": "guion duro",
    "\u2013": "guion medio",
    "\u2014": "guion largo",
    "\u2212": "signo menos Unicode",
    "\u00a0": "espacio duro",
    "\u202f": "espacio fino duro",
    "\u200b": "espacio de ancho cero",
    "\u200c": "no-joiner de ancho cero",
    "\u200d": "joiner de ancho cero",
    "\u200e": "marca de izquierda a derecha",
    "\u200f": "marca de derecha a izquierda",
    "\u2060": "word joiner",
    "\u180e": "separador vocálico mongol",
    "\u2028": "separador de línea",
    "\u2029": "separador de párrafo",
    "\ufeff": "marca de orden de bytes",
}
JS = (ROOT / "theme" / "interactive.js").read_text(encoding="utf-8")


class LayerParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.tags: list[tuple[str, dict[str, str]]] = []
        self.quizzes: list[dict] = []
        self.viz: list[dict] = []
        self.sections: list[dict] = []
        self.links: list[str] = []
        self.headings: list[str] = []
        self.current_quiz: dict | None = None
        self.current_viz: dict | None = None
        self.current_code: list[str] | None = None
        self.quiz_depth = 0
        self.viz_depth = 0

    def handle_starttag(self, tag: str, attrs_raw: list[tuple[str, str | None]]) -> None:
        attrs = {key: value or "" for key, value in attrs_raw}
        self.tags.append((tag, attrs))
        if tag in {"h1", "h2", "h3", "h4", "h5", "h6"}:
            self.headings.append(tag)
        if tag == "a" and "href" in attrs:
            self.links.append(attrs["href"])
        classes = set(attrs.get("class", "").split())
        if tag == "section" and "trpl-layer" in classes:
            self.sections.append(attrs)
        if tag == "div" and "trpl-quiz" in classes:
            self.current_quiz = {
                "id": attrs.get("data-quiz-id", ""),
                "type": attrs.get("data-quiz-type", "multiple"),
                "inputs": [],
                "legends": 0,
                "prompt": False,
                "explanation": attrs.get("data-explanation", ""),
                "answer": attrs.get("data-answer", ""),
                "expected_compile": attrs.get("data-expected-compile", ""),
                "expected_stdout": attrs.get("data-expected-stdout", ""),
                "expected_line": attrs.get("data-expected-line", ""),
                "source": attrs.get("data-source", ""),
                "code": [],
            }
            self.quizzes.append(self.current_quiz)
            self.quiz_depth = 1
        elif tag == "div" and self.current_quiz is not None:
            self.quiz_depth += 1
        if self.current_quiz is not None and tag == "input":
            self.current_quiz["inputs"].append(attrs)
        if self.current_quiz is not None and tag == "legend":
            self.current_quiz["legends"] += 1
        if self.current_quiz is not None and "trpl-quiz-prompt" in classes:
            self.current_quiz["prompt"] = True
        if tag == "code" and self.current_quiz is not None:
            self.current_code = []

        if tag == "div" and "trpl-viz" in classes:
            self.current_viz = {"id": attrs.get("data-viz-id", ""), "steps": 0, "prev": False, "next": False}
            self.viz.append(self.current_viz)
            self.viz_depth = 1
        elif tag == "div" and self.current_viz is not None:
            self.viz_depth += 1
        if self.current_viz is not None and "trpl-viz-step" in classes:
            self.current_viz["steps"] += 1
        if self.current_viz is not None and attrs.get("data-viz-prev") is not None:
            self.current_viz["prev"] = True
        if self.current_viz is not None and attrs.get("data-viz-next") is not None:
            self.current_viz["next"] = True

    def handle_data(self, data: str) -> None:
        if self.current_code is not None:
            self.current_code.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag == "code" and self.current_code is not None and self.current_quiz is not None:
            self.current_quiz["code"].append("".join(self.current_code))
            self.current_code = None
        if tag == "div" and self.current_quiz is not None:
            self.quiz_depth -= 1
            if self.quiz_depth <= 0:
                self.current_quiz = None
        if tag == "div" and self.current_viz is not None:
            self.viz_depth -= 1
            if self.viz_depth <= 0:
                self.current_viz = None


def js_pilot() -> dict:
    match = re.search(r"const PILOT = \{(.*?)\n  \};", JS, re.S)
    if not match:
        raise ValueError("No se encontró el objeto PILOT en theme/interactive.js")
    block = match.group(1)
    chapters = re.findall(r"\{ id: '([^']+)', path: '([^']+)', title: '([^']+)' \}", block)
    quizzes_block = re.search(r"quizzes: \[(.*?)\]", block, re.S)
    quizzes = re.findall(r"'([^']+)'", quizzes_block.group(1)) if quizzes_block else []
    return {"chapters": chapters, "quizzes": quizzes}


def built_ids(book: Path) -> dict[str, set[str]]:
    class Parser(HTMLParser):
        def __init__(self) -> None:
            super().__init__()
            self.ids: set[str] = set()
        def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
            for key, value in attrs:
                if key == "id" and value:
                    self.ids.add(value)
    result = {}
    for html in book.glob("*.html"):
        parser = Parser()
        parser.feed(html.read_text(encoding="utf-8", errors="replace"))
        result[html.name] = parser.ids
    return result


def main() -> int:
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--classic", action="store_true")
    args.add_argument("book", nargs="?", type=Path, default=ROOT / "book")
    options = args.parse_args()
    book = options.book
    errors: list[str] = []
    if not book.is_dir():
        print(f"ERROR: no existe la salida HTML {book}")
        return 1
    built_ids_cache = built_ids(book)
    if options.classic:
        check_output(book, {}, errors)
        if errors:
            print("\n".join(f"ERROR: {error}" for error in errors))
            return 1
        print("OK: variante clásica sin capa interactiva ni recursos de la capa.")
        return 0
    all_quizzes: list[str] = []
    correct_positions: list[int] = []
    expected: dict[str, list[LayerParser]] = {}
    notices: dict[str, list[LayerParser]] = {}
    all_viz: list[str] = []
    chapters_seen: set[str] = set()
    brown_sources: dict[tuple[str, str], str] = {}

    chapter_to_page = {}
    for source, files in MANIFEST["chapters"].items():
        page = Path(source).stem + ".html"
        chapter_to_page[source] = page
        for relative in files:
            path = INTERACTIVE / relative
            if not path.exists():
                errors.append(f"Falta {path}")
                continue
            parser = LayerParser()
            parser.feed(path.read_text(encoding="utf-8"))
            expected.setdefault(page, []).append(parser)
            if not parser.sections:
                errors.append(f"{relative}: no contiene una sección .trpl-layer")
            if parser.headings:
                errors.append(f"{relative}: usa encabezados HTML {parser.headings}; no debe alterar las anclas originales")
            for tag, attrs in parser.tags:
                classes = attrs.get("class", "").split()
                if tag == "code" and "language-rust" in classes and "noplayground" not in classes:
                    errors.append(f"{relative}: bloque Rust sin noplayground; mdBook añadiría ejecución externa")
            for section in parser.sections:
                chapter_id = section.get("data-chapter-id", "")
                chapters_seen.add(chapter_id)
                if not section.get("aria-labelledby"):
                    errors.append(f"{relative}: la capa no tiene aria-labelledby")
                if not any("data-complete-chapter" in attrs and attrs["data-complete-chapter"] == chapter_id for _, attrs in parser.tags):
                    errors.append(f"{relative}: falta el control de completar {chapter_id}")
                if not any(attrs.get("id") == section.get("aria-labelledby") for _, attrs in parser.tags):
                    errors.append(f"{relative}: aria-labelledby no tiene destino")
            for quiz in parser.quizzes:
                quiz_id = quiz["id"]
                all_quizzes.append(quiz_id)
                if not quiz_id:
                    errors.append(f"{relative}: cuestionario sin data-quiz-id")
                    continue
                if not quiz["prompt"]:
                    errors.append(f"{quiz_id}: falta el prompt")
                if not quiz["explanation"] or len(quiz["explanation"]) < 30:
                    errors.append(f"{quiz_id}: explicación ausente o demasiado breve")
                if quiz["legends"] != 1:
                    errors.append(f"{quiz_id}: debe tener exactamente un legend")
                for code in quiz["code"]:
                    if "\r" in code:
                        errors.append(f"{quiz_id}: retorno de carro en un fragmento de código")
                    for character, label in FORBIDDEN_CODE.items():
                        if character in code:
                            errors.append(f"{quiz_id}: {label} en un fragmento de código")
                if quiz["type"] == "short":
                    text_inputs = [i for i in quiz["inputs"] if i.get("type") == "text"]
                    if len(text_inputs) != 1:
                        errors.append(f"{quiz_id}: ShortAnswer debe tener exactamente un campo de texto")
                    if not quiz["answer"]:
                        errors.append(f"{quiz_id}: ShortAnswer no tiene data-answer")
                elif quiz["type"] == "tracing":
                    if quiz["expected_compile"] not in {"true", "false"}:
                        errors.append(f"{quiz_id}: Tracing no declara data-expected-compile")
                    if quiz["expected_compile"] == "true" and not quiz["expected_stdout"]:
                        errors.append(f"{quiz_id}: Tracing compilable no declara data-expected-stdout")
                    if quiz["expected_compile"] == "false" and not quiz["expected_line"]:
                        errors.append(f"{quiz_id}: Tracing no compilable no declara data-expected-line")
                else:
                    kinds = {option.get("type") for option in quiz["inputs"]}
                    correct = [i for i in quiz["inputs"] if i.get("data-correct") == "true"]
                    if "checkbox" in kinds:
                        if kinds != {"checkbox"}:
                            errors.append(f"{quiz_id}: mezcla radios y casillas en una selección múltiple")
                        if len(correct) < 2:
                            errors.append(f"{quiz_id}: una selección múltiple necesita al menos dos respuestas correctas")
                        if len(correct) == len(quiz["inputs"]):
                            errors.append(f"{quiz_id}: una selección múltiple necesita al menos un distractor")
                    else:
                        if kinds != {"radio"}:
                            errors.append(f"{quiz_id}: las opciones deben ser radios o casillas, no {sorted(str(k) for k in kinds)}")
                        if len(correct) != 1:
                            errors.append(f"{quiz_id}: debe haber exactamente una respuesta correcta; hay {len(correct)}")
                        else:
                            correct_positions.append(quiz["inputs"].index(correct[0]))
                    if len(quiz["inputs"]) < 2:
                        errors.append(f"{quiz_id}: debe tener al menos dos opciones")
                    for index, option in enumerate(quiz["inputs"], start=1):
                        if not option.get("data-feedback", "").strip():
                            errors.append(f"{quiz_id}: la opción {index} no tiene data-feedback")
                if quiz["source"]:
                    match = BROWN_SOURCE.fullmatch(quiz["source"])
                    if not match:
                        errors.append(f"{quiz_id}: data-source de Brown con formato inválido")
                    else:
                        revision, source_file, source_id = match.groups()
                        if not BROWN_REVISION.startswith(revision):
                            errors.append(f"{quiz_id}: revisión de Brown distinta de la inventariada")
                        if (source_file, source_id) not in BROWN_QUESTIONS:
                            errors.append(f"{quiz_id}: la pregunta de Brown no existe en el inventario")
                        if (source_file, source_id) in brown_sources:
                            errors.append(
                                f"{quiz_id}: pregunta de Brown duplicada; ya está en {brown_sources[(source_file, source_id)]}"
                            )
                        brown_sources[(source_file, source_id)] = quiz_id
                elif quiz_id.startswith("brown-"):
                    errors.append(f"{quiz_id}: falta data-source de Brown")
            for viz in parser.viz:
                all_viz.append(viz["id"])
                if not viz["id"]:
                    errors.append(f"{relative}: visualización sin data-viz-id")
                if viz["steps"] < 2:
                    errors.append(f"{viz['id']}: debe tener al menos dos pasos")
                if not viz["prev"] or not viz["next"]:
                    errors.append(f"{viz['id']}: faltan controles anterior/siguiente")
            fallbacks = sum("trpl-viz-fallback" in attrs.get("class", "").split() for _, attrs in parser.tags)
            if fallbacks < len(parser.viz):
                errors.append(f"{relative}: falta la descripción textual de una visualización")
            for href in parser.links:
                parts = urlsplit(href)
                if not parts.fragment:
                    continue
                target = parts.path or chapter_to_page[source]
                if target.endswith(".md"):
                    target = target[:-3] + ".html"
                if "/" in target:
                    continue
                if book.exists() and target in built_ids_cache:
                    if unquote(parts.fragment) not in built_ids_cache[target]:
                        errors.append(f"{relative}: ancla inexistente {href}")
                else:
                    errors.append(f"{relative}: no se pudo comprobar el enlace {href}")

    for source, files in MANIFEST.get("notices", {}).items():
        page = Path(source).stem + ".html"
        chapter_to_page[source] = page
        for relative in files:
            path = INTERACTIVE / relative
            if not path.exists():
                errors.append(f"Falta {path}")
                continue
            parser = LayerParser()
            parser.feed(path.read_text(encoding="utf-8"))
            notices.setdefault(page, []).append(parser)
            if parser.headings:
                errors.append(f"{relative}: un aviso no puede introducir encabezados HTML")
            if not any("trpl-notice" in attrs.get("class", "").split() for _, attrs in parser.tags):
                errors.append(f"{relative}: no contiene un elemento .trpl-notice")
            for tag, attrs in parser.tags:
                classes = attrs.get("class", "").split()
                if tag == "code" and "language-rust" in classes and "noplayground" not in classes:
                    errors.append(f"{relative}: bloque Rust sin noplayground; mdBook añadiría ejecución externa")
            for href in parser.links:
                parts = urlsplit(href)
                target = parts.path or page
                if target.endswith(".md"):
                    target = target[:-3] + ".html"
                if not (book / target).is_file():
                    errors.append(f"{relative}: enlace inexistente {href}")
                elif parts.fragment and unquote(parts.fragment) not in built_ids_cache.get(target, set()):
                    errors.append(f"{relative}: ancla inexistente {href}")

    pilot = MANIFEST["pilot"]
    manifest_quizzes = pilot["quizzes"]
    if Counter(all_quizzes) != Counter(manifest_quizzes):
        errors.append(f"Los cuestionarios del HTML no coinciden con el manifiesto: HTML={all_quizzes}, manifiesto={manifest_quizzes}")
    if len(set(all_quizzes)) != len(all_quizzes):
        errors.append("Hay identificadores de cuestionario duplicados")

    pilot_js = js_pilot()
    js_quizzes = pilot_js["quizzes"]
    if Counter(js_quizzes) != Counter(manifest_quizzes):
        errors.append(f"Los cuestionarios de interactive.js no coinciden: JS={js_quizzes}, manifiesto={manifest_quizzes}")
    js_chapters = [chapter[0] for chapter in pilot_js["chapters"]]
    manifest_chapters = [chapter["id"] for chapter in pilot["chapters"]]
    if js_chapters != manifest_chapters:
        errors.append(f"Los capítulos de interactive.js no coinciden: JS={js_chapters}, manifiesto={manifest_chapters}")
    if chapters_seen != set(manifest_chapters):
        errors.append(f"Los capítulos de las capas no coinciden: {sorted(chapters_seen)}")

    if all_viz and len(set(all_viz)) != len(all_viz):
        errors.append("Hay identificadores de visualización duplicados")
    if len(correct_positions) > 1 and len(set(correct_positions)) == 1:
        errors.append("Todas las respuestas correctas ocupan la misma posición")
    check_output(book, expected, errors, notices)

    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        print(f"\n{len(errors)} problema(s) en la capa interactiva.")
        return 1
    print(
        f"OK: {len(all_quizzes)} cuestionarios y {len(all_viz)} visualizaciones en "
        f"{len(chapters_seen)} capítulos del piloto; "
        f"{sum(len(v) for v in notices.values())} avisos en {len(notices)} páginas."
    )
    return 0


def check_output(
    book: Path,
    expected: dict[str, list[LayerParser]],
    errors: list[str],
    notices: dict[str, list[LayerParser]] | None = None,
) -> None:
    """Comprueba la salida real, no solo los fragmentos fuente."""
    compare_notices = notices is not None
    notices = notices or {}
    pages = {path.name: path for path in book.glob("*.html")}
    if "print.html" not in pages:
        errors.append("Falta print.html")
    for name in expected.keys() - pages.keys():
        errors.append(f"Falta la página del piloto {name}")
    for name in notices.keys() - pages.keys():
        errors.append(f"Falta la página del aviso {name}")
    layer_pattern = re.compile(
        r"<!-- trpl-interactive:start -->(.*?)<!-- trpl-interactive:end -->", re.S
    )
    for name, path in pages.items():
        text = path.read_text(encoding="utf-8")
        parser = LayerParser()
        parser.feed(text)
        sources = expected.get(name, [])
        notice_sources = notices.get(name, [])
        expected_notices = sum(
            len([tag for tag, attrs in source.tags if "trpl-notice" in attrs.get("class", "").split()])
            for source in notice_sources
        )
        generated_notices = len(re.findall(r'class="[^"]*\btrpl-notice\b', text))
        if compare_notices and generated_notices != expected_notices:
            errors.append(
                f"{name}: avisos generados {generated_notices}; esperados {expected_notices}"
            )
        for block in layer_pattern.findall(text):
            if re.search(r"<pre[^>]*\bplayground\b", block):
                errors.append(f"{name}: un bloque Rust de la capa se renderiza como playground")
        for attr, key in (("sections", "data-chapter-id"), ("quizzes", "id"), ("viz", "id")):
            actual = Counter(item[key] for item in getattr(parser, attr))
            wanted = Counter(item[key] for source in sources for item in getattr(source, attr))
            if actual != wanted:
                errors.append(f"{name}: {attr} generados no coinciden con el contenido esperado")
        for source in sources:
            for quiz in source.quizzes:
                generated = next((item for item in parser.quizzes if item["id"] == quiz["id"]), None)
                if generated != quiz:
                    errors.append(f"{name}: opciones o estructura alteradas en {quiz['id']}")
            for viz in source.viz:
                if viz not in parser.viz:
                    errors.append(f"{name}: visualización incompleta {viz['id']}")
            for tag, attrs in source.tags:
                if "data-complete-chapter" in attrs and (tag, attrs) not in parser.tags:
                    errors.append(f"{name}: falta el botón de completar")
        assets = [
            attrs.get("href", "") if tag == "link" else attrs.get("src", "")
            for tag, attrs in parser.tags if tag in {"link", "script"}
        ]
        interactive_assets = [asset for asset in assets if re.search(r"(?:^|/)interactive(?:-[a-f0-9]+)?\.(css|js)$", asset)]
        is_cover = 'class="trpl-cover"' in text
        if is_cover:
            if len(interactive_assets) != 1 or not interactive_assets[0].endswith(".css"):
                errors.append(f"{name}: la portada debe cargar solo el CSS interactivo")
            for asset in interactive_assets:
                if not (book / asset).is_file():
                    errors.append(f"{name}: recurso inexistente {asset}")
        elif bool(sources):
            if len(interactive_assets) != 2:
                errors.append(f"{name}: se esperan CSS y JS interactivos")
            for asset in interactive_assets:
                if not (book / asset).is_file():
                    errors.append(f"{name}: recurso inexistente {asset}")
        elif interactive_assets:
            errors.append(f"{name}: carga recursos interactivos fuera del piloto")
    if not expected and not notices and any((book / "theme").glob("interactive*")):
        errors.append("La variante clásica conserva archivos de recursos interactivos")


if __name__ == "__main__":
    raise SystemExit(main())
