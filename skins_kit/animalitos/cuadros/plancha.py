"""plancha.py salida id:HOJA:desde:paso ... : cuadros ya guardados (sal_limpio/), tamaño real, recortados a la figura"""
import sys,json
from cuenta import *
from PIL import ImageDraw
W=2400;x=y=h=0;F=[]
for a in sys.argv[2:]:
    i,k,s,p=a.split(':');d=json.load(open(f'{SAL}{i}_{k}.json'));N=cuad(np.array(Image.open(SAL+d['f']).convert('RGBA')),d['w'],d['h'],d['c'],d['n']);cx,cy=int(d['ax']),int(d['ay'])
    for j in range(int(s),d['n'],int(p)):
        z=N[j][max(0,cy-245):cy+30,max(0,cx-92):cx+92];m=z[...,3]>30;ys=np.where(m.any(1))[0];xs=np.where(m.any(0))[0]
        if not len(ys):continue
        z=z[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1];al=z[...,3:]/255.;b=(z[...,:3]*al+np.array((120,150,140))*(1-al)).astype(np.uint8)
        if x+b.shape[1]>W:y+=h+3;x=h=0
        F.append((x,y,b,f'{i[:4]}{k}{j}'));x+=b.shape[1]+3;h=max(h,b.shape[0])
o=Image.new('RGB',(W,y+h),(20,20,20));d=ImageDraw.Draw(o)
for x,y,b,t in F:o.paste(Image.fromarray(b),(x,y));d.text((x+1,y),t,fill='yellow')
o.save(FOTOS+sys.argv[1]+'.png');print(sys.argv[1],o.size,len(F))
