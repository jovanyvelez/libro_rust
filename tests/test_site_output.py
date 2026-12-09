"""Comprobaciones del sitio final: portada, selector, metadatos y código."""

import re
import sys
import unittest
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from check_interactive import FORBIDDEN_CODE, LayerParser  # noqa: E402

BOOK = ROOT / "book"


class IdParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key == "id" and value:
                self.ids.add(value)


def read(name: str) -> str:
    return (BOOK / name).read_text(encoding="utf-8")


@unittest.skipUnless((BOOK / "index.html").is_file(), "requiere ./scripts/build.sh")
class SiteOutputTests(unittest.TestCase):
    def test_cover_links_and_landing_button(self):
        text = read("index.html")
        self.assertIn('class="trpl-cover"', text)
        classic = re.search(r'class="trpl-button trpl-button-secondary" href="([^"]+)"', text)
        interactive = re.search(r'class="trpl-button trpl-button-primary" href="([^"]+)"', text)
        self.assertEqual(classic.group(1), "clasico/")
        self.assertEqual(interactive.group(1), "ch01-00-getting-started.html")
        self.assertIn("ch03-01-variables-and-mutability.html?modo=interactivo", text)
        self.assertTrue((BOOK / "clasico" / "index.html").is_file())
        self.assertTrue((BOOK / "ch01-00-getting-started.html").is_file())
        self.assertTrue((BOOK / "ch03-01-variables-and-mutability.html").is_file())

        parser = IdParser()
        parser.feed(read("acerca-de-esta-edicion.html"))
        self.assertIn("licencia-y-atribucion", parser.ids)

    def test_title_page_translation_link_is_resolved(self):
        source = (ROOT / "src" / "title-page.md").read_text(encoding="utf-8")
        self.assertIn("[traducciones]: appendix-06-translation.html", source)
        page = read("title-page.html")
        self.assertRegex(page, r'<a href="appendix-06-translation\.html">traducciones</a>')

    def test_edition_switcher_is_static_and_marks_the_current_edition(self):
        interactive = read("ch04-01-what-is-ownership.html")
        classic = read("clasico/ch04-01-what-is-ownership.html")
        self.assertIn('class="trpl-edition-switcher"', interactive)
        self.assertIn('class="trpl-edition-switcher"', classic)
        self.assertIn('href="clasico/ch04-01-what-is-ownership.html"', interactive)
        self.assertIn('href="../ch04-01-what-is-ownership.html"', classic)
        self.assertIn('data-edition-link="interactive" title="Edición actual: interactiva" aria-current="page"', interactive)
        self.assertIn('data-edition-link="classic" title="Edición actual: clásica" aria-current="page"', classic)
        self.assertIn('data-trpl-edition="interactive"', interactive)
        self.assertIn('data-trpl-edition="classic"', classic)

    def test_compilation_resource_and_chapter_one_notices(self):
        interactive = read("ch01-02-hello-world.html")
        classic = read("clasico/ch01-02-hello-world.html")
        self.assertIn("trpl-notice", interactive)
        self.assertIn('href="como-funciona-la-compilacion.html"', interactive)
        self.assertIn("trpl-notice", classic)
        self.assertIn('href="como-funciona-la-compilacion.html"', classic)
        self.assertTrue((BOOK / "como-funciona-la-compilacion.html").is_file())
        self.assertTrue((BOOK / "clasico" / "como-funciona-la-compilacion.html").is_file())
        resource = read("como-funciona-la-compilacion.html")
        for command in (
            "cargo check", "cargo build", "cargo run", "cargo build --release",
            "cargo test", "rustc --explain E0308", "rustc main.rs",
        ):
            self.assertIn(command, resource)
        self.assertIn("JIT", resource)
        self.assertIn("bytecode", resource)

    def test_error_guide_keeps_old_ids_and_groups_by_prerequisite(self):
        page = read("acerca-de-esta-edicion.html")
        for anchor in (
            "diagnosticos-rust",
            "diagnostico-e0382",
            "diagnostico-e0499",
            "diagnostico-e0502",
            "diagnostico-e0597",
            "diagnostico-e0308",
            "diagnostico-e0277",
            "diagnostico-e0596",
            "diagnostico-e0106",
            "anatomia-diagnostico",
            "metodo-diagnosticos",
            "diagnosticos-propiedad",
            "diagnosticos-referencias",
            "diagnosticos-traits",
            "diagnosticos-tiempos-de-vida",
        ):
            self.assertIn(f'id="{anchor}"', page)
        self.assertLess(page.index('id="anatomia-diagnostico"'), page.index('id="diagnostico-e0308"'))
        self.assertIn("mismatched types", page)
        self.assertIn("expected `u8`, found `i32`", page)
        self.assertIn("consider making this binding mutable", page)

    def test_glossary_links_to_compilation_resource(self):
        page = read("appendix-08-glosario.html")
        self.assertIn('href="como-funciona-la-compilacion.html"', page)
        self.assertIn("bytecode", page)
        self.assertIn("enlazador", page)

    def test_official_documentation_links_are_absolute(self):
        page = read("ch03-01-variables-and-mutability.html")
        self.assertIn('href="https://doc.rust-lang.org/reference/const_eval.html"', page)
        for html in BOOK.rglob("*.html"):
            text = html.read_text(encoding="utf-8", errors="replace")
            for section in ("reference", "std", "nomicon", "unstable-book"):
                self.assertNotIn(f'href="../{section}/', text, str(html))

    def test_metadata_and_discovery_files(self):
        cover = read("index.html")
        self.assertIn("Edición comunitaria en español", cover)
        self.assertIn('rel="canonical" href="https://jovanyvelez.github.io/libro_rust/"', cover)
        self.assertIn('property="og:image" content="https://jovanyvelez.github.io/libro_rust/og-cover.png"', cover)

        interactive = read("ch04-01-what-is-ownership.html")
        classic = read("clasico/ch04-01-what-is-ownership.html")
        self.assertIn("Edición interactiva", interactive)
        self.assertIn("Edición clásica", classic)
        self.assertIn('href="https://jovanyvelez.github.io/libro_rust/ch04-01-what-is-ownership.html"', interactive)
        self.assertIn('href="https://jovanyvelez.github.io/libro_rust/clasico/ch04-01-what-is-ownership.html"', classic)
        self.assertIn(
            'rel="canonical" href="https://jovanyvelez.github.io/libro_rust/clasico/"',
            read("clasico/title-page.html"),
        )

        sitemap = read("sitemap.xml")
        self.assertIn("https://jovanyvelez.github.io/libro_rust/", sitemap)
        self.assertIn("https://jovanyvelez.github.io/libro_rust/clasico/", sitemap)
        robots = read("robots.txt")
        self.assertIn("Sitemap: https://jovanyvelez.github.io/libro_rust/sitemap.xml", robots)
        self.assertTrue((BOOK / "og-cover.png").is_file())

    def test_generated_quiz_code_has_no_typographic_substitutions(self):
        pages = [
            "ch03-01-variables-and-mutability.html",
            "ch03-02-data-types.html",
            "ch03-03-how-functions-work.html",
            "ch03-05-control-flow.html",
            "ch04-01-what-is-ownership.html",
            "ch04-02-references-and-borrowing.html",
            "ch04-03-slices.html",
            "ch10-03-lifetime-syntax.html",
        ]
        for name in pages:
            parser = LayerParser()
            parser.feed(read(name))
            for quiz in parser.quizzes:
                for code in quiz["code"]:
                    for character, label in FORBIDDEN_CODE.items():
                        self.assertNotIn(character, code, f"{name}/{quiz['id']}: {label}")

    def test_switcher_targets_exist(self):
        for relative in ("ch04-01-what-is-ownership.html", "clasico/ch04-01-what-is-ownership.html"):
            text = read(relative)
            for href in re.findall(r'class="trpl-edition-switcher".*?</nav>', text, re.S):
                links = re.findall(r'href="([^"]+)"', href)
                for link in links:
                    path = urlsplit(link).path
                    if path.startswith("http"):
                        continue
                    target = (BOOK / relative).parent / path
                    self.assertTrue(target.is_file(), f"{relative}: falta {link}")


if __name__ == "__main__":
    unittest.main()
