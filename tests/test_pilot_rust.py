"""Contrasta los fragmentos reales de los cuestionarios con rustc."""

import html
import json
import re
import subprocess
import sys
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from check_interactive import LayerParser  # noqa: E402


class VerifyParser(HTMLParser):
    """Recoge los fragmentos de solución marcados con data-verify."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.active = None
        self.buffer = []
        self.code = {}

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag == "code" and attributes.get("data-verify"):
            self.active = attributes["data-verify"]
            self.buffer = []

    def handle_data(self, data):
        if self.active is not None:
            self.buffer.append(data)

    def handle_endtag(self, tag):
        if tag == "code" and self.active is not None:
            self.code[self.active] = "".join(self.buffer)
            self.active = None


class RustPilotTests(unittest.TestCase):
    def compile(self, source, directory):
        source_path = Path(directory) / "pilot.rs"
        binary = Path(directory) / "pilot"
        source_path.write_text(source, encoding="utf-8")
        return subprocess.run(
            ["rustc", "--edition=2024", "--error-format=json", str(source_path), "-o", str(binary)],
            capture_output=True,
            text=True,
            timeout=30,
        )

    def test_quiz_predictions_match_compiler_and_runtime(self):
        quizzes = []
        verify = {}
        for path in sorted((ROOT / "interactive").glob("*.html")):
            text = path.read_text(encoding="utf-8")
            parser = LayerParser()
            parser.feed(text)
            quizzes.extend(parser.quizzes)
            verifier = VerifyParser()
            verifier.feed(text)
            verify.update(verifier.code)

        manifest = json.loads((ROOT / "interactive" / "manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(len(quizzes), len(manifest["pilot"]["quizzes"]))
        self.assertEqual(len({quiz["id"] for quiz in quizzes}), len(quizzes))

        diagnostics = (ROOT / "src" / "acerca-de-esta-edicion.md").read_text(encoding="utf-8")
        messages = {
            code: html.unescape(message).strip()
            for code, message in re.findall(r"<code>error\[(E\d+)\]: (.*?)</code>", diagnostics, re.S)
        }
        diagnostic_snippets = dict(
            re.findall(r"^```rust,compile_fail,(E\d+),noplayground\n(.*?)^```", diagnostics, re.M | re.S)
        )
        self.assertEqual(
            set(diagnostic_snippets),
            {"E0382", "E0499", "E0502", "E0597", "E0308", "E0277", "E0596", "E0106"},
        )
        self.assertEqual(set(messages), set(diagnostic_snippets))

        # Cuestionarios de opción múltiple cuyo código se puede ejecutar o
        # cuyo error de compilación es parte de la respuesta.
        expected_by_quiz = {
            "ch04-01-move": "E0382",
            "ch04-01-copy": "5\n",
            "ch04-02-borrow-conflict": "E0502",
            "ch04-02-dangling": "E0106",
            "ch04-03-utf8-boundary": "panic",
            "ch04-03-slice-borrow": "E0502",
            "brown-ch03-05-loop-label": "",
            "brown-ch04-03-str-size": "",
        }
        expected_verify = {"ch04-clone": "", "ch04-return": ""}
        self.assertEqual(set(verify), set(expected_verify))

        quiz_by_id = {quiz["id"]: quiz for quiz in quizzes}
        self.assertEqual(set(expected_by_quiz) - set(quiz_by_id), set())

        with tempfile.TemporaryDirectory(
            prefix="trpl-rust-", dir="/tmp/opencode" if Path("/tmp/opencode").is_dir() else None,
        ) as directory:
            for quiz in quizzes:
                if quiz["type"] != "tracing":
                    continue
                with self.subTest(quiz=quiz["id"], kind="tracing"):
                    blocks = quiz["code"]
                    self.assertTrue(blocks, f"{quiz['id']}: no tiene código")
                    program = next(
                        (block for block in blocks if "fn main" in block),
                        max(blocks, key=len),
                    )
                    if "fn main" not in program:
                        program = "fn main() {\n" + program + "\n}\n"
                    compiled = self.compile(program, directory)
                    expected_compile = quiz["expected_compile"] == "true"
                    if expected_compile:
                        self.assertEqual(compiled.returncode, 0, compiled.stderr)
                        output = subprocess.run(
                            [str(Path(directory) / "pilot")],
                            capture_output=True,
                            text=True,
                            timeout=10,
                        )
                        self.assertEqual(output.returncode, 0, output.stderr)
                        self.assertEqual(output.stdout.strip(), quiz["expected_stdout"].strip())
                    else:
                        self.assertNotEqual(compiled.returncode, 0)
                        reports = [json.loads(line) for line in compiled.stderr.splitlines() if line.startswith("{")]
                        errors = [report for report in reports if report.get("level") == "error"]
                        self.assertTrue(errors, compiled.stderr)
                        primary = next(span for span in errors[0]["spans"] if span.get("is_primary"))
                        self.assertEqual(primary["line_start"], int(quiz["expected_line"]))

            for quiz_id, expected in expected_by_quiz.items():
                with self.subTest(quiz=quiz_id, kind="multiple"):
                    quiz = quiz_by_id[quiz_id]
                    self.assertTrue(quiz["code"], f"{quiz_id}: no tiene código")
                    program = max(quiz["code"], key=len)
                    if "fn main" not in program:
                        program = "fn main() {\n" + program + "\n}\n"
                    compiled = self.compile(program, directory)
                    if expected.startswith("E"):
                        self.assertNotEqual(compiled.returncode, 0)
                        reports = [json.loads(line) for line in compiled.stderr.splitlines() if line.startswith("{")]
                        matching = [
                            report["message"]
                            for report in reports
                            if (report.get("code") or {}).get("code") == expected
                        ]
                        self.assertTrue(matching, compiled.stderr)
                    else:
                        self.assertEqual(compiled.returncode, 0, compiled.stderr)
                        output = subprocess.run(
                            [str(Path(directory) / "pilot")],
                            capture_output=True,
                            text=True,
                            timeout=10,
                        )
                        if expected == "panic":
                            self.assertNotEqual(output.returncode, 0)
                            self.assertIn("char boundary", output.stderr)
                        else:
                            self.assertEqual(output.returncode, 0, output.stderr)
                            self.assertEqual(output.stdout, expected)

            for name, program in verify.items():
                with self.subTest(verify=name):
                    if "fn main" not in program:
                        program = "fn main() {\n" + program + "\n}\n"
                    compiled = self.compile(program, directory)
                    self.assertEqual(compiled.returncode, 0, compiled.stderr)
                    output = subprocess.run(
                        [str(Path(directory) / "pilot")],
                        capture_output=True,
                        text=True,
                        timeout=10,
                    )
                    self.assertEqual(output.returncode, 0, output.stderr)
                    self.assertEqual(output.stdout, expected_verify[name])

            for code, expected in diagnostic_snippets.items():
                with self.subTest(diagnostic=code):
                    program = expected
                    if "fn main()" not in program:
                        program = "fn main() {\n" + program + "\n}\n"
                    compiled = self.compile(program, directory)
                    self.assertNotEqual(compiled.returncode, 0)
                    reports = [json.loads(line) for line in compiled.stderr.splitlines() if line.startswith("{")]
                    matching = [
                        report["message"]
                        for report in reports
                        if (report.get("code") or {}).get("code") == code
                    ]
                    self.assertTrue(matching, compiled.stderr)
                    self.assertIn(messages[code], matching)

    def test_anatomy_diagnostics_match_rustc(self):
        """Los diagnósticos de la guía son reales, no recreaciones inventadas."""
        diagnostics = (ROOT / "src" / "acerca-de-esta-edicion.md").read_text(encoding="utf-8")
        blocks = re.findall(r"^```console\n(.*?)^```", diagnostics, re.M | re.S)
        by_code = {}
        warning_block = None
        for block in blocks:
            match = re.match(r"error\[(E\d+)\]", block)
            if match:
                by_code[match.group(1)] = block
            elif block.startswith("warning:") and warning_block is None:
                warning_block = block
        self.assertEqual(set(by_code), {"E0308", "E0384"})
        self.assertIsNotNone(warning_block)

        programs = {
            "E0308": (
                "fn main() {\n"
                "    let edad: u8 = 30;\n"
                "    saludar(edad);\n"
                "}\n\n"
                "fn saludar(nombre: &str) {\n"
                '    println!("Hola, {nombre}");\n'
                "}\n"
            ),
            "E0384": (
                "fn main() {\n"
                "    let x = 1;\n"
                "    x = 2;\n"
                '    println!("{x}");\n'
                "}\n"
            ),
            "warning": (
                "fn main() {\n"
                "    let total = 1;\n"
                '    println!("Listo");\n'
                "}\n"
            ),
        }
        displays = {
            "E0308": by_code["E0308"],
            "E0384": by_code["E0384"],
            "warning": warning_block,
        }
        with tempfile.TemporaryDirectory(
            prefix="trpl-anatomy-", dir="/tmp/opencode" if Path("/tmp/opencode").is_dir() else None,
        ) as directory:
            for key, program in programs.items():
                with self.subTest(diagnostic=key):
                    source = Path(directory) / f"{key}.rs"
                    source.write_text(program, encoding="utf-8")
                    compiled = subprocess.run(
                        ["rustc", "--edition=2024", "--color=never", str(source), "-o", str(Path(directory) / key)],
                        capture_output=True,
                        text=True,
                        timeout=30,
                    )
                    actual = compiled.stderr.replace(str(source), "src/main.rs")
                    displayed = displays[key].strip()
                    self.assertIn(displayed, actual.strip())


if __name__ == "__main__":
    unittest.main()
