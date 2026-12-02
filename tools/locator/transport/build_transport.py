#!/usr/bin/env python3
"""Extract explicit OSM transport points; build clustered tiles and proximity at build time.
Run with work/transport/venv/bin/python. Requires osmium and tippecanoe.
No geocoding, route inference, or browser spatial calculations.
"""
import argparse
from collections import Counter
import hashlib
import json
import math
from pathlib import Path
import subprocess
import osmium

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / 'kidney-centers/data/transport'
WORK = ROOT / 'work/transport'
SOURCE = 'https://download.geofabrik.de/asia/philippines-latest.osm.pbf'
LABELS = {'bus': 'Bus stop', 'terminal': 'Bus terminal/station', 'rail': 'Rail station',
          'ferry': 'Ferry terminal', 'jeepney': 'Jeepney/share taxi stop or terminal'}


def classify(tags, member=False):
    """Return only a mode explicitly stated by tags or stop membership."""
    if not tags and not member:
        return None
    t = dict(tags)
    if t.get('disused') == 'yes' or t.get('abandoned') == 'yes' or t.get('proposed') == 'yes':
        return None
    stop = (t.get('highway') == 'bus_stop' or t.get('public_transport') in ('platform', 'stop_position', 'station')
            or t.get('amenity') == 'bus_station')
    jeepney = any(k in ('jeepney', 'share_taxi') and v in ('yes', 'designated', 'terminal', 'stop')
                  or k in ('amenity', 'highway') and v in ('jeepney_station', 'jeepney_stop', 'share_taxi')
                  for k, v in t.items())
    if member or jeepney and (stop or t.get('amenity') in ('jeepney_station', 'share_taxi')
                              or t.get('highway') == 'jeepney_stop' or t.get('jeepney') in ('terminal', 'stop')):
        return 'jeepney'
    if t.get('amenity') == 'ferry_terminal':
        return 'ferry'
    if t.get('railway') in ('station', 'halt') or (t.get('public_transport') == 'station'
            and any(t.get(k) == 'yes' for k in ('train', 'light_rail', 'subway'))):
        return 'rail'
    if t.get('amenity') == 'bus_station':
        return 'terminal'
    if t.get('highway') == 'bus_stop' or t.get('public_transport') == 'platform' and t.get('bus') == 'yes':
        return 'bus'
    return None


class Routes(osmium.SimpleHandler):
    def __init__(self):
        super().__init__()
        self.stops = set()
        self.relations = {}

    def relation(self, r):
        if classify(r.tags):
            self.relations[r.id] = (dict(r.tags), [(m.type, m.ref) for m in r.members if m.type in ('n', 'w')])
        if r.tags.get('route') == 'share_taxi':
            for m in r.members:
                if m.role in ('stop', 'stop_entry_only', 'stop_exit_only', 'platform',
                              'platform_entry_only', 'platform_exit_only'):
                    self.stops.add((m.type, m.ref))


class Extract(osmium.SimpleHandler):
    def __init__(self, members, relations=None):
        super().__init__()
        self.members = members
        self.relations = relations or {}
        self.needed = {ref for _, refs in self.relations.values() for ref in refs}
        self.geometry = {}
        self.points = {}
        self.invalid = 0

    def add(self, kind, ident, tags, coordinates):
        mode = classify(tags, (kind, ident) in self.members)
        if not mode:
            return
        coords = list(coordinates)
        if not coords:
            self.invalid += 1
            return
        # Representative point of a mapped station footprint, not an inferred stop.
        x = (min(p[0] for p in coords) + max(p[0] for p in coords)) / 2
        y = (min(p[1] for p in coords) + max(p[1] for p in coords)) / 2
        self.points[f'{kind}{ident}'] = {'type': 'Feature', 'geometry': {'type': 'Point',
            'coordinates': [round(x, 6), round(y, 6)]}, 'properties': {
            'id': f'{kind}{ident}', 'type': mode, 'name': tags.get('name:en') or tags.get('name') or ''}}

    def node(self, n):
        if ('n', n.id) in self.needed and n.location.valid():
            self.geometry[('n', n.id)] = [(n.location.lon, n.location.lat)]
        if classify(n.tags, ('n', n.id) in self.members):
            self.add('n', n.id, n.tags, [(n.location.lon, n.location.lat)] if n.location.valid() else [])

    def way(self, w):
        if ('w', w.id) in self.needed:
            self.geometry[('w', w.id)] = [(n.lon, n.lat) for n in w.nodes if n.location.valid()]
        if classify(w.tags, ('w', w.id) in self.members):
            self.add('w', w.id, w.tags, [(n.lon, n.lat) for n in w.nodes if n.location.valid()])



def distance(a, b):
    x, y = map(math.radians, a)
    xx, yy = map(math.radians, b)
    h = math.sin((yy-y)/2)**2 + math.cos(y)*math.cos(yy)*math.sin((xx-x)/2)**2
    return 6371008.8 * 2 * math.asin(min(1, math.sqrt(h)))


def write_json(path, obj):
    raw = json.dumps(obj, ensure_ascii=False, separators=(',', ':')).encode()
    path.write_bytes(raw)
    return hashlib.sha256(raw).hexdigest()[:12]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('extract', type=Path)
    parser.add_argument('--centers', type=Path)
    parser.add_argument('--reuse-points', action='store_true', help='Rebuild proximity/tiles from cached extraction')
    args = parser.parse_args()
    WORK.mkdir(parents=True, exist_ok=True)
    OUT.mkdir(parents=True, exist_ok=True)
    with osmium.io.Reader(str(args.extract)) as reader:
        snapshot = reader.header().get('osmosis_replication_timestamp')
    if not snapshot:
        raise SystemExit('Extract header has no replication timestamp; do not substitute download date')
    date = snapshot[:10]
    print("Extract snapshot:", snapshot, flush=True)
    cache = WORK / f'points-{date}.geojson'
    if args.reuse_points:
        features = json.loads(cache.read_text())['features']
        invalid = 0
    else:
        print("Reading explicit share taxi stop membership and station relations…", flush=True)
        routes = Routes()
        routes.apply_file(str(args.extract))
        print("Extracting mapped transport points…", flush=True)
        handler = Extract(routes.stops, routes.relations)
        # Native tag filtering runs after libosmium's location index. This keeps
        # ordinary map nodes out of Python without losing way coordinates.
        tags = [('highway', 'bus_stop'), ('highway', 'jeepney_stop'),
                ('public_transport', 'platform'), ('public_transport', 'station'),
                ('public_transport', 'stop_position'), ('amenity', 'bus_station'),
                ('amenity', 'ferry_terminal'), ('amenity', 'jeepney_station'),
                ('amenity', 'share_taxi'), ('railway', 'station'), ('railway', 'halt')]
        tags += [(k, v) for k in ('jeepney', 'share_taxi') for v in ('yes', 'designated', 'terminal', 'stop')]
        handler.apply_file(str(args.extract), locations=True, idx='flex_mem',
                           filters=[osmium.filter.TagFilter(*tags)])
        # Stop-role members can be untagged. Fetch their exact IDs and the
        # members of explicitly tagged station relations in a second native pass.
        refs = handler.needed | routes.stops
        if refs:
            handler.apply_file(str(args.extract), locations=True, idx='flex_mem',
                               filters=[osmium.filter.IdFilter({ident for _, ident in refs})])
        for ident, (tags, refs) in routes.relations.items():
            if f'r{ident}' not in handler.points:
                handler.add('r', ident, tags, (p for ref in refs for p in handler.geometry.get(ref, [])))
        features = list(handler.points.values())
        invalid = handler.invalid
        write_json(cache, {'type': 'FeatureCollection', 'features': features})
    centers_path = args.centers or next((ROOT / 'kidney-centers/data').glob('fdc.*.json'))
    centers = json.loads(centers_path.read_text())
    nearby = {}
    for c in centers['c'] + centers.get('z', []):
        if c.get('q') not in ('facility', 'building'):
            continue
        matches = []
        for f in features:
            d = distance([c['x'], c['y']], f['geometry']['coordinates'])
            if d <= 1500:
                p = f['properties']
                matches.append((d, p['id'], p['name'], p['type']))
        nearby[c['id']] = [{'id': i, 'n': n, 't': t, 'm': round(d / 10) * 10}
                            for d, i, n, t in sorted(matches)[:5]]
    nearby_hash = write_json(WORK / 'nearby.json', {'snapshot': snapshot, 'centers': nearby})
    nearby_name = f'nearby.{nearby_hash}.json'
    (OUT / nearby_name).write_bytes((WORK / 'nearby.json').read_bytes())
    archive = f'transport-{date}.pmtiles'
    # Separate source layers preserve type in clusters. No dropping at high zoom.
    inputs = []
    for mode in LABELS:
        path = WORK / f'{mode}.geojson'
        write_json(path, {'type': 'FeatureCollection', 'features': [f for f in features if f['properties']['type'] == mode]})
        inputs.extend(['-L', f'{mode}:{path}'])
    subprocess.run(['tippecanoe', '-f', '-o', str(WORK / archive), '-Z', '0', '-z', '15', '-r1',
                    '--cluster-distance=24', '--cluster-maxzoom=13', '--no-feature-limit',
                    '--no-tile-size-limit',
                    *inputs], check=True)
    manifest = {'snapshot': snapshot, 'source': SOURCE, 'license': 'ODbL-1.0',
                'tiles': f'https://tiles.renalcarematters.com/{archive}', 'nearby': nearby_name,
                'counts': dict(Counter(f['properties']['type'] for f in features)),
                'precise_centers': len(nearby), 'centers_with_stops': sum(bool(v) for v in nearby.values()),
                'invalid_geometry': invalid, 'center_data': centers_path.name}
    write_json(OUT / 'manifest.json', manifest)
    print(json.dumps(manifest, indent=2))


if __name__ == '__main__':
    main()
