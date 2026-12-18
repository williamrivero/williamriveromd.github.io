"""Run with python3 -m unittest discover -s tests -p test_sitemap_recovery.py."""
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from xml.etree import ElementTree as ET

import generate_sitemap as sitemap


class SitemapTest(unittest.TestCase):
    def test_late_robots_and_redirect(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(sitemap, "REPO_ROOT", Path(tmp)):
            root = Path(tmp)
            (root / "index.html").write_text('<head></head><body>noindex</body>')
            (root / "legacy.html").write_text('<title>legacy</title>')
            (root / "_redirects").write_text('/legacy / 301\n')
            for i, tag in enumerate(['<meta name="robots" content="noindex, follow">',
                                     "<meta content='NOINDEX' name='Googlebot'>"]):
                (root / f"test{i}.html").write_text("<head>" + " " * 130000 + tag + "</head>")
            self.assertEqual([path for path, _ in sitemap.discover_pages()], ["/"])

    def test_sections_partition_master(self):
        def urls(path):
            return [node.text for node in ET.parse(path).findall(".//{*}loc")]
        master = urls(sitemap.SITEMAP_PATH)
        self.assertEqual(len(master), len(set(master)))
        sections = []
        for file in sitemap.SECTION_DIR.glob("*.xml"):
            for loc in urls(file):
                self.assertEqual(sitemap.section_of(loc), file.stem)
                sections.append(loc)
        self.assertCountEqual(sections, master)
