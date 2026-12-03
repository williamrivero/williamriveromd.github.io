#!/usr/bin/env python3
"""Emit additive per-type kidney payloads; never rewrites the legacy FDC/UI contract."""
import hashlib
import json
from pathlib import Path
from compact import encode

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'kidney-care/data'


def build():
    files = list(OUT.glob('fdc.*.json'))
    assert len(files) == 1, 'Expected one current FDC input'
    data = json.loads(files[0].read_text())
    payloads = {}
    layers = {}
    for kind in ('hd', 'pd', 'kt'):
        c = data['c'] if kind == 'hd' else []
        z = [] if kind == 'hd' else [r for r in data['z'] if any(p == 'pd' if kind == 'pd' else p.startswith('kt') for p in r['zp'])]
        # Keep every existing field and the c/z shape; type activation is a UI-owner task.
        payload = dict(meta=data['meta'], c=c, z=z)
        name = f'kidney-{kind}.{hashlib.sha256(encode(payload)).hexdigest()[:10]}.json'
        payloads[name] = payload
        layers[kind] = dict(file=name, records=len(c)+len(z))
    manifest = dict(v=1, source=files[0].name, layers=layers,
                    note='Per-type source records overlap; do not sum as unique facilities.')
    payloads['kidney-lazy-manifest.json'] = manifest
    return payloads


def main():
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    for name,payload in build().items():
        path=OUT/name
        if args.check:
            assert path.exists() and path.read_bytes()==encode(payload), f'Stale: {path}'
        else:
            path.write_bytes(encode(payload))
    print('Kidney lazy companions: current' if args.check else 'Kidney lazy companions: emitted (UI not wired)')

if __name__=='__main__':main()
