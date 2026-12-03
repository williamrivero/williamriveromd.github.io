from pathlib import Path
p=Path(__file__).resolve().parent
parts=['part_head.js','part_guide.js','part_caption.js','part_helpers.js','part_scenes.js','tail.js']
s='\n'.join((p/n).read_text() for n in parts).replace('MODULE_DATA',(p/'modules.json').read_text())
s=s.replace('  caption(sc, lt);','  caption(sc, lt);\n  txt("© renalcarematters.com",1250,20,12,NAVY,600,"right");')
(p/'anim.html').write_text(s)
