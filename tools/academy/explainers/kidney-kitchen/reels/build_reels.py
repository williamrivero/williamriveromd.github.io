"""Five food-first Kidney Kitchen Reels (Dec 22 2026): 9:16, about 20 s, Taglish voice (edge-tts fil-PH-BlessicaNeural),
big word-timed captions, a hook in the first 2 s, one idea each, one action at the end. Every number on screen and in the
voice is taken from the live Kitchen (recipe pages, Learn to cook lessons) or the made-up sample profile.
Usage: python3 build_reels.py OUT_DIR [reel ...]   (needs reel_cap.py screens in /tmp/kkr/img, ffmpeg, Pillow, edge-tts)"""
import asyncio, json, os, subprocess, sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, '../../../../..'))
OUT = sys.argv[1]; ONLY = sys.argv[2:]; os.makedirs(OUT, exist_ok=True)
SHOT = '/tmp/kkr/img'; WORK = '/tmp/kkr/work'; os.makedirs(WORK, exist_ok=True)
W, H, FPS = 1080, 1920, 30
FD = '/usr/share/fonts/opentype/inter/'
def font(w, s): return ImageFont.truetype(FD + {'black': 'Inter-Black.otf', 'xb': 'Inter-ExtraBold.otf', 'b': 'Inter-Bold.otf', 'sb': 'Inter-SemiBold.otf'}[w], s)
NAVY, TEAL, GOLD, YEL = (7, 27, 66), (0, 140, 130), (232, 207, 134), (255, 216, 77)
def P(slug): return f'{REPO}/images/kitchen/{slug}.webp' if slug.startswith('kkl-') else f'{REPO}/images/kitchen/kk-{slug}.webp'
URL = 'renalcarematters.com/kidney-kitchen'
EDU = 'Edukasyon, hindi reseta. Sundin ang doktor at dietitian mo.'
SAMPLE = 'Sample profile, gawa-gawa lang: babae, 58, CKD stage 4, may diabetes'
# Beat: say (spoken), cap (caption), vis ('photo:<slug>' | 'shot:<png>' | 'montage:<slug,...>'), hook, chip, note
REELS = {
 'bagoong': [
  dict(say='Love your bago-ong? Try this.', cap='Love your bagoong? Try this.', vis='photo:kare-kare', hook='Love your bagoong?\nTry this.'),
  dict(say='Isang kutsarang bago-ong alamang: seven hundred three milligrams na sodium.', cap='Isang kutsarang bagoong alamang: 703 mg na sodium.', vis='photo:kare-kare', chip='1 kutsara = 703 mg sodium'),
  dict(say='Try this instead: dried alamang. Ibabad, pakuluan, at itapon ang tubig.', cap='Try this instead: dried alamang. Ibabad, pakuluan, itapon ang tubig.', vis='photo:kkl-flavor-alamang', chip='Ibabad · pakuluan · itapon ang tubig'),
  dict(say='Igisa sa bawang, sibuyas at kamatis. Walang patis, walang asin.', cap='Igisa sa bawang, sibuyas at kamatis. Walang patis, walang asin.', vis='shot:bag-steps', chip='Walang patis, walang asin'),
  dict(say='Isang kutsara: mga seventy-five milligrams o mas kaunti pa. About ninety percent less sodium.', cap='Isang kutsara: mga 75 mg o mas kaunti pa. About 90% less sodium!', vis='photo:kare-kare', chip='≈90% less sodium'),
  dict(say='Isang kutsara lang kada kain. Bawal sa may allergy sa hipon.', cap='Isang kutsara lang kada kain. Bawal sa may allergy sa hipon.', vis='photo:kkl-flavor-alamang', chip='Bawal sa may shrimp allergy'),
  dict(say='I-save mo ito para sa susunod na kare-kare!', cap='I-save para sa susunod na kare-kare!', vis='end', cta='Flavor without the salt · Learn to cook'),
 ],
 'sinigang': [
  dict(say='May CKD ka? Puwede pa ang sinigang.', cap='May CKD ka? Puwede pa ang sinigang.', vis='photo:sinigang-isda', hook='May CKD ka?\nPuwede pa ang sinigang.'),
  dict(say='Pero bitawan ang sinigang mix. Maalat iyan.', cap='Pero bitawan ang sinigang mix. Maalat iyan.', vis='photo:sinigang-isda', chip='Walang sinigang mix'),
  dict(say='Sariwang sampalok ang pampaasim.', cap='Sariwang sampalok ang pampaasim.', vis='shot:sin-why', chip='Sariwang sampalok'),
  dict(say='Timbangin ang gulay. Mga isandaang gramo lang kada plato.', cap='Timbangin ang gulay: mga 100 g lang kada plato.', vis='photo:sinigang-isda', chip='≈100 g gulay kada plato'),
  dict(say='Naka-dialysis ka? Dalawa hanggang tatlong kutsara lang ng sabaw.', cap='Naka-dialysis ka? 2 hanggang 3 kutsara lang ng sabaw.', vis='shot:sin-fluid', chip='Dialysis: 2–3 kutsara ng sabaw'),
  dict(say='Libre ang buong recipe sa Kidney Kitchen.', cap='Libre ang buong recipe sa Kidney Kitchen.', vis='photo:sinigang-isda'),
  dict(say='I-save mo ito para sa susunod na sinigang.', cap='I-save mo ito para sa susunod na sinigang!', vis='end', cta='I-save para sa susunod na sinigang'),
 ],
 'patis': [
  dict(say='Isang kutsarang patis: one thousand four hundred thirteen milligrams na sodium.', cap='Isang kutsarang patis: 1,413 mg na sodium.', vis='photo:tinola', hook='1 kutsarang patis\n= 1,413 mg sodium'),
  dict(say='Seventy-one percent na iyan ng two thousand milligrams na limit sa isang araw.', cap='71% na iyan ng 2,000 mg na limit sa isang araw.', vis='photo:tinola', chip='71% ng 2,000 mg/araw · KDIGO 2024'),
  dict(say='Kaya lilipat ka na lang sa low-sodium na toyo? Teka muna.', cap='Kaya lilipat ka na lang sa low-sodium na toyo? Teka muna.', vis='photo:basil-chicken'),
  dict(say='Isang klase ng reduced-sodium na toyo, halos pitong beses ang potassium.', cap='Isang klase ng reduced-sodium na toyo: halos 7× ang potassium.', vis='shot:salt-warn', chip='≈7× ang potassium'),
  dict(say='Basahin ang label. Kapag may potassium chloride, tanungin muna ang doktor mo.', cap='Basahin ang label. May "potassium chloride"? Tanungin muna ang doktor mo.', vis='shot:salt-warn'),
  dict(say='At sukatin sa kutsarita, hindi diretso sa kaldero.', cap='At sukatin sa kutsarita, hindi diretso sa kaldero.', vis='photo:sinigang-isda', chip='Sukatin muna'),
  dict(say='I-share mo ito sa nagluluto sa inyong bahay.', cap='I-share sa nagluluto sa inyong bahay!', vis='end', cta='Flavor without the salt · Learn to cook'),
 ],
 'ulam365': [
  dict(say='Three hundred sixty-five na ulam. Isa bawat araw.', cap='365 na ulam. Isa bawat araw.', vis='montage:tinola,sinigang-isda,arroz-caldo,adobo-dilaw,pancit-bihon,chicken-afritada', hook='365 ulam.\nIsa bawat araw.'),
  dict(say='Tinola, sinigang, arroz caldo, pancit, ginataang hipon, at marami pa.', cap='Tinola, sinigang, arroz caldo, pancit, ginataang hipon, at marami pa.', vis='montage:tinola,sinigang-isda,arroz-caldo,pancit-bihon,ginataang-hipon-kalabasa,lumpiang-sariwa,ginisang-monggo,chicken-menudo'),
  dict(say='Para sa may sakit sa bato, bago mag-dialysis at naka-dialysis.', cap='Para sa may sakit sa bato, bago mag-dialysis at naka-dialysis.', vis='montage:misua-patola,steamed-fish,chicken-pochero,laing-style-pechay'),
  dict(say='Isang kaldero, tatlong plato: pre-dialysis, dialysis, at pampamilya.', cap='Isang kaldero, tatlong plato: pre-dialysis, dialysis at pampamilya.', vis='shot:plates', chip='Isang kaldero · 3 plato'),
  dict(say='May presyo sa palengke, Cook mode, at grocery list.', cap='May presyo sa palengke, Cook mode at grocery list.', vis='montage:basil-chicken,acqua-pazza,champorado,maja-blanca'),
  dict(say='Libre, sa English at Tagalog.', cap='Libre, sa English at Tagalog.', vis='photo:adobo-dilaw', chip='Libre · English at Tagalog'),
  dict(say='I-comment ang paborito mong ulam!', cap='I-comment ang paborito mong ulam!', vis='end', cta='I-comment ang paborito mong ulam'),
 ],
 'palad': [
  dict(say='Palad mo ang sukatan.', cap='Palad mo ang sukatan.', vis='photo:steamed-fish', hook='Palad mo\nang sukatan.'),
  dict(say='Isang palad: mga eighty-five grams na lutong karne, manok, o isda.', cap='Isang palad: mga 85 g na lutong karne, manok o isda.', vis='shot:palm', chip='1 palad ≈ 85 g luto'),
  dict(say='Bago mag-dialysis, kadalasan mas kaunti pa sa isang palad kada kain.', cap='Bago mag-dialysis, kadalasan mas kaunti pa sa isang palad kada kain.', vis='photo:steamed-fish'),
  dict(say='Sa steamed fish namin, thirty-five grams na hilaw na isda ang pre-dialysis plate.', cap='Sa steamed fish namin: 35 g na hilaw na isda sa pre-dialysis plate.', vis='shot:plates', chip='Pre-dialysis: 35 g'),
  dict(say='Naka-dialysis? Tumataas ang kailangan. Eighty grams ang dialysis plate.', cap='Naka-dialysis? Tumataas ang kailangan: 80 g sa dialysis plate.', vis='shot:plates', chip='Dialysis: 80 g'),
  dict(say='Ang eksaktong dami para sa iyo, itanong sa doktor at dietitian mo.', cap='Ang eksaktong dami para sa iyo, itanong sa doktor at dietitian mo.', vis='photo:steamed-fish'),
  dict(say='I-save mo ito para sa susunod na hain.', cap='I-save para sa susunod na hain!', vis='end', cta='Portions and protein · Learn to cook'),
 ],
 'score': [
  dict(say='Anong score ng ulam mo?', cap='Anong score ng ulam mo?', vis='montage:misua-patola,tinola,basil-chicken', hook='Anong score\nng ulam mo?'),
  dict(say='Ilagay ang kidney profile mo, at bawat recipe may My Kidney-fit Score, A hanggang E.', cap='Ilagay ang kidney profile mo: bawat recipe may My Kidney-fit Score, A hanggang E.', vis='shot:card2', note=SAMPLE),
  dict(say='Sa sample profile namin: misua na may patola, A.', cap='Sa sample profile namin: misua na may patola, A!', vis='shot:fit2', chip='Misua at patola: A', note=SAMPLE),
  dict(say='Tinola, B, dahil lampas sa protein budget.', cap='Tinola: B, dahil lampas sa protein budget.', vis='shot:fit0', chip='Tinola: B', note=SAMPLE),
  dict(say='May diabetes? Naka-flag ang ulam na mataas sa added sugar o carbs.', cap='May diabetes? Naka-flag ang ulam na mataas sa added sugar o carbs.', vis='photo:arroz-caldo', chip='Diabetes: sugar at carb flags'),
  dict(say='Sariling tantya namin ito, hindi clinical test. At nasa phone mo lang ang sagot mo.', cap='Sariling tantya namin ito, hindi clinical test. Nasa phone mo lang ang sagot mo.', vis='photo:misua-patola', chip='Hindi clinical test · hindi Nutri-Score'),
  dict(say='Ano ang score ng paborito mo? I-comment!', cap='Ano ang score ng paborito mo? I-comment!', vis='end', cta='Subukan ang My Kidney-fit Score'),
 ],
}
TITLES = {'tinola': 'Tinola', 'sinigang-isda': 'Sinigang na isda', 'arroz-caldo': 'Arroz caldo', 'adobo-dilaw': 'Adobo sa dilaw', 'pancit-bihon': 'Pancit bihon',
          'chicken-afritada': 'Chicken afritada', 'lumpiang-sariwa': 'Lumpiang sariwa', 'ginisang-monggo': 'Ginisang monggo', 'chicken-menudo': 'Chicken menudo',
          'ginataang-hipon-kalabasa': 'Ginataang hipon', 'misua-patola': 'Misua at patola', 'steamed-fish': 'Steamed fish', 'chicken-pochero': 'Chicken pochero',
          'laing-style-pechay': 'Laing-style pechay', 'basil-chicken': 'Thai basil chicken', 'acqua-pazza': 'Acqua pazza', 'champorado': 'Champorado', 'maja-blanca': 'Maja blanca'}

RATE = {'bagoong': '+28%'}  # William Dec 23 2026: make it faster

async def voice(name, beats):
    import edge_tts
    prox = os.environ.get('HTTPS_PROXY')
    for i, b in enumerate(beats):
        mp3 = f'{WORK}/{name}-{i}.mp3'; js = mp3 + '.json'
        rate = RATE.get(name, '+12%')
        if os.path.exists(js) and json.load(open(js)).get('say') == b['say'] and json.load(open(js)).get('rate', '+12%') == rate: continue
        c = edge_tts.Communicate(b['say'], 'fil-PH-BlessicaNeural', rate=rate, proxy=prox, boundary='WordBoundary')
        words = []
        with open(mp3, 'wb') as f:
            async for ch in c.stream():
                if ch['type'] == 'audio': f.write(ch['data'])
                elif ch['type'] == 'WordBoundary': words.append([ch['offset'] / 1e7, (ch['offset'] + ch['duration']) / 1e7, ch['text']])
        json.dump(dict(say=b['say'], rate=rate, words=words), open(js, 'w'))
def dur(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))

_cache = {}
def cover(path, scale=1.0):
    k = (path, scale)
    if k not in _cache:
        im = Image.open(path).convert('RGB'); s = max(W / im.width, H / im.height) * scale
        _cache[k] = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    return _cache[k]
def kenburns(path, u, seed=0):
    big = cover(path, 1.14); z = 1.0 + 0.10 * u if seed % 2 == 0 else 1.10 - 0.10 * u
    cw, ch = W * 1.14 / z, H * 1.14 / z
    ox = (big.width - cw) * (0.5 + 0.25 * math.sin(seed * 1.7)); oy = (big.height - ch) * (0.5 + 0.2 * math.cos(seed * 2.3))
    return big.resize((W, H), Image.BILINEAR, box=(ox, oy, ox + cw, oy + ch))
def blurbg(path):
    k = ('blur', path)
    if k not in _cache:
        c = cover(path); x0, y0 = (c.width - W) // 2, (c.height - H) // 2
        _cache[k] = c.crop((x0, y0, x0 + W, y0 + H)).filter(ImageFilter.GaussianBlur(30)).point(lambda v: int(v * 0.55))
    return _cache[k].copy()
def shotcard(png, u):
    k = ('card', png)
    if k not in _cache:
        im = Image.open(f'{SHOT}/{png}.png').convert('RGB'); s = min(940 / im.width, 880 / im.height)
        im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
        m = Image.new('L', im.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, im.width - 1, im.height - 1], 34, fill=255)
        _cache[k] = (im, m)
    return _cache[k]
def grad(img):
    k = 'grad'
    if k not in _cache:
        g = Image.new('L', (1, H)); g.putdata([int(max(0, (y - H * 0.45) / (H * 0.55)) ** 1.4 * 215) if y > H * 0.45 else int(max(0, (H * 0.16 - y) / (H * 0.16)) * 140) for y in range(H)])
        _cache[k] = g.resize((W, H))
    img.paste((0, 0, 0), (0, 0), _cache[k])
def tc(d, xy, s, f, fill, stroke=0, sf=(0, 0, 0), anchor='mm'):
    d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=sf)
def wrap(d, s, f, maxw):
    out = []; line = ''
    for w in s.split(' '):
        t = (line + ' ' + w).strip()
        if d.textlength(t, font=f) > maxw and line: out.append(line); line = w
        else: line = t
    if line: out.append(line)
    return out
def ease(u): u = max(0, min(1, u)); return u * u * (3 - 2 * u)
def pop(u): u = max(0, min(1, u)); return 1 + 0.12 * math.sin(u * math.pi) if u < 1 else 1

def chunks(cap, words, t0):
    """Caption groups of up to 4 words; times spread over the spoken word boundaries by position."""
    cw = cap.split(' '); groups = [cw[i:i + 3] for i in range(0, len(cw), 3)]
    if len(groups) > 1 and len(groups[-1]) == 1: last = groups.pop(); groups[-1] += last
    if not words: return []
    a, b = words[0][0], words[-1][1]; n = len(cw); out = []; k = 0
    for g in groups:
        s = a + (b - a) * k / n; k += len(g); e = a + (b - a) * k / n
        out.append((t0 + s, t0 + e, g))
    return out

LOGO = f'{WORK}/logo-h.png'
def endcard(img, d, b, u):
    img.paste(NAVY, (0, 0, W, H))
    lg = Image.open(LOGO).convert('RGBA'); s = 760 / lg.width; lg = lg.resize((760, round(lg.height * s)), Image.LANCZOS)
    a = ease(u * 3); lg.putalpha(lg.getchannel('A').point(lambda v: int(v * a)))
    img.paste(lg, ((W - lg.width) // 2, 430), lg)
    tc(d, (W / 2, 760), 'Kidney Kitchen', font('black', 92), (255, 255, 255))
    tc(d, (W / 2, 850), '365 recipes · libre · English at Tagalog', font('sb', 40), GOLD)
    for i, l in enumerate(wrap(d, b['cta'], font('xb', 56), 900)):
        tc(d, (W / 2, 1010 + i * 70), l, font('xb', 56), (255, 255, 255))
    pw = d.textlength(URL, font=font('xb', 42)) + 80
    d.rounded_rectangle([(W - pw) / 2, 1180, (W + pw) / 2, 1270], 45, fill=TEAL); tc(d, (W / 2, 1225), URL, font('xb', 42), (255, 255, 255))
    for i, l in enumerate(wrap(d, EDU, font('sb', 32), 860)): tc(d, (W / 2, 1360 + i * 44), l, font('sb', 32), (200, 210, 225))

def build(name):
    beats = REELS[name]; asyncio.run(voice(name, beats))
    t = 0.15; timeline = []
    for i, b in enumerate(beats):
        js = json.load(open(f'{WORK}/{name}-{i}.mp3.json')); d = min(dur(f'{WORK}/{name}-{i}.mp3'), js['words'][-1][1] + 0.22)
        gap = (0.06 if name in RATE else 0.12) if i < len(beats) - 1 else 1.6
        timeline.append(dict(b=b, t0=t, t1=t + d + gap, words=js['words'], mp3=f'{WORK}/{name}-{i}.mp3', d=d)); t += d + gap
    T = t; nf = int(T * FPS)
    caps = [c for tl in timeline for c in chunks(tl['b']['cap'], tl['words'], tl['t0'])]
    # audio: voice lines at their offsets + quiet music bed
    music = f'{WORK}/music-{name}.wav'
    subprocess.run(['python3', f'{HERE}/../music.py', music, str(T)], check=True, capture_output=True)
    inputs = sum([['-i', tl['mp3']] for tl in timeline], []) + ['-i', music]
    fl = ''.join(f'[{i}:a]adelay={int(tl["t0"] * 1000)}|{int(tl["t0"] * 1000)},aresample=44100[a{i}];' for i, tl in enumerate(timeline))
    n = len(timeline)
    fl += ''.join(f'[a{i}]' for i in range(n)) + f'amix=inputs={n}:normalize=0[v];[{n}:a]volume=0.16,atrim=0:{T:.2f}[m];[v][m]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5[out]'
    wav = f'{WORK}/{name}-mix.wav'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error'] + inputs + ['-filter_complex', fl, '-map', '[out]', '-ar', '44100', '-t', f'{T:.2f}', wav], check=True)
    mp4 = f'{OUT}/kidney-kitchen-reel-{name}.mp4'
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-i', wav,
                           '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', '-af', 'apad', '-t', f'{nf / FPS:.3f}', '-movflags', '+faststart', mp4], stdin=subprocess.PIPE)
    seed = 0
    for f in range(nf):
        tt = f / FPS; tl = next((x for x in timeline if x['t0'] <= tt < x['t1']), timeline[-1]); b = tl['b']; lt = tt - tl['t0']; u = lt / (tl['t1'] - tl['t0'])
        idx = timeline.index(tl); vis = b['vis']
        if vis == 'end':
            img = Image.new('RGB', (W, H)); d = ImageDraw.Draw(img); endcard(img, d, b, u)
        else:
            if vis.startswith('photo:'): img = kenburns(P(vis[6:]), u, idx)
            elif vis.startswith('montage:'):
                sl = vis[8:].split(','); span = tl['t1'] - tl['t0']; k = min(len(sl) - 1, int(lt / span * len(sl)))
                img = kenburns(P(sl[k]), (lt / span * len(sl)) % 1, k + idx)
            else:
                prev = next((x['b']['vis'] for x in reversed(timeline[:idx]) if x['b']['vis'].startswith(('photo:', 'montage:'))), 'photo:tinola')
                img = blurbg(P(prev.split(':')[1].split(',')[0])); cim, m = shotcard(vis[5:], u)
                sc = 0.94 + 0.06 * ease(lt / 0.35); cw, ch = round(cim.width * sc), round(cim.height * sc)
                yc = 700
                img.paste(cim.resize((cw, ch)), ((W - cw) // 2, int(yc - ch / 2)), m.resize((cw, ch)))
            # quick flash between beats (a cut, not a fade)
            grad(img); d = ImageDraw.Draw(img)
            if vis.startswith('montage:') and len(vis[8:].split(',')) > 1:
                sl = vis[8:].split(','); span = tl['t1'] - tl['t0']; k = min(len(sl) - 1, int(lt / span * len(sl)))
                lab = TITLES.get(sl[k], ''); f2 = font('xb', 44); lw = d.textlength(lab, font=f2) + 56
                d.rounded_rectangle([(W - lw) / 2, 1080, (W + lw) / 2, 1160], 40, fill=(255, 255, 255)); tc(d, (W / 2, 1120), lab, f2, NAVY)
            # brand pill
            f3 = font('b', 30); bl = 'Kidney Kitchen'; bw = d.textlength(bl, font=f3) + 50
            d.rounded_rectangle([60, 120, 60 + bw, 176], 28, fill=TEAL); tc(d, (60 + bw / 2, 148), bl, f3, (255, 255, 255))
            if b.get('hook') and lt < max(2.4, tl['d']):
                lines = b['hook'].split('\n'); base = 104
                while max(d.textlength(l, font=font('black', base)) for l in lines) > 960: base -= 4
                s = pop(lt / 0.4); fh = font('black', int(base * s))
                for i2, l in enumerate(lines): tc(d, (W / 2, 330 + i2 * 124), l, fh, (255, 255, 255), stroke=10, sf=(0, 0, 0))
            if b.get('chip'):
                a = ease((lt - 0.25) / 0.3)
                if a > 0:
                    f4 = font('xb', 50); cw2 = d.textlength(b['chip'], font=f4) + 70; y = (1230 if vis.startswith('shot:') else 360) + (1 - a) * 60
                    if cw2 > W - 80: f4 = font('xb', 40); cw2 = d.textlength(b['chip'], font=f4) + 70
                    d.rounded_rectangle([(W - cw2) / 2, y - 48, (W + cw2) / 2, y + 48], 48, fill=YEL); tc(d, (W / 2, y), b['chip'], f4, NAVY)
            if b.get('note'):
                for i2, l in enumerate(wrap(d, b['note'], font('sb', 30), 900)):
                    tc(d, (W / 2, 1600 + i2 * 40), l, font('sb', 30), (255, 255, 255), stroke=4)
            # caption: current group, current word in yellow
            cur = None if (b.get('hook') and lt < tl['d']) else next((c for c in caps if c[0] - 0.05 <= tt < c[1] + 0.25), None)
            if cur:
                fc = font('black', 76); words = cur[2]; lines = wrap(d, ' '.join(words), fc, 960); y0 = (1420 if vis.startswith('shot:') else 1330) - (len(lines) - 1) * 46
                k = min(len(words) - 1, int((tt - cur[0]) / max(0.01, (cur[1] - cur[0])) * len(words)))
                wi = 0
                for li, l in enumerate(lines):
                    lw = d.textlength(l, font=fc); x = (W - lw) / 2
                    for w in l.split(' '):
                        tc(d, (x, y0 + li * 92), w, fc, YEL if wi == k else (255, 255, 255), stroke=8, anchor='lm'); x += d.textlength(w + ' ', font=fc); wi += 1
        ff.stdin.write(img.tobytes())
    ff.stdin.close(); assert ff.wait() == 0
    print(name, round(T, 1), 's ->', mp4, flush=True)

if not os.path.exists(LOGO):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path='/usr/bin/google-chrome'); pg = br.new_page(device_scale_factor=2)
        pg.goto('file:///tmp/kkx/img/logo-h.svg'); pg.locator('svg').screenshot(path=LOGO, omit_background=True); br.close()
for n in REELS:
    if not ONLY or n in ONLY: build(n)
