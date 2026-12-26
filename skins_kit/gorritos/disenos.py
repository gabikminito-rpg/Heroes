"""gorros, colas y colores de las 54 skins de gorrito. Todo en celdas de 4 px; el centro (0,0) son los ojos"""
import numpy as np,cv2
abs_=np.abs
U=4;PX,PY=60,70
hx=lambda s:np.array([int(s[q:q+2],16) for q in(1,3,5)],np.uint8)
OL='#161a24'
class T:   # lienzo de celdas
    def __init__(s,w,h,cx,cy):s.a=np.zeros((h//U,w//U,4),np.uint8);s.Y,s.X=np.mgrid[0:h//U,0:w//U];s.X=s.X-round(cx/U-.5)+.4;s.Y=s.Y-round(cy/U-.5)+0.
    def el(s,x,y,rx,ry):return ((s.X-x)/rx)**2+((s.Y-y)/ry)**2<=1
    def p(s,m,c):s.a[m]=(*hx(c),255)
    def fig(s,m,c,som=None,luz=None):   # relleno con sombra a la izquierda, brillo y contorno
        s.p(m,c)
        if som:s.p(m&~np.roll(np.roll(m,4,1),0,0)|m&~np.roll(m,-1,0),som)
        if luz:s.p(m&(s.X>1)&~np.roll(np.roll(m,2,0),0,1)&np.roll(m,1,0),luz)
        o=(cv2.dilate(m.astype(np.uint8),np.array([[0,1,0],[1,1,1],[0,1,0]],np.uint8))>0)&~m;s.p(o,OL)
def lin(t,x0,y0,x1,y1,w):
    dx,dy=x1-x0,y1-y0;q=np.clip(((t.X-x0)*dx+(t.Y-y0)*dy)/(dx*dx+dy*dy),0,1);return np.hypot(t.X-x0-q*dx,t.Y-y0-q*dy)<=w
def curva(t,P,w0,w1):
    m=np.zeros(t.X.shape,bool);n=len(P)-1
    for q in range(n):m|=lin(t,*P[q],*P[q+1],w0+(w1-w0)*q/max(1,n-1))
    return m
def ojos(t,y,dx=4.4,w=1.6,h=2.3,c=OL,x=.4):
    for k in(-1,1):t.p(t.el(x+k*dx,y,w,h),c)
def oreja(t,m,c,s=None):t.fig(m,c,s)
def fant(t,d,c):
    t.fig(d|t.el(3,-16.4,4,3)|t.el(6,-18,2.4,1.8),'#eef2fb','#b9c4de','#ffffff');ojos(t,-11);t.p(t.el(.4,-7.6,1.8,1.4),OL)
    for k in(-1,1):t.p(t.el(.4+k*7.6,-8.4,1.6,.9),'#f7a8b8')
def calab(t,d,c):
    t.fig(lin(t,-1,-16,1,-20,1.5),'#4e8a3a','#33602a');t.fig(d,'#f08a24','#c4601a','#ffb04e')
    for x in(-9,-4.4,5,9.8):t.p(d&(np.abs(t.X-x-(t.Y+4)*(.02*x))<.55)&(t.Y<-6.4),'#c4601a')
    for k in(-1,1):t.p((np.abs(t.X-.4-k*4.6)<=(t.Y+13.4)*.7)&(t.Y>-13.4)&(t.Y<-9.8),OL)
    t.p((np.abs(t.X-.4)<5)&(np.abs(t.Y+7.4)<.9)&~((np.abs(t.X-.4)%3<1)&(t.Y<-7.4)),OL)
def diab(t,d,c):
    for k in(-1,1):t.fig(curva(t,[(k*8,-13),(k*11,-17),(k*10,-21)],2.4,.9),'#f3e0b8','#c9a868')
    t.fig(d,'#d8353f','#9c1f33','#f0626a');ojos(t,-10.4,h=1.7)
    for k in(-1,1):t.p(lin(t,.4+k*2.4,-12.4,.4+k*6.8,-14,.7),OL)
    for k in(-1,1):t.p(t.el(.4+k*2.2,-7,.8,1.3),'#ffffff')
def momia(t,d,c):
    t.fig(d,'#efe6cf','#c4b795','#fffaf0')
    for n,y in enumerate((-14,-10.6,-7.4,-3,1,5)):t.p(d&(np.abs(t.Y-y-t.X*(.12 if n%2 else -.12))<.5),'#b3a37e')
    t.p(d&(np.abs(t.Y+9.4)<1.9)&(np.abs(t.X-.4)<8),'#3a3044');ojos(t,-9.4,w=1.2,h=1.3,c='#ffe066')
def cola_f(t):t.fig(curva(t,[(-6,17),(-13,19),(-17,16),(-20,18)],3.4,.9),'#eef2fb','#b9c4de')
def cola_d(t):t.fig(curva(t,[(-5,20),(-12,22),(-16,17),(-15,12)],1,.8)|t.el(-15,10,2.6,2.4),'#d8353f','#9c1f33')
def cola_m(t):t.fig(curva(t,[(-5,16),(-12,14),(-17,18),(-20,15)],1.3,1),'#efe6cf','#c4b795')
def fresa(t,d,c):
    t.fig(d,'#ee4358','#b52644','#ff7c86')
    for x,y in((-9,-8),(-5,-11.4),(-1,-8),(4,-11.6),(8,-8),(11,-4),(-12,-2),(-12.6,4),(12.6,2)):t.p(d&t.el(x,y,.7,1),'#ffe48a')
    h=np.zeros(d.shape,bool)
    for x,y in((-8,-14),(-4,-17),(1,-14.4),(5,-17),(9,-13.6)):h|=lin(t,0,-17,x,y,1.5)
    t.fig(h|lin(t,0,-17,1,-21,.8),'#5fb84a','#3a8436')
def pina(t,d,c):
    h=np.zeros(d.shape,bool)
    for x,y in((-6,-21),(-3,-24),(1,-26),(5,-24),(8,-20)):h|=lin(t,0,-15,x,y,1.3)
    t.fig(h,'#4fae52','#2f7a3e');t.fig(d,'#f6bf38','#cf8a22','#ffe077');t.p(d&((np.round(t.X+t.Y)%6==0)|(np.round(t.X-t.Y)%6==0))&(t.Y<8),'#cf8a22')
def pastel(t,d,c):
    t.fig(d,'#f7c6d9','#d995b4','#ffe6f0');ch=d&(t.Y<-7.5+1.5*np.sin(t.X*.9));t.p(ch,'#7a4630');t.p(ch&(t.Y<-14),'#955a3e')
    for x,y,k in((-8,-11,'#ffe066'),(-3,-13.4,'#7fd4f2'),(3,-11.4,'#ff8fb0'),(8,-11.6,'#9be06a'),(-11,-7.8,'#ff8fb0')):t.p(ch&lin(t,x,y,x+1.4,y+.6,.6),k)
    t.fig(t.el(0,-18.4,2.8,2.6),'#e6313f','#a81c34');t.p(t.el(-.8,-19.2,.7,.6),'#ffffff')
def sandia(t,d,c):
    t.fig(d,'#3f9b4b','#28703a','#6cc06a')
    for x in(-12,-7,-2,3.4,8.6,13):t.p(d&(np.abs(t.X-x-np.sin(t.Y*.9)*.9)<1)&(t.Y<8),'#1f5a30')
    t.fig(curva(t,[(0,-16),(2,-19),(5,-19)],.9,.7),'#5a8a3a')
def hoja(t):
    for k in(-1,1):t.fig(t.el(k*13,12,5,2.6),'#5fb84a','#3a8436')
def nube(t,d,c):
    m=d.copy()
    for x,y,r in((-13,-7,5),(-8,-14,6),(1,-16,6.4),(9,-13,6),(14,-6,5),(-15,2,4.4),(15,3,4)):m|=t.el(x,y,r,r)
    t.fig(m,'#f2f7ff','#b7cdeb','#ffffff');ojos(t,-9.6,w=1.2,h=1.4);t.p((np.abs(t.X-.4)<1.6)&(np.abs(t.Y+7.4)<.5),OL)
    for k in(-1,1):t.p(t.el(.4+k*7,-7.6,1.5,.8),'#f7a8b8')
def sol(t,d,c):
    r=np.zeros(d.shape,bool)
    for q in range(12):
        g=np.pi*2*q/12;r|=lin(t,np.cos(g)*13,-2+np.sin(g)*12,np.cos(g)*20,-2+np.sin(g)*19,1.6)
    r&=t.Y<8;t.fig(r,'#ff9d2e','#e0741c');t.fig(d,'#ffd23f','#eca22a','#fff09a');ojos(t,-9.8,w=1.2,h=1.5);t.p((np.abs(t.X-.4)<1.8)&(np.abs(t.Y+7.2)<.5),OL)
def luna(t,d,c):
    t.fig(d,'#3a3f86','#262a5e','#5a60b0')
    for x,y in((-10,-6),(-5,-12.6),(6,-13),(11,-6),(-13,3),(13,3)):t.p(d&(t.el(x,y,.6,1.5)|t.el(x,y,1.5,.6)),'#ffe98a')
    t.fig(t.el(1,-19,5,5)&~t.el(3.4,-20.4,4.2,4.2),'#ffe98a','#e0b84a')
def estre(t,d,c):
    t.fig(d,'#8fd8f2','#5aa6d6','#d4f4ff');g=np.arctan2(t.X-1,-(t.Y+18));r=np.hypot(t.X-1,t.Y+18);k=np.cos((g*5)%(2*np.pi));t.fig(r<5+1.9*k,'#ffe066','#e6a92e')
    for x,y in((-8,-9),(-3,-12),(7,-10)):t.p(d&t.el(x,y,1,1),'#ffffff')
def cola_n(t):
    for x,y,r in((-13,18,3.4),(-17,20,2.6),(-9,20,3)):t.fig(t.el(x,y,r,r),'#f2f7ff','#b7cdeb')
def cola_e(t):t.fig(curva(t,[(-6,16),(-12,17),(-18,13),(-22,14)],2.6,.8),'#ffe066','#e6a92e')
sin=np.sin;abs_=np.abs
def cubre(t,d,f):return d&(t.Y<f)
def sonr(t,y=-7.4,w=1.8,c=OL):t.p((abs_(t.X-.4)<w)&(abs_(t.Y-y)<.5),c);t.p(((abs_(t.X-.4-w)<.6)|(abs_(t.X-.4+w)<.6))&(abs_(t.Y-y+.8)<.6),c)
def chap(t,y=-8,c='#f7a8b8'):
    for k in(-1,1):t.p(t.el(.4+k*7.4,y,1.5,.8),c)
def cari(t,y=-10,c=OL):ojos(t,y,w=1.1,h=1.4,c=c);sonr(t,y+2.6,1.4,c)
def tallo(t,x=1,c='#7a5230',h=4):t.fig(lin(t,0,-15,x,-16-h,.9),c)
def hojita(t,x,y,k=1,c='#5fb84a',s='#3a8436'):t.fig(t.el(x,y,4,1.9)|t.el(x+k*2,y-.8,2.4,1.4),c,s)
def liso_(b,s,l,extra=None):
    def f(t,d,c):t.fig(d,b,s,l);extra(t,d) if extra else 0
    return f
def pts(t,d,P,c,rx=.7,ry=.9):
    for x,y in P:t.p(d&t.el(x,y,rx,ry),c)
MOT=((-9,-8),(-5,-11.6),(-1,-8.4),(4,-12),(8,-8),(12,-4),(-12.6,-1),(-12.6,5),(12.8,3))
def alas(c,s,w=6,h=7):
    def f(t):
        for k in(-1,1):t.fig((t.el(k*13,12,w,h)&(t.Y<13+abs_(t.X-k*13)*.0+sin(t.X*1.6)*1.4+3)),c,s)
    return f
def hojas(t):
    for k in(-1,1):t.fig(t.el(k*12,14,6,2.6)|t.el(k*15,12.6,3,1.8),'#5fb84a','#3a8436')
def cola(P,c,s,a=2,b=.8,punta=None):
    def f(t):
        m=curva(t,P,a,b);t.fig(m,c,s);punta(t) if punta else 0
    return f
# ---------- frutas y postres
def dona(t,d):
    g=d&(t.Y<-1+1.6*sin(t.X*.8));t.p(g,'#f58fb5');t.p(g&(t.Y<-13),'#ffb8d2')
    for x,y,k in((-9,-8,'#ffe066'),(-4,-12.6,'#7fd4f2'),(2,-9,'#fff'+'fff'),(7,-12,'#9be06a'),(11,-6,'#ffe066'),(-12,-3,'#ffffff')):t.p(g&lin(t,x,y,x+1.6,y+.8,.6),k)
def galle(t,d):
    for x,y,r in((-9,-7,1.8),(-3,-12,2),(4,-8.4,1.6),(9,-11,1.7),(12,-1,1.6),(-12.6,2,1.6)):t.p(d&t.el(x,y,r,r*.9),'#5a3420')
    cari(t,-9.6) if 0 else 0
def hotc(t,d):
    for y in(-8.4,-3,2.6):t.p(d&(abs_(t.Y-y)<.7),'#b8702a')
    g=d&(t.Y<-11.4+1.8*sin(t.X*.8+1));t.p(g,'#a84e18');t.p(d&(abs_(t.X+7)<1.4)&(t.Y<-3),'#a84e18');t.p(d&(abs_(t.X-9)<1.3)&(t.Y<-6),'#a84e18');t.fig((abs_(t.X)<3.4)&(abs_(t.Y+17)<2),'#ffe98a','#e8c04a')
def mango(t,d):t.p(d&(t.X>3)&(t.Y<0)&(t.X+t.Y*.0>3+abs_(t.Y+6)*.4),'#ff8a3c');tallo(t,2,h=3);hojita(t,-4,-18,-1)
def manz(t,d):tallo(t,1.4,h=4);hojita(t,6,-18.6);t.p(d&t.el(8,-10,1.4,2.6),'#ffb0a8')
def pitah(t,d):
    for x,y in((-10,-9),(-4,-14),(3,-13),(9,-9),(13,-2),(-13,0)):t.fig(t.el(x,y,1.6,3.2)&(t.Y<y+2),'#7bd05a','#4a9a3c')
def mochi(t,d):t.fig(t.el(0,-14.6,9,2.8)|t.el(8,-12.6,4,2),'#7aa84a','#54803a');t.p(t.el(0,-14.6,8,.5),'#54803a');chap(t,-7.4,'#f07a9a');ojos(t,-9,w=.9,h=1.1)
def aguac(t,d,c):
    m=d|t.el(-.4,-12,9,8);t.fig(m,'#4e7a34','#355a24','#6e9c48');p=(t.el(-.2,-2,13,12.4)|t.el(-.2,-11,7,7))&m&(t.Y<8);t.p(p,'#a8cc52');q=(t.el(-.2,-2,11.8,11.2)|t.el(-.2,-10.6,5.8,6))&p;t.p(q,'#e4ee9c');t.p(q&(t.X<-7),'#cede7c')
    t.fig(t.el(.4,-11,3.6,3.6),'#9a5e34','#6c3c1e','#c88a58');t.p(t.el(1.6,-12.4,.9,.9),'#f0c498')
def aguA(t):
    t.fig(t.el(-13,14,4.6,5),'#8a5a30','#5e3a1e')
def durazn(t,d):t.p(d&(abs_(t.X-1.4-sin(t.Y*.25))<.5)&(t.Y<-6),'#d86a4a');chap(t,-7.6,'#ff7a70');tallo(t,1,h=2);hojita(t,6,-17.6)
def algod(t,d,c):
    m=d.copy()
    for x,y,r in((-12,-8,5.4),(-6,-15,6),(3,-17,6.4),(10,-12,6),(14,-4,5),(-15,1,4.4),(15,3,4)):m|=t.el(x,y,r,r)
    t.fig(m,'#ffb3d6','#e07fb0','#ffe0f0');t.p(m&(t.X+t.Y*.5>4),'#a8dcff');t.p(m&(t.X+t.Y*.5>14),'#7fbfee');t.p(m&(t.Y<-19)&(t.X<4),'#ffe0f0');cari(t,-9.6)
def uva(t,d,c):
    m=d.copy();P=[(x,y) for y in(-13,-8,-3,2) for x in((-9,-3,3,9) if y in(-13,-3) else(-12,-6,0,6,12))]
    t.fig(m,'#7a3fa8','#54287a')
    for x,y in P:t.fig(t.el(x,y,3,2.8),'#8f55c4','#6a35a0');t.p(t.el(x+.8,y-1,.8,.8),'#d8b0ff')
    tallo(t,0,h=3);hojita(t,5,-17.6)
def coco(t,d):
    for x in range(-14,16,3):t.p(d&(abs_(t.X-x-sin(t.Y*1.3)*.6)<.45),'#5e3c24')
    for x,y in((-4,-10),(4,-10),(.4,-6.8)):t.p(t.el(x,y,1.3,1.4),'#2e1c12')
def coA(t):
    for k in(-1,1):t.fig(curva(t,[(k*6,16),(k*13,11),(k*18,14)],2,.8),'#5fb84a','#3a8436')
def limon(t,d):t.fig(t.el(0,-17,2.6,2.2),'#ffe94a','#d8b82a');hojita(t,6,-17);pts(t,d,MOT,'#e0c030',.5,.5)
def plat(t,d,c):
    m=t.el(1,-17,6.6,9)&(t.Y<-9);t.fig(m,'#fff3cc','#e4cc90','#ffffff');t.p(m&t.el(2.6,-25,2,1.2),'#a87a4a');t.p(m&((abs_(t.X+1)<.5)|(abs_(t.X-4)<.5))&(t.Y>-22),'#ecd8a0')
    t.fig(d&(t.Y>-12.6+abs_(((t.X+20)%8)-4)*1.3),'#ffd93a','#d8a424','#fff08a')
    for k in(-1,1):t.fig(curva(t,[(k*7,-11),(k*14,-13),(k*19,-9),(k*21,-3)],3.2,1),'#ffd93a','#d8a424','#fff08a');t.p(curva(t,[(k*8,-12),(k*14,-14),(k*18.6,-10)],.9,.7),'#fff3cc');t.p(t.el(k*21,-2.4,1,1),'#6a4a1c')
    for x in(-9,-2,5,11):t.p(d&(abs_(t.X-x)<.45)&(t.Y>-7),'#d8a424')
def plA(t):
    for k in(-1,1):t.fig(curva(t,[(k*8,8),(k*14,11),(k*18,17)],3,1),'#ffd93a','#d8a424');t.p(t.el(k*18,17.4,1,1),'#6a4a1c')
def palet(t,d):
    t.p(d&(t.Y<-9.4),'#ff6a8a');t.p(d&(t.Y>=-9.4)&(t.Y<-2),'#ffd24a');t.p(d&(t.Y>=-2),'#5ac8e8');t.p(d&(t.X<-10)&(t.Y<-9.4),'#d8486a');t.p(d&(t.X>4)&(t.X<6)&(t.Y<-8),'#ffc0d0')
    t.fig((abs_(t.X)<2)&(t.Y>-23)&(t.Y<-16),'#e8c48a','#b8905a')
def cerez(t,d):t.fig(curva(t,[(0,-16),(2,-20),(7,-23)],.8,.8)|curva(t,[(7,-23),(12,-19),(14,-13)],.8,.8),'#5a8a3a');t.fig(t.el(15,-10,4,3.8),'#d8263e','#961a30');t.p(t.el(16.4,-11.4,.9,.9),'#ffb0b8');hojita(t,3.6,-23.4,-1);t.p(d&t.el(8,-10,1.4,2.4),'#ff9aa6')
def melon(t,d):
    t.p(d&(((np.round(t.X*1.0+sin(t.Y))%5)==0)|((np.round(t.Y+sin(t.X))%5)==0)),'#d8ecb0');tallo(t,1.6,'#6a8a3a',3)
def naran(t,d):pts(t,d,MOT,'#e07a1c',.5,.5);hojita(t,4,-17);t.p(t.el(0,-16.4,1.2,.9),'#3a8436')
def macar(t,d,c):
    P=('#8fe0c4','#5cb092','#ccf8e6');m=(t.el(-.4,-5,17,12.6)&(t.Y<-5.4));t.fig(m,*P)
    on=(t.Y>=-5.4)&(t.Y<-3)&(abs_(t.X+.4)<17.6)&((np.round(t.X)%2==0)|(t.Y<-4));t.fig(on,'#6cc4a4');t.fig((t.Y>=-2.6)&(t.Y<1.4)&(abs_(t.X+.4)<16),'#fff0dc','#e4c8a4');t.p((t.Y>=-2.6)&(t.Y<-1.6)&(abs_(t.X+.4)<16),'#ffffff')
    on=(t.Y>=1.4)&(t.Y<3.6)&(abs_(t.X+.4)<17.6)&((np.round(t.X)%2==1)|(t.Y>2.6));t.fig(on,'#6cc4a4');t.fig((t.Y>=3.6)&(t.Y<9)&(abs_(t.X+.4)<17-(t.Y-3.6)*.5),*P)
    x,y=5,-19.6;t.fig(t.el(x,y+1,5.4,2)&(t.Y>y+.6),'#ff9ac0','#d86a96');t.fig((abs_(t.Y-y)<.9)&(abs_(t.X-x)<5),'#fff0dc');t.fig(t.el(x,y-.6,5.4,3)&(t.Y<y-.6),'#ff9ac0','#d86a96','#ffd0e2')
def kiwi(t,d):
    t.p(t.el(.4,-9.4,8,5),'#a8d84a');t.p(t.el(.4,-9.4,2.6,1.7),'#f4f8d8')
    for q in range(9):g=q*2*np.pi/9;t.p(t.el(.4+np.cos(g)*4.8,-9.4+sin(g)*3,.6,.6),'#2e3a1a')
def helad(t,d,c):
    m=d|t.el(0,-14,10,6)|t.el(1,-19,6,4.4);t.fig(m,'#fff4dc','#d8c49a','#ffffff');t.p(m&(t.Y<-11+1.8*sin(t.X*.9)),'#a8dcf8');t.p(m&(t.Y<-19),'#d8f2ff');t.fig(t.el(1,-24,2.2,2.2),'#e6313f','#a81c34')
    for x,y in((-6,-14),(4,-16),(8,-13)):t.p(m&lin(t,x,y,x+1,y+1,.5),'#ff8fb0')
def heA(t):t.fig((abs_(t.X+13)<5-(t.Y-8)*.45)&(t.Y>8)&(t.Y<19),'#e0a85a','#b07c36')
def arand(t,d):
    h=np.zeros(d.shape,bool)
    for q in range(5):g=-np.pi/2+(q-2)*.62;h|=lin(t,0,-14.5,np.cos(g)*7,-14.5+sin(g)*5.4,1.2)
    t.fig(h,'#34458f','#26346e');t.p(d&t.el(8,-9,1.6,2.4),'#b8c8ff')
def gelat(t,d):
    for x in(-10,-5,0,5,10):t.p(d&(abs_(t.X-x)<.5),'#b06ae0')
    t.fig(t.el(0,-17,5,2.6)|t.el(1,-20,2.4,2),'#ffffff','#d8d0ea');t.fig(t.el(2,-23,1.8,1.8),'#e6313f','#a81c34');cari(t,-9.6)
def pastel2(t,d,c):pastel(t,d,c)
FR=dict(
 merengue=('Pastelito',pastel,None,('#a8587e','#d995b4','#f7c6d9','#fff0f6')),
 hogaza=('Dona',liso_('#e8b06a','#b87a3a','#ffd49a',dona),None,('#b04a7a','#e07aa6','#ffb0cc','#ffe2ee')),
 moka=('Galleta',liso_('#d89a56','#a86a30','#f4c484',galle),None,('#6a3c20','#a86a30','#d89a56','#f4c484')),
 miel=('Hotcakes',liso_('#eab060','#b8702a','#ffd898',hotc),None,('#8a4418','#c47a30','#eab060','#ffe2a8')),
 zumbi=('Mango',liso_('#ffb52e','#e07e1e','#ffd96a',mango),hojas,('#b0521a','#e8862a','#ffb52e','#ffe08a')),
 carmin=('Manzana',liso_('#e23a3e','#a8202e','#ff7468',manz),hojas,('#7a1426','#b8242e','#e8484a','#ffb0a8')),
 mei=('Pitahaya',liso_('#f0408a','#b82468','#ff86b4',pitah),hojas,('#8a1a50','#c82e74','#f05a98','#ffc0da')),
 sakura=('Mochi',liso_('#ffc6d6','#e094ae','#ffe8f0',mochi),None,('#b85a7a','#e094ae','#ffc6d6','#fff0f5')),
 hiedra=('Aguacate',aguac,None,('#4a6e22','#7aa83c','#b4d46a','#eaf4b0')),
 flora=('Fresa',fresa,hojas,('#8a1a36','#c42e48','#f05a68','#ffc0c0')),
 girasol=('Durazno',liso_('#ffb088','#e0805a','#ffd4b4',durazn),hojas,('#b8583c','#e88a62','#ffb890','#ffe6d2')),
 ola=('Piña',pina,None,('#9a5c18','#cf8a22','#f6bf38','#ffe88e')),
 chilena=('Sandía',sandia,None,('#a32440','#d63a52','#f26272','#ffc0c0')),
 confeti=('Algodón',algod,None,('#c8609a','#f090c0','#ffc0dc','#c8ecff')),
 disco=('Uva',uva,hojas,('#4a2470','#7038a0','#9a62cc','#dcb8ff')),
 tala=('Coco',liso_('#8a5c38','#5e3c24','#b08458',coco),coA,('#7a5a3c','#c0a888','#f0e6d4','#ffffff')),
 anzuelo=('Limón',liso_('#f8e04a','#d0ae26','#fff69a',limon),hojas,('#a88a1a','#d8b82a','#f8e04a','#fffab8')),
 faro=('Plátano',plat,plA,('#a87a1a','#e0b02e','#ffdc4a','#fff4b0')),
 paleta=('Paleta',liso_('#ff6a8a','#d8486a','#ffc0d0',palet),None,('#2a8ab0','#5ac8e8','#ffd86a','#ffc0d0')),
 curita=('Cereza',liso_('#d8263e','#961a30','#f4606e',cerez),None,('#7a1428','#b42038','#e24a5c','#ffb8c0')),
 mariposa=('Melón',liso_('#a8d078','#78a850','#cce8a0',melon),hojas,('#c86a3a','#f0985a','#ffc08a','#ffe8cc')),
 clic=('Naranja',liso_('#ff9a2e','#dc6e18','#ffc46a',naran),None,('#a8500e','#e07a1c','#ffa446','#ffdca8')),
 aguja=('Macarrón',macar,None,('#4a9a7c','#7cc6a8','#b0ecd4','#eafff6')),
 pixie=('Kiwi',liso_('#9a7440','#6e4e28','#bc985e',kiwi),None,('#5a7a24','#86b03a','#b0dc5a','#e8f8b0')),
 patina=('Helado',helad,heA,('#5a9ac8','#8cc8ec','#c4e8fc','#ffffff')),
 nova=('Arándano',liso_('#5468c8','#38489a','#8a9cf0',arand),None,('#2c3a80','#4a5cb4','#7a8ce0','#ccd6ff')),
 estela=('Gelatina',liso_('#c88af0','#9a5acc','#e8c0ff',gelat),None,('#6a3a9a','#9a5acc','#cc94f4','#f0d8ff')))
# ---------- monstruitos
def esqu(t,d,c):
    t.fig(d,'#f4f0e4','#c4bca4','#ffffff')
    for k in(-1,1):t.p(t.el(.4+k*4.6,-10.4,2.4,2.4),OL);t.p(t.el(.4+k*4.6,-10.4,.7,.7),'#ff5a4a')
    t.p(t.el(.4,-7.6,.8,.9),OL);t.fig(t.Y*0+1>0&d&(t.Y<-13)&(t.Y>-30) if 0 else d&(t.Y<-13.2),'#c8303c','#8e1e30');t.p(d&(t.Y<-13)&((np.round(t.X)%5)==0)&((np.round(t.Y)%3)==0),'#ffffff');t.fig(t.el(-15.4,-9,3,1.8)|t.el(-15,-6.6,1.8,2.8),'#c8303c','#8e1e30')
def espan(t,d,c):
    t.fig(d,'#e4c27a','#b08c44','#f8e0a4');t.p(d&(np.round(t.X-t.Y*.4)%4==0),'#c8a254')
    t.fig(t.el(0,-12.4,19,2.6),'#7a5230','#553618');t.fig(((abs_(t.X-(t.Y+12)*-.12)<(t.Y+26)*.62))&(t.Y>-25)&(t.Y<-12.6),'#8e623a','#5e3e20');t.p((abs_(t.Y+13.8)<.9)&(abs_(t.X)<7.6),'#c8303c')
    for k in(-1,1):
        for z in(-1,1):t.p(lin(t,.4+k*4.6-1.4,-8.4-1.4*z,.4+k*4.6+1.4,-8.4+1.4*z,.5),OL)
def medus(t,d,c):
    m=[]
    for P in([(-9,-10),(-15,-13),(-14,-18),(-18,-20)],[(-4,-14),(-7,-19),(-3,-22),(-6,-25)],[(3,-14),(3,-20),(7,-22),(6,-26)],[(9,-11),(14,-14),(13,-19),(17,-21)]):
        t.fig(curva(t,P,1.9,1.5)|t.el(*P[-1],2.2,1.7),'#5cb870','#38824c');x,y=P[-1];t.p(t.el(x-.8,y,.5,.5)|t.el(x+.8,y,.5,.5),'#ffe14a')
    t.fig(d,'#6cc880','#3e8e54','#a4ecac');pts(t,d,MOT,'#3e8e54',1,.7);t.p(d&(abs_(t.Y+7)<1)&(abs_(t.X)<12),'#ffd45a')
def garg(t,d,c):
    for k in(-1,1):t.fig(curva(t,[(k*9,-12),(k*14,-15),(k*13,-20)],2.4,1),'#5c6474','#3e4454')
    t.fig(d,'#8c94a6','#5c6474','#b8c0d0');t.p(d&((lin(t,8,-14,10,-9,.4))|lin(t,10,-9,8,-6,.4)|lin(t,-10,-4,-12,0,.4)),'#4a5060');ojos(t,-9.8,w=1.7,h=1,c='#ffb43c');[t.p(t.el(k*2.4,-7,.7,1.1),'#ffffff') for k in(-1,1)]
def cicl(t,d,c):
    t.fig(t.el(0,-17,1.8,3),'#f0e0b8','#c0a878');t.fig(d,'#6a9ae0','#4470b0','#a4c8f8');t.fig(t.el(.4,-10,5.4,3.8),'#ffffff','#d0dcf0');t.p(t.el(1,-9.8,2.4,2.8),'#7a3ac0');t.p(t.el(1,-9.8,1.1,1.6),OL);t.p(t.el(2,-11,.7,.7),'#ffffff');pts(t,d,((-11,-6),(11,-6),(13,0),(-13,1)),'#4470b0',1.2,.9)
def minot(t,d,c):
    for k in(-1,1):t.fig(curva(t,[(k*12,-9),(k*18,-11),(k*20,-17)],2.6,1),'#f4e8c8','#c4b084');t.fig(t.el(k*15.6,-5,3.4,1.7),'#8a5634','#5e3820')
    t.fig(d,'#9a6238','#6a4022','#c48a58');t.p(t.el(.4,-7.6,4.6,2.4),'#e8b890');[t.p(t.el(.4+k*1.8,-7.6,.7,.8),OL) for k in(-1,1)];ojos(t,-11.4,w=1.1,h=1.3);t.p(d&t.el(0,-15,4,2),'#5a3418')
def marci(t,d,c):
    for k in(-1,1):t.fig(curva(t,[(k*5,-14),(k*8,-20)],.7,.7),'#58b04a');t.fig(t.el(k*8.4,-22,2.2,2.2),'#ffe14a','#d8a82a')
    t.fig(d,'#8ce06a','#54a844','#c4f8a0')
    for k in(-1,1):t.p((((t.X-.4-k*5)*.9+k*(t.Y+10)*.7)/3.6)**2+(((t.Y+10)*.9-k*(t.X-.4-k*5)*.5)/2.1)**2<1,OL);t.p(t.el(.4+k*5+1,-11,.7,.7),'#ffffff')
def bruj(t,d,c):
    t.fig(d,'#5a3a8c','#3c2464','#8462bc');t.fig(t.el(0,-9.4,20,3),'#46297a','#2e1a54','#6a48a4');P=curva(t,[(0,-13),(0,-20),(4,-25),(10,-25)],7,1);t.fig(P&(t.Y<-9.6),'#5a3a8c','#3c2464','#8462bc');t.p((abs_(t.Y+12)<1.3)&(abs_(t.X)<8),'#8ee05a');t.fig((abs_(t.X)<2)&(abs_(t.Y+12)<1.8)&~((abs_(t.X)<.9)&(abs_(t.Y+12)<.8)),'#ffe14a')
def pant(t,d,c):
    t.fig(curva(t,[(0,-13),(0,-22)],2.6,1)|t.el(2,-17,3,3.6)&(t.Y<-12),'#3c9c8c','#246a60')
    for k in(-1,1):t.fig(t.el(k*16,-3,4,5)&(np.round(t.Y)%3>0),'#3c9c8c','#246a60')
    t.fig(d,'#5a9c5e','#3a6e44','#8cc884');pts(t,d,MOT,'#3a6e44',1.1,.7);ojos(t,-10,w=2,h=1.8,c='#ffe14a');ojos(t,-10,w=.5,h=1.6)
    for x in(-12,-8,9,13):t.p(d&(abs_(t.X-x)<.6)&(t.Y<-4+x%3),'#2e5a34')
def zomb(t,d,c):
    t.fig(d,'#94bc7c','#648a54','#c0e0a4');t.p(d&t.el(8,-12,4.4,3),'#e88a9a');t.p(d&((abs_(t.X-8-sin(t.Y*2)*1.4)<.5)&(t.Y<-9)),'#b85068');t.p(t.el(-4,-9.6,2.4,2.4),'#ffffff');t.p(t.el(-3.6,-9.4,.8,.9),OL);t.p(t.el(4.6,-8.6,1.5,1.4),'#ffffff');t.p(t.el(4.8,-8.4,.6,.6),OL)
    for x in(-13,-11,-9):t.p(d&(abs_(t.X-x)<.4)&(abs_(t.Y+3)<1.6),'#3c5a34')
    t.p(d&(abs_(t.Y+3)<.4)&(t.X<-8),'#3c5a34')
def drag(t,d,c):
    for k in(-1,1):t.fig(curva(t,[(k*8,-13),(k*12,-18),(k*11,-23)],2.2,.8),'#ffe6a8','#caa45a')
    for x,y in((0,-17),(-4,-16)):t.fig(t.el(x,y,1.8,2.6),'#ffb43c','#d88022')
    t.fig(d,'#4a8ce0','#2e60a8','#8cc0ff');pts(t,d,MOT,'#2e60a8',1.2,.8);ojos(t,-10,w=1.2,h=1.8,c='#ffe14a');ojos(t,-10,w=.4,h=1.6)
def fatuo(t,d,c):
    m=d.copy()
    for P in([(-9,-9),(-12,-16),(-9,-21)],[(0,-13),(1,-21),(6,-27)],[(9,-9),(13,-14),(12,-19)]):m|=curva(t,P,5,1)
    t.fig(m,'#ffc83c','#f08a24','#fff2a0');t.p(m&(t.Y<-14)&~t.el(0,-9,11,8),'#ff9a2e');cari(t,-9.6)
def parca(t,d,c):
    t.fig(d|curva(t,[(0,-13),(4,-18),(10,-20)],5,1),'#3a3450','#231f36','#5c5480');t.p(d&(abs_(((t.X-.6)/12)**2+((t.Y-3)/11.6)**2-1)<.14)&(t.Y<2),'#8a6ae0');t.fig(t.el(.4,-10.4,3.4,3),'#f4f0e4','#c4bca4');[t.p(t.el(.4+k*1.5,-10.6,.9,1),OL) for k in(-1,1)]
def guada(t):t.fig(lin(t,-15,22,-15,-2,.8),'#7a5230');t.fig(curva(t,[(-15,-2),(-20,-1),(-24,4)],1.8,.7),'#c8d4e8','#8896b0')
def mimi(t,d,c):
    t.fig(d,'#a8683a','#74421f','#d0925a')
    for y in(-10.4,-4):t.p(d&(abs_(t.Y-y)<.4),'#6a3a1c')
    for x in(-11,11):t.p(d&(abs_(t.X-x)<1.3),'#ffc83c')
    t.p(d&(abs_(((t.X-.6)/11.4)**2+((t.Y-3)/11)**2-1)<.13)&(t.Y<4),'#ffc83c');t.fig((abs_(t.X-.4)<2.2)&(abs_(t.Y+9)<2.2),'#ffe070','#d89a2a');t.p(t.el(.4,-9.2,.7,1),OL);[t.p(t.el(.4+k*6.4,-9.4,1.5,1.7),'#ff4a5a') for k in(-1,1)]
def vamp(t,d,c):
    for k in(-1,1):t.fig((k*t.X>13)&(k*t.X<22)&(abs_(t.Y+3+(k*t.X-13)*.75)<(22-k*t.X)*.36),'#e0c8e0','#a88cac');t.fig((k*t.X>8)&(k*t.X<20)&(t.Y>4)&(t.Y<13)&(k*t.X<11+(13-t.Y)*1.05),'#c8283e','#8e1a34')
    t.fig(d,'#e4d0e8','#a88cac','#fff4ff');t.p(d&((t.Y<-9.6)&(abs_(t.X)>abs_(t.Y+9)*.0+(t.Y+16)*1.0)|(t.Y<-12.6)),'#2a2238');t.p(d&(abs_(t.X)<(-6.4-t.Y)*.5)&(t.Y>-13)&(t.Y<-6),'#2a2238')
    for k in(-1,1):t.p(t.el(.4+k*6,-7.4,1.2,1.1),'#d8263e')
def capA(c1,c2):
    def f(t):
        for k in(-1,1):t.fig((k*t.X>5)&(k*t.X<9+(t.Y-7)*.55)&(t.Y>6)&(t.Y<21+sin(t.X*1.4)*1.2),c1,c2)
    return f
def robo(t,d,c):
    t.fig(lin(t,0,-14,0,-20,.7),'#8896a8');t.fig(t.el(0,-22,2,2),'#ff4a4a','#a82030')
    for k in(-1,1):t.fig((abs_(t.X-k*16.4)<1.8)&(abs_(t.Y-0)<4),'#ff9a2e','#c86a18')
    t.fig(d,'#a8b4c4','#6e7c90','#dce4f0');t.p((abs_(t.X-.4)<9)&(abs_(t.Y+9.6)<2.6)&d,'#20283a');ojos(t,-9.6,dx=4,w=1.8,h=1.3,c='#4af0ff');pts(t,d,((-12,-4),(12.4,-4),(-13,4),(13,4),(0,-14)),'#6e7c90',.7,.7)
def slime(t,d,c):
    m=d.copy()
    for x,y in((-13,9),(-9,11),(12,10),(8,8)):m|=t.el(x,y,1.8,3)
    m|=t.el(2,-17,3,3);t.fig(m,'#a45ae0','#7036a8','#d8a0ff');t.p(m&t.el(8,-11,2,1.4),'#f0d8ff');t.p(m&t.el(-11,-3,1.2,1.2),'#d8a0ff');cari(t,-9.6)
def yeti(t,d,c):
    m=d.copy()
    for q in range(-14,16,3):m|=t.el(q,-abs(1-(q/15)**2)**.5*14.6-2,1.6,2.4)
    for y in range(-6,9,3):m|=t.el(-15.6,y,2,1.4)|t.el(15,y,2,1.4)
    t.fig(m,'#e8f2fc','#a8c0dc','#ffffff');t.p(t.el(.4,-9,7.4,3.6),'#8cb4e0');ojos(t,-9.6,w=1.1,h=1.4);[t.p(t.el(.4+k*2.4,-6.6,.7,1.2),'#ffffff') for k in(-1,1)]
def grem(t,d,c):
    for k in(-1,1):t.fig((k*t.X>12)&(k*t.X<22.5)&(abs_(t.Y+4+(k*t.X-12)*.3)<(23.4-k*t.X)*.46),'#6cb450','#437c30');t.p((k*t.X>14)&(k*t.X<20)&(abs_(t.Y+4+(k*t.X-12)*.3)<(20.6-k*t.X)*.26),'#e89aa0')
    t.fig(d,'#7cc45c','#4a8a38','#b0ec8c');ojos(t,-9.8,dx=4.8,w=2.4,h=2,c='#ffe14a');ojos(t,-9.8,dx=4.4,w=.9,h=1.2);sonr(t,-6.8,2.2)
def krak(t,d,c):
    m=d|t.el(0,-12,12,9);t.fig(m,'#e0567a','#a8345a','#ff94ac');pts(t,m,((-6,-17),(5,-18),(10,-12)),'#ffb8c8',1.2,1);ojos(t,-10,w=1.9,h=1.9,c='#ffffff');ojos(t,-9.8,w=.9,h=1.1)
def krA(t):
    for P in([(-6,14),(-14,15),(-18,20),(-22,17)],[(6,14),(14,15),(18,20),(22,17)],[(-6,18),(-12,21),(-15,24)],[(6,18),(12,21),(15,24)]):t.fig(curva(t,P,2.4,1),'#e0567a','#a8345a')
def paya(t,d,c):
    for k in(-1,1):
        m=np.zeros(d.shape,bool)
        for x,y,r in((15,-6,4),(18,-10,3.6),(18,-2,3.4),(14,-11,3)):m|=t.el(k*x,y,r,r)
        t.fig(m,'#ff8a2e','#d05a18','#ffb86a')
    t.fig(d,'#fbf4f0','#d0c0c4','#ffffff');[t.p((abs_(t.X-.4-k*5)<1.7-abs_(t.Y+10)*.45)&(abs_(t.Y+10)<3.4),'#5a8ae8') for k in(-1,1)];ojos(t,-10,dx=5,w=.8,h=1);t.fig(t.el(.4,-7.6,1.8,1.7),'#ee2e42','#a81c30');t.fig((abs_(t.X)<(t.Y+27)*.42)&(t.Y>-26)&(t.Y<-15.6),'#c83ca0','#8a2470');t.p(t.el(-1,-18,.9,.9)|t.el(1,-22,.7,.7),'#ffe14a')
def lava(t,d,c):
    m=d.copy()
    for x,y in((-9,-14),(-3,-17),(4,-17),(10,-13)):m|=t.el(x,y,3,2.6)
    t.fig(m,'#4e4450','#322a36','#746878')
    for P in([(-13,-3),(-9,-7),(-10,-12)],[(-3,-16),(-1,-12),(-5,-9)],[(4,-7),(7,-11),(5,-16)],[(13,0),(11,-5),(14,-8)]):t.p(m&curva(t,P,.8,.6),'#ff7a1e');t.p(m&curva(t,P,.3,.3),'#ffe14a')
def frank(t,d,c):
    for k in(-1,1):t.fig((abs_(t.X-k*17)<2)&(abs_(t.Y+1)<1.3)|(abs_(t.X-k*19)<.9)&(abs_(t.Y+1)<2.4),'#b0bccc','#74829a')
    m=d|(abs_(t.X)<13)&(t.Y>-17.4)&(t.Y<-5);t.fig(m,'#7ab87a','#4c824e','#a8e0a0');t.p(m&(t.Y<-12.6+(np.round(t.X/2)%2)*2.2),'#26202e');ojos(t,-8.6,w=1.3,h=1.4)
    t.p(m&lin(t,8,-10,12,-6,.4),'#2e4a30');[t.p(m&lin(t,x,y,x+1.6,y-1.6,.35),'#2e4a30') for x,y in((8,-8),(10,-6))]
cola_x=lambda c,s:cola([(-6,17),(-13,20),(-18,17),(-20,12)],c,s,2.6,.8)
MO=dict(
 claude=('Esqueleto pirata',esqu,None,('#5e1826','#9a2436','#d8404c','#fff4e0')),
 dakota=('Espantapájaros',espan,None,('#6e4a20','#a87e3c','#dcb468','#f8e4ac')),
 solenne=('Medusa',medus,cola_x('#5cb870','#38824c'),('#2e6a44','#4a9c60','#86d490','#e0ffd8')),
 aramis=('Gárgola',garg,alas('#6e7688','#4a5060'),('#444a5a','#6a7284','#98a2b6','#d4dcea')),
 lupa=('Cíclope',cicl,None,('#345890','#5484c8','#8cb4f0','#dcecff')),
 hoplita=('Minotauro',minot,cola_x('#9a6238','#6a4022'),('#5a3418','#8a5430','#bc8450','#f0ce9c')),
 cosmo=('Marciana',marci,None,('#3e8a34','#66b850','#a4e884','#e8ffd4')),
 morgana=('Calabaza',calab,None,('#8a3f14','#c4601a','#f08a24','#ffc868')),
 melodia=('Brujita',bruj,None,('#36205c','#5a3a8c','#8a68c4','#c8f090')),
 ancla=('Del pantano',pant,cola_x('#5a9c5e','#3a6e44'),('#2c5638','#46804e','#78b474','#d0ecb0')),
 bigotes=('Zombi',zomb,None,('#4e6c44','#7a9e68','#b0cc98','#eaf4d8')),
 estoque=('Momia',momia,cola_m,('#8f8160','#c4b795','#efe6cf','#fffaf0')),
 aurelia=('Dragona',drag,cola_x('#4a8ce0','#2e60a8'),('#264e8c','#3c78c8','#74aef0','#d0e8ff')),
 roxy=('Diablita',diab,cola_d,('#6b1226','#9c1f33','#d8353f','#f77a7e')),
 lumina=('Fuego fatuo',fatuo,None,('#b8561a','#f08a24','#ffc83c','#fff4b0')),
 cronia=('Parca',parca,guada,('#1e1a30','#342e4c','#5a5280','#a890f0')),
 tomo=('Cofre mímico',mimi,None,('#6a3a1c','#a0602e','#d0925a','#ffdc80')),
 vesper=('Vampirita',vamp,capA('#8e1a34','#5a1024'),('#2a1c30','#4a2c4c','#a02440','#f0a0b0')),
 dojo=('Fantasmita',fant,cola_f,('#8b98bd','#b9c4de','#dfe6f6','#ffffff')),
 cromo=('Robot',robo,None,('#4c586c','#7a889c','#b0bccc','#f0f6ff')),
 arcana=('Slime',slime,None,('#542a80','#8044bc','#b878ec','#f0d4ff')),
 flecha=('Yeti',yeti,None,('#6888ac','#98b8d8','#d0e2f4','#ffffff')),
 reloja=('Gremlin',grem,None,('#3a6a2c','#5c9a44','#94d070','#e0ffc0')),
 coral=('Kraken',krak,krA,('#86284a','#c04468','#f07c98','#ffd4dc')),
 circa=('Payasita',paya,None,('#7a2064','#b83c94','#f07cc4','#ffe88a')),
 brasa=('De lava',lava,None,('#3a3040','#5a4c5c','#c8501e','#ffb43c')),
 chispa=('Frankenstein',frank,None,('#3c6440','#5e9460','#94cc90','#e0f8d0')))
NOM=dict(claude='Claude',dakota='Dakota',solenne='Solenne',hiedra='Hiedra',aramis='Aramis',sakura='Sakura',pixie='Pixie',patina='Nieves',lupa='Victoria',hoplita='Helena',merengue='Dulce',cosmo='Cosmo',morgana='Morgana',nova='Nova',mei='Mei',carmin='Carmín',miel='Miel',melodia='Melodía',ancla='Marina',chilena='Daniela',ola='Kiara',tala='Tala',bigotes='Camila',zumbi='Melisa',estoque='Isabela',aurelia='Aurelia',roxy='Roxy',lumina='Lumina',cronia='Cronia',tomo='Minerva',vesper='Vesper',estela='Estela',faro='Alba',dojo='Akemi',disco='Paola',cromo='Nadia',arcana='Arcana',flecha='Diana',reloja='Ágata',paleta='Frida',coral='Coral',circa='Circa',brasa='Valeria',flora='Flora',confeti='Lola',girasol='Sofía',curita='Lucía',hogaza='Margarita',anzuelo='Nerea',moka='Moka',clic='Clara',aguja='Amelia',chispa='Renata',mariposa='Paloma')
FX=dict(merengue='Lluvia de cupcakes',hogaza='Donas que ruedan',moka='Chispas de chocolate',miel='Chorro de miel',zumbi='Mangazo jugoso',carmin='Manzanas que caen',mei='Pétalos rosas',sakura='Mochis que rebotan',hiedra='Hueso rodante',flora='Fresas al vuelo',girasol='Brisa de durazno',ola='Piñas que explotan',chilena='Escupe semillas',confeti='Nube de algodón',disco='Racimo de uvas',tala='Cocos que caen',anzuelo='Jugo de limón',faro='Bumerán de plátano',paleta='Paletas heladas',curita='Bombas de cereza',mariposa='Melón giratorio',clic='Gajos de naranja',aguja='Torre de macarrones',pixie='Rodajas de kiwi',patina='Bolas de helado',nova='Lluvia de arándanos',estela='Gelatina que tiembla',
claude='Huesos y cañonazo',dakota='Cuervos y paja',solenne='Mirada de piedra',aramis='Caen piedras',lupa='Rayo del ojo',hoplita='Embestida de cuernos',cosmo='Ovni con rayo',morgana='Calabazas de fuego',melodia='Pociones que burbujean',ancla='Burbujas de lodo',bigotes='Manos del suelo',estoque='Vendas que atrapan',aurelia='Fuego azul',roxy='Tridentes de fuego',lumina='Llamitas que persiguen',cronia='Tajo de guadaña',tomo='Mordida del cofre',vesper='Nube de murciélagos',dojo='Fantasmitas que asustan',cromo='Láser y tuercas',arcana='Salpicón de slime',flecha='Bolas de nieve',reloja='Engranes y travesuras',coral='Tentáculos del suelo',circa='Globos que truenan',brasa='Erupción de lava',chispa='Rayos de electricidad')

TODOS=dict(FR,**MO);CX,CY,CW,CH=160,160,320,340   # lienzo de capas: los ojos van en (CX,CY)
def capas(i):   # gorro, abertura de la cara, casco y pieza de atras, en px
    n,f,at,r=TODOS[i];t=T(CW,CH,CX,CY);dome=(t.el(-.4,-2,15.6,14.6))&(t.Y<7.6)|(t.Y>=2)&(t.Y<7.6)&(np.abs(t.X+.4)<15);cara=t.el(.6,3,10,9.6)&(t.Y>-5.6);f(t,dome,cara);b=T(CW,CH,CX,CY);at(b) if at else 0
    up=lambda g:np.repeat(np.repeat(g,U,0),U,1);G,c,d,B=up(t.a),up(cara),up(dome),up(b.a);ori='#28703a' if i=='chilena' else '#5cb092' if i=='aguja' else '#a8cc52' if i=='hiedra' else r[1]
    e=cv2.dilate(c.astype(np.uint8),np.ones((U*2+1,U*2+1),np.uint8))>0;yy=np.arange(CH)[:,None];q=d&~c&e&(yy<CY+30);G[q]=(*hx(ori),255);G[c]=0
    return dict(G=G,cara=c,dome=d,B=B,ropa=r)
