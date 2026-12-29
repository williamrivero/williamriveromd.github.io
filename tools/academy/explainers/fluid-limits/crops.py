from PIL import Image, ImageDraw, ImageFilter
import collections
A={n:Image.open(f'/home/user/fl/im/i-00{n}.png').convert('RGB') for n in (3,4,5)}
C={'drink':(3,(1144,162,1422,446)),'scale':(3,(190,560,434,790)),'talk':(3,(118,168,524,446)),
 'p_water':(4,(505,262,763,592)),'p_coffee':(4,(766,305,1009,592)),'p_soup':(4,(1009,262,1256,592)),'p_ice':(4,(1254,318,1526,592)),
 'mom':(4,(0,240,470,922)),'breath':(5,(268,262,534,471)),'chest':(5,(276,540,520,765)),'salt':(3,(1000,205,1160,440))}
E={'mom':[(448,600,480,760)],'salt':[(1128,290,1160,404),(1138,400,1160,440)],'drink':[(1130,150,1166,290),(1395,150,1430,190),(1140,425,1152,446)],'talk':[(500,160,530,185),(110,160,135,182)],'p_coffee':[(1000,540,1012,592)],'p_soup':[(1000,420,1011,480),(1248,360,1262,440)]}
for k,(n,b) in C.items():
    im=A[n].crop(b); w,h=im.size; bgc=im.getpixel((2,2)) if n==5 else (254,254,254)
    px=im.load(); seen=bytearray(w*h); q=collections.deque()
    ok=lambda p:all(abs(a-c)<=(13 if n==5 else 9) for a,c in zip(p,bgc))
    for x in range(w):
        for y in (0,h-1): q.append((x,y))
    for y in range(h):
        for x in (0,w-1): q.append((x,y))
    m=Image.new('L',(w,h),255); mp=m.load()
    while q:
        x,y=q.popleft()
        if not(0<=x<w and 0<=y<h) or seen[y*w+x]: continue
        seen[y*w+x]=1
        if ok(px[x,y]):
            mp[x,y]=0; q.extend(((x+1,y),(x-1,y),(x,y+1),(x,y-1)))
    for (X0,Y0,X1,Y1) in E.get(k,[]): ImageDraw.Draw(m).rectangle((X0-b[0],Y0-b[1],X1-b[0],Y1-b[1]),fill=0)
    s=3; im=im.resize((w*s,h*s),Image.LANCZOS).filter(ImageFilter.UnsharpMask(3,90,2))
    m=m.filter(ImageFilter.MinFilter(3)).resize((w*s,h*s),Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.5))
    im.putalpha(m); im.save(f'img/{k}.png')
