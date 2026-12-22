"""cosas que se repiten en los fondos de ficha. Todas: fn(l,x,y,...) con x al centro, y en la base"""
from fk import *
from fk import _U
import random as _r
# ---------- cielo
def nube(f,x,y,s=1,c='#fff',o=None,som=.9):
    l=C()
    for dx,dy,rx,ry in((-10,2,7,4),(-2,-2,8,6),(7,0,8,5),(14,3,5,3)):l.e(x+dx*s,y+dy*s,rx*s,ry*s,c)
    a=np.zeros((H,W),bool);a[max(0,round(y+6*s)):]=1;l.borra(a);yb=round(y+6*s)-1;l2=np.array(l.i);m=l2[...,3]>0
    if som and 0<=yb<H:
        z=np.zeros_like(m);z[max(0,yb-max(1,round(1.4*s))+1):yb+1]=1;z&=m;l2[z]=(*dk(c,som),255);l.i=Image.fromarray(l2,'RGBA');l.d=ImageDraw.Draw(l.i)
    f.pon(l,o)
def luna(f,x,y,r,c='#fff3cf',crat=1,halo=1):
    if halo:f.halo(x,y,r*2,r*2,c,.35)
    l=C();l.e(x,y,r,r,dk(c,.86));l.e(x-r*.1,y-r*.1,r*.9,r*.9,c)
    if crat:
        for a,b,q in((-.4,-.3,.2),(.3,.1,.26),(-.15,.5,.16),(.35,-.5,.12),(-.6,.2,.1)):l.e(x+a*r,y+b*r,q*r,q*r,dk(c,.88));l.e(x+a*r+.6,y+b*r+.6,q*r*.7,q*r*.7,dk(c,.93))
    f.pon(l,None)
def menguante(f,x,y,r,c='#ffe9a8',d=.5):
    f.halo(x,y,r*2.1,r*2.1,c,.35);l=C();l.e(x,y,r,r,c);yy,xx=np.mgrid[0:H,0:W];l.borra(((xx-x-r*d)**2+(yy-y+r*.18)**2)<(r*.86)**2);f.pon(l,None)
def sol(f,x,y,r,c='#ffe27a',halo=.5):
    if halo:f.halo(x,y,r*2.3,r*2.3,c,halo)
    l=C();l.e(x,y,r,r,c);l.e(x,y,r*.78,r*.78,lt(c,.45));f.pon(l,None)
def colina(f,y,am,c,per=40,fase=0,y1=None,borde=1,o=None):
    y1=f.hy+3 if y1 is None else y1;l=C();P=[(x,y-am*(.5+.5*sin(x/per*2*pi/2+fase))-am*.25*sin(x/per*5+fase*3)) for x in range(0,W+1,2)];l.p(P+[(W,y1),(0,y1)],c)
    if borde:l.ln(P,lt(c,.25))
    f.pon(l,o)
def montes(f,y,P,c,nieve=None,o=None):   # P=[(x,alto,ancho)]
    l=C()
    for x,h,w in P:
        l.p([(x-w,y),(x-w*.45,y-h*.52),(x-w*.2,y-h*.72),(x,y-h),(x+w*.25,y-h*.66),(x+w*.5,y-h*.45),(x+w,y)],c);l.p([(x,y-h),(x+w*.25,y-h*.66),(x+w*.5,y-h*.45),(x+w,y),(x+w*.2,y),(x-w*.05,y-h*.4),(x+w*.08,y-h*.66)],dk(c,.82))
        if nieve:l.p([(x,y-h),(x-w*.2,y-h*.72),(x-w*.1,y-h*.64),(x-w*.03,y-h*.72),(x+w*.06,y-h*.6),(x+w*.13,y-h*.7),(x+w*.25,y-h*.66)],nieve)
    f.pon(l,o)
# ---------- plantas
def copa(l,x,y,r,c,s=.8):   # follaje redondo con luz
    for dx,dy,q in((-.55,.12,.62),(.55,.15,.6),(0,-.3,.72),(0,.3,.62)):l.e(x+dx*r,y+dy*r*s,q*r,q*r*s,dk(c,.84))
    for dx,dy,q in((-.58,0,.5),(.45,.0,.5),(-.05,-.38,.62)):l.e(x+dx*r,y+dy*r*s,q*r,q*r*s,c)
    R=_r.Random(int(x*7+y*13));L=lt(c,.32)
    for _ in range(int(r*1.1)):a=R.uniform(2,4.6);d=R.uniform(.3,.85)*r;l.r(x+cos(a)*d-1,y+sin(a)*d*s,x+cos(a)*d,y+sin(a)*d*s,L)
def arbol(l,x,y,h,c='#5fae58',t='#7a5238',r=None):
    r=r or h*.42;w=max(1.5,h*.06);l.p([(x-w,y),(x-w*.7,y-h*.6),(x+w*.7,y-h*.6),(x+w,y)],t);l.r(x+w*.3,y-h*.5,x+w*.7,y,dk(t,.76));l.ln([(x,y-h*.42),(x-r*.4,y-h*.6)],t);l.ln([(x,y-h*.38),(x+r*.4,y-h*.6)],t);copa(l,x,y-h+r*.75,r,c)
def pino(l,x,y,h,c='#2f7a55',nieve=0):
    l.r(x-1,y-h*.16,x+1,y,'#6b4a34')
    for i in range(4):
        a=y-h*.12-i*h*.2;w=h*(.3-.058*i);l.p([(x-w,a),(x+w,a),(x,a-h*.34)],c);l.p([(x+w*.2,a),(x+w,a),(x,a-h*.34)],dk(c,.78))
        if nieve:l.p([(x-w*.5,a-h*.16),(x+w*.3,a-h*.16),(x,a-h*.34)],'#eef5fc');l.ln([(x-w,a),(x-w*.4,a)],'#eef5fc')
        else:l.ln([(x-w+1,a-1),(x-w*.4,a-h*.16)],lt(c,.25))
def palmera(l,x,y,h,dx=8,s=1,c='#4aa054'):
    for i in range(int(h)):u=i/h;xx=x+dx*u*u;l.r(xx-1.6+u*.6,y-i,xx+1.4-u*.4,y-i,'#b07c4c' if (i//3)%2 else '#96643c')
    tx,ty=x+dx,y-h;sw=on(1)*1.8
    for a,q in((200,1),(160,.95),(230,.9),(130,.8),(340,1),(20,.95),(310,.9),(50,.7)):
        L=17*s*q;P=[];Q=[];ca,sa=cos(math.radians(a)),sin(math.radians(a))
        for k in range(8):u=k/7;px=tx+ca*L*u+sw*u;py=ty+sw*u*ca*.8+sa*L*.55*u*(1-u)*1.6+L*.72*u*u-3*u*(1-u)*4;w=2.8*s*(1-abs(u-.35));P.append((px,py-w));Q.append((px,py+w*.6))
        cc=c if a<180 else dk(c,.82);l.p(P+Q[::-1],cc);l.ln([((a1+c1)/2,(b1+d1)/2) for (a1,b1),(c1,d1) in zip(P,Q)],lt(cc,.3))
    for d in(-2,2):l.e(tx+d,ty+2,1.8*s,1.8*s,'#825432')
def arbusto(l,x,y,r,c='#4f9a4e'):l.e(x-r*.55,y-r*.35,r*.55,r*.45,dk(c,.86));l.e(x+r*.55,y-r*.35,r*.55,r*.45,dk(c,.86));l.e(x,y-r*.55,r*.62,r*.55,c);l.r(x-r,y-r*.35,x+r,y,dk(c,.86));l.e(x-r*.2,y-r*.75,r*.3,r*.2,lt(c,.3))
def flor(l,x,y,c,r=2,tallo=6,hoja='#4f9a4e',cen='#ffe27a'):
    if tallo:x0=x;x=x+round(on(1,x*.1)*min(1.4,tallo/6));l.ln([(x0,y),(x,y-tallo)],hoja);l.px(x+1,y-tallo*.4,hoja);l.px(x-1,y-tallo*.6,hoja)
    b=y-tallo
    if r<1.6:[l.px(x+u,b+v,c) for u,v in((-1,0),(1,0),(0,-1),(0,1))];l.px(x,b,cen)
    else:
        for i in range(5):a=i*2*pi/5-1.57;l.e(x+cos(a)*r*.8,b+sin(a)*r*.8,r*.62,r*.62,c)
        l.e(x,b,r*.42,r*.42,cen)
def girasol(l,x,y,h,r=6,c='#ffc93a'):
    x0=x;x=x+round(on(1,x*.09)*(1 if h<20 else 1.5));l.p([(x0-.6,y),(x0+.6,y),(x+.6,y-h),(x-.6,y-h)],'#4f8f3e');l.p([(x,y-h*.35),(x+r,y-h*.5),(x+r*.7,y-h*.28)],'#63a94c');l.p([(x,y-h*.2),(x-r,y-h*.38),(x-r*.7,y-h*.13)],'#558f40');b=y-h
    for i in range(12):a=i*pi/6;l.p([(x+cos(a-.28)*r*.5,b+sin(a-.28)*r*.5),(x+cos(a)*r,b+sin(a)*r),(x+cos(a+.28)*r*.5,b+sin(a+.28)*r*.5)],c if i%2 else dk(c,.88))
    l.e(x,b,r*.55,r*.55,'#7a4a24');l.e(x-r*.12,b-r*.12,r*.3,r*.3,'#96602f')
def hongo(l,x,y,s,c='#e5484d',p='#fff4e0',tallo='#f2e2c4'):
    l.p([(x-2.2*s,y),(x-1.6*s,y-5*s),(x+1.6*s,y-5*s),(x+2.2*s,y)],tallo);l.r(x+.6*s,y-5*s,x+1.7*s,y,dk(tallo,.84));l.e(x,y-5*s,6*s,5.4*s,c,(0,round(y-4.6*s)));l.e(x+1.4*s,y-5*s,4.4*s,4.6*s,dk(c,.86),(0,round(y-4.6*s)));l.e(x-.6*s,y-5.6*s,4.8*s,4.2*s,c,(0,round(y-4.6*s)))
    for u,v,q in((-3,-7,1.1),(1,-8.6,1.2),(3.6,-6.2,.8),(-.8,-5.9,.7)):l.e(x+u*s,y+v*s,q*s,q*.8*s,p)
def nenufar(l,x,y,r,c='#58a860',fl=None):
    l.e(x,y,r,r*.45,c);l.p([(x,y),(x+r,y-r*.5),(x+r*1.1,y+r*.05)],dk(c,.7))
    if fl:flor(l,x-r*.2,y-1,fl,r*.42,0)
def enredadera(l,x,y0,y1,c='#4f9a4e',fl=None,s=0):   # cuelga de arriba
    P=[(x+sin(q*.35+s)*1.6+on(1,x*.3)*q/max(14,y1-y0)*2,y0+q) for q in range(int(y1-y0))]
    if len(P)>1:l.ln(P,dk(c,.7))
    for q in range(2,len(P),4):d=1 if (q//4)%2 else -1;l.p([P[q],(P[q][0]+d*3.4,P[q][1]-1),(P[q][0]+d*3,P[q][1]+2)],c if d>0 else lt(c,.18))
    if fl:
        for q in range(6,len(P),13):flor(l,P[q][0],P[q][1],fl,1.5 if q%2 else 2,0)
# ---------- rocas y construcciones
def roca(l,x,y,w,h,c='#8a8f9c',seed=1):
    R=_r.Random(seed);P=[(x-w/2,y)]+[(x-w/2+w*k/6+R.uniform(-1,1)*w*.03,y-h*(sin(pi*(k+.6)/7.2))**.6*R.uniform(.82,1.05)) for k in range(1,6)]+[(x+w/2,y)];l.p(P,c);l.p([P[3],P[4],P[5],P[6],(x+w*.12,y)],dk(c,.8));l.ln(P[1:4],lt(c,.35))
def cristal(l,x,y,w,h,c='#9a6cff',inc=0):
    l.p([(x-w/2,y),(x-w/2+inc*.7,y-h*.72),(x+inc,y-h),(x+w/2+inc*.7,y-h*.7),(x+w/2,y)],c);l.p([(x+w*.1,y),(x+w*.1+inc*.7,y-h*.68),(x+inc,y-h),(x+w/2+inc*.7,y-h*.7),(x+w/2,y)],dk(c,.74));l.p([(x-w/2+1,y),(x-w/2+1+inc*.7,y-h*.7),(x-w*.16+inc*.7,y-h*.66),(x-w*.2,y)],lt(c,.45))
def isla(l,x,y,w,c='#6fbf5f',t='#8a6a52',h=None):   # islita flotante, y = nivel del pasto
    h=h or w*.6;l.p([(x-w/2,y),(x+w/2,y),(x+w*.3,y+h*.45),(x+w*.08,y+h),(x-w*.12,y+h*.7),(x-w*.34,y+h*.4)],t);l.p([(x+w*.1,y),(x+w/2,y),(x+w*.3,y+h*.45),(x+w*.08,y+h)],dk(t,.78));l.r(x-w/2-1,y-2,x+w/2+1,y+1,c);l.r(x-w/2-1,y-2,x+w/2+1,y-2,lt(c,.35));[l.r(x-w/2+q,y+2,x-w/2+q+1,y+2+q%3,c) for q in range(1,int(w)-1,4)]
def columna(l,x,y,h,w=8,c='#e8e2d4',rota=0):
    a=x-w/2;y0=y-h;l.r(a,y0+3,a+w,y,c);l.r(a,y0+3,a+1,y,lt(c,.4));l.r(a+w-2,y0+3,a+w,y,dk(c,.76));[l.r(a+q,y0+4,a+q,y-3,dk(c,.86)) for q in range(3,int(w)-1,2)]
    if rota:l.p([(a,y0+3),(a+w*.3,y0-1),(a+w*.55,y0+3),(a+w*.8,y0-2),(a+w,y0+3)],c)
    else:l.r(a-2,y0,a+w+2,y0+2,c);l.r(a-2,y0,a+w+2,y0,lt(c,.4));l.r(a-1,y0+3,a+w+1,y0+3,dk(c,.7))
    l.r(a-2,y-2,a+w+2,y,c);l.r(a-2,y-2,a+w+2,y-2,lt(c,.4))
def templo(l,x,y,w,h,c='#efe7d6',n=4,fondo='#8a7f9a'):
    a=x-w/2;l.r(a-3,y-2,a+w+3,y,dk(c,.9));l.r(a-1,y-4,a+w+1,y-3,c);l.r(a+1,y-h*.62,a+w-1,y-5,fondo);cw=max(2,w*.09)
    for i in range(n):q=a+1+(w-2-cw)*i/(n-1);l.r(q,y-h*.62,q+cw,y-5,c);l.r(q+cw*.7,y-h*.62,q+cw,y-5,dk(c,.78));l.r(q-1,y-h*.62,q+cw+1,y-h*.62+1,c)
    l.r(a-1,y-h*.72,a+w+1,y-h*.63,c);l.r(a-1,y-h*.64,a+w+1,y-h*.63,dk(c,.76));l.p([(a-3,y-h*.73),(x,y-h),(a+w+3,y-h*.73)],c);l.p([(a+3,y-h*.75),(x,y-h*.93),(a+w-3,y-h*.75)],dk(c,.82));l.ln([(a-3,y-h*.73),(x,y-h)],lt(c,.4))
def torre(l,x,y,w,h,c='#c9cede',t='#4f74c9',pico=1,vent='#3a3350',alm=0):
    a=x-w/2;l.r(a,y-h,a+w,y,c);l.r(a,y-h,a+1,y,lt(c,.35));l.r(a+w-w*.28,y-h,a+w,y,dk(c,.82))
    if alm:l.r(a-1,y-h-1,a+w+1,y-h+2,c);[l.r(a-1+q,y-h-3,a-1+q+1,y-h-1,c) for q in range(0,int(w)+2,4)]
    if pico:l.p([(a-2,y-h),(x,y-h-w*1.25*pico),(a+w+2,y-h)],t);l.p([(x+w*.12,y-h),(x,y-h-w*1.25*pico),(a+w+2,y-h)],dk(t,.76));l.ln([(a-1,y-h-1),(x,y-h-w*1.25*pico)],lt(t,.35))
    if vent and h>14:l.r(x-1,y-h*.72,x+1,y-h*.72+4,vent);l.r(x-.5,y-h*.72-1,x+.5,y-h*.72-1,vent)
def banderin(l,x,y,c,d=1,h=8):a=on(1,x*.5)*1.4;l.r(x,y-h,x,y,'#5a4636');l.p([(x+d,y-h),(x+d*4.5,y-h+1.2-a*.7),(x+d*8,y-h+2.4+a),(x+d*4.5,y-h+3.7-a*.7),(x+d,y-h+5)],c)
def edificio(l,x,y,w,h,c,luz=('#ffd76a',),p=.5,seed=1,paso=(4,5)):   # x = izquierda
    R=_r.Random(seed);l.r(x,y-h,x+w,y,c);l.r(x+w-1,y-h,x+w,y,dk(c,.8));l.r(x,y-h,x+w,y-h,lt(c,.2))
    for b in range(int(y-h+3),int(y-3),paso[1]):
        for a in range(int(x+2),int(x+w-2),paso[0]):
            if R.random()<p:l.r(a,b,a+1,b+1,R.choice(luz))
            else:l.r(a,b,a+1,b+1,dk(c,.78))
def ventana(f,x,y,w,h,cs=('#8fd0f2','#b8e2f6'),marco='#f4ead6',div=1,cort=None):   # esquina arriba-izq
    f.r(x-3,y-3,x+w+2,y+h+2,f.out);f.r(x-2,y-2,x+w+1,y+h+1,marco);f.r(x-2,y+h+1,x+w+1,y+h+1,dk(marco,.8));f.r(x-1,y-1,x+w,y+h,dk(marco,.72))
    n=len(cs)
    for i,c in enumerate(cs):f.r(x,y+h*i/n,x+w-1,y+h*(i+1)/n-(i==n-1),c)
    if div:f.r(x+w/2-1,y,x+w/2,y+h-1,marco);f.r(x,y+h*.45,x+w-1,y+h*.45+1,marco)
    if cort:
        l=C();q=w*.32
        for d in(0,1):
            a=x-4 if not d else x+w+4-q;l.p([(a,y-3),(a+q,y-3),(a+(q*.55 if not d else q),y+h+3),(a+(0 if not d else q*.45),y+h+3)],cort)
            for k in range(1,4):l.ln([(a+q*k/4,y-2),(a+q*(k*.6 if not d else 1.8+k*.6)/4,y+h+2)],dk(cort,.8))
        l.r(x-6,y-6,x+w+5,y-4,'#c99a3a');f.pon(l)
def cortina(f,x0,x1,y0,y1,c,lado=1,o=1):   # cortinon recogido
    l=C();w=x1-x0;P=[]
    for q in range(int(y1-y0)+1):
        u=q/(y1-y0);k=1-.62*sin(min(1,u/.68)*pi/2) if u<.68 else .38+.2*(u-.68)/.32
        P.append((x0+w*k if lado>0 else x1-w*k,y0+q))
    l.p([(x0 if lado>0 else x1,y0)]+P+[(x0 if lado>0 else x1,y1)],c)
    for j in range(1,5):
        l.ln([((x0+(a-x0)*j/5) if lado>0 else (x1-(x1-a)*j/5),b) for a,b in P],dk(c,.78) if j%2 else lt(c,.16))
    a,b=P[int(len(P)*.68)];l.r(min(a,x0 if lado>0 else x1),b-1,max(a,x0 if lado>0 else x1),b+1,'#f0c24a');f.pon(l,o,mov=mece(y0+5,1.3,x0*.1,y1-y0,1))
def cenefa(f,y,c,h=8,w=15,fl='#f0c24a'):   # ondas de tela arriba
    l=C()
    for i in range(-1,W//w+1):l.e(i*w+w/2,y,w/2+.5,h,c,(y,H));l.e(i*w+w/2,y,w/2-2,h-3,lt(c,.14),(y,H));l.ln([(i*w+q,y+h*(1-((q-w/2)/(w/2))**2)**.5) for q in range(1,w)],fl) if fl else None
    l.r(0,y-3,W,y,dk(c,.85));f.pon(l)
def picado(f,y,cs,w=14,h=12,caida=4,seed=1,hilo='#46363e',o=None):
    n=-(-W//w)+1;R=_r.Random(seed)
    for i in range(n):
        x=i*w-4;c=cs[i%len(cs)];yy=y+caida*sin(pi*((i%4)+.5)/4);l=C();l.r(x,yy,x+w-3,yy+h,c)
        for q in range(4):l.p([(x+q*3,yy+h),(x+q*3+2,yy+h),(x+q*3+1,yy+h+2)],c)
        m=np.zeros((H,W),bool);cx=x+(w-3)/2;t=(i+seed)%3
        P=[(0,3),(-3,3),(3,3),(-4,6),(4,6),(0,6),(-2,8),(2,8),(0,10)] if t==0 else [(-2,4),(2,4),(-3,4),(3,4),(0,6),(-2,8),(0,8),(2,8),(-4,10),(4,10)] if t==1 else [(0,2),(-1,4),(1,4),(-2,6),(2,6),(-1,8),(1,8),(0,10),(-4,4),(4,4)]
        for u,v in P:
            a,b=round(cx+u),round(yy+v)
            if 0<=a<W and 0<=b<H:m[b,a]=1
        l.borra(m);f.pon(l,o,mov=mece(yy+1,1.3,x*.09,h,1));f.r(x-2,yy,x+w,yy,hilo)
def banderines(f,x0,y0,x1,y1,cs,n=9,ca=8,hilo='#46363e',o=None):
    P=[(x0+(x1-x0)*i/40,y0+(y1-y0)*i/40+4*ca*(i/40)*(1-i/40)) for i in range(41)];l=C()
    for i in range(1,n):q=P[round(i*40/n)];k=cs[i%len(cs)];l.p([(q[0]-3,q[1]),(q[0]+3,q[1]),(q[0],q[1]+6)],k);l.ln([(q[0]-2,q[1]+1),(q[0],q[1]+5)],lt(k,.35))
    l.ln(P,hilo);f.pon(l,o)
def foquitos(f,x0,y0,x1,y1,ca=8,n=9,cs=('#ffd65a','#ff7878','#78dca0','#82beff'),hilo='#463640',luz=0):
    P=[(x0+(x1-x0)*i/40,y0+(y1-y0)*i/40+4*ca*(i/40)*(1-i/40)) for i in range(41)];l=C();l.ln(P,hilo)
    for i in range(1,n):
        q=P[round(i*40/n)];k=cs[i%len(cs)]
        if luz:f.halo(q[0],q[1]+2,9,9,k,.35)
        if (i+paso(4))%2:k=lt(k,.55)
        l.r(q[0]-1,q[1]+1,q[0]+1,q[1]+3,k);l.px(q[0]-1,q[1]+1,'#fffff0')
    f.pon(l,None)
# ---------- luz
def fuego(l,x,y,s=1):
    q=x*.7
    for i,(w,h,c) in enumerate(((5,13,'#ff6a2c'),(3.6,9.5,'#ffa93a'),(2,5.6,'#ffe98a'))):
        a,b,d=on(2,q+i*.5),on(4,q+i),on(6,q*1.3+i)
        l.p([(x-w*s,y-1*s),(x-w*.9*s+a*.6*s,y-h*(.42+.12*b)*s),(x-w*.45*s,y-h*.3*s),(x-w*.2*s+a*1.8*s,y-h*(1+.14*d)*s),(x+w*.35*s+b*.5*s,y-h*.5*s),(x+w*.7*s+a*1.1*s,y-h*(.66-.16*b)*s),(x+w*s,y-h*.3*s),(x+w*.8*s,y),(x-w*.7*s,y)],c)
def fogata(l,x,y,s=1):l.p([(x-8*s,y),(x+6*s,y-4*s),(x+8*s,y-2*s),(x-6*s,y+2*s)],'#7a5034');l.p([(x+8*s,y),(x-6*s,y-4*s),(x-8*s,y-2*s),(x+6*s,y+2*s)],'#93623e');fuego(l,x,y-2*s,s)
def antorcha(l,x,y,h=14,s=.6):l.r(x-1,y-h,x+1,y,'#7a5034');l.r(x-2,y-h-1,x+2,y-h+2,'#4a3a3a');fuego(l,x,y-h,s)
def vela(l,x,y,h=6,c='#fff2d6'):l.r(x-1,y-h,x+1,y,c);l.r(x+1,y-h+1,x+1,y,dk(c,.82));a=round(on(3,x*1.7)*.7);l.r(x,y-h-2-(on(4,x)>0),x,y-h-1,'#ffb43a');l.px(x+a,y-h-3,'#ffb43a');l.px(x,y-h-2,'#fff2a8')
def farol(l,x,y,h=36,c='#3a3f52',luz='#ffe08a'):l.r(x-.6,y-h+8,x+.6,y,c);l.r(x-2,y-2,x+2,y,c);l.r(x-1.6,y-5,x+1.6,y-3,c);l.r(x-3,y-h+8,x+3,y-h+8,c);l.p([(x-2.6,y-h+7),(x-3.4,y-h+1),(x+3.4,y-h+1),(x+2.6,y-h+7)],luz);l.r(x-1,y-h+2,x,y-h+6,'#fffbe0');l.p([(x-4.4,y-h),(x,y-h-4),(x+4.4,y-h)],c)
def linterna(l,x,y,s=1,c='#e8413c',y0=None):   # farolito chino colgando, y = centro
    if y0 is not None:l.r(x,y0,x,y-5*s,'#4a3030')
    l.e(x,y,5.4*s,4.6*s,c);l.e(x-1.2*s,y-.4*s,2.6*s,3.8*s,lt(c,.28));l.r(x-2.6*s,y-5.4*s,x+2.6*s,y-4.4*s,'#f0c24a');l.r(x-2.6*s,y+4.2*s,x+2.6*s,y+5.2*s,'#f0c24a');l.r(x,y+5.6*s,x,y+9*s,'#f0c24a')
def lampara(l,x,y0,y,c='#e0733a',w=6,luz='#fff0b0'):l.r(x,y0,x,y-4,'#3a3436');l.p([(x-w*.35,y-4),(x+w*.35,y-4),(x+w,y+1),(x-w,y+1)],c);l.ln([(x-w*.35,y-4),(x-w,y+1)],lt(c,.4));l.r(x-w*.6,y+2,x+w*.6,y+2,luz)
# ---------- muebles y cosas
def barril(l,x,y,w=12,h=15,c='#a8703e'):
    a=x-w/2;l.r(a,y-h,a+w,y,c);l.r(a-1,y-h*.75,a+w+1,y-h*.25,c);[l.r(a+q,y-h,a+q,y,dk(c,.8)) for q in range(3,int(w),3)];l.r(a+w-1,y-h,a+w,y,dk(c,.74));l.r(a-1,y-h*.8,a+w+1,y-h*.8+1,'#6a6e7c');l.r(a-1,y-h*.25,a+w+1,y-h*.25+1,'#6a6e7c');l.r(a+1,y-h,a+w-1,y-h,lt(c,.35))
def cajon(l,x,y,w=14,h=12,c='#b98550'):a=x-w/2;l.caja(a,y-h+1,w,h,c);l.r(a+2,y-h+3,a+w-3,y-2,dk(c,.84));l.ln([(a+2,y-h+3),(a+w-3,y-2)],lt(c,.15),2);[l.r(a,y-h+1,a+1,y,c),l.r(a+w-2,y-h+1,a+w-1,y,dk(c,.9))]
def cofre(l,x,y,w=22,h=15,c='#96562c',o='#f0c24a'):
    a=x-w/2;l.r(a,y-h*.55,a+w,y,c);l.e(x,y-h*.62,w/2,h*.5,dk(c,.9),(0,round(y-h*.62)));l.r(a+2,y-h*.7,a+w-2,y-h*.52,'#ffdf6a');[l.e(a+q,y-h*.72,1.8,1.6,'#ffd84a' if q%2 else '#ffeb9a') for q in range(3,int(w)-1,3)]
    for q in(1,w/2-1.5,w-3):l.r(a+q,y-h*.52,a+q+2,y,o)
    l.r(a,y-h*.52,a+w,y-h*.52+1,o);l.r(x-2,y-h*.5,x+2,y-h*.22,lt(o,.2));l.r(x,y-h*.42,x,y-h*.3,'#4a3020')
def escudo(l,x,y,r,c='#4a7bd8',b='#d8dce8',em=None):   # x,y centro
    l.p([(x-r,y-r),(x,y-r*1.15),(x+r,y-r),(x+r*.9,y+r*.3),(x,y+r*1.2),(x-r*.9,y+r*.3)],b);q=r-1.6;l.p([(x-q,y-q),(x,y-q*1.1),(x+q,y-q),(x+q*.88,y+q*.3),(x,y+q*1.15),(x-q*.88,y+q*.3)],c);l.p([(x,y-q*1.1),(x+q,y-q),(x+q*.88,y+q*.3),(x,y+q*1.15)],dk(c,.82))
    if em:em(l,x,y)
def espada(l,x,y,h=24,c='#dfe6f2',g='#f0c24a',inv=1):   # punta hacia abajo si inv
    s=1 if inv else -1;l.p([(x-1.4,y-h*.7*s),(x+1.4,y-h*.7*s),(x+1.4,y-3*s),(x,y),(x-1.4,y-3*s)],c);l.r(x+.8,min(y-h*.7*s,y-3*s),x+1.4,max(y-h*.7*s,y-3*s),dk(c,.76));l.r(x-4,min(y-h*.72*s,y-h*.77*s),x+4,max(y-h*.72*s,y-h*.77*s),g);l.r(x-.8,min(y-h*.8*s,y-h*.97*s),x+.8,max(y-h*.8*s,y-h*.97*s),'#7a4a30');l.e(x,y-h*s,1.6,1.6,g)
def estandarte(l,x,y0,w,h,c,em=None,b='#f0c24a',palo=1):
    if palo:l.r(x-w/2-3,y0-1,x+w/2+3,y0,'#a8783a')
    l.p([(x-w/2,y0+1),(x+w/2,y0+1),(x+w/2,y0+h),(x,y0+h-w*.35),(x-w/2,y0+h)],c);l.r(x-w/2,y0+1,x-w/2+1,y0+h-1,b);l.r(x+w/2-1,y0+1,x+w/2,y0+h-1,b);l.r(x+w*.2,y0+1,x+w/2-2,y0+h-w*.2,dk(c,.86))
    if em:em(l,x,y0+h*.42)
def librero(l,x,y,w,h,c='#7a4e32',est=4,seed=1,cs=('#c8463e','#3f7fc0','#e0a43a','#4f9a5a','#8a5ab8','#d8c8a0')):   # x izq, y base
    R=_r.Random(seed);l.r(x,y-h,x+w,y,c);l.r(x+2,y-h+2,x+w-2,y-2,dk(c,.5));l.r(x,y-h,x+w,y-h,lt(c,.3));e=(h-2)/est
    for i in range(est):
        b=y-1-i*e;l.r(x+1,b-1,x+w-1,b,c);l.r(x+1,b-1,x+w-1,b-1,lt(c,.25));a=x+2
        while a<x+w-3:
            q=R.randint(1,2);hh=min(e-3,R.uniform(.55,.9)*(e-2));k=R.choice(cs)
            if R.random()<.88:l.r(a,b-1-hh,a+q,b-2,k);l.r(a,b-1-hh+1,a,b-3,lt(k,.35));l.px(a+q,b-hh*.6,dk(k,.7))
            a+=q+1
def libros(l,x,y,n=4,w=16,cs=('#c8463e','#3f7fc0','#e0a43a','#4f9a5a','#8a5ab8'),seed=1):
    R=_r.Random(seed)
    for i in range(n):q=w-R.randint(0,4);d=R.randint(-1,2);b=y-i*4;c=cs[(i+seed)%len(cs)];l.r(x-q/2+d,b-3,x+q/2+d,b,c);l.r(x-q/2+d+2,b-2,x+q/2+d,b-1,'#f6ecd2');l.r(x-q/2+d,b-3,x+q/2+d,b-3,lt(c,.3))
def cuadro(l,x,y,w,h,c='#8fc7e8',m='#c99a3a',fn=None):l.r(x,y,x+w,y+h,m);l.r(x,y,x+w,y,lt(m,.4));l.r(x+w,y,x+w,y+h,dk(m,.75));l.r(x+2,y+2,x+w-2,y+h-2,c);fn(l,x+2,y+2,w-4,h-4) if fn else None
def paisaje(l,x,y,w,h):l.p([(x,y+h),(x+w*.35,y+h*.4),(x+w*.6,y+h*.75),(x+w*.8,y+h*.5),(x+w,y+h*.8),(x+w,y+h)],'#5f9f6a');l.e(x+w*.75,y+h*.25,1.6,1.6,'#ffe27a')
def maceta(l,x,y,s=1,c='#c8683e',p='#4f9a4e',fl=None):
    l.p([(x-4*s,y-6*s),(x+4*s,y-6*s),(x+3*s,y),(x-3*s,y)],c);l.r(x-4.6*s,y-7*s,x+4.6*s,y-6*s,lt(c,.2));l.r(x+1.4*s,y-5*s,x+2.6*s,y,dk(c,.8))
    for a,h in((-60,9),(-30,12),(0,13),(30,12),(60,9)):g=math.radians(a);tx,ty=x+sin(g)*h*s*.8,y-7*s-cos(g)*h*s;l.p([(x-1,y-7*s),(tx-1.6*s,ty+3*s),(tx,ty),(tx+1.6*s,ty+3*s),(x+1,y-7*s)],p if a%60 else lt(p,.18))
    if fl:[flor(l,x+u*s,y-v*s,fl,2*s,0) for u,v in((-6,14),(0,19),(6,14))]
def mesa(l,x,y,w,h,c='#a8703e',mantel=None):
    a=x-w/2;l.r(a+2,y-h+3,a+4,y,dk(c,.8));l.r(a+w-4,y-h+3,a+w-2,y,dk(c,.7))
    if mantel:l.r(a,y-h,a+w,y-2,mantel);l.r(a,y-h,a+w,y-h+1,lt(mantel,.35));[l.r(a+q,y-h+3,a+q,y-2,dk(mantel,.85)) for q in range(4,int(w),6)];[l.p([(a+q,y-2),(a+q+4,y-2),(a+q+2,y)],mantel) for q in range(0,int(w)-2,4)]
    else:l.r(a,y-h,a+w,y-h+2,c);l.r(a,y-h,a+w,y-h,lt(c,.35))
def ladrillitos(l,x,y,w,h,c,li):
    l.r(x,y,x+w,y+h,c)
    for j in range(0,int(h)+1,4):l.r(x,y+j,x+w,y+j,li);[l.r(x+q,y+j,x+q,min(y+h,y+j+3),li) for q in range((j//4%2)*4+3,int(w),8)]
def bocina(l,x,y,w=14,h=24,c='#33303f',k='#8a86a0'):a=x-w/2;z=1.16 if on(4)>0 else 1;l.caja(a,y-h+1,w,h,c);l.e(x,y-h*.28,w*.36,w*.36,'#1d1a26');l.e(x,y-h*.28,w*.24*z,w*.24*z,k);l.e(x,y-h*.28,w*.1,w*.1,'#1d1a26');l.e(x,y-h*.75,w*.22,w*.22,'#1d1a26');l.e(x,y-h*.75,w*.12,w*.12,k)
def globo(l,x,y,c,r=5,hilo=14):
    y0=y;y=y+round(on(1,x*.4)*1.6);x=x+round(on(1,x*.4+1.3));hilo=hilo+y0-y;l.ln([(x,y+r+1),(x+1,y+r+hilo*.5),(x,y+r+hilo)],'#8a7a80');l.e(x,y,r,r*1.15,c);l.e(x-r*.35,y-r*.4,r*.3,r*.35,lt(c,.6));l.p([(x-1,y+r+1),(x+1,y+r+1),(x,y+r)],dk(c,.8))
def rayo(l,x0,y0,x1,y1,c='#ffe14d',w=2,n=7,seed=1,ramas=1):
    R=_r.Random(seed);P=[(x0,y0)]+[(x0+(x1-x0)*i/n+R.uniform(-1,1)*(5 if n>5 else 3),y0+(y1-y0)*i/n) for i in range(1,n)]+[(x1,y1)]
    l.ln(P,c,w+1);l.ln(P,'#fffbe0',max(1,w-1))
    if ramas:
        for q in(2,4):
            if q<len(P):a,b=P[q];d=R.choice((-1,1));l.ln([(a,b),(a+d*5,b+5),(a+d*4,b+9),(a+d*9,b+14)],c)
def bolt(l,x,y,s,c='#ffe14d'):l.p([(x+1*s,y-6*s),(x-4*s,y+1*s),(x-1*s,y+1*s),(x-2*s,y+6*s),(x+4*s,y-1.6*s),(x+1*s,y-1.6*s),(x+3*s,y-6*s)],c)   # rayito icono
def estrella(l,x,y,r,c='#ffd84a',giro=0):l.p([(x+cos(i*pi/5-1.571+giro)*(r if i%2==0 else r*.46),y+sin(i*pi/5-1.571+giro)*(r if i%2==0 else r*.46)) for i in range(10)],c)
def brillo(l,x,y,s=2,c='#fff'):l.r(x-s,y,x+s,y,c);l.r(x,y-s,x,y+s,c)
def corazon(l,x,y,s,c='#ff4d6a'):l.e(x-1.5*s,y-s*.6,1.7*s,1.6*s,c);l.e(x+1.5*s,y-s*.6,1.7*s,1.6*s,c);l.p([(x-3.1*s,y),(x+3.1*s,y),(x,y+3.2*s)],c);l.px(x-1.8*s,y-1.2*s,lt(c,.6))
def engrane(l,x,y,r,c='#c9a24a',n=8,giro=0,hoyo=None):
    giro+=(1 if int(x+y)%2 else -1)*_U.u*2*pi/n
    for i in range(n):a=i*2*pi/n+giro;l.p([(x+cos(a-.2)*r*.8,y+sin(a-.2)*r*.8),(x+cos(a-.14)*r*1.16,y+sin(a-.14)*r*1.16),(x+cos(a+.14)*r*1.16,y+sin(a+.14)*r*1.16),(x+cos(a+.2)*r*.8,y+sin(a+.2)*r*.8)],c)
    l.e(x,y,r*.92,r*.92,c);l.aro(x,y,r*.92,1,lt(c,.35),a0=60,a1=220);l.e(x,y,r*.55,r*.55,dk(c,.8));l.e(x,y,r*.28,r*.28,hoyo or dk(c,.45))
def reloj(l,x,y,r,m='#c9a24a',c='#fff6df',hr=10,mi=2,num=1):
    l.e(x,y,r,r,m);l.aro(x,y,r,1,lt(m,.4),a0=60,a1=220);l.e(x,y,r-max(1.4,r*.13),r-max(1.4,r*.13),c)
    if num:
        for i in range(12):a=i*pi/6;q=r*.72;l.r(x+cos(a)*q-(r>16)*.5,y+sin(a)*q-(r>16)*.5,x+cos(a)*q+(r>16)*.5,y+sin(a)*q+(r>16)*.5,'#4a3a40' if i%3 else '#b03a3a')
    for v,q,w in((hr/12,.42,2 if r>14 else 1),(mi/12,.62,1+(r>22))):a=v*2*pi-pi/2;l.ln([(x,y),(x+cos(a)*r*q,y+sin(a)*r*q)],'#33262c',w)
    l.e(x,y,max(.8,r*.07),max(.8,r*.07),'#b03a3a')
def monitor(l,x,y,w,h,c='#0f2030',fn=None,pie=1):   # y = base
    a=x-w/2;b=y-h-(3 if pie else 0)
    if pie:l.r(x-1,y-3,x+1,y,'#4a4e5c');l.r(x-4,y-1,x+4,y,'#5a5e6c')
    l.r(a,b,a+w,b+h,'#2c2e3a');l.r(a,b,a+w,b,'#5a5e70');l.r(a+1,b+1,a+w-1,b+h-1,c);fn(l,a+2,b+2,w-4,h-4) if fn else None
def codigo(cs=('#ff9a3d','#5fe0c0','#e8e8f0'),seed=1):
    def g(l,x,y,w,h):
        for j in range(0,int(h)+1,2):
            R=_r.Random(seed*50+(j//2+paso(8))%8)
            a=x+R.randint(0,3)
            while a<x+w-2:q=R.randint(2,5);l.r(a,y+j,min(x+w,a+q),y+j,R.choice(cs));a+=q+2;a=a if R.random()<.6 else x+w
    return g
# ---------- animalitos
def oveja(l,x,y,s=1,d=1,c='#fffaf2'):
    for q in(-4,-1,3):l.r(x+q*s,y-3*s,x+q*s+s*.8,y,'#4a4048')
    for u,v,r in((-4,-6,3.6),(0,-7.4,4),(4,-6,3.6),(0,-5,4.6),(-3,-4.6,3),(3,-4.6,3)):l.e(x+u*s,y+v*s,r*s,r*.86*s,c)
    l.e(x+1*s,y-3.4*s,5*s,1.6*s,dk(c,.88));l.e(x-1*s,y-8.6*s,2*s,1*s,'#fff');hx=x+d*7*s;l.e(hx,y-7.4*s,2.5*s,2.9*s,'#f0cdb0');l.e(hx-d*.4*s,y-10*s,2.4*s,1.5*s,c);l.r(hx-d*3*s,y-8.6*s,hx-d*1.8*s,y-7.6*s,'#e0b498');l.r(hx+d*.6*s,y-8*s,hx+d*.6*s,y-7*s,'#2a2026')
def gato(l,x,y,s=1,c='#f2a65a',d=1,o='#2a2026'):   # sentado
    l.e(x,y-4*s,3.6*s,4.2*s,c);l.r(x-3*s,y-2*s,x+3*s,y,c);l.e(x+d*1*s,y-10*s,4*s,3.4*s,c);l.p([(x+d*1*s-4*s,y-11*s),(x+d*1*s-3.4*s,y-15*s),(x+d*1*s-.8*s,y-12.6*s)],c);l.p([(x+d*1*s+4*s,y-11*s),(x+d*1*s+3.4*s,y-15*s),(x+d*1*s+.8*s,y-12.6*s)],c)
    l.r(x+d*1*s-2*s,y-10.6*s,x+d*1*s-1.4*s,y-9.2*s,o);l.r(x+d*1*s+1.4*s,y-10.6*s,x+d*1*s+2*s,y-9.2*s,o);l.px(x+d*1*s,y-8.4*s,'#e87a7a');l.ln([(x-d*3*s,y-1),(x-d*6*s,y-2*s),(x-d*6.4*s,y-6*s)],dk(c,.86),2);l.e(x+d*1.2*s,y-3*s,1.8*s,2.6*s,lt(c,.5));l.r(x-1*s,y-13*s,x+0*s,y-12*s,dk(c,.8))
def perro(l,x,y,s=1,c='#fff6ea',m='#2f2a33',d=1):   # sentado, manchado
    l.e(x,y-4.4*s,3.8*s,4.6*s,c);l.r(x-3*s,y-2*s,x+3.4*s,y,c);l.e(x+d*1.4*s,y-10.6*s,3.8*s,3.4*s,c);l.e(x+d*4.4*s,y-9.4*s,2.2*s,1.7*s,c);l.r(x+d*6*s,y-10.4*s,x+d*6.4*s,y-9.6*s,'#2a2026');l.e(x-d*1.6*s,y-10*s,1.4*s,3*s,m);l.r(x+d*2.6*s,y-11.6*s,x+d*3*s,y-10.6*s,'#2a2026');l.e(x-1.4*s,y-5*s,1.1*s,1.2*s,m);l.e(x+1.8*s,y-2.6*s,.9*s,.9*s,m);l.e(x-2*s,y-1.4*s,.8*s,.7*s,m);l.r(x-2.6*s,y-7.6*s,x+3*s,y-6.8*s,'#e0453a');l.ln([(x-d*3*s,y-1*s),(x-d*7*s,y-4*s)],c,2)
def buho(l,x,y,s=1,c='#b98a5a'):l.e(x,y-5*s,4*s,5.2*s,c);l.e(x,y-3.6*s,2.6*s,3.4*s,lt(c,.45));l.p([(x-4*s,y-8*s),(x-3.4*s,y-12*s),(x-1*s,y-9.4*s)],c);l.p([(x+4*s,y-8*s),(x+3.4*s,y-12*s),(x+1*s,y-9.4*s)],c);l.e(x-1.8*s,y-7.6*s,1.7*s,1.7*s,'#fff6df');l.e(x+1.8*s,y-7.6*s,1.7*s,1.7*s,'#fff6df');l.r(x-2*s,y-8*s,x-1.4*s,y-7.2*s,'#2a2026');l.r(x+1.4*s,y-8*s,x+2*s,y-7.2*s,'#2a2026');l.p([(x-.8*s,y-6.4*s),(x+.8*s,y-6.4*s),(x,y-5*s)],'#f0a83a');l.r(x-2*s,y,x-1*s,y+1,'#f0a83a');l.r(x+1*s,y,x+2*s,y+1,'#f0a83a')
def abeja(l,x,y,s=1,d=1):x+=round(on(1,x)*1.6);y+=round(on(2,x)*1.6);a=1 if paso(16)%2 else .5;l.e(x-d*.6*s,y-2.4*s*(1.4-a*.4),1.6*s,2*s*a,'#dff2fa');l.e(x+d*1.4*s,y-2.4*s,1.3*s,1.8*s,'#f4fbff');l.e(x,y,3.2*s,2.2*s,'#ffc93a');l.r(x-1.6*s,y-2*s,x-.8*s,y+2*s,'#3a2a26');l.r(x+.6*s,y-2*s,x+1.4*s,y+2*s,'#3a2a26');l.px(x+d*2.6*s,y-.6*s,'#2a2026')
def mariposa(l,x,y,s=1,c='#ff9ac8',c2=None):c2=c2 or lt(c,.45);x+=round(on(1,y)*2);y+=round(on(2,x)*1.5);w=(1,.72,.35,.72)[paso(16)%4];l.p([(x,y),(x-4*s*w,y-4*s),(x-5*s*w,y-1*s),(x-1*s,y+.6*s)],c);l.p([(x,y),(x+4*s*w,y-4*s),(x+5*s*w,y-1*s),(x+1*s,y+.6*s)],c);l.p([(x,y),(x-3.4*s*w,y+3*s),(x-1*s*w,y+3*s)],c2);l.p([(x,y),(x+3.4*s*w,y+3*s),(x+1*s*w,y+3*s)],c2);l.px(x-3*s*w,y-2*s,c2);l.px(x+3*s*w,y-2*s,c2);l.r(x,y-2*s,x,y+2*s,'#3a2a36')
def pez(l,x,y,s,c,d=1):x+=round(on(1,y)*2.4);y+=round(on(1,x*.2+1));a=on(4)*1.4*s;l.e(x,y,5*s,3*s,c);l.p([(x+d*4*s,y),(x+d*8*s,y-3*s+a),(x+d*8*s,y+3*s+a)],dk(c,.8));l.px(x-d*3*s,y-s*.6,OUT);l.ln([(x-2*s,y-2*s),(x+2*s,y-2*s)],lt(c,.4))
def ave(l,x,y,s=1,c='#fff'):l.ln([(x-4*s,y-2*s),(x-1.6*s,y-3*s),(x,y),(x+1.6*s,y-3*s),(x+4*s,y-2*s)],c)
def paloma(l,x,y,s=1,d=1,c='#fff'):l.e(x,y-3*s,4.6*s,2.8*s,c);l.e(x+d*3.6*s,y-6*s,2*s,1.9*s,c);l.r(x+d*5.4*s,y-6*s,x+d*6.6*s,y-5.4*s,'#f0a83a');l.px(x+d*4*s,y-6.4*s,'#2a2026');l.p([(x-d*3*s,y-4*s),(x-d*9*s,y-3*s),(x-d*8*s,y-1*s),(x-d*3*s,y-1*s)],c);l.e(x-d*.6*s,y-3.6*s,3*s,1.6*s,dk(c,.88));l.r(x-.6*s,y-.4*s,x-.6*s,y,'#e08a4a');l.r(x+1*s,y-.4*s,x+1*s,y,'#e08a4a')
def flamenco(l,x,y,s=1,d=1,c='#ff8fb4'):l.r(x,y-10*s,x,y,'#e8708f');l.ln([(x+2*s,y-10*s),(x+3*s,y-6*s),(x,y-5*s)],'#e8708f');l.e(x,y-12*s,5*s,3.2*s,c);l.p([(x-d*4*s,y-13*s),(x-d*8*s,y-11*s),(x-d*3*s,y-10*s)],dk(c,.85));l.ln([(x+d*4*s,y-13*s),(x+d*6.4*s,y-16*s),(x+d*4.4*s,y-19*s),(x+d*5.6*s,y-22*s)],c,2);l.e(x+d*6*s,y-22.4*s,1.9*s,1.6*s,c);l.r(x+d*7.6*s,y-22*s,x+d*8.4*s,y-20.6*s,'#3a2a36')
def venado(l,x,y,s=1,d=1,c='#c98a52'):
    for q in(-5,-3,3,5):l.r(x+q*s-.4*s,y-8*s,x+q*s+.4*s,y,dk(c,.8 if q in(-3,3) else 1))
    l.e(x,y-10*s,6.6*s,3.4*s,c);l.p([(x+d*4*s,y-11*s),(x+d*7*s,y-18*s),(x+d*9*s,y-17*s),(x+d*7*s,y-9*s)],c);l.e(x+d*9*s,y-18.4*s,2.8*s,1.9*s,c);l.px(x+d*11.4*s,y-18*s,'#2a2026');l.px(x+d*9*s,y-19*s,'#2a2026');l.p([(x+d*7*s,y-19*s),(x+d*4.6*s,y-20.6*s),(x+d*6.4*s,y-17.6*s)],dk(c,.85))
    for k in(0,1.6):l.ln([(x+d*(7.6+k)*s,y-20*s),(x+d*(7+k*2)*s,y-24*s),(x+d*(8.4+k*2)*s,y-27*s)],'#efe0c0');l.ln([(x+d*(7+k*2)*s,y-24*s),(x+d*(4.8+k*3.4)*s,y-26*s)],'#efe0c0')
    l.e(x-d*6.4*s,y-11*s,1.4*s,1.4*s,'#fff4e0');[l.px(x+u*s,y+v*s,'#fff0d8') for u,v in((-3,-11.6),(0,-12),(-1,-10),(2,-11),(-4,-10))]
def calaca(l,x,y,s,c='#f4efe0',o='#1a1620'):l.e(x,y,5*s,4.4*s,c);l.r(x-2.8*s,y+3*s,x+2.8*s,y+5.6*s,c);l.e(x-2*s,y+.4*s,1.5*s,1.5*s,o);l.e(x+2*s,y+.4*s,1.5*s,1.5*s,o);l.px(x,y+2.4*s,o);[l.r(x+q*s,y+4*s,x+q*s,y+5.6*s,o) for q in(-1.4,0,1.4)]
def murcielago(l,x,y,s=1,c='#241a2c'):a=(0,2,4,2)[paso(16)%4]*s;x+=round(on(1,x)*2);l.p([(x-7*s,y-3*s+a),(x-3*s,y-2*s),(x-1*s,y-1*s),(x-1*s,y-3*s),(x,y-2*s),(x+1*s,y-3*s),(x+1*s,y-1*s),(x+3*s,y-2*s),(x+7*s,y-3*s+a),(x+5*s,y+1*s),(x+3*s,y),(x,y+2.4*s),(x-3*s,y),(x-5*s,y+1*s)],c)
# ---------- orillas: asoman a los lados de la ficha de y 100 para abajo
def orilla(f,fn,y0=112,paso=24,y1=H,des=11,o=1):
    for i,y in enumerate(range(y0,y1,paso)):
        for d,x in((1,3),(-1,W-4)):l=C();fn(l,x,y+(des if d<0 else 0),d,i);f.pon(l,o)

# ---------- movimiento propio de cada cosa (lo usa F al dibujarla)
for _f in(oveja,gato,perro,buho,venado,paloma,flamenco):
    _f.mov=lambda l_x,y=0,s=1,*z,_n=_f.__name__,**k:respira(round(y-(5 if _n in('oveja','venado') else 3)*(s if isinstance(s,(int,float)) else 1)),l_x*.3)
linterna.mov=lambda x,y,s=1,*z,**k:mece(-2,2.4 if s>.9 else 1.6,x*.09,26,1) if (len(z)>1 or 'y0' in k) else None
isla.mov=lambda x,*z,**k:flota(1.4,x*.05)
estandarte.mov=lambda x,y0,w,h,*z,**k:mece(y0+3,1.6,x*.08,h,1)
nenufar.mov=lambda x,*z,**k:flota(1,x*.1)
arbol.mov=lambda x,y,h,*z,**k:mece(y-h*.4,1.2,x*.07,h*.6)
pino.mov=lambda x,y,h,*z,**k:mece(y-h*.3,.9,x*.07,h*.7)
lampara.mov=lambda x,y0,y,*z,**k:mece(y0-1,1.5,x*.05,24,1)
