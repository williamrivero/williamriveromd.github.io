#!/usr/bin/env python3.13
"""One-shot source review: record checksums, never retain HTML/PDF snapshots.
No retries or alternate endpoints after an access denial. Not part of offline build.
"""
import concurrent.futures
import hashlib
import json
import re
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / 'data/locator/assist-local'
UA = 'KidneyCareFinder-SourceReview/1.0'
SOURCES = {
 'qc': 'https://quezoncity.gov.ph/departments/social-services-development-department/',
 'baliwag': 'https://www.baliwag.gov.ph/community/residents',
 'pasig_directory': 'https://pasigcity.gov.ph/about-pasig-city/directory',
 'pasig_services': 'https://pasigcity.gov.ph/services/social-development-sector/s/health',
 'pasig_cswdo': 'https://assets.pasigcity.gov.ph/storage/attachments/pasig_social_welfare_and_development_office/686b67911b50c1751869329Citizen_s%20Charter%20English.pdf',
 'pasig_mayor': 'https://assets.pasigcity.gov.ph/storage/attachments/office_of_the_city_mayor/686b1b4aac07e1751849802Citizen_s%20Charter%20English.pdf',
 'sanfernando_office': 'https://cityofsanfernando.gov.ph/city-social-welfare-and-development-office/',
 'sanfernando_charter': 'https://cityofsanfernando.gov.ph/wp-content/uploads/2026/04/CGSFP-CITIZENS-CHARTER-2026-1ST-EDITION.pdf',
 'malolos': 'https://maloloscity.gov.ph/citizen-charter-cswdo/',
 'mabalacat': 'https://mabalacatcity.gov.ph/wp-content/uploads/2025/06/MABALACAT-CITY-CITIZENS-CHARTER-2025-1st-Edition.pdf',
 'guiguinto': 'https://www.guiguinto.gov.ph/wp-content/uploads/2026/01/MSWD-CC-10-27-2025-2.pdf',
 'mandaluyong_services': 'https://mandaluyong.gov.ph/services/',
 'mandaluyong_mayor': 'https://mandaluyong.gov.ph/services/city-social-welfare-and-development-department/',
 'sjdm_district': 'https://csjdm.gov.ph/bagong-tayong-congressional-district-building-makikita-sa-new-government-center/',
}

def fetch(item):
 key,url=item
 row={'id':key,'url':url,'extracted':'2026-12-03','published':None,
      'license_note':'Official Philippine government factual office/service data; no explicit bulk-reuse license verified. URLs and SHA-256 only; no source snapshot redistributed.'}
 try:
  with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':UA}),timeout=45) as response:
   body=response.read();row.update(status=response.status,sha256=hashlib.sha256(body).hexdigest())
  # Print a small office-address context for manual fact checking, not personal contacts.
  if not body.startswith(b'%PDF'):
   text=re.sub('<[^>]*>', ' ',body.decode(errors='replace'));text=re.sub(r'\s+',' ',text)
   for term in ['Old City College','SOCIAL CASE STUDY','Social Case Study','Congressional District Building']:
    pos=text.find(term)
    if pos>=0:print(key,term,text[max(0,pos-100):pos+400],flush=True)
 except urllib.error.HTTPError as error:
  body=error.read();row.update(status=error.code,sha256=hashlib.sha256(body).hexdigest(),limitation='Access denied; stopped without retry or workaround.' if error.code in (401,403,429) else str(error))
 except Exception as error:row.update(status=None,limitation=str(error))
 return row

if __name__=='__main__':
 with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool: rows=list(pool.map(fetch,SOURCES.items()))
 rows.append({'id':'psgc','url':'https://psa.gov.ph/classification/psgc','status':403,'published':None,'extracted':'2026-12-03','sha256':None,'limitation':'Direct automated request returned 403. Stopped; pilot list uses existing PSGC-derived cache, not a new PSA download.','license_note':'PSA source list; cached factual LGU names/codes only.'})
 (DATA/'sources.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 print(json.dumps([{k:r.get(k) for k in ('id','status','limitation')} for r in rows],indent=2))
