"""One-time wording fixes after flavor_batches.py: set egg yolks everywhere, safe-temperature cues for chicken. Safe to re-run."""
import json, re
R = lambda s: f'tools/kitchen/recipes/{s}.json'
T = lambda s: f'tools/kitchen/tl/{s}.json'
def sub(slug, pairs):
    """pairs: (EN old part, EN new part, TL old part, TL new part), applied to every string but image_alt."""
    r, t = json.load(open(R(slug))), json.load(open(T(slug))); n = t['node']; hit = [0] * len(pairs)
    def w(o, k=''):
        if isinstance(o, str):
            if k == 'image_alt': return o
            new, tl = o, n.get(o)
            for i, (a, b, c, d) in enumerate(pairs):
                if a in new and b not in new:
                    new = new.replace(a, b); hit[i] += 1
                    if tl is not None:
                        assert c in tl, (slug, c, tl); tl = tl.replace(c, d)
            if new != o and tl is not None: n[new] = tl
            return new
        if isinstance(o, dict): return {k2: w(v, k2) for k2, v in o.items()}
        if isinstance(o, list): return [w(v, k) for v in o]
        return o
    r = w(r)
    for p, x in ((R(slug), r), (T(slug), t)): json.dump(x, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(slug, hit)
def cue(slug, title, en, tl):
    r, t = json.load(open(R(slug))), json.load(open(T(slug)))
    s = [x for x in r['steps'] if x['t'] == title]; assert len(s) == 1, (slug, title, [x['t'] for x in r['steps']]); s = s[0]
    if en in s.get('cue', ''): return
    old = s.get('cue'); new = (old.rstrip('.') + '. ' if old else '') + en
    t['node'][new] = ((t['node'][old].rstrip('.') + '. ') if old else '') + tl; s['cue'] = new
    for p, x in ((R(slug), r), (T(slug), t)): json.dump(x, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    sub('bibimbap-chicken', [('eggs, jammy boiled', 'eggs, hard-boiled', 'itlog, nilagang malapot ang pula', 'itlog, hard-boiled'),
        ('Simmer the eggs 7 minutes for a jammy center', 'Simmer the eggs 10 minutes until the yolk is set', 'nang 7 minuto para malapot ang gitna', 'nang 10 minuto hanggang buo ang pula')])
    sub('champorado-light', [('oft-boiled egg (boiled 7 minutes)', 'oft-boiled egg (boiled 10 minutes)', 'inilaga nang 7 minuto', 'inilaga nang 10 minuto'),
        ('A soft-boiled', 'A hard-boiled', 'Soft-boiled', 'Hard-boiled'), ('soft-boiled', 'hard-boiled', 'soft-boiled', 'hard-boiled')])
    sub('ensaladang-pako-itlog', [('soft-boiled 8 minutes', 'soft-boiled 10 minutes', 'nang 8 minuto', 'nang 10 minuto'), ('soft-boiled', 'hard-boiled', 'soft-boiled', 'hard-boiled')])
    sub('puto-maya-salabat', [('A soft-boiled egg', 'A hard-boiled egg', 'malasadong itlog', 'nilagang itlog'), ('eggs, soft-boiled', 'eggs, hard-boiled', 'malasado', 'hard-boiled')])
    sub('thai-basil-chicken-green-beans', [('get the classic crispy jammy boiled egg', 'get a boiled egg', 'May klasikong malasadong nilagang itlog', 'May nilagang itlog'),
        ('jammy boiled', 'hard-boiled', 'malasadong nilagang', 'nilagang')])
    sub('ensaladang-lato-tilapia', [('soft-boiled eggs', 'hard-boiled eggs', 'soft-boiled', 'hard-boiled')])
    for s in ('chicken-pastil', 'chicken-sopas', 'chicken-tamales-kapampangan'):
        sub(s, [('12 minutes', '12 minutes, until 74 °C inside', '12 minuto', '12 minuto, hanggang 74 °C ang loob')])
    sub('chicken-tinga-rice-tortilla', [('at a bare simmer', 'at a bare simmer, until 74 °C inside', '15 minuto', '15 minuto, hanggang 74 °C ang loob')])
    n = ('No pink left; 74 °C.', 'Wala nang pink; 74 °C.')
    cue('chicken-giniling-sayote', json.load(open(R('chicken-giniling-sayote')))['steps'][2]['t'], *n)
    cue('baked-ngohiong', 'Bake', 'No pink inside; 74 °C.', 'Walang pink sa loob; 74 °C.')
    cue('chicken-batchoy-style', 'Simmer the broth', 'Chicken 74 °C at the bone.', '74 °C ang manok sa tabi ng buto.')
    sub('ensaladang-ampalaya', [('Soft yolk coats', 'Egg yolk coats', 'Binabalutan', 'Binabalutan')])
    cue('baked-macaroni-light', json.load(open(R('baked-macaroni-light')))['steps'][1]['t'], *n)
