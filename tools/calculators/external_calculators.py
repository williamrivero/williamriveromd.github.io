"""Shared registry of local calculator/tool pages outside guides/calc-*.html.

Edit external_calculators.json; published is the original publication in Manila.
Optional modified and keywords fields support freshness and search.
"""
import json
from pathlib import Path


def load_external_calculators(repo):
    rows = json.loads((Path(__file__).with_suffix('.json')).read_text())
    seen = set()
    for row in rows:
        for key in ('url', 'title', 'description', 'category', 'published', 'thumbnail'):
            if not row.get(key):
                raise ValueError(f'Missing {key} in external calculator')
        url = row['url']
        if not url.startswith('/') or '..' in url or url in seen:
            raise ValueError(f'Invalid or duplicate calculator URL: {url}')
        if not (repo / url.lstrip('/')).is_file():
            raise ValueError(f'Calculator page missing: {url}')
        seen.add(url)
    return rows
