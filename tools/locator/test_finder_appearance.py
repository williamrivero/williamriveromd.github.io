"""The Finder reuses shared Appearance behavior without changing site preferences."""
import sys
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import patch_theme_modes
from tools.locator.finder_appearance import runtime, scoped_block


class FinderAppearanceTests(unittest.TestCase):
    def test_scoped_runtime(self):
        original = (ROOT/'assets/theme.js').read_text()
        scoped = runtime().decode()
        self.assertIn("var KEY = 'wgmr-finder-theme-mode';", scoped)
        self.assertIn("return MODES.indexOf(m) >= 0 ? m : 'light';", scoped)
        self.assertIn('script[src*="/assets/finder-theme."]', scoped)
        self.assertNotIn("ls('wgmr-dark',", scoped)
        self.assertNotIn("ls('wgmr-dk',", scoped)
        for shared_behavior in ["['auto', 'light', 'dim', 'dark']", 'TEXT_STEPS = [90, 100, 115, 130]', 'function openAppearance', 'function resolve', 'function positionAppearance']:
            self.assertIn(shared_behavior, scoped)
        self.assertIn("var KEY = 'wgmr-theme-mode';", original)
        self.assertIn("return MODES.indexOf(m) >= 0 ? m : 'auto';", original)

    def test_main_and_offline_finder_bootstrap(self):
        for page in ['kidney-care/map/index.html', 'paratus/kidney-care.html']:
            block = patch_theme_modes.current_block(dry=True, rel=page)
            self.assertIn('/assets/finder-theme.', block)
            self.assertIn("m='light';", block)
            self.assertIn("s.getItem('wgmr-finder-theme-mode')", block)
            self.assertNotIn("s.getItem('wgmr-theme-mode')", block)
            self.assertEqual(scoped_block(block, True), block)

    def test_landing_pages_share_the_site_choice(self):
        for page in ['kidney-care/index.html', 'index.html', 'about.html', 'watch/index.html']:
            block = patch_theme_modes.current_block(dry=True, rel=page)
            self.assertIn("s.getItem('wgmr-theme-mode')", block)
            self.assertIn('dataset.landing', block)
            self.assertIn('/assets/landing-lighting.css', block)
            self.assertNotIn('finder-theme', block)

    def test_other_pages_keep_global_appearance(self):
        block = patch_theme_modes.current_block(dry=True, rel='watch/rx-check.html')
        self.assertIn('/assets/theme.HASH.js', block)
        self.assertIn("s.getItem('wgmr-theme-mode')", block)
        self.assertIn("?'dark':'auto'", block)
        self.assertNotIn('finder-theme', block)


if __name__ == '__main__':
    unittest.main()
