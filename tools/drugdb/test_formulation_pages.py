"""Presentation changes preserve the actual label and existing publication dates."""
import datetime as dt
import importlib.util
from pathlib import Path
import re
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).parent))
spec = importlib.util.spec_from_file_location("formulation_test_pages", ROOT / "generate_drug_pages.py")
gen = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = gen
spec.loader.exec_module(gen)


class FormulationPageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.label_path = ROOT / "data/drugs/labels/clotrimazole.json"
        cls.label_before = cls.label_path.read_bytes()
        cls.ctx = gen.Ctx(ROOT / "data/drugs", dt.date(2026, 12, 2))
        cls.label = cls.ctx.label("clotrimazole")
        cls.page, _, _ = gen.page_for("clotrimazole", cls.ctx.generics["clotrimazole"], cls.ctx)

    def test_reference_scope_and_candiva_are_visible_without_cream_dose_transfer(self):
        self.assertIn("Primary reference label: topical · cream.", self.page)
        groups = re.findall(r'<details class="dd-acc dd-formulation".*?</details>', self.page, re.S)
        candiva = next(group for group in groups if "Otic · ear drops" in group and "DRP-8326" in group)
        self.assertIn("Candiva", candiva)
        self.assertIn("1% w/v (10 mg / mL)", candiva)
        self.assertIn("No applicable route-and-form prescribing guidance", candiva)
        self.assertIn("Philippine package insert not linked in the imported record", candiva)
        self.assertNotIn("Gently massage", candiva)

    def test_available_forms_has_no_orphan_parenthesis(self):
        candiva = next(row for row in self.ctx.by_slug["clotrimazole"] if row["registration_number"] == "DRP-8326")
        forms = gen.available_forms([candiva])
        self.assertEqual(forms[0][0], "Ear drops")
        self.assertFalse(any(form.lstrip().startswith(")") for form, _, _ in forms))

    def test_label_source_and_rendered_label_are_unchanged(self):
        self.assertEqual(self.label_path.read_bytes(), self.label_before)
        rendered = gen.label_html(self.label, "indications_and_usage")
        self.assertTrue(rendered)
        self.assertIn(rendered, self.page)
        self.assertIn("Clotrimazole cream USP is indicated", self.page)

    def test_keep_dates_keeps_existing_page_date_but_updates_fingerprint(self):
        with tempfile.TemporaryDirectory() as directory:
            page = Path(directory) / "test.html"
            page.write_text('<meta name="rcm-content-hash" content="0123456789abcdef">'
                            '<meta property="article:modified_time" content="2026-11-25">Old layout')
            template = ('<meta name="rcm-content-hash" content="__HASH__">'
                        '<meta property="article:modified_time" content="__ISO__">'
                        '<time datetime="__ISO__">__DATE__</time>New formulation layout')
            with patch.object(gen, "KEEP_DATES", True):
                state = gen.finalize(page, template, dt.date(2026, 12, 2), False, False)
            output = page.read_text()
            self.assertEqual(state, "changed")
            self.assertIn('content="2026-11-25"', output)
            self.assertIn('datetime="2026-11-25"', output)
            self.assertIn("November 25, 2026", output)
            self.assertNotIn("0123456789abcdef", output)
            self.assertIn("New formulation layout", output)


if __name__ == "__main__":
    unittest.main()
