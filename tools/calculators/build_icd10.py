#!/usr/bin/env python3
"""Build provenance-checked WHO/PhilHealth ICD-10 reference data (requires openpyxl).
Sources are retained verbatim in data/icd10/source. No clinical mappings are inferred.
"""
import argparse,csv,hashlib,io,json,re,zipfile
from pathlib import Path
import xml.etree.ElementTree as ET
ROOT=Path(__file__).resolve().parents[2]
SRC=ROOT/'data/icd10/source'
URLS={'who-2019-claml.zip':'https://icdcdn.who.int/icd10/claml/icd102019en.xml.zip','who-2019-meta.zip':'https://icdcdn.who.int/icd10/meta/icd102019enMeta.zip','philhealth-annex-c.xlsx':'https://www.philhealth.gov.ph/partners/providers/pdf/AnnexC-ClinicalCodeAnnexes.xlsx'}
def packed(obj):return json.dumps(obj,ensure_ascii=False,separators=(',',':'))+'\n'
def plain(e):
    # Separate XML fragments/references while preserving the source wording.
    return re.sub(r'\s+',' ',' '.join(t.strip() for t in e.itertext() if t.strip())).strip()
def rubrics(e,k):return [plain(l) for r in e.findall('Rubric') if r.get('kind')==k for l in r.findall('Label')]
def title(e):return (rubrics(e,'preferredLong') or rubrics(e,'preferred'))[0]
def main():
    import openpyxl
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--check',action='store_true');a=ap.parse_args()
    with zipfile.ZipFile(SRC/'who-2019-claml.zip') as z:xml=z.read('icd102019en.xml')
    root=ET.fromstring(xml);classes={e.get('code'):e for e in root.findall('Class')};cats={c:e for c,e in classes.items() if e.get('kind')=='category'}
    ranges=['A00-B99','C00-D48','D50-D89','E00-E90','F00-F99','G00-G99','H00-H59','H60-H95','I00-I99','J00-J99','K00-K93','L00-L99','M00-M99','N00-N99','O00-O99','P00-P96','Q00-Q99','R00-R99','S00-T98','V01-Y98','Z00-Z99','U00-U99']
    chapters=[{'id':str(i+1).zfill(2),'r':ranges[i],'n':c+' — '+title(e)} for i,(c,e) in enumerate((c,e) for c,e in classes.items() if e.get('kind')=='chapter')]
    def chapter(code):
        p=code[:3]
        found=[c['id'] for c in chapters if c['r'].split('-')[0]<=p<=c['r'].split('-')[1]]
        assert len(found)==1,(code,found)
        return found[0]
    def chain(code):
        out=[]
        while code in classes:
            e=classes[code];p=e.find('SuperClass');code=p.get('code') if p is not None else None
            if code:out.append(code)
        return out
    notes={}
    for code,e in classes.items():
        fields={k:rubrics(e,k) for k in ['inclusion','exclusion','coding-hint','note','definition','text'] if rubrics(e,k)}
        mods=[]
        for m in e.findall('ModifiedBy'):
            mod=root.find("Modifier[@code='"+m.get('code')+"']")
            opts=[{'suffix':x.get('code'),'title':title(x)} for x in root.findall('ModifierClass') if x.get('modifier')==m.get('code')]
            mods.append({'id':m.get('code'),'inherited':m.get('all')=='true','notes':rubrics(mod,'text') if mod is not None else [],'options':opts})
        if fields or mods:notes[code]={'title':title(e),'rubrics':fields,'modifiers':mods}
    with zipfile.ZipFile(SRC/'who-2019-meta.zip') as z:
        raw=z.read('icd102019syst_codes.txt').decode('utf-8-sig')
    meta=list(csv.reader(io.StringIO(raw),delimiter=';'));assert len(meta)==12221
    who={}
    for r in meta:
        assert len(r)==17
        code=r[6].rstrip('+*†');assert re.fullmatch(r'[A-Z]\d{2}(?:\.\d{1,3})?',code),code
        e=cats.get(code);parent=e.find('SuperClass').get('code') if e is not None and e.find('SuperClass') is not None else code[:3]
        who[code]={'c':code,'t':r[8],'ch':r[3],'parent':parent,'kind':'code' if r[1]=='T' else 'category','usage':e.get('usage','') if e is not None else '', 'ancestors':chain(code) if e is not None else [parent]+chain(parent)}
    for code,e in cats.items():
        if code in who:continue
        t=title(e);children=e.findall('SubClass')
        who[code]={'c':code,'t':t,'ch':chapter(code),'parent':e.find('SuperClass').get('code'),'kind':'category' if children else ('reserved' if t.startswith('Emergency use') else 'code'),'usage':e.get('usage',''),'ancestors':chain(code)}
    tabular_count=len(who)
    # Supplementary modifier definitions do not by themselves establish a flat
    # register of assignable codes. Retain every published tabular code and all
    # modifier notes, without manufacturing codes from modifier identifiers.
    # Resolve source usage marks on the already published metadata subdivisions.
    modifier_classes={m.get('code'):[x for x in root.findall('ModifierClass') if x.get('modifier')==m.get('code')] for m in root.findall('Modifier')}
    for code,row in who.items():
        if code in cats:continue
        parent=code[:-1] if len(code.replace('.',''))>4 and code[:-1] in cats else code[:3]
        row['parent']=parent;row['ancestors']=[parent]+chain(parent)
        for ancestor in list(reversed(row['ancestors'])):
            for m in classes[ancestor].findall('ModifiedBy'):
                if ancestor!=parent and m.get('all')!='true':continue
                suffix=code[len(parent):]
                for option in modifier_classes[m.get('code')]:
                    if option.get('code')==suffix and option.get('usage'):
                        row['usage']=option.get('usage')
    assert len(who)==12301
    # Notes and inclusion phrases remain attached to their source nodes, never exclusion-based synonyms.
    for code,row in who.items():
        excluded=list(dict.fromkeys(x.get('code') for n in [code]+row['ancestors'] if n in classes for x in classes[n].findall('ExcludeModifier')))
        if excluded:row['excludedModifiers']=excluded
        synonyms=[]
        for n in [code]+row['ancestors']:
            synonyms.extend(notes.get(n,{}).get('rubrics',{}).get('inclusion',[]))
        row['syn']=list(dict.fromkeys(synonyms))
    wb=openpyxl.load_workbook(SRC/'philhealth-annex-c.xlsx',read_only=True,data_only=True)
    sheet=wb['A1'];source_rows=[];ph={}
    for num,r in enumerate(sheet.iter_rows(min_row=2,values_only=True),2):
        if not r[0]:continue
        rawcode=r[0];assert isinstance(rawcode,str) and re.fullmatch(r'[A-Z]\d{2,5}',rawcode),(num,rawcode)
        c=rawcode[:3]+('.'+rawcode[3:] if len(rawcode)>3 else '')
        assert r[2] in ['Yes','No'] and r[3] in ['Both','Male','Female'],(num,r)
        record={'row':num,'principal':r[2],'sex':r[3],'minAgeYears':r[4],'maxAgeYears':r[5],'minAgeDays':r[6],'mdcName':r[7],'mdc':r[8]}
        source_rows.append({'c':c,'t':r[1],**record})
        if c not in ph:ph[c]={'c':c,'t':r[1],'ch':chapter(c),'kind':'code','rules':[]}
        assert ph[c]['t']==r[1],(c,'conflicting source titles')
        ph[c]['rules'].append(record)
    assert len(source_rows)==14418 and len(ph)==14376
    # Retrieval-only inclusion terms: attach WHO text only when BOTH the code
    # and the unchanged preferred title agree. Do not merge differing editions.
    # The UI labels these terms as WHO context, not Philippine coding policy.
    for code,row in ph.items():
        w=who.get(code)
        if w and row['t'].strip().casefold()==w['t'].strip().casefold():
            terms=w.get('syn',[])
            if terms:row['syn']=terms;row['whoSearchContext']=terms
    assert tabular_count==12301
    metadata={'retrieved':'2026-12-02','who':{'edition':'WHO ICD-10 2019, COVID-expanded ClaML (identifier icd10_20210322)','entries':len(who),'tabularRecords':tabular_count,'metadataRecords':len(meta),'clamlCategories':len(cats),'chapters':len(chapters),'optionalSubdivisions':'Every supplied tabular code is indexed. Supplementary modifier definitions and exclusions are retained as notes, not synthesized into unverified assignable codes.','license':'CC BY-ND 3.0 IGO','source':'https://icdcdn.who.int/icd10/index.html'},'philhealth':{'edition':'PhilHealth PHL-DRG Manual Annex C, sheet A1; workbook modified 2026-05-19','codes':len(ph),'sourceRows':len(source_rows),'note':'Repeated codes retain every source row. MDC/MDC Description headers in A1 are reversed relative to cell types; names and numeric identifiers are preserved in named fields. This is the PHL-DRG diagnosis reference, not a claim-payment guarantee.','source':URLS['philhealth-annex-c.xlsx']},'sources':{name:{'url':url,'sha256':hashlib.sha256((SRC/name).read_bytes()).hexdigest()} for name,url in URLS.items()}}
    outputs={'assets/icd10-who.json':packed(sorted(who.values(),key=lambda x:x['c'])),'assets/icd10-philhealth.json':packed(sorted(ph.values(),key=lambda x:x['c'])),'assets/icd10-who-notes.json':packed(notes),'assets/icd10-chapters.json':packed(chapters),'assets/icd10-provenance.json':packed(metadata),'data/icd10/philhealth-source-rows.json':packed(source_rows)}
    manifest={}
    # Fingerprinted data paths prevent stale codes surviving a release or an offline app update.
    for path,content in list(outputs.items()):
        if not path.startswith('assets/'):continue
        p=Path(path);fp=p.with_name(p.stem+'.'+hashlib.sha1(content.encode()).hexdigest()[:10]+p.suffix).as_posix();outputs[fp]=content;manifest[p.stem]='/'+fp
    outputs['assets/icd10-manifest.json']=packed(manifest)
    widget=(ROOT/'assets/icd10-search-widget.js').read_text().replace('/*__ICD_FILES__*/ {}',packed(manifest).strip())
    css=(ROOT/'assets/icd10-search-widget.css').read_text()
    names={}
    for ext,content in [('js',widget),('css',css)]:
        name='icd10-search-widget.'+hashlib.sha1(content.encode()).hexdigest()[:10]+'.'+ext
        outputs['assets/'+name]=content;names[ext]=name
    for path in ['guides/calc-icd10-search.html','guides/philhealth-acr-to-drg.html']:
        text=(ROOT/path).read_text()
        for ext,name in names.items():
            text=re.sub(r'icd10-search-widget(?:\.[0-9a-f]{10})?\.'+ext,name,text)
        outputs[path]=text
    changes=[]
    for path,content in outputs.items():
        p=ROOT/path
        if not p.exists() or p.read_text()!=content:
            changes.append(path)
            if not a.check:p.parent.mkdir(parents=True,exist_ok=True);p.write_text(content)
    keep=set(outputs)
    for p in (ROOT/'assets').glob('icd10-*.*.*'):
        if re.search(r'\.[0-9a-f]{10}\.(json|css|js)$',p.name) and p.relative_to(ROOT).as_posix() not in keep:
            changes.append(str(p.relative_to(ROOT)))
            if not a.check:p.unlink()
    print('ICD-10:',len(ph),'PhilHealth codes /',len(source_rows),'source rows;',len(who),'WHO entries;',len(chapters),'chapters;',len(changes),'files'+(' would change' if a.check else ' changed'))
    if a.check and changes:raise SystemExit(1)
if __name__=='__main__':main()
