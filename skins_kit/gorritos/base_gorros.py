from PIL import Image,ImageDraw,ImageFont
import numpy as np,cv2,glob
E_=dict(moka=(72,65,92),dojo=(73,67,93),nova=(71,70,95),carmin=(67,73,97),hogaza=(73,74,95),brasa=(74,66,92),clic=(73,66,92))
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
def haz(i,tema):
    ex,ey,ch=E_[i];im=Image.open(f'/tmp/m_{i}.png').convert('RGBA');W,H=im.width+2*PX,im.height+PY+10;a=np.zeros((H,W,4),np.uint8);a[PY:PY+im.height,PX:PX+im.width]=np.array(im);cx,cy=ex+PX,ey+PY
    F=TEMAS[tema];yy,xx=np.mgrid[0:H,0:W]
    # ropa tenida
    hs=cv2.cvtColor(a[...,:3],cv2.COLOR_RGB2HSV).astype(float);h,s,v=hs[...,0]*2,hs[...,1]/255,hs[...,2]/255;L=(a[...,:3]@np.array([.3,.59,.11]))/255
    piel=(h>8)&(h<36)&(s>.12)&(s<.52)&(v>.78);m=(a[...,3]>0)&(yy>ch+PY+1)&(np.abs(xx-cx)<(46 if i!='carmin' else 52))&~piel&(L>.09)
    if i=='moka':m&=~((xx<cx-14)&(yy<ch+PY+40)&(L>.3))
    if i=='dojo':m&=~((xx<cx-36))
    val=L[m];lo,md,hi=np.percentile(val,[8,50,93]);lo=min(lo,md-.08);hi=max(hi,md+.12);R=np.array([hx(c) for c in(OL,)+F['ropa']],float);xp=[.03,lo,lo+(md-lo)*.6,md+(hi-md)*.2,hi]
    for q in range(3):a[...,q][m]=np.interp(L[m],xp,R[:,q])
    at=T(W,H,cx,cy);F['atras'](at) if F.get('atras') else 0
    t=T(W,H,cx,cy);dome=(t.el(-.4,-2,15.6,14.6))&(t.Y<7.6)|(t.Y>=2)&(t.Y<7.6)&(np.abs(t.X+.4)<15);cara=t.el(.6,3,10,9.6)&(t.Y>-5.6)
    F['capa'](t,dome,cara)
    up=lambda g:np.repeat(np.repeat(g,U,0),U,1)
    g=up(t.a);gh,gw=g.shape[:2];G=np.zeros((H,W,4),np.uint8);G[:gh,:gw]=g;c2=np.zeros((H,W),bool);k=up(cara);c2[:gh,:gw]=k;dm=np.zeros((H,W),bool);dm[:gh,:gw]=up(dome)
    a[(yy<cy+18)&~dm&~c2]=0
    o=np.zeros_like(a);b=np.zeros((H,W,4),np.uint8);q=up(at.a);b[:gh,:gw]=q;o[b[...,3]>0]=b[b[...,3]>0]
    z=a[...,3]>100;o[z]=a[z];o[...,3][z]=255
    z=(G[...,3]>0)&~c2;o[z]=G[z];z=c2&(a[...,3]<100)&dm;o[z]=(*hx(F['ropa'][0]),255)
    # orilla de la abertura
    r=dm&~c2&(cv2.dilate(c2.astype(np.uint8),np.ones((U*2+1,U*2+1),np.uint8))>0)&(yy<cy+30);o[r]=(*hx(F['orilla']),255)
    n,l,st,_=cv2.connectedComponentsWithStats((o[...,3]>0).astype(np.uint8),connectivity=8);z=st[:,4]<90;z[0]=False;o[z[l]]=0
    im=Image.fromarray(o);return im.crop(im.getbbox())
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
TEMAS=dict(
 fant=dict(capa=fant,atras=cola_f,ropa=('#8b98bd','#b9c4de','#dfe6f6','#ffffff'),orilla='#b9c4de'),
 calab=dict(capa=calab,ropa=('#8a3f14','#c4601a','#f08a24','#ffb04e'),orilla='#c4601a'),
 diab=dict(capa=diab,atras=cola_d,ropa=('#6b1226','#9c1f33','#d8353f','#f77a7e'),orilla='#9c1f33'),
 momia=dict(capa=momia,atras=cola_m,ropa=('#8f8160','#c4b795','#efe6cf','#fffaf0'),orilla='#c4b795'),
 fresa=dict(capa=fresa,ropa=('#8a1a36','#b52644','#ee4358','#ffa3a8'),orilla='#b52644'),
 pina=dict(capa=pina,ropa=('#9a5c18','#cf8a22','#f6bf38','#ffe88e'),orilla='#cf8a22'),
 pastel=dict(capa=pastel,ropa=('#a8587e','#d995b4','#f7c6d9','#fff0f6'),orilla='#d995b4'),
 sandia=dict(capa=sandia,ropa=('#a32440','#d63a52','#f26272','#ff9aa0'),orilla='#28703a'),
 nube=dict(capa=nube,atras=cola_n,ropa=('#7f9cc9','#b7cdeb','#e2edfb','#ffffff'),orilla='#b7cdeb'),
 sol=dict(capa=sol,ropa=('#b8641a','#ec9a2a','#ffd23f','#fff2a8'),orilla='#eca22a'),
 luna=dict(capa=luna,ropa=('#1c1f4c','#2e3274','#4a50a0','#8a90dc'),orilla='#262a5e'),
 estre=dict(capa=estre,atras=cola_e,ropa=('#3f7eb0','#5aa6d6','#8fd8f2','#e0f8ff'),orilla='#5aa6d6'))
fo=lambda s:ImageFont.truetype(glob.glob('/usr/share/fonts/**/DejaVuSans-Bold.ttf',recursive=True)[0],s)
L=[('1. Monstruitos',['fant','calab','diab','momia'],['Fantasmita','Calabaza','Diablita','Momia'],(108,92,150)),('2. Frutas y postres',['fresa','pina','pastel','sandia'],['Fresa','Piña','Pastelito','Sandía'],(214,110,130)),('3. El cielo',['nube','sol','luna','estre'],['Nube','Sol','Luna','Estrella'],(80,130,190))]
ids=['dojo','moka','carmin','nova'];W=1000;H=370;o=Image.new('RGB',(W,H*3),(150,190,160));d=ImageDraw.Draw(o)
for r,(t,q,n,c) in enumerate(L):
    d.rectangle([0,r*H,W,r*H+H],fill=(150,190,160) if r%2==0 else (138,178,148));d.rectangle([0,r*H,W,r*H+48],fill=c);d.text((18,r*H+24),t,font=fo(28),fill='white',anchor='lm')
    for k,(i,te) in enumerate(zip(ids,q)):
        im=haz(i,te);o.paste(im,(k*250+(250-im.width)//2,r*H+326-im.height),im);d.text((k*250+125,r*H+348),n[k],font=fo(22),fill=(20,26,36),anchor='mm')
o.save('/home/claude/temas_nuevos.png')
