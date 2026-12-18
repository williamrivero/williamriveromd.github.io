"""The legacy viewer must preserve brand queries and fragments."""
import re
import subprocess
import unittest
import generate_supplement_pages as supp


class ViewerTests(unittest.TestCase):
    def test_legacy_viewer_preserves_brand_and_fragment(self):
        script = re.search(r'<script>(.*?)</script>', supp.LEGACY_VIEW, re.S)[1]
        program = "const assert=require('assert');let target;const location={search:'?b=ferolip-ct',hash:'#products',replace:u=>target=u};" + script
        program += "assert.equal(target,'/drugs/supplements/view?b=ferolip-ct#products');"
        subprocess.run(['node','-e',program],check=True,capture_output=True)


if __name__ == '__main__':
    unittest.main()


class SupplementSearchTests(unittest.TestCase):
    def test_search_preview_matches_only_reviewed_record_set(self):
        import hashlib
        from unittest.mock import patch
        p = dict(id="FR-1", product_name_clean="Example", product_type="supplement")
        key = hashlib.sha256(b"FR-1 Example").hexdigest()[:16]
        with patch.dict(supp.SUPPLEMENT_SEARCH, {"renakult": (key, "Title", "Summary")}):
            approved = {"review_status": "approved"}
            self.assertEqual(supp.search_preview("renakult", [p], approved), ("Title", "Summary"))
            self.assertIsNone(supp.search_preview("renakult", [p], None))
            self.assertIsNone(supp.search_preview("renakult", [dict(p, id="FR-2")], approved))
            self.assertIsNone(supp.search_preview("renakult", [dict(p, product_name_clean="New")], approved))

    def test_finder_escapes_names_and_links_each_record(self):
        products = [dict(id=f"FR-{i}", product_name_clean="A & B <test>") for i in range(3)]
        self.assertFalse(supp.registration_finder(products[:2]))
        html = supp.registration_finder(products)
        self.assertEqual(html.count('href="#FR-'), 3)
        self.assertIn("A &amp; B &lt;test&gt;", html)
        self.assertNotIn("<test>", html)
