"""Regresiones del posprocesado y de la validación de HTML generado."""

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from check_interactive import LayerParser, check_output
from finalize_interactive import END, START, finalize


class OutputTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(
            prefix="trpl-output-", dir="/tmp/opencode" if Path("/tmp/opencode").is_dir() else None,
        )
        self.addCleanup(self.tmp.cleanup)
        self.book = Path(self.tmp.name)
        (self.book / "theme").mkdir()
        self.assets = (
            '<link rel="stylesheet" href="theme/interactive-0123abcd.css">\n'
            '<script src="theme/interactive-0123abcd.js"></script>\n'
        )
        for suffix in ("css", "js"):
            (self.book / f"theme/interactive-0123abcd.{suffix}").write_text("", encoding="utf-8")
        self.fragment = (ROOT / "interactive/ch04-01.html").read_text(encoding="utf-8")
        self.layer = f"{START}\n{self.fragment}\n{END}"
        source = LayerParser()
        source.feed(self.fragment)
        self.expected = {"ch04-01-what-is-ownership.html": [source]}
        self.pilot = self.book / next(iter(self.expected))
        self.pilot.write_text(self.assets + self.layer, encoding="utf-8")
        self.print_page = self.book / "print.html"
        self.print_page.write_text(self.assets + "<p>Texto clásico</p>" + self.layer, encoding="utf-8")

    def errors(self):
        errors = []
        check_output(self.book, self.expected, errors)
        return errors

    def test_finalizer_is_idempotent_and_scopes_assets(self):
        other = self.book / "ch01.html"
        other.write_text(self.assets + "<p>Texto clásico</p>", encoding="utf-8")
        finalize(self.book)
        first = self.pilot.read_text(encoding="utf-8")
        finalize(self.book)
        self.assertEqual(first, self.pilot.read_text(encoding="utf-8"))
        self.assertEqual(other.read_text(encoding="utf-8"), "<p>Texto clásico</p>")
        self.assertEqual(self.print_page.read_text(encoding="utf-8"), "<p>Texto clásico</p>")
        self.assertEqual(self.errors(), [])

    def test_missing_layer_is_rejected(self):
        finalize(self.book)
        self.pilot.write_text(self.assets, encoding="utf-8")
        self.assertTrue(self.errors())

    def test_changed_correct_answer_is_rejected(self):
        finalize(self.book)
        self.pilot.write_text(
            self.pilot.read_text(encoding="utf-8").replace('data-correct="true"', 'data-correct="false"', 1),
            encoding="utf-8",
        )
        self.assertTrue(any("opciones" in error for error in self.errors()))

    def test_wrong_destination_does_not_use_default_book(self):
        finalize(self.book)
        self.pilot.unlink()
        self.assertTrue(any("Falta la página" in error for error in self.errors()))

    def test_classic_drops_assets_and_keeps_base_accessibility(self):
        self.pilot.write_text(self.assets + '<script src="theme/a11y.js"></script>', encoding="utf-8")
        self.print_page.write_text(self.assets + "<p>Texto clásico</p>", encoding="utf-8")
        finalize(self.book)
        self.assertIn("a11y.js", self.pilot.read_text(encoding="utf-8"))
        self.assertEqual(list((self.book / "theme").glob("interactive*")), [])
        errors = []
        check_output(self.book, {}, errors)
        self.assertEqual(errors, [])

    def test_unbalanced_markers_fail(self):
        self.pilot.write_text(START, encoding="utf-8")
        with self.assertRaises(ValueError):
            finalize(self.book)

    def test_playground_inside_layer_is_rejected(self):
        finalize(self.book)
        text = self.pilot.read_text(encoding="utf-8").replace(
            "<pre><code", '<pre class="playground"><code', 1,
        )
        self.pilot.write_text(text, encoding="utf-8")
        self.assertTrue(any("playground" in error for error in self.errors()))


if __name__ == "__main__":
    unittest.main()
