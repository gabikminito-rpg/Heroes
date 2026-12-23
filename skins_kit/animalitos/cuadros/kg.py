"""Kigurumis de animal sobre el cuadro original. Coordenadas en CELDAS (1 celda = 1 pixel del dibujo); 0,0 = esquina de la figura."""
import pickle,math
from lib import *
D2=pickle.load(open('/home/claude/w/snap2.pkl','rb'))
sin,cos,pi=math.sin,math.cos,math.pi
PAD=13
def K(c):
    c=c.lstrip('#');c=''.join(q*2 for q in c) if len(c)==3 else c;return tuple(int(c[i:i+2],16) for i in(0,2,4))
def mix(a,b,t):
    a,b=(K(a) if isinstance(a,str) else a),(K(b) if isinstance(b,str) else b);return '#%02x%02x%02x'%tuple(int(round(a[i]*(1-t)+b[i]*t)) for i in range(3))
def dil4(m):g=m.copy();g[1:]|=m[:-1];g[:-1]|=m[1:];g[:,1:]|=m[:,:-1];g[:,:-1]|=m[:,1:];return g
def dil8(m):g=dil4(m);h=m.copy();h[1:,1:]|=m[:-1,:-1];h[1:,:-1]|=m[:-1,1:];h[:-1,1:]|=m[1:,:-1];h[:-1,:-1]|=m[1:,1:];return g|h
def ero4(m):return ~dil4(~m)
class Ly:   # capa en la rejilla del pixel
    def __init__(s,f,fino=0):
        s.f=f;s.u=1 if fino else 2;h,w=f.H//s.u,f.W//s.u;s.c=np.zeros((h,w,4),np.uint8);iy,ix=np.mgrid[0:h,0:w];s.X=(ix*s.u+s.u/2)/f.k-PAD;s.Y=(iy*s.u+s.u/2)/f.k-PAD;s.q=s.u/f.k
    @property
    def on(s):return s.c[...,3]>0
    def m(s,m,c,solo=0):
        if solo:m=m&s.on
        s.c[m]=(*K(c),255);return s
    def me(s,x,y,rx,ry,a=0):X,Y=s.X-x,s.Y-y;c,n=cos(a),sin(a);return ((X*c+Y*n)/rx)**2+((-X*n+Y*c)/ry)**2<=1
    def mb(s,x0,y0,x1,y1):return (s.X>=x0)&(s.X<x1)&(s.Y>=y0)&(s.Y<y1)
    def mp(s,P):
        r=np.zeros(s.X.shape,bool);n=len(P)
        for i in range(n):
            (x0,y0),(x1,y1)=P[i],P[(i+1)%n]
            if y0==y1:continue
            c=((s.Y>=y0)!=(s.Y>=y1))&(s.X<(x1-x0)*(s.Y-y0)/(y1-y0)+x0);r^=c
        return r
    def ml(s,P,w=.5):   # linea gruesa
        r=np.zeros(s.X.shape,bool)
        W=w if isinstance(w,(list,tuple)) else [w]*len(P)
        for i in range(len(P)-1):
            (x0,y0),(x1,y1)=P[i],P[i+1];dx,dy=x1-x0,y1-y0;t=np.clip(((s.X-x0)*dx+(s.Y-y0)*dy)/max(1e-6,dx*dx+dy*dy),0,1);r|=np.hypot(s.X-x0-t*dx,s.Y-y0-t*dy)<=W[i]*(1-t)+W[i+1]*t
        return r
    def e(s,x,y,rx,ry,c,a=0,solo=0):return s.m(s.me(x,y,rx,ry,a),c,solo)
    def b(s,x0,y0,x1,y1,c,solo=0):return s.m(s.mb(x0,y0,x1,y1),c,solo)
    def p(s,P,c,solo=0):return s.m(s.mp(P),c,solo)
    def l(s,P,c,w=.5,solo=0):return s.m(s.ml(P,w),c,solo)
    def bm(s,x,y,F,C,esp=0):   # mapa de letras en celdas
        for j,r in enumerate(F):
            for i,k in enumerate(r[::-1] if esp else r):
                if k in C:s.m(s.mb(x+i*s.cz,y+j*s.cz,x+(i+1)*s.cz,y+(j+1)*s.cz),C[k])
        return s
    cz=1
    def som(s,c,lado='bi',solo=None):   # sombra de una celda en la orilla de abajo/izquierda
        m=s.on;z=np.zeros_like(m)
        if 'b' in lado:q=m.copy();q[:-1]&=~m[1:];q[-1]=0;z|=q&m
        if 'i' in lado:q=m.copy();q[:,1:]&=~m[:,:-1];z|=q&m
        if 'd' in lado:q=m.copy();q[:,:-1]&=~m[:,1:];z|=q&m
        if 'a' in lado:q=m.copy();q[1:]&=~m[:-1];z|=q&m
        if solo is not None:z&=solo
        return s.m(z,c)
    def ori(s,c='#1a1420',ocho=0):m=s.on;g=(dil8 if ocho else dil4)(m)&~m;return s.m(g,c)
    def sale(s):r=s.c.repeat(s.u,0).repeat(s.u,1);o=np.zeros((s.f.H,s.f.W,4),np.uint8);o[:r.shape[0],:r.shape[1]]=r[:s.f.H,:s.f.W];return o
class Fig:
    def __init__(s,i):
        s.i=i
        if i in D2:a=D2[i][0];s.k=2.;
        else:
            a=np.array(cel(i));al=a[...,3]>120;ys,xs=np.where(al);a=a[ys.min():ys.max()+1,xs.min():xs.max()+1];a[a[...,3]<=120]=0;a[a[...,3]>120,3]=255;s.k=4.85
        P=int(round(PAD*s.k));P+=P%2;s.k_=s.k;s.a=np.pad(a,((P,P-4 if s.k>3 else P),(P,P),(0,0)));s.H,s.W=s.a.shape[:2];s.H-=s.H%2;s.W-=s.W%2;s.a=s.a[:s.H,:s.W];s.P=P
        s.orig=s.a.copy();s.back=[];s.front=[]
        iy,ix=np.mgrid[0:s.H,0:s.W];s.X=(ix+.5-P)/s.k;s.Y=(iy+.5-P)/s.k
        # muestra en rejilla de capa
        l=s.a.reshape(s.H//2,2,s.W//2,2,4).transpose(0,2,1,3,4).reshape(s.H//2,s.W//2,4,4).astype(int);op=(l[...,3]>0).sum(2);m=np.median(l,2);d=np.abs(l-m[:,:,None]).sum(3)+(l[...,3]==0)*9999;j=d.argmin(2);s.low=np.take_along_axis(l,j[...,None,None].repeat(4,3),2)[:,:,0].astype(np.uint8);s.low[op<2]=0
    def ly(s,fino=0):
        q=Ly(s,fino);d=s.P/s.k-PAD;q.X-=d;q.Y-=d;return q   # corrige el redondeo del margen
    def pon(s,q,mask=None,fig=None):   # al frente
        t=q.sale() if isinstance(q,Ly) else q;m=t[...,3]>0;m=m if mask is None else m&mask;s.a[m]=t[m];return s
    def atras(s,q):t=q.sale();m=(t[...,3]>0)&(s.a[...,3]==0);s.a[m]=t[m];return s
    def up(s,m):r=m.repeat(2,0).repeat(2,1);return r[:s.H,:s.W]
    def borra(s,m):s.a[m]=0;return s
    def box(s,x0,y0,x1,y1):return (s.X>=x0)&(s.X<x1)&(s.Y>=y0)&(s.Y<y1)
def hsv(a):
    a=a[...,:3].astype(float)/255;mx=a.max(-1);mn=a.min(-1);d=mx-mn+1e-9;h=np.where(mx==a[...,0],((a[...,1]-a[...,2])/d)%6,np.where(mx==a[...,1],(a[...,2]-a[...,0])/d+2,(a[...,0]-a[...,1])/d+4))*60;return h,np.where(mx>0,d/(mx+1e-9),0),mx
def traje(f,reg,C,keep=None,thr=.13,barr=None,clean=None,nolin=0,pata=None,mano=None,corte=None,borde=0):
    """repinta la ropa: C=(luz,base,sombra,linea interna,contorno); barr=(mascara,luz,sombra); pata/mano=(mascara,base,sombra)"""
    q=f.ly();L=f.low[...,:3].mean(-1)/255;on=f.low[...,3]>0
    if corte is not None:
        z=corte(q);on&=~z;f.borra(f.up(z))
    S=reg(q)&on
    if keep is not None:S&=~keep(q)
    fue=S&dil4(~on);lin=S&(L<thr)|fue
    # el contorno contra lo que se conserva tambien queda oscuro
    fill=S&~lin;inn=lin&~fue
    if borde:ot=dil4(on&~S)&S;fue|=ot;lin|=ot;fill=S&~lin;inn=lin&~fue
    if clean is not None:c=clean(q)&inn;fill|=c;inn&=~c;lin=lin&~c
    q.m(fill,C[1]);
    # sombra: junto a linea por abajo o por la izquierda
    ob=(lin|~on);sh=np.zeros_like(fill);sh[:-1]|=ob[1:];sh[:,1:]|=ob[:,:-1];lu=np.zeros_like(fill);lu[1:]|=ob[:-1];lu[:,:-1]|=ob[:,1:]
    q.m(fill&lu&~sh,C[0]) if C[0]!=C[1] else 0;q.m(fill&sh,C[2]);q.m(inn,C[3])
    if barr is not None:m=barr[0](q)&(fill|inn);q.m(m,barr[1]);q.m(m&~ero4(m)&(sh|(q.Y>q.Y[m].max()-.9 if m.any() else m)),barr[2])
    for z in (mano,pata):
        if z is not None:m=z[0](q)&fill;q.m(m,z[1]);q.m(m&sh,z[2])
    q.m(fue,C[4]);f.pon(q);f.fill,f.inn,f.fue=fill,inn,fue;return q
def capucha(f,C,out,op,ych=20,trim=None,keep=None,hoyo=None,hueco=None):
    """out=(cx,cy,rx,ry), op=(cx,cy,rx,ry): capucha con abertura. C=(luz,base,sombra,linea,contorno). Lo que queda fuera de la abertura y arriba de ych se borra (menos keep)."""
    q=f.ly();O=q.me(*out)&(q.Y<ych);A=q.me(*op)
    if hoyo is not None:A=hoyo(q,A)
    A&=(q.Y<ych+3);H=O&~A;AU=f.up(A);OU=f.up(O)
    kp=np.zeros((f.H,f.W),bool) if keep is None else keep(f)
    f.borra((f.Y<ych)&~AU&~kp)
    x0,y0,rx,ry=out;q.m(H,C[1]);q.m(H&(q.X<x0-rx*.52+(q.Y-y0)*.1),C[2]);q.m(H&q.me(x0+rx*.2,y0-ry*.72,rx*.5,ry*.13),C[0])
    q.m(H&(q.Y>ych-1.2),C[2])
    con=q.on
    if trim:   # ribete claro alrededor de la abertura
        t=H&dil4(dil4(A))&~dil4(A);q.m(t,trim)
    r=H&dil4(A);q.m(r,C[3]);g=dil4(O)&~O&(q.Y<ych+.2);q.m(g&~A,C[4]);bj=H&(q.Y>=ych-1);q.m(bj,C[4])
    # atras del pelo suelto que se conserva
    hu=f.ly();hu.m(A&O,hueco or C[3]);tt=hu.sale();mm=(tt[...,3]>0)&(f.a[...,3]==0)&(f.Y<ych);f.a[mm]=tt[mm]
    t=q.sale();m=(t[...,3]>0)&~kp;f.a[m]=t[m];m2=(t[...,3]>0)&kp&(f.a[...,3]==0);f.a[m2]=t[m2];f.H_=H;f.A_=A;return q
def suelto(f,m):   # pedazos del dibujo original que asoman por detras
    q=m(f)&(f.orig[...,3]>0)&(f.a[...,3]==0);f.a[q]=f.orig[q]
def orilla(f,q=None):   # celdas de la orilla de la abertura
    q=q or f.ly();return f.H_&dil4(f.A_)
def enropa(f,q):f.pon(q,f.up(f.fill))
def engorro(f,q):f.pon(q,f.up(f.H_))
def muestra(f,z=None):
    z=z or (8 if f.k==2 else 3);a=f.a;return Image.fromarray(a).resize((f.W*z,f.H*z),0)
def antes(f,z=None):z=z or (8 if f.k==2 else 3);return Image.fromarray(f.orig).resize((f.W*z,f.H*z),0)
def hojita(L,out,z=None,cols=4,regla=1):
    R=[]
    for n,f in L:
        im=muestra(f,z);zz=im.width/f.W;bb=im.getbbox();bg=Image.new('RGB',im.size,(92,150,110));bg.paste(im,(0,0),im);d=ImageDraw.Draw(bg)
        if regla:
            for c in range(-5,45,5):
                x=(c*f.k+PAD*f.k)*zz;y=x;d.line((x,bb[1]-8,x,bb[1]-2),fill='white');d.text((x+1,bb[1]-18),str(c),fill='white');d.line((bb[0]-8,y,bb[0]-2,y),fill='white');d.text((bb[0]-22,y),str(c),fill='white')
        R.append((n,bg.crop((bb[0]-26,bb[1]-20,bb[2]+10,min(bg.height,bb[3]+10)))))
    w=max(r.width for _,r in R);h=max(r.height for _,r in R);nr=-(-len(R)//cols);o=Image.new('RGB',(w*cols,h*nr),(92,150,110));d=ImageDraw.Draw(o)
    for q,(n,r) in enumerate(R):o.paste(r,(q%cols*w,q//cols*h+h-r.height));d.text((q%cols*w+4,q//cols*h+2),n,fill='yellow')
    o.save(out);print(o.size)
