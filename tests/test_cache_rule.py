"""Run with python3 tests/test_cache_rule.py."""
import contextlib
import io
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.deploy.cache_rule import generate


class CacheRuleTests(unittest.TestCase):
    def build(self, names):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        site = root / 'site'
        site.mkdir()
        for name in names:
            path = site / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.touch()
        return site, root / 'rule.txt'

    def test_grouping_and_diff(self):
        site, target = self.build(['assets/a.0123456789.js', 'assets/a.abcdef0123.js'])
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            expression = generate(site, target)
        self.assertEqual(expression.count('wildcard "/assets/a.*.js"'), 1)
        self.assertIn('\n+/assets/a.*.js\n', out.getvalue())
        with contextlib.redirect_stdout(io.StringIO()) as unchanged:
            generate(site, target)
        self.assertNotIn('--- previous', unchanged.getvalue())

    def test_exclusions_and_wildcards(self):
        site, target = self.build(['assets/atlas-3d.0123456789.js', 'assets/atlas-3d.src.js',
                                   'drugs/data/plain.json', 'assets/atlas-3dXsrc.js'])
        with contextlib.redirect_stdout(io.StringIO()):
            expression = generate(site, target)
        self.assertIn('http.request.uri.path eq "/assets/atlas-3d.src.js"', expression)
        self.assertIn('http.request.uri.path eq "/drugs/data/plain.json"', expression)
        self.assertNotIn('eq "/assets/atlas-3dXsrc.js"', expression)
        self.assertIn('and not (starts_with(http.request.uri.path, "/models/")', expression)

    def test_length_warning(self):
        site, target = self.build(['assets/' + str(i) + 'x'*100 + '.0123456789.js' for i in range(40)])
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()) as err:
            expression = generate(site, target)
        self.assertGreater(len(expression), 4096)
        self.assertIn('WARNING', err.getvalue())
        self.assertTrue(all(line.startswith('#') for line in target.read_text().splitlines()[:-1]))


if __name__ == '__main__':
    unittest.main()
