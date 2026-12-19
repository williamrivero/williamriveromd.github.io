"""Portion tuning after the label check (stage 4 ND and HD example profiles). Idempotent via r['tuned']."""
import json, glob
OUT='/home/user/williamrivero/williamriveromd.github.io/tools/kitchen/recipes/'
ND={'gyeran-mari':{'egg_white':33},'oyakodon':{'chicken_thigh':15,'egg':35},'bibimbap-chicken':{'chicken_breast':10,'egg':35},
    'chicken-burger-homemade':{'chicken_breast':25},'chicken-kare-kare':{'chicken':25},'thai-green-curry-light':{'chicken_breast':20},'arroz-con-pollo':{'chicken':30}}
TO_PLATE={'oyakodon':('egg',50,35,50)}  # pot egg -> per-plate egg
for f in sorted(glob.glob(OUT+'*.json')):
    r=json.load(open(f))
    if r.get('tuned'): continue
    s=r['slug']
    for i in r['ingredients']:
        if s in TO_PLATE and i['food']==TO_PLATE[s][0] and not i.get('plate'):
            _,fam,nd,hd=TO_PLATE[s]; i.pop('g',None); i.pop('household',None); i['role']='protein'; i['plate']=dict(family=fam,nd=nd,hd=hd); i.setdefault('refuse',0)
        if i.get('plate'):
            if i['food'] in ND.get(s,{}): i['plate']['nd']=ND[s][i['food']]
            hd=i['plate']['hd']
            if hd>=80 and i['food'] not in ('egg','egg_white'): i['plate']['hd']=int(round(hd*0.8/5)*5)
    r['tuned']=1
    json.dump(r,open(f,'w'),ensure_ascii=False,indent=1)
print('ok')
