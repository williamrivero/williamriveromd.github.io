"""Illustrated editorial thumbnails; schematic artwork, not diagnostic imaging."""
from tools.clinical_reasoning.render_visuals import Canvas,ROOT,NAVY,TEAL
from tools.clinical_reasoning.content import CASES
out=ROOT/'images/clinical-reasoning'
icons={
'kidney':'<path d="M95 20C20-15-35 35-35 110s55 125 110 98c40-20 35-55 5-69-30-14-30-44-4-60 29-18 32-45 19-59Z" fill="#CE8275" stroke="#F4BBA1" stroke-width="7"/><path d="M70 112H125V202" fill="none" stroke="#E8C98A" stroke-width="10"/>',
'pill':'<g transform="rotate(-35 60 70)"><rect width="120" height="200" rx="60" fill="#E7E9DF"/><path d="M0 100H120V140a60 60 0 0 1-120 0Z" fill="#43A89E"/><path d="M20 45Q35 16 58 20" fill="none" stroke="white" stroke-width="9" stroke-linecap="round"/></g>',
'machine':'<rect width="165" height="245" rx="18" fill="#D6E9E6"/><rect x="17" y="20" width="131" height="85" rx="8" fill="#153647"/><path d="M27 68h25l12-25 18 44 13-22h40" fill="none" stroke="#83D7BE" stroke-width="5"/><circle cx="50" cy="146" r="22" fill="#278B89"/><circle cx="116" cy="146" r="22" fill="#E1BB7C"/><path d="M45 183h75m-75 20h75" stroke="#678F95" stroke-width="8"/><path d="M30 245v24m105-24v24" stroke="#D6E9E6" stroke-width="12"/>',
'bag':'<path d="M45 0h55v30h35q15 0 15 18v165q0 18-18 18H18q-18 0-18-18V48q0-18 18-18h27Z" fill="#D8EEEB" stroke="#90C9C2" stroke-width="6"/><path d="M8 110q60-22 134 0v100q0 12-14 12H22q-14 0-14-12Z" fill="#8AC8BE"/><path d="M75 231v30q0 40 48 40" fill="none" stroke="#D8EEEB" stroke-width="8"/><path d="M42 70h66m-33-30v60" stroke="#368B89" stroke-width="9"/>',
'heart':'<path d="M85 220C50 180-30 125-20 62-10-5 68-10 85 45c25-55 100-50 111 12 12 65-69 124-111 163Z" fill="#CC7D78" stroke="#F3B5A3" stroke-width="6"/><path d="M0 110h47l18-36 23 78 22-42h67" fill="none" stroke="#FFF0D0" stroke-width="7"/>',
'plate':'<circle cx="85" cy="110" r="108" fill="#D8E9E2"/><circle cx="85" cy="110" r="83" fill="#F7F4E8"/><path d="M85 34v152M85 110h80" stroke="#C4D8CE" stroke-width="4"/><ellipse cx="48" cy="111" rx="25" ry="51" fill="#DDBD7C"/><circle cx="120" cy="76" r="23" fill="#75AE87"/><path d="M103 143q25-33 43 0-15 30-43 0" fill="#D0927E"/>',
'clipboard':'<rect width="170" height="240" rx="18" fill="#EBE9DA"/><rect x="45" y="-10" width="80" height="35" rx="9" fill="#91BDB1"/><path d="M30 65l9 10 20-25m-29 75 9 10 20-25m-29 75 9 10 20-25" fill="none" stroke="#218D83" stroke-width="7"/><path d="M78 65h62m-62 60h62m-62 60h62" stroke="#9AB6B3" stroke-width="8"/>',
'lab':'<path d="M20 0h100v20h-15v115l47 80q15 30-15 30H3q-30 0-15-30l47-80V20H20Z" fill="#CFEBE6" stroke="#8CBEB9" stroke-width="5"/><path d="M18 171h104l29 49q7 15-12 15H1q-20 0-12-15Z" fill="#64AAA4"/><circle cx="55" cy="190" r="10" fill="#E6F1DD"/><circle cx="96" cy="213" r="7" fill="#E6F1DD"/>',
'clock':'<circle cx="85" cy="115" r="105" fill="#E8E9D9" stroke="#8ABBB2" stroke-width="9"/><path d="M85 40v75l50 35" fill="none" stroke="#237E7D" stroke-width="12" stroke-linecap="round"/><circle cx="85" cy="115" r="10" fill="#D4AA6A"/>',
'shield':'<path d="M85 0L185 40v75q0 80-100 135Q-15 195-15 115V40Z" fill="#75B7AA" stroke="#B2DDD0" stroke-width="7"/><path d="M85 55v120M25 115h120" stroke="#E9F0DD" stroke-width="25"/>'}
scenes=[('kidney','pill'),('machine','heart'),('kidney','lab'),('lab','clock'),('machine','clock'),('machine','clipboard'),('machine','shield'),('kidney','shield'),('bag','lab'),('clipboard','kidney'),('plate','kidney'),('heart','kidney')]
def main():
    for i,(c,(a,b)) in enumerate(zip(CASES,scenes)):
     s=Canvas(900,500,c['topic']+' illustration','Editorial illustration for a fictional nephrology case; not diagnostic imaging.')
     s.parts.append('<defs><linearGradient id="bg" x2="1" y2="1"><stop stop-color="#102941"/><stop offset="1" stop-color="#21565B"/></linearGradient></defs><rect width="900" height="500" fill="url(#bg)"/><circle cx="620" cy="210" r="270" fill="#77C9B4" opacity=".06"/><circle cx="240" cy="280" r="180" fill="#9ED9C7" opacity=".08"/>')
     s.parts.append('<path d="M80 370H820" stroke="#A6DBCF" stroke-opacity=".18" stroke-width="2"/>')
     s.parts.append('<g transform="translate(220 100) scale(1.12)">'+icons[a]+'</g><g transform="translate(540 145) scale(.78)">'+icons[b]+'</g>')
     s.parts.append('<path d="M430 246h62m-14-14 14 14-14 14" fill="none" stroke="#A9D9CA" stroke-width="5" stroke-linecap="round"/>')
     s.text(45,440,c['topic'].upper(),810,22,'#D3EBE3',True)
     s.text(45,475,'RENAL ROUNDS  /  '+str(i+1).zfill(2),810,16,'#9BBDBE')
     # Canonical mark, unchanged, on a light inset.
     from tools.clinical_reasoning.render_visuals import LOGO
     s.rect(40,30,62,62,'#FAF7F0',r=12)
     s.parts.append(f'<image x="48" y="38" width="46" height="46" href="data:image/png;base64,{LOGO}"/>')
     s.save(out/(c['slug']+'-illustration.svg'))
    print('Rendered 12 illustrated card thumbnails')

if __name__=='__main__':
    main()
