"""compara un cuadro. python3 v2.py id:HOJA:cuadro,... zoom columnas salida.png [0]
   HOJA: I reposo, A ataque, S habilidad, U ultimate, B pose de ultimate. Sale original | antes | ahora; con 0 al final, original | ahora."""
import sys,time
import motor2
from motor2 import *
from zo import skin
from PIL import ImageDraw
def tri(i,k,j,z,viejo=1,c=(120,150,140)):   # original | antes | ahora
    s=motor2.viste(i,k,j);o=np.pad(hoja(i,k)[j],((G,G),(G,G),(0,0)));P=[o]
    if viejo:
        F,q=skin(i,k);a=F[j];f,w,h,n,cc_,ax,ay=meta(i,k);r=np.zeros_like(o);sx=int(round(ax+G-q['ax']));sy=int(round(ay+G-q['ay']));r[sy:sy+a.shape[0],sx:sx+a.shape[1]]=a;P.append(r)
    P.append(s);m=np.zeros(o.shape[:2],bool)
    for p in P:m|=p[...,3]>8
    ys=np.where(m.any(1))[0];xs=np.where(m.any(0))[0];b=np.s_[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1];im=[]
    for p in P:p=p[b];al=p[...,3:].astype(float)/255;im.append((p[...,:3]*al+np.array(c)*(1-al)).round().astype(np.uint8))
    im=np.hstack(im);return Image.fromarray(im).resize((im.shape[1]*z,im.shape[0]*z),0)
def hoj(specs,z,cols,out,viejo=1):
    L=[tri(*a,z,viejo) for a in specs];rows=[L[q:q+cols] for q in range(0,len(L),cols)];W=max(sum(l.width+10 for l in r) for r in rows);H=sum(max(l.height for l in r)+10 for r in rows);o=Image.new('RGB',(W,H),(20,20,20));y=0;dr=ImageDraw.Draw(o);n=0
    for r in rows:
        x=0
        for l in r:o.paste(l,(x,y));dr.text((x+4,y+2),'%s %s%d'%specs[n],fill=(255,255,0));n+=1;x+=l.width+10
        y+=max(l.height for l in r)+10
    o.save(out);print(out,o.size)
if __name__=='__main__':
    t=time.time();hoj([(a.split(':')[0],a.split(':')[1],int(a.split(':')[2])) for a in sys.argv[1].split(',')],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],int((sys.argv[5:6] or [1])[0]));print(round(time.time()-t,1))
