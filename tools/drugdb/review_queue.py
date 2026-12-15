"""Export a versioned review queue to stdout. Optional argument is a prior CSV."""
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

PILOT = 'apixaban metformin meropenem vancomycin insulin-glargine tacrolimus empagliflozin amlodipine-valsartan'.split()
ROLES = ['Pharmacy decision', 'Pharmacy reviewer', 'Pharmacy date',
         'Nephrology decision', 'Nephrology reviewer', 'Nephrology date', 'Issue or evidence link']


def main():
    previous = {}
    if len(sys.argv)>1:
        with open(sys.argv[1], encoding='utf-8-sig') as f:
            previous = {row['Drug']:row for row in csv.DictReader(f)}
    records = json.loads(Path('drugs/medication-review.json').read_text())['records']
    writer = csv.writer(sys.stdout)
    writer.writerow(['Drug','Page','Revision','Change','Summary source','Kidney source',*ROLES])
    for slug in PILOT + sorted(records.keys()-set(PILOT)):
        page = Path(f'drugs/{slug}.html').read_bytes()
        sections = re.findall(rb'<section class="dd-sec".*?</section>',page,re.S)
        if not sections:
            raise ValueError(f'Missing clinical sections for {slug}')
        digest = hashlib.sha256(b''.join(sections))
        digest.update(json.dumps(records[slug],sort_keys=True).encode())
        metadata = re.search(rb'data-clinical="([^"]*)"',page)
        digest.update(metadata[1])
        statuses = []
        for kind,field in [('summary','indications'),('renal','kidney')]:
            source = Path(f'data/drugs/{kind}/{slug}.json')
            doc = json.loads(source.read_text()) if source.exists() else {}
            digest.update(json.dumps(doc,sort_keys=True).encode())
            status = doc.get('review_status','no record')
            if records[slug].get(field) and status!='approved':
                raise ValueError(f'{slug} has {field} without an approved source')
            if "delegated" in str(doc.get("reviewed_by")).lower():
                status = "Delegated - clinician review pending"
            statuses.append(status)
        revision = digest.hexdigest()
        prior = previous.get(slug,{})
        same = prior.get('Revision') == revision
        decisions = [prior[k] for k in ROLES] if same else ['Pending','','','Pending','','','']
        writer.writerow([slug,'https://renalcarematters.com/drugs/'+slug,revision,
                         'Unchanged' if same else 'Changed' if prior else 'New',*statuses,*decisions])


if __name__ == '__main__':
    main()
