#!/usr/bin/env python3.13
"""Reproduce the manually reviewed factual pilot extract; no network requests."""
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
DATA=ROOT/'data/locator/assist-local'
sources={r['id']:r for r in json.loads((DATA/'sources.json').read_text())}
lgus={r['psgc']:r for r in json.loads((DATA/'lgus.json').read_text())}
records=[]
def add(id,psgc,sub,name,source,*,address=None,phone=None,hours=None,service=None,verified=False,location_source=None,note=None,elig=None):
 lgu=lgus[psgc]
 records.append(dict(id=id,n=name,a=address,c=lgu['lgu'],p=lgu['province'],r=lgu['region'],x=None,y=None,pr=None,
  sub=sub,office=name,elig=elig or lgu['lgu'],svc='published' if service else 'unconfirmed',svc_url=sources[service]['url'] if service else None,
  loc_verified=verified,phone=phone,hours=hours,psgc=psgc,source_url=sources[source]['url'],published=sources[source]['published'],
  location_source_url=sources[location_source or source]['url'] if verified else None,note=note))
add('al-0001','1381300000','cswdo','Social Services Development Department','qc',
 address='2nd Floor SSDD Civic Center E, Quezon City Hall Compound',phone='8988-4242 local 8178',
 hours=None,service='qc',verified=True,note='Public Assistance Division medical-assistance desk. General department hours are published separately; desk hours not separately stated.')
add('al-0002','0301403000','cswdo','City Social Welfare and Development Office','baliwag',
 address='2nd Floor, Social Protection Building, City Government Compound, B.S Aquino Ave., Bagong Nayon Baliwag City, Bulacan',
 hours='Monday - Thursday: 7:00 AM - 6:00 PM',service='baliwag',verified=True)
add('al-0003','1381200000','cswdo','City Social Welfare and Development Office (CSWDO)','pasig_cswdo',
 address='Bahay Aruga, Old Pasig City Hall Compound',phone='8-641-1936',service='pasig_cswdo',verified=True,location_source='pasig_directory',
 note='Medical-related social case study report/referral service; does not establish a cash grant. Office address verified in the official directory via web text retrieval; direct checksum request failed certificate validation and was not weakened.')
add('al-0004','1381200000','mayor','Pasig City Social Welfare Assistance Center','pasig_mayor',service='pasig_mayor',
 note='Mayor-authorized assistance center. Application desk location is not verified; lookup only. Do not substitute temporary city hall or an old SWAC address.')
add('al-0005','0305416000','cswdo','City Social Welfare and Development Office','sanfernando_office',service='sanfernando_charter',
 note='Medical-assistance intake and E-AICS social case study services are published in the 2026 charter. No office-specific street address verified; lookup only.')
add('al-0006','0301410000','cswdo','Office of the City Social Welfare and Development Officer (OCSWDO)','malolos',service='malolos',
 note='Charter publishes medical-assistance assessment and social case study processing. No application-office location verified; lookup only.')
add('al-0007','0301408000','cswdo','MUNICIPAL SOCIAL WELFARE AND DEVELOPMENT OFFICE','guiguinto',service='guiguinto',
 note='Official charter publishes medical/hospital referral processing, including dialysis documentation. No office-specific location verified; lookup only.')
add('al-0008','1380500000','cswdo','CITY SOCIAL WELFARE AND DEVELOPMENT DEPARTMENT','mandaluyong_services',
 address='GF BOC Building',phone='(02) 8532-5001 local 610; (02) 8532-4492 / 8531-0194; (02) 8532-2224 / 8532-2332',
 service='mandaluyong_services',verified=True,
 note='Office-specific building is published. No precise office geocode; lookup only.')
add('al-0009','1380500000','mayor','Office of the Mayor','mandaluyong_mayor',service='mandaluyong_mayor',
 note='The official service table assigns medical assistance to the Office of the Mayor despite the page title. No actual receiving-desk location verified; lookup only.')
add('al-0010','0301420000','district','Congressional District Office','sjdm_district',
 address=None,elig='City of San Jose Del Monte Lone District',
 note='Existence and district-building opening described in indexed official LGU text. Direct page returned 403; stopped. Current application desk, contacts, hours and medical-assistance service remain unconfirmed; lookup only.')
# Reviewed against the official directory and 2025 charter's Bahay Aruga office.
# Reject the similarly named social facility on Molave Street (a different site).
geocodes=json.loads((DATA/'geocode-review.json').read_text())
hit=next(h for entry in geocodes for h in entry['results']
         if h.get('osm_type')=='way' and h.get('osm_id')==945508390)
row=next(r for r in records if r['id']=='al-0003')
row.update(x=round(float(hit['lon']),6),y=round(float(hit['lat']),6),pr='p',
           geocode_url='https://www.openstreetmap.org/way/945508390',
           geocode_note='Published CSWDO building, Bahay Aruga on Caruncho Avenue; building-level point, entrance not verified.')
(DATA/'records.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
print(f'{len(records)} reviewed local-office records')
