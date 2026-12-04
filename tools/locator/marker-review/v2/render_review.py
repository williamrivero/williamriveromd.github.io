#!/usr/bin/env python3
"""Generate only standalone review assets in this directory. No build integration."""
import json,pathlib,html,gzip
from check_marker_palette import audit,sim,contrast
R=pathlib.Path(__file__).resolve().parent
# Original geometry, authored on a 24 × 24 grid. No image tracing or third-party paths.
G={
'machine-p':'<rect x="3" y="3" width="12" height="16" rx="2"/><path d="M6 6h6v5H6zM6 19v2m6-2v2"/><circle cx="7" cy="15" r=".7"/><circle cx="11" cy="15" r=".7"/><path d="M17 17V9h3a2 2 0 0 1 0 4h-3"/>',
'machine-g':'<rect x="3" y="3" width="12" height="16" rx="2"/><path d="M6 6h6v5H6zM6 19v2m6-2v2"/><circle cx="7" cy="15" r=".7"/><circle cx="11" cy="15" r=".7"/><path d="M22 10a3 3 0 0 0-5 2v2a3 3 0 0 0 5 2v-3h-2"/>',
'bag':'<path d="M10 4V2h4v2M12 19v2a2 2 0 0 0 4 0"/><rect x="6" y="4" width="12" height="15" rx="2"/><path d="M8 12q2-2 4 0t4 0v5H8z" fill="currentColor" stroke="none"/>',
'kidney':'<path d="M13 3C5 0 1 14 7 19c4 3 9-1 8-5-1-3-5-2-3-5 2-1 4-4 1-6Z" fill="currentColor" stroke="none"/><path d="M14 12q6 1 4 9"/>',
'house-cross':'<path d="m2 10 10-8 10 8M5 9v12h14V9"/><path d="M12 11v7m-3.5-3.5h7" stroke-width="3"/>',
'capsule':'<g transform="rotate(42 12 12)"><rect x="7" y="2" width="10" height="20" rx="5"/><path d="M7 12h10M8 13h8v4a4 4 0 0 1-8 0z" fill="currentColor"/></g>',
'lungs':'<path d="M12 2v8m0-3-4 4m4-4 4 4"/><path d="M9 7C5 4 1 15 3 19c1 3 7 1 7-2V9m5-2c4-3 8 8 6 12-1 3-7 1-7-2V9" fill="currentColor" stroke="none"/>',
'cross':'<path d="M9 3h6v6h6v6h-6v6H9v-6H3V9h6z" fill="currentColor" stroke="none"/>',
'flask':'<path d="M8 2h8m-6 1v7L4 20q-1 2 2 2h12q3 0 2-2l-6-10V3M7 16h10"/><path d="m8 17-2 3h12l-2-3z" fill="currentColor"/>',
'drop':'<path d="M12 2C10 6 4 12 4 16a8 8 0 0 0 16 0c0-4-6-10-8-14Z" fill="currentColor" stroke="none"/><path d="M8 16q0 3 3 3" stroke="var(--cut,white)"/>',
'ambulance':'<path d="M2 18V9h12l5 3 3 4v2M3 18h2m4 0h6m4 0h3M14 10v5h6M8 2v3M3 4l2 2m8-2-2 2M8 11v5m-2.5-2.5h5"/><circle cx="7" cy="18" r="2.5"/><circle cx="17" cy="18" r="2.5"/>',
'people':'<circle cx="12" cy="6" r="3" fill="currentColor"/><circle cx="4" cy="9" r="2.3" fill="currentColor"/><circle cx="20" cy="9" r="2.3" fill="currentColor"/><path d="M7 21v-5a5 5 0 0 1 10 0v5ZM1 20v-4a3 3 0 0 1 4-3m18 7v-4a3 3 0 0 0-4-3"/>',
'hand-rays':'<path d="m2 18 5-5h7q3 0 2 3h-5m4 0 5-4q3-1 2 2l-7 7H7l-3 1M12 2v4M5 4l2 3m12-3-2 3"/>',
'hands-heart':'<path d="M12 12C2 7 7 0 12 5c5-5 10 2 0 7Z" fill="currentColor" stroke="none"/><path d="M10 22v-5l-5-5q-2-1-1 2l3 3M10 22H6l-4-8V9m12 13v-5l5-5q2-1 1 2l-3 3m-3 5h4l4-8V9"/>',
'person-arc':'<path d="M2 12a10 10 0 0 1 20 0"/><circle cx="12" cy="11" r="3" fill="currentColor"/><path d="M7 22v-3a5 5 0 0 1 10 0v3Z" fill="currentColor"/>',
'city-hall':'<path d="M12 2v5m0-5h5v3h-5M2 11l10-5 10 5ZM3 22h18M5 13v7m7-7v7m7-7v7"/>',
'document-pin':'<path d="M14 2H5v20h14V7ZM14 2v6h5"/><path d="M12 19s-4-4-4-6a4 4 0 0 1 8 0c0 2-4 6-4 6Z"/><circle cx="12" cy="13" r=".8" fill="currentColor"/>'}
rows=[('hd-private','HD private','machine-p','#1A6B72'),('hd-government','HD government','machine-g','#31652F'),('pd','PD First','bag','#087EA2'),('transplant','Transplant','kidney','#813B93'),('yakap','YAKAP','house-cross','#856200'),('gamot','GAMOT','capsule','#007D7C'),('tbdots','TB-DOTS','lungs','#C12732'),('hospital','Hospital','cross','#005BAC'),('laboratory','Laboratory','flask','#485F6B'),('blood','Blood services','drop','#840E3E'),('ambulance','Ambulance','ambulance','#A65D00'),('dswd','DSWD','people','#6753A3'),('pcso','PCSO','hand-rays','#B63C0A'),('malasakit','Malasakit','hands-heart','#A60069'),('cswdo','CSWDO / MSWDO','person-arc','#70431E'),('mayor','Mayor’s desk','city-hall','#50734C'),('district','District office','document-pin','#303A82')]
choices=json.loads((R/'refined-colors.json').read_text())
rows=[(t,l,g,choices[t]) for t,l,g,c in rows]
base={}; provenance={}
for mode in ['light','dark']:
 path=R.parents[2]/f'work/tiles/styles/2026-12-02/{mode}.json'; d=json.loads(path.read_text()); layers={x['id']:x for x in d['layers']}; base[mode.title()]={'background':layers['background']['paint']['background-color'],'land':layers['earth']['paint']['fill-color'],'water':layers['water']['paint']['fill-color'],'park':'#9cd3b4' if mode=='light' else '#192a24'}; provenance[mode]=str(path.relative_to(R.parents[2]))
base['Dim']=base['Dark'].copy()
p={'version':'review-2026-12-03','grid':24,'anchor':[12,24],'basemap':base,'basemap_provenance':provenance,'dim_note':'Locator selects the dark basemap for Dim; same sampled surfaces. Local 2026-12-02 styles; configured 2026-12-03 remote returned HTTP 403. Reverify before wiring.','before_after':{'hospital':{'before':'#009BA5','after':'#005BAC','basis':'Illustrative reference teal; image does not specify an exact hex.'},'pd':{'before':'#1F3864','after':choices['pd'],'basis':'Earlier spec cluster-navy PD, not a sampled image color.'},'dswd':{'before':'#0072B2','after':choices['dswd'],'basis':'17:50 written spec DSWD blue.'}},'markers':[{'type':t,'label':l,'shape':'teardrop','glyph':g,'color':{'Light':c,'Dim':c,'Dark':c,'E-paper':'#000000'},'token':'--teal' if t=='hd-private' else None} for t,l,g,c in rows]}
(R/'marker-palette.json').write_text(json.dumps(p,indent=2)+'\n'); report=audit(p); (R/'palette-report.json').write_text(json.dumps(report,indent=2)+'\n')
PIN='M12 24C10 21 2 15 2 10a10 10 0 0 1 20 0c0 5-8 11-10 14Z'
def glyph(g): return f'<g fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{G[g]}</g>'
def svg(g,c,size=32,mono=False,ident='x'):
 if mono: body=glyph(g); color='#000'; extra=''
 else:
  color='white'; extra=f'<defs><linearGradient id="{ident}" x2=".2" y2="1"><stop stop-color="white" stop-opacity="0"/><stop offset=".35" stop-color="white" stop-opacity="0"/><stop offset="1" stop-color="black" stop-opacity=".24"/></linearGradient></defs>'
  body=f'<path d="{PIN}" fill="none" stroke="white" stroke-width="1.4"/><path d="{PIN}" fill="{c}" stroke="#101820" stroke-width=".6"/><path d="{PIN}" fill="url(#{ident})"/><path d="M4 9a8 8 0 0 1 15-3" fill="none" stroke="white" stroke-opacity=".55" stroke-width=".65"/>'+'<g transform="translate(4.3 2.1) scale(.64)">'+glyph(g)+'</g>'
 return f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 24 24" role="img" aria-label="{g}" style="color:{color}">{extra}{body}</svg>'.replace('var(--cut,white)', '#ffffff' if mono else c)
for folder in ['pins','glyphs']: (R/folder).mkdir(exist_ok=True)
for t,l,g,c in rows:
 (R/'pins'/f'{t}.svg').write_text(svg(g,c,24,ident=t)+'\n'); (R/'glyphs'/f'{t}.svg').write_text(svg(g,c,24,True)+'\n')
parts=['''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Kidney Care Finder • Marker review</title><style>
*{box-sizing:border-box}body{margin:0;background:#f4f6f9;color:#1e2a38;font:15px/1.5 system-ui,sans-serif}main{max-width:1450px;margin:auto;padding:24px}h1{font-size:clamp(28px,5vw,48px);line-height:1.1;margin:10px 0}h2{margin-top:36px}p{max-width:85ch}.eyebrow{color:#1a6b72;font-weight:750;letter-spacing:.08em}.panel{padding:18px;border-radius:18px;margin:20px 0;background:white}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(155px,1fr));gap:12px}.tile{border:1px solid #80808055;padding:12px;border-radius:12px}.tile strong{display:block;font-size:13px}.sizes{display:flex;align-items:end;justify-content:space-around;gap:5px;margin:12px 0}.sizes span{text-align:center;font-size:10px}.sizes svg{display:block;overflow:visible;filter:drop-shadow(0 1px 0 white) drop-shadow(0 1px 1px #0004)}.dark{background:#0f1520;color:#e6ebf2}.epaper{background:white;color:black}.strip{display:flex;flex-wrap:wrap;gap:12px}.strip figure{margin:0;text-align:center;width:90px;font-size:11px}.tablewrap{overflow:auto}table{border-collapse:collapse;width:100%;font-size:12px}th,td{text-align:left;vertical-align:top;padding:9px;border-bottom:1px solid #8893a555}code{white-space:nowrap}.phone{width:390px;max-width:100%;height:480px;position:relative;overflow:hidden;border:1px solid #85939e;border-radius:24px;background:LAND}.mapart{position:absolute;width:100%;height:100%}.placed{position:absolute;transform:translate(-50%,-100%);filter:drop-shadow(0 0 1px white) drop-shadow(0 2px 2px #0008)}.selected{z-index:3}.selected svg{animation:turn 4s linear infinite;transform-origin:50% 100%;outline:2px solid #ed8b23;outline-offset:3px;border-radius:45%}.beacon{position:absolute;left:50%;top:100%;width:35px;height:14px;border:2px solid #1a6b72;border-radius:50%;transform:translate(-50%,-50%)}.beacon:after,.beacon:before{content:"";position:absolute;inset:-2px;border:2px solid #1a6b72;border-radius:50%;animation:pulse 2s infinite}.beacon:after{animation-delay:1s}.maplabel{position:absolute;bottom:12px;left:12px;right:12px;padding:10px;background:#fffffff0;border-radius:10px;color:#1e2a38;font-size:12px}.maprow{display:flex;flex-wrap:wrap;gap:24px}.cluster{position:absolute;left:280px;top:120px;width:44px;height:44px;border:2px solid #1f3864;border-radius:50%;background:#d6e2f4a6;color:#132545;display:grid;place-items:center;font-weight:800;box-shadow:inset 0 2px 2px #fff8,0 2px 4px #0003}.pause{display:inline-block;margin:8px 0}.pause:has(input:checked)~.maprow *{animation-play-state:paused!important}@keyframes turn{to{transform:perspective(200px) rotateY(360deg)}}@keyframes pulse{to{transform:scale(3);opacity:0}}@media(prefers-reduced-motion:reduce){*{animation:none!important}.beacon:after,.beacon:before{display:none}}@media print{*{animation:none!important}.panel{break-inside:avoid}}.warning{border-left:4px solid #a65d00;padding:10px 16px;background:#fff3dd}small{display:block}
</style><main><div class="eyebrow">STANDALONE · ROUND 7 · APPROVAL REVIEW</div><h1>Distinct by glyph.<br>Supported by color.</h1><p>17 original teardrop pins. Bottom tip = exact location. Every panel shows 28, 32, and 64 px. E-paper uses black glyphs on white. No build integration and no external requests.</p><p class="warning">Color is a supporting cue. Remaining simulated near-collisions are listed below; this set does not pass a color-only distinction claim. White glyphs pass 4.5:1 on every flat fill. Highlights stay outside the glyph area. Human review at 28–32 px is still required.</p>'''.replace('LAND',base['Light']['land'])]
for theme in ['Light','Dark','E-paper']:
 parts.append(f'<section class="panel {"dark" if theme=="Dark" else "epaper" if theme=="E-paper" else ""}"><h2>{theme}</h2><div class="grid">')
 for i,(t,l,g,c) in enumerate(rows):
  parts.append(f'<article class="tile"><strong>{i+1:02} · {html.escape(l)}</strong><div class="sizes">'+''.join(f'<span>{svg(g,c,s,theme=="E-paper",f"{theme}{t}{s}")}{s} px</span>' for s in [28,32,64])+'</div></article>')
 parts.append('</div></section>')
parts.append('<section class="panel"><h2>The 17:56 decision · before → after</h2><p>Before values are explicitly documented baselines, not pixel samples. The hospital teal is illustrative; the reference has no exact hex.</p><div class="strip">')
for t,b in p['before_after'].items():
 _,l,g,c=next(x for x in rows if x[0]==t); parts.append(f'<figure>{svg(g,b["before"],64,ident=t+"before")} → {svg(g,c,64,ident=t+"after")}<figcaption>{l}<br>{b["before"]} → {c}<br>{b["basis"]}</figcaption></figure>')
parts.append('</div></section>')
for mode in ['deuteranopia','protanopia']:
 pairs=report['themes']['Light']['pairs'][mode]; parts.append(f'<section class="panel"><h2>{mode.title()} · severity 100</h2><p>Minimum ΔE76: {pairs["minimum"]["delta_e"]}; {len(pairs["flagged"])} pairs below 12. Simulated fills; glyphs remain white.</p><div class="strip">')
 for t,l,g,c in rows: parts.append(f'<figure>{svg(g,sim(c,mode),48,ident=mode+t)}<figcaption>{html.escape(l)}</figcaption></figure>')
 parts.append('</div><p>'+html.escape('; '.join(f'{v["a"]} / {v["b"]}: {v["delta_e"]}' for v in pairs['flagged']))+'</p></section>')
parts.append('<section class="panel"><h2>Palette and honest limits</h2><p>Colors are held constant in Light, Dim, and Dark to preserve the white-glyph ratio. Fill/map ratios below 3:1 require the light + dark rim; they are not reported as a contrast pass. Dim uses the dark basemap. Full numeric results are in palette-report.json.</p><div class="tablewrap"><table><thead><tr><th>Type</th><th>Shape / glyph</th><th>Light / Dim / Dark</th><th>White</th><th>Map land L / Dim / D</th><th>Flagged collisions (ΔE &lt;12)</th></tr></thead><tbody>')
for t,l,g,c in rows:
 flags=[]
 for mode in ['normal','deuteranopia','protanopia']:
  for v in report['themes']['Light']['pairs'][mode]['flagged']:
   if t in [v['a'],v['b']]: flags.append(f'{mode}: {v["b"] if t==v["a"] else v["a"]} ({v["delta_e"]})')
 parts.append(f'<tr><td>{html.escape(l)}<br><code>{t}</code></td><td>Teardrop<br>{g}</td><td><code>{c}</code></td><td>{contrast("#ffffff",c):.2f}:1</td><td>'+ ' / '.join(f'{contrast(c,base[m]["land"]):.2f}' for m in ['Light','Dim','Dark'])+'</td><td>'+('<br>'.join(flags) or 'None')+'</td></tr>')
parts.append('</tbody></table></div></section><section class="panel"><h2>390 px phone map mock</h2><p>Schematic streets, not geographic data. Real colors sampled from local Protomaps 2026-12-02 styles (earth, water, park). The configured 2026-12-03 remote style returned HTTP 403; confirm those colors before integration. One selected pin turns and beacons; all other pins and the 65%-opacity cluster stay still.</p><label class="pause"><input type="checkbox"> Pause motion</label><div class="maprow">')
for m in ['Light','Dark']:
 b=base[m]; parts.append(f'<div><h3>{m}</h3><div class="phone" style="background:{b["land"]}"><svg class="mapart" viewBox="0 0 390 480" aria-label="Schematic map"><path d="M310 0H390V480H325Q260 350 320 250T310 0" fill="{b["water"]}"/><path d="M20 50h100v105H20zM175 300h90v95h-90z" fill="{b["park"]}"/><g fill="none" stroke="{"#ffffff" if m=="Light" else "#555960"}" stroke-width="9"><path d="M-20 200 330 110M65 0l120 480M0 340l300-90M230 0l-30 260"/></g><g fill="none" stroke="{"#cac4b9" if m=="Light" else "#78715e"}" stroke-width="2"><path d="M-20 200 330 110M65 0l120 480M0 340l300-90"/></g></svg>')
 for n,(idx,x,y) in enumerate([(0,135,230),(2,240,290),(7,70,130),(11,190,110),(12,85,365),(3,270,390)]):
  t,l,g,c=rows[idx]; parts.append(f'<div class="placed {"selected" if n==0 else ""}" style="left:{x}px;top:{y}px">'+('<span class="beacon"></span>' if n==0 else '')+svg(g,c,40 if n==0 else 32,ident=m+'map'+t)+'</div>')
 parts.append('<div class="cluster" aria-label="12 centers">12</div><div class="maplabel">Selected: HD private · Bottom tip anchors location<br>Illustration only · 44 px interaction targets required later</div></div></div>')
parts.append('</div></section><p>Review only · December 3, 2026 · Original SVG geometry · No raster reference embedded.</p></main></html>')
(R/'sheet.html').write_text(''.join(parts))
print('Wrote 34 SVGs, palette, report, and self-contained sheet:',(R/'sheet.html').stat().st_size,'bytes;',len(gzip.compress((R/'sheet.html').read_bytes())),'gzip bytes')
