#!/usr/bin/env python3
"""Reject published appraisals missing their required physiology flowchart."""
from pathlib import Path
from urllib.parse import urlsplit
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[2]

def main():
    checked = 0
    errors = []
    exempt = []
    for page in sorted((ROOT / 'journal-club').glob('*.html')):
        if page.name == 'index.html':
            continue
        soup = BeautifulSoup(page.read_text(), 'html.parser')
        if soup.select_one('#physiology') is None:
            exempt.append(page.name)
            continue
        checked += 1
        figures = soup.select('#physiology > figure.jc-physio')
        if len(figures) != 1:
            errors.append(f'{page.name}: expected one physiology figure, found {len(figures)}')
            continue
        figure = figures[0]
        if figure.find_previous_sibling('p') != soup.select_one('#physiology > p'):
            errors.append(f'{page.name}: figure must follow the first physiology paragraph')
        if not figure.select_one('.fig-desc') or not figure.select_one('.fig-abbrevs'):
            errors.append(f'{page.name}: missing description or abbreviations')
        if len(figure.select('a[download]')) != 2:
            errors.append(f'{page.name}: expected SVG and JPEG downloads')
        for node in figure.select('img[src], source[srcset], a[download]'):
            url = node.get('src') or node.get('srcset') or node.get('href')
            path = ROOT / urlsplit(url).path.lstrip('/')
            if not path.is_file():
                errors.append(f'{page.name}: missing asset {path.relative_to(ROOT)}')
        slug = page.stem
        config = ROOT / 'tools/journal_club/physiology' / (('flow' if slug == 'flow-semaglutide-kidney-incretins' else slug) + '.json')
        if not config.is_file():
            errors.append(f'{page.name}: missing source configuration')
    if errors:
        raise SystemExit('\n'.join(errors))
    print(f'All {checked} appraisals have a physiology figure, responsive assets, descriptions and downloads.')
    if exempt:
        print('No Physiology first section (exempt): ' + ', '.join(exempt))

if __name__ == '__main__':
    main()
