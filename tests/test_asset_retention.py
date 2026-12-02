import unittest
from datetime import datetime, timedelta, timezone
from unittest.mock import patch
from tools import asset_retention as ar


class RetentionTests(unittest.TestCase):
    def test_union_of_three_newest_and_thirty_days(self):
        now = datetime(2026, 12, 2, tzinfo=timezone.utc)
        rows = {f'assets/test.{i:010x}.js': now - timedelta(days=d)
                for i, d in enumerate([1, 15, 29, 30, 31, 60])}
        # Another family keeps three even when all three are old.
        rows.update({f'assets/other.{i:010x}.css': now - timedelta(days=40+i)
                     for i in range(4)})
        with patch.object(ar, 'additions', return_value=rows):
            keep = ar.retained(now)
            self.assertEqual(len(keep), 7)
            self.assertFalse(ar.may_prune(ar.ROOT / 'assets/test.js', now))
            self.assertFalse(ar.may_prune(ar.ROOT / 'assets/unknown.0000000000.js', now))
            self.assertTrue(ar.may_prune(ar.ROOT / 'assets/test.0000000004.js', now))
            self.assertFalse(ar.may_prune(ar.ROOT / 'assets/other.0000000002.css', now))


if __name__ == '__main__':
    unittest.main()
