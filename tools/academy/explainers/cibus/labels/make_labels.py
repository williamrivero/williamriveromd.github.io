"""Label photos for the Cibus explainer camera (Dec 12 2026): python3 make_labels.py <out dir>.
A printed Nutrition Facts panel and ingredient list with the scanner's own fictional hotdog sample text (assets/ckd-label.js
SAMPLES.hotdog), and an EAN-13 of 4807770600043 (the Open Food Facts product in ../offdata). make.sh turns each into a .y4m
that Chrome's fake camera plays."""
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
OUTD = sys.argv[1] if len(sys.argv) > 1 else '/tmp/cibus/labels'; os.makedirs(OUTD, exist_ok=True)
F='/usr/share/fonts/truetype/dejavu/'
def f(n,s): return ImageFont.truetype(F+n,s)
B,R=f('DejaVuSans-Bold.ttf',40),f('DejaVuSans.ttf',34)
# Nutrition Facts panel (portrait), values = the page's own fictional hotdog sample
W,H=760,800; im=Image.new('RGB',(W,H),'#fbfaf5'); d=ImageDraw.Draw(im)
x0,y=60,60; d.rectangle([40,40,W-40,H-60],outline='black',width=5)
d.text((x0,y),'Nutrition Facts',font=f('DejaVuSans-Bold.ttf',64),fill='black'); y+=90
d.text((x0,y),'Serving size 1 piece (45 g)',font=R,fill='black'); y+=52
d.rectangle([x0,y,W-60,y+14],fill='black'); y+=30
d.text((x0,y),'Amount per serving',font=f('DejaVuSans-Bold.ttf',30),fill='black'); y+=50
rows=[('Energy','140 kcal'),('Total Fat','12 g'),('Total Carbohydrate','3 g'),('Protein','5 g'),('Sodium','480 mg')]
for k,v in rows:
    d.line([x0,y-8,W-60,y-8],fill='black',width=2); d.text((x0,y),k,font=B,fill='black'); d.text((W-60,y),v,font=R,fill='black',anchor='ra'); y+=78
d.rectangle([x0,y,W-60,y+10],fill='black')
im.save(OUTD+'/panel_flat.png')
# Ingredient list (landscape strip)
W2,H2=760,900; im2=Image.new('RGB',(W2,H2),'#fbfaf5'); d2=ImageDraw.Draw(im2)
txt="INGREDIENTS: Mechanically deboned chicken, pork, water, textured soy protein, salt, sugar, potato starch, sodium tripolyphosphate (451), potassium lactate, monosodium glutamate, spices, sodium erythorbate, sodium nitrite (250), color (Allura Red, 129), smoke flavor."
import textwrap
yy=50
for line in textwrap.wrap(txt,32):
    d2.text((50,yy),line,font=f('DejaVuSans.ttf',38),fill='black'); yy+=56
im2.save(OUTD+'/ing_flat.png')
# "photo" versions: placed on a kitchen-table background, slight rotation + blur + light gradient
def photo(src,out,size,rot):
    s=Image.open(src); bg=Image.new('RGB',size,'#6b5a48'); dd=ImageDraw.Draw(bg)
    for i in range(0,size[1],6): dd.line([0,i,size[0],i],fill=(107-i%30//3,90-i%20//4,72))
    s=s.rotate(rot,expand=True,fillcolor='#6b5a48',resample=Image.BICUBIC)
    sc=min(size[0]*0.66/s.width,size[1]*0.7/s.height); s=s.resize((int(s.width*sc),int(s.height*sc)),Image.LANCZOS)
    bg.paste(s,((size[0]-s.width)//2,(size[1]-s.height)//2)); bg=bg.filter(ImageFilter.GaussianBlur(0.6)); bg.save(out,quality=92)
photo(OUTD+'/panel_flat.png',OUTD+'/panel_photo.jpg',(900,1200),1.5)
photo(OUTD+'/ing_flat.png',OUTD+'/ing_photo.jpg',(900,1200),-1.2)
import barcode
from barcode.writer import ImageWriter
barcode.get('ean13', '480777060004' if os.environ.get('CIBUS_REAL') == '1' else '480000000555', writer=ImageWriter()).save(OUTD + '/bc', options={'module_width': 0.5, 'module_height': 22, 'font_size': 14, 'text_distance': 6, 'quiet_zone': 4})
b = Image.open(OUTD + '/bc.png').convert('RGB'); bg = Image.new('RGB', (900, 1200), '#c9a227'); d = ImageDraw.Draw(bg)
for i in range(0, 1200, 40): d.rectangle([0, i, 900, i + 18], fill='#d4ad35')
card = Image.new('RGB', (b.width + 60, b.height + 60), 'white'); card.paste(b, (30, 30))
card = card.resize((560, int(card.height * 560 / card.width))); bg.paste(card, ((900 - 560) // 2, (1200 - card.height) // 2)); bg.save(OUTD + '/bc_photo.jpg', quality=92)
print('labels in', OUTD)
