"""Flavor-building steps, batches (EN + TL side by side). Same rules as flavor_steps.py (William, Dec 23 2026).
Reads gen/flavor/*.txt, writes recipes/<slug>.json and tl/<slug>.json (node pairs). Runs once per recipe (steps_v).
Format, one item per line, "English ~ Tagalog":
  @slug prep cook      start a recipe (minutes)
  M ...                mise line (any M replaces the whole mise list; "M =0" keeps old line 0)
  S title              new step, then d (do) c (look for) w (why this builds flavor) h (chef) k (kidney)
  =n                   keep old step n, then overrides (t d c w h k), "+ ..." adds a sentence to d, "-c" drops a field
  P                    keep the old plate step (the last one); overrides allowed
  N ...                chef note      F ...  flavor name      L ...  flavor layer      Y n ...  replace why[n]
Check only: python3 gen/flavor_batches.py --check"""
import glob, json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); K = os.path.dirname(H)
KEY = dict(t='t', d='d', c='cue', w='flavor', h='chef', k='kidney')
NUM = re.compile(r'\d+(?:[.,]\d+)*|[¼½¾⅓⅔⅛⅜⅙⅞⅕]')
def main():
    check = '--check' in sys.argv; err = []; n = 0
    for f in sorted(glob.glob(H + '/flavor/*.txt')):
        for blk in re.split(r'^@', open(f, encoding='utf-8').read(), flags=re.M)[1:]:
            L = [x.rstrip() for x in blk.split('\n') if x.strip()]
            slug, prep, cook = L[0].split(); rp = f'{K}/recipes/{slug}.json'; tp = f'{K}/tl/{slug}.json'
            if not os.path.exists(rp): err.append(f'{slug}: no such recipe'); continue
            r = json.load(open(rp, encoding='utf-8')); tl = json.load(open(tp, encoding='utf-8'))
            if r.get('steps_v') and not check: continue
            if r.get('steps_v'): continue
            old = r['steps']; node = tl.setdefault('node', {}); steps = []; mise = []; layers = []; cur = None; plate = False
            def two(s, ln):
                p = s.split(' ~ ')
                if len(p) != 2: err.append(f'{slug}: no single ~ in: {ln[:70]}'); return s, s
                a, b = p[0].strip(), p[1].strip()
                if sorted(NUM.findall(a)) != sorted(NUM.findall(b)): err.append(f'{slug}: numbers differ: {a[:60]} | {b[:60]} {sorted(NUM.findall(a))} {sorted(NUM.findall(b))}')
                node[a] = b; return a, b
            try:
              for ln in L[1:]:
                c, s = ln[0], ln[1:].strip()
                if c == 'M':
                    if re.match(r'=\d+$', s): mise.append(r['mise'][int(s[1:])])
                    else: mise.append(two(s, ln)[0])
                elif c == 'S': cur = {'t': two(s, ln)[0]}; steps.append(cur)
                elif c == '=': cur = dict(old[int(s)]); steps.append(cur)
                elif c == 'P': cur = dict(old[-1]); steps.append(cur); plate = True
                elif c == '+':
                    a, b = two(s, ln); o = cur['d']; cur['d'] = o + ' ' + a
                    if o not in node: err.append(f'{slug}: no TL for kept step: {o[:60]}')
                    node[cur['d']] = node.get(o, o) + ' ' + b
                elif c == '-': cur.pop(KEY[s], None)
                elif c in KEY: cur[KEY[c]] = two(s, ln)[0]
                elif c == 'N': r['chef_note'] = two(s, ln)[0]
                elif c == 'F': r['flavor']['name'] = two(s, ln)[0]
                elif c == 'L': layers.append(two(s, ln)[0])
                elif c == 'Y': i, s2 = s.split(' ', 1); r['why'][int(i)] = two(s2, ln)[0]
                else: err.append(f'{slug}: bad line {ln[:60]}')
            except Exception as e: err.append(f'{slug}: {e!r} at {ln[:60]}')
            if mise: r['mise'] = mise
            if layers: r['flavor']['layers'] = layers
            if any('late' in x['t'] or x['t'].startswith('Serve') or 'serve' in x['t'] for x in old[-1:]) and not plate: err.append(f'{slug}: plate step missing')
            for x in steps:
                if not x.get('d'): err.append(f'{slug}: step without d: {x["t"]}')
            k0 = [x['kidney'] for x in old if x.get('kidney')]; k1 = ' '.join(x.get('kidney', '') for x in steps)
            for x in k0:
                if x not in k1: err.append(f'{slug}: KIDNEY NOTE changed: {x[:80]}')
            if sum(1 for x in steps if x.get('flavor')) < 3: err.append(f'{slug}: under 3 flavor notes')
            r['steps'] = steps; r['time'] = dict(r['time'], prep=int(prep), cook=int(cook)); r['steps_v'] = 1; n += 1
            if not check:
                json.dump(r, open(rp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); json.dump(tl, open(tp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(n, 'recipes', 'checked' if check else 'written'); print('\n'.join(err)); return 1 if err else 0
if __name__ == '__main__': sys.exit(main())
