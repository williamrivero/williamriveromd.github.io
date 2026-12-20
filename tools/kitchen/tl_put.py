import json,sys
# usage: put.py slug|ui  < json dict
slug=sys.argv[1]; T=json.load(sys.stdin)
p='tools/kitchen/tl/'+('ui.json' if slug=='ui' else slug+'.json')
d=json.load(open(p)); d['node'].update(T); json.dump(d,open(p,'w'),ensure_ascii=False,indent=1); print(slug,len(T))
