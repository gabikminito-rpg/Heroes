from kit import *
from s1 import L1
from s2 import L2
from s3 import L3
from s4 import L4
from PIL import ImageFont
T={**L1,**L2,**L3,**L4}
N=[('lienza','Lienza','Grafitera','3a1a6e','c83a9a'),('atena','Atena','Búho de medianoche','101642','4a58b0'),('lubu','Lubu','Dragón de jade','0a3a30','2a9a6a'),('kagura','Kagura','Festival de faroles','1a1444','b8481a'),('dakota','Dakota','Vaquera galáctica','14103a','8a34b0'),('solenne','Solenne','Eclipse','0e0a1e','6a3aa0'),('hiedra','Hiedra','Reina del otoño','3a1410','c05a1c'),('perla','Perla','Princesa del mar','0a3a5a','2aa0b0'),('aramis','Aramis','Rosa negra','1a0c14','8a1a34'),('sakura','Sakura','Noche de carpas','0e1640','3a62b0'),('marea','Marea','Capitana fantasma','081c26','1a7a70'),('pixie','Pixie','Hada de dulces','7a2a5a','f08ab8'),('patina','Nieves','Cisne negro','100c18','7a1a30'),('lupa','Victoria','Ladrona de guante blanco','1a1030','6a2a8a'),('hoplita','Helena','Fénix','3a100a','d8701c')]
B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16
def fondo(w,h,a,b,z=6):
    gw,gh=-(-w//z),-(-h//z);yy,xx=np.mgrid[0:gh,0:gw];u=yy/gh*5;k=np.floor(u+B[yy%4,xx%4]*.99);k=np.clip(k/5,0,1)[...,None];c=np.array(hx(a))*(1-k)+np.array(hx(b))*k;return Image.fromarray(c.astype(np.uint8)).resize((gw*z,gh*z),0).crop((0,0,w,h))
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf';f1=ImageFont.truetype(F,34);f2=ImageFont.truetype(F,22)
CW,CH=560,700;o=Image.new('RGB',(CW*3,CH*5));d=ImageDraw.Draw(o)
for i,(k,n,t,a,b) in enumerate(N):
    x,y=i%3*CW,i//3*CH;o.paste(fondo(CW,CH,a,b),(x,y));s=T[k]();s.save(f'/tmp/sk/fig_{k}.png');bb=s.getbbox();s=s.crop(bb);z=3;q=s.resize((s.width*z,s.height*z),0);v=fr(k);v=v.crop(v.getbbox())
    g=y+CH-26;X=x+CW-14-q.width if q.width<430 else x+CW-q.width-6;o.paste(q,(max(x+4,X),g-q.height),q)
    p=v.resize((v.width,v.height),0);o.paste(p,(x+10,g-p.height-6-2),p) if q.width<400 else o.paste(v.resize((int(v.width*.8),int(v.height*.8)),0),(x+6,y+84),v.resize((int(v.width*.8),int(v.height*.8)),0))
    for dx,dy in((3,3),(0,0)):d.text((x+16+dx,y+10+dy),n,font=f1,fill=(0,0,0) if dx else (255,255,255));d.text((x+17+dx-dx//2,y+50+dy-dy//2),t,font=f2,fill=(0,0,0) if dx else (255,222,130))
    d.rectangle((x,y,x+CW-1,y+CH-1),outline=(255,214,120),width=3)
o.save('/tmp/sk/skins LR propuesta.png');print(o.size)
