"""Hero tour geography, derived from the Finder's existing Philippine outline."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[2]

def markup():
    geo = json.loads((ROOT / 'data/locator/hero-philippines.json').read_text())
    geometry = geo.get('geometry', geo)
    rings = [ring for polygon in geometry['coordinates'] for ring in polygon]
    paths = []
    for ring in rings:
        points = []
        for lon, lat in ring:
            p = (round(80 + (lon - 116) * 26, 1), round(24 + (22 - lat) * 18, 1))
            if not points or abs(p[0]-points[-1][0])+abs(p[1]-points[-1][1]) > 1.2:
                points.append(p)
        if len(points) > 2:
            paths.append('M' + 'L'.join(f'{x},{y}' for x,y in points) + 'Z')
    land = ''.join(paths)
    return '''<section class="lc-flight" id="lc-flight" aria-label="Explore care connections">
<div class="lc-flight-heading"><span>CONNECT YOUR NEXT STEP</span><span class="lc-flight-count">Loading facilities…</span></div>
<label class="lc-flight-filter">Explore a service<select id="lc-flight-service"><option value="featured">All featured services</option><option value="">Current Finder filters</option></select></label><label class="lc-flight-filter lc-flight-picker">Jump to a place<select id="lc-flight-place"><option value="">Choose a featured place</option></select></label>
<div class="lc-flight-scene"><div class="lc-flight-map" aria-hidden="true"></div><svg viewBox="0 0 520 390" aria-hidden="true" focusable="false">
<defs><pattern id="lc-flight-grid" width="26" height="26" patternUnits="userSpaceOnUse"><path d="M26 0H0V26" fill="none" stroke="#97d9cc" stroke-opacity=".09"/></pattern></defs>
<rect width="520" height="390" fill="url(#lc-flight-grid)"/>
<path class="lc-flight-land" d="''' + land + '''"/>
<text x="55" y="95" class="lc-flight-water">PHILIPPINES</text>
<text x="378" y="310" class="lc-flight-water">Explore care</text>
<g class="lc-flight-pins"></g><path class="lc-flight-route" d="M260 195L260 195"/>
<circle class="lc-flight-destination" r="7" cx="260" cy="195" hidden/>
<g class="lc-flight-person" hidden><path d="M0 3C-4-3-15-12-15-23a15 15 0 1 1 30 0C15-12 4-3 0 3Z" fill="#f1d28b" stroke="#fff5d8" stroke-width="1.5"/><circle cy="-27" r="4" fill="#143b42"/><path d="M-7-16c0-9 14-9 14 0Z" fill="#143b42"/></g>
</svg><span class="lc-flight-map-label">Tilted map · 3D where mapped</span><span class="lc-flight-credit">© OpenStreetMap contributors · Protomaps / OpenFreeMap</span></div>
<div class="lc-flight-card"><p class="lc-flight-service-name">Your next stop</p><h2>Explore facilities across the Philippines.</h2><p class="lc-flight-location">The tour follows your Finder filters.</p><div class="lc-flight-capability"><strong>Find the care you need.</strong><p>Follow the connections between facilities and the services you need.</p></div><button type="button" class="lc-flight-open" disabled>Open facility</button></div>
<label class="lc-flight-cycle-label"><input type="checkbox" class="lc-flight-cycle" checked> Cycle services</label><div class="lc-flight-controls"><button type="button" class="lc-flight-pause" aria-pressed="false">Pause tour</button><button type="button" class="lc-flight-next" disabled>Next facility</button></div>
<p class="lc-flight-note">Illustrative connections, not travel routes. Locations may be approximate. Confirm care directly.</p>
<noscript><p>Use the Finder below to explore facilities.</p></noscript></section><script id="lc-flight-featured" type="application/json">''' + json.dumps(featured_stops(),ensure_ascii=False,separators=(',',':')).replace('</','<\\/') + '</script>'


def featured_stops():
    """Only existing directory records; never invent a location or service."""
    data = ROOT / 'kidney-care/data'
    hospitals = json.loads(next(data.glob('hospital-inquiries.*.json')).read_text())['records']
    fdc = json.loads(next(data.glob('fdc.*.json')).read_text())
    kidney = fdc.get('c', []) + fdc.get('z', [])
    def find_detail(kind, identity):
        for file in sorted((data / kind).glob(f'{kind}-detail-*.json')):
            for row in json.loads(file.read_text()).get('records', []):
                if row.get('id') == identity:
                    return row
        raise ValueError(f'Missing featured record: {identity}')
    def stop(row, name, kind, location, feature):
        return dict(id=row['id'],name=name,kind=kind,x=row['x'],y=row['y'],precise=(row.get('q') in ('facility','building') or row.get('precision') in ('facility','building')),location=location,service={'hospitals':'Hospital services','blood':'Blood services','laboratories':'Clinical laboratories','hd':'Hemodialysis center'}[kind],feature=feature)
    plans = [
        ('nhfr-DOH000000000002997','University of Santo Tomas Hospital','Sampaloc, Manila'),
        ('nhfr-DOH000000000000275','Southern Philippines Medical Center','Davao City'),
        ('nhfr-DOH000000000002257','Chong Hua Hospital','Cebu City'),
        ('nhfr-DOH000000000003522',"St. Luke’s Medical Center – Quezon City",'Quezon City'),
        ('nhfr-DOH000000000005032','UP–Philippine General Hospital','Ermita, Manila'),
        ('nhfr-DOH000000000006688','Central Luzon Doctors’ Hospital','Tarlac City'),
        ('nhfr-DOH000000000000274','Baguio General Hospital and Medical Center','Baguio City'),
        ('nhfr-DOH000000000000637','Makati Medical Center','Makati City'),
        ('nhfr-DOH000000000002172','Perpetual Succour Hospital','Cebu City')]
    result = []
    for i,(identity,name,location) in enumerate(plans):
        row=next(r for r in hospitals if r['id']==identity)
        # Prefer an existing facility-level kidney record for the same named campus.
        exact=next((r for r in kidney if r.get('q') in ('facility','building') and r['n'].casefold()==row['n'].casefold()),None)
        if exact: row=exact
        result.append(stop(row,name,'hospitals',location,i%6))
    for identity,name,location in [('42c3ed3a','St. John Biocare – Quezon Avenue','1198 Quezon Avenue, Quezon City'),('7b7acdaf','St. Josef Renal Care – Marilao','Patubig, Marilao, Bulacan'),('2bdd186b','Core Renal Center – Makati','M. Santillan Street, Makati'),('4137b38a','B. Braun Avitum – Baguio','Baguio City'),('adf9bf20','Metro Cebu Kidney Dialysis Center','Cebu City')]:
        row=next(r for r in kidney if r['id']==identity)
        result.append(stop(row,name,'hd',location,10))
    for identity,name,location in [('nhfr-DOH000000000044554','Philippine Red Cross – Rizal Chapter','Kapitolyo, Pasig'),('nhfr-DOH000000000044553','Philippine Red Cross – National Blood Center','Port Area, Manila'),('nhfr-DOH000000000044545','Philippine Red Cross – Baguio Blood Center','Baguio City'),('nhfr-DOH000000000051015','Philippine Red Cross – Makati Branch','Makati City'),('nhfr-DOH000000000044572','Philippine Red Cross – Davao City Chapter','Davao City')]:
        result.append(stop(find_detail('blood',identity),name,'blood',location,6))
    manifest=json.loads((data/'financial-assistance/manifest.json').read_text())
    offices={f['properties']['id']:f for shard in manifest['shards'] for f in json.loads((data/'financial-assistance'/shard['file']).read_text())['features']}
    for identity in ['dswd-1','dswd-5','dswd-3','pcso-3','malasakit-25']:
        office=offices[identity];props=office['properties']
        name=props['name'] if props['type']!='malasakit' else 'Malasakit Center – '+props['name']
        result.append(dict(id=identity,name=name,kind='assist-local',service='Financial assistance',location=props['address'],x=office['geometry']['coordinates'][0],y=office['geometry']['coordinates'][1],precise=False,feature=7,office=office))
    result.append(stop(find_detail('laboratories','nhfr-DOH000000000043351'),'Hi-Precision Diagnostics – Pioneer','laboratories','Pioneer Centre, Pasig',8))
    result.append(stop(find_detail('laboratories','nhfr-DOH000000000053945'),'Singapore Diagnostics – Pearl Drive','laboratories','Cyber Omega Building, Ortigas, Pasig',9))
    for identity,name,location in [('nhfr-DOH000000000043431','Hi-Precision Diagnostics – Cebu','J. Llorente Street, Cebu City'),('nhfr-DOH000000000046803','Singapore Diagnostics – Baguio','Session Road, Baguio City'),('nhfr-DOH000000000041747','Hi-Precision Diagnostics – Davao','Davao City')]:
        result.append(stop(find_detail('laboratories',identity),name,'laboratories',location,8))
    assert all(isinstance(s['x'],(int,float)) and isinstance(s['y'],(int,float)) for s in result)
    return result
