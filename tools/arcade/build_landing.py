"""Refresh Arcade landing composition from the existing game-card catalog."""
from pathlib import Path
from bs4 import BeautifulSoup
import hashlib, re, sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import explainer_embed as xe
ROOT = Path(__file__).resolve().parents[2]
PAGE = ROOT / 'renal-arcade.html'
GROUPS = [
 ('action', 'A little adventure.', 'Steer, aim, hop, and explore.', ['stone-run','star-harbor','nephron-knockdown','nephron-runner','nephron-crossing']),
 ('quiet', 'A quieter rhythm.', 'Slow down with a glowing world.', ['lumen','palengke-plate','kasama']),
 ('words', 'One word at a time.', 'Find familiar words. Discover new meanings.', ['renal-word-search','renal-lexicon']),
 ('mysteries', 'Follow the clues.', 'Connect evidence in fictional teaching cases.', ['dry-weight-detective','acid-base-escape-room']),
 ('live', 'Bring everyone together.', 'Host a quiz. Answer on your phones. Celebrate together.', ['christmas-live']),
]
LABELS = ['Action & adventure','Quiet focus','Word puzzles','Case mysteries','Live group games']
# Share caption (Dec 11 2026, William): the same words in the Share message and the link preview.
SHARE_URL = 'https://renalcarematters.com/renal-arcade'
SHARE_TITLE = 'Renal Arcade: Play a little. Learn a little.'
NUMBERS = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen'.split()
def number(n): return NUMBERS[n] if n < len(NUMBERS) else str(n)
def caption(n):
 return f'{number(n).capitalize()} free kidney-themed games you can play in your browser. One hand, your own pace, no download, and a little kidney learning along the way.'
def set_meta(text, names, n):
 """Keep the preview title, caption, and the game list in the description in step with the catalog."""
 cap = caption(n)
 def sub(pattern, value):
  nonlocal text
  text, k = re.subn(pattern, lambda m: m.group(1) + value + m.group(2), text, count=1)
  assert k == 1, pattern
 listed = ', '.join(names[:-1]) + ', and ' + names[-1]
 sub(r'(<meta name="description" content=")[^"]*(")', f'Play {listed}: {number(n)} free browser games pairing one-hand play with kidney learning. No download required.')
 sub(r'(<meta property="og:title" content=")[^"]*(")', SHARE_TITLE)
 sub(r'(<meta property="og:description" content=")[^"]*(")', cap)
 sub(r'(<meta property="og:image:alt" content=")[^"]*(")', f'Renal Arcade: Play a little. Learn a little. Tiles from all {n} kidney-themed games, with the Renal Care Matters logo.')
 sub(r'(<meta name="twitter:title" content=")[^"]*(")', SHARE_TITLE)
 sub(r'(<meta name="twitter:description" content=")[^"]*(")', cap)
 return text
def build():
 text = PAGE.read_text()
 soup = BeautifulSoup(text, 'html.parser')
 cards = {c['data-game-id']:c for c in soup.select('.game-card')}
 assert sorted(sum([g[3] for g in GROUPS], [])) == sorted(cards), 'Assign each game to exactly one landing category'
 panels=[]; tiles=[]
 for n, ((key,title,desc,ids),label) in enumerate(zip(GROUPS,LABELS)):
  card=cards[ids[0]]; name=card.h3.get_text(); url=card.select_one('.game-body > a.button')['href']
  art=BeautifulSoup(str(card.select_one('.game-art')), 'html.parser').div
  art['aria-hidden']='true'
  for img in art.select('img'):
   img['loading']='eager' if n==0 else 'lazy'
  for e in art.select('[id], .favorite-game'):
   if 'favorite-game' in e.get('class',[]): e.decompose()
   elif e.has_attr('id'): del e['id']
  panels.append(f'''<article class="al-preview {' '.join(card.get('class',[])[1:])}" data-category="{key}" data-title="{title}" data-description="{desc}" data-label="{label}" {'hidden' if n else ''}>
<div class="al-screen-label"><span>YOUR NEXT LITTLE ESCAPE</span><span>{n+1:02d} / {len(GROUPS):02d}</span></div>
{art}<div class="al-preview-copy"><p class="eyebrow">{label}</p><h2>{name}</h2><p>{card.select_one('.game-body > p:not(.game-type)').get_text()}</p><a class="button light" href="{url}">Play {name} <span aria-hidden="true">↗</span></a></div></article>''')
  tiles.append(f'<a class="al-count" data-category-link="{key}" href="#{ids[0]}" {"aria-current=true" if n==0 else ""}><span class="al-number" data-total="{len(ids)}">{len(ids)}</span><span>{label}<small>{"game" if len(ids)==1 else "games"} · Explore <span aria-hidden="true">↗</span></small></span></a>')
  for id in ids:
   # Keep existing fragment identities; other cards gain stable deep links.
   if not cards[id].has_attr('id'): cards[id]['id']=id
 hero=f'''<section class="arcade-hero al-hero" aria-labelledby="arcade-title">
<div class="arcade-hero-copy"><p class="eyebrow">TAKE A BREAK · RENAL ARCADE</p><h1 id="arcade-title">Play a little.<br><span>Learn a little.</span></h1>
<div class="al-selector"><div class="al-selector-top"><span>FIND YOUR RHYTHM</span><span id="al-position">01 / {len(GROUPS):02d}</span></div><p id="al-title">{GROUPS[0][1]}</p><p id="al-description">{GROUPS[0][2]}</p><div class="al-progress" aria-hidden="true"><i></i></div><div class="al-controls" hidden><button type="button" id="al-prev" aria-label="Previous game category">←</button><button type="button" id="al-next" aria-label="Next game category">→</button><button type="button" id="al-pause" aria-pressed="false">Pause motion</button></div><a id="al-category-link" href="#stone-run">Explore action & adventure <span aria-hidden="true">↗</span></a></div>
<p class="intro">A small escape with kidney knowledge along the way. Choose your kind of break and play at your own pace.</p><div class="al-actions"><a class="button light" href="#games">Browse all {len(cards)} games</a><a href="#ways-to-play">Find a starting point <span aria-hidden="true">↓</span></a><button type="button" class="al-share" data-share-url="{SHARE_URL}" data-share-title="{SHARE_TITLE}" data-share-text="{caption(len(cards))}"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/></svg>Share the Arcade</button></div>{xe.embed("renal-arcade")}<p class="arcade-hero-note">Free browser games · One-hand friendly · No download</p></div>
<div class="al-stage">{''.join(panels)}</div><span class="al-sr" id="al-status" role="status" aria-live="polite"></span></section>
<section class="al-counts" aria-label="Games by category">{''.join(tiles)}<p>{len(cards)} games in the current library. Each game is counted once, by its main style of play.</p></section>
<section class="al-scenarios" id="ways-to-play" aria-labelledby="al-scenarios-title"><p class="eyebrow">BUILT AROUND YOUR BREAK</p><h2 id="al-scenarios-title">Your pace. Your starting point.</h2><div class="al-scenario-grid"><article><p class="eyebrow">PATIENTS & CARE PARTNERS</p><h3>“I want a quiet break.”</h3><p>Open a word puzzle. Find a word, read its meaning, and pause whenever you need to. There’s no timer.</p><a href="{cards['renal-word-search'].select_one('a.button')['href']}">Try Renal Word Search ↗</a></article><article><p class="eyebrow">CURIOUS PLAYERS</p><h3>“Show me how kidneys work.”</h3><p>Guide a courier through five parts of the nephron. Choose gentle flow and take the untimed learning breaks.</p><a href="/nephron-runner/">Try Nephron Runner ↗</a></article><article><p class="eyebrow">STUDENTS & CLINICIANS</p><h3>“Give me a case to solve.”</h3><p>Open the escape room, follow the blood-gas clues, and use the field manual when you need a hint.</p><a href="/acid-base-escape/">Try Acid–Base Escape Room ↗</a></article></div></section>'''
 # Parse only the changed sections; preserve the site's managed shell verbatim.
 start=text.index('<section class="arcade-hero')
 end=text.index('<section class="library"',start)
 text=text[:start]+hero+'\n'+text[end:]
 for id,card in cards.items():
  if not re.search(r'<article[^>]*\sid="'+id+r'"',text):
   text=text.replace(f'data-game-id="{id}"', f'id="{id}" data-game-id="{id}"')
 for ext in ('css','js'):
  asset=ROOT/f'assets/arcade-landing.{ext}'
  version=hashlib.sha256(asset.read_bytes()).hexdigest()[:10]
  tag=f'<link rel="stylesheet" href="/assets/arcade-landing.css?v={version}">' if ext=='css' else f'<script src="/assets/arcade-landing.js?v={version}" defer></script>'
  text=re.sub(r'\n*<link[^>]+href="/assets/arcade-landing.css[^>]+>\n*' if ext=='css' else r'\n*<script src="/assets/arcade-landing.js[^>]+></script>\n*','',text)
  text=text.replace('</head>' if ext=='css' else '</body>',tag+('\n</head>' if ext=='css' else '\n</body>'))
 text=set_meta(text, [c.h3.get_text().strip() for c in soup.select('.library .game-card')], len(cards))
 share=ROOT/'assets/handout-share.js'
 version=hashlib.sha256(share.read_bytes()).hexdigest()[:10]
 text=re.sub(r'\n*<script src="/assets/handout-share[^"]*" defer></script>','',text)
 text=text.replace('</body>',f'<script src="/assets/handout-share.js?v={version}" defer></script>\n</body>')
 og=ROOT/'images/og/renal-arcade.jpg'
 if og.exists():
  version=hashlib.sha256(og.read_bytes()).hexdigest()[:10]
  text=re.sub(r'renal-arcade.jpg\?v=[^" ]+',f'renal-arcade.jpg?v={version}',text)
 PAGE.write_text(text)
 print(f'Built Arcade landing: {len(cards)} games; counts '+ ', '.join(str(len(g[3])) for g in GROUPS))
if __name__=='__main__': build()
