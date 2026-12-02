#!/usr/bin/env python3
"""Extract official PhilHealth hospital context; match existing Z hospital IDs only.

Requires Poppler pdftotext. Cached downloads are never silently refreshed.
Run: python3 tools/locator/hospital-context/build.py
No geocoding, fuzzy auto-matches, or changes to the center dataset.
"""
import collections
import hashlib
import json
from pathlib import Path
import re
import subprocess
import unicodedata
import urllib.request
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
CACHE = HERE / 'cache'
OUT_DIR = ROOT / 'kidney-centers/data/hospital-context'
URL = 'https://www.philhealth.gov.ph/partners/providers/facilities/accredited/HOSP_093026.pdf'
AS_OF = '2026-09-30'
SNAPSHOT = '2026-12-02'


def norm(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().upper()
    s = re.sub(r'\bAND\b|&', ' ', s)
    s = re.sub(r'\b(INC|INCORPORATED|CORPORATION|CORP)\b', ' ', s)
    return re.sub(r'[^A-Z0-9]+', ' ', s).strip()


def locality(s):
    s = norm(s)
    s = re.sub(r'\bCITY OF\b|\bCITY\b', ' ', s)
    return ' '.join(s.split())


def extract(pdf):
    xml = subprocess.run(['pdftotext', '-bbox', str(pdf), '-'], check=True,
                         capture_output=True, text=True).stdout
    root = ET.fromstring(xml)
    ns = {'p': 'http://www.w3.org/1999/xhtml'}
    rows = []
    for page_no, page in enumerate(root.findall('.//p:page', ns), 1):
        words = [(float(w.attrib['xMin']), float(w.attrib['yMin']), w.text or '')
                 for w in page.findall('p:word', ns)
                 if float(w.attrib['yMax']) - float(w.attrib['yMin']) < 9]
        anchors = [(y, int(t)) for x, y, t in words if 12 < x < 35 and y > 80 and t.isdigit()]
        for y, no in anchors:
            cells = collections.defaultdict(list)
            for x, wy, t in words:
                if wy < 80 or min(anchors, key=lambda a: abs(a[0] - wy))[0] != y:
                    continue
                col = ('name' if 36 <= x < 264 else 'category' if 285 <= x < 323 else
                       'municipality' if 795 <= x < 930 else 'sector' if x >= 979 else None)
                if col:
                    cells[col].append((wy, x, t))
            r = {k: ' '.join(w[2] for w in sorted(v)) for k, v in cells.items()}
            r.update(no=no, page=page_no)
            # Fail closed if column boundaries or source layout change.
            if not re.fullmatch(r'LEVEL [123]|INF/DISP', r.get('category', '')) or r.get('sector') not in {'G', 'P'}:
                raise ValueError(f'Invalid row {no}, page {page_no}: {r}')
            rows.append(r)
    assert len(rows) > 1000 and len({r['no'] for r in rows}) == len(rows)
    return rows


def main():
    CACHE.mkdir(parents=True, exist_ok=True)
    pdf = CACHE / 'HOSP_093026.pdf'
    if not pdf.exists():
        req = urllib.request.Request(URL, headers={'User-Agent': 'RenalCareMatters-HospitalContext/1.0 (admin@renalcarematters.com)'})
        with urllib.request.urlopen(req, timeout=60) as response:
            pdf.write_bytes(response.read())
    rows = extract(pdf)
    datasets = list((ROOT / 'kidney-centers/data').glob('fdc.*.json'))
    assert len(datasets) == 1
    centers = json.loads(datasets[0].read_text())['z']
    aliases_path = HERE / 'reviewed-matches.json'
    aliases = json.loads(aliases_path.read_text()) if aliases_path.exists() else {}
    matches, audit = {}, []
    for c in centers:
        if not c.get('z') or not c.get('h'):
            continue
        candidates = [r for r in rows if norm(r['name']) == norm(c['n']) and locality(r['municipality']) == locality(c['m'])]
        method = 'normalized exact name and municipality'
        if c['id'] in aliases:
            a = aliases[c['id']]
            assert norm(c['n']) == norm(a['source_name']) and c['p'] == 'City of Manila'
            assert locality(c['m']) == locality(a['source_municipality'].split(',')[0])
            candidates = [r for r in rows if r['no'] == a['no'] and r['name'] == a['source_name'] and r['municipality'] == a['source_municipality']]
            assert len(candidates) == 1, f'Stale reviewed match: {c["id"]}'
            method = 'manually reviewed name/locality alias: ' + a['reason']
        if len(candidates) == 1 and candidates[0]['category'].startswith('LEVEL '):
            r = candidates[0]
            item = {'level': r['category'].capitalize(), 'ownership': {'G': 'Government', 'P': 'Private'}[r['sector']],
                    'page': r['page'], 'row': r['no'], 'source_name': r['name'], 'source_municipality': r['municipality'],
                    'method': method, 'confidence': 'high'}
            matches[c['id']] = {k: item[k] for k in ('level', 'ownership', 'page')}
            audit.append({'id': c['id'], 'name': c['n'], 'municipality': c['m'], 'status': 'matched', **item})
        else:
            audit.append({'id': c['id'], 'name': c['n'], 'municipality': c['m'], 'status': 'unknown', 'method': 'no unique verified match', 'confidence': 'unknown'})
    payload = {'source': URL, 'as_of': AS_OF, 'snapshot': SNAPSHOT, 'coverage': 'PhilHealth-accredited hospitals only',
               'license': 'Official Philippine government source; no explicit open license stated in the PDF.', 'hospitals': matches}
    content = (json.dumps(payload, ensure_ascii=False, separators=(',', ':')) + '\n').encode()
    out = OUT_DIR / ('context.' + hashlib.sha256(content).hexdigest()[:12] + '.json')
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for old in OUT_DIR.glob('context.*.json'):
        if old != out:
            old.unlink()
    out.write_bytes(content)
    (HERE / 'match-audit.json').write_text(json.dumps({'source': URL, 'as_of': AS_OF, 'snapshot': SNAPSHOT, 'pdf_sha256': hashlib.sha256(pdf.read_bytes()).hexdigest(), 'source_rows': len(rows), 'hospitals': audit}, ensure_ascii=False, indent=2) + '\n')
    (CACHE / 'extracted-rows.json').write_text(json.dumps(rows, ensure_ascii=False, indent=2) + '\n')
    print(f'{len(matches)}/{len(audit)} matched; {len(audit)-len(matches)} unknown; {len(rows)} source rows; {out.stat().st_size} bytes')


if __name__ == '__main__':
    main()
