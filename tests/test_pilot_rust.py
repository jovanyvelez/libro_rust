"""Contrasta los fragmentos reales de los cuestionarios con rustc."""

import html
import json
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from check_interactive import LayerParser


class Snippets(LayerParser):
    def __init__(self):
        super().__init__()
        self.capturing = None
        self.code = {}

    def handle_starttag(self, tag, attrs):
        super().handle_starttag(tag, attrs)
        attributes = dict(attrs)
        if tag == "code" and "language-rust" in attributes.get("class", "").split():
            self.capturing = attributes.get("data-verify") or (self.current_quiz and self.current_quiz["id"])
            if self.capturing:
                self.code[self.capturing] = ""

    def handle_data(self, data):
        if self.capturing:
            self.code[self.capturing] += data

    def handle_endtag(self, tag):
        if tag == "code":
            self.capturing = None
        super().handle_endtag(tag)


class RustPilotTests(unittest.TestCase):
    def test_quiz_predictions_match_compiler_and_runtime(self):
        snippets = {}
        for path in (ROOT / "interactive").glob("ch*.html"):
            parser = Snippets()
            parser.feed(path.read_text(encoding="utf-8"))
            snippets.update(parser.code)
        cases = {
            "ch04-01-move": "E0382",
            "ch04-01-copy": "5\n",
            "ch04-02-borrow-conflict": "E0502",
            "ch04-02-dangling": "E0106",
            "ch04-03-utf8-boundary": "panic",
            "ch04-03-slice-borrow": "E0502",
            "ch04-clone": "",
            "ch04-return": "",
            "ch10-03-return-origin": "hola\n",
            "brown-ch04-01-move-tracing": "hello world\n",
        }
        self.assertEqual(set(snippets), set(cases))
        diagnostics = (ROOT / "src" / "acerca-de-esta-edicion.md").read_text(encoding="utf-8")
        messages = {
            code: html.unescape(message).strip()
            for code, message in re.findall(r"<code>error\[(E\d+)\]: (.*?)</code>", diagnostics, re.S)
        }
        diagnostic_snippets = dict(re.findall(r"^```rust,compile_fail,(E\d+),noplayground\n(.*?)^```", diagnostics, re.M | re.S))
        self.assertEqual(set(diagnostic_snippets), {"E0382", "E0499", "E0502", "E0597", "E0308", "E0277", "E0596", "E0106"})
        self.assertEqual(set(messages), set(diagnostic_snippets))
        snippets.update(diagnostic_snippets)
        cases.update({code: code for code in diagnostic_snippets})
        with tempfile.TemporaryDirectory(
            prefix="trpl-rust-", dir="/tmp/opencode" if Path("/tmp/opencode").is_dir() else None,
        ) as directory:
            source = Path(directory) / "pilot.rs"
            binary = Path(directory) / "pilot"
            for quiz_id, expected in cases.items():
                with self.subTest(quiz=quiz_id):
                    program = snippets[quiz_id]
                    if "fn main()" not in program:
                        program = "fn main() {\n" + program + "\n}\n"
                    source.write_text(program, encoding="utf-8")
                    compiled = subprocess.run(
                        ["rustc", "--edition=2024", "--error-format=json", str(source), "-o", str(binary)],
                        capture_output=True, text=True, timeout=30,
                    )
                    if expected.startswith("E"):
                        self.assertNotEqual(compiled.returncode, 0)
                        reports = [json.loads(line) for line in compiled.stderr.splitlines()]
                        matching = [report["message"] for report in reports if (report.get("code") or {}).get("code") == expected]
                        self.assertTrue(matching, compiled.stderr)
                        if quiz_id in messages:
                            self.assertIn(messages[quiz_id], matching)
                    else:
                        self.assertEqual(compiled.returncode, 0, compiled.stderr)
                        result = subprocess.run([str(binary)], capture_output=True, text=True, timeout=10)
                        if expected == "panic":
                            self.assertNotEqual(result.returncode, 0)
                            self.assertIn("char boundary", result.stderr)
                        else:
                            self.assertEqual(result.returncode, 0, result.stderr)
                            self.assertEqual(result.stdout, expected)


if __name__ == "__main__":
    unittest.main()
