"""motor de los fondos de ficha: lienzo pixel 180x280 (se ve al doble en la ficha de 360 px).
Lo que mas se ve: ventana de la heroina x8-78 y8-106 (pies ~84, centro x42), arriba a la derecha (titulo)
y la franja x80-175 y72-106 junto a la heroina; abajo solo asoman las orillas."""
import numpy as np,math,random
from functools import lru_cache
from PIL import Image,ImageDraw
W,H=180,280;OUT=(52,38,42)
sin,cos,pi=math.sin,math.cos,math.pi
class _U:u=0.   # fase de la animacion (0..1, da la vuelta)
def on(k=1,f=0.):return sin(2*pi*(_U.u*k)+f)      # onda que se repite sin salto
def paso(n,k=1):return int(_U.u*n*k+1e-6)%n        # 0..n-1
def flota(a=1,f=0.,k=1,ax=0):   # sube y baja completo
    def m(q):return np.roll(np.roll(q,round(a*on(k,f)),0),round(ax*on(k,f+1.57)),1)
    return m
def mece(y0,a=2,f=0.,h=30,arriba=0,k=1):   # se inclina: y0 = punto fijo (abajo, o arriba si cuelga)
    def m(q):
        o=np.zeros_like(q)
        for y in range(q.shape[0]):
            d=(y-y0 if arriba else y0-y)/h
            s=round(a*on(k,f)*min(1.6,d)) if d>0 else 0
            o[y]=np.roll(q[y],s,0) if s else q[y]
        return o
    return m
def ondea(x0,a=1.4,w=16,f=0.,k=1,d=1):   # tela: x0 = asta, crece hacia la punta
    def m(q):
        o=np.zeros_like(q)
        for x in range(q.shape[1]):
            e=(x-x0)*d;s=round(a*min(1,e/w)*on(k,f-e*.42)) if e>0 else 0
            o[:,x]=np.roll(q[:,x],s,0) if s else q[:,x]
        return o
    return m
def aletea(cx,a=3,w=36,k=1):   # alas: las puntas suben y bajan
    def m(q):
        o=np.zeros_like(q)
        for x in range(q.shape[1]):o[:,x]=np.roll(q[:,x],round(a*on(k)*min(1.2,abs(x-cx)/w)),0)
        return o
    return m
def respira(y0,f=0.,k=1):   # animalitos: la parte de arriba baja un pixel
    def m(q):
        if on(k,f)<=0:return q
        o=q.copy();o[1:y0]=q[:y0-1];o[0]=0;return o
    return m
@lru_cache(None)
def _hx(s):s=s.lstrip('#');s=''.join(q*2 for q in s) if len(s)==3 else s;return tuple(int(s[i:i+2],16) for i in(0,2,4))
def K(c):return _hx(c) if isinstance(c,str) else c
def mz(a,b,k):return tuple(int(round(int(x)+(int(y)-int(x))*k)) for x,y in zip(K(a),K(b)))
def dk(c,k=.8):return tuple(int(v*k) for v in K(c))
def lt(c,k=.35):return mz(c,(255,255,255),k)
class C:
    def __init__(s,w=W,h=H):s.i=Image.new('RGBA',(w,h),(0,0,0,0));s.d=ImageDraw.Draw(s.i);s.d.fontmode='1'
    def r(s,x0,y0,x1,y1,c):
        x0,y0,x1,y1=map(round,(x0,y0,x1,y1))
        if x1>=x0 and y1>=y0:s.d.rectangle((x0,y0,x1,y1),fill=(*K(c),255))
    def p(s,q,c):s.d.polygon([(round(x),round(y)) for x,y in q],fill=(*K(c),255))
    def _m(s,x,y,rx,ry):
        x0,x1=max(0,int(x-rx-1)),min(s.i.width,int(x+rx+2));y0,y1=max(0,int(y-ry-1)),min(s.i.height,int(y+ry+2))
        if x1<=x0 or y1<=y0:return None
        yy,xx=np.mgrid[y0:y1,x0:x1];return x0,y0,x1,y1,xx,yy
    def _put(s,x0,y0,m,c):
        im=Image.fromarray((m*255).astype(np.uint8),'L');s.i.paste((*K(c),255),(x0,y0),im)
    def e(s,x,y,rx,ry,c,corte=None):   # elipse llena; corte=(y0,y1) deja solo esa franja
        q=s._m(x,y,rx,ry)
        if q:
            x0,y0,x1,y1,xx,yy=q;m=((xx-x)/max(.4,rx))**2+((yy-y)/max(.4,ry))**2<=1
            if corte:m&=(yy>=corte[0])&(yy<=corte[1])
            s._put(x0,y0,m,c)
    def aro(s,x,y,r,w,c,ry=None,a0=None,a1=None):
        ry=ry or r;q=s._m(x,y,r,ry)
        if q:
            x0,y0,x1,y1,xx,yy=q;m=(((xx-x)/r)**2+((yy-y)/ry)**2<=1)&~(((xx-x)/max(.3,r-w))**2+((yy-y)/max(.3,ry-w))**2<=1)
            if a0 is not None:
                a0%=360;a1%=360;g=np.degrees(np.arctan2(y-yy,xx-x))%360;m&=(g>=a0%360)&(g<=a1) if a0%360<=a1 else ((g>=a0%360)|(g<=a1))
            s._put(x0,y0,m,c)
    def ln(s,q,c,w=1):s.d.line([(round(x),round(y)) for x,y in q],fill=(*K(c),255),width=w)
    def px(s,x,y,c):
        x,y=round(x),round(y)
        if 0<=x<s.i.width and 0<=y<s.i.height:s.i.putpixel((x,y),(*K(c),255))
    def caja(s,x,y,w,h,c):s.r(x,y,x+w-1,y+h-1,c);s.r(x,y,x+w-1,y,lt(c));s.r(x+w-1,y+1,x+w-1,y+h-1,dk(c));s.r(x,y+h-1,x+w-1,y+h-1,dk(c,.72))
    def m(s,x,y,w,h,c,o=OUT):s.r(x-1,y-1,x+w,y+h,o);s.caja(x,y,w,h,c)
    def borra(s,m):a=np.array(s.i);a[m]=0;s.i=Image.fromarray(a,'RGBA');s.d=ImageDraw.Draw(s.i);s.d.fontmode='1'
def borde(a,c):
    m=a[...,3]>0;g=m.copy();g[1:]|=m[:-1];g[:-1]|=m[1:];g[:,1:]|=m[:,:-1];g[:,:-1]|=m[:,1:];a[g&~m]=(*K(c),255);return a
_B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16
YY,XX=np.mgrid[0:H,0:W]
class F:
    def __init__(s,seed=1,hy=66,out=OUT):s.a=np.zeros((H,W,3),np.uint8);s.R=random.Random(seed);s.hy=hy;s.out=out;s.seed=seed
    def r(s,x0,y0,x1,y1,c):s.a[max(0,round(y0)):max(0,round(y1)+1),max(0,round(x0)):max(0,round(x1)+1)]=K(c)
    def pon(s,l,o=1,som=None,mov=None):
        a=np.array(l.i);o=s.out if o==1 else o
        if mov:a=mov(a)
        if o:a=borde(a,o)
        m=a[...,3]>0
        if som:
            dx,dy,k=som;z=np.zeros_like(m);z[dy:,dx:]=m[:H-dy,:W-dx];z&=~m;s.a[z]=(s.a[z]*k).astype(np.uint8)
        s.a[m]=a[m][:,:3]
    def __call__(s,fn,*a,o=1,som=None,mov=None,**k):l=C();fn(l,*a,**k);s.pon(l,o,som,mov or getattr(fn,'mov',lambda *z,**y:None)(*a,**k));return s   # f(objeto,x,y,...) lo dibuja con orilla
    def cielo(s,cs,y0=0,y1=None):
        y1=s.hy+4 if y1 is None else y1;cs=[K(c) for c in cs];n=len(cs);h=(y1-y0)/n
        for i,c in enumerate(cs):s.r(0,y0+i*h,W,y0+(i+1)*h,c)
        for i in range(1,n):
            y=round(y0+i*h)
            if 1<=y<H-1:s.a[y,::2]=cs[i-1];s.a[y+1,::4]=cs[i-1];s.a[y-1,1::4]=cs[i]
    def halo(s,x,y,rx,ry,c,k=.5,y1=None):
        d=(((XX-x)/rx)**2+((YY-y)/ry)**2)**.5;v=np.clip(1-d,0,1)*3+_B[YY%4,XX%4]*.9-.45;q=np.clip(np.round(v),0,3)/3*k
        if y1 is not None:q[y1:]=0
        s.a=(s.a*(1-q[...,None])+np.array(K(c))*q[...,None]).astype(np.uint8)
    def haz(s,x0,w0,x1,w1,y0,y1,c,k=.3,tr=1):
        u=(YY-y0)/(y1-y0);cx=x0+(x1-x0)*u;w=w0+(w1-w0)*u;m=(YY>=y0)&(YY<y1)&(abs(XX-cx)<w)
        if tr:m&=((XX+YY)%2==0)|(abs(XX-cx)<w*.6)
        s.a[m]=(s.a[m]*(1-k)+np.array(K(c))*k).astype(np.uint8)
    def rayos(s,x,y,n,c,k=.22,r=300,y1=None,giro=0,r0=0):   # rayos que salen de un punto (detras de la heroina)
        g=(np.arctan2(YY-y,XX-x)+giro)/(2*pi)*n;d=((XX-x)**2+(YY-y)**2)**.5;m=((g%1)<.5)&(d<r)&(d>=r0)
        if y1 is not None:m&=YY<y1
        s.a[m]=(s.a[m]*(1-k)+np.array(K(c))*k).astype(np.uint8)
    def estrellas(s,n,y1=None,cs=('#ecf0ff','#aabae2'),y0=0,cruz=3):
        y1=s.hy-4 if y1 is None else y1
        for _ in range(n):s.a[s.R.randint(y0,y1),s.R.randint(0,W-1)]=K(s.R.choice(cs))
        for _ in range(cruz):
            x,y=s.R.randint(3,W-4),s.R.randint(y0+3,y1);l=C();l.r(x-1,y,x+1,y,cs[-1]);l.r(x,y-1,x,y+1,cs[-1]);l.px(x,y,'#fff');s.pon(l,None)
    def tinte(s,x0,y0,x1,y1,c,k):z=s.a[y0:y1,x0:x1].astype(float);s.a[y0:y1,x0:x1]=(z*(1-k)+np.array(K(c))*k).astype(np.uint8)
    def oscuro(s,x0,y0,x1,y1,k):z=s.a[y0:y1,x0:x1];z[:]=(z*k).clip(0,255).astype(np.uint8)
    # paredes
    def pared(s,c,tipo='lisa',c2=None,y0=0,w=12):
        hy=s.hy;s.r(0,y0,W,hy,c);c2=c2 or dk(c,.93)
        if tipo=='rayas':
            for x in range(0,W,w):s.r(x,y0,x+w//2-1,hy,c2)
        if tipo=='tablas':
            for x in range(0,W,w):s.r(x,y0,x,hy,dk(c,.72));s.r(x+1,y0,x+1,hy,lt(c,.18))
        if tipo=='ladrillo':
            for j,y in enumerate(range(y0,hy,5)):
                s.r(0,y,W,y,c2)
                for x in range(-(j%2)*5,W,10):s.r(x,y,x,y+4,c2)
                for x in range(-(j%2)*5,W,10):
                    if s.R.random()<.16:s.r(x+1,y+1,x+9,y+4,lt(c,.12) if s.R.random()<.5 else dk(c,.9))
        if tipo=='piedra':
            for j,y in enumerate(range(y0,hy,8)):
                s.r(0,y,W,y,c2);x=-(j%2)*8
                while x<W:
                    q=s.R.randint(12,20);s.r(x,y,x,y+7,c2);s.r(x+1,y+1,x+q-1,y+1,lt(c,.16))
                    if s.R.random()<.25:s.r(x+1,y+2,x+q-1,y+7,dk(c,.92))
                    x+=q
        if tipo=='azulejo':
            for y in range(y0,hy,8):s.r(0,y,W,y,c2)
            for x in range(0,W,8):s.r(x,y0,x,hy,c2)
        if tipo=='rombos':m=((XX+YY)%12==0)|((XX-YY)%12==0);m&=(YY>=y0)&(YY<=hy);s.a[m]=K(c2)
        if tipo=='puntos':m=(((XX%10==2)&(YY%10==2))|((XX%10==7)&(YY%10==7))|((XX%10==3)&(YY%10==2))|((XX%10==8)&(YY%10==7)));m&=(YY>=y0)&(YY<=hy);s.a[m]=K(c2)
    def zoclo(s,c,al=5):y=s.hy;s.r(0,y-al-1,W,y-al-1,s.out);s.r(0,y-al,W,y-1,c);s.r(0,y-al,W,y-al,lt(c));s.r(0,y,W,y,s.out)
    # pisos (perspectiva)
    def piso(s,fn,vy=None,sombra=(.8,.88,.95)):
        hy=s.hy;vy=hy-30 if vy is None else vy;s.vy=vy
        yy,xx=np.mgrid[hy:H,0:W].astype(float);t=(yy-vy)/(170-vy);c=fn((xx-90)/t,1/t,xx,yy,t);s.a[hy:]=c.clip(0,255).astype(np.uint8)
        for i,k in enumerate(sombra):s.oscuro(0,hy+i*2,W,hy+i*2+2,k)
    def xy(s,X,Z):t=1/Z;return 90+X*t,s.vy+t*(170-s.vy)
    def sobre(s,pts,c,k=1):
        l=C();l.p([s.xy(*q) for q in pts],c);m=np.array(l.i)[...,3]>0;m[:s.hy]=False;s.a[m]=(s.a[m]*(1-k)+np.array(K(c))*k).astype(np.uint8)
    def camino(s,x0,x1,c,o=None,X0=None,X1=None):   # camino del frente al fondo
        o=o or dk(c,.7);X0=x0 if X0 is None else X0;X1=x1 if X1 is None else X1;z=(170-s.vy)/(s.hy-s.vy)
        s.sobre([(x0-4,.4),(x1+4,.4),(X1+3,z),(X0-3,z)],o);s.sobre([(x0,.4),(x1,.4),(X1,z),(X0,z)],c)
    def motas(s,n,cs,y0=None,y1=H,w=(1,3)):
        y0=s.hy+6 if y0 is None else y0
        for _ in range(n):
            y=s.R.randint(y0,y1-1);x=s.R.randint(0,W-1);s.a[y,x:x+s.R.randint(*w)]=K(s.R.choice(cs))
    def guarda(s,n):Image.fromarray(s.a).save(n,lossless=True,quality=100,method=6)
def col(shape,c):return np.ones((*shape,3))*np.array(K(c),float)
def _bordes(i,j):m=np.zeros(i.shape,bool);m[:,1:]|=i[:,1:]!=i[:,:-1];m[1:]|=j[1:]!=j[:-1];return m
def ajedrez(a,b,w=24,d=6,linea=None):
    def f(X,Z,x,y,t):
        i=np.floor(X/w+.5);j=np.floor(Z*d);o=np.where(((i+j)%2==0)[...,None],np.array(K(a),float),np.array(K(b),float))
        if linea:o[_bordes(i,j)]=K(linea)
        return o
    return f
def losas(c,li,w=44,d=4,var=.08,seed=3,junta=1):
    def f(X,Z,x,y,t):
        j=np.floor(Z*d);i=np.floor((X+(j%2)*w/2*junta)/w+.25);o=col(X.shape,c);h=np.sin(i*12.9898+j*78.233+seed)*43758.5453;h=h-np.floor(h)
        if var:o=np.where((h<.3)[...,None],o*(1-var),np.where((h>.75)[...,None],o*(1+var*.7),o))
        o[_bordes(i,j)]=K(li);return o
    return f
def tablas(cs,li,w=20,d=1.7,seed=2):
    cs=[K(c) for c in cs]
    def f(X,Z,x,y,t):
        i=np.floor(X/w);h=np.sin(i*91.7+seed)*4373.5;h=h-np.floor(h);j=np.floor(Z*d+h*3);k=np.sin(i*12.9+j*78.2+seed)*43758.5;k=k-np.floor(k);n=len(cs);o=np.array(cs,float)[np.minimum(n-1,(k*n).astype(int))];o[_bordes(i,j)]=K(li);return o
    return f
def suelo(c,motas=((.9,.03),(1.1,.02)),ondas=None,seed=5):
    def f(X,Z,x,y,t):
        o=col(X.shape,c);R=np.random.default_rng(seed)
        if ondas:
            k,per,am=ondas;v=np.sin(Z*per+np.sin(X*.02+Z*2)*am+np.sin(X*.045)*.6);o[v>.86]=np.array(K(c))*k
        for k,p in motas:
            n=int(X.size*p/3);yy=(R.random(n)**.7*(X.shape[0]-1)).astype(int);xx=R.integers(0,W,n);w=1+(yy>70)
            for a,b,q in zip(yy,xx,w):o[a:a+1,b:b+1+q]=np.array(K(c))*k if isinstance(k,float) else K(k)
        return o
    return f
def pasto(c,seed=5,flores=()):   # pasto con matitas
    def f(X,Z,x,y,t):
        o=suelo(c,((.92,.04),(1.07,.03)),(.95,9,1.2),seed)(X,Z,x,y,t);R=random.Random(seed);h=X.shape[0]
        for _ in range(110):
            b=int(R.random()**.75*(h-4))+3;a=R.randint(1,W-3);g=lt(c,.22) if R.random()<.5 else dk(c,.76);n=1+(b>40)
            for q,(u,v) in enumerate(((0,0),(0,-1),(1,0),(2,-1),(2,0),(1,-1-n+1))):
                if 0<=b+v<h and a+u<W:o[b+v,a+u]=g
        for k,(fc,n) in enumerate(flores):
            for _ in range(n):
                b=int(R.random()**.8*(h-6))+5;a=R.randint(2,W-3)
                for u,v in((-1,0),(1,0),(0,-1),(0,1)):
                    if b+v<h:o[b+v,a+u]=K(fc)
                o[b,a]=(255,226,110) if K(fc)!=(255,226,110) else (255,255,255)
        return o
    return f
def agua(c,b,per=14,seed=1):   # agua con brillos en el piso
    def f(X,Z,x,y,t):
        o=col(X.shape,c);v=np.sin(X*.09+np.sin(Z*9+seed+2*pi*_U.u)*1.5)+np.sin(Z*per*1.4+np.sin(X*.06+2*pi*_U.u)*1.8);m=(v>1.35);o[m]=K(b);m2=(v<-1.4);o[m2]=dk(c,.88);return o
    return f
# ---- letras
_F="""A 010 101 111 101 101|B 110 101 110 101 110|C 011 100 100 100 011|D 110 101 101 101 110|E 111 100 110 100 111|F 111 100 110 100 100|G 011 100 101 101 011|H 101 101 111 101 101|I 111 010 010 010 111|J 001 001 001 101 010|K 101 101 110 101 101|L 100 100 100 100 111|M 10001 11011 10101 10001 10001|N 1001 1101 1011 1001 1001|O 010 101 101 101 010|P 110 101 110 100 100|Q 010 101 101 111 011|R 110 101 110 101 101|S 011 100 010 001 110|T 111 010 010 010 010|U 101 101 101 101 111|V 101 101 101 101 010|W 10001 10001 10101 11011 10001|X 101 101 010 101 101|Y 101 101 010 010 010|Z 111 001 010 100 111|0 111 101 101 101 111|1 010 110 010 010 111|2 110 001 010 100 111|3 110 001 010 001 110|4 101 101 111 001 001|5 111 100 110 001 110|6 011 100 110 101 010|7 111 001 010 010 010|8 010 101 010 101 010|9 010 101 011 001 110|! 010 010 010 000 010|- 000 000 111 000 000"""
FT={q.split(' ')[0]:q.split(' ')[1:] for q in _F.split('|')}
def tw(s,z=1,esp=1):return sum((len(FT[ch][0])+esp)*z if ch in FT else 2*z for ch in s)-esp*z
def txt(l,x,y,s,c,z=1,esp=1):
    x-=tw(s,z,esp)/2;x=round(x)
    for ch in s:
        if ch in FT:
            for j,row in enumerate(FT[ch]):
                for i,v in enumerate(row):
                    if v=='1':l.r(x+i*z,y+j*z,x+i*z+z-1,y+j*z+z-1,c)
        x+=(len(FT[ch][0])+esp)*z if ch in FT else 2*z
def dib(l,x,y,s,pal,z=1):   # dibujito de texto: renglones separados por espacios, pal={'a':color}; x,y = esquina
    for j,row in enumerate(s.split()):
        for i,v in enumerate(row):
            if v in pal:l.r(x+i*z,y+j*z,x+i*z+z-1,y+j*z+z-1,pal[v])
