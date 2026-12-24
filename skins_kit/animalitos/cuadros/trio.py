"""trio.py id:HOJA:cuadro,... [ancho]: cuadro anterior, el cuadro y el siguiente, ya guardados en sal_limpio/. Sale en fotos/t3.png"""
import sys,json
from cuenta import *
from PIL import ImageDraw
W=int(sys.argv[2]) if len(sys.argv)>2 else 2000;R=[]
for a in sys.argv[1].split(','):
    i,k,j=a.split(':');j=int(j);d=json.load(open(f'{SAL}{i}_{k}.json'));N=cuad(np.array(Image.open(SAL+d['f']).convert('RGBA')),d['w'],d['h'],d['c'],d['n']);T=[]
    cx,cy=int(d['ax']),int(d['ay']);x0,x1=max(0,cx-115),min(d['w'],cx+115);y0=max(0,cy-235)
    for q in (j-1,j,j+1):
        if 0<=q<d['n']:z=N[q][y0:,x0:x1];al=z[...,3:]/255.;T.append((z[...,:3]*al+np.array((120,150,140))*(1-al)).astype(np.uint8))
    R.append((np.hstack(T),a))
x=y=h=0;F=[]
for b,t in R:
    if x+b.shape[1]>W:y+=h+4;x=h=0
    F.append((x,y,b,t));x+=b.shape[1]+8;h=max(h,b.shape[0])
o=Image.new('RGB',(W,y+h),(20,20,20));d=ImageDraw.Draw(o)
for x,y,b,t in F:o.paste(Image.fromarray(b),(x,y));d.text((x+2,y+1),t,fill='yellow')
o.save(FOTOS+'t3.png');print(o.size)
