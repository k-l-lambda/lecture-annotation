"""Regression tests for generated ebook page titles.

Run: python -m unittest discover -s scripts -p 'test_prepare_docs.py' -v
Requires the site's existing mkdocs-material build dependencies.
Temporary fixtures are retained in a uniquely named system-temp directory.
"""

import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path

import yaml
from mkdocs.commands.build import build
from mkdocs.config import load_config

from prepare_docs import generate_ebooks_index


class HtmlTitle(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_title = False
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if tag == "title":
            self.in_title = True

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False

    def handle_data(self, data):
        if self.in_title:
            self.parts.append(data)


class EbookTitleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.workspace = Path(tempfile.mkdtemp(prefix="lecture-ebook-titles-"))

    def setUp(self):
        self.root = self.workspace / self._testMethodName
        self.ebooks = self.root / "docs" / "ebooks"
        self.book = self.ebooks / "alpoge–claude-proof-explained"
        self.book.mkdir(parents=True)
        (self.ebooks.parent / "index.md").write_text("# 课程首页\n", encoding="utf-8")
        (self.ebooks / "index.md").write_text(
            "# 电子书索引\n\n"
            "- [目录中的简名](alpoge–claude-proof-explained/index.md)\n",
            encoding="utf-8",
        )
        self.title = '黎曼猜想：Alpöge–Claude\'s "证明" # 工作稿'
        (self.book / "index.md").write_text(
            f"# {self.title}\n\n正文。\n", encoding="utf-8"
        )

    def metadata(self, path):
        text = path.read_text(encoding="utf-8")
        self.assertTrue(text.startswith("---\n"))
        return yaml.safe_load(text.split("---", 2)[1])

    def test_book_title_uses_own_heading_not_catalog_short_name(self):
        generate_ebooks_index(self.ebooks)
        meta = self.metadata(self.book / "index.md")
        self.assertEqual(meta["title"], self.title)
        self.assertEqual(meta["hide"], ["navigation"])
        self.assertIn(
            f"# {self.title}", (self.book / "index.md").read_text(encoding="utf-8")
        )

    def test_book_navigation_only_links_to_ebooks_home(self):
        other = self.ebooks / "other-book"
        other.mkdir()
        (other / "index.md").write_text("# 另一本书\n\n其他正文。\n", encoding="utf-8")
        original = (self.book / "index.md").read_text(encoding="utf-8")
        generate_ebooks_index(self.ebooks)

        expected_navigation = "## 电子书导航\n\n- [电子书首页](../index.md)"
        for book in (self.book, other):
            content = (book / "index.md").read_text(encoding="utf-8")
            navigation = content.split("---", 2)[2].split("\n---\n", 1)[0].strip()
            self.assertEqual(navigation, expected_navigation)
        self.assertTrue((self.book / "index.md").read_text(encoding="utf-8").endswith(original))
        catalog = (self.ebooks / "index.md").read_text(encoding="utf-8")
        self.assertIn(f"]({self.book.name}/index.md)", catalog)
        self.assertIn("](other-book/index.md)", catalog)

    def test_ebooks_landing_page_has_explicit_title(self):
        generate_ebooks_index(self.ebooks)
        self.assertEqual(self.metadata(self.ebooks / "index.md")["title"], "电子书")

    def test_catalog_title_is_fallback_when_book_has_no_h1(self):
        (self.book / "index.md").write_text("正文，没有一级标题。\n", encoding="utf-8")
        generate_ebooks_index(self.ebooks)
        self.assertEqual(self.metadata(self.book / "index.md")["title"], "目录中的简名")

    def test_directory_name_is_last_resort_title(self):
        (self.ebooks / "index.md").write_text("# 电子书\n", encoding="utf-8")
        (self.book / "index.md").write_text("正文。\n", encoding="utf-8")
        generate_ebooks_index(self.ebooks)
        self.assertEqual(self.metadata(self.book / "index.md")["title"], self.book.name)

    def test_rendered_html_head_contains_book_title(self):
        generate_ebooks_index(self.ebooks)
        config_path = self.root / "mkdocs.yml"
        config_path.write_text(
            "site_name: Test Library\n"
            "docs_dir: docs\n"
            "site_dir: site\n"
            "theme:\n  name: mkdocs\n",
            encoding="utf-8",
        )
        # A fresh output directory plus dirty=True avoids any cleanup/deletion.
        build(load_config(config_file=str(config_path)), dirty=True)
        html = (self.root / "site" / "ebooks" / self.book.name / "index.html").read_text(
            encoding="utf-8"
        )
        parser = HtmlTitle()
        parser.feed(html)
        self.assertEqual("".join(parser.parts), self.title + " - Test Library")


if __name__ == "__main__":
    unittest.main()
