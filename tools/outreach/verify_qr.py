#!/usr/bin/env python3
"""Decode QR codes from rasterized PDF pages, never from source images."""
import argparse
import csv
import json
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path
import cv2
from pypdf import PdfReader
from make_letters import publish_guard


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('out', type=Path)
    args = p.parse_args()
    out = args.out.resolve()
    rows = list(csv.DictReader((out / 'index.csv').open()))
    manifest = json.loads((out / 'manifest.json').read_text())
    batch = out / 'approximate-clinics.pdf'
    reader = PdfReader(batch)
    assert len(reader.pages) == len(rows) == manifest['approximate']
    for page, row in zip(reader.pages, rows):
        text = page.extract_text()
        assert row['center_id'] in text
        assert 'We confirm every update by calling your published number before it appears on the map.' in text
        assert 'admin@renalcarematters.com' in text
        assert 'Free, no sign-in' in text
        assert abs(float(page.mediabox.width) - 595.276) < 1
        assert abs(float(page.mediabox.height) - 841.89) < 1
    # Check actual PDF text geometry against the reserved footer on every page.
    bbox = subprocess.run(['pdftotext', '-bbox', str(batch), '-'], check=True,
                          capture_output=True).stdout
    pages = [el for el in ET.fromstring(bbox).iter() if el.tag.endswith('}page')]
    assert len(pages) == len(rows)
    for number, page in enumerate(pages, 1):
        for word in page:
            if not word.tag.endswith('}word'):
                continue
            y = float(word.attrib['yMin'])
            if y > 790:
                assert word.text in {'renalcarematters.com', 'Free,', 'no', 'sign-in'}, (number, word.text)
            else:
                assert float(word.attrib['yMax']) < 790, (number, word.text)
            assert float(word.attrib['xMin']) >= 38 and float(word.attrib['xMax']) <= 557, (number, word.text)
    # Evenly spaced pages, including first and last, plus the longest facility name.
    indexes = sorted({round(i * (len(rows)-1)/9) for i in range(10)} |
                     {max(range(len(rows)), key=lambda i:len(rows[i]['name']))})
    checks = [(batch, i+1, rows[i]['center_id']) for i in indexes]
    checks += [(out / f'sample-{kind}.pdf', 1, cid) for kind,cid in manifest['samples'].items()]
    results = []
    with tempfile.TemporaryDirectory(prefix='outreach-qr-') as tmp:
        for pdf, page, cid in checks:
            prefix = str(Path(tmp) / 'page')
            subprocess.run(['pdftoppm','-f',str(page),'-l',str(page),'-r','180','-singlefile','-png',str(pdf),prefix],check=True,capture_output=True)
            decoded, _, _ = cv2.QRCodeDetector().detectAndDecode(cv2.imread(prefix + '.png'))
            expected = 'https://renalcarematters.com/kidney-care/?c=' + cid
            results.append({'file':pdf.name,'page':page,'expected':expected,'decoded':decoded,'pass':decoded == expected})
    report = {'decoder':'OpenCV QRCodeDetector', 'rasterizer':'pdftoppm, 180 dpi, full page',
              'batch_pages':len(reader.pages), 'all_page_text_and_geometry_checks':'passed', 'checked':len(results), 'passed':sum(r['pass'] for r in results), 'results':results}
    dest = out / 'qr-verification.json'
    publish_guard([dest])
    dest.write_text(json.dumps(report,indent=2) + '\n')
    print(f"QR verification: {report['passed']}/{report['checked']}")
    if not all(r['pass'] for r in results):
        raise SystemExit(1)

if __name__ == '__main__':
    main()
