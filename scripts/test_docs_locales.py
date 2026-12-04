"""Build real MkDocs fixtures to verify fallback and translated-page indexing."""
import gzip
from html.parser import HTMLParser
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
import yaml

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://example.test/SDK/"


class Metadata(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.canonical = []
        self.alternates = {}
        self.article = {}
        self.body = path.read_text(encoding="utf-8")
        self.feed(self.body)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonical.append(attrs["href"])
        if tag == "link" and attrs.get("rel") == "alternate" and attrs.get("hreflang"):
            self.alternates[attrs["hreflang"]] = attrs["href"]
        if tag == "article":
            self.article = attrs


class LocaleBuildTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.temp.cleanup)
        root = Path(cls.temp.name)
        docs = root / "docs"
        docs.mkdir()
        (docs / "guide").mkdir()
        for path, content in {
            "index.md": "# English home\n\n[Guide](guide/read.md)",
            "index.es.md": "# Inicio en español\n\n[Guía](guide/read.md)",
            "guide/read.md": "# English reference\n\nActual English content.",
            "guide/read.ar.md": "# مرجع عربي\n\nهذا محتوى مترجم.",
        }.items():
            (docs / path).write_text(content, encoding="utf-8")
        cls.site = root / "site"
        config = {
            "site_name": "Test SDK", "site_url": BASE,
            "docs_dir": str(docs), "site_dir": str(cls.site),
            "theme": {"name": "material", "custom_dir": str(ROOT / "docs/includes")},
            "hooks": [str(ROOT / "hooks/docs_locales.py")],
            "plugins": [{"i18n": {"docs_structure": "suffix", "languages": [
                {"locale": "en", "name": "English", "default": True, "build": True},
                {"locale": "es", "name": "Español", "build": True},
                {"locale": "ar", "name": "العربية", "build": True},
            ]}}],
        }
        config_path = root / "mkdocs.yml"
        config_path.write_text(yaml.safe_dump(config, allow_unicode=True), encoding="utf-8")
        result = subprocess.run([sys.executable, "-m", "mkdocs", "build", "--config-file", str(config_path)], capture_output=True, text=True, encoding="utf-8")
        if result.returncode:
            raise AssertionError(result.stdout + result.stderr)

    def test_fallback_stays_available_but_points_to_english(self):
        for path, canonical in [("ar/index.html", BASE), ("es/guide/read/index.html", BASE + "guide/read/")]:
            with self.subTest(path=path):
                page = Metadata(self.site / path)
                self.assertEqual(page.canonical, [canonical])
                self.assertEqual(page.article.get("lang"), "en")
                self.assertEqual(page.article.get("dir"), "ltr")
                self.assertIn("This page has not been translated.", page.body)

    def test_real_translations_keep_their_own_canonical_and_direction(self):
        for path, locale, direction in [("es/index.html", "es", "ltr"), ("ar/guide/read/index.html", "ar", "rtl")]:
            with self.subTest(path=path):
                page = Metadata(self.site / path)
                self.assertEqual(page.canonical, [BASE + path.removesuffix("index.html")])
                self.assertEqual(page.article.get("lang"), locale)
                self.assertEqual(page.article.get("dir"), direction)
                self.assertNotIn("This page has not been translated.", page.body)

    def test_html_alternates_are_reciprocal_and_exclude_fallbacks(self):
        for paths, expected in [
            (["index.html", "es/index.html", "ar/index.html"], {"en": BASE, "es": BASE + "es/"}),
            (["guide/read/index.html", "es/guide/read/index.html", "ar/guide/read/index.html"], {"en": BASE + "guide/read/", "ar": BASE + "ar/guide/read/"}),
        ]:
            for path in paths:
                with self.subTest(path=path):
                    self.assertEqual(Metadata(self.site / path).alternates, expected)

    def test_sitemap_and_gzip_only_list_actual_language_pages(self):
        xml = (self.site / "sitemap.xml").read_bytes()
        root = ET.fromstring(xml)
        ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9", "x": "http://www.w3.org/1999/xhtml"}
        rows = root.findall("s:url", ns)
        locations = [row.findtext("s:loc", namespaces=ns) for row in rows]
        self.assertCountEqual(locations, [BASE, BASE + "es/", BASE + "guide/read/", BASE + "ar/guide/read/"])
        for row in rows:
            location = row.findtext("s:loc", namespaces=ns)
            alternates = {n.attrib["hreflang"]: n.attrib["href"] for n in row.findall("x:link", ns)}
            path = location.removeprefix(BASE) + "index.html"
            self.assertEqual(alternates, Metadata(self.site / path).alternates)
        with gzip.open(self.site / "sitemap.xml.gz", "rb") as compressed:
            self.assertEqual(compressed.read(), xml)


if __name__ == "__main__":
    unittest.main()
