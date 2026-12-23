"""efectos de Aurora "Truco o trato". python3 ovillo_fx.py a|s|u
a = calabaza que rueda en fuego verde (16 + 10) · s = telaraña, araña que muerde y capullo (golpes 4 y 23, amarre 33) · u = lluvia de calabazas y araña gigante (28 y 51)"""
TAM=dict(a=(264,176),s=(176,148),u=(280,208))
import os;exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'fxbase.py')).read())
VE=[(12,60,30),(30,140,46),(104,222,66),(224,255,170),(150,84,230),(60,74,80)]   # fuego verde con orilla morada
NA=[(122,34,8),(224,96,20),(255,150,40),(255,216,110),(120,240,90),(96,60,70)]
MO=[(26,12,44),(54,28,92),(92,54,150),(142,98,206)]
SED=[(74,54,110),(190,176,220),(244,240,255)]
def rota(x,y,a):c,d=cos(a),sin(a);dx,dy=X-x,Y-y;return dx*c+dy*d,-dx*d+dy*c
def calab(im,x,y,R,a=0.,f=0,cara=1,sq=1.):   # calabaza con cara encendida
    if R<2:disc(im,x,y,max(1,int(R)),NA[2]);return
    u,v=rota(x,y,a);u/=R;v/=R*sq;B=np.zeros((H,W),bool);k=np.zeros((H,W),int)
    for i,(cx,rx) in enumerate(((-.62,.46),(.62,.46),(-.34,.48),(.34,.48),(0,.44))):e=((u-cx)/rx)**2+((v-.06)/(.84-.10*abs(cx)))**2<1;B|=e;k[e]=i+1
    st=(abs(u-.05*(v+1.4)*3)<.15)&(v<-.68)&(v>-1.22) if R>5 else np.zeros((H,W),bool);im[grow(B|st)]=(40,14,24);im[st]=(44,132,50);im[st&(u<0)]=VE[2];im[B]=NA[1];im[B&(k%2==1)&(k!=5)]=NA[1];im[B&((k==3)|(k==4)|(k==5))&(v<.45)]=NA[2]
    if R>7:
        bo=np.zeros((H,W),bool)
        for q in(1,2,3,4):e=k==q;bo|=e&~(np.roll(e,1,1)&np.roll(e,-1,1)&np.roll(e,1,0)&np.roll(e,-1,0))
        im[bo&B]=NA[0];im[B&(((u+.30)/.12)**2+((v+.46)/.16)**2<1)]=NA[3]
    if cara and R>6:
        lu=(255,240,120) if sin(f*.9)>-.4 else (255,196,70);P_=lambda L:pm([(x+(p*cos(a)-q*sin(a)*sq)*R,y+(p*sin(a)+q*cos(a)*sq)*R) for p,q in L]);F_=[P_([(-.58,-.02),(-.34,-.36),(-.16,-.02)]),P_([(.58,-.02),(.34,-.36),(.16,-.02)]),P_([(-.66,.22),(-.44,.34),(-.32,.20),(-.14,.40),(.02,.24),(.16,.40),(.32,.20),(.46,.34),(.66,.22),(.42,.62),(0,.74),(-.42,.62)])]
        for m in F_:im[grow(m)&B]=NA[0];im[m]=lu
        if R>14:im[F_[2]&(v>.56)]=(255,150,40)
def fuegov(im,x,y,R,f,dirx=-1,p=VE,sd=0,L_=4.2):   # llama que se queda atras
    u=(X-x)*dirx/R;v=(Y-y)/R;n=fbm(u*.9-f*.42,v*1.5+sd*3,sd)-.5;d=np.where(u<0,1.18*np.sqrt(np.clip(1-(u/1.25)**2,0,1)),1.18*np.clip(1-u/L_,0,1)**.7)-abs(v+.10*np.sin(u*2-f*.7)*np.clip(u,0,3))+n*1.7*np.clip(.18+u*.42,.10,1.1)
    m=(u>-1.25)&(u<L_);im[grow(m&(d>.02))]=p[0];im[m&(d>.02)]=p[1];im[m&(d>.24)]=p[2];im[m&(d>.56)&(u>.2)]=p[3]
def murci(im,x,y,s,f,c=MO):   # murcielago
    a=(.9,.2,-.6,.2)[int(f)%4];P_=[(-1.5,-.5*a-.2),(-1.05,-.55*a+.1),(-.95,.35),(-.55,.0),(-.28,.42),(0,.2),(.28,.42),(.55,.0),(.95,.35),(1.05,-.55*a+.1),(1.5,-.5*a-.2),(.7,-.42*a-.2),(.24,-.22),(.2,-.62),(.06,-.36),(-.06,-.36),(-.2,-.62),(-.24,-.22),(-.7,-.42*a-.2)];m=pm([(x+p*s,y+q*s) for p,q in P_])
    im[grow(m)]=c[0];im[m]=c[2] if s>5 else c[1]
    if s>5:im[m&(Y>y+.05*s)]=c[1];[im.__setitem__((int(round(y-s*.12)),int(round(x+q*s*.13))),(255,220,80)) for q in(-1,1) if 0<=int(round(y-s*.12))<H and 0<=int(round(x+q*s*.13))<W]
def dulces(im,cx,cy,j,n,v,sd=0,T=24,g=.42,up=1.3,r0=0.,s=(2.2,3.8)):   # dulces y pedazos que saltan
    q=random.Random(sd)
    for i in range(n):
        a=-pi/2+q.uniform(-1,1)*up;w=v*q.uniform(.4,1.1);t=j-q.uniform(0,2);z=q.uniform(*s);tt=T*q.uniform(.6,1);tp=q.randrange(4);ro=q.uniform(-.5,.5)
        if not 0<=t<tt:continue
        x,y=cx+cos(a)*(r0+w*t),cy+sin(a)*(r0+w*t)+g*t*t/2;y=y if y<H-5 else H-5;r=ro*t+i;z*=1 if t<tt*.75 else .7
        if tp==0:   # caramelo envuelto
            c=((255,110,60),(170,100,250),(120,230,80))[i%3];P_=lambda L:pm([(x+(p*cos(r)-k*sin(r))*z,y+(p*sin(r)+k*cos(r))*z) for p,k in L]);m=P_([(-1.9,-.8),(-1,0),(-1.9,.8)])|P_([(1.9,-.8),(1,0),(1.9,.8)]);b=cir(x,y,z);im[grow(m|b)]=MO[0];im[m]=c;im[b]=c;im[cir(x-z*.3,y-z*.35,z*.4)]=WH
        elif tp==1:m=pm([(x+(p*cos(r)-k*sin(r))*z*1.5,y+(p*sin(r)+k*cos(r))*z*1.5) for p,k in((0,-1),(.8,.8),(-.8,.8))]);im[grow(m)]=MO[0];im[m]=NA[2];im[m&(Y>y+z*.4)]=(255,250,230);im[m&(Y<y-z*.6)]=NA[3]   # maicito
        elif tp==2:m=pm([(x+cos(r+k)*z*l,y+sin(r+k)*z*l) for k,l in((0,1.3),(1.3,.8),(2.6,1.2),(4.1,.9),(5.2,1.1))]);im[grow(m)]=NA[0];im[m]=NA[1];im[m&(Y<y)]=NA[2]   # cascara
        else:im[grow(cir(x,y,z*.7))]=VE[0];im[cir(x,y,z*.7)]=VE[2];im[cir(x-1,y-1,z*.3)]=VE[3]
def tela(im,cx,cy,R,g,f,n=12,an=5,sq=1.,gi=.13,vi=1.,pul=0.,sd=2):   # telaraña: g=que tanto se tejio
    if g<=0:return
    q=random.Random(sd);A=[gi+i*TAU/n+q.uniform(-.09,.09) for i in range(n)];L_=[R*q.uniform(.90,1.08) for _ in range(n)];M=np.zeros((H,W),bool);N=np.zeros((H,W),bool);pt=lambda i,k:(cx+cos(A[i%n])*L_[i%n]*k,cy+sin(A[i%n])*L_[i%n]*k*sq);ge=min(1,g*1.8)
    for i in range(n):M|=line((cx,cy),pt(i,ge),1.0+.35*pul)
    for r in range(1,an+1):
        k=(r/an)**.92;gg=(g-.32-.55*(r-1)/an)*6
        if gg<=0:continue
        for i in range(n):
            if (i+1)/n>gg:break
            (x0,y0),(x1,y1)=pt(i,k),pt(i+1,k);mx,my=(x0+x1)/2,(y0+y1)/2;mx+=(cx-mx)*(.17+.03*sin(f*.4+i));my+=(cy-my)*(.17+.03*sin(f*.4+i));b=[((1-t)**2*x0+2*t*(1-t)*mx+t*t*x1,(1-t)**2*y0+2*t*(1-t)*my+t*t*y1) for t in np.linspace(0,1,14)]
            for z in range(13):N|=line(b[z],b[z+1],.75)
    v=_nb()<vi;m=(M|N)&v;im[grow(m)]=SED[0];im[N&v]=SED[1];im[M&v]=SED[2]
    if g>=1:
        for z in range(7):i=(z*5+f//5)%n;x,y=pt(i,((z*3)%an+1)/an);estrella(im,x,y,4+2*sin(f*.6+z),WH) if vi>.7 else None
def arana(im,x,y,s,f,ab=0.,piso=None,cara=1,mira=0.,recog=0.):   # araña: s=escala, ab=boca, piso=y de las patas
    P=lambda p,q:(x+p*s,y+q*s);le=[]
    for l in(-1,1):
        for i in range(4):
            fa=.35*sin(f*.45+i*1.4+(0 if l<0 else .8));kx=l*(13+3.2*i-recog*6);ky=-15+5.2*i+2*fa-recog*3;bx,by=P(l*4,-3+1.8*i);k1=P(kx,ky);t=P(l*(19+5.2*i-recog*13),(9+3.2*i+1.5*fa if piso is None else 0)+recog*4);t=(t[0],piso-abs(i-1.5)*s*1.0+ (0 if i>0 else -s) ) if piso is not None else t;le.append((i,(bx,by),k1,t))
    for i,b,k1,t in le:
        w0=1.6*s**.5*.95;m=line(b,k1,w0)|line(k1,((k1[0]+t[0])/2,(k1[1]+t[1])/2),w0*.78)|line(((k1[0]+t[0])/2,(k1[1]+t[1])/2),t,w0*.5);im[grow(m)]=MO[0];im[m]=MO[1] if i%2 else MO[2];im[line(((k1[0]*.7+t[0]*.3),(k1[1]*.7+t[1]*.3)),((k1[0]*.45+t[0]*.55),(k1[1]*.45+t[1]*.55)),w0*.66)]=NA[1];im[cir(*k1,w0*.95)]=MO[2]
    # abdomen: calabaza peluda
    ax,ay=P(0,-10);R=11.5*s;d=np.hypot((X-ax)/R,(Y-ay)/(R*.92));pel=.045*np.sin(np.arctan2(Y-ay,X-ax)*26+f*.2);b=d<1+pel;im[grow(b)]=MO[0];im[b]=MO[1];im[b&(np.hypot((X-ax+R*.16)/R,(Y-ay+R*.2)/(R*.92))<.80)]=MO[2]
    if cara:
        K=lambda L:pm([(ax+p*R,ay+q*R*.92) for p,q in L]);lu=(255,170,50) if sin(f*.8)>-.3 else (255,130,30)
        for L in([(-.52,-.02),(-.32,-.38),(-.12,-.02)],[(.52,-.02),(.32,-.38),(.12,-.02)],[(-.60,.16),(-.40,.30),(-.28,.16),(-.10,.34),(.04,.18),(.18,.34),(.32,.16),(.44,.28),(.60,.16),(.36,.52),(0,.62),(-.36,.52)]):m=K(L);im[grow(m)&b]=NA[0];im[m]=lu;im[m&(Y>ay+.36*R)]=(255,226,110)
    # cabeza con ojos y colmillos
    hx,hy=P(mira*2,3.2);r=6.4*s
    for l in(-1,1):   # colmillos
        q=ab*4;m=pm([(hx+l*1.2*s,hy+3.6*s),(hx+l*4.0*s,hy+3.2*s),(hx+l*(3.6+q*.45)*s,hy+(7.0+q)*s),(hx+l*(1.8+q*.1)*s,hy+(9.4+q*1.3)*s)]);im[grow(m)]=MO[0];im[m]=(255,246,222);im[m&((X-hx)*l>3.0*s)]=(226,190,170)
    b=np.hypot(X-hx,(Y-hy)/.86)<r;im[grow(b)]=MO[0];im[b]=MO[1];im[b&(np.hypot(X-hx+s,(Y-hy+1.3*s)/.86)<r*.74)]=MO[2]
    for p,q,z in((-2.5,-.4,1.9),(2.5,-.4,1.9),(-4.6,-1.8,1.0),(4.6,-1.8,1.0),(-1.2,-3.0,.95),(1.2,-3.0,.95)):e=cir(hx+p*s,hy+q*s,z*s);im[grow(e)&b]=MO[0];im[e]=VE[2];im[cir(hx+(p+mira*.3)*s,hy+(q+.2)*s,z*s*.42)]=MO[0] if z>1.5 else VE[3]
    for p in(-2.5,2.5):im[cir(hx+(p-.7)*s,hy-1.2*s,.5*s)]=WH
def bas(f):
    im=new();cx,cy=174,88
    if f<16:
        fuegov(im,cx,cy+2,27,f,-1,VE,2,4.6)
        for i in range(3):t=((f+i*5.3)%16)/16;murci(im,cx-44-88*t,cy+(-24,20,-4)[i]*(1-.3*t)+4*sin(f*.8+i),8.5*(1-.45*t),f/2+i)
        q=random.Random(4)
        for i in range(10):t=(f/16+q.random())%1;x=cx-26-110*t;y=cy+q.uniform(-24,24);disc(im,x,y,2 if t<.4 else 1,VE[3] if i%2 else VE[2])
        calab(im,cx,cy,29,f*TAU/16,f);return im
    j=f-16
    if j>=1:impacto(im,cx,cy,46,2+(j-1)*2.0,VE,4,22)
    pica(im,cx,cy,j,74,NA,5,11)
    if j>=2:dulces(im,cx,cy,j*1.6,22,5.4,9,18,.5,3.1,10,(3.6,6.0))
    if 1<=j<9:
        for i in range(4):a=i*TAU/4+.5;r=16+9*j;murci(im,cx+cos(a)*r,cy+sin(a)*r*.8,11*(1-j/11),j+i)
    if j>6:limpia(im,(j-6)/5)
    return im
def hab(f):   # 176x148, centro 112,82
    im=new();cx,cy=112,82;fin=cl((f-58)/16);vi=1-fin
    if f<4:   # llega el tiro de seda
        t=(f+1)/4;x=cx-104*(1-t);S=[(x-46*z,cy+4*sin(z*7+f)) for z in np.linspace(0,1,24)];M=cinta_m(S,lambda z:3.4*(1-z)+.5);im[grow(M)]=SED[0];im[M]=SED[2];b=cir(x,cy,8);im[grow(b)]=SED[0];im[b]=SED[1];im[cir(x-2,cy-2,5)]=SED[2];return im
    g=min(1,(f-3)/7);tela(im,cx,cy,64,g,f,11,5,.96,.2,vi,max(0,1-abs(f-24)/4))
    pica(im,cx,cy,f-4,44,VE,3,9)
    if 5<=f<20:dulces(im,cx,cy,f-5,9,3.6,4,16,.4,1.6,6,(1.8,3.0))
    if 10<=f<50:   # la araña baja por su hilo, muerde y se va
        if f<23:t=(f-10)/13;y=-34+(cy-30+34)*t**1.5
        elif f<27:y=cy-30+(12,14,9,4)[f-23]
        elif f<34:y=cy-28+1.5*sin(f*.9)
        else:t=(f-34)/16;y=cy-28-100*t*t
        ab=1 if 18<f<24 else .15;im[(abs(X-cx-.7)<1.1)&(Y<y-20)]=SED[1];im[(abs(X-cx)<.6)&(Y<y-20)]=SED[2]
        if 23<=f<27 and f!=23:corona(im,cx,cy+34,34,f-23,VE,.26,.8,3,16)
        if f>=30:pass
        capu(im,cx,cy,f);arana(im,cx,y,1.35,f,ab,None,1,0,.0)
    else:capu(im,cx,cy,f)
    pica(im,cx,cy+2,f-23,60,VE,7,11)
    if 25<=f<48:dulces(im,cx,cy+4,f-25,14,4.4,14,20,.42,1.5,8,(2.0,3.4))
    if 24<=f<34:m=abs(np.hypot(X-cx,Y-cy)-(18+6.4*(f-23)))<2.6*(1-(f-23)/11)+.4;im[grow(m)]=VE[1];im[m]=VE[3]
    if f>62:limpia(im,(f-62)/13)
    return im
def capu(im,cx,cy,f):   # capullo de seda con moño
    if f<27:return
    k=min(1,(f-26)/7);v=1 if f<60 else 1;n=9;y0,y1=cy-24,cy+34;tm=0 if f<60 else (f-60)*.2;S_=1+ (.05*sin(f*1.7) if 33<f<56 else 0)
    for i in range(n):
        if (i+1)/n>k+.05:break
        y=y0+(y1-y0)*(i+.5)/n;w=(25*sin(pi*(.16+.70*(i+.5)/n))+3)*S_;b=[(cx-w+2*w*t,y+(3 if i%2 else -3)*(1-2*t)+4.4*sin(pi*t)) for t in np.linspace(0,1,34)];M=cinta_m(b,lambda t:4.3*(.75+.25*sin(pi*t)));im[grow(M)]=SED[0];im[M]=SED[1];M2=cinta_m([(p,q-1.3) for p,q in b],lambda t:2.0*(.6+.4*sin(pi*t)));im[M2]=SED[2]
    if f>=33:
        z=(1.7,1.35,1.1)[f-33] if f<36 else 1;y=cy+4
        for l in(-1,1):m=pm([(cx,y),(cx+l*17*z,y-10*z),(cx+l*17*z,y+9*z)]);im[grow(m)]=NA[0];im[m]=NA[2];im[m&(Y>y+2)]=NA[1]
        calab(im,cx,y,8.5*z,0,f)
        if f<37:estrella(im,cx,y,26-5*(f-33),WH,VE[2],0)
GO=[(46,8,20),(222,12,17),(96,14,23),(182,16,25),(140,10,28)]
def uls(f):   # 280x208, centro 140,104
    im=new();cx,cy=140,104;g=min(1,f/16);vi=1 if f<66 else cl(1-(f-66)/14)
    tela(im,cx,cy,146,g,f,16,7,.74,.1,vi,max(0,1-abs(f-52)/5))
    if f<26:
        for i in range(9):t=f/26;a=i*1.7;x=((i*47+f*(5+i%3*2))%(W+60))-30;murci(im,x,24+(i*29)%90+6*sin(f*.5+i),10+i%3*3,f/2+i)
    # lluvia de calabazas: caen y revientan entre 22 y 28
    LL=[(40,150,17,24),(92,166,14,26),(236,152,18,25),(188,168,15,27),(140,150,30,28),(66,128,11,30),(214,126,12,31),(118,172,10,32),(164,132,11,30)]
    for i,(x,y,R,t1) in enumerate(LL):
        t0=t1-13
        if t0<=f<t1:t=(f-t0)/13;yy=-40+(y+40-R*.4)*t**1.7;x0=x-26*(1-t);M=cinta_m([(x0-20*z*(.3+t),yy-R*3.4*z*(.4+t)) for z in np.linspace(0,1,24)],lambda z,R=R:R*.62*(1-z)+.3);im[grow(M)]=VE[0];im[M]=VE[1];im[cinta_m([(x0-20*z*(.3+t),yy-R*3.4*z*(.4+t)) for z in np.linspace(0,.7,20)],lambda z,R=R:R*.36*(1-z)+.3)]=VE[2];calab(im,x0,yy,R,f*.35*(1 if i%2 else -1),f)
        j=f-t1
        if 0<=j<22:
            corona(im,x,y+2,R*1.7,j,VE if i%2 else NA,.28,.9,i,20)
            if j>=1 and R>13:impacto(im,x,y-R*.5,R*1.25,j+1,VE if i%2 else NA,i,20)
            pica(im,x,y-R*.4,j,R*2.7,NA if i%2 else VE,i,10);dulces(im,x,y-R*.4,j if j>1 else -1,6 if R<16 else 10,4.2,i+30,22,.45,1.3,4,(2.2,3.8))
    if 30<=f<82:   # la araña gigante
        yf=172
        if f<46:t=(f-30)/16;y=-70+(88+70)*(1-(1-t)**2)*.62;ab=.1;p=None
        elif f<51:t=(f-46)/5;y=26+(118-26)*t**2;ab=1;p=None
        elif f<56:y=118+(8,10,5,2,0)[f-51];ab=.2;p=yf
        elif f<68:y=118+2*sin(f*.5);ab=.35+.3*sin(f*.9);p=yf
        else:t=(f-68)/14;y=118-230*t*t;ab=.1;p=None
        im[(abs(X-cx-1)<1.6)&(Y<y-44)]=SED[1];im[(abs(X-cx)<.9)&(Y<y-44)]=SED[2]
        if 51<=f<72:corona(im,cx,yf-2,104,f-51,VE,.24,.62,9,24)
        arana(im,cx,y,3.05,f,ab,p,1,.6*sin(f*.25) if f>54 else 0,.0)
    j=f-51
    pica(im,cx,146,j,138,VE,6,13) if j>=0 else None
    if 1<=j<16:
        for sq,v0 in((.42,11),(.9,8)):rr=30+v0*j;m=abs(np.hypot(X-cx,(Y-150)/sq)-rr)<4.6*(1-j/16)+.5;im[grow(m)]=VE[1];im[m]=WH if j<5 else VE[3]
    if 2<=j<30:dulces(im,cx,140,j,36,6.4,50,30,.36,1.45,22,(2.6,4.8))
    if 1<=j<22:
        for i in range(8):a=-pi+i*pi/7;r=30+7.5*j;murci(im,cx+cos(a)*r*1.2,140+sin(a)*r*.75,13*(1-j/26),j/1.5+i)
    if f>76:limpia(im,(f-76)/12)
    return im
FNS=dict(a=(bas,26),s=(hab,74),u=(uls,88))
if __name__=='__main__':corre('ovillo','truco',dict(a=9,s=10,u=10),dict(a=5,s=8,u=5))
