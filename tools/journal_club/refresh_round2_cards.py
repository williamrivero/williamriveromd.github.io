#!/usr/bin/env python3
"""Compose the audited cards from their existing illustration and FLOW typography.
No new illustration or clinical content is generated. Uses the bundled Inter faces.
"""
import argparse,hashlib,re
from pathlib import Path
from PIL import Image,ImageOps,ImageDraw,ImageFont
ROOT=Path(__file__).resolve().parents[2]
SPECS={
 'appear-c3g-iptacopan-c3-glomerulopathy':(('Iptacopan for','C3 glomerulopathy'),(825,165,1536,885)),
 'urate-target-gout-ckd-progression':(('Urate target in gout','and kidney disease'),(760,200,1536,770)),
}
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--slug',choices=SPECS,required=True);ap.add_argument('--src',type=Path,required=True);a=ap.parse_args()
 lines,box=SPECS[a.slug];source=Image.open(a.src).convert('RGB');art=source.crop(box)
 # Native FLOW geometry: quiet left panel, spaced eyebrow, equal two-line Inter title.
 card=Image.new('RGB',(1200,630),'#fcfcfe');draw=ImageDraw.Draw(card);ink='#0f1e2e';purple='#55288a'
 draw.line((27,39,1173,39),fill=purple,width=5)
 panel=ImageOps.fit(art,(528,546),method=Image.Resampling.LANCZOS)
 mask=Image.new('L',panel.size,0);md=ImageDraw.Draw(mask);md.rounded_rectangle((0,0,527,545),radius=58,fill=255);md.rectangle((58,0,527,545),fill=255)
 card.paste(panel,(646,50),mask)
 fonts=ROOT/'tools/journal_club/visual_abstracts/editorial-fonts'
 bold=lambda size:ImageFont.truetype(str(fonts/'sans-700.ttf'),size)
 font=bold(36);x=45
 for ch in 'JOURNAL CLUB':draw.text((x,79),ch,font=font,fill=purple,anchor='lt');x+=draw.textlength(ch,font=font)+3
 font=bold(42)
 assert all(draw.textlength(line,font=font)<590 for line in lines)
 for line,y in zip(lines,[205,270]):draw.text((45,y),line,font=font,fill=ink,anchor='lt')
 draw.text((45,554),'renalcarematters.com',font=bold(28),fill=ink,anchor='lt')
 draw.text((1172,600),'© renalcarematters.com',font=ImageFont.truetype(str(fonts/'sans-400.ttf'),21),fill=ink,anchor='rs')
 dest=ROOT/'images/og'/('journal-club-'+a.slug+'.jpg');card.save(dest,'JPEG',quality=90,optimize=True,progressive=True);card.save(dest.with_suffix('.webp'),'WEBP',quality=90,method=6);dest.with_suffix('.final').write_text('FLOW layout; original illustration retained; round 2 typography and safe-area repair.\n')
 tile=ImageOps.fit(art,(320,320),method=Image.Resampling.LANCZOS);tilepath=ROOT/'images/journal-club/tiles'/(a.slug+'.webp');tile.save(tilepath,'WEBP',quality=90,method=6)
 for p in [ROOT/'journal-club'/(a.slug+'.html'),ROOT/'journal-club/index.html']:
  s=p.read_text()
  for f in [dest,tilepath]:
   rel='/'+str(f.relative_to(ROOT));v=hashlib.sha256(f.read_bytes()).hexdigest()[:12]
   s=re.sub(re.escape(rel)+r'(?:\?v=[^"\s<>]+)?',lambda m:rel+'?v='+v,s)
  p.write_text(s)
 print('Refreshed card and full-bleed tile:',a.slug)
if __name__=='__main__':main()
