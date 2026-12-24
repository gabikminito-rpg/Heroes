"""marca.py id:HOJA:cuadro,... zoom ancho : cuadros de sal_limpio/ con circulo rosa en cada manchita contada (y al lado sin marcar)"""
import sys,json
from cuenta import *
L=[a.split(':') for a in sys.argv[1].split(',')];z=int(sys.argv[2]);W=int(sys.argv[3]);x=y=h=0;R=[]
for i,k,j in L:
    j=int(j);d=json.load(open(f'{SAL}{i}_{k}.json'));S=np.array(Image.open(SAL+d['f']).convert('RGBA'));a=cuad(S,d['w'],d['h'],d['c'],d['n'])[j]
    n,P_=man(a,14 if i not in FINAS else 7);cx=int(d['ax']);m=a[...,3]>40;ys=np.where(m.any(1))[0];xs=np.where(m.any(0))[0];x0=max(xs[0],cx-95);x1=min(xs[-1]+1,cx+95);y0=max(ys[0],int(d['ay'])-235);y1=ys[-1]+1
    al=a[...,3:]/255.;b=(a[...,:3]*al+np.array((120,150,140))*(1-al)).astype(np.uint8)[y0:y1,x0:x1];b=np.repeat(np.repeat(b,z,0),z,1);q=b.copy()
    for px,py in P_:cv2.circle(q,((px-x0)*z,(py-y0)*z),4*z,(255,0,255),max(1,z//2))
    n_,l_,st_,_c=cv2.connectedComponentsWithStats((a[...,3]>60).astype(np.uint8),connectivity=8)
    for c_ in range(1,n_):
        if st_[c_,4]<120:cv2.circle(q,(int(_c[c_][0]-x0)*z,int(_c[c_][1]-y0)*z),7*z,(0,255,255),z)
    R.append((np.hstack([b,q]),f'{i} {k}{j} {n}'))
from PIL import ImageDraw
F=[]
for b,t in R:
    if x+b.shape[1]>W:y+=h+4;x=h=0
    F.append((x,y,b,t));x+=b.shape[1]+4;h=max(h,b.shape[0])
o=Image.new('RGB',(W,y+h),(20,20,20));d=ImageDraw.Draw(o)
from PIL import ImageDraw
d=ImageDraw.Draw(o)
for x,y,b,t in F:o.paste(Image.fromarray(b),(x,y));d.text((x+2,y+1),t,fill='yellow')
o.save(FOTOS+'m.png');print(o.size)
