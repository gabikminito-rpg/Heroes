"""motor de fondos pixel 240x427: capas con orilla y sombra automaticas, cielo por bandas y piso en perspectiva"""
import numpy as np,math,random
from PIL import Image,ImageDraw
W,H=240,427;HY=172;OUT=(62,44,40)
sin,cos,pi=math.sin,math.cos,math.pi
def mz(a,b,k):return tuple(int(round(x+(y-x)*k)) for x,y in zip(a,b))
def dk(c,k=.8):return tuple(int(v*k) for v in c)
def lt(c,k=.35):return mz(c,(255,255,255),k)
class C:
    def __init__(s,w=W,h=H):s.i=Image.new('RGBA',(w,h),(0,0,0,0));s.d=ImageDraw.Draw(s.i);s.d.fontmode='1'
    def r(s,x0,y0,x1,y1,c):
        x0,y0,x1,y1=map(round,(x0,y0,x1,y1))
        if x1>=x0 and y1>=y0:s.d.rectangle((x0,y0,x1,y1),fill=(*c,255))
    def p(s,q,c):s.d.polygon([(round(x),round(y)) for x,y in q],fill=(*c,255))
    def e(s,x,y,rx,ry,c):
        a=np.array(s.i);yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]];a[((xx-x)/max(.4,rx))**2+((yy-y)/max(.4,ry))**2<=1]=(*c,255);s.i=Image.fromarray(a,'RGBA');s.d=ImageDraw.Draw(s.i)
    def aro(s,x,y,r,w,c,ry=None):
        a=np.array(s.i);yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]];ry=ry or r;d1=((xx-x)/r)**2+((yy-y)/ry)**2<=1;d2=((xx-x)/(r-w))**2+((yy-y)/(ry-w))**2<=1;a[d1&~d2]=(*c,255);s.i=Image.fromarray(a,'RGBA');s.d=ImageDraw.Draw(s.i)
    def ln(s,q,c,w=1):s.d.line([(round(x),round(y)) for x,y in q],fill=(*c,255),width=w)
    def px(s,x,y,c):
        x,y=round(x),round(y)
        if 0<=x<s.i.width and 0<=y<s.i.height:s.i.putpixel((x,y),(*c,255))
    def caja(s,x,y,w,h,c):   # caja plana con luz arriba y sombra abajo y a la derecha
        s.r(x,y,x+w-1,y+h-1,c);s.r(x,y,x+w-1,y,lt(c));s.r(x+w-1,y+1,x+w-1,y+h-1,dk(c));s.r(x,y+h-1,x+w-1,y+h-1,dk(c,.72))
    def m(s,x,y,w,h,c):s.r(x-1,y-1,x+w,y+h,OUT);s.caja(x,y,w,h,c)     # caja con orilla
    def borra(s,x0,y0,x1,y1):s.r(x0,y0,x1,y1,(0,0,0));a=np.array(s.i);a[round(y0):round(y1)+1,round(x0):round(x1)+1]=0;s.i=Image.fromarray(a,'RGBA');s.d=ImageDraw.Draw(s.i)
def borde(a,c):
    m=a[...,3]>0;g=m.copy();g[1:]|=m[:-1];g[:-1]|=m[1:];g[:,1:]|=m[:,:-1];g[:,:-1]|=m[:,1:];a[g&~m]=(*c,255);return a
class F:
    def __init__(s,seed=1):s.a=np.zeros((H,W,3),np.uint8);s.g=np.random.default_rng(seed);s.R=random.Random(seed)
    def r(s,x0,y0,x1,y1,c):s.a[max(0,round(y0)):round(y1)+1,max(0,round(x0)):round(x1)+1]=c
    def pon(s,l,o=OUT,som=(4,3,.8)):
        a=np.array(l.i)
        if o:a=borde(a,o)
        m=a[...,3]>0
        if som:
            dx,dy,k=som;z=np.zeros_like(m);z[dy:,dx:]=m[:H-dy,:W-dx];z&=~m;z[166:]=False;s.a[z]=(s.a[z]*k).astype(np.uint8)
        s.a[m]=a[m][:,:3]
    def cielo(s,cs,y0=0,y1=HY):   # bandas con un solo renglon de trama entre una y otra
        n=len(cs);h=(y1-y0)/n
        for i,c in enumerate(cs):s.r(0,y0+i*h,W,y0+(i+1)*h,c)
        for i in range(1,n):
            y=round(y0+i*h);s.a[y,::2]=cs[i-1];s.a[y+1,::4]=cs[i-1];s.a[y-1,1::4]=cs[i]
    def oscuro(s,x0,y0,x1,y1,k):z=s.a[y0:y1,x0:x1];z[:]=(z*k).clip(0,255).astype(np.uint8)
    def tinte(s,x0,y0,x1,y1,c,k):z=s.a[y0:y1,x0:x1].astype(float);s.a[y0:y1,x0:x1]=(z*(1-k)+np.array(c)*k).astype(np.uint8)
    def zoclo(s,c,o=OUT):s.r(0,164,W,164,o);s.r(0,165,W,170,c);s.r(0,165,W,165,lt(c));s.r(0,171,W,171,o)
    def piso(s,fn,vy=112,sombra=(.8,.88,.95)):
        yy,xx=np.mgrid[HY:H,0:W].astype(float);t=(yy-vy)/(H-vy);X=(xx-120)/t;Z=1/t;c=fn(X,Z,xx,yy,t);s.a[HY:]=c.clip(0,255).astype(np.uint8)
        for i,k in enumerate(sombra):s.oscuro(0,HY+i*3,W,HY+i*3+3,k)
    def guarda(s,n):Image.fromarray(s.a).save(n,lossless=True,method=6)
# ---- pisos
def col(shape,c):return np.ones((*shape,3))*np.array(c,float)
def ajedrez(a,b,w=30,d=7.2,linea=None):
    def f(X,Z,x,y,t):
        i=np.floor(X/w);j=np.floor(Z*d);o=np.where(((i+j)%2==0)[...,None],np.array(a,float),np.array(b,float))
        if linea:o=lineas(o,X,Z,w,d,linea)
        return o
    return f
def lineas(o,X,Z,w,d,c):
    i=np.floor(X/w);j=np.floor(Z*d);m=np.zeros(i.shape,bool);m[:,1:]|=i[:,1:]!=i[:,:-1];m[1:]|=j[1:]!=j[:-1];o[m]=c;return o
def losas(c,li,w=60,d=4.2,var=0,seed=3,junta=1):
    def f(X,Z,x,y,t):
        j=np.floor(Z*d);X2=X+(j%2)*w/2*junta;i=np.floor(X2/w);o=col(X.shape,c);h=np.sin(i*12.9898+j*78.233+seed)*43758.5453;h=h-np.floor(h)
        if var:o=np.where((h<.3)[...,None],o*(1-var),np.where((h>.75)[...,None],o*(1+var*.7),o))
        m=np.zeros(i.shape,bool);m[:,1:]|=i[:,1:]!=i[:,:-1];m[1:]|=j[1:]!=j[:-1];o[m]=li;return o
    return f
def tablas(cs,li,w=26,d=1.7,seed=2):   # tablas a lo largo (hacia el fondo)
    def f(X,Z,x,y,t):
        i=np.floor(X/w);h=np.sin(i*91.7+seed)*4373.5;h=h-np.floor(h);j=np.floor(Z*d+h*3);k=np.sin(i*12.9+j*78.2+seed)*43758.5;k=k-np.floor(k);n=len(cs);o=np.array(cs,float)[np.minimum(n-1,(k*n).astype(int))]
        m=np.zeros(i.shape,bool);m[:,1:]|=i[:,1:]!=i[:,:-1];m[1:]|=j[1:]!=j[:-1];o[m]=li;return o
    return f
def suelo(c,g,motas=((.9,.02),),ondas=None,seed=5):   # tierra, arena, nieve o pasto con motas y ondas suaves
    def f(X,Z,x,y,t):
        o=col(X.shape,c);R=np.random.default_rng(seed)
        if ondas:
            k,per,am=ondas;v=np.sin(Z*per+np.sin(X*.012+Z*2)*am+np.sin(X*.031)*.6);o[v>.9]=np.array(c)*k
        for k,p in motas:
            n=int(X.size*p/3);yy=(R.random(n)**.7*(X.shape[0]-1)).astype(int);xx=R.integers(0,W,n);w=1+(yy>120)
            for a,b,q in zip(yy,xx,w):o[a:a+1,b:b+1+q]=np.array(c)*k if isinstance(k,float) else k
        return o
    return f
def XY(X,Z,vy=112):   # punto del piso (X al frente, t=1 abajo) a pixel
    t=1/Z;return 120+X*t,vy+t*(H-vy)
def sobre(f,pts,c,k=1):   # poligono en coordenadas del piso
    l=C();l.p([XY(*q) for q in pts],c);a=np.array(l.i);m=a[...,3]>0;m[:HY]=False;f.a[m]=(f.a[m]*(1-k)+np.array(c)*k).astype(np.uint8)
def alfombra(f,x0,x1,z0,z1,c,b,fr=None,flecos=1):
    sobre(f,[(x0-3,z0*.994),(x1+3,z0*.994),(x1+3,z1*1.01),(x0-3,z1*1.01)],OUT);sobre(f,[(x0,z0),(x1,z0),(x1,z1),(x0,z1)],b);w=x1-x0;d=z1-z0;sobre(f,[(x0+w*.07,z0+d*.06),(x1-w*.07,z0+d*.06),(x1-w*.07,z1-d*.08),(x0+w*.07,z1-d*.08)],c)
    if fr:sobre(f,[(x0+w*.11,z0+d*.12),(x1-w*.11,z0+d*.12),(x1-w*.11,z0+d*.16),(x0+w*.11,z0+d*.16)],fr);sobre(f,[(x0+w*.11,z1-d*.2),(x1-w*.11,z1-d*.2),(x1-w*.11,z1-d*.14),(x0+w*.11,z1-d*.14)],fr)
# ---- cosas que se repiten
def nube(f,x,y,s=1,c=(255,255,255),o=None):
    l=C()
    for dx,dy,rx,ry in((-12,2,8,4),(-3,-2,9,6),(8,1,9,5),(17,3,6,3)):l.e(x+dx*s,y+dy*s,rx*s,ry*s,c)
    l.r(x-19*s,y+3*s,x+22*s,y+6*s,c);a=np.array(l.i);a[round(y+7*s):]=0;l.i=Image.fromarray(a,'RGBA');f.pon(l,o,None);k=C();k.r(x-17*s,y+5*s,x+20*s,y+6*s,dk(c,.9));f.pon(k,None,None)
def pino(l,x,y,h,c,nieve=0):
    l.r(x-2,y-h*.14,x+1,y,(104,70,48))
    for i in range(4):
        a=y-h*.12-i*h*.21;w=h*(.3-.06*i);l.p([(x-w,a),(x+w,a),(x,a-h*.34)],dk(c,1-.0*i));l.p([(x+w*.15,a),(x+w,a),(x,a-h*.34)],dk(c,.78))
        if nieve:l.p([(x-w*.55,a-h*.15),(x+w*.45,a-h*.15),(x,a-h*.34)],(236,244,252));l.p([(x-w,a),(x-w*.6,a-h*.05),(x-w*.2,a)],(236,244,252))
        else:l.ln([(x-w+1,a-1),(x-w*.4,a-h*.16)],lt(c,.25))
def palmera(l,x,y,h,dx=8,s=1,c=(74,160,84)):
    n=int(h)
    for i in range(n):
        u=i/n;xx=x+dx*u*u;l.r(xx-2.2+u*.8,y-i,xx+2-u*.6,y-i,(176,124,76) if (i//4)%2 else (150,100,60));l.px(xx-2+u*.8,y-i,(206,158,104))
    tx,ty=x+dx,y-h
    for a,q in((200,1),(160,.95),(230,.9),(130,.8),(340,1),(20,.95),(310,.9),(50,.7)):
        L=19*s*q;P=[];Q=[];ca,sa=cos(math.radians(a)),sin(math.radians(a))
        for k in range(9):
            u=k/8;px=tx+ca*L*u;py=ty+sa*L*.55*u*(1-u)*1.6+L*.72*u*u-3*u*(1-u)*4;w=3.6*s*(1-abs(u-.35));P.append((px,py-w));Q.append((px,py+w*.6))
        cc=c if a<180 else dk(c,.82);l.p(P+Q[::-1],cc);l.ln([((a1+c1)/2,(b1+d1)/2) for (a1,b1),(c1,d1) in zip(P,Q)],lt(cc,.3))
    for d in(-3,1,4):l.e(tx+d,ty+3+(d==1),2.3,2.3,(130,84,50));l.px(tx+d-1,ty+2,(190,140,96))
def foquitos(f,x0,y0,x1,y1,c=16,n=9,cs=((255,214,90),(255,120,120),(120,220,160),(130,190,255)),hilo=(70,54,64)):
    l=C();P=[]
    for i in range(41):u=i/40;P.append((x0+(x1-x0)*u,y0+(y1-y0)*u+4*c*u*(1-u)))
    l.ln(P,hilo)
    for i in range(1,n):q=P[round(i*40/n)];k=cs[i%len(cs)];l.r(q[0]-1,q[1]+1,q[0]+1,q[1]+3,k);l.px(q[0]-1,q[1]+1,(255,255,240))
    f.pon(l,None,None)
def roca(l,x,y,w,h,c,seed=1):
    R=random.Random(seed);P=[(x-w/2,y)]+[(x-w/2+w*k/6+R.uniform(-1,1)*w*.03,y-h*(sin(pi*(k+.6)/7.2))**.6*R.uniform(.82,1.05)) for k in range(1,6)]+[(x+w/2,y)];l.p(P,c);l.p([P[3],P[4],P[5],P[6],(x+w*.12,y)],dk(c,.8));l.ln(P[1:4],lt(c,.35))
def cristal(l,x,y,w,h,c,inc=0):
    l.p([(x-w/2,y),(x-w/2+inc*.7,y-h*.72),(x+inc,y-h),(x+w/2+inc*.7,y-h*.7),(x+w/2,y)],c);l.p([(x+w*.1,y),(x+w*.1+inc*.7,y-h*.68),(x+inc,y-h),(x+w/2+inc*.7,y-h*.7),(x+w/2,y)],dk(c,.74));l.p([(x-w/2+1,y),(x-w/2+1+inc*.7,y-h*.7),(x-w*.16+inc*.7,y-h*.66),(x-w*.2,y)],lt(c,.45))
