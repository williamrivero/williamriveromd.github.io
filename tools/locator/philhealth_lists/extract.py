#!/usr/bin/env python3.13
"""Extract public facility fields from a PhilHealth accredited-provider PDF (pdfplumber required).

Usage: python3.13 extract.py abtc|hiv|asc|cts|ctf /path/to/LIST.pdf
Kinds: abtc = Animal Bite Package providers (ABPP), hiv = DOH-designated HIV treatment hubs (OHAT),
asc = Ambulatory Surgical Clinics (ASC). The facility head's name is never kept. Source PDFs are not
redistributed; the committed JSON is the build input.
"""
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BASE = 'https://www.philhealth.gov.ph/partners/providers/facilities/accredited/'
KINDS = {'abtc': ('ABPP_093026.pdf', 'PhilHealth Animal Bite Package providers'),
         'hiv': ('OHAT_093026.pdf', 'PhilHealth DOH-designated HIV treatment hubs'),
         'asc': ('ASC_093026.pdf', 'PhilHealth Ambulatory Surgical Clinics'),
         'cts': ('CancerScreening.pdf', 'PhilHealth providers of selected outpatient cancer screening tests'),
         'ctf': ('CTF_093026.pdf', 'PhilHealth Cancer Treatment Facilities')}
TESTS = ['alpha-fetoprotein (AFP) blood test', 'breast ultrasound', 'colonoscopy', 'low-dose chest CT scan', 'liver ultrasound', 'mammogram']


def clean(value):
    return ' '.join((value or '').replace('-\n', '-').split()) or None


def clean_email(value):
    # The PDF wraps long addresses mid-word ("gmail.co\nm"); an email address never contains spaces.
    return ''.join((value or '').split()) or None


def main():
    import pdfplumber
    kind, path = sys.argv[1], Path(sys.argv[2])
    file_name, title = KINDS[kind]
    rows, headings, odd = [], [], []
    region = province = None
    with pdfplumber.open(path) as pdf:
        pages = len(pdf.pages)
        for page_number, page in enumerate(pdf.pages, 1):
            for table in page.extract_tables():
                for cells in table:
                    cells = [c if c is None else str(c) for c in cells]
                    first = (cells[0] or '').strip()
                    if first.isdigit():
                        if len(cells) < 8:
                            odd.append([page_number, cells]); continue
                        number, name, phone, email, address, city, expiry, sector = cells[:8]
                        tests = [t for t, v in zip(TESTS, cells[8:14]) if (v or '').strip()] if kind == 'cts' else None
                        rows.append(dict(source_row=int(number), source_page=page_number, **({'tests': tests} if tests is not None else {}),
                                         n=clean(name), a=clean(address), c=clean(city),
                                         p=province, r=region, phone=clean(phone), email=clean_email(email),
                                         sector=clean(sector), accredited_until=clean(expiry)))
                    elif first and not any((c or '').strip() for c in cells[1:]):
                        heading = clean(first)
                        headings.append([page_number, heading])
                        if 'REGION' in heading.upper() or heading.upper() in ('BARMM', 'ARMM', 'NCR', 'CAR'):
                            region, province = heading, None
                        else:
                            province = heading
            print(f'{kind}: page {page_number}/{pages}: {len(rows)} records', flush=True)
    numbers = [r['source_row'] for r in rows]
    gaps = sorted(set(range(1, max(numbers) + 1)) - set(numbers)) if numbers else []
    output = ROOT / 'data/locator' / kind
    output.mkdir(parents=True, exist_ok=True)
    (output / 'published-records.json').write_text(json.dumps(rows, ensure_ascii=False, indent=2) + '\n')
    (output / 'source.json').write_text(json.dumps(dict(
        source_name=title, source_url=BASE + file_name, facilities_page=BASE,
        published='2026-09-30', extracted=__import__('datetime').date.today().isoformat(),
        sha256=hashlib.sha256(path.read_bytes()).hexdigest(), pages=pages, count=len(rows),
        numbering_gaps=gaps, unparsed_rows=odd, headings=headings,
        license_note='Official Philippine government directory; no explicit open-data license stated. Factual facility fields transcribed; facility heads are not kept; the PDF is not redistributed.',
    ), ensure_ascii=False, indent=2) + '\n')
    print(f'{kind}: {len(rows)} records, {len(gaps)} numbering gaps, {len(odd)} unparsed rows')


if __name__ == '__main__':
    main()
