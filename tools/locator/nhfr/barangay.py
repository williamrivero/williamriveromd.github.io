"""Offline address fallback using the prepared COD-AB/PSGC land interior points."""
import re
from collections import defaultdict
from nhfr.overlay import better


def normalized(value):
 import unicodedata
 value=unicodedata.normalize('NFKD',str(value or '')).encode('ascii','ignore').decode().lower()
 return ' '.join(re.sub(r'[^a-z0-9]+',' ',value).split())


def approximate(record):
 precision=record.get('precision') or record.get('q') or record.get('pr')
 return not better(record) and (precision in ('a','approximate','municipality','city_center','town','town_center') or 'municipality land interior' in str(precision).lower())


class AddressCenters:
 def __init__(self,points,find,geometries):
  self.find=find;self.geometries=geometries;self.bycity=defaultdict(list)
  for p in points:self.bycity[p['adm3_pcode']].append(p)

 def resolve(self,r):
  from shapely.geometry import Point
  if not approximate(r) or r.get('x') is None or r.get('y') is None:return None
  municipality=self.find(r.get('c',r.get('m','')),r.get('p'),r.get('r'))
  if not municipality:return None
  props,geometry=municipality
  if not geometry.covers(Point(r['x'],r['y'])):return None
  address=normalized(r.get('a',r.get('s',r.get('address',''))))
  found=[]
  for p in self.bycity[props['adm3_pcode']]:
   name=normalized(p['adm4_name'])
   aliases={name,re.sub(r'\b(?:pob|poblacion)\b','',name).strip()}
   for alias in aliases:
    if not alias:continue
    if alias.isdigit() and not re.search(r'\b(?:barangay|brgy|bgy) '+alias+r'\b',address):continue
    if re.search(r'(?<!\w)'+re.escape(alias)+r'(?!\w)',address):found.append(p);break
  if len(found)!=1:return None
  p=found[0]
  if not p['inside_barangay'] or not geometry.covers(Point(p['x'],p['y'])):return None
  return dict(id=r['id'],type=r.get('type',r.get('types',['other'])[0]),city=r.get('c',r.get('m')),province=r.get('p'),barangay=p['adm4_name'],barangay_pcode=p['adm4_pcode'],old_x=r['x'],old_y=r['y'],old_precision=r.get('precision',r.get('q',r.get('pr'))),x=p['x'],y=p['y'],precision='barangay',label='Approximate: barangay center',method='Unique published address phrase within boundary-checked municipality')
