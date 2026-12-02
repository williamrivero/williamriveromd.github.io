#!/usr/bin/env python3.13
"""Extract public facility fields from the linked PhilHealth PDF (pdfplumber required).

Usage: python3.13 extract.py /path/to/GAMOT.pdf
Source PDFs are not redistributed. The committed JSON is the build input.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
URL = 'https://www.philhealth.gov.ph/partners/providers/facilities/accredited/GAMOT.pdf'


def clean(value):
    return ' '.join((value or '').split()) or None


def office_phone(value):
    # TEL_NO does not distinguish staff mobiles from office mobiles. Keep only
    # explicitly area-coded Philippine fixed lines; discard ambiguous numbers.
    found = []
    for part in re.split(r'\s*[/;,]\s*', clean(value) or ''):
        digits = re.sub(r'\D', '', part)
        if re.match(r'^(?:0[2-8]\d{7,9}|632\d{7,8}|63[3-8]\d{8,9})$', digits):
            found.append(part)
    return ' / '.join(found) or None


def main():
    import pdfplumber
    path = Path(sys.argv[1])
    rows = []
    headings = []
    region = province = None
    with pdfplumber.open(path) as pdf:
        for page_number, page in enumerate(pdf.pages, 1):
            for table in page.extract_tables():
                for cells in table:
                    if cells[0] and cells[0].strip().isdigit():
                        assert len(cells) == 8, (page_number, cells)
                        number, name, phone, _email, address, city, expiry, sector = cells
                        rows.append(dict(source_row=int(number), source_page=page_number,
                                         n=clean(name), a=clean(address), c=clean(city),
                                         p=province, r=region, facility_type=None,
                                         phone=office_phone(phone), sector=clean(sector),
                                         accredited_until=clean(expiry)))
                    elif cells[0] and not any(cells[1:]):
                        heading = clean(cells[0])
                        headings.append([page_number, heading])
                        if 'REGION' in heading or heading in ('BARMM', 'ARMM', 'NCR'):
                            region, province = heading, None
                        else:
                            province = heading
            print(f'Extracted page {page_number}: {len(rows)} records', flush=True)
    assert [r['source_row'] for r in rows] == list(range(1, len(rows)+1))
    output = ROOT / 'data/locator/gamot'
    (output/'published-records.json').write_text(json.dumps(rows, ensure_ascii=False, indent=2)+'\n')
    (output/'source.json').write_text(json.dumps(dict(
        source_name='PhilHealth', source_url=URL,
        facilities_page='https://www.philhealth.gov.ph/partners/providers/facilities/accredited/',
        published='2026-09-30', extracted='2026-12-03',
        sha256=hashlib.sha256(path.read_bytes()).hexdigest(), pages=138,
        count=len(rows), headings=headings,
        license_note='Official Philippine government directory; no explicit open-data license stated. Factual facility fields transcribed; PDF, emails and mobile numbers are not redistributed.',
    ), ensure_ascii=False, indent=2)+'\n')


if __name__ == '__main__':
    main()
