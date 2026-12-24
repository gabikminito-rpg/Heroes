"""que cree el programa que es cada parte. python3 cla.py id:HOJA:cuadro,... zoom columnas salida.png
   original | mapa | resultado. Azul traje, durazno piel, cafe pelo, negro linea, verde arma u objeto, amarillo efecto, rosa pelo suelto, naranja mano. Raya roja = barbilla; regla cada 5 cuadritos."""
from v2 import *
COL_=dict(ropa=(60,110,230),piel=(255,190,150),pelo=(160,90,40),lin=(10,10,10),prop=(40,220,60),fx=(255,240,60),ks=(255,60,200),mano=(255,120,0))
def mapa(i,k,j,z):
    D_=[];s=motor2.viste(i,k,j,det=D_);f=D_[0];o=np.zeros(s.shape[:2]+(3,),np.uint8)+140
    for n,c in COL_.items():o[f.cla[n]]=c
    im1=sob(f.o);m=(f.o[...,3]>8)|(s[...,3]>8);ys=np.where(m.any(1))[0];xs=np.where(m.any(0))[0];b=np.s_[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]
    # regla
    d=o[b].copy();u,v=f.u,f.uv
    for q in range(-10,60,5):
        x=int(G+f.R['o'][0]+f.dx+q*u-b[1].start);y=int(G+f.R['o'][1]+f.dy+q*v-b[0].start)
        if 0<=x<d.shape[1]:d[:,x]=(d[:,x]*.6+np.array([255,255,255])*.4).astype(np.uint8)
        if 0<=y<d.shape[0]:d[y]=(d[y]*.6+np.array([255,255,255])*.4).astype(np.uint8)
    y=int(G+f.R['o'][1]+f.dy+f.ych*v-b[0].start)
    if 0<=y<d.shape[0]:d[y]=(255,0,0)
    im=np.hstack([im1[b],d,sob(s)[b]]);return Image.fromarray(im).resize((im.shape[1]*z,im.shape[0]*z),0)
def sob(p,c=(120,150,140)):al=p[...,3:].astype(float)/255;return (p[...,:3]*al+np.array(c)*(1-al)).round().astype(np.uint8)
if __name__=='__main__':
    z=int(sys.argv[2]);cols=int(sys.argv[3]);sp=[(a.split(':')[0],a.split(':')[1],int(a.split(':')[2])) for a in sys.argv[1].split(',')];L=[mapa(*a,z) for a in sp]
    rows=[L[q:q+cols] for q in range(0,len(L),cols)];W=max(sum(l.width+10 for l in r) for r in rows);H=sum(max(l.height for l in r)+10 for r in rows);o=Image.new('RGB',(W,H),(20,20,20));y=0;dr=ImageDraw.Draw(o);n=0
    for r in rows:
        x=0
        for l in r:o.paste(l,(x,y));dr.text((x+4,y+2),'%s %s%d'%sp[n],fill=(255,255,0));n+=1;x+=l.width+10
        y+=max(l.height for l in r)+10
    o.save(sys.argv[4]);print(o.size)
