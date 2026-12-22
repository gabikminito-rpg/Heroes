"""motor de jefes: idle, a1, a2, ult y entrada; lienzo grande (el cuerpo se dibuja en 300x136 con piso en y=126 y centro CX)"""
import numpy as np,math,random
from PIL import Image,ImageDraw
NF={'idle':36,'a1':36,'a2':46,'ult':60,'in':72}
H0=136;OFY=104;W,H=300,H0+OFY;GY=126+OFY;BY=119+OFY;CX=196
OL=(16,14,22);NG=(22,14,24);BL=(255,252,244);CR=(214,204,190);RO=[(120,10,22),(224,28,36),(255,96,72)]
AC=[(240,246,252),(188,198,216),(128,138,164),(80,88,116)];OR=[(255,236,150),(246,194,66),(196,134,34),(136,86,22)];MA=[(222,158,100),(170,108,64),(122,74,48),(84,50,38)]
sin,cos,pi=math.sin,math.cos,math.pi
eo=lambda t:1-(1-min(1,max(0,t)))**3
io=lambda t:(lambda t:t*t*(3-2*t))(min(1,max(0,t)))
cl=lambda t:min(1,max(0,t))
def rebote(t):   # cae y rebota: 0 arriba, 1 en el piso
    t=cl(t);n,d=7.5625,2.75
    if t<1/d:return n*t*t
    if t<2/d:t-=1.5/d;return n*t*t+.75
    if t<2.5/d:t-=2.25/d;return n*t*t+.9375
    t-=2.625/d;return n*t*t+.984375
class L:
    def __init__(s,h=None,oy=0):s.oy=oy;s.i=Image.new('RGBA',(W,h or H),(0,0,0,0));s.d=ImageDraw.Draw(s.i)
    def p(s,q,c):s.d.polygon([(round(x),round(y+s.oy)) for x,y in q],fill=c)
    def r(s,x0,y0,x1,y1,c):
        x0,y0,x1,y1=map(round,(x0,y0+s.oy,x1,y1+s.oy))
        if x1>=x0 and y1>=y0:s.d.rectangle((x0,y0,x1,y1),fill=c)
    def e(s,x,y,rx,ry,c,w=0):
        y+=s.oy;rx=max(.4,rx);ry=max(.4,ry);a0=max(0,int(x-rx)-1);b0=max(0,int(y-ry)-1);a1=min(W,int(x+rx)+3);b1=min(s.i.height,int(y+ry)+3)
        if a1<=a0 or b1<=b0:return
        yy,xx=np.mgrid[b0:b1,a0:a1];m=((xx-x)/rx)**2+((yy-y)/ry)**2<=1
        if w:m&=~(((xx-x)/max(.3,rx-w))**2+((yy-y)/max(.3,ry-w))**2<=1)
        s.i.paste((*c,255),(a0,b0),Image.fromarray((m*255).astype(np.uint8)))
    def ln(s,q,c,w=1):s.d.line([(round(x),round(y+s.oy)) for x,y in q],fill=c,width=int(w))
    def px(s,x,y,c):
        x,y=round(x),round(y+s.oy)
        if 0<=x<W and 0<=y<s.i.height:s.i.putpixel((x,y),(*c,255))
    def rr(s,x0,y0,x1,y1,c):s.r(x0+1,y0,x1-1,y1,c);s.r(x0,y0+1,x1,y1-1,c)
def orilla(im,c=OL):
    a=np.array(im);m=a[...,3]>0;g=m.copy();g[1:]|=m[:-1];g[:-1]|=m[1:];g[:,1:]|=m[:,:-1];g[:,:-1]|=m[:,1:];a[g&~m]=(*c,255);return Image.fromarray(a,'RGBA')
def ramp(b,f=(1.42,1,.72,.5)):return [tuple(min(255,int(v*k+(18 if k>1 else 0))) for v in b) for k in f]
def caja3(l,x,y,w,h,dx,dy,c):
    l.p([(x+w,y),(x+w+dx,y-dy),(x+w+dx,y+h-dy),(x+w,y+h)],c[3]);l.p([(x,y),(x+dx,y-dy),(x+w+dx,y-dy),(x+w,y)],c[0]);l.r(x,y,x+w,y+h,c[1]);l.r(x,y,x+w,y,c[0]);l.r(x,y+h,x+w,y+h,c[2]);l.r(x,y,x,y+h-1,c[0])
def ojosG(l,x1,x2,y,o=0,w=9,h=7,neg=1,mar=NG):
    for k,x in enumerate((x1,x2)):
        if neg:l.r(x-1,y-1,x+w,y+h,mar)
        if o==1:l.r(x,y+h-2,x+w-1,y+h-1,RO[1]);continue
        if o==3:continue      # apagados
        l.r(x,y,x+w-1,y+h-1,RO[0]);l.r(x+1,y+1,x+w-2,y+h-1,RO[1]);l.r(x+2,y+3,x+w-4,y+h-2,RO[2]);l.r(x+3,y+3,x+4,y+4,(255,236,200) if o==2 else (255,180,150))
        for u in range(w):t=u if k==0 else w-1-u;l.r(x+u,y-1,x+u,y-1+t*.5,mar)
def bocaG(l,x0,y,x1,a,n=6,h0=4,h1=18,c=NG,len_=None):
    h=h0+(h1-h0)*a;l.r(x0,y,x1,y+h,c)
    if len_ and a>.3:
        for i in range(int(h*.45)):q=1-(i/max(1,h*.45))**2;l.r((x0+x1)/2-(x1-x0)*.3*q**.5,y+h-i,(x0+x1)/2+(x1-x0)*.3*q**.5,y+h-i,len_)
    s=(x1-x0+1)/n;t=3+3*a
    for i in range(n):
        x=x0+i*s;l.p([(x+.6,y),(x+s-1.4,y),(x+s/2-.4,y+t)],BL);l.px(x+s-2,y+1,CR)
        if a>.2 and i<n-1:l.p([(x+s*.5+1,y+h),(x+s*1.5-1,y+h),(x+s,y+h-t*.8)],BL)
class S:
    def __init__(s,**k):s.m=0;s.o=0;s.k=0;s.t=0;s.j=-99;s.atk=0;s.u=1;s.modo='';s.__dict__.update(k)
def patas(im,tipo,c,xs,p,dx=0,dy=0):
    if tipo is None:return
    for i in(1,0):
        l=L();x=xs[i]+dx;y=GY-max(0,p[i])+dy;a,b,e=(c[2],c[3],c[1]) if i else (c[1],c[2],c[0])
        if tipo=='G':l.r(x-2,BY-5+dy,x+5,y-3,a);l.r(x-6,y-5,x+7,y,a);l.r(x-6,y-5,x+3,y-4,e);l.r(x-6,y-1,x+7,y,b)
        elif tipo=='R':y=GY+dy;l.e(x,y-6,7,6.6,(44,46,62));l.e(x,y-6,4,3.8,(150,158,180));q=(p[2] if len(p)>2 else 0)*.7;l.ln([(x-cos(q)*3,y-6-sin(q)*3),(x+cos(q)*3,y-6+sin(q)*3)],(70,76,100))
        im.alpha_composite(orilla(l.i))
def polvo(im,x,y,j,n=5,c=(232,222,206),s=1,d=9):
    if not 0<=j<d:return
    l=L();k=j/d
    for i in range(n):u=(i-(n-1)/2)/((n-1)/2 or 1);l.e(x+u*(6+16*k)*s,y-abs(1-abs(u))*5*k*s-1.5*k,2.8*(1-k)*s+.3,2.2*(1-k)*s+.3,c if i%2 else tuple(int(v*.82) for v in c))
    im.alpha_composite(l.i)
def golpe(im,x,y,j,s=1,c=(255,214,84)):
    if not 0<=j<6:return
    j=int(j);l=L();R=(5,9,10,8,9,10)[j]*s
    for i in range(8):
        a=i*pi/4+.2;q=R*(1 if i%2==0 else .62);r0=0 if j<3 else R*(.45+.12*(j-3))
        for z in range(int(r0*2),int(q*2)):
            w=max(1,(1-z/2/q)*s*1.2);k=BL if j<2 or z/2<q*.45 else c;xx,yy=x+cos(a)*z/2,y+sin(a)*z/2*.9;l.r(xx,yy,xx+w-1,yy+w-1,k)
    im.alpha_composite(orilla(l.i,(150,60,20)) if j<3 else l.i)
def chorro(im,f,dib,n=7,x0=0,y0=0,vx=4,vy=-1,g=.12,ini=12,paso=1.6,abre=1.5,seed=7,rot=0):
    paso*=1.55;vx*=1.12
    for i in range(n):
        k=f-ini-i*paso
        if k<=0:continue
        q=random.Random(i*seed+3);x=x0-k*(vx+q.uniform(-.4,.6));y=y0+k*(vy+q.uniform(-.5,.5)*abre)+k*k*g/2
        if x>-10 and y<GY+6:l=L();dib(l,x,y,i,k);im.alpha_composite(orilla(l.i))
        elif x>-10:
            kk=k-(-(vy)+math.sqrt(max(0,vy*vy+2*g*(GY+6-y0))))/max(.01,g) if g>0 else 9
            if 0<=kk<6:golpe(im,x,GY-1,kk,.9)
def chis(im,f,x,y,c,n=6,ini=14,s=1):
    for i in range(n):
        k=f-ini-i*.4
        if 0<k<11:a=pi+.35+i*(pi*.9)/n;l=L();r=max(.6,2.6*(1-k/11))*s;l.e(x+cos(a)*k*3.2*s,y+sin(a)*k*2.2*s+k*k*.16*s,r,r,c[i%len(c)]);im.alpha_composite(orilla(l.i))
def onda(im,x,y,j,c,d=14,r=170,c2=BL):
    if not 0<=j<d:return
    l=L();u=eo(j/d);rx=12+r*u
    l.e(x,y,rx,rx*.2,c,2.4*(1-j/d)+.8);l.e(x,y,rx*.8,rx*.16,c2,1.2) if j<d*.6 else None;a=np.array(l.i);a[min(H-1,GY+9):]=0;im.alpha_composite(Image.fromarray(a,'RGBA'))
def carga(im,f,x,y,c,d=20,r=58,n=16):   # energia que se junta antes de la ulti
    if f>=d:return
    l=L()
    for i in range(n):
        u=((f/d*1.6+i*.137)%1);a=i*2.39996;q=r*(1-u)+8;s=2+2*u;l.r(x+cos(a)*q,y+sin(a)*q*.8,x+cos(a)*q+s-1,y+sin(a)*q*.8+s-1,c if i%3 else BL)
    im.alpha_composite(orilla(l.i,tuple(int(v*.35) for v in c)))
def cae(im,f,dib,xs,ini,paso=2,alto=170,vel=9,imp=None,s=1.3,c=(255,214,84)):   # lluvia de cosas sobre el equipo
    alto*=1.25;vel*=1.25
    for i,(x,gy) in enumerate(xs):
        k=f-ini-i*paso;n=alto/vel
        if 0<=k<n:l=L();dib(l,x+(n-k)*2.2,gy-(n-k)*vel,i,k);im.alpha_composite(orilla(l.i))
        elif 0<=k-n<9:(imp or (lambda im,x,y,j,i:(golpe(im,x,y-4,j,s,c),polvo(im,x,y,j,7,s=1.2*s))))(im,x,gy,k-n,i)
ZON=[(CX-150,GY-30),(CX-120,GY-4),(CX-172,GY-12),(CX-104,GY-24),(CX-138,GY+4),(CX-182,GY+2),(CX-160,GY-20),(CX-112,GY+6),(CX-128,GY-34)]
def columnas(im,f,dib,ini,n=6,x0=CX-64,dx=-21,paso=1.7,d=13):   # cosas que brotan del piso y avanzan
    for i in range(n):
        k=f-ini-i*paso
        if 0<=k<d:u=sin(pi*min(1,(k+1)/d))**.6;l=L();dib(l,x0+dx*i,GY-3+(i%3-1)*5,u,i,k);im.alpha_composite(orilla(l.i))
def haz(im,x0,y0,x1,y1,j,d,cs,w=7,punta=1):   # rayo grueso
    if not 0<=j<d:return
    u=min(1,(j+1)/4);v=min(1,(d-j)/4);x2,y2=x0+(x1-x0)*u,y0+(y1-y0)*u;L_=math.hypot(x2-x0,y2-y0);nx,ny=-(y2-y0)/L_,(x2-x0)/L_;l=L()
    for c,k in zip(cs,(1,.66,.32)):q=w*k*v*(1+.12*(j%2));l.p([(x0+nx*q*.6,y0+ny*q*.6),(x2+nx*q,y2+ny*q),(x2-nx*q,y2-ny*q),(x0-nx*q*.6,y0-ny*q*.6)],c);l.e(x0,y0,q*.8,q*.8,c);l.e(x2,y2,q*1.05,q*1.05,c)
    im.alpha_composite(orilla(l.i,tuple(int(z*.4) for z in cs[0])))
    if punta and u>=1 and j%6<6:golpe(im,x2,y2,j%6,1.8,cs[1])
def rayoz(im,x,y0,y1,seed,c=(120,220,255),w=3,sx=0):
    R=random.Random(seed);n=7;P=[(x+sx*(1-i/n)+(R.uniform(-7,7) if 0<i<n else 0),y0+(y1-y0)*i/n) for i in range(n+1)];l=L();l.ln(P,c,w+2);l.ln(P,(250,255,255),max(1,w-1));q=P[3];l.ln([q,(q[0]-9,q[1]+9),(q[0]-7,q[1]+17)],c,2);im.alpha_composite(orilla(l.i,tuple(int(z*.4) for z in c)))
def llama(l,x,y,w,h,t=0,cs=((226,66,34),(255,150,48),(255,232,140))):
    q=sin(t)*w*.12
    for c,k in zip(cs,(1,.68,.36)):l.p([(x-w*k/2,y),(x-w*k*.52,y-h*k*.38),(x-w*k*.3+q*.5,y-h*k*.62),(x-w*k*.16,y-h*k*.42),(x+q*k,y-h*k),(x+w*k*.2,y-h*k*.46),(x+w*k*.36+q*.4,y-h*k*.7),(x+w*k*.52,y-h*k*.34),(x+w*k/2,y)],c)
# ---------------- cuerpo como imagen suelta
def hoja(fn,st,dx=0,dy=0,sq=0,inc=0,rot=0,ancho=1,piv=None,esc=1,linea=1):
    l=L(H0+18,18);fn(l,st);a=Image.new('RGBA',(W,H),(0,0,0,0));a.paste(l.i,(0,OFY-18))
    if sq:h=BY+1;b=a.crop((0,0,W,h)).resize((W,max(4,h-round(sq))),0);c=Image.new('RGBA',(W,H));c.paste(b,(0,h-b.height));c.paste(a.crop((0,h,W,H)),(0,h));a=c
    if esc!=1:
        w,h=max(2,round(W*esc)),max(2,round(H*esc));b=a.resize((w,h),0);c=Image.new('RGBA',(W,H));c.paste(b,(round(CX-CX*esc),round(BY-BY*esc)));a=c
    if ancho!=1:
        w=max(3,round(W*abs(ancho)));b=a.resize((w,H),0)
        if ancho<0:b=b.transpose(Image.FLIP_LEFT_RIGHT)
        c=Image.new('RGBA',(W,H));x=round(CX-CX*abs(ancho)) if ancho>0 else round(CX-(W-CX)*abs(ancho));c.paste(b,(x,0));a=c
    if inc:
        n=np.array(a);o=np.zeros_like(n)
        for y in range(H):
            k=round(-inc*(BY-y)/60)
            if k>0:o[y,k:]=n[y,:W-k]
            elif k<0:o[y,:k]=n[y,-k:]
            else:o[y]=n[y]
        a=Image.fromarray(o,'RGBA')
    if rot:a=a.rotate(rot,Image.NEAREST,center=piv or (CX,BY-30))
    if dx or dy:c=Image.new('RGBA',(W,H));c.paste(a,(round(dx),round(dy)));a=c
    return orilla(a) if linea else a
J_={}
def jefe(n,pie='G',cp=(150,150,160),xs=(CX-22,CX+20),a1=('embiste',None),a2=('escupe',None),ult=('aplasta',None),vuela=0,col=(255,214,84),z=1.6,hit=(16,20,30),kw=None):
    def d(f):J_[n]=dict(f=f,pie=pie,cp=ramp(cp),xs=xs,a1=a1,a2=a2,ult=ult,vuela=vuela,col=col,z=z,hit=hit,ent=None);return f
    return d
def entrada(n,tt=.7,cin=4.6,zm=.4):
    def d(f):J_[n]['ent']=f;J_[n]['tt']=tt;J_[n]['cin']=cin;J_[n]['zm']=zm;return f
    return d
def pinta(G,im,st,pa=(0,0,0),pdx=0,pdy=0,**k):
    if G['pie']:patas(im,G['pie'],G['cp'],G['xs'],pa,pdx,pdy)
    im.alpha_composite(hoja(G['f'],st,**k))
def reposo(G,im,f,**extra):
    w=f/36*2*pi;st=S(t=f,m=.35*max(0,sin(w-1.2)),o=1 if f%36 in(22,23) else 0,k=.5+.5*sin(w));v=G['vuela'];pinta(G,im,st,sq=0 if v else round(1.4+1.4*sin(w)),dy=(-v-2.2*sin(w)) if v else 0,**extra)
def pose(T,f,z):   # movimiento del ataque; el golpe cae en 16
    dx=dy=sq=inc=rot=0;an=1;m=k=0;pa=(0,0,f/2);ant=io(f/9) if f<10 else 0
    if T in('embiste','muerde'):
        if f<10:dx=6*ant*z;inc=-5*ant;sq=2.5*ant;m=.5*ant if T=='muerde' else 0
        elif f<17:u=(f-9)/7;dx=6*z-30*z*u**1.6;inc=9*u;dy=-7*z*sin(pi*u) if T=='muerde' else 0;m=(1 if f<16 else 0) if T=='muerde' else .6
        else:u=io((f-19)/14);dx=-24*z*(1-u);inc=5*(1-u)-3*sin(pi*min(1,(f-16)/8));sq=3*(1-eo((f-16)/7));m=(0 if f<20 else .7 if f<23 else 0) if T=='muerde' else .3*(1-u)
        pa=(3*abs(sin(f*1.1))*z,3*abs(cos(f*1.1))*z,f) if 10<=f<17 or 20<f<31 else (0,0,f/3)
    elif T=='aplasta':
        if f<8:sq=6*io(f/7)*z;inc=-2
        elif f<17:u=(f-7)/9;dx=-22*z*u;dy=-26*z*sin(pi*min(1,u*1.02))**.8 if u<.98 else 0;sq=-3*sin(pi*u);rot=-8*sin(pi*u);m=.8
        else:u=io((f-23)/11);dx=-22*z*(1-u);sq=7*z*(1-eo((f-17)/6));dy=-7*sin(pi*cl((f-23)/9));m=.2
    elif T=='estoca':
        if f<10:inc=-7*ant;dx=5*ant*z;rot=-14*ant
        elif f<17:u=(f-9)/7;rot=-14+64*u**1.7;dx=5*z-24*z*u;dy=-5*z*sin(pi*u)
        else:u=io((f-20)/13);rot=50*(1-u);dx=-19*z*(1-u)
        m=.6
    elif T=='gira':
        if f<8:inc=-5*ant;sq=2*ant
        elif f<27:u=(f-7)/20;an=cos(u*6*pi);an=(.14 if an>=0 else -.14) if abs(an)<.14 else an;dx=-24*z*sin(pi*min(1,u*1.05));dy=-3*sin(pi*u)
        else:u=io((f-27)/8);inc=3*sin(pi*u)
        m=.5
    elif T=='escupe':
        if f<11:sq=-2.5*ant;inc=-6*ant;dx=3*ant
        elif f<26:u=(f-11)/15;m=1;inc=5*eo(u*4)-1.5*(int(f)%2);dx=3-8*eo(u*3);sq=1+(int(f)%2)
        else:u=io((f-26)/9);m=.6*(1-u);inc=4*(1-u);dx=-5*(1-u)
    elif T=='latigo':
        if f<10:inc=-6*ant;dx=4*ant;k=-ant
        elif f<17:u=(f-9)/7;k=u**1.5;inc=-6+13*u;dx=4-10*u;m=1
        else:u=io((f-19)/13);k=1-u;inc=7*(1-u);dx=-6*(1-u);m=1-u
    elif T=='ruge':
        if f<9:sq=5*ant;inc=-4*ant
        elif f<29:u=(f-9)/20;m=1;sq=-3+(int(f)%2)*2;dx=(int(f)%2)*2-1;inc=4
        else:u=io((f-29)/6);m=.5*(1-u);inc=4*(1-u)
    return dict(dx=dx,dy=dy,sq=sq,inc=inc,rot=rot,ancho=an),m,k,pa
_BY=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16
def cuadro(n,modo,f):
    im=cuadro_(n,modo,f)
    if modo in('in','ult'):a=np.array(im);y=np.arange(46)[:,None];x=np.arange(W)[None,:];a[:46][(y/46)<=_BY[(y//2)%4,(x//2)%4]+.02]=0;im=Image.fromarray(a,'RGBA')
    return im
def cuadro_(n,modo,f):
    G=J_[n];im=Image.new('RGBA',(W,H),(0,0,0,0));v=G['vuela'];z=G['z']
    if modo=='idle':reposo(G,im,f);return im
    if modo=='in':
        if G['ent'] is None:reposo(G,im,0)
        else:
            r=G['ent'](G,im,f);im=r if r is not None else im
        return im
    T,fx=G[modo];U=modo=='ult';g=(f*.5 if f<20 else min(35,10+(f-20)*.9)) if U else min(f,35);P,m,k,pa=pose(T,g,z);st=S(t=f,atk=1,j=g-16,o=2 if 3<g<30 else 0,m=m,k=k,u=1);st.ult=U;st.modo=modo
    if v:P['dy']+=-v-2.2*sin(f/36*2*pi)*(1 if not U else 0)
    j=(f-27) if U else f-16
    if U:carga(im,f,CX-6,GY-58-v,G['col'])
    if G['pie']:
        if P['dy']<-4 and T in('aplasta','muerde'):patas(im,G['pie'],G['cp'],G['xs'],(0,0,0),P['dx'],P['dy'])
        else:patas(im,G['pie'],G['cp'],G['xs'],pa,P['dx'])
    im.alpha_composite(hoja(G['f'],st,**P))
    if T=='aplasta':polvo(im,CX-24*z,GY,j-1,9,s=1.8*z*(1.3 if U else 1));golpe(im,CX-46*z,GY-10*z,j,2.3,G['col']);onda(im,CX-26*z,GY,j,(236,226,206),12,80*(2 if U else 1))
    elif T in('embiste','muerde','gira','estoca'):golpe(im,CX-58*z,GY-22*z,j,2.4,G['col'])
    if T=='embiste':polvo(im,CX+34,GY,g-11,5,s=1.5)
    if fx:fx(im,f,P['dx'],j)
    return im
# ---------------- utilidades para entradas
def capa(im,a,y0=None,y1=None,mask=None):   # pega 'a' recortada
    n=np.array(a)
    if y0 is not None:n[:max(0,round(y0))]=0
    if y1 is not None:n[max(0,round(y1)):]=0
    if mask is not None:n[~mask]=0
    im.alpha_composite(Image.fromarray(n,'RGBA'))
def tinte(a,c,k):n=np.array(a).astype(float);m=n[...,3]>0;n[m,:3]=n[m,:3]*(1-k)+np.array(c)*k;return Image.fromarray(n.astype(np.uint8),'RGBA')
def ruge(G,im,f,f0,d=16,**kw):   # rugido final: abre la boca, tiembla y termina igual que el primer cuadro del reposo
    u=(f-f0)/d;v=G['vuela']
    if u>=1:reposo(G,im,0);return
    a=sin(pi*cl(u*1.15))**.7 if u<.87 else 0;st=S(t=f%36 if u<.8 else 0,m=a,o=2 if u<.8 else 0,atk=0);pinta(G,im,st,dx=(1 if f%2 else -1)*(u<.7),sq=round(1.4-4*a),inc=3*a,dy=-v)
R_=random.Random
YY,XX=np.mgrid[0:H,0:W]
