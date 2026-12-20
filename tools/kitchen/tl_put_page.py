"""Add EN->TL pairs to a non-recipe page's memory: python3 tools/kitchen/tl_put_page.py <name|_common> < pairs.json"""
import json, os, re, sys
name = sys.argv[1]; T = json.load(sys.stdin)
NUM = re.compile(r'\d+(?:[.,]\d+)*')
bad = [k for k, v in T.items() if sorted(NUM.findall(k)) != sorted(NUM.findall(v))]
for k in bad: print('NUMBER MISMATCH:', k[:80], '=>', T[k][:80])
p = f'tools/kitchen/tl/pages/{name}.json'
d = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else {'name': name, 'node': {}}
d.setdefault('node', {}).update(T)
json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(name, len(T), 'pairs,', len(bad), 'number mismatches')
