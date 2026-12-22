"""entradas (60 cuadros) y ultis (45 cuadros, el golpe cae en el 25) de los jefes"""
from jefes import *
import jefes2
from jefes2 import esp,BU
from functools import lru_cache
Nue=lambda:Image.new('RGBA',(W,H),(0,0,0,0))
def mov(a,dx,dy):
    b=Nue();b.paste(a,(round(dx),round(dy)));return b
def pose(n,t=0,m=0,o=0,atk=0,j=-20,dx=0,dy=0,sq=0,inc=0,rot=0,an=1,k=.5,roda=0,paso=0):
    G=E_[n];st=S(t=t,m=m,o=o,atk=atk,j=j,k=k);p=Nue()
    if G['pie'] and abs(rot)<25:patas(p,G['pie'],G['cp'],G['xs'],(0,0,roda) if G['pie']=='R' else (5*max(0,sin(paso)),5*max(0,-sin(paso)),0))
    c=Nue();cuerpo(c,G['f'],st,sq=sq,inc=inc,rot=rot,ancho=an);p.alpha_composite(c);return mov(p,dx,dy) if dx or dy else p
def solo(a,fn):   # fn(array)->array
    return Image.fromarray(fn(np.array(a)),'RGBA')
def silueta(a,c,borde=None):
    def g(q):
        m=q[...,3]>0;q[m]=(*c,255)
        if borde:
            e=m.copy();e[1:-1,1:-1]&=~(m[:-2,1:-1]&m[2:,1:-1]&m[1:-1,:-2]&m[1:-1,2:]);q[e]=(*borde,255)
        return q
    return solo(a,g)
def arriba(a,y):   # solo lo que esta arriba del piso
    q=np.array(a);q[round(y)+1:]=0;return Image.fromarray(q,'RGBA')
R1=lambda a,b,f:max(0,min(1,(f-a)/(b-a)))
rugir=lambda f,a=36,b=52:eo(R1(a,a+4,f))*(1-io(R1(b,b+6,f)))
def cae(f,a,b,h=300):   # caida con aplaste al llegar
    if f<a:return -999,0
    if f<b:return -h*(1-R1(a,b,f)**1.7),-4
    q=f-b;return -max(0,sin(pi*R1(2,8,q)))*14,9*(1-eo(q/7)) if q<8 else 0
def tierra(im,x,y,j,c=(232,222,206),s=2.6):polvo(im,x,y,j,11,c,s)
def grito(im,x,y,f,c=(255,255,255),n=14):   # rayas que salen al rugir
    l=L()
    for i in range(n):
        a=i*2*pi/n+(f//2)*.7;r0=74+((i*7+f*5)%5)*5;r1=r0+12+(i*5+f)%4*5;l.ln([(x+cos(a)*r0,y+sin(a)*r0*.9),(x+cos(a)*r1,y+sin(a)*r1*.9)],c,2)
    im.alpha_composite(l.i)
def trozos(im,f,x,y,c,n=16,v=5,g=.42,s=5,dur=16,sem=1,forma='p'):   # pedazos que vuelan
    if not 0<f<dur:return
    l=L()
    for i in range(n):
        q=random.Random(i*13+sem);a=q.uniform(pi*1.02,pi*1.98);u=v*q.uniform(.5,1.2);px=x+q.uniform(-24,24)+cos(a)*u*f;py=y+q.uniform(-30,10)+sin(a)*u*f+g*f*f;z=s*q.uniform(.5,1.2)*(1-f/dur*.6);t=f*.5+i
        if py>GY+4:py=GY+4
        k=c[i%len(c)]
        if forma=='p':l.p([(px+cos(t)*z,py+sin(t)*z),(px+cos(t+2.1)*z,py+sin(t+2.1)*z),(px+cos(t+4)*z*.8,py+sin(t+4)*z*.8)],k)
        elif forma=='o':moneda(l,px,py,z,t)
        else:l.e(px,py,z,z,k);l.px(px-z*.4,py-z*.4,(255,255,255))
    im.alpha_composite(orilla(l.i))
def moneda(l,x,y,r,t):
    w=max(1.2,abs(cos(t))*r);l.e(x+1,y,w,r,OR[2]);l.e(x,y,w,r,OR[1]);l.e(x,y,w*.72,r*.74,OR[2]);l.e(x,y,w*.6,r*.62,OR[1])
    if w>r*.5 and r>5:l.r(x-1,y-r*.4,x,y+r*.4,OR[3]);l.r(x-w*.3,y-r*.25,x+w*.25,y-r*.25,OR[3]);l.r(x-w*.3,y+r*.22,x+w*.25,y+r*.22,OR[3])
    l.r(x-w*.5,y-r*.55,x-w*.3,y-r*.2,OR[0])
def carga(im,f,x,y,cs,n=18,R=90):   # luz que se junta antes de la ulti
    l=L()
    for i in range(n):
        k=((f*.09+i/n)%1);a=i*2.4;r=R*(1-k);l.e(x+cos(a)*r,y+sin(a)*r*.8,1+2.4*k,1+2.4*k,cs[i%len(cs)])
    im.alpha_composite(l.i)
# ---------------------------------------------------------------- ENTRADAS
IN={}
def entra(n):
    def d(f):IN[n]=f;return f
    return d
def bloque(l,a,gr=0):   # bloque de hielo
    x0,y0,x1,y1=CX-58,14,CX+52,126;l.p([(x0,y0+10),(x0+12,y0),(x1-8,y0),(x1,y0+12),(x1,y1),(x0,y1)],(150,214,248));l.p([(x0,y0+10),(x0+12,y0),(x0+30,y0),(x0+8,y1),(x0,y1)],(206,242,255));l.p([(x1-16,y0),(x1-8,y0),(x1,y0+12),(x1,y1),(x1-14,y1)],(92,160,214));[l.ln([(CX-20+i*22,20+i*5),(CX-34+i*22,60+i*9)],(240,252,255),3) for i in range(3)]
@entra('b_congelador')
def _(f):
    im=Nue();n='b_congelador'
    if f<31:
        dy,sq=cae(f,2,13);b=L(oy=OFY);bloque(b,0);q=silueta(pose(n),(74,128,184));k=np.array(b.i);d=np.array(q);m=(d[...,3]>0)&((np.indices(d.shape[:2]).sum(0)%3)>0);k[m&(k[...,3]>0)]=(98,160,210,255);b=L(Image.fromarray(k,'RGBA'));oj=L();
        if f>19:[oj.e(CX+x,GY-66,6 if int(f/2)%2 else 5,4,RO[1]) for x in(-22,8)];b.i.alpha_composite(oj.i)
        if f>21:
            g=(f-21)/9;b=L(b.i)
            for i in range(7):
                a=i*.9+.3;x,y=CX-4,GY-58
                for s in range(int(5*g)+1):nx,ny=x+cos(a+(s%2)*.8)*12,y+sin(a+(s%2)*.8)*12;b.ln([(x,y),(nx,ny)],BL,2);x,y=nx,ny
        im.alpha_composite(mov(orilla(b.i),(f%2)*2-1 if f>24 else 0,max(-400,dy)));tierra(im,CX,GY,f-13,(214,240,255));return im
    m=rugir(f);im.alpha_composite(pose(n,f,m,2 if m>.2 else 0,dx=(f%2)*2-1 if m>.6 else 0,sq=-3*m));trozos(im,f-30,CX,GY-50,[(206,242,255),(150,214,248),(92,160,214)],26,7,.45,11,18)
    if m>.5:grito(im,CX,GY-56,f,(200,240,255))
    return im
@entra('b_boveda')
def _(f):
    im=Nue();n='b_boveda';dy,sq=cae(f,4,14)
    if f<14:l=L();[l.ln([(CX-30+i*12,GY-300),(CX-30+i*12,GY-150+max(-200,dy))],AC[2],2) for i in(0,5)];im.alpha_composite(l.i)
    m=rugir(f,38);gir=max(0,f-22)*6 if f<38 else 96+f;im.alpha_composite(pose(n,gir,m,2 if m>.2 else(1 if f<24 else 0),dx=(f%2)*2-1 if m>.6 or 24<f<34 else 0,dy=max(-400,dy),sq=sq));tierra(im,CX,GY,f-14,s=3.4)
    trozos(im,f-38,CX-6,GY-44,[OR[1]],22,8,.45,7,20,forma='o')
    if m>.5:grito(im,CX,GY-56,f,OR[0])
    return im
def frena(f,a=2,b=20,x=260):return x*(1-eo(R1(a,b,f)))-(0 if f<b else 9*sin(pi*R1(b,b+8,f)))
@entra('b_cobrador')
def _(f):
    im=Nue();n='b_cobrador';dx=frena(f,2,18);m=rugir(f,34);im.alpha_composite(pose(n,f,m if f>30 else 0,2 if m>.2 else(1 if 22<f<27 else 0),dx=dx+((f%2)*2-1 if m>.6 else 0),roda=dx*.16,inc=-9*(1-R1(12,26,f))+(0 if f<16 else 0),sq=-2*m))
    if 5<f<22:chis(im,f+9,CX-20+dx,GY-3,[OR[0],(255,150,60)],8,12);polvo(im,CX+40+dx,GY,(f*2)%9,6,s=1.6)
    trozos(im,f-34,CX-4,GY-84,[OR[1]],12,8,.45,7,20,3,'o');trozos(im,f-34,CX-4,GY-84,[(206,242,255),(96,176,226)],12,8,.45,8,20,9)
    if m>.5:grito(im,CX-4,GY-62,f)
    return im
@entra('b_ambulancia')
def _(f):
    im=Nue();n='b_ambulancia';dx=frena(f,8,22,300);m=rugir(f,38);l=L()
    if f<34:   # luces de la sirena antes de verse
        c=[(255,70,80),(80,150,255)][int(f/3)%2];x=CX-18+max(0,dx);a=f*.5
        for s in(0,pi):
            for z in range(0,150,3):
                w=z*.22;px,py=x+cos(a+s)*z,GY-92+sin(a+s)*z*.35
                for q in range(int(-w),int(w)+1,4):
                    if (z//3+q//4)%2==0:l.r(px,py+q,px+1,py+q+1,c)
        im.alpha_composite(l.i)
    rot=-20*sin(pi*R1(22,33,f)) if f<33 else 0;im.alpha_composite(pose(n,f*2,m,2 if m>.2 else 0,dx=dx+((f%2)*2-1 if m>.6 else 0),dy=-6*sin(pi*R1(22,33,f)),roda=dx*.16+f*.2,rot=rot,inc=-8*(1-R1(14,24,f)),sq=5*(1-eo((f-33)/6)) if f>=33 else 0));tierra(im,CX-20,GY,f-33)
    if 10<f<25:polvo(im,CX+50+dx,GY,(f*2)%9,7,s=1.8)
    if m>.5:grito(im,CX,GY-56,f,[(255,120,120),(140,190,255)][int(f/2)%2])
    return im
@entra('b_pizarron')
def _(f):   # se dibuja solo con gis y luego cobra vida
    im=Nue();n='b_pizarron';b=pose(n,f,0,0)
    if f<27:
        q=np.array(b);m=q[...,3]>0;dark=m&(q[...,:3].sum(-1)<70);g=np.zeros_like(q);yy,xx=np.indices(m.shape);r=((xx+yy*.35+7*np.sin(yy*.5))-(CX-90+GY*.0+ (GY-120)*.35));lim=R1(1,24,f)*250;v=dark&(r<lim);g[v&((xx*3+yy*5)%7>0)]=(250,250,255,255);im.alpha_composite(Image.fromarray(g,'RGBA'));fr=v&(r>lim-7)
        if fr.any():
            y=ys=np.argwhere(fr);cy,cx=y[int(f*7)%len(y)];l=L();l.p([(cx,cy),(cx+3,cy-2),(cx+15,cy-15),(cx+11,cy-18)],BL);l.p([(cx+3,cy-2),(cx+15,cy-15),(cx+14,cy-11)],(190,190,206));im.alpha_composite(orilla(l.i));polvo(im,cx,cy,f%6,5,(250,250,255),.7)
        return im
    m=rugir(f,36)
    if f<31:im.alpha_composite(silueta(b,(255,255,255)))
    else:im.alpha_composite(pose(n,f,m,2 if m>.2 else 0,dx=(f%2)*2-1 if m>.6 else 0,sq=-3*m))
    trozos(im,f-27,CX-5,GY-60,[(255,255,255),(255,200,210),(220,226,240)],22,6,.35,4,18,forma='e')
    if m>.5:grito(im,CX,GY-60,f)
    return im
@entra('b_director')
def _(f):
    im=Nue();n='b_director';dx=frena(f,2,24,300);m=rugir(f,38);im.alpha_composite(pose(n,f*2,m,2 if m>.2 else(1 if 27<f<31 else 0),dx=dx+((f%2)*2-1 if m>.6 or 28<f<36 else 0),dy=-7*abs(sin(f*.55))*(1-R1(18,25,f)),roda=dx*.14+f*.1,inc=-7*(1-R1(16,28,f)),sq=-2*m))
    if 28<=f<38:   # suena la campana
        l=L();r=(f-28)*4
        for k in(0,9):
            for i in range(40):a=i*pi/20;l.r(CX+24+cos(a)*(r+k),GY-100+sin(a)*(r+k)*.7,CX+25+cos(a)*(r+k),GY-99+sin(a)*(r+k)*.7,OR[0])
        im.alpha_composite(l.i)
    if f>38:trozos(im,f-38,CX-20,GY-104,[(110,226,130),(196,250,190)],16,6,.4,4,18,forma='e')
    if 6<f<26:polvo(im,CX+50+dx,GY,(f*2)%9,7,s=1.8)
    if m>.5:grito(im,CX,GY-60,f)
    return im
@entra('b_pesas')
def _(f):   # cae y hace tres repeticiones
    im=Nue();n='b_pesas';dy,sq=cae(f,2,12);m=rugir(f,42,54);q=0
    if 18<f<42:q=abs(sin((f-18)/24*3*pi))
    im.alpha_composite(pose(n,0,m if f>41 else .5*q,2 if q>.4 or m>.2 else 0,1 if q else 0,-9*q-.01,dx=(f%2)*2-1 if m>.6 else 0,dy=max(-400,dy),sq=sq+4*(1-q) if q else sq));tierra(im,CX,GY,f-12,s=3.6);trozos(im,f-12,CX,GY,[(150,150,170),(100,100,124)],18,6,.5,6,14)
    if m>.5:grito(im,CX,GY-62,f,(255,190,170))
    return im
@entra('b_centrifuga')
def _(f):   # sale girando de una montana de espuma
    im=Nue();n='b_centrifuga';m=rugir(f,40);u=R1(8,28,f);an=cos(u*u*0+f*.62) if f<30 else 1;an=(.16 if an>=0 else -.16) if abs(an)<.16 else an
    if f>5:im.alpha_composite(arriba(pose(n,f,m,2 if m>.2 else(1 if f<33 else 0),1 if f<40 or m>.4 else 0,-20,dy=118*(1-eo(u)),an=an,sq=-3*m,dx=(f%2)*2-1 if m>.6 else 0),GY))
    l=L();g=1-R1(26,46,f);a=eo(R1(0,8,f))
    for i in range(17):
        x=CX-68+i*8.6;h=(1-((i-8)/9)**2)*52*a*g;[esp(l,x+sin(f*.3+i)*2,GY-4-z,8*g*a+2*g) for z in range(0,int(h)+1,11)] if g>.05 else 0
    im.alpha_composite(orilla(l.i,(120,150,196)))
    trozos(im,f-28,CX,GY-60,BU,24,6,.18,7,24,forma='e')
    if m>.5:grito(im,CX,GY-60,f,(200,236,255))
    return im
@entra('b_ciclo')
def _(f):   # brinca y presume musculo
    im=Nue();n='b_ciclo';m=rugir(f,42,54);u=R1(2,14,f);dx=170*(1-u);dy=-120*sin(pi*u)**.8 if f<14 else 0;sq=10*(1-eo((f-14)/7)) if f>=14 else 0;q=abs(sin((f-20)/22*2*pi)) if 20<f<42 else 0
    im.alpha_composite(pose(n,0,m if f>41 else .35*q,2 if q>.3 or m>.2 else 0,1 if q else 0,-9*q-.01,dx=dx+((f%2)*2-1 if m>.6 else 0),dy=dy,sq=sq-3*q,rot=16*(1-u)));tierra(im,CX,GY,f-14,(214,236,255),3.4);trozos(im,f-14,CX,GY-6,BU,20,6,.4,6,18,forma='e')
    if m>.5:grito(im,CX,GY-54,f,(200,236,255))
    return im
@entra('b_tren')
def _(f):   # primero dos faros en lo oscuro, luego llega frenando
    im=Nue();n='b_tren';dx=frena(f,14,28,330);m=rugir(f,38);l=L()
    if f<20:
        r=3+f*.9;x=CX+52-f*.4
        for d in(-12-f*.5,12+f*.5):
            for k,c in((2.2,(120,100,40)),(1.5,(230,190,80)),(1,(255,250,214))):
                l.e(x+d,GY-34,r*k,r*k,c) if k<2 or f%2 else 0
        im.alpha_composite(l.i)
    if f>=14:im.alpha_composite(pose(n,f,m,2 if f<36 or m>.2 else 0,1 if f<34 else 0,-20,dx=dx+((f%2)*2-1 if m>.6 else 0),roda=dx*.14,inc=-10*(1-R1(22,34,f)),sq=-2*m))
    if 16<f<34:chis(im,14+f%9,CX-30+dx,GY-2,[(255,244,170),(255,170,60)],9,12);chis(im,14+(f+4)%9,CX+36+dx,GY-2,[(255,244,170),(255,170,60)],9,12)
    if m>.5:grito(im,CX,GY-62,f,(255,240,170))
    return im
@entra('b_torre')
def _(f):   # sale del piso
    im=Nue();n='b_torre';m=rugir(f,40);u=R1(3,32,f);im.alpha_composite(arriba(pose(n,f*(3 if f<38 else 2),m,2 if m>.2 else(1 if f<34 else 0),dy=132*(1-u),dx=(f%2)*2-1 if f<32 or m>.6 else 0,sq=-3*m),GY))
    if 1<f<34:tierra(im,CX,GY+1,f%8,s=2.2);trozos(im,(f%12)+1,CX,GY,[(170,170,186),(120,120,140)],9,4,.5,5,13,f//12)
    if m>.5:grito(im,CX,GY-66,f,(170,250,196))
    return im
@entra('b_expreso')
def _(f):   # baja volando
    im=Nue();n='b_expreso';u=eo(R1(2,28,f));m=rugir(f,38);im.alpha_composite(pose(n,f,m,2 if m>.2 or f<28 else 0,1 if f<34 else 0,-20,dx=230*(1-u)+((f%2)*2-1 if m>.6 else 0),dy=-4-190*(1-u)-2*sin(f*.3),rot=22*(1-u),sq=-2*m))
    l=L()
    if f<32:[l.ln([(CX-130+(i*53+f*0)%240+f*3%40,GY-190+(i*37)%180),(CX-95+(i*53)%240+f*3%40+20,GY-200+(i*37)%180)],(236,246,255),2) for i in range(9) if (i+f)%3]
    im.alpha_composite(l.i);tierra(im,CX,GY,f-24,(236,244,255),3.4)
    if m>.5:grito(im,CX,GY-60,f,(200,236,255))
    return im
@entra('b_horno')
def _(f):   # se arma ladrillo por ladrillo y se prende
    im=Nue();n='b_horno';m=rugir(f,40)
    if f<34:
        a=np.array(pose(n,0,0,1));o=np.zeros_like(a);B=10;y1=GY+1
        for r in range(14):
            for c in range(14):
                x,y=CX-70+c*B,y1-(r+1)*B;t=1+r*2.0+((c*5+r*3)%7)*.45;k=(f-t)/5
                if k<=0:continue
                d=round(-130*(1-min(1,k))**1.5) if k<1 else 0;q=a[y:y+B,x:x+B];z=y+d
                if z<0:continue
                s=o[z:z+B,x:x+B];v=q[...,3]>0;s[v]=q[v]
        im.alpha_composite(orilla(Image.fromarray(o,'RGBA')));l=L();l.r(CX-36,GY-32,CX+24,GY-14,(0,0,0));return im
    im.alpha_composite(pose(n,f,max(m,.3 if f<40 else 0),2 if m>.2 else 0,dx=(f%2)*2-1 if m>.6 else 0,sq=-3*m if m else 5*(1-R1(34,39,f))))
    if m>.2:
        for i in range(10):
            k=(f*1.3+i*2)%14;l=L();r=8*(1-k/16);l.e(CX-34-k*4-(i%3)*3,GY-26-k*2.2+(i%4)*5,r,r*.85,(236,76,30));l.e(CX-35-k*4-(i%3)*3,GY-26-k*2.2+(i%4)*5,r*.6,r*.5,(255,190,60));im.alpha_composite(orilla(l.i))
    if m>.5:grito(im,CX,GY-62,f,(255,190,90))
    return im
@entra('b_jefe')
def _(f):   # sombra que se junta, se abren los ojos y aparece
    im=Nue();n='b_jefe';m=rugir(f,42,55);b=pose(n,f,0,0);V=[(62,36,104),(32,18,60),(120,80,180)];l=L()
    if f<40:
        u=R1(0,24,f);g=1-R1(30,40,f)
        for i in range(34):
            q=random.Random(i);a=i*.7+f*.16;r=(120*(1-u)+22+q.uniform(0,34))*(.4+.6*g);y=GY-10-q.uniform(0,112)*u;l.e(CX+cos(a)*r,y+sin(a)*r*.2,q.uniform(4,13)*(.5+.5*u)*g,q.uniform(4,11)*(.5+.5*u)*g,V[i%3])
        im.alpha_composite(orilla(l.i,(20,10,36)))
    if 12<f<36:
        q=np.array(silueta(b,(24,12,46),(120,80,180)));yy,xx=np.indices(q.shape[:2]);lim=R1(12,24,f);q[((xx*7+yy*13)%16)/16>lim]=0;im.alpha_composite(Image.fromarray(q,'RGBA'))
        if f>25:e=L(oy=OFY);ojosG(e,CX-18,CX+3,33,1 if f<27 else 2,12,8,0);im.alpha_composite(e.i)
    if f>=36:im.alpha_composite(silueta(b,(214,180,255)) if f<38 else pose(n,f,m,2 if m>.2 else 0,1 if 40<f<48 else 0,-4 if f%6<3 else 3,dx=(f%2)*2-1 if m>.6 else 0));trozos(im,f-36,CX,GY-50,V+[(200,160,255)],26,7,.3,7,20,forma='e')
    if m>.5:grito(im,CX,GY-66,f,(200,150,255))
    return im
# ---------------------------------------------------------------- ULTIS
OB=[(CX-188,GY-50),(CX-161,GY+20),(CX-186,GY+82)];EX=[(CX-140,GY-46),(CX-214,GY-10),(CX-126,GY+34),(CX-226,GY+44),(CX-150,GY+74),(CX-232,GY-40),(CX-112,GY-8)]
def lluvia(im,f,dib,ini=14,cae_=7,cs=((255,255,255),),pol=(232,222,206),n=10,dur=9):
    for i,(tx,ty) in sorted(enumerate((OB+EX)[:n]),key=lambda q:q[1][1]):
        k=f-ini-(i*1.1 if i<3 else 1+i*1.0)
        if k<=0:continue
        l=L()
        if k<cae_:dib(l,tx+(cae_-k)*5,ty-190*(1-(k/cae_)**1.3),i,k,1);im.alpha_composite(orilla(l.i))
        elif k<cae_+dur:
            j=k-cae_
            if j<dur*.6:dib(l,tx,ty,i,k,1);im.alpha_composite(orilla(l.i))
            polvo(im,tx,ty,j,7,pol,1.5);golpe(im,tx-6,ty-10,int(j),2.2,cs[i%len(cs)])
            l=L()
            for z in range(7):a=pi+z*pi/6;r=j*4.5;l.e(tx+cos(a)*r,ty-6+sin(a)*r*.8+j*j*.35,max(.5,3-j*.32),max(.5,3-j*.32),cs[z%len(cs)])
            im.alpha_composite(orilla(l.i))
def carambano(l,x,y,i,k,s=1):
    s=1+(i%3)*.18;l.p([(x-9*s,y-46*s),(x+9*s,y-46*s),(x+1,y+2)],(170,226,250));l.p([(x-9*s,y-46*s),(x-2*s,y-46*s),(x+1,y+2)],(240,252,255));l.p([(x+4*s,y-46*s),(x+9*s,y-46*s),(x+1,y+2)],(96,176,226));l.p([(x-9*s,y-46*s),(x-5*s,y-53*s),(x+4*s,y-54*s),(x+9*s,y-46*s)],(224,246,255))
def monedota(l,x,y,i,k,s=1):moneda(l,x,y-13,13,k*.9+i if k<7 else .35)
def hojaF(l,x,y,i,k,s=1):
    a=sin(k*.9+i)*5 if k<7 else 3;l.p([(x-12+a,y-32),(x+11+a,y-34),(x+12-a,y),(x-11-a,y+2)],BL);[l.ln([(x-8,y-9-z*4),(x+7,y-10-z*4)],(180,190,214)) for z in range(2)];c=(226,40,48);l.r(x-5,y-29,x-3,y-15,c);l.r(x-5,y-29,x+6,y-27,c);l.r(x-5,y-23,x+3,y-21,c)
def reglota(l,x,y,i,k,s=1):l.p([(x-5,y-58),(x+6,y-58),(x+6,y),(x-5,y)],(255,210,90));l.r(x-5,y-58,x-4,y,(255,240,170));[l.r(x+2,y-54+z*6,x+6,y-54+z*6,(110,70,40)) for z in range(9)]
def jeringota(l,x,y,i,k,s=1):l.ln([(x,y+1),(x,y-14)],AC[1],2);l.r(x-6,y-44,x+6,y-14,(214,240,248));l.r(x-5,y-36,x+5,y-15,(110,226,130));l.r(x-5,y-36,x-3,y-15,(196,250,190));l.r(x-9,y-46,x+9,y-44,AC[1]);l.r(x-2,y-56,x+2,y-46,AC[2]);l.r(x-7,y-58,x+7,y-56,(224,48,56))
def discote(l,x,y,i,k,s=1):c=[[(255,140,120),(222,50,54),(154,28,46)],[(255,236,150),(246,194,66),(196,134,34)],[(150,190,255),(56,110,220),(30,66,150)]][i%3];l.e(x+2,y-15,16,16,c[2]);l.e(x,y-15,16,16,c[1]);l.e(x,y-15,11,11,c[2]);l.e(x,y-15,9.5,9.5,c[1]);l.e(x-5,y-22,4,3,c[0]);l.e(x,y-15,3.4,3.4,NG)
def picos(im,f,ini,C,alto=44,paso=.75,n=15):   # hilera que brota del piso hacia los heroes
    for y0,d in((GY-50,.0),(GY+18,1.2),(GY+80,2.2)):
        for i in range(n):
            x=CX-58-i*12.5;k=f-ini-d-i*paso
            if not 0<k<11:continue
            y=GY+(y0-GY)*min(1,(i+1)/7);h=(alto*(.7+.5*((i*7)%5)/4))*(eo(k/3) if k<7 else 1-io((k-7)/4));w=8+(i%3)*2;l=L();t=-4+(i%3)*3
            l.p([(x-w,y),(x+w,y),(x+t,y-h)],C[1]);l.p([(x-w,y),(x-w*.2,y),(x+t,y-h)],C[0]);l.p([(x+w*.35,y),(x+w,y),(x+t,y-h)],C[2]);im.alpha_composite(orilla(l.i,C[3]))
            if k<4:polvo(im,x,y,int(k*2),4,C[0],1)
def olas(im,f,ini,C):
    for y0,d in((GY-46,0),(GY+22,1.5),(GY+84,3)):
        k=f-ini-d
        if not 0<k<19:continue
        x=CX-44-k*14.5;y=GY+(y0-GY)*min(1,k/6);h=62*min(1,k/5)*(1-io((k-13)/6));l=L()
        l.p([(x+90,y),(x+60,y-h*.35),(x+26,y-h*.86),(x+4,y-h),(x-16,y-h*.92),(x-24,y-h*.62),(x-14,y-h*.7),(x-4,y-h*.5),(x-6,y-h*.2),(x-14,y)],C[1]);l.p([(x+90,y),(x+60,y-h*.35),(x+26,y-h*.86),(x+18,y-h*.6),(x+30,y-h*.2),(x+34,y)],C[2]);l.ln([(x+30,y-h*.84),(x+4,y-h),(x-16,y-h*.92),(x-24,y-h*.62)],C[0],4)
        for z in range(9):esp(l,x-18+z*12+sin(f+z)*2,y-2-(z%2)*2,5);
        for z in range(4):esp(l,x-24+z*7,y-h*(.66+z*.1)+sin(f*.9+z)*2,4)
        im.alpha_composite(orilla(l.i,(24,52,110)))
def anillos(im,f,ini,cs,x=CX-20,y=GY-60,n=5):
    l=L()
    for i in range(n):
        k=f-ini-i*2.6
        if not 0<k<17:continue
        r=16+k*15;c=cs[i%len(cs)];g=5 if k<12 else 3
        for q in range(int(r*3.2)):
            a=q*2*pi/int(r*3.2);px,py=x+cos(a)*r,y+sin(a)*r*.72
            if cos(a)<.45 and (k<11 or (q//3)%2):l.r(px,py,px+g,py+g-1,c[1]);l.r(px,py,px+g-3,py,c[0])
    im.alpha_composite(orilla(l.i,(30,16,40)))
def aviones(im,f,ini):
    for i,(tx,ty) in enumerate(OB):
        k=f-ini-i*2.2
        if not -4<k<16:continue
        x=CX+110-(k+4)*26;y=ty-26-max(0,(x-tx))*.32;l=L()
        for z in range(9):l.e(x+34+z*11,y+z*3.4+sin(z+f)*1.5,max(.5,6-z*.6),max(.5,5-z*.5),[(255,250,220),(255,190,70),(236,96,40),(210,210,224)][min(3,z//2)])
        l.p([(x+20,y-4),(x+34,y-22),(x+42,y-22),(x+38,y+2)],(226,56,56));l.e(x+12,y,24,9,(232,240,248));l.e(x+9,y-3,18,4,(255,255,255));l.p([(x-10,y-3),(x-4,y-8),(x+6,y-7),(x+4,y-2)],(30,48,88));l.r(x-6,y-6,x-3,y-4,RO[1]);l.r(x,y-6,x+3,y-4,RO[1]);l.p([(x+10,y+2),(x+22,y+2),(x+40,y+18),(x+30,y+19)],(200,212,230));l.r(x-9,y+3,x+4,y+5,NG);[l.p([(x-9+q*4,y+3),(x-6+q*4,y+3),(x-7.5+q*4,y+6)],BL) for q in range(3)];im.alpha_composite(orilla(l.i))
        j=int(k-7)
        if 0<=j<9:golpe(im,tx,ty-14,j,3,(255,190,70));polvo(im,tx,ty,j,9,s=2.2)
def llamas(im,f,ini):
    P=[]
    for i in range(54):
        k=f-ini-i*.42
        if not 0<k<16:continue
        q=random.Random(i*5+1);tx,ty=OB[i%3];u=k/13;x=CX-34+(tx-20-CX+34)*u;y=GY-26+(ty-26-GY+26)*u**1.2+q.uniform(-9,9)*u;P.append((y,x,(4+15*min(1,u*1.2))*(1 if k<11 else 1-(k-11)/6)*q.uniform(.8,1.2)))
    for e,c in((1,(196,44,30)),(.8,(240,100,30)),(.55,(255,184,56)),(.28,(255,250,214))):
        l=L();[l.p([(x-r*e*.8,y-r*e*.1),(x+r*(.5+.5*((int(x)*7)%3)/2),y-r*e*(1.5+.5*((int(y)*5)%3)/2)),(x+r*e*.85,y)],c) for y,x,r in P if r>5];[l.e(x-r*(1-e)*.4,y-r*(1-e)*.2,max(.6,r*e),max(.6,r*e*.85),c) for y,x,r in P];im.alpha_composite(orilla(l.i,(96,18,30)) if e==1 else l.i)
def sello(im,f,ini):   # sello rojo gigante
    k=f-ini
    if not 0<=k<22:return
    z=2.6-1.6*eo(k/4) if k<4 else 1;l=L();x,y=CX-146,GY+14;c=(230,36,52);w,h=62*z,20*z
    if k<17 or k%2:
        for t in range(3):l.ln([(x-w,y-h+t+9),(x+w,y-h+t-9),(x+w,y+h+t-9),(x-w,y+h+t+9),(x-w,y-h+t+9)],c,2)
        G=dict(D=("##.","#.#","#.#","#.#","##."),E=("###","#..","##.","#..","###"),S=("###","#..","###","..#","###"),P=("###","#.#","###","#..","#.."),I=("#","#","#","#","#"),O=("###","#.#","#.#","#.#","###"));px=x-54*z;s=3.4*z
        for ch in"DESPEDIDOS":
            g=G[ch]
            for r,row in enumerate(g):
                for q,v in enumerate(row):
                    if v=='#':u=px+q*s;yy=y-8.5*z+r*s-(u-x)*.145;l.r(u,yy,u+s-.2,yy+s-.2,c)
            px+=(len(g[0])+.0)*s+1.2*z
        im.alpha_composite(orilla(l.i,(80,8,24)))
    golpe(im,x-40,y,k-3,3,(255,120,120));golpe(im,x+44,y-8,k-4,3,(255,120,120))
HI4=[(240,252,255),(170,226,250),(96,176,226),(40,90,150)];RK=[(196,190,186),(142,136,140),(96,90,102),(40,36,50)];SB=[(150,96,220),(74,40,130),(38,20,76),(14,6,30)];AG=[(206,242,255),(64,156,232),(34,104,196)]
UL={'b_congelador':(HI4,lambda im,f:(picos(im,f,15,HI4),lluvia(im,f,carambano,17,6,HI4[:2],(214,244,255),7))),
'b_boveda':([OR[0],OR[1]],lambda im,f:lluvia(im,f,monedota,14,7,OR[:2],n=10)),
'b_cobrador':([OR[1],HI4[1]],lambda im,f:lluvia(im,f,lambda l,x,y,i,k,s:(carambano if i%2 else monedota)(l,x,y,i,k,s),14,7,(OR[1],HI4[0],HI4[1]),n=10)),
'b_ambulancia':([(255,90,90),(120,190,255)],lambda im,f:anillos(im,f,12,[((255,190,180),(236,50,56)),((200,230,255),(60,130,240))])),
'b_pizarron':([(255,255,255),(255,210,90)],lambda im,f:lluvia(im,f,lambda l,x,y,i,k,s:(reglota if i<3 else hojaF)(l,x,y,i,k,s),14,7,((255,255,255),(226,40,48),(255,210,90)),(250,250,250),10)),
'b_director':([(110,226,130),(255,210,90)],lambda im,f:(anillos(im,f,13,[((255,240,170),OR[1])],CX+24,GY-100,3),lluvia(im,f,lambda l,x,y,i,k,s:(jeringota if i<3 or i%2 else hojaF)(l,x,y,i,k,s),15,7,((110,226,130),(196,250,190),(255,255,255)),n=10))),
'b_pesas':([(255,120,100),OR[1]],lambda im,f:(picos(im,f,15,RK,34),lluvia(im,f,discote,16,7,((222,50,54),OR[1],(56,110,220)),n=8))),
'b_centrifuga':(BU,lambda im,f:olas(im,f,13,AG)),
'b_ciclo':([(255,120,100),BU[0]],lambda im,f:(olas(im,f,12,AG),lluvia(im,f,discote,16,7,((222,50,54),BU[0],OR[1]),(214,240,255),6))),
'b_tren':([(255,240,150),(130,220,255)],None),'b_expreso':([(255,240,150),(170,230,255)],None),
'b_torre':([(120,240,160),(255,120,100)],lambda im,f:aviones(im,f,16)),
'b_horno':([(255,170,50),(236,76,30)],lambda im,f:llamas(im,f,13)),
'b_jefe':(SB[:2],lambda im,f:(picos(im,f,13,SB,52),sello(im,f,20)))}
def cuadro_u(n,f):
    cs,fx=UL[n];im=Nue();G=E_[n];z=G['z'];vu=4 if G['vuela'] else 0
    if fx is None:   # el tren y el avion cruzan todo el campo y vuelven por la derecha
        if f<14:dx=16*io(f/12)+(f%2);inc=-7*io(f/12);m=.3
        elif f<28:u=(f-14)/12;dx=16-400*u**1.5;inc=11;m=1
        else:u=eo((f-28)/12);dx=230*(1-u);inc=6*(1-u);m=.6*(1-u)
        v=n=='b_expreso';dy=-vu-(10*sin(pi*R1(14,27,f)) if v else 0);y0=0
        for i,(yy) in enumerate((-42,8,58)):   # estelas en las tres filas
            if 15<=f<33:
                l=L();x=CX+16-400*max(0,(f-15-i*.8)/12)**1.5
                for q in range(9):
                    xx=x+30+q*17;c=[(255,255,255),(255,240,150),cs[1]][q%3]
                    if xx<CX+100 and (q+f)%4:l.r(max(0,xx),GY+yy-6+(q*7)%17,xx+22,GY+yy-4+(q*7)%17,c)
                im.alpha_composite(orilla(l.i,(40,50,90)))
        if f<14:carga(im,f,CX-10,GY-50,cs)
        im.alpha_composite(pose(n,f,m,2 if f<36 else 0,1 if f<36 else 0,-20,dx=dx,dy=dy,inc=inc,roda=dx*.15+f*.2))
        for i,(x,y) in enumerate(OB):golpe(im,x,y-16,f-23-i,3.2,(255,240,150));polvo(im,x,y,f-24-i,8,s=2)
        if 14<=f<27:polvo(im,CX+40+dx,GY,f%8,8,s=2.2)
        return im
    if f<13:m=0;sq=6*io(f/11);inc=-4*io(f/11);dx=(f%2) if f>5 else 0;carga(im,f,CX-6,GY-56,cs)
    elif f<33:m=1;sq=-4*eo((f-13)/3)+(f%2);inc=4;dx=(f%2)*2-1
    else:u=io((f-33)/10);m=1-u;sq=0;inc=4*(1-u);dx=0
    dy=0;j=-20
    if n in('b_pesas','b_ciclo','b_pizarron','b_boveda') and 9<=f<17:dy=-46*sin(pi*(f-9)/7) if f<16 else 0
    if n in('b_pesas','b_ciclo'):j=-9*io(f/9) if f<13 else -9*(1-R1(13,16,f))-.01
    if n=='b_jefe':j=-20 if f<11 else (-4 if f<15 else 3)
    im.alpha_composite(pose(n,f,m,2 if 3<f<36 else 0,1 if f<36 else 0,j,dx=dx,dy=dy,sq=sq,inc=inc))
    if n in('b_pesas','b_ciclo','b_pizarron','b_boveda'):tierra(im,CX,GY,f-16,s=3.4)
    fx(im,f);return im
def tira(n,m):
    if m=='in':return [IN[n](f) for f in range(60)]
    if m=='ult':return [cuadro_u(n,f) for f in range(45)]
    return [cuadro(n,'i' if m=='idle' else 'a',f) for f in range(36)]
if __name__=='__main__':
    import sys
    from concurrent.futures import ProcessPoolExecutor
    m=sys.argv[1];N=sys.argv[3].split(',') if len(sys.argv)>3 else list(E_);F=[int(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 else ([5,12,17,24,30,34,40,48] if m=='in' else [8,15,18,21,24,27,31,36] if m=='ult' else [6,12,15,16,18,21,25,30]);fn=(lambda n,f:IN[n](f)) if m=='in' else cuadro_u if m=='ult' else (lambda n,f:cuadro(n,'a',f))
    v=Image.new('RGB',(400*len(F),300*len(N)),(150,150,176))
    for r,n in enumerate(N):
        for c,f in enumerate(F):q=fn(n,f).crop((0,84,400,384));v.paste(q,(c*400,r*300),q)
    v.save(sys.argv[2]);print(N)
