"""Contrasta los fragmentos reales de los cuestionarios con rustc."""

import json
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
        self.capturing = False
        self.code = {}

    def handle_starttag(self, tag, attrs):
        super().handle_starttag(tag, attrs)
        classes = dict(attrs).get("class", "").split()
        if tag == "code" and self.current_quiz and "language-rust" in classes:
            self.capturing = True
            self.code[self.current_quiz["id"]] = ""

    def handle_data(self, data):
        if self.capturing:
            self.code[self.current_quiz["id"]] += data

    def handle_endtag(self, tag):
        if tag == "code":
            self.capturing = False
        super().handle_endtag(tag)


class RustPilotTests(unittest.TestCase):
    def test_quiz_predictions_match_compiler_and_runtime(self):
        snippets = {}
        for path in (ROOT / "interactive").glob("ch04-*.html"):
            parser = Snippets()
            parser.feed(path.read_text(encoding="utf-8"))
            snippets.update(parser.code)
        cases = {
            "ch04-01-move": "E0382",
            "ch04-01-copy": "5\n",
            "ch04-02-borrow-conflict": "E0502",
            "ch04-02-dangling": "E0106",
            "ch04-03-utf8-boundary": "panic",
        }
        self.assertEqual(set(snippets), set(cases))
        with tempfile.TemporaryDirectory(
            prefix="trpl-rust-", dir="/tmp/opencode" if Path("/tmp/opencode").is_dir() else None,
        ) as directory:
            source = Path(directory) / "pilot.rs"
            binary = Path(directory) / "pilot"
            for quiz_id, expected in cases.items():
                with self.subTest(quiz=quiz_id):
                    source.write_text("fn main() {\n" + snippets[quiz_id] + "\n}\n", encoding="utf-8")
                    compiled = subprocess.run(
                        ["rustc", "--edition=2024", "--error-format=json", str(source), "-o", str(binary)],
                        capture_output=True, text=True, timeout=30,
                    )
                    if expected.startswith("E"):
                        self.assertNotEqual(compiled.returncode, 0)
                        codes = [
                            (json.loads(line).get("code") or {}).get("code")
                            for line in compiled.stderr.splitlines()
                        ]
                        self.assertIn(expected, codes)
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
