#!/usr/bin/env python3
"""Help page (/help) landing composition + Hidden features cards. Idempotent: python3 tools/help/landing.py"""
import re,hashlib,sys
sys.path.insert(0,'.')
import explainer_embed as X
p='help.html'; s=open(p).read()
def v(f): return hashlib.sha256(open(f,'rb').read()).hexdigest()[:10]
ic=lambda d:f'<svg viewBox="0 0 24 24" aria-hidden="true">{d}</svg>'
I={
'bookmark':'<path d="M6 3h12v18l-6-4-6 4z"/>',
'search':'<circle cx="11" cy="11" r="7"/><path d="m20 20-4-4"/>',
'eye':'<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M2 12h2M20 12h2M5 5l1.5 1.5M17.5 17.5 19 19M5 19l1.5-1.5M17.5 6.5 19 5"/>',
'listen':'<path d="M4 14v-2a8 8 0 0 1 16 0v2"/><rect x="3" y="14" width="4" height="6" rx="1.5"/><rect x="17" y="14" width="4" height="6" rx="1.5"/>',
'focus':'<path d="M4 8V4h4M20 8V4h-4M4 16v4h4M20 16v4h-4"/><circle cx="12" cy="12" r="2.5"/>',
'tabs':'<circle cx="8" cy="8" r="3"/><path d="M2 20a6 6 0 0 1 12 0"/><circle cx="17" cy="9" r="2.5"/><path d="M15 20a5 5 0 0 1 7-4.6"/>',
'sample':'<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 7h8M8 11h2M12 11h2M16 11h0M8 15h2M12 15h2M8 18h8"/>',
'offline':'<rect x="7" y="2" width="10" height="20" rx="2"/><path d="M12 7v7M9 11l3 3 3-3"/>',
'lab':'<path d="M9 3h6M10 3v6l-5 9a2 2 0 0 0 1.7 3h10.6a2 2 0 0 0 1.7-3l-5-9V3"/><path d="M7.5 15h9"/>',
'camera':'<path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/>',
}
CARDS=[
('bookmark','For everyone','Save pages for later','Tap the bookmark beside the search button to save the page you are on. Your saved and recently viewed pages wait there, on this device only.','pages','#save','Open your pages'),
('search','For everyone','Search from anywhere','Press <kbd>/</kbd> or <kbd>Ctrl</kbd>&nbsp;<kbd>K</kbd> (<kbd>⌘</kbd>&nbsp;<kbd>K</kbd> on a Mac) on any page to search guides, tools and handouts.','search','/guides/','Try a search'),
('eye','For everyone','Easier on your eyes','Four looks: Auto, Daylight, Twilight and Night, plus larger text. Your choice is remembered on this device.','theme','#theme','Open Appearance'),
('listen','In the guides','Listen to a guide','“Listen to this guide” reads the English text aloud and highlights each sentence. The figure slideshow shows the pictures one by one.',None,'/guides/understanding-ckd','Try it on a guide'),
('focus','In the guides','Focus mode','Press <kbd>F</kbd> or the round Focus button to hide everything but the text, with a progress bar and minutes left.',None,'/guides/understanding-ckd','Read in Focus mode'),
('tabs','In the guides','Two versions of many guides','Many guides have a Patients &amp; Families tab and a Clinicians tab, the same topic in plain words or in clinical detail.',None,'/guides/','Browse the guides'),
('sample','In the calculators','Sample data','Not sure what to type? The Sample data button fills a calculator with example values so you can see how it works. Clear sample puts it back.',None,'/guides/calculators','Open the calculators'),
('offline','Works without signal','Install the apps','The calculators (Calculo), Drug Reference (Dosis), Academy (Schola), Emergency Readiness (Paratus) and Atlas (Imago) can be installed and saved for offline use.',None,'/drugs/#dd-app','Get Dosis, for example'),
('lab','For patients and clinicians','Read a lab report from a photo','The Lab Interpreter reads a PDF or a photo of a lab report on your own device and explains each value. Check the values it read before you rely on them.',None,'/guides/lab-interpreter-guide','Open the Lab Interpreter'),
('camera','For clinicians','Prescription to schedule','Drop a prescription PDF or photo into the Med Scheduler. It lists the medicines for you to check, then builds a daily timetable you can print.',None,'/drugs/med-scheduler','Open the Med Scheduler'),
]
cards=''.join(f'<article class="hf"><div class="hf-top"><span class="hf-ic">{ic(I[k])}</span><div><span class="hf-tag">{tag}</span><h3>{t}</h3></div></div><p>{d}</p><a class="hf-go" href="{h}"{f" data-hf-open={chr(34)}{o}{chr(34)}" if o else ""}>{l} →</a></article>' for k,tag,t,d,o,h,l in CARDS)
hidden=f'''<section class="hp-sec" id="hidden" aria-labelledby="hidden-title">
      <h2 id="hidden-title">Hidden features</h2>
      <p class="sub">Useful things many visitors never find. Each card has a link to try it.</p>
      <div class="hf-grid">{cards}</div>
    </section>

    '''
hero=f'''<section class="rv-hero rl-hero hpl" aria-labelledby="help-title">
    <div class="rl-copy">
      <span class="rv-eyebrow">Review · Help</span>
      <h1 id="help-title">How can we<br><span>help you today?</span></h1>
      <div class="rl-selector" aria-label="Ways to get help">
        <p class="rl-kicker">Get help your way</p>
        <div class="rl-reel">
          <a href="#how" data-help-choice="0" aria-current="true">Find a quick answer</a>
          <a href="#hidden" data-help-choice="1">Discover hidden features</a>
          <a href="#videos" data-help-choice="2">Watch how it works</a>
          <a href="#report" data-help-choice="3">Report a problem</a>
        </div>
        <p id="rl-caption">Eight short answers: saving pages, printing, sample data, an old-looking page, themes, language and more.</p>
        <div class="rl-controls" hidden>
          <button type="button" id="rl-prev" aria-label="Previous help option">‹</button>
          <button type="button" id="rl-next" aria-label="Next help option">›</button>
          <span class="rl-progress" aria-hidden="true"><i></i></span>
          <button type="button" id="rl-pause" aria-pressed="false">Pause motion</button>
        </div>
      </div>
      <div class="rl-actions"><a class="rl-primary" id="rl-cta" href="#how">Find an answer</a><a href="#report">Report a problem</a></div>
      {X.card("guides","help-explainer")}
      <p class="rl-note">Answers are short and say where to tap. Nothing you type here is shared publicly.</p>
    </div>
    <div class="rl-visual" aria-label="Ways to get help">
      <img class="rl-logo" src="/brand/care-loop-v2/master/rcm-horizontal-reverse.svg" alt="Renal Care Matters" width="240" height="70">
      <div class="rl-sheet">
        <p class="rl-kicker">The help desk</p>
        <div class="rl-visual-row is-active" data-help-panel="0"><span class="rl-symbol" aria-hidden="true">?</span><div><h2><a href="#how">Quick answers</a></h2><p>8 “How do I…?” answers, one tap each.</p></div></div>
        <div class="rl-visual-row" data-help-panel="1"><span class="rl-symbol" aria-hidden="true">✦</span><div><h2><a href="#hidden">Hidden features</a></h2><p>10 tools and shortcuts worth knowing.</p></div></div>
        <div class="rl-visual-row" data-help-panel="2"><span class="rl-symbol" aria-hidden="true">▶</span><div><h2><a href="#videos">How-to videos</a></h2><p>Cartoon explainers, one to three minutes.</p></div></div>
        <div class="rl-visual-row" data-help-panel="3"><span class="rl-symbol" aria-hidden="true">✉</span><div><h2><a href="#report">Report a problem</a></h2><p>Goes privately to the site team.</p></div></div>
        <div class="rl-sheet-foot">Free to use. No account needed.</div>
      </div>
      <p class="rl-visual-note">For a medical emergency, go to the nearest emergency room.</p>
    </div>
    <span id="rl-status" class="rl-sr" role="status"></span>
  </section>'''
s,n=re.subn(r'<section class="(?:hp-hero|rv-hero rl-hero hpl)".*?</section>',lambda _:hero,s,count=1,flags=re.S); assert n==1
if 'id="hidden"' not in s:
    s=s.replace('<section class="hp-sec" id="how"',hidden+'<section class="hp-sec" id="how"',1)
else:
    s=re.sub(r'<section class="hp-sec" id="hidden".*?</section>\n\n    ',lambda _:hidden,s,count=1,flags=re.S)
tags=f'''<!-- HELP-LANDING -->
<link rel="stylesheet" href="/assets/review-landing.css?v={v('assets/review-landing.css')}">
<link rel="stylesheet" href="/assets/help-landing.css?v={v('assets/help-landing.css')}">
<script src="/assets/help-landing.js?v={v('assets/help-landing.js')}" defer></script>
{X.ASSETS}
<!-- /HELP-LANDING -->'''
if '<!-- HELP-LANDING -->' in s: s=re.sub(r'<!-- HELP-LANDING -->.*?<!-- /HELP-LANDING -->',lambda _:tags,s,count=1,flags=re.S)
else: s=s.replace('</head>',tags+'\n</head>',1)
open(p,'w').write(s); print('ok')
