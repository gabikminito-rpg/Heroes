"""Vestir sobre el cuadro original: separar por color, repintar con rampas y pegar piezas en pixeles."""
import numpy as np,json,math,colorsys,sys
from PIL import Image,ImageDraw
sys.path.insert(0,'/tmp/sk')
from ver import fr,d as META
OL=(24,18,28)
def hx(s):return tuple(int(s[i:i+2],16) for i in(0,2,4))
def R(*c):return [hx(x) for x in c]
def hsv(a):
    r,g,b=[a[...,i].astype(float)/255 for i in range(3)];mx=np.maximum(np.maximum(r,g),b);mn=np.minimum(np.minimum(r,g),b);dl=mx-mn;h=np.zeros_like(mx);k=dl>1e-6
    q=k&(mx==r);h[q]=((g-b)[q]/dl[q])%6;q=k&(mx==g)&(mx!=r);h[q]=(b-r)[q]/dl[q]+2;q=k&(mx==b)&(mx!=r)&(mx!=g);h[q]=(r-g)[q]/dl[q]+4
    return h*60,np.where(mx>0,dl/np.maximum(mx,1e-6),0),mx
class Fig:
    def __init__(s,a):
        s.a=np.array(a).copy();s.o=s.a.copy();s.h,s.w=s.a.shape[:2];s.H,s.S,s.V=hsv(s.o);s.Y,s.X=np.mgrid[0:s.h,0:s.w];s.op=s.o[...,3]>100
        s.lum=(s.o[...,0]*.3+s.o[...,1]*.59+s.o[...,2]*.11)
    def m(s,h=None,sa=(0,1),v=(0,1),box=None,pol=None,no=None):   # máscara por tono/saturación/brillo y zona
        q=s.op&(s.S>=sa[0])&(s.S<=sa[1])&(s.V>=v[0])&(s.V<=v[1])
        if h:q&=((s.H>=h[0])&(s.H<=h[1])) if h[0]<=h[1] else ((s.H>=h[0])|(s.H<=h[1]))
        if box:q&=(s.X>=box[0])&(s.Y>=box[1])&(s.X<=box[2])&(s.Y<=box[3])
        if pol:im=Image.new('1',(s.w,s.h));ImageDraw.Draw(im).polygon(pol,fill=1);q&=np.array(im)
        if no is not None:q&=~no
        return q
    def pol(s,p):im=Image.new('1',(s.w,s.h));ImageDraw.Draw(im).polygon(p,fill=1);return np.array(im)
    def ramp(s,q,C,lo=None,hi=None,g=1):   # C de oscuro a claro; reparte según el brillo original
        if not q.any():return
        L=s.lum[q];lo=np.percentile(L,3) if lo is None else lo;hi=np.percentile(L,97) if hi is None else hi;u=np.clip((L-lo)/max(1,hi-lo),0,.999)**g;s.a[q,:3]=np.array(C)[(u*len(C)).astype(int)]
    def limpia(s,h,sa=(.12,1),v=(.08,1),no=None,osc=95):   # restos del color viejo: toman el color nuevo más cercano o el contorno
        from scipy.ndimage import distance_transform_edt as dt
        cam=(s.a[...,:3]!=s.o[...,:3]).any(-1)&s.op;q=s.m(h,sa,v)&~cam
        if no is not None:q&=~no
        if not q.any() or not cam.any():return
        _,(iy,ix)=dt(~cam,return_indices=True);d=q&(s.lum<osc);c=q&~d;s.a[c]=s.a[iy[c],ix[c]];s.a[d,:3]=OL
    def im(s):return Image.fromarray(s.a,'RGBA')
    def put(s,l,atras=0,recorte=None):   # pega una capa; atras=1: detrás de la figura
        t=np.array(l if isinstance(l,Image.Image) else l.i);q=t[...,3]>0
        if recorte is not None:q&=recorte
        if atras:q&=s.a[...,3]<100
        s.a[q]=t[q]
class C:   # capa para dibujar en celdas de z pixeles
    def __init__(s,w,h,z=2):s.z=z;s.gw=-(-w//z);s.gh=-(-h//z);s.w,s.h=w,h;s.g=Image.new('RGBA',(s.gw,s.gh));s.d=ImageDraw.Draw(s.g)
    def c(s,v):return round(v/s.z)
    def p(s,q,c):s.d.polygon([(s.c(x),s.c(y)) for x,y in q],fill=(*c[:3],255));return s
    def ln(s,q,c,w=1):s.d.line([(s.c(x),s.c(y)) for x,y in q],fill=(*c[:3],255),width=max(1,round(w)));return s
    def r(s,x0,y0,x1,y1,c):s.d.rectangle((s.c(x0),s.c(y0),max(s.c(x0),s.c(x1)-1),max(s.c(y0),s.c(y1)-1)),fill=(*c[:3],255));return s
    def e(s,x,y,rx,ry,c):
        yy,xx=np.mgrid[0:s.gh,0:s.gw];m=((xx+.5-x/s.z)/(rx/s.z))**2+((yy+.5-y/s.z)/(ry/s.z))**2<=1;s.g.paste((*c[:3],255),(0,0),Image.fromarray((m*255).astype(np.uint8)));s.d=ImageDraw.Draw(s.g);return s
    def px(s,x,y,c):
        i,j=int(x//s.z),int(y//s.z)
        if 0<=i<s.gw and 0<=j<s.gh:s.g.putpixel((i,j),(*c[:3],255))
        return s
    def mapa(s,x,y,M,P,flip=0):   # dibujo en letras
        i0,j0=s.c(x),s.c(y)
        for j,r in enumerate(M):
            for i,k in enumerate(r[::-1] if flip else r):
                if k in P and 0<=i0+i<s.gw and 0<=j0+j<s.gh:s.g.putpixel((i0+i,j0+j),(*P[k][:3],255))
        return s
    def ori(s,c=OL):   # contorno de una celda
        a=np.array(s.g);m=a[...,3]>0;g=m.copy();g[1:]|=m[:-1];g[:-1]|=m[1:];g[:,1:]|=m[:,:-1];g[:,:-1]|=m[:,1:];a[g&~m]=(*c,255);s.g=Image.fromarray(a,'RGBA');s.d=ImageDraw.Draw(s.g);return s
    @property
    def i(s):return s.g.resize((s.gw*s.z,s.gh*s.z),0).crop((0,0,s.w,s.h))
def reja(id,z=6,out=None,img=None,box=None):   # ver con cuadrícula de coordenadas
    f=img or fr(id);b=box or (0,0,f.width,f.height);q=f.crop(b).resize(((b[2]-b[0])*z,(b[3]-b[1])*z),0);o=Image.new('RGB',q.size,(96,104,126));o.paste(q,(0,0),q);g=ImageDraw.Draw(o,'RGBA')
    for x in range(b[0]-b[0]%10,b[2],10):g.line(((x-b[0])*z,0,(x-b[0])*z,o.height),fill=(255,255,255,90 if x%50 else 190));x%20==0 and g.text(((x-b[0])*z+2,1),str(x),fill=(255,255,0,255))
    for y in range(b[1]-b[1]%10,b[3],10):g.line((0,(y-b[1])*z,o.width,(y-b[1])*z),fill=(255,255,255,90 if y%50 else 190));y%20==0 and g.text((1,(y-b[1])*z+1),str(y),fill=(255,255,0,255))
    o.save(out or f'/tmp/sk/r_{id}.png');return o
def cols(id,n=12):   # colores principales con su zona
    a=np.array(fr(id));q=a[...,3]>200;P=Image.fromarray(a[...,:3]).quantize(24,kmeans=2);L=np.array(P);pal=P.getpalette()
    for k in sorted(range(24),key=lambda k:-((L==k)&q).sum())[:n]:
        m=(L==k)&q;ys,xs=np.where(m);c=pal[k*3:k*3+3];h=colorsys.rgb_to_hsv(*[v/255 for v in c]);print(id,'%02x%02x%02x'%tuple(c),m.sum(),'hsv %.0f %.2f %.2f'%(h[0]*360,h[1],h[2]),'x',xs.min(),xs.max(),'y',ys.min(),ys.max())
