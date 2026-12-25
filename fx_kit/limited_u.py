"""Ultis de pantalla completa de Freya (garra), Bridget (brigid), Lana, Astra y Aurora (ovillo): 260x300, 88 cuadros a 20 por segundo.
SZ=260,300 python3 limited_u.py garra brigid lana astra ovillo  -> game/px_<id>_u.webp . Los golpes caen en los mismos segundos que en pxUlt"""
import os;os.environ['SZ']='260,300'
from eng import *
import sys,random,math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"tajo.py")).read())
import sys,random,math
import numpy as np
line=lambda a,b,w:seg(a,b,1)[0]<w
pi=math.pi;sin,cos=math.sin,math.cos
rg=np.random.default_rng(5);ss=lambda k:(lambda q:q*q*(3-2*q))(cl(k))
def tile(sy,sx,h=256,w=256):
    a=rg.random((h,w));F=np.fft.fft2(a);fy=np.fft.fftfreq(h)[:,None];fx=np.fft.fftfreq(w)[None];a=np.fft.ifft2(F*np.exp(-2*pi**2*((fy*sy)**2+(fx*sx)**2))).real
    return np.argsort(np.argsort(a.ravel())).reshape(h,w)/(h*w)
TA=tile(9,5);TB=tile(4,3);TC=tile(3,14)
smp=lambda T,v,u:T[((v*256)%256).astype(int)%256,((u*256)%256).astype(int)%256]
def tono(im,m,v,pal,d=.9):
    n=len(pal);im[m]=np.array(pal,np.uint8)[np.clip(np.floor(v*n+(BAY-.47)*d),0,n-1).astype(int)][m]
def borde(im,m,c,n=1):
    b=m
    for _ in range(n):b=grow(b)
    im[b&~m]=c
def bola(im,x,y,R,pal,lin):
    if R<1:return
    m=np.hypot(X-x,Y-y);c=m<R;im[(m<R+1.3)&~c]=lin;tono(im,c,np.clip(.80-((X-x)*.42+(Y-y)*.8)/R*.44,0,.999),pal)
def onda(im,cx,cy,rx,ry,p,c1,c2,w=.10):
    if not 0<=p<1:return
    z=np.hypot((X-cx)/(rx*eo(p)+1),(Y-cy)/(ry*eo(p)+1));m=(abs(z-1)<w*(1-p)+.018)&((p<.55)|(NOI<1.5-p*1.3));im[grow(m)&~m]=c2;im[m]=c1
# ---------- Freya: torbellino de fuego
FL=[(96,14,14),(168,30,18),(226,74,24),(250,140,40),(255,208,84),(255,250,186)];FO=(58,8,14)
def fuego(im,cx,yb,rad,alto,t,k,giro=0,s=0):
    """llamarada que sube: rad(u)=medio ancho a la altura u; se abre en lenguas"""
    yb=yb-6+14*np.sqrt(np.clip(1-((X-cx)/(rad(0)*k*1.25+.1))**2,0,1));u=(yb-Y)/max(6,alto);ax=cx+np.sin(u*3.2-t*5+s)*9*u*k;r=rad(np.clip(u,0,1.3))*k+.01;nx=(X-ax)/r
    n=.66*smp(TB,Y/330+t*1.25+s,X/210+giro*t*.8+u*.5*(1 if giro else 0))+.34*smp(TA,Y/250+t*1.7,X/260-giro*t*.6+s)
    v=1.36-np.abs(nx)**2*.92-np.clip(u,0,2)**2*.78+(n-.5)*1.15;v=np.where(u<0,-1,v);m=v>.16
    im[grow(grow(m))&~m&(Y<=yb+1)]=FO;tono(im,m,np.clip((v-.16)*.80,0,.999),FL)
def garra(f):
    im=new();t=f/20;H4=(.45,.95,1.45,2.3);cx,yb=130,276
    k=ss((t-.12)/.9)*(1-ss((t-3.35)/.75));fin=t-2.3;bo=1+.30*ss(fin/.12)*(1-ss((fin-.35)/.6)) if fin>0 else 1
    arcs=[((cx,208,104,pi*1.05,-pi*.25,.34),FUE,34),((cx,150,112,-pi*.15,pi*1.15,.32),CARF,38),((cx,92,116,pi*1.1,-pi*.25,.32),FUE,40)]
    if k>.03:
        for q in(-1,1):fuego(im,cx+q*62*k,yb,lambda u:26*(1-u*.4),78*k*bo,t+q,k,0,3+q)
        fuego(im,cx,yb,lambda u:36+82*u**1.2,268*k*min(1.08,bo),t,k*min(1.12,bo),.55)
        for i in range(9):                                   # anillos de llama que lo envuelven
            u=((i/9+t*.55)%1);y=yb-240*k*u;r=(40+84*u**1.2)*k*bo;a=np.arctan2((Y-y)/.22,X-cx-sin(u*3.2-t*5)*9*u);d=abs(np.hypot(X-cx-sin(u*3.2-t*5)*9*u,(Y-y)/.22)-r);m=(d<(5*(1-u*.3)))&(Y>y-1)&(((a/TAU+t*1.6+i*.37)%1)<.42);im[grow(m)&~m]=FL[2];im[m]=FL[5]
    q=random.Random(4)
    for i in range(46):                                      # pavesas
        a,b,c=q.random(),q.uniform(.5,1.2),q.uniform(-1,1);u=(a+t*b)%1
        if k>.2:disc(im,cx+c*112*(.4+.6*u)+sin(t*6+i)*4,yb-u*270*k,2 if i%3 else 3,FL[5] if u<.4 else FL[3] if u<.75 else FL[1])
    for h,(G_,p,w) in zip(H4,arcs):tajo(im,('arc',)+G_,f-round(h*20)+2,17,p,w,int(h*9))
    if fin>=-.12:
        j=f-44;tajo(im,('line',208,4,58,290),j,24,FUE,86,8)
    if t>3.7:dissolve(im,(t-3.7)/.62)
    return im
# ---------- Bridget: lluvia de cortes y tajo final
VI=[(66,50,156),(118,100,214),(176,162,246),(224,216,255),(255,255,255)]
def brigid(f):
    im=new();t=f/20;c=(130,150);q=random.Random(11);H8=(.25,.4,.55,.7,.85,1,1.15,1.3)
    L=[(8,60,252,18),(250,120,6,170),(20,250,236,70),(246,262,24,110),(4,140,256,214),(214,8,60,292),(40,14,226,286),(2,196,258,120)]
    for i,h in enumerate(H8):
        j=f-round(h*20)+1;tajo(im,('line',)+L[i],j,20,VI,34+(i%3)*8,i+3,fle=12,chi=14)
        if 0<=j<9:
            x=q.uniform(60,200);y=q.uniform(60,240);glint(im,(L[i][0]+L[i][2])/2,(L[i][1]+L[i][3])/2,(30 if j<4 else 46-j*4),[VI[1],VI[3]])
    if 1.55<=t<2.25:                                          # silencio antes del remate: los cortes brillan como hilos
        p=(t-1.55)/.7
        for i,l in enumerate(L):
            m=line(l[:2],l[2:],.6);im[grow(m)&~m]=VI[0];im[m]=VI[4] if (f//2+i)%3 else VI[2]
        glint(im,130,150,10+46*p,[VI[1],VI[3]])
    j=f-44
    tajo(im,('line',226,34,34,266),j,34,VI,118,21,hold=.42,chi=40,fle=34);tajo(im,('line',36,46,224,254),j-2,30,VI,62,22,hold=.4)
    if t>=2.2:
        for i in range(44):                                   # petalos de plata y gotas
            a,v,d=q.uniform(0,TAU),q.uniform(50,190),q.uniform(.5,1.4);u=(t-2.2)/d
            if u<1:
                x=130+cos(a)*v*eo(u);y=150+sin(a)*v*eo(u)+60*u*u;s=3 if i%3 else 2;co=(214,30,60) if i%4==0 else VI[3]
                disc(im,x-1,y-1,s+2,VI[0] if i%4 else (110,8,34));disc(im,x,y,s,co)
    if f==45:m=(im!=np.array(G)).any(2);im[m]=WH;borde(im,m,VI[1],2)
    if t>3.6:dissolve(im,(t-3.6)/.6)
    return im
# ---------- Lana: estampida de borregos nube
NU=[(150,178,226),(190,212,244),(222,236,254),(244,250,255),(255,255,255)];NL=(70,92,150);PI=[(214,140,120),(244,182,156),(255,214,190)];OR=[(236,156,32),(255,226,120)]
def oveja(im,x,y,R,ph,feliz=0):
    """y = piso; R = radio del cuerpo"""
    if x<-R*2.4 or x>W+R*2.4:return
    b=abs(sin(ph))*R*.42;y0=y-b;w=R*1.0
    for i,(px,q) in enumerate(((-.62,0),(-.25,pi),(.3,0),(.62,pi))):   # patas
        a=sin(ph*2+q)*.35*R;x1=x+px*R;hy=y0-R*.45;m=seg((x1,hy),(x1+a,y0),1)[0]<max(1.5,R*.10);im[grow(m)&~m]=NL;im[m]=(86,72,96)
    cy=y0-R*.98
    B=[(-.78,.10,.50),(-.55,-.34,.50),(-.1,-.55,.55),(.38,-.42,.50),(.68,.02,.46),(.3,.38,.50),(-.25,.42,.52),(-.62,.36,.42),(0,0,.78)]
    M=np.zeros((H,W),bool);D=np.full((H,W),9.)
    for dx,dy,r in B:d=np.hypot(X-x-dx*R,Y-cy-dy*R)/(r*R);M|=d<1
    im[grow(grow(M))&~M if R>26 else grow(M)&~M]=NL
    for dx,dy,r in B:
        d=np.hypot(X-x-dx*R,Y-cy-dy*R);c=d<r*R;tono(im,c&(im!=np.array(G)).any(2)|c,np.clip(.72-((X-x-dx*R)*.25+(Y-cy)*.62)/R*.42-(d/(r*R))**6*.12,0,.999),NU)
    hx,hy=x+R*1.02,cy-R*.06                                              # cara
    m=np.hypot((X-hx)/(R*.40),(Y-hy)/(R*.46));c=m<1;im[(m<1+1.8/(R*.4))&~c]=NL;tono(im,c,np.clip(.8-(Y-hy)/R*.6,0,.999),PI)
    e=np.hypot((X-hx+R*.44)/(R*.26),(Y-hy-R*.02)/(R*.13));im[(e<1.25)&(e>=1)]=NL;im[e<1]=PI[1]   # oreja
    for dx,dy,r in((-.22,-.42,.26),(.08,-.5,.28),(.32,-.38,.22)):d=np.hypot(X-hx-dx*R,Y-hy-dy*R);im[(d<r*R+1.2)&(d>=r*R)]=NU[0];im[d<r*R]=WH
    es=max(2,round(R*.13))
    if feliz:
        m=(abs(np.hypot(X-hx-R*.10,Y-hy-R*.06)-R*.12)<max(1,R*.035))&(Y<hy+R*.06);im[m]=(44,36,60)
    else:im[max(0,int(hy-es*.6)):max(0,int(hy+es*1.2)),max(0,int(hx+R*.05)):max(0,int(hx+R*.05)+es)]=(44,36,60)
    d=np.hypot((X-hx+R*.02)/(R*.10),(Y-hy-R*.2)/(R*.06));im[d<1]=(255,150,160)
def lana(f):
    im=new();t=f/20;q=random.Random(8);yb=270;k=ss(t/.35)*(1-ss((t-3.75)/.5))
    def nubes(n,y,s,v,sem):
        r=random.Random(sem)
        for i in range(n):x=(r.random()*320+t*v)%320-30;bola(im,x,y+r.uniform(-4,6)+sin(t*5+i)*2,r.uniform(.6,1.1)*s*k,NU,NL)
    nubes(12,yb-150,13,30,1)
    G0=[(-40-i*62-q.uniform(0,20),yb-148+(i%2)*10,17,235,i) for i in range(8)]+[(-60-i*88-q.uniform(0,26),yb-78+(i%2)*10,25,262,i+9) for i in range(7)]
    G1=[(-90-i*128-q.uniform(0,20),yb-4,35,286,i+20) for i in range(5)]
    S=max(0,t-.12)
    for x,y,R,v,i in G0:
        if x+v*S<330 and t<2.9:oveja(im,x+v*S,y,R,t*9+i*1.3)
        if i==7:nubes(12,yb-74,15,44,2)
    for x,y,R,v,i in G1:
        if t<2.9:oveja(im,x+v*S,y,R,t*8.5+i*1.3)
    if t>2.2:                                                  # la borrega gigante cae
        u=(t-2.2)/.8;y=yb+4 if u>=1 else yb+4-330*(1-u*u);a=t-3;R=80*(1+.10*math.exp(-a*9)*sin(a*26) if a>0 else 1);oveja(im,88,y,R,0 if a>0 else .0,a>.1)
    nubes(16,yb+8,19,60,3)
    for h,r in((.9,100),(1.9,112),(3,150)):
        e=t-h
        if 0<=e<.5:
            for i in range(14 if h<3 else 26):
                a=pi+q.random()*pi;z=q.uniform(.45,1)*(.35+.65*eo(e/.5));bola(im,130+cos(a)*r*1.1*z,yb+sin(a)*r*.7*z,(q.uniform(9,15) if h<3 else q.uniform(13,24))*(1-e/.5),NU,NL)
    if t>=3:
        for i in range(9):
            a=i/9*TAU+t*.8;z=(20+8*sin(t*12+i*2))*(1-ss((t-3.5)/.6))
            if z>3:glint(im,112+cos(a)*112,172+sin(a)*112,z,OR)
    if t>3.75:dissolve(im,(t-3.75)/.55)
    return im
# ---------- Astra: hoyo negro
EB=[(14,8,44),(38,22,104),(84,48,184),(150,104,238),(110,220,240),(206,255,248),(255,255,255)];EL=(8,4,26)
def astra(f):
    im=new();t=f/20;cx,cy=130,150;H6=(1.9,2.2,2.5,2.8,3.1);nac=ss(t/.8);col=ss((t-3.12)/.26);bum=t-3.4
    g=max([0]+[1-(t-h)/.2 for h in H6 if 0<=t-h<.2])
    if bum<0:
        k=nac*(1-col)*(1+.05*g);R=58*k+.1
        q=random.Random(3)
        for i in range(54):                                    # todo cae al hoyo en espiral
            a0,b,v=q.uniform(0,TAU),q.random(),q.uniform(.55,.95);u=(b+t*v)%1;r=165*(1-u)**1.25+R*.7;w=a0+u*5.2+t*.9
            if nac<.35 or r<R:continue
            pts=[(cx+cos(w-z*.05)*(r+z*1.6),cy+sin(w-z*.05)*(r+z*1.6)*1.0) for z in range(12 if i%3 else 20)];c=EB[4] if i%3==0 else EB[6] if i%3==1 else EB[3]
            for z,(x,y) in enumerate(pts):disc(im,x,y,max(1,(3 if i%4 else 5)-z//5),c if z<5 else EB[3] if z<9 else EB[2])
        def disco(fr):
            for y0 in(0,):
                ex,ey=(X-cx),(Y-cy)*3.3+(X-cx)*.30;d=np.hypot(ex,ey);a=np.arctan2(ey,ex);n=.6*smp(TC,np.log(d+1)*.42,a/TAU-t*.9+np.log(d+1)*.35)+.4*smp(TB,np.log(d+1)*.6,a/TAU*2-t*1.3)
                RR=128*k;v=1.62-d/RR*1.12+(n-.5)*.75+.16*np.cos(a-pi)+.25*g;la=(ey>=0) if fr else (ey<0);m=(d>R*1.10)&(d<RR*(1+.10*(n-.5)))&(v>.05)&la;im[grow(m)&~m&(d>R*1.1)&la]=EL;tono(im,m,np.clip(v*.92,0,.999),EB)
        if k>.04:
            disco(0)
            d=np.hypot(X-cx,Y-cy);a=np.arctan2(Y-cy,X-cx);n=smp(TC,d/90,a/TAU-t*.8)           # luz doblada alrededor
            m=(d<R*1.42+4*n)&(d>R);v=1.05-(d-R)/(R*.46)+(n-.5)*.7;im[grow(m)&~m&(d>R)]=EL;tono(im,m,np.clip(v,0,.999),EB,.7)
            im[d<=R]=(4,2,12);im[(d<=R)&(d>R-2.2)]=EB[6];im[(d<=R-2.2)&(d>R-4)]=EB[4]
            disco(1)
        for h in H6:
            p=(t-h+.42)/.42;b=H6.index(h);x0=(26,236,60,214,130)[b]                      # una estrella por golpe, tragada por el hoyo
            if 0<=p<1:
                e=p*p;x,y=x0+(cx-x0)*e,-24+(cy+24)*e;w=math.atan2(cy+24,cx-x0)
                m=taper((x-cos(w)*95,y-sin(w)*95),(x,y),11*(1-p*.5));m=m<1
                im[grow(m)&~m]=EB[2];im[m]=EB[4];glint(im,x,y,40*(1-p*.55),[EB[3],EB[5]])
            elif 1<=p<1.45:glint(im,cx,cy,95*(1.45-p)/.45,[EB[3],EB[5]])
        if col>.3:glint(im,cx,cy,120*col,[EB[3],EB[5]])
    else:
        z=250*(1-ss((bum-.05)/.5))
        if z>5:glint(im,cx,cy,z,[EB[2],EB[5]])
        q=random.Random(6)
        for i in range(110):
            a,v,l=q.uniform(0,TAU),q.uniform(50,200),q.uniform(.5,.98);u=bum/l
            if u<1:
                x,y=cx+cos(a)*v*eo(u),cy+sin(a)*v*eo(u);s=5 if i%2 else 3
                if i%5==0 and u<.7:glint(im,x,y,30*(1-u),[EB[3],EB[5]])
                else:disc(im,x,y,s,EB[5] if u<.5 else EB[3])
        if bum<.04:m=(im!=np.array(G)).any(2);borde(im,m,EB[2],2)
        if bum>.6:dissolve(im,(bum-.6)/.4)
    return im
# ---------- Aurora: telaraña de estambre
ROA=[(122,22,82),(192,50,118),(236,98,160),(255,160,200),(255,216,232)];LI=[(70,36,140),(150,110,230),(206,178,255)];RL=(58,10,52)
def hilo(im,a,b,p=1,c=ROA,w=1.9,com=0,sd=0):
    """estambre torcido de dos tonos; com = cuanto cuelga"""
    n=int(math.hypot(b[0]-a[0],b[1]-a[1])*p)+1;L=math.hypot(b[0]-a[0],b[1]-a[1])+.01;P=[]
    for i in range(n+1):s=i/L;P.append((a[0]+(b[0]-a[0])*s,a[1]+(b[1]-a[1])*s+com*4*s*(1-s)))
    for e in(1,0):
        for i,(x,y) in enumerate(P):
            r=int(w+e*1.4+.5);z=c[-2 if len(c)>3 else -1] if ((i+sd)//3)%2 else c[-3 if len(c)>3 else -2]
            disc(im,x-r/2,y-r/2,r+(0 if e else 0),RL if e else z)
def ovillo(f):
    im=new();t=f/20;cx,cy=130,150;H2=(1.4,2.55);n=12;sal=eo((t-.35)/.55);tej=cl((t-.75)/.6);cie=ss((t-2.2)/.33);fin=t-2.55;tem=(1.6*sin(t*60)*max(0,1-(t-1.4)/.3) if t>1.4 else 0)
    if fin<.06:
        an=[i/n*TAU+.13 for i in range(n)];RX=[205+(18 if i%2 else -8) for i in range(n)];enc=1-.80*cie;gi=cie*1.5
        P=lambda i,r:(cx+cos(an[i%n]+gi*(1-r*.3))*RX[i%n]*r*enc+tem,cy+sin(an[i%n]+gi*(1-r*.3))*RX[i%n]*.98*r*enc)
        if tej>0:
            for k in range(7):
                q=cl(tej*7-k)
                if q>0:
                    for i in range(n):
                        r=(k+1.25)/7.6;a,b=P(i,r),P(i+1,r);mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2;m=(mx+(cx-mx)*.13,my+(cy-my)*.13);c=LI if k%2 else ROA;hilo(im,a,m,q,c,1.5,0,i);hilo(im,m,b,q,c,1.5,0,i+2) if q>.5 else None
        if sal>0:
            for i in range(n):hilo(im,(cx,cy),P(i,1),sal,ROA,2.6,0,i-f)
        for j in range(8):
            if tej>.6:
                a=j*2.4;r=.35+(j*.137)%.55;x,y=P(j*5%n,r);z=(17+7*sin(t*9+j*2))*(1-cie)
                if z>4:glint(im,x,y,z,[LI[1],(255,226,244)])
        by=cy-230*(1-ss(t/.35)) if t<.35 else cy;R=(38+3*sin(t*14)*(t<1.4)+26*cie)*(1+.12*max(0,1-abs(t-1.45)/.12))   # el ovillo
        d=np.hypot(X-cx-tem,Y-by);m=d<R;im[(d<R+2.4)&~m]=RL;w=t*2.2;x,y=(X-cx-tem)/R,(Y-by)/R;z=np.sqrt(np.clip(1-x*x-y*y,0,1))
        fa=np.floor((np.arctan2(y,x)+w)/TAU*3+z*.9).astype(int)%3;u=np.where(fa==0,x*cos(w)+y*sin(w),np.where(fa==1,x*cos(w+2.1)+y*sin(w+2.1),x*cos(w+4.2)+y*sin(w+4.2)))*R/5.2
        s=u%1;v=.62-(x*.25+y*.55)*.62+np.where(s<.2,-.42,np.where(s<.55,.16,0));tono(im,m,np.clip(v,0,.999),ROA)
        if cie>.2:
            q=random.Random(2)
            for i in range(int(15*cie)):a,b=q.uniform(0,TAU),q.uniform(0,TAU);hilo(im,(cx+cos(a)*R,cy+sin(a)*R),(cx+cos(b)*R,cy+sin(b)*R),1,LI if i%2 else ROA,2,0,i)
        if fin>=0:m=(im!=np.array(G)).any(2);im[m]=(255,240,250);borde(im,m,ROA[2],3)
    else:
        z=230*(1-ss((fin-.04)/.32))
        if z>6:glint(im,cx,cy,z,[ROA[2],(255,216,236)])
        q=random.Random(9)
        for i in range(34):                                    # estambres y bolitas que salen volando
            a,v,l=i/34*TAU+q.uniform(-.1,.1),q.uniform(80,185),q.uniform(.8,1.5);u=fin/l
            if u>=1:continue
            x,y=cx+cos(a)*v*eo(u),cy+sin(a)*v*eo(u)*.95+70*u*u
            if i%3==0:bola(im,x,y,(20 if i%2 else 14)*(1-u*.35),ROA if i%2 else [LI[0],LI[1],LI[2]],RL)
            else:
                c=ROA[3] if i%2 else LI[1]
                for e in(1,0):
                    for s in range(26):
                        w=a+sin(s*.55+t*8+i)*.0;px=x+cos(a)*(s-13)*2.1-sin(a)*sin(s*.5+i)*9;py=y+sin(a)*(s-13)*2.1+cos(a)*sin(s*.5+i)*9;disc(im,px-e,py-e,4+2*e,RL if e else c)
        if fin>1.0:dissolve(im,(fin-1.0)/.6)
    return im
def orilla(im,l,a):
    """deshace las orillas (l = lados, a = arriba y abajo) para que no se note el corte del cuadro"""
    d=np.minimum(np.minimum(X+1,W-X)/l,np.minimum(Y+1,H-Y)/a);im[(d<1)&(d<BAY*.55+NOI*.45)]=G
    return im
ORI=dict(garra=(6,30),brigid=(22,18),lana=(26,20),astra=(12,12),ovillo=(26,26))
if __name__=='__main__':
    os.makedirs('game',exist_ok=True)
    for h in sys.argv[1:]:
        F=[orilla(globals()[h](f),*ORI[h]) for f in range(88)];game(f'px_{h}_u',F)
        c=Image.new('RGB',(W*8,H*2),(90,75,60))
        for j in range(16):q=F[int(3+j*5.35)].copy();q[(q==np.array(G)).all(2)]=(90,75,60);c.paste(Image.fromarray(q),(j%8*W,j//8*H))
        c.save(f'/tmp/cl/g_{h}.png')
