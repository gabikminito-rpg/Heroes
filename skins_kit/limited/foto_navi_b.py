import importlib,glob
from vt import *
from PIL import ImageFont
F=[f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True)];pick=lambda *n:next((f for k in n for f in F if k in f),F[0])
B_=ImageFont.truetype(pick('Fredoka','Baloo','Poppins-Bold','DejaVuSans-Bold','LiberationSans-Bold'),46);S_=ImageFont.truetype(pick('Fredoka','Poppins-Bold','DejaVuSans-Bold','LiberationSans-Bold'),28)
L=[('mary','Mary','Flor de Nochebuena','#123a30','#2a7a5a'),('lana','Lana','Muñeca de nieve','#1a2a5a','#4a78b8'),('brisa','Brisa','Duende del Polo Norte','#4a1620','#a8383e'),('astra','Astra','Reina de hielo','#141a4a','#3a4aa0'),('garra','Freya','Guerrera yeti','#1a2440','#3a6a90'),('ovillo','Aurora','Casita de jengibre','#3a1a3a','#8a4a7a'),('brigid','Bridget','Reina Maga y su rosca','#241248','#5a3a9a')]
import navi_b as navi
CW,CH,Z=760,790,3;O=Image.new('RGB',(CW*2+30,CH*4+50),(18,12,20));d=ImageDraw.Draw(O)
for n,(id,no,sk,c1,c2) in enumerate(L):
    X,Y=(10+(n%2)*(CW+10) if n<6 else (CW*2+30-CW)//2),10+(n//2)*(CH+10);u=np.linspace(0,1,CH//6)[:,None];q=np.clip(np.floor(u*6+B4(CH//6,CW//6,1)*.9)/6,0,1)[...,None];bg=(np.array(K(c1))*(1-q)+np.array(K(c2))*q).astype(np.uint8);im=Image.fromarray(bg).resize((CW,CH),0).convert('RGBA');dd=ImageDraw.Draw(im,'RGBA')
    a=Image.fromarray(np.array(cel(id,'I',0)));a=a.crop(a.getbbox());b=Image.fromarray(getattr(navi,id)());b=b.crop(b.getbbox());y0=CH-46
    a=a.resize((a.width*5//4,a.height*5//4),0);b=b.resize((b.width*Z,b.height*Z),0) if b.height*Z<=CH-136 else b.resize((round(b.width*(CH-136)/b.height),CH-136),0)
    P0=tuple(int(v*.55) for v in K(c2));SO=tuple(int(v*.34) for v in K(c2));dd.rectangle((0,CH-70,CW,CH),fill=(*P0,255));ax=14;bx=CW-24-b.width;bx=min(bx,(CW+250-b.width)//2+20) if b.width<440 else bx
    dd.ellipse((ax+a.width//2-90,y0-10,ax+a.width//2+90,y0+12),fill=(*SO,255));dd.ellipse((bx+b.width//2-170,y0-14,bx+b.width//2+170,y0+20),fill=(*SO,255));im.alpha_composite(a,(ax,y0-a.height));im.alpha_composite(b,(bx,y0-b.height))
    dd.text((26,16),no,font=B_,fill='#fff3d2',stroke_width=5,stroke_fill='#170f0a');dd.text((28,72),sk,font=S_,fill='#ffd84a',stroke_width=4,stroke_fill='#170f0a');O.paste(im.convert('RGB'),(X,Y))
O.save('/tmp/sk/Navidad variante B.png');print(O.size)
