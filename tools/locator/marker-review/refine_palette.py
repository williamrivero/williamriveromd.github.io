"""Reproducible constrained palette search; writes only review palette choices."""
import colorsys,random,math,json
from check_marker_palette import lab,sim,contrast,ROOT
random.seed(1756)
p=json.loads((ROOT/'marker-palette.json').read_text()); rows=p['markers']
# Hue windows retain the requested identities. Hospital and site teal are fixed.
windows=[None,(95,140),(192,204),(278,300),(40,52),(176,187),(350,360),None,(198,218),(325,345),(29,38),(252,268),(12,24),(320,333),(22,32),(90,125),(230,245)]
candidates=[]
for i,r in enumerate(rows):
 cs=[r['color']['Light']]
 if windows[i]:
  for _ in range(350):
   h=random.uniform(*windows[i])/360;s=random.uniform(.3,1);v=random.uniform(.28,.83);c='#'+''.join(f'{round(x*255):02X}' for x in colorsys.hsv_to_rgb(h,s,v))
   if i==8 and s>.42: continue
   if i in (10,12) and v<.60: continue
   if i==2 and v<.60: continue
   if i==5 and v<.40: continue
   if 4.6<=contrast('#ffffff',c)<=13: cs.append(c)
 candidates.append([(c,[lab(c),lab(sim(c,'deuteranopia')),lab(sim(c,'protanopia'))]) for c in sorted(set(cs))])
state=[next(x for x in cs if x[0]==r['color']['Light']) for cs,r in zip(candidates,rows)]
def penalty(a,b): return sum(max(0,12-math.dist(x,y))**2 for x,y in zip(a[1],b[1]))
for cycle in range(12):
 for i in random.sample(range(17),17):
  state[i]=min(candidates[i],key=lambda c:sum(penalty(c,b) for j,b in enumerate(state) if j!=i))
choices={r['type']:s[0] for r,s in zip(rows,state)}
(ROOT/'refined-colors.json').write_text(json.dumps(choices,indent=2)+'\n');print(choices)
