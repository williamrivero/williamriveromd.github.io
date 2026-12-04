"""Regression for cache-rule wildcard equivalence beyond Python's regex cache."""
import contextlib
import io
from pathlib import Path
import re
import tempfile
import unittest
from unittest.mock import patch

import cache_rule


class CacheRuleTests(unittest.TestCase):
    def test_wildcard_semantics(self):
        for pattern, path, expected in [
            ('/Assets/Thing.*.js', '/assets/THING.dev.JS', True),
            ('/assets/a[1]+(x)?.*.js', '/assets/a[1]+(x)?.dev.js', True),
            ('/assets/a[1]+(x)?.*.js', '/assets/a1x.dev.js', False),
            ('/assets/*.js', '/assets/sub/thing.js', True),
            ('/assets/*.js', '/prefix/assets/a.js', False),
            ('/assets/*.js', '/assets/a.js.extra', False),
        ]:
            self.assertEqual(cache_rule.matches(pattern, path), expected)
            self.assertEqual(bool(cache_rule.compile_pattern(pattern).fullmatch(path)), expected)

    def test_bulk_output_above_regex_cache_size(self):
        with tempfile.TemporaryDirectory() as tmp:
            site = Path(tmp) / 'site'
            site.mkdir()
            paths = [f'/assets/bundle-{i}.0123456789.js' for i in range(600)]
            paths += ['/assets/a[1]+(x)?.0123456789.js', '/assets/a[1]+(x)?.dev.js',
                      '/assets/BUNDLE-0.dev.JS', '/assets/bundle-599.preview.js',
                      '/drugs/data/live.json', '/images/og/academy/topic.live.jpg',
                      '/assets/unrelated.js', '/models/ignored.0123456789.js']
            for relative in paths:
                target = site / relative.lstrip('/')
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text('')
            stems = sorted({cache_rule.fingerprint_pattern(p) for p in paths
                            if cache_rule.fingerprint_pattern(p) and not p.startswith('/models/')
                            and not any(cache_rule.matches(b, p) for b in cache_rule.EXTRA_PATTERNS)})
            patterns = sorted(set(stems) | set(cache_rule.EXTRA_PATTERNS))
            # Independent legacy fullmatch construction retains original wildcard semantics.
            excluded = sorted(p for p in paths if not cache_rule.fingerprint_pattern(p)
                              and any(re.fullmatch(re.escape(pattern).replace(r'\*', '.*'), p,
                                                   re.IGNORECASE) for pattern in patterns))
            import json
            expected = '(http.host eq "renalcarematters.com") and (' + ' or '.join(
                'http.request.uri.path wildcard ' + json.dumps(p) for p in patterns) + ')'
            expected += ' and not (' + ' or '.join('http.request.uri.path eq ' + json.dumps(p)
                                                  for p in excluded) + ')'
            destination = Path(tmp) / 'rule.txt'
            with patch.object(cache_rule, 'compile_pattern', wraps=cache_rule.compile_pattern) as compile_spy:
                with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                    actual = cache_rule.generate(site, destination)
            self.assertEqual(actual, expected)
            self.assertEqual(destination.read_text().splitlines()[-1], expected)
            # Every stem compiles once for the bulk loop, regardless of path count.
            for stem in stems:
                self.assertEqual(sum(call.args == (stem,) for call in compile_spy.call_args_list), 1)
            self.assertGreater(len(patterns), 512)


if __name__ == '__main__':
    unittest.main()
