"""motor de enemigos pixel: cada enemigo es una funcion que dibuja su cuerpo; el motor pone patas, aplaste, inclinacion, giro, orilla y animaciones"""
import numpy as np,math,random
from PIL import Image,ImageDraw
W,H=400,384;OFY=164;GY=126+OFY;BY=119+OFY;CX=290      # lienzo, piso, base del cuerpo, centro
OL=(16,14,22);NG=(22,14,24);BL=(255,252,244);CR=(214,204,190);RO=[(120,10,22),(224,28,36),(255,96,72)]
sin,cos,pi=math.sin,math.cos,math.pi
class L:
    def __init__(s,im=None,oy=0):s.oy=oy;s.i=im or Image.new('RGBA',(W,H),(0,0,0,0));s.d=ImageDraw.Draw(s.i)
    def p(s,q,c):s.d.polygon([(round(x),round(y+s.oy)) for x,y in q],fill=c)
    def r(s,x0,y0,x1,y1,c):
        y0+=s.oy;y1+=s.oy
        x0,y0,x1,y1=map(round,(x0,y0,x1,y1))
        if x1>=x0 and y1>=y0:s.d.rectangle((x0,y0,x1,y1),fill=c)
    def e(s,x,y,rx,ry,c):
        y+=s.oy
        x0,y0,x1,y1=max(0,int(x-rx)-1),max(0,int(y-ry)-1),min(W,int(x+rx)+3),min(H,int(y+ry)+3)
        if x1<=x0 or y1<=y0:return
        yy,xx=np.mgrid[y0:y1,x0:x1];m=((xx-x)/max(.4,rx))**2+((yy-y)/max(.4,ry))**2<=1.0;s.i.paste((*c,255),(x0,y0),Image.fromarray((m*255).astype('uint8'),'L'))
    def ln(s,q,c,w=1):s.d.line([(round(x),round(y+s.oy)) for x,y in q],fill=c,width=w)
    def px(s,x,y,c):
        x,y=round(x),round(y+s.oy)
        if 0<=x<W and 0<=y<H:s.i.putpixel((x,y),(*c,255))
    def rr(s,x0,y0,x1,y1,c):s.r(x0+1,y0,x1-1,y1,c);s.r(x0,y0+1,x1,y1-1,c)      # rectangulo de esquinas suaves
def orilla(im,c=OL):
    a=np.array(im);m=a[...,3]>0;g=m.copy();g[1:]|=m[:-1];g[:-1]|=m[1:];g[:,1:]|=m[:,:-1];g[:,:-1]|=m[:,1:];a[g&~m]=(*c,255);return Image.fromarray(a,'RGBA')
def ramp(b,f=(1.42,1,.72,.5)):return [tuple(min(255,int(v*k+(18 if k>1 else 0))) for v in b) for k in f]   # luz, base, sombra, lado
def caja3(l,x,y,w,h,dx,dy,c,borde=1):
    """caja en tres cuartos: frente, tapa y costado derecho"""
    l.p([(x+w,y),(x+w+dx,y-dy),(x+w+dx,y+h-dy),(x+w,y+h)],c[3]);l.p([(x,y),(x+dx,y-dy),(x+w+dx,y-dy),(x+w,y)],c[0]);l.r(x,y,x+w,y+h,c[1])
    if borde:l.r(x,y,x+w,y,c[0]);l.r(x,y+h,x+w,y+h,c[2]);l.r(x,y,x,y+h-1,c[0])
def ojos(l,x1,x2,y,o=0,w=4,h=3,neg=1):
    """ojos rojos enojados; o: 0 normal, 1 parpadeo, 2 furia"""
    for k,x in enumerate((x1,x2)):
        if neg:l.r(x-1,y-1,x+w,y+h,NG)
        if o==1:l.r(x,y+h-1,x+w-1,y+h-1,RO[1]);continue
        l.r(x,y,x+w-1,y+h-1,RO[1]);l.r(x+(1 if w>2 else 0),y+1,x+min(w-1,2),y+h-1,RO[2])
        if o==2:l.px(x+1,y+1,(255,240,200))
        for u in range(w):
            t=(u if k==0 else w-1-u)
            if t>=w-2:l.px(x+u,y,NG)
def boca(l,x0,y,x1,a,n=4,h0=2,h1=8,c=NG,abajo=1,len_=None):
    """boca con colmillos: a=0 cerrada (solo dientes), a=1 abierta"""
    h=h0+(h1-h0)*a;l.r(x0,y,x1,y+h,c)
    if len_ and a>.4:l.e((x0+x1)/2-1,y+h,(x1-x0)*.28,h*.42,len_);l.r(x0,y+h+1,x1,y+h+4,(0,0,0,0)) if 0 else None
    s=(x1-x0+1)/n
    for i in range(n):
        x=x0+i*s+s*.22;q=2 if a>.35 else 1;l.r(x,y,x+max(1,s*.36),y+q-1,BL)
        if a>.35:l.px(x+.4,y+q,BL)
        if abajo and a>.3:l.r(x+s*.35,y+h-1,x+s*.35+max(0,s*.25),y+h,BL)
class S:
    def __init__(s,**k):s.m=0;s.o=0;s.k=0;s.t=0;s.j=-1;s.atk=0;s.__dict__.update(k)
def patas(im,tipo,c,xs,p,dx=0):
    """p=(altura1,altura2) de cada pata"""
    if tipo is None:return
    if tipo=='G':
        for i in(1,0):
            l=L();x=xs[i]+dx;y=GY-max(0,p[i]);a,b,e=(c[2],c[3],c[1]) if i else (c[1],c[2],c[0]);l.r(x-2,BY-5,x+5,y-3,a);l.r(x-6,y-5,x+7,y,a);l.r(x-6,y-5,x+3,y-4,e);l.r(x-6,y-1,x+7,y,b);im.alpha_composite(orilla(l.i))
        return
    if tipo=='R':
        for i in(1,0):
            l=L();x=xs[i]+dx;y=GY;l.e(x,y-6,7,6.6,(44,46,62));l.e(x,y-6,4,3.8,(150,158,180));q=(p[2] if len(p)>2 else 0)*.7;l.ln([(x-cos(q)*3,y-6-sin(q)*3),(x+cos(q)*3,y-6+sin(q)*3)],(70,76,100));im.alpha_composite(orilla(l.i))
        return
    for i in(1,0):
        l=L();x=xs[i]+dx;y=GY-max(0,p[i]);d=i==1;a,b,e=(c[2],c[3],c[3]) if d else (c[1],c[2],c[0])
        if tipo=='pie':l.r(x+1,BY-3-max(0,p[i])*.6,x+3,y-2,a);l.r(x-2,y-2,x+3,y,a);l.r(x-2,y-2,x+1,y-2,e);l.r(x+1,y,x+3,y,b)
        elif tipo=='rueda':
            q=int(p[2] if len(p)>2 else 0)%2;l.r(x,BY-2,x+1,y-3,(120,128,146));l.e(x+.5,y-2,2.6,2.6,(52,54,68));l.px(x+(0 if q else 1),y-2,(190,198,214));l.px(x+(1 if q else 0),y-3+q,(120,128,146))
        elif tipo=='garra':l.r(x+1,BY-3,x+2,y-1,a);l.r(x-2,y,x+3,y,a);l.px(x-2,y-1,e);l.px(x+3,y-1,b)
        im.alpha_composite(orilla(l.i))
def cuerpo(im,fn,st,dx=0,dy=0,sq=0,inc=0,rot=0,piv=None,ancho=1):
    """aplaste (filas), inclinacion (corte) y giro del cuerpo; la orilla se pone al final para que siempre quede limpia"""
    l=L(oy=OFY);r=fn(l,st);l=r or l;a=l.i
    if sq:
        h=BY+1;b=a.crop((0,0,W,h)).resize((W,max(4,h-round(sq))),0);c=Image.new('RGBA',(W,H));c.paste(b,(0,h-b.height));a2=a.crop((0,h,W,H));c.paste(a2,(0,h));a=c
    if ancho!=1:
        w=max(3,round(W*abs(ancho)));b=a.resize((w,H),0)
        if ancho<0:b=b.transpose(Image.FLIP_LEFT_RIGHT)
        c=Image.new('RGBA',(W,H));x=round(CX-CX*abs(ancho)) if ancho>0 else round(CX-(W-CX)*abs(ancho));c.paste(b,(x,0));a=c
    if inc:
        n=np.array(a);o=np.zeros_like(n)
        for y in range(H):
            k=round(-inc*(BY-y)/40)
            if k>=0:o[y,k:]=n[y,:W-k]
            else:o[y,:k]=n[y,-k:]
        a=Image.fromarray(o,'RGBA')
    if rot:a=a.rotate(rot,Image.NEAREST,center=piv or (CX,BY-14))
    if dx or dy:c=Image.new('RGBA',(W,H));c.paste(a,(round(dx),round(dy)));a=c
    im.alpha_composite(orilla(a))
def polvo(im,x,y,j,n=5,c=(232,222,206),s=1):
    if not 0<=j<9:return
    l=L();k=j/9
    for i in range(n):
        d=(i-(n-1)/2)/((n-1)/2 or 1);l.e(x+d*(6+16*k)*s,y-abs(1-abs(d))*5*k-1.5*k,2.8*(1-k)*s+.3,2.2*(1-k)*s+.3,c if i%2 else tuple(int(v*.82) for v in c))
    im.alpha_composite(l.i)
def golpe(im,x,y,j,s=1,c=(255,214,84)):
    """estrellita de impacto: blanco, color, ganchitos"""
    if not 0<=j<6:return
    l=L();R=(5,9,10,8,9,10)[j]*s
    for i in range(8):
        a=i*pi/4+.2;q=R*(1 if i%2==0 else .62);r0=0 if j<3 else R*(.45+.12*(j-3))
        for z in range(int(r0*2),int(q*2)):l.px(x+cos(a)*z/2,y+sin(a)*z/2*.9,BL if j<2 or z/2<q*.45 else c);(l.px(x+cos(a)*z/2+1,y+sin(a)*z/2*.9,BL if j<2 else c) if z/2<q*.6 and j<4 else 0)
    im.alpha_composite(orilla(l.i,(150,60,20)) if j<3 else l.i)
eo=lambda t:1-(1-min(1,max(0,t)))**3
io=lambda t:(lambda t:t*t*(3-2*t))(min(1,max(0,t)))
# ------------------------------------------------ registro
E_={};AL=[0]
def enemigo(n,tipo='muerde',pie='pie',cp=(150,150,160),xs=(CX-9,CX+7),parte=None,vuela=0,imp=16,col=(255,214,84),z=1):
    def d(f):E_[n]=dict(f=f,tipo=tipo,pie=pie,cp=ramp(cp),xs=xs,parte=parte,vuela=vuela,imp=imp,col=col,z=z);return f
    return d
def cuadro(n,modo,f):
    G=E_[n];im=Image.new('RGBA',(W,H),(0,0,0,0));fn,T,X=G['f'],G['tipo'],G['xs'];v=G['vuela'];z=G['z'];st=S(t=f)
    fl=lambda f:-v-1.6*sin(f/36*2*pi) if v else 0
    if modo=='i':
        w=f/36*2*pi;st.m=.0+(.35*max(0,sin(w-1.2)));st.o=1 if f in(22,23) else 0;st.k=.5+.5*sin(w)
        patas(im,G['pie'],G['cp'],X,(0,0,0));cuerpo(im,fn,st,sq=round(1.2+1.2*sin(w)) if not v else 0,dy=fl(f));return im
    if modo=='w':
        w=f/18*2*pi;st.m=.15 if (f//9)%2 else 0;st.k=.5+.5*sin(w);wh=G['pie']=='rueda'
        patas(im,G['pie'],G['cp'],X,(0,0,f//2) if wh else (4*z*max(0,sin(w)),4*z*max(0,-sin(w))));cuerpo(im,fn,st,dy=fl(f*2) if v else -(0 if wh else round(1.6*abs(sin(w)))),inc=(3 if wh else 2.4)+1.6*sin(w)*(0 if wh else 1));return im
    # ataque: 36 cuadros, el golpe cae en imp (16)
    j=f-16;st.atk=1;st.j=j;st.o=2 if 3<f<28 else 0;ant=io(f/9) if f<10 else 0
    dx=dy=sq=inc=rot=0;an=1;pa=(0,0,f//2)
    if T in('embiste','muerde'):
        if f<10:dx=6*ant*z;inc=-5*ant;sq=2.5*ant;st.m=.5*ant if T=='muerde' else 0
        elif f<17:u=(f-9)/7;dx=6*z-26*z*u**1.6;inc=9*u;dy=-7*z*sin(pi*u) if T=='muerde' else 0;st.m=1 if T=='muerde' and f<16 else (0 if T=='muerde' else .6)
        else:u=io((f-19)/14);dx=-20*z*(1-u);inc=5*(1-u)-3*sin(pi*min(1,(f-16)/8));sq=3*(1-eo((f-16)/7));st.m=(0 if f<20 else .7 if f<23 else 0) if T=='muerde' else .3*(1-u)
        pa=(3*abs(sin(f*1.1)),3*abs(cos(f*1.1)),f) if 10<=f<17 or 20<f<31 else (0,0,f//3)
    elif T=='aplasta':
        if f<8:sq=6*io(f/7)*z;inc=-2
        elif f<17:u=(f-7)/9;dx=-15*z*u;dy=-26*z*sin(pi*min(1,u*1.02))**.8;sq=-3*sin(pi*u);rot=-10*sin(pi*u);st.m=.8
        else:u=io((f-23)/11);dx=-15*z*(1-u);sq=7*z*(1-eo((f-17)/6));dy=-7*sin(pi*min(1,max(0,(f-23)/9)));st.m=.2
        pa=(0,0,0) if dy>-1 else (-1,-1,0)
    elif T=='estoca':
        if f<10:inc=-7*ant;dx=5*ant;rot=-14*ant
        elif f<17:u=(f-9)/7;rot=-14+92*u**1.7;dx=5-14*u;dy=-5*sin(pi*u)
        else:u=io((f-20)/13);rot=78*(1-u);dx=-9*(1-u)
    elif T=='gira':
        if f<8:inc=-5*ant;sq=2*ant;an=1
        elif f<27:u=(f-7)/20;an=cos((f-7)/20*6*pi);an=(.12 if an>=0 else -.12) if abs(an)<.12 else an;dx=-19*sin(pi*min(1,u*1.05));dy=-3*sin(pi*u)
        else:u=io((f-27)/8);inc=3*sin(pi*u)
    elif T=='escupe':
        if f<11:sq=-2.5*ant;inc=-6*ant;dx=3*ant;st.m=0
        elif f<26:u=(f-11)/15;st.m=1;inc=5*eo(u*4)-1.5*(f%2);dx=3-8*eo(u*3);sq=1+(f%2)
        else:u=io((f-26)/9);st.m=.6*(1-u);inc=4*(1-u);dx=-5*(1-u)
    elif T=='latigo':
        if f<10:inc=-6*ant;dx=4*ant;st.k=-ant
        elif f<17:u=(f-9)/7;st.k=u**1.5;inc=-6+13*u;dx=4-10*u;st.m=1
        else:u=io((f-19)/13);st.k=1-u;inc=7*(1-u);dx=-6*(1-u);st.m=1-u
    alc=0
    if T in('embiste','aplasta','estoca','muerde','gira'):alc=-(118 if T!='estoca' else 92)*(0 if f<8 else ((f-8)/8)**1.5 if f<16 else 1 if f<20 else 1-io((f-20)/13))
    dx+=alc
    vuelo=dy<-6 and T in('aplasta','muerde')
    if G['pie']:
        if vuelo or (T=='estoca' and f>9 and f<33 and 0):
            l=L();[(l.r(x+dx,BY-1+dy,x+2+dx,BY+3+dy,G['cp'][2 if i else 1]),l.r(x-1+dx,BY+2+dy,x+2+dx,BY+3+dy,G['cp'][2 if i else 1])) for i,x in enumerate(X)];im.alpha_composite(orilla(l.i))
        else:patas(im,G['pie'],G['cp'],X,pa,dx)
    cuerpo(im,fn,st,dx,dy+fl(f),sq,inc,rot,ancho=an)
    if T=='aplasta':polvo(im,CX-15*z+alc,GY,j-1,7,s=1.2*z);golpe(im,CX-34*z+alc,GY-12*z,j,2.6,G['col'])
    elif T in('embiste','muerde','gira','estoca'):golpe(im,CX-40*z+alc+(-2 if T=='estoca' else 0),GY-(16 if T!='estoca' else 10)*z,j,2.6,G['col'])
    if T=='embiste':polvo(im,CX+16,GY,f-11,3,s=.8)
    if G['parte']:
        AL[0]=alc;t=Image.new('RGBA',(W,H));G['parte'](t,f,dx);b=Image.new('RGBA',(W,H));b.paste(t,(round(alc),0));im.alpha_composite(b)
    return im
def chorro(im,f,dib,n=7,x0=CX-20,y0=GY-24,vx=2.3,vy=-1.1,g=.17,ini=12,paso=1.6,abre=1.5):
    """particulas que salen de la boca hacia los heroes"""
    for i in range(n):
        k=f-ini-i*paso
        if k<=0:continue
        q=random.Random(i*7+3);x=x0-k*(vx+q.uniform(-.3,.5));y=y0+k*(vy+q.uniform(-.5,.5)*abre)+k*k*g/2
        if x>-4 and y<GY:l=L();dib(l,x,y,i,k);im.alpha_composite(orilla(l.i))
def hojas(n,modos='iwa'):
    return {m:[cuadro(n,m,f) for f in range(36)] for m in modos}
