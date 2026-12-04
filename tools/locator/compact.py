"""Shared deterministic activation payload and content-addressed detail shards."""
from collections import Counter
import gzip
import hashlib
import json
import re

def encode(value):
    return (json.dumps(value, ensure_ascii=False, separators=(',', ':'))+'\n').encode()

def shard_id(identity):
    value = 2166136261
    for char in identity:
        value = ((value ^ ord(char)) * 16777619) & 0xffffffff
    return value % 64

def outputs(kind, records, meta):
    from phone_normalize import enrich
    for record in records: enrich(record)
    strings = sorted({r[k] for r in records for k in ('c','p','r') if r[k] is not None})
    lookup = {v:i for i,v in enumerate(strings)}
    shards = [[] for _ in range(64)]
    rows = []
    for r in records:
        row = [r['id'],r['n'],lookup.get(r['c']),lookup.get(r['p']),lookup.get(r['r']),
               (r['x'] if r.get('precision') == 'barangay' else round(r['x'],5)) if r['x'] is not None else None,
               (r['y'] if r.get('precision') == 'barangay' else round(r['y'],5)) if r['y'] is not None else None,r['pr']]
        # Activation rows carry validated dial targets, including mobiles, so Call
        # works before the formatter/detail chunks. Full records retain originals.
        sources = [r.get('phone') or ''] + [t[0] for t in r.get('t', []) if t]
        if (r.get('public_contact_source_url') and r.get('public_contact_source_name')
                and not re.search(r'google|maps\.app|goo\.gl', r['public_contact_source_url'] + r['public_contact_source_name'], re.I)):
            sources.append(r.get('public_phone') or '')
        quick = [m['tel'] for m in r.get('phone_migrations', [])] + [
            v['phone_tel'] for v in r.get('phone_overrides', [])
            if re.fullmatch(r'\+63\d{9,10}', v.get('phone_tel') or '')
            and v.get('original') and any(v['original'] in raw for raw in sources)]
        if quick: row.append(' / '.join(dict.fromkeys(quick)))
        if r.get('source_kind'):
            if len(row) == 8: row.append(None)
            row.append({k:r[k] for k in ('precision','label','source_kind','checked','source','attribution') if k in r})
        if r.get("facility_id"):
            while len(row) < 10: row.append(None)
            row.append({k:r[k] for k in ("facility_id","types","record_ids")})
        if r.get("barangay") or r.get("nhfr_code") or r.get("source_kind") == "prc" or r.get("phone_migrations"):
            while len(row) < 12: row.append(None)
            row[11] = {k:r.get(k) for k in ("display_name","barangay","zip","old_names","type","precision","label")}
            if r.get("phone_migrations"): row[11]["phone_migrations"] = r["phone_migrations"]
        rows.append(row)
        shards[shard_id(r['id'])].append(r)
    result = {}
    files = []
    for i, shard in enumerate(shards):
        payload = {'records':shard}
        name = f'{kind}-detail-{i:02d}.{hashlib.sha256(encode(payload)).hexdigest()[:10]}.json'
        files.append(name)
        result[name] = payload
    regions = {k:[] for k in ('NCR','Luzon','Visayas','Mindanao')}
    for r, row in zip(records, rows):
        region = r['r'].upper()
        group = ('NCR' if 'CAPITAL' in region and r['p'].upper() != 'RIZAL' else 'Mindanao' if re.search(r'CARAGA|IX|XIII|XII|XI|REGION X\b|BARMM|ARMM|BANGSAMORO', region) else 'Visayas' if re.search(r'VI|VII|VIII|NEGROS', region) else 'Luzon')
        regions[group].append(row)
    parts = {}
    for group, entries in regions.items():
        payload = dict(v=1,type=kind,strings=strings,records=entries)
        name = f'{kind}-compact-{group}.{hashlib.sha256(encode(payload)).hexdigest()[:10]}.json'
        result[name] = payload
        parts[group] = name
    counts = dict(records=len(records), by_region=dict(sorted(Counter(r['r'] for r in records).items())),
                  by_activation_region={group:len(entries) for group,entries in regions.items()})
    result[kind+'-compact.json'] = dict(v=1, type=kind, meta=meta, counts=counts, strings=strings, records=rows, details=files, regions=parts)
    result[kind+"-first.json"] = dict(v=1,type=kind,meta=meta,counts=counts,details=files,regions=parts)
    return result

def report(name, payload):
    raw = encode(payload)
    print(f'{name}: {len(raw):,} raw; {len(gzip.compress(raw,mtime=0)):,} gzip bytes')


def obsolete(output, names, kind):
    """Only this builder's content-addressed region/detail files are prunable."""
    # An existing HTML preview can still reference a fingerprinted first manifest.
    # Preserve its content-addressed dependencies until the page owner refreshes
    # that manifest; pruning them here breaks concurrent UI work.
    reachable = set()
    for manifest in output.glob(kind+'-first.*.json'):
        data = json.loads(manifest.read_text())
        reachable.update(data.get('details', []))
        reachable.update(data.get('regions', {}).values())
    return [p for pattern in (kind+'-detail-??.??????????.json', kind+'-compact-*.??????????.json')
            for p in output.glob(pattern) if p.name not in names and p.name not in reachable]
