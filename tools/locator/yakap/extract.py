#!/usr/bin/env python3.13
"""Extract the official ruled PDF tables; requires pdfplumber. Never retain emails/mobile numbers."""
import argparse, collections, hashlib, json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
URL = 'https://www.philhealth.gov.ph/partners/providers/facilities/accredited/YAKAP.pdf'

def clean(value):
    return ' '.join((value or '').split()) or None

def office_phone(value):
    # The source does not identify mobile subscribers. Retain only clearly formatted
    # Philippine geographic landlines (02 / 03x–08x); never ambiguous bare numbers.
    kept = []
    for part in re.split(r'\s*[/;]\s*', value or ''):
        digits = re.sub(r'\D', '', part)
        if re.match(r'^0[2-8]', digits) and 9 <= len(digits) <= 11:
            kept.append(clean(part))
    return ' / '.join(kept) or None

def main():
    import pdfplumber
    ap = argparse.ArgumentParser(); ap.add_argument('pdf', type=Path); args = ap.parse_args()
    records=[]; region=province=None; headers=[]
    previous=ROOT/'data/locator/yakap/records.json'
    old=json.loads(previous.read_text()) if previous.exists() else []
    identities=collections.defaultdict(list)
    for record in old:identities[tuple(record[k] for k in ('n','a','c','p'))].append(record['id'])
    next_id=max((int(r['id'].split('-')[1]) for r in old),default=0)+1
    with pdfplumber.open(args.pdf) as doc:
        for page_no,page in enumerate(doc.pages,1):
            tables=page.extract_tables()
            assert len(tables)==1, (page_no,len(tables))
            for row in tables[0]:
                first=clean(row[0])
                if not first or first=='NAME OF HEALTH FACILITY': continue
                if first.isdigit():
                    assert len(row)==8, (page_no,row)
                    no,name,phone,_email,address,city,expires,sector=map(clean,row)
                    key=(name,address,city,province)
                    if identities[key]:stable_id=identities[key].pop(0)
                    else:stable_id=f'yk-{next_id:04d}';next_id+=1
                    records.append(dict(id=stable_id,source_number=int(no), n=name,a=address,c=city,p=province,r=region,
                        x=None,y=None,pr=None,type='yakap',category=None,sector=sector,
                        phone=office_phone(phone),email=None,accredited_until=expires,source_page=page_no))
                else:
                    assert all(not clean(x) for x in row[1:]), (page_no,row)
                    headers.append(first)
                    if 'REGION' in first: region=first;province=None
                    else: province=first
            print(f'Extracted page {page_no}/{len(doc.pages)}',flush=True) if page_no%25==0 else None
    assert [r['source_number'] for r in records]==list(range(1,len(records)+1))
    assert len({r['id'] for r in records})==len(records)
    assert all(r['n'] and r['c'] and r['p'] and r['r'] and r['sector'] in ('G','P') for r in records)
    out=ROOT/'data/locator/yakap'
    (out/'records.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
    (out/'source.json').write_text(json.dumps(dict(url=URL,sha256=hashlib.sha256(args.pdf.read_bytes()).hexdigest(),
       published='2026-09-30',extracted='2026-12-03',pages=len(doc.pages),count=len(records),headings=headers),indent=2)+'\n')
    print('Total',len(records))
if __name__=='__main__': main()
