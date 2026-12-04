#!/usr/bin/env python3
"""Generate private A4 outreach letters from the built Finder clinic snapshot."""
import argparse
import base64
import csv
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
from string import Template
from html import escape
from collections import Counter

os.environ.setdefault('SOURCE_DATE_EPOCH', '1796256000')
ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
PRECISE = {'building', 'facility'}
WORDS = {'building': 'Building-level location', 'facility': 'Facility-level location',
         'barangay': 'Approximate - barangay level', 'street': 'Approximate - street level',
         'city_center': 'Approximate - city or town center',
         'municipality': 'Approximate - city or municipality level'}


def publish_guard(paths):
    spec = importlib.util.spec_from_file_location('cf_build', ROOT / 'tools/deploy/cf_build.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    for path in paths:
        if path.is_relative_to(ROOT) and module.served(path.relative_to(ROOT).as_posix()):
            raise ValueError(f'Publish filter allows private file: {path}')


def letter(c, house, template):
    import qrcode
    url = 'https://renalcarematters.com/kidney-care/?c=' + c['id']
    qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=10, border=4)
    qr.add_data(url)
    qr.make(fit=True)
    buf = io.BytesIO()
    qr.make_image(fill_color='black', back_color='white').save(buf, format='PNG')
    precise = c['q'] in PRECISE
    if precise:
        variant = '''<p>Thank you. Your center already has a building- or facility-level pin. Please review your listing and email us only if something needs correcting. An exact entrance helps patients get directions, estimate travel times and find nearby transport.</p><p>If a correction is needed, describe the change and include your name and role at the center. No reply is needed if the listing is correct.</p>'''
    else:
        variant = '''<p>Your center's pin is currently approximate. An exact entrance helps patients get directions, estimate travel times and find nearby transport.</p><h2>Please email us these details</h2><ul><li>Full street address: building, floor or unit, street, barangay, city or municipality, and province</li><li>A Google Maps link or plus code for the entrance</li><li>The PhilHealth accreditation number</li><li>Main phone number and clinic hours (optional)</li><li>Your name and role at the center</li></ul>'''
    place = ', '.join(dict.fromkeys([c['m'], c['p']]))
    return template.substitute(house_css=house, heading='Thank you for helping patients find you' if precise else 'Help us place your center exactly',
        name=escape(c['n']), place=escape(place), id=escape(c['id']),
        precision=escape(WORDS.get(c['q'], 'Approximate - ' + c['q'].replace('_', ' '))),
        variant=variant, qr='data:image/png;base64,' + base64.b64encode(buf.getvalue()).decode(), url=escape(url))


def render(records, dest, house, template):
    from weasyprint import HTML
    from pypdf import PdfReader, PdfWriter
    writer = PdfWriter()
    # Share style parsing and font subsetting within bounded 50-letter chunks.
    for offset in range(0, len(records), 50):
        chunk = records[offset:offset + 50]
        docs = [letter(c, house, template) for c in chunk]
        head = docs[0].split('<body>', 1)[0] + '<body>'
        bodies = [doc.split('<body>', 1)[1].rsplit('</body>', 1)[0] for doc in docs]
        pdf = HTML(string=head + ''.join(bodies) + '</body></html>',
                   base_url=str(ROOT / 'downloads')).write_pdf()
        reader = PdfReader(io.BytesIO(pdf))
        if len(reader.pages) != len(chunk):
            raise ValueError(f"Letter overflow in chunk at {offset}: {len(reader.pages)} pages")
        for c, page in zip(chunk, reader.pages):
            if c['id'] not in page.extract_text():
                raise ValueError(f"Incorrect page assignment for {c['id']}")
            writer.add_page(page)
        if len(records) > 10:
            print(f"Rendered {offset + len(chunk)}/{len(records)} letters", flush=True)
    writer.add_metadata({'/Title': 'Kidney Care Finder - facility outreach', '/Author': 'renalcarematters.com'})
    with dest.open('wb') as f:
        writer.write(f)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data', type=Path, help='Built fdc.<hash>.json; defaults to the only matching snapshot')
    parser.add_argument('--out', type=Path, default=ROOT / 'work/outreach')
    args = parser.parse_args()
    candidates = sorted((ROOT / 'kidney-care/data').glob('fdc.*.json'))
    if not args.data and len(candidates) != 1:
        parser.error('Provide --data when there is not exactly one built snapshot')
    source = args.data or candidates[0]
    raw = source.read_bytes()
    clinics = json.loads(raw)['c']  # Freestanding HD clinic list only; Z facilities are separate.
    if len({c['id'] for c in clinics}) != len(clinics):
        raise ValueError('Duplicate clinic IDs')
    clinics = sorted(clinics, key=lambda c: c['id'])
    approximate = [c for c in clinics if c['q'] not in PRECISE]
    precise = [c for c in clinics if c['q'] in PRECISE]
    out = args.out.expanduser().resolve()
    expected = [out / n for n in ('sample-precise.pdf','sample-barangay.pdf','sample-town.pdf','approximate-clinics.pdf','index.csv','manifest.json')]
    publish_guard(expected + list(HERE.iterdir()))
    out.mkdir(parents=True, exist_ok=True)
    house = (ROOT / 'downloads/_companion-style.css').read_text()
    template = Template((HERE / 'letter.template').read_text())
    samples = {'precise': precise[0], 'barangay': next(c for c in approximate if c['q'] == 'barangay'),
               'town': next(c for c in approximate if c['q'] == 'municipality')}
    for kind, c in samples.items():
        render([c], out / f'sample-{kind}.pdf', house, template)
    with (out / 'index.csv').open('w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['center_id','name','city','province','precision','page_number'])
        for i,c in enumerate(approximate, 1):
            w.writerow([c['id'], c['n'], c['m'], c['p'], c['q'], i])
    render(approximate, out / 'approximate-clinics.pdf', house, template)
    manifest = {'source': str(source.relative_to(ROOT)) if source.is_relative_to(ROOT) else str(source),
                'source_sha256': hashlib.sha256(raw).hexdigest(), 'total':len(clinics),
                'approximate':len(approximate), 'precise':len(precise), 'precision':dict(Counter(c['q'] for c in clinics)),
                'samples':{k:c['id'] for k,c in samples.items()}, 'scope':'Built c array: freestanding hemodialysis clinics; excludes z array',
                'house_style_sha256':hashlib.sha256(house.encode()).hexdigest()}
    (out / 'manifest.json').write_text(json.dumps(manifest, indent=2) + '\n')
    publish_guard(list(out.iterdir()))
    print(json.dumps(manifest, indent=2), flush=True)

if __name__ == '__main__':
    main()
