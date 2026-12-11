"""Build lightweight, scalable illustrations for the Arcade's eleven game tiles.
Run before build_landing.py. The existing game cards remain the catalog source.
"""
from pathlib import Path
from html import escape
import hashlib, re
from bs4 import BeautifulSoup
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'images/arcade'; OUT.mkdir(parents=True,exist_ok=True)
# One-colour watermark of the approved care-in-hand mark (Dec 9 2026): the mark is cut out of a
# mask (disc and hand open, kidney and pyramids cut) and filled with the tile's mint tint.
_mark=re.sub(r'^.*?<svg[^>]*>|</svg>\s*$','',(ROOT/'brand/care-loop-v2/master/rcm-symbol-color.svg').read_text(),flags=re.S)
_mark=(_mark.replace('<title>Renal Care Matters</title>','').replace('#008C82','#071B42').replace('#E8CF86','#FFFFFF').replace('#FAF7F0','#FFFFFF')
       .replace('id="hand-back" ','id="hand-back" stroke="#FFFFFF" stroke-width="5" stroke-linejoin="round" ')
       .replace('#FFFFFF','#000000').replace('#071B42','#FFFFFF'))
for _i in ('kclip','disc','wave-teal','hand-back','pyramids','fingers-front'):
    _mark=_mark.replace(f'id="{_i}"',f'id="{_i}-wm"').replace(f'url(#{_i})',f'url(#{_i}-wm)')
LOGO=('<svg x="0" y="0" width="300" height="300" viewBox="0 0 300 300" overflow="visible">'
      f'<mask id="wm" maskUnits="userSpaceOnUse" x="0" y="0" width="300" height="300">{_mark}</mask>'
      '<rect width="300" height="300" fill="#b8e8de" mask="url(#wm)"/></svg>')

def circle(x,y,r,fill,extra=''):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" {extra}/>'
def rect(x,y,w,h,fill,rx=8,extra=''):return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" {extra}/>'
def path(d,stroke,width=3,fill='none',extra=''):return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def text(x,y,t,size=18,color='#d4f7ef',extra=''):return f'<text x="{x}" y="{y}" fill="{color}" font-family="Arial,sans-serif" font-size="{size}" font-weight="700" text-anchor="middle" {extra}>{escape(t)}</text>'
def drop(x,y,scale=1):return f'<g transform="translate({x} {y}) scale({scale})">'+path('M0 -38C-8 -21 -27 -4 -27 14A27 27 0 0 0 27 14C27 -4 8 -21 0 -38','#b4fff0',1,'url(#mint)')+path('M-14 1Q-21 13 -15 22','#e2fff9',4)+circle(-8,13,2.5,'#164b57')+circle(8,13,2.5,'#164b57')+path('M-6 23Q0 28 6 23','#164b57',2)+'</g>'
def spark(x,y,color='#b0ddd9'):return path(f'M{x-4} {y}h8M{x} {y-4}v8',color,1.5)
def orb(x,y,r,fill='url(#mint)'):
 return circle(x,y,r*1.65,fill,'opacity=".035"')+circle(x,y,r*1.25,fill,'opacity=".08"')+circle(x,y,r,fill)+path(f'M{x-r*.6} {y-r*.2}Q{x-r*.4} {y-r*.75} {x+r*.1} {y-r*.7}','#ffffff',2,extra='opacity=".45"')
def tile(x,y,ch,fill='#d5eee6',ink='#1b4e52',size=30):return rect(x,y,size,size,fill,6)+text(x+size/2,y+size*.72,ch,size*.58,ink)
def scene(name,body,top='#0b2034',bottom='#154e53'):
 defs=f'''<defs><linearGradient id="bg" x2="1" y2="1"><stop stop-color="{top}"/><stop offset="1" stop-color="{bottom}"/></linearGradient><radialGradient id="mint" cx=".3" cy=".2" r=".85"><stop stop-color="#f0fff3"/><stop offset=".45" stop-color="#a9f5d9"/><stop offset="1" stop-color="#2aabac"/></radialGradient><radialGradient id="violet" cx=".28" cy=".23" r=".85"><stop stop-color="#f0dfff"/><stop offset=".5" stop-color="#baa0eb"/><stop offset="1" stop-color="#6655a4"/></radialGradient><radialGradient id="blue" cx=".3" cy=".2" r=".85"><stop stop-color="#d7faff"/><stop offset=".45" stop-color="#75c6ea"/><stop offset="1" stop-color="#266791"/></radialGradient><linearGradient id="paper" x2=".8" y2="1"><stop stop-color="#fff9e9"/><stop offset="1" stop-color="#cbded0"/></linearGradient></defs>'''
 return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 300"><title>{escape(name)} — illustrated game preview</title>{defs}<path fill="url(#bg)" d="M0 0h600v300H0z"/>'+body+f'<g transform="translate(554 254) scale(.07)" opacity=".5">{LOGO}</g></svg>'
ART={}
# A maze that leads toward the water guardian, with drops and a pursuing stone.
b=path('M35 76h125v40h75V76h125v40h72V76h130M35 228h125v-42h75v42h125v-42h72v42h130','#071c2c',22)+path('M35 72h125v40h75V72h125v40h72V72h130M35 224h125v-42h75v42h125v-42h72v42h130','#327d87',10)+path('M35 72h125v40h75V72h125v40h72V72h130','#6bd2c2',2,extra='opacity=".45"')
for x in [67,100,135,170,205,335,370,405,440]: b+=circle(x,149,4,'#a1edd5')
b+=circle(272,150,49,'#c8f875','opacity=".045"')+circle(272,150,36,'#c8f875','opacity=".07"')+circle(272,150,26,'#cefa79')+circle(280,143,3,'#214f41')+circle(280,157,3,'#214f41')+path('M492 128l22 8 12 21-15 19-26-2-14-22Z','#ffc3a0',2,'#ed8d7b')+path('M490 139l10 8-5 15M510 148l-10-1','#c55b63',2)+drop(302,82,.35)+spark(60,197)
ART['stone-run']=scene('Stone Run',b)
# A diagonal flight path gives the spacecraft a destination.
b=''.join(circle(x,y,r,'#c9d5ef',f'opacity="{o}"') for x,y,r,o in [(37,92,1,.6),(82,205,2,.5),(143,65,1,.7),(188,236,1,.6),(334,63,2,.5),(428,235,1,.8),(551,192,2,.7),(469,80,1,.6)])
b+=path('M110 280Q220 240 350 60','#366482',55,extra='opacity=".12"')+path('M105 280Q220 240 350 60','#6ee5d5',2,extra='opacity=".2" stroke-dasharray="4 12"')
for x,y,r in [(132,111,23),(424,105,34),(485,204,18)]:
 b+=circle(x,y,r+9,'#6fa5c1','opacity=".1"')+circle(x,y,r,'url(#violet)', 'stroke="#c6b8eb" stroke-width="2" stroke-dasharray="3 5"')+circle(x-7,y-4,4,'#656291')+circle(x+8,y+7,6,'#656291')
b+='<g transform="translate(285 160) rotate(24)">'+path('M-13 34Q0 110 13 34','#70f3de',0,'#70f3de',extra='opacity=".15"')+path('M-8 35 0 79 8 35','#ffcf83',0,'#ffcf83')+path('M0 -58 36 32 10 24 0 40 -10 24 -36 32Z','#d0ffff',2,'#e9fbef')+path('M0 -30 12 4 -12 4Z','#398d9a',0,'url(#blue)')+'</g>'+path('M331 81l6-17M351 105l6-17','#b5fff2',3)+spark(83,152)+spark(525,95)
ART['star-harbor']=scene('Star Harbor',b,'#11182f','#123b54')
# A guardian about to knock out a fort support.
b=path('M0 250Q135 205 300 238T600 218V300H0Z','#264f51',0,'#264f51')+path('M40 238H565','#729e83',3)
b+=path('M115 238v-69m-20-32 20 37 22-37','#a18c67',12)+path('M95 137l20 15 22-15','#efd09b',3)
b+=path('M148 132Q260 22 377 142','#c7ddad',3,extra='stroke-dasharray="2 13"')
for x in [368,467]:b+=rect(x,163,19,73,'#668f94',3)+path(f'M{x+4} 169v59','#aad1c7',2)
b+=rect(355,151,145,15,'#d1c591',3)+rect(384,102,16,49,'#8eaaa0',2)+rect(454,102,16,49,'#8eaaa0',2)+rect(375,91,103,13,'#ded4a3',3)
for x,y in [(426,74),(424,211)]:b+=orb(x,y,21,'url(#violet)')+circle(x-6,y-2,2,'#faf3ff')+circle(x+6,y-2,2,'#faf3ff')
b+=drop(139,139,.68)+spark(321,94,'#efd399')+path('M327 167l-12 6M333 187l-10 12','#edcb79',3)
ART['nephron-knockdown']=scene('Nephron Knockdown',b,'#122d37','#38605a')
# Quiet depth, concentric currents, and a luminous focal orb.
b=''.join(f'<ellipse cx="302" cy="163" rx="{r}" ry="{r*.43}" fill="none" stroke="#8fdad1" stroke-opacity=".1" transform="rotate(-18 302 163)"/>' for r in [110,190,280])
for x,y,r,fill in [(305,156,55,'url(#mint)'),(151,98,27,'url(#violet)'),(444,182,37,'url(#blue)'),(172,215,18,'url(#mint)'),(416,93,12,'#eccc85')]:b+=orb(x,y,r,fill)
b+=''.join(circle(x,y,2,'#a2e6d7','opacity=".5"') for x,y in [(84,178),(227,73),(370,239),(509,115),(223,221)])
ART['lumen']=scene('Lumen',b,'#071f32','#175253')
# Fixed letter cells, a real straight highlight, and a paper puzzle surface.
b=rect(170,58,258,207,'#0c3736',15,extra='opacity=".12"')+rect(160,48,258,207,'url(#paper)',15)+path('M184 65h54','#8ab7a5',3)+circle(395,66,3,'#9dbca8')
rows=['KIDNEY','AURINE','LPLASM','IHEART','UFLOWS','MNEPHR']
b+=rect(178,79,222,26,'#8bd4bc',13)
for j,row in enumerate(rows):
 for i,ch in enumerate(row):b+=text(195+i*37,98+j*27,ch,20,'#275b57')
b+=path('M111 170q-20-45-50-52q0 43 37 63M111 183q20-42 43-45q-1 38-33 52','#7cae93',1,'#98bfa5')+path('M111 231v-61','#659d88',3)+path('M450 205l36 36','#bc9a64',14)+circle(441,190,24,'#e5f8e8','stroke="#638e7a" stroke-width="6" fill-opacity=".5"')+spark(473,110,'#75a591')
ART['renal-word-search']=scene('Renal Word Search',b,'#d7e8dd','#a9cdbc')
# Letter wheel connected to a crossword, with readable equal-sized cells.
b=path('M30 257Q160 203 254 249T600 223','#145659',30,extra='opacity=".35"')+circle(412,158,83,'#8bcfbd','opacity=".06"')+circle(412,158,72,'none','stroke="#a2ddcd" stroke-opacity=".25"')
for i,ch in enumerate('UREA'):b+=tile(108+i*37,85,ch,'#bcebd7',size=32)
for y,ch in [(122,'E'),(159,'N'),(196,'A'),(233,'L')]:b+=tile(145,y,ch,'#406e70','#e3f6e7',32)
b+=path('M412 99 471 158 412 217 353 158Z','#95e5cc',3,extra='opacity=".55"')
for x,y,ch in [(412,99,'U'),(471,158,'R'),(412,217,'E'),(353,158,'A')]:b+=circle(x,y,23,'url(#mint)')+text(x,y+8,ch,23,'#184e52')
b+=spark(294,98,'#edcb79')+spark(529,197,'#edcb79')
ART['renal-lexicon']=scene('Renal Lexicon',b,'#0b263d','#19615b')
# A stream with cargo and a courier, styled as a game rather than anatomy.
b=path('M115 315Q200 222 283 156T393 -25','#1a646a',180)+path('M115 315Q200 222 283 156T393 -25','#4faca6',2,extra='stroke-dasharray="8 13"')+path('M35 310Q117 200 204 131T309 -20','#5ab0a4',3,extra='opacity=".4"')+path('M205 320Q280 251 356 189T471 -14','#5ab0a4',3,extra='opacity=".4"')
for x,y,ch in [(193,126,'G'),(386,112,'H₂O'),(402,222,'Na⁺')]:b+=circle(x,y,22,'#153f50','stroke="#87d9c7" stroke-width="2"')+text(x,y+6,ch,15,'#b9f4df')
b+=path('M242 237l-17 17M256 245l-12 15M234 223l-15 10','#9ddfc9',3,extra='opacity=".5"')+drop(282,179,1.05)+spark(123,215)+spark(475,150)
ART['nephron-runner']=scene('Nephron Runner',b,'#0b2b40','#17625d')
# An evidence board with a weight trend enlarged by the detective's lens.
b=path('M120 97 302 120 457 82M302 120 422 223','#be926e',2,extra='opacity=".55"')
b+='<g transform="rotate(-8 260 159)">'+rect(158,70,215,192,'#446d65',10,extra='opacity=".15"')+rect(150,62,215,192,'url(#paper)',10)+rect(218,57,76,16,'#80a99a',5)+text(257,100,'CASE FILE',12,'#65887d')+path('M179 133h154M179 163h154M179 193h154M179 223h154','#b9d1bf',1)+path('M180 197 213 179 245 184 279 145 328 134','#268f82',4)+circle(279,145,4,'#268f82')+'</g>'
b+=rect(399,75,62,48,'#d4dba9',4)+path('M413 90h31M413 102h22','#919f7b',3)+path('M400 195l42 43','#193f50',17)+circle(363,158,48,'#e3fff0','fill-opacity=".25" stroke="#224a57" stroke-width="10"')+path('M334 140Q342 120 362 120','#f5fff6',4,extra='opacity=".8"')+text(363,173,'?',39,'#19675f')+circle(120,97,4,'#c37e66')
ART['dry-weight-detective']=scene('Dry Weight Detective',b,'#c8dcd0','#8fb9ab')
# Laboratory doors and a blood-gas clue; the reading is a fictional puzzle sample.
b=path('M0 247 300 200 600 247M75 300 245 200M525 300 355 200','#796f9b',1,extra='opacity=".3"')
for x in [331,406,481]:b+=rect(x,66,60,157,'#141f37',4,extra='stroke="#5f5c85" stroke-width="2"')+rect(x+6,73,48,143,'#232f49',3)+circle(x+48,150,3,'#ebca83')
b+=path('M335 69v150','#88dfc5',3)+rect(90,85,203,134,'#091c2b',12,extra='stroke="#7c80a8" stroke-width="2"')+text(126,118,'pH',17,'#b6a9e4')+text(209,165,'7.29',45,'#f4ce8c')+path('M110 189h17l7-12 11 21 10-9h110','#83d9c3',2)+circle(276,99,3,'#8ce5c8')+path('M258 234h52m-16-8v16m-10-16v16','#e3bd78',5)+circle(246,234,10,'none','stroke="#e3bd78" stroke-width="4"')
ART['acid-base-escape-room']=scene('Acid–Base Escape Room',b,'#171d36','#3b375b')
# Alternating molecular traffic, stepping stones, and a droplet mid-crossing.
b=''
for y,fill in [(45,'#316a60'),(91,'#163d50'),(148,'#316a60'),(195,'#163d50'),(250,'#316a60')]:b+=rect(-5,y,610,45,fill,0)
for x,y in [(105,115),(387,115),(474,218),(166,218)]:
 b+=rect(x-29,y-8,58,16,'#55958e',8)+circle(x-25,y,13,'url(#blue)')+circle(x+25,y,13,'url(#blue)')+path(f'M{x-16} {y}h32','#a2c9cd',3)
for x,y in [(257,235),(279,177),(311,68)]:b+=f'<ellipse cx="{x}" cy="{y}" rx="24" ry="10" fill="#a6d8ab" opacity=".45"/>'
b+=path('M254 223 267 201M300 102 310 85','#e4e8b7',3,extra='stroke-dasharray="2 7"')+drop(285,141,.88)+spark(448,172,'#b9dbb0')
ART['nephron-crossing']=scene('Nephron Crossing',b,'#173745','#316a60')

# A market stall awning over a plate of rice, vegetables and fruit, under a calm teal sky.
b=rect(60,215,480,26,'#2f6a5d',6)+rect(70,241,460,10,'#1d4a45',3)
b+=path('M92 70h416l22 52H70Z','#e9d9a6',2,'#e9d9a6')
for k in range(8):b+=path(f'M{92+k*52} 70l-11 52h52l11-52Z','#d9795c',0,'#d9795c' if k%2==0 else '#f4ecd0')
b+=rect(92,122,416,8,'#8a6a43',3)+rect(104,130,10,85,'#8a6a43',3)+rect(486,130,10,85,'#8a6a43',3)
for x,fill in [(160,'#e9a23b'),(200,'#9fd47a'),(240,'#e76f51'),(360,'#f2c14e'),(400,'#7cc27d'),(440,'#c2565b')]:b+=circle(x,200,17,fill)+path(f'M{x-8} {196}Q{x-2} {188} {x+8} {192}','#ffffff',2,extra='opacity=".4"')
b+=f'<ellipse cx="300" cy="196" rx="74" ry="22" fill="#f5efdc"/><ellipse cx="300" cy="192" rx="56" ry="15" fill="#dfeadf"/>'
b+=circle(282,188,9,'#fbf8ec')+circle(300,185,9,'#fbf8ec')+circle(318,189,9,'#fbf8ec')+circle(292,176,8,'#9fd47a')+circle(310,177,8,'#e9a23b')
b+=spark(48,60)+spark(560,90)+spark(530,172,'#b9dbb0')
ART['palengke-plate']=scene('Palengke Plate',b,'#143647','#2c6a60')
# Kasama: an ivory page with a glass, a marked bottle and two hands as one ink line.
b=rect(150,40,300,220,'#faf7f0',14)+rect(150,196,300,64,'#e9d8a6',0,'opacity=".7"')
b+=path('M214 120l8 76h36l8-76Z','#1f3864',3,'#bfd9d2')+path('M219 166h42','#1f3864',2)
b+=path('M322 96h28v16q14 8 14 24v60h-56v-60q0-16 14-24Z','#1f3864',3,'#faf7f0')+path('M308 150h56M308 168h56M308 186h56','#c55a11',2)
b+=path('M176 236q40-22 82-8q30-16 62-4q26-8 52 6','#1f3864',3)+circle(396,84,10,'#f3c9a8')
b+=spark(96,80)+spark(520,120)+spark(500,220,'#f3c9a8')
ART['kasama']=scene('Kasama',b,'#1f3864','#1a6b72')

# Christmas Live: a shared tree, phone answers, and a little gold podium.
b=path('M295 48 237 140h28l-58 77h176l-58-77h28Z','#5fba99',2,'#276d57')+rect(284,216,22,35,'#d6b16d',3)
for x,y in [(295,98),(273,147),(316,160),(256,193),(329,197)]: b+=circle(x,y,7,'#f1d48a')
b+=text(295,56,'★',38,'#f1d48a')+rect(80,90,92,153,'#c0f0d3',14)+rect(88,102,76,126,'#163b38',8)
for y,t in [(134,'A'),(169,'B'),(204,'C')]: b+=rect(98,y-18,55,27,'#34675a',5)+text(125,y,t,17,'#f8faf2')
b+=rect(420,177,48,65,'#d7b66e',5)+rect(474,204,42,38,'#739f92',5)+rect(375,215,38,27,'#739f92',5)+text(445,164,'★',32,'#f1d48a')
for x,y in [(55,64),(190,58),(405,80),(537,128)]: b+=spark(x,y,'#f1d48a')
ART['christmas-live']=scene('Christmas Live!',b,'#0b2526','#245b48')

def build():
 page=ROOT/'renal-arcade.html';source=page.read_text();soup=BeautifulSoup(source,'html.parser')
 for card in soup.select('.game-card'):
  key=card['data-game-id'];svg=ART[key];(OUT/f'{key}.svg').write_text(svg)
  version=hashlib.sha256(svg.encode()).hexdigest()[:10]
  title=escape(card.h3.get_text().upper())
  art=f'<div class="game-art arcade-art"><img class="arcade-scene" src="/images/arcade/{key}.svg?v={version}" width="600" height="300" alt="" loading="lazy" decoding="async"><span class="art-caption">{title}</span></div>'
  # Keep every byte outside the catalog artwork intact.
  start=source.index('<article',source.index('<section class="library"'))
  match=re.search(r'<article\b[^>]*data-game-id="'+re.escape(key)+r'"[^>]*>',source[start:])
  a=start+match.end();body=source.index('<div class="game-body">',a)
  source=source[:a]+art+source[body:]
 version=hashlib.sha256((ROOT/'assets/renal-arcade.css').read_bytes()).hexdigest()[:10]
 source=re.sub(r'renal-arcade.css\?v=[^" ]+', 'renal-arcade.css?v='+version,source)
 page.write_text(source)
 print(f'Built {len(ART)} illustrated Arcade tiles.')
if __name__=='__main__':build()
