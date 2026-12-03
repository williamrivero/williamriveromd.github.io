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
