"""Retired 7-day meal plan pages (Dec 20 2026, William): /guides/filipino-ckd-meal-plan and
/tl/pagkain-para-sa-ckd now 301 to Kidney Kitchen. fix() rewrites any link to them.
"""
import re
EN='/guides/filipino-ckd-meal-plan'; TL='/tl/pagkain-para-sa-ckd'
# (old href, old label or None for any) -> (new href, new label) ; new href None = drop the enclosing <p>
M={
 (EN,'Weekly menu'):('/kidney-kitchen/','Kidney Kitchen recipes'),
 (TL,'Lingguhang menu'):('/tl/kidney-kitchen/','Mga resipe sa Kidney Kitchen'),
 (EN,'7-day meal plan →'):('/kidney-kitchen/','Kidney Kitchen recipes →'),
 (TL,'Menu sa 7 araw →'):('/tl/kidney-kitchen/','Mga resipe sa Kidney Kitchen →'),
 (EN+'#diabetes',None):('/guides/filipino-diabetic-diet','Rice portions and diabetes →'),
 (EN+'#galunggong',None):('/kidney-kitchen/pinamalhan-galunggong','Recipe: galunggong poached in vinegar and ginger →'),
 (EN+'#menu','Find monggo on the weekly menu →'):('/kidney-kitchen/ginisang-monggo-hipon-malunggay','Recipe: ginisang monggo with shrimp and malunggay →'),
 (EN+'#menu','Open the 7-day Filipino meal planner →'):('/kidney-kitchen/#week','Plan your week in Kidney Kitchen →'),
 (EN+'#pancit',None):('/kidney-kitchen/pancit-bihon-manok','Recipe: pancit bihon with chicken and vegetables →'),
 (EN+'#pandesal',None):('/kidney-kitchen/','Breakfast and merienda recipes in Kidney Kitchen →'),
 (EN+'#pechay','Pechay and kangkong in the weekly menu →'):('/kidney-kitchen/ginisang-pechay-tofu','Recipe: ginisang pechay with tofu →'),
 (EN+'#pechay','Swapping vegetables in the weekly menu →'):('/guides/pechay-vs-kangkong-ckd','Compare pechay and kangkong →'),
 (EN+'#potassium',None):('/guides/potassium-hyperkalemia-ckd','Planning meals when potassium is high →'),
 (EN+'#sinigang-mix',None):('/guides/nutrition-labels-ckd','Reading sodium on a package label →'),
 (TL+'#ampalaya',None):('/tl/ampalaya-para-sa-ckd',None),
 (TL+'#bangus',None):('/tl/bangus-o-galunggong-para-sa-ckd',None),
 (TL+'#sayote',None):('/tl/sayote-para-sa-ckd',None),
 (TL+'#galunggong','Mga ulam na galunggong at sawsawan →'):('/kidney-kitchen/pinamalhan-galunggong','Resipe: galunggong na pinamalhan sa suka at luya (Ingles) →'),
 (TL+'#galunggong',None):('/tl/galunggong-para-sa-ckd',None),
 (TL+'#diabetes','Dami ng kanin kung may diabetes →'):('/guides/filipino-diabetic-diet','Dami ng kanin kung may diabetes (Ingles) →'),
 (TL+'#diabetes',None):('/tl/kanin-para-sa-ckd','Gabay sa Filipino · Kanin para sa may CKD →'),
 (TL+'#dialysis',None):('/kidney-kitchen/','Kidney Kitchen: piliin ang hemodialysis sa profile para sa tamang dami (Ingles) →'),
 (TL+'#menu','Monggo sa lingguhang menu →'):('/kidney-kitchen/ginisang-monggo-hipon-malunggay','Resipe: ginisang monggo na may hipon at malunggay (Ingles) →'),
 (TL+'#menu','Gabay sa Filipino · Pinakbet at iba pang ulam sa pitong araw →'):('/tl/kidney-kitchen/pinakbet-lower-potassium','Gabay sa Filipino · Pinakbet na mas mababa sa potassium →'),
 (TL+'#menu',None):('/tl/kidney-kitchen/','Gabay sa Filipino · Kidney Kitchen: mga resipe sa Tagalog →'),
 (TL+'#palengke',None):('/tl/kidney-kitchen/','Gabay sa Filipino · Kidney Kitchen: mga resipe sa Tagalog →'),
 (TL+'#pancit',None):('/kidney-kitchen/pancit-bihon-manok','Resipe: pancit bihon na may manok at gulay (Ingles) →'),
 (TL+'#pandesal',None):('/tl/kidney-kitchen/','Mga resipe sa Kidney Kitchen →'),
 (TL+'#pechay','Paano magpalit ng gulay sa menu →'):('/tl/pechay-o-kangkong-para-sa-ckd','Ihambing ang pechay at kangkong →'),
 (TL+'#pechay','Pechay at kangkong sa lingguhang menu →'):('/kidney-kitchen/ginisang-pechay-tofu','Resipe: ginisang pechay na may tokwa (Ingles) →'),
 (TL+'#pechay',None):('/tl/pechay-o-kangkong-para-sa-ckd',None),
 (TL+'#potassium','Gabay sa Filipino · Phosphate additives at pagpili ng pagkain →'):(None,None),
 (TL+'#potassium',None):('/guides/potassium-hyperkalemia-ckd','Pagpaplano ng pagkain kung mataas ang potassium (Ingles) →'),
 (TL+'#protina',None):('/tl/pagkain-sa-bato','Tingnan ang protina sa mga pagkain at pag-usapan ang dami sa dietitian →'),
 (TL+'#sinigang-mix','Pagkuwenta ng sodium sa sinigang mix →'):('/guides/nutrition-labels-ckd','Pagbasa ng sodium sa etiketa (Ingles) →'),
 (TL+'#sinigang-mix','Pagbasa ng sodium sa etiketa →'):('/guides/nutrition-labels-ckd','Pagbasa ng sodium sa etiketa (Ingles) →'),
 (TL+'#sinigang-mix',None):('/tl/skyflakes-para-sa-ckd','Gabay sa Filipino · Pagbasa ng sodium sa etiketa →'),
}
A=re.compile(r'<a\b([^>]*?)href="([^"]*(?:filipino-ckd-meal-plan|pagkain-para-sa-ckd)[^"]*)"([^>]*)>(.*?)</a>',re.S)
def _lab(s):return re.sub(r'<[^>]+>','',s).strip()
def fix(t):
    def rep(m):
        href,inner=m.group(2),m.group(4);l=_lab(inner)
        k=(href,l) if (href,l) in M else (href,None)
        if k not in M: raise ValueError('unmapped retired-plan link: %s %s'%(href,l))
        nh,nl=M[k]
        if nh is None: return '\x00DROP\x00'
        if nl is not None:
            inner=re.sub(r'(<strong>)?[^<]*?(</strong>)?$',lambda z:(z.group(1) or '')+nl+(z.group(2) or ''),inner,count=1) if '<strong>' in inner else nl
        return f'<a{m.group(1)}href="{nh}"{m.group(3)}>{inner}</a>'
    t=A.sub(rep,t)
    return re.sub(r'<p[^>]*>(?:(?!</p>).)*\x00DROP\x00(?:(?!</p>).)*</p>\s*','',t,flags=re.S)
