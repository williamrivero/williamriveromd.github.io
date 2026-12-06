"""Spoiler-free card art and stage-specific case boards, from exact case text."""
from tools.clinical_reasoning.render_visuals import Canvas,wrap,ROOT,NAVY,TEAL,GRAY
from tools.clinical_reasoning.content import CASES
out=ROOT/'images/clinical-reasoning'
for i,c in enumerate(CASES):
 s=Canvas(900,500,c['title'],'Fictional Renal Rounds case');s.brand()
 s.text(46,147,c['topic'],808,23,TEAL,True)
 s.text(46,207,c['title'],808,37,NAVY,True)
 for j,label in enumerate(['PRESENTATION','DECISION','REASSESSMENT']):
  x=46+j*280;s.rect(x,365,248,65,'#E2F0EB');s.text(x+16,405,label,220,17,TEAL,True)
 s.text(46,468,'RENAL ROUNDS  /  CASE '+str(i+1).zfill(2),808,16,GRAY)
 s.save(out/(c['slug']+'-tile.svg'))
 for j,stage in enumerate(c['stages']):
  update=c['opening'] if j==0 else c['stages'][j-1][4]
  lines=wrap(update,760,25);height=260+len(lines)*35
  s=Canvas(900,height,'Development '+str(j+1),update);s.brand()
  s.text(46,140,'INITIAL PRESENTATION' if j==0 else 'CLINICAL DEVELOPMENT '+str(j+1),808,24,TEAL,True)
  s.rect(46,176,808,height-215,'#FFFFFF','#C4D2D3')
  s.text(70,217,update,760,25,NAVY,False,35)
  s.save(out/(c['slug']+'-development-'+str(j+1)+'.svg'))
print('Rendered 12 card images and 50 spoiler-free development boards')
