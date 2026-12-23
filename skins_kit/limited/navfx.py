"""piezas navideñas para los efectos (se usa con exec despues de fxbase.py): copos, esferas, estrellas, regalos, luces, pinos, dulces"""
RJ=[(80,6,22),(190,24,46),(240,70,86),(255,190,190),(255,248,244)]
VD=[(6,40,28),(18,104,62),(52,172,96),(150,232,150),(232,255,220)]
OO=[(112,52,8),(206,122,20),(255,184,46),(255,228,120),(255,252,220)]
AZ=[(20,38,110),(44,96,206),(90,160,255),(186,224,255),(244,252,255)]
RSA=[(104,18,84),(206,52,160),(255,120,210),(255,206,240),(255,246,252)]
NV=[(52,76,136),(128,172,222),(204,230,250),(255,255,255),(255,255,255)]
MD=[(40,20,12),(98,54,28),(150,92,46),(204,144,84),(240,200,140)]
FDO=[OO[0],OO[1],OO[2],OO[3],(255,96,96),(92,96,120)]     # impacto dorado
FF=[(26,60,140),(70,140,226),(160,214,250),(255,255,255),(255,214,110),(110,130,160)]   # impacto de nieve
FR=[(96,8,28),(206,34,54),(255,104,104),(255,238,220),(255,206,90),(90,60,70)]   # impacto rojo
LUZ=[(255,74,90),(255,206,70),(84,200,255),(120,255,140),(255,120,220)]
rot2=lambda p,q,a:(p*cos(a)-q*sin(a),p*sin(a)+q*cos(a))
def P2(x,y,L,a=0.,s=1.,sq=1.):return [(x+rot2(p*s,q*s,a)[0],y+rot2(p*s,q*s,a)[1]*sq) for p,q in L]
def copo(im,x,y,r,a=0.,c=WH,o=NV[1],w=None):   # copo de seis puntas
    w=w or max(.7,r*.10);M=np.zeros((H,W),bool)
    for i in range(3 if r<5 else 6):
        b=a+i*pi/3;ex,ey=x+cos(b)*r,y+sin(b)*r;M|=line((x if r>=5 else x-cos(b)*r,y if r>=5 else y-sin(b)*r),(ex,ey),w)
        if r>=7:
            for k,l in((.52,.40),(.78,.26)) if r>13 else ((.6,.36),):
                px_,py_=x+cos(b)*r*k,y+sin(b)*r*k
                for s_ in(-1,1):M|=line((px_,py_),(px_+cos(b+s_*.95)*r*l,py_+sin(b+s_*.95)*r*l),w*.9)
    if r>10:M|=cir(x,y,r*.2)
    pinta(im,M,c,o)
    if r>13:im[cir(x,y,r*.10)]=o
def nieve(im,f,n,sd=0,x0=0,x1=None,y0=0,y1=None,k=1.,v=1.6):   # nieve que cae con vaiven
    q=random.Random(sd);x1=W if x1 is None else x1;y1=H if y1 is None else y1
    for i in range(n):
        b=q.random();h=y1-y0;y=y0+(q.random()*h+f*v*q.uniform(.7,1.4))%h;x=x0+q.random()*(x1-x0)+5*sin(f*.12+i*2);r=q.random()
        if b>k:continue
        if r<.18:copo(im,x,y,4,f*.05+i,WH,None)
        else:disc(im,x,y,1 if r<.6 else 0,WH if r<.7 else NV[2])
def rocio(im,cx,cy,j,n,v,sd=0,T=26,s=(3,7),up=pi,g=.10,r0=0.,cs=None):   # copos que estallan y caen girando
    q=random.Random(sd)
    for i in range(n):
        a=-pi/2+q.uniform(-1,1)*up;w=v*q.uniform(.4,1.1);t=j-q.uniform(0,2);z=q.uniform(*s);tt=T*q.uniform(.6,1);gi=q.uniform(-.2,.2)
        if 0<=t<tt:
            e=(1-math.exp(-t*.14))/.14;x,y=cx+cos(a)*(r0+w*e)+2*sin(t*.3+i),cy+sin(a)*(r0+w*e)+g*t*t*.5;k=z*(1 if t<tt*.6 else 1-(t/tt-.6)/.42)
            if k<1.6:disc(im,x,y,1,WH)
            else:copo(im,x,y,k,gi*t+i,WH,(cs or [NV[1],NV[0]])[i%2])
def esfera(im,x,y,R,a=0.,p=RJ,pat=0,cap=1,bri=1):   # esfera de arbol: a=giro
    if R<2.5:disc(im,x,y,max(0,int(R)),p[2]);return
    if cap and R>5:
        ca=a-pi/2;c=pm(P2(x,y,[(-.26,-1.28),(.26,-1.28),(.30,-.9),(-.30,-.9)],a,R));im[grow(c)]=OO[0];im[c]=OO[2];hx,hy=x+cos(ca)*R*1.42,y+sin(ca)*R*1.42;h=cir(hx,hy,R*.20)&~cir(hx,hy,R*.09);im[grow(h)&~c]=OO[0];im[h]=OO[3]
    m=cir(x,y,R);im[grow(m)]=p[0];im[m]=p[1];im[m&cir(x-R*.12,y-R*.14,R*.86)]=p[2]
    u=((X-x)*cos(-a)-(Y-y)*sin(-a))/R;v=((X-x)*sin(-a)+(Y-y)*cos(-a))/R;z=np.sqrt(np.clip(1-u*u-v*v,0,1));ho=np.arctan2(u,z+.01)
    if pat==1:b=m&(abs(v)<.20);im[b]=OO[2];im[b&(abs(v)<.08)]=WH;b2=m&(abs(abs(v)-.42)<.06);im[b2]=OO[3]
    elif pat==2:b=m&(abs(v-.13*np.where(np.sin(ho*7+a*0)>0,1,-1)*np.abs(np.sin(ho*7)))<.13);im[b]=WH;im[m&(abs(abs(v)-.52)<.06)]=OO[2]
    elif pat==3:b=m&(np.cos(ho*6)*np.cos(v*7.5)>.62);im[b]=WH
    elif pat==4:b=m&(((ho*1.4+v*1.2)*2.2%1)<.42);im[b]=WH
    e=m&~cir(x-R*.16,y-R*.2,R*.98);im[e]=np.where(np.isin(im[e][:,:1],[255]),np.array(p[2]),np.array(p[1]))
    if bri:im[((X-x+R*.40)/(R*.24))**2+((Y-y+R*.44)/(R*.17))**2<1]=p[4];disc(im,x-R*.12,y-R*.62,1 if R>12 else 0,p[4])
def est5(im,x,y,R,a=0.,p=OO,k=.46,luz=1):   # estrella de arbol con facetas
    if R<3:disc(im,x,y,1,p[3]);return
    V_=[(x+cos(a-pi/2+i*pi/5)*R*(1 if i%2==0 else k),y+sin(a-pi/2+i*pi/5)*R*(1 if i%2==0 else k)) for i in range(10)];m=pm(V_);im[grow(m)]=p[0];im[m]=p[2]
    for i in range(10):
        b=V_[i],V_[(i+1)%10];t=pm([(x,y),*b]);im[t&m]=p[3] if i%2==0 else p[1+ (1 if R<9 else 0)]
    im[pm([(x+(u-x)*.42,y+(v-y)*.42) for u,v in V_])]=p[3]
    if R>8 and luz:im[cir(x-R*.05,y-R*.07,R*.17)]=p[4]
def regalo(im,x,y,s,a=0.,p=RJ,q_=OO,mono=1,tapa=0.):   # caja de regalo; tapa>0 = se abre
    b=pm(P2(x,y,[(-1,-.62),(1,-.62),(1,.9),(-1,.9)],a,s));im[grow(b)]=p[0];im[b]=p[1];im[pm(P2(x,y,[(-1,-.62),(.35,-.62),(.35,.9),(-1,.9)],a,s))]=p[2];im[pm(P2(x,y,[(-.24,-.62),(.24,-.62),(.24,.9),(-.24,.9)],a,s))]=q_[2];im[pm(P2(x,y,[(.08,-.62),(.24,-.62),(.24,.9),(.08,.9)],a,s))]=q_[1]
    tx,ty,ta=x,y,a
    if tapa>0:tx,ty,ta=x+tapa*s*.8,y-tapa*s*1.6,a+tapa*1.4
    t=pm(P2(tx,ty,[(-1.14,-1.02),(1.14,-1.02),(1.14,-.52),(-1.14,-.52)],ta,s));im[grow(t)]=p[0];im[t]=p[2];im[pm(P2(tx,ty,[(-1.14,-1.02),(1.14,-1.02),(1.14,-.88),(-1.14,-.88)],ta,s))]=p[3];im[pm(P2(tx,ty,[(-.24,-1.02),(.24,-1.02),(.24,-.52),(-.24,-.52)],ta,s))]=q_[3]
    if mono:
        for k in(-1,1):m=pm(P2(tx,ty,[(0,-1.02),(k*.30,-1.55),(k*.78,-1.62),(k*.86,-1.22),(k*.5,-1.02)],ta,s));im[grow(m)]=q_[0];im[m]=q_[2];im[pm(P2(tx,ty,[(k*.16,-1.12),(k*.42,-1.42),(k*.64,-1.42),(k*.6,-1.2)],ta,s))]=q_[1]
        m=pm(P2(tx,ty,[(-.18,-1.22),(.18,-1.22),(.18,-.95),(-.18,-.95)],ta,s));im[grow(m)]=q_[0];im[m]=q_[3]
def luces(im,pts,f,paso=12,r=2.6,g=1.,cable=(20,70,44),sd=0,on=1,al=1.):   # serie de foquitos por un camino
    n=max(2,int(len(pts)*g));Q=pts[:n];M=np.zeros((H,W),bool)
    for a,b in zip(Q,Q[1:]):M|=line(a,b,.9)
    M&=_nb()<al;im[M]=cable;d=0;k=0
    for (x0,y0),(x1,y1) in zip(Q,Q[1:]):
        d+=math.hypot(x1-x0,y1-y0)
        if d>=paso:
            d=0;k+=1
            if al<1 and random.Random(k+sd).random()>al:continue
            c=LUZ[(k+sd)%5];pr=on and ((k+f//4)%3!=0);y=y1+r*.9
            if pr:m=np.hypot(X-x1,Y-y)<r*2.1;im[m&((X.astype(int)+Y.astype(int))%2==0)]=_mz(c,(255,255,255),.15)
            m=((X-x1)/r)**2+((Y-y)/(r*1.35))**2<1;im[grow(m)]=(30,24,40);im[m]=c if pr else tuple(int(z*.55) for z in c)
            if pr:im[((X-x1+r*.2)/(r*.45))**2+((Y-y+r*.3)/(r*.55))**2<1]=WH
def baston(im,x,y,s,a=0.,p=RJ,w=.17):   # baston de dulce
    t=np.linspace(0,1,60);L=[(0,.9-1.3*k) for k in np.linspace(0,1,26)]+[(.36-.36*cos(b),-.4-.38*sin(b)) for b in np.linspace(0,pi*1.12,26)];Q=P2(x,y,L,a,s);M=cinta_m(Q,lambda t:s*w);im[grow(M)]=p[0];im[M]=WH
    for i in range(1,len(Q)-3,9):
        xa,ya=Q[i];xb,yb=Q[min(len(Q)-1,i+2)];b_=math.atan2(yb-ya,xb-xa);t_=(X-xa)*cos(b_+.95)+(Y-ya)*sin(b_+.95);n_=-(X-xa)*sin(b_+.95)+(Y-ya)*cos(b_+.95);im[(abs(n_)<max(.9,s*w*.62))&(abs(t_)<s*w*2.2)&(np.hypot(X-xa,Y-ya)<s*w*1.75)&M]=p[2]
    M2=cinta_m([(u-s*w*.4,v-s*w*.4) for u,v in Q],lambda t:s*w*.28);im[M2&M&(im==np.array(p[2])).all(2)]=p[3]
def dulce_v(im,x,y,R,a=0.,p=RJ,n=5,env=0):   # menta redonda en espiral
    if R<2.5:disc(im,x,y,1,p[2]);return
    if env:
        for k in(-1,1):m=pm(P2(x,y,[(k*.9,0),(k*1.75,-.55),(k*1.6,0),(k*1.75,.55)],a*0+.0,R));im[grow(m)]=p[0];im[m]=p[3]
    r=np.hypot(X-x,Y-y)/R;an=np.arctan2(Y-y,X-x);m=r<1;im[grow(m)]=p[0];im[m]=(255,246,244);s=((an-a+r*1.5)/TAU*n)%1<.5;im[m&s]=p[2];im[m&s&(r>.8)]=p[1];im[m&~s&(r>.86)]=(236,206,214);im[((X-x+R*.36)/(R*.28))**2+((Y-y+R*.42)/(R*.18))**2<1]=WH
def pino(im,cx,yb,h,w,f=0,g=1.,ad=1,niv=5,sd=0,pr=None,nev=1,inc=0.):   # pino de Navidad. g=que tanto ha crecido; pr=lista de niveles encendidos
    if g<=0:return []
    hh=h*g;ww=w*min(1,g*1.1);PT_=[];t0=pm([(cx-ww*.10,yb),(cx+ww*.10,yb),(cx+ww*.09,yb-hh*.16),(cx-ww*.09,yb-hh*.16)]);im[grow(t0)]=MD[0];im[t0]=MD[1];im[t0&(X<cx)]=MD[2];q=random.Random(sd)
    for i in range(niv):
        u0=i/niv;y1=yb-hh*(.12+.80*u0);y0=y1-hh*(.36-.03*i);w1=ww*.5*(1-u0*.80);dx=inc*(1-(yb-y1)/max(1,hh))*0;sw=1.2*sin(f*.12+i*.8);n=7+2*(niv-i)//2;P_=[(cx+sw,y0)]
        for z in range(n+1):
            t=z/n;xx=cx+w1*(1-2*t);yy=y1+(3.2 if z%2==0 else -1.6)*(ww/90+.4)-4*abs(1-2*t)**2*0+hh*.028*(1-abs(1-2*t));P_.append((xx,yy+hh*.02*abs(sin(t*pi))))
        m=pm(P_);im[grow(m)]=VD[0];im[m]=VD[1];l=pm([(cx+sw,y0)]+[(x-(x-cx)*.0,y) for x,y in P_[1:] if x<cx+w1*.1]+[(cx,y1-hh*.10)]);im[l&m]=VD[2];te=fbm(X*.22+i*3,Y*.30,sd+i);im[m&(te>.66)]=VD[3] if pr and i in pr else VD[2];im[m&(te<.27)]=VD[0]
        if nev:
            e=m&~np.roll(m,int(2+ww*.035),0)&(X<cx+w1*.75);im[e]=WH
            e2=pm([(cx+sw,y0),(cx-w1*.24,y0+hh*.10),(cx+sw,y0+hh*.075),(cx+w1*.22,y0+hh*.10)])&m if i==niv-1 else np.zeros_like(m);im[e2]=NV[2]
        PT_.append((y0,y1,w1))
    if ad:
        for i,(y0,y1,w1) in enumerate(PT_):
            vi=g*niv*1.15-i
            if vi<.9:continue
            en=pr and i in pr;L=[(cx+w1*.92*(2*t-1),y1-hh*.075+hh*.05*sin(t*pi)) for t in np.linspace(0,1,40)];M=cinta_m(L,lambda t:max(1.,ww*.012));im[grow(M)]=OO[0];im[M]=OO[3] if (f//5+i)%2 else OO[2]
            nn=5-i if i<4 else 1
            for z in range(nn):
                t=(z+.5)/nn;x=cx+w1*.78*(2*t-1);y=y1-hh*.075+hh*.05*sin(t*pi)+hh*.032;R=ww*.042*(1.25 if en else 1);pp=(RJ,OO,AZ,RSA)[(i*2+z)%4];esfera(im,x,y,max(2.6,R),.25*sin(f*.15+z),pp,(0,1,0,3)[(i+z)%4],1 if R>5 else 0)
                if en:estrella(im,x-1,y-1,6+2*sin(f*.9+z),WH,pp[2])
    return PT_
CA=[(58,24,12),(122,62,26),(178,102,48),(226,160,92),(255,220,170)]
def cascabel(im,x,y,R,a=0.,mono=0):
    m=cir(x,y,R);im[grow(m)]=OO[0];im[m]=OO[1];im[m&cir(x-R*.12,y-R*.14,R*.88)]=OO[2];im[m&cir(x-R*.26,y-R*.30,R*.58)]=OO[3];u=(X-x)*cos(-a)-(Y-y)*sin(-a);v=(X-x)*sin(-a)+(Y-y)*cos(-a);b=m&(abs(v-R*.16)<R*.085);im[b]=OO[0];b=m&(abs(v-R*.36)<R*.05);im[b]=OO[1];s=m&(abs(u)<R*.10)&(v>R*.16);im[s]=(60,24,8)
    for k in(-1,1):p=(x+rot2(k*R*.42,R*.16,a)[0],y+rot2(k*R*.42,R*.16,a)[1]);im[cir(*p,R*.15)]=(60,24,8)
    im[((X-x+R*.40)/(R*.22))**2+((Y-y+R*.46)/(R*.15))**2<1]=WH;t=(x+rot2(0,-R*1.15,a)[0],y+rot2(0,-R*1.15,a)[1]);q=cir(*t,R*.24)&~cir(*t,R*.11);im[grow(q)&~m]=OO[0];im[q&~m]=OO[3]
    if mono:
        for k in(-1,1):m2=pm(P2(t[0],t[1],[(0,0),(k*.55,-.42),(k*.95,-.25),(k*.85,.22),(k*.45,.28)],a,R));im[grow(m2)]=RJ[0];im[m2]=RJ[2];m3=pm(P2(t[0],t[1],[(k*.15,-.02),(k*.55,-.22),(k*.72,-.05),(k*.5,.12)],a,R));im[m3]=RJ[1]
        q=cir(*t,R*.24);im[grow(q)]=RJ[0];im[q]=RJ[3]
def corazon(im,x,y,s,p=RJ,a=0.):
    if s<2:disc(im,x,y,1,p[2]);return
    u=((X-x)*cos(-a)-(Y-y)*sin(-a))/s;v=((X-x)*sin(-a)+(Y-y)*cos(-a))/s;v=-v+.15;F=lambda k:((u/k)**2+(v/k)**2-.62)**3-(u/k)**2*(v/k)**3<0
    m=F(1.);im[grow(m)]=p[0];im[m]=p[1];im[F(.84)]=p[2];im[((u+.36)/.20)**2+((v-.42)/.14)**2<1]=p[4]
def reno(im,x,y,s,f,ph=0.,jefe=0,fx=1,p=CA):   # reno corriendo hacia la derecha (y = panza). ph=fase del galope
    T=lambda L,a=0.,ox=0,oy=0:[(x+fx*s*(rot2(u,v,a)[0]+ox),y+s*(rot2(u,v,a)[1]+oy)) for u,v in L];w=ph+f*.62;co=sin(w);bo=.10*cos(w);y+=bo*s
    def pata(ox,oy,a,b,c,lej=0):   # muslo, canilla y pezuña
        A=(ox,oy);B=(ox+.42*sin(a),oy+.42*cos(a));C_=(B[0]+.40*sin(b),B[1]+.40*cos(b));m=path(T([A,B]),s*.10,s*.075)|path(T([B,C_]),s*.075,s*.055);im[grow(m)]=p[0];im[m]=p[1] if lej else p[2];D=(C_[0]+.10*sin(b+.5),C_[1]+.10*cos(b));h=path(T([C_,D]),s*.075);im[grow(h)]=p[0];im[h]=(46,26,20)
    pata(-.62,.16,-.9*co-.2,-.9*co-.2-.7*(1+cos(w))*.5,0,1);pata(.52,.18,.9*sin(w+1.1)+.1,.9*sin(w+1.1)+.1-.8*(1+cos(w+1.1))*.5,0,1)
    co_=pm(T([(-1.02,-.28),(-1.22,-.40),(-1.16,-.18),(-.98,-.10)]));im[grow(co_)]=p[0];im[co_]=WH
    b=pm(T([(-.98,-.26),(-.70,-.44),(-.10,-.40),(.40,-.48),(.66,-.36),(.72,.02),(.42,.24),(-.10,.26),(-.62,.26),(-.96,.12)]));im[grow(b)]=p[0];im[b]=p[2];im[pm(T([(-.90,.02),(-.10,.10),(.62,-.02),(.42,.24),(-.10,.26),(-.62,.26),(-.96,.12)]))]=p[1];im[b&(Y<y-s*.30)]=p[3];im[pm(T([(-.55,.10),(.3,.10),(.36,.24),(-.10,.26),(-.6,.25)]))]=p[4]
    for u,v in((-.62,-.22),(-.36,-.30),(-.44,-.10),(-.12,-.24)):disc(im,*T([(u,v)])[0],1 if s>16 else 0,p[4])
    pata(-.70,.14,-.9*sin(w+.6)-.1,-.9*sin(w+.6)-.1-.8*(1+cos(w+.6))*.5,0);pata(.48,.16,.9*sin(w+1.8)+.1,.9*sin(w+1.8)+.1-.8*(1+cos(w+1.8))*.5,0)
    c=pm(T([(.34,-.42),(.66,-.94),(1.02,-.96),(.98,-.62),(.74,-.10)]));im[grow(c)]=p[0];im[c]=p[2];im[pm(T([(.52,-.14),(.78,-.58),(.98,-.62),(.74,-.06)]))]=WH if 0 else p[4]
    h=pm(T([(.60,-1.14),(.86,-1.28),(1.14,-1.18),(1.46,-.98),(1.50,-.84),(1.34,-.76),(1.02,-.80),(.72,-.86)]));im[grow(h)]=p[0];im[h]=p[2];im[pm(T([(1.10,-.92),(1.48,-.96),(1.50,-.84),(1.34,-.76),(1.02,-.80)]))]=p[4];im[h&(Y<y-s*1.16)]=p[3]
    o=pm(T([(.70,-1.16),(.42,-1.30),(.36,-1.14),(.62,-1.02)]));im[grow(o)]=p[0];im[o]=p[2]
    A=np.zeros((H,W),bool)
    for dx in(0,.16):
        for a_,b_ in(((.78+dx,-1.24),(.62+dx,-1.66)),((.62+dx,-1.66),(.72+dx,-2.0)),((.68+dx,-1.50),(.94+dx,-1.72)),((.64+dx,-1.62),(.40+dx,-1.78))):A|=path(T([a_,b_]),s*.052)
    im[grow(A)]=MD[0];im[A]=MD[3]
    if s>14:
        for i,(u,v) in enumerate(((.72,-2.0),(.94,-1.72),(.40,-1.78),(.62,-1.66),(1.10,-1.72))):xx,yy=T([(u,v)])[0];im[grow(cir(xx,yy,s*.085))]=(30,24,40);im[cir(xx,yy,s*.085)]=LUZ[int(i+f//3)%5]
    e=T([(1.05,-1.06)])[0];disc(im,*e,1 if s>12 else 0,(30,16,14));n=T([(1.48,-.92)])[0]
    if jefe:
        r=s*.17;m=cir(*n,r*2.3);im[m&((X.astype(int)+Y.astype(int))%2==0)]=(255,120,120);im[grow(cir(*n,r))]=RJ[0];im[cir(*n,r)]=RJ[2];im[cir(n[0]-r*.3,n[1]-r*.35,r*.4)]=WH;estrella(im,*n,s*(.42+.12*sin(f*.9)),WH,RJ[3])
    else:im[cir(*n,s*.09)]=(52,24,20)
    k=pm(T([(.40,-.40),(.80,-.62),(.92,-.44),(.56,-.16)]));im[grow(k)]=RJ[0];im[k]=RJ[2];g=T([(.72,-.22)])[0];im[grow(cir(*g,s*.13))]=OO[0];im[cir(*g,s*.13)]=OO[2];disc(im,g[0]-1,g[1]-1,0,WH)   # collar y cascabel
def trineo(im,x,y,s,a,f,fx=1):   # trineo rojo con patines dorados y costal de regalos; mira a la derecha
    T=lambda L:[(x+fx*rot2(u*s,v*s,a)[0],y+rot2(u*s,v*s,a)[1]) for u,v in L]
    def pl(L,c,o=None):
        m=pm(T(L))
        if o:im[grow(m)]=o
        im[m]=c;return m
    # costal
    m=np.zeros((H,W),bool);c=T([(-.42,-.62)])[0];m|=cir(c[0],c[1],s*.56);im[grow(m)]=MD[0];im[m]=(150,92,46);im[m&cir(c[0]-s*.10,c[1]-s*.10,s*.44)]=(190,126,66);im[m&cir(c[0]-s*.18,c[1]-s*.20,s*.26)]=(222,164,98)
    if s>13:
        for k,(u,v,z,p,q_) in enumerate(((-.72,-1.16,.23,VD,RJ),(-.18,-1.22,.25,AZ,OO),(-.46,-1.36,.24,RJ,OO))):g=T([(u,v)])[0];regalo(im,g[0],g[1],s*z,a+(k-1)*.22,p,q_)
    b=pl([(-1.10,-.72),(-.86,-.80),(-.74,-.30),(.30,-.26),(.62,-.50),(.94,-.96),(1.12,-.92),(1.06,-.40),(.80,.10),(.40,.30),(-.70,.30),(-1.0,.06)],RJ[1],RJ[0]);pl([(-1.02,-.66),(-.88,-.72),(-.78,-.22),(.32,-.18),(.66,-.42),(.96,-.86),(1.04,-.84),(.98,-.42),(.74,-.02),(-.84,-.02)],RJ[2])
    for L in([(-1.08,-.72),(-.86,-.80),(-.75,-.30),(.30,-.25),(.62,-.49),(.94,-.96),(1.12,-.92)],):
        Q=T(L)
        for p0,p1 in zip(Q,Q[1:]):mm=line(p0,p1,max(1,s*.055));im[grow(mm)]=OO[0];im[mm]=OO[3]
    for u in(-.55,-.1,.35):g=T([(u,.06)])[0];(copo(im,g[0],g[1],s*.15,0,WH,None) if s>12 else disc(im,g[0],g[1],1,WH))
    for u in(-.6,.35):mm=line(*T([(u,.28),(u,.58)]),max(1,s*.05));im[grow(mm)]=OO[0];im[mm]=OO[2]
    Q=T([(-1.15,.60),(.85,.60)]+[(.85+.36*sin(t),.60-.34*(1-cos(t))) for t in np.linspace(.2,2.7,12)])
    M=np.zeros((H,W),bool)
    for p0,p1 in zip(Q,Q[1:]):M|=line(p0,p1,max(1,s*.06))
    im[grow(M)]=OO[0];im[M]=OO[2];im[M&~np.roll(M,1,0)]=OO[3]
def tronco(im,x,y,L,R,a,f=0,nev=1):   # tronco cortado: L=medio largo, R=radio
    u=(X-x)*cos(a)+(Y-y)*sin(a);v=-(X-x)*sin(a)+(Y-y)*cos(a);b=(abs(u)<L)&(abs(v)<R);im[grow(b)]=MD[0];im[b]=MD[1];te=fbm(u*.10+3,v*.42+5,3);im[b&(v<R*.35)]=MD[2];im[b&(v<-R*.35)]=MD[3];im[b&(te<.36)]=MD[0];im[b&(te>.68)&(v<R*.5)]=MD[3]
    if nev:n=b&(v<-R*(.58+.22*np.sin(u*.35+1)));im[n]=WH;im[b&(v<-R*(.44+.22*np.sin(u*.35+1)))&~n]=NV[2]
    for z in(-1,1):
        e=((u-z*L)/(R*.42))**2+(v/R)**2<1
        if z<0:im[e&(u<-L)]=MD[1];continue
        im[grow(e)]=MD[0];im[e]=MD[4];r=np.sqrt(((u-z*L)/(R*.42))**2+(v/R)**2);im[e&(abs(r-.72)<.09)]=MD[3];im[e&(abs(r-.42)<.09)]=MD[3];im[e&(r<.14)]=MD[2]
def gira_im(im,t,a,cx,cy,dx=0,dy=0):   # pega t girado alrededor de (cx,cy)
    import cv2
    M=cv2.getRotationMatrix2D((float(cx),float(cy)),-math.degrees(a),1);M[0,2]+=dx;M[1,2]+=dy;q=cv2.warpAffine(t,M,(W,H),flags=cv2.INTER_NEAREST,borderValue=tuple(int(c) for c in G));m=~((q==np.array(G)).all(2));im[m]=q[m];return m
def estambre(im,x,y,R,a=0.,p=VD):   # bola de estambre
    if R<3:disc(im,x,y,1,p[2]);return
    m=cir(x,y,R);im[grow(m)]=p[0];im[m]=p[1];im[m&cir(x-R*.14,y-R*.16,R*.84)]=p[2];u=((X-x)*cos(-a)-(Y-y)*sin(-a))/R;v=((X-x)*sin(-a)+(Y-y)*cos(-a))/R;n=max(3,int(R/4.2))
    for k,(b,co) in enumerate(((.5,.55),(-.9,.5),(2.1,.62))):
        uu=u*cos(b)-v*sin(b);vv=u*sin(b)+v*cos(b);s_=(abs(uu)<.98)&(abs(vv-co*.25*(k-1))<(.42,.34,.30)[k]);l=np.sin((vv+uu*uu*.35*(1 if k%2 else -1))*n*3.3+k);q=m&s_;im[q]=p[2] if k else p[1];im[q&(l>.35)]=p[3];im[q&(l<-.72)]=p[0]
    im[((X-x+R*.42)/(R*.20))**2+((Y-y+R*.46)/(R*.13))**2<1]=p[4]
def soldado(im,x,y,s,f,ph=0,fx=1,arma=1):   # Cascanueces marchando; y=piso
    T=lambda L:[(x+fx*u*s,y+v*s) for u,v in L];w=sin(f*.55+ph);bo=abs(cos(f*.55+ph))*.05
    def pl(L,c,o=(20,16,40)):
        m=pm(T([(u,v-bo) for u,v in L]));im[grow(m)]=o;im[m]=c;return m
    for z,k in((-1,w),(1,-w)):pl([(z*.10-.09,-.62),(z*.10+.09,-.62),(z*.10+.09+.22*max(0,k),-.18-.14*max(0,k)),(z*.10-.09+.22*max(0,k),-.18-.14*max(0,k))],(236,240,252));pl([(z*.10-.11+.22*max(0,k),-.22-.14*max(0,k)),(z*.10+.10+.22*max(0,k),-.22-.14*max(0,k)),(z*.10+.18+.24*max(0,k),-.02-.14*max(0,k)+bo),(z*.10-.11+.22*max(0,k),-.02-.14*max(0,k)+bo)],(34,28,46))
    pl([(-.22,-1.10),(.22,-1.10),(.24,-.60),(-.24,-.60)],RJ[2]);im[pm(T([(.06,-1.10-bo),(.22,-1.10-bo),(.24,-.6-bo),(.06,-.6-bo)]))]=RJ[1]
    for v in(-.98,-.86,-.74):q=T([(-.14,v-bo),(.14,v-bo)]);im[line(q[0],q[1],max(.6,s*.018))]=OO[3]
    pl([(-.24,-.66),(.24,-.66),(.24,-.58),(-.24,-.58)],OO[2])
    for z in(-1,1):pl([(z*.22,-1.10),(z*.38,-1.06),(z*(.36+.05*w),-.74),(z*.24,-.74)],RJ[1]);g=T([(z*.30,-1.10-bo)])[0];im[cir(g[0],g[1],max(1.4,s*.07))]=OO[3]
    if arma:q=T([(.34,-.62-bo),(.40,-1.62-bo)]);b=line(q[0],q[1],max(.8,s*.035));im[grow(b)]=RJ[0];im[b]=WH;im[b&(((Y+X*.3)//max(2,int(s*.09)))%2==0)]=RJ[2]
    h=pl([(-.20,-1.44),(.20,-1.44),(.20,-1.10),(-.20,-1.10)],(255,220,188));pl([(-.16,-1.22),(.16,-1.22),(.10,-1.04),(-.10,-1.04)],WH,(120,120,150))
    for u in(-.08,.10):g=T([(u,-1.32-bo)])[0];disc(im,g[0],g[1],1 if s>30 else 0,(24,18,34))
    pl([(-.22,-1.98),(.22,-1.98),(.21,-1.44),(-.21,-1.44)],(36,64,160));im[pm(T([(-.22,-1.98-bo),(-.04,-1.98-bo),(-.04,-1.44-bo),(-.21,-1.44-bo)]))]=(74,116,228);pl([(-.24,-1.98),(.24,-1.98),(.24,-1.90),(-.24,-1.90)],OO[3],OO[0]);pl([(-.26,-1.48),(.26,-1.48),(.26,-1.42),(-.26,-1.42)],(24,18,40));g=T([(0,-1.70-bo)])[0];est5(im,g[0],g[1],max(3,s*.12),0,OO);g=T([(0,-2.10-bo)])[0];q=((X-g[0])/(s*.07))**2+((Y-g[1])/(s*.14))**2<1;im[grow(q)]=RJ[0];im[q]=RJ[2]
def confeti(im,cx,cy,j,n,v,sd=0,T=30,g=.16,up=pi,r0=0.):   # papelitos de regalo
    q=random.Random(sd)
    for i in range(n):
        a=-pi/2+q.uniform(-1,1)*up;w=v*q.uniform(.35,1.1);t=j-q.uniform(0,2);tt=T*q.uniform(.6,1)
        if 0<=t<tt:
            e=(1-math.exp(-t*.13))/.13;x,y=cx+cos(a)*(r0+w*e)+3*sin(t*.35+i),cy+sin(a)*(r0+w*e)+g*t*t*.5;c=(RJ[2],VD[2],OO[2],WH,AZ[2],RSA[2])[i%6];f_=abs(cos(t*.4+i));m=pm(P2(x,y,[(-1,-f_*.6),(1,-f_*.6),(1,f_*.6),(-1,f_*.6)],a+t*.12,q.uniform(2.2,3.8)*(1-.5*t/tt)+.6));im[m]=c
