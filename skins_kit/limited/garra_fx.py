"""efectos de Freya "Dragona de magma" con el kit de ../../fx_kit. python3 garra_fx.py a|s|u  (o ver)
a = hachazo de lava · s = grieta de magma con colmillos y erupcion (golpes en cuadros 4, 13, 21) · u = 3 geiseres y el dragon que muerde (9, 19, 29, 46)"""
import os,sys
from PIL import ImageDraw
AQ=os.path.dirname(os.path.abspath(__file__));KIT=os.environ.get('FXKIT') or os.path.join(AQ,'..','..','fx_kit')
CUAL=sys.argv[1] if len(sys.argv)>1 else 'a';SZ_=dict(a=(128,112),s=(144,144),u=(224,160))[CUAL];os.environ['SZ']='%d,%d'%SZ_
_cwd,_f=os.getcwd(),__file__;os.chdir(KIT);__file__=os.path.join(os.getcwd(),'kit.py');exec(open('kit.py').read());exec(open('tajo.py').read());os.chdir(_cwd);__file__=_f;size(*SZ_)
pi=math.pi;sin,cos=math.sin,math.cos
MG=[(122,14,16),(222,50,18),(255,126,28),(255,212,84),(62,24,46),(66,50,66)]
FL=[(112,10,18),(206,40,18),(250,104,26),(255,186,58),(255,246,170)]
RO=[(24,14,24),(52,36,54),(88,66,92),(128,102,132)]   # obsidiana
def tr_(P,a,s,x,y,fx=1):c,d=cos(a),sin(a);return [(x+fx*s*(u*c-v*d),y+s*(u*d+v*c)) for u,v in P]
def gota(im,x,y,s,vx,vy,p=MG):   # gota de lava con cola
    if s<.8:disc(im,x,y,1,p[2]);return
    l=math.hypot(vx,vy)+.01;ux,uy=vx/l,vy/l;t=(X-x)*ux+(Y-y)*uy;n=-(X-x)*uy+(Y-y)*ux;d=np.where(t>0,s-np.hypot(t,n),s*np.clip(1+t/(s*3.2),0,1)-abs(n));im[grow(d>0)]=p[0];im[d>0]=p[1];im[d>s*.35]=p[2];im[d>s*.68]=p[3]
def roca(im,x,y,s,a,sd=0,lava=1):
    q=random.Random(sd);n=7;P_=[(cos(i*TAU/n+a)*s*q.uniform(.7,1.1),sin(i*TAU/n+a)*s*q.uniform(.6,1)) for i in range(n)];m=pm([(x+u,y+v) for u,v in P_])
    im[grow(m)]=RO[0];im[m]=RO[1];im[m&(Y<y-s*.15)&(X<x+s*.3)]=RO[2]
    if lava and s>3:im[m&(abs((X-x)*cos(a)+(Y-y)*sin(a)-s*.1*np.sin((X-x)*1.1))<.8)]=MG[2]
def salpica(im,cx,cy,j,n,v,sd=0,T=22,g=.55,up=1.,s=(1.6,3.6),pr=.25):   # gotas y piedras que saltan y caen
    q=random.Random(sd)
    for i in range(n):
        a=-pi/2+q.uniform(-1.15,1.15)*up;w=v*q.uniform(.45,1.1);d=q.uniform(0,2);t=j-d;z=q.uniform(*s);r=q.random()<pr;rot=q.uniform(-.5,.5)
        if not 0<=t<T*q.uniform(.6,1):continue
        vx,vy=cos(a)*w,sin(a)*w+g*t;x,y=cx+cos(a)*w*t,cy+sin(a)*w*t+g*t*t/2
        if y>H+4:continue
        (roca(im,x,y,z*1.25,rot*t,i+sd) if r else gota(im,x,y,z*(1-.55*t/T),vx,vy))
def geiser(im,cx,yb,h,w,f,k=1.,sd=0,p=MG,hongo=1.):   # columna de lava. k=1 entera, baja a 0 y se adelgaza
    if h<4 or w<1:return
    v=(yb-Y)/h;sw=4*np.sin(v*3.2+f*.5+sd);nz=fbm(X*.09+sd*3,Y*.055+f*.42,sd)-.5;nz2=fbm(X*.16+sd,Y*.10+f*.62,sd+4)-.5
    hw=w*(.62-.18*v+.46*hongo*np.exp(-((v-.93)/.16)**2)+.42*np.exp(-(v/.12)**2))*(1+.9*nz)+3.5*nz2;d=np.where((v<-.03)|(v>1.02+nz*.35),-9,hw-abs(X-cx-sw*np.clip(v,0,1)));e=w*(.11)
    m=d>0;im[grow(grow(m))&(d<=0)&(v>-.02)]=p[4];im[m]=p[0];im[d>e]=p[1];im[d>e*2.4]=p[2];q=d+w*.55*nz2;im[(q>w*.42)&m]=p[3];im[(q>w*.60)&m]=(255,248,196)
    c=m&(nz<-.20)&(d<w*.35);im[c]=p[4]   # costra que flota
def grietas(im,cx,cy,R,g,f,sd=0,n=9,sq=.30,vida=1.):   # grietas en el piso con lava viva
    q=random.Random(sd);M=np.zeros((H,W),bool);N=np.zeros((H,W),bool)
    for i in range(n):
        a=i*TAU/n+q.uniform(-.25,.25);L=R*q.uniform(.65,1.05);x,y=cx,cy;m=6
        for z in range(m):
            b=a+q.uniform(-.55,.55);l=L/m;x2,y2=x+cos(b)*l,y+sin(b)*l*sq
            if (z+1)/m<=g+.001:
                wd=2.7*(1-z/m)+.7;N|=line((x,y),(x2,y2),wd+1.1);M|=line((x,y),(x2,y2),wd)
                if z==2 and q.random()<.7:c=b+q.choice((-1,1))*.8;N|=line((x2,y2),(x2+cos(c)*l*1.2,y2+sin(c)*l*1.2*sq),1.7);M|=line((x2,y2),(x2+cos(c)*l*1.2,y2+sin(c)*l*1.2*sq),.9)
            x,y=x2,y2
    im[grow(N)]=RO[0];im[N]=MG[0] if vida>.25 else RO[1];r=np.hypot((X-cx),(Y-cy)/sq)/R;pu=.5+.5*np.sin(r*7-f*.7)
    if vida>.12:im[M]=MG[1];im[M&(r+.25*pu<vida*1.05)]=MG[2];im[M&(r+.3*pu<vida*.62)]=MG[3]
def colmillo(im,x,yb,h,w,inc,k,sd=0,f=0):   # pico de obsidiana con vetas de lava. k=que tanto salio
    if k<=0:return
    hh=h*k;tx=x+inc*k;P_=[(x-w,yb),(x-w*.62+inc*.35*k,yb-hh*.45),(tx,yb-hh),(x+w*.55+inc*.5*k,yb-hh*.5),(x+w,yb)];m=pm(P_);l=pm([(x-w,yb),(x-w*.62+inc*.35*k,yb-hh*.45),(tx,yb-hh),(x-w*.05+inc*.4*k,yb-hh*.4),(x-w*.1,yb)])
    im[grow(m)]=RO[0];im[m]=RO[1];im[l&m]=RO[2];im[l&m&(X<x-w*.45+inc*(yb-Y)/max(1,h))]=RO[3];z=fbm(X*.16+sd,Y*.13+sd*2,sd)-.5;ve=abs(z)<.05;v=(yb-Y)/max(1,hh)
    im[m&ve]=MG[2];im[m&ve&(np.sin(v*6-f*.6+sd)>.2)]=MG[3];im[m&(v<.16+.1*np.sin(X*.8+f*.5))]=MG[1];im[m&(v<.07)]=MG[2]
def limpia(im,k,y0=0):   # se deshace en cuadritos
    if k>0:n=_nb();im[(n<k)]=G
def brasas(im,cx,cy,rx,h,f,n,sd=0,k=1.):
    q=random.Random(sd)
    for i in range(n):
        t=(f*q.uniform(.018,.04)+q.random())%1;x=cx+q.uniform(-1,1)*rx+3*sin(f*.2+i);y=cy-h*t
        if q.random()<k and t<.9:disc(im,x,y,2 if t<.3 and i%3==0 else 1,MG[3] if t<.4 else MG[2] if t<.7 else MG[1])
# ------------------------------------------------ basico: hachazo de lava
def bas(f):
    im=new();cx,cy=82,60
    if f<20:tajo(im,('arc',cx-8,cy+2,47,-2.75,1.15,.86),f,20,FL,30,3,.34,1.2,3,22,20)
    if 1<=f<6:tajo(im,('arc',cx-4,cy+4,30,-2.4,1.3,.8),f-1,12,FL,14,9,.3,1.2,2,6,6)
    if 1<=f<4:   # golpe
        s=(20,26,18)[f-1];n=9;q=random.Random(4);P_=[(cx+cos(i*pi/n)*s*(q.uniform(.9,1.35) if i%2==0 else .42),cy+sin(i*pi/n)*s*(q.uniform(.9,1.2) if i%2==0 else .42)) for i in range(n*2)];m=pm(P_);pinta(im,m,WH if f==1 else NEG if f==2 else MG[3],MG[2])
    if f>=2:salpica(im,cx,cy+4,f-2,17,5.4,5,22,.50,1.25,(1.5,3.4),.3)
    if f>=8:brasas(im,cx,cy+30,34,56,f,int(16*(1-(f-8)/18)),3)
    if f>21:limpia(im,(f-21)/5)
    return im
# ------------------------------------------------ habilidad: grieta de magma
def hab(f):
    im=new();cx,cy=72,126;vi=1 if f<34 else cl(1-(f-34)/16);g=eo((f+1)/6)
    grietas(im,cx,cy,64,g,f,2,10,.27,vi)
    if 3<=f<22:corona(im,cx,cy,30,f-3,MG,.30,.8,3,18)
    if 4<=f<20:k=f-4;h=62*(eo((k+1)/3) if k<6 else 1-eo((k-6)/9));geiser(im,cx+4,cy+2,h,13*(1 if k<6 else 1-(k-6)/11),f,1,1,hongo=.9)
    C=[(-36,2,50,10,-13),(34,3,56,11,12),(-15,-5,40,8,-6),(17,-6,44,8,7),(-54,6,30,7,-12),(54,7,32,7,13)]
    K=lambda i:(eo((f-12-i%2)/2.5) if f<40 else 1-eo((f-40-i)/12)) if f>=12+i%2 else 0
    for i in(2,3):dx,dy,h,w,inc=C[i];colmillo(im,cx+dx,cy+dy,h,w,inc,K(i),i,f)
    if 20<=f<46:
        k=f-20;h=118*(eo((k+1)/3) if k<9 else 1-eo((k-9)/14));geiser(im,cx,cy+3,h,26*(1.15 if k<2 else 1 if k<9 else 1-(k-9)/18),f,1,5)
        if k<2:pinta(im,pm([(cx+cos(i*pi/10)*(64 if i%2==0 else 24),cy-34+sin(i*pi/10)*(60 if i%2==0 else 24)) for i in range(20)]),WH if k==0 else NEG,MG[2])
        if k<20:corona(im,cx,cy+2,50,k,MG,.28,.9,7,20)
    for i in(4,5,0,1):dx,dy,h,w,inc=C[i];colmillo(im,cx+dx,cy+dy,h,w,inc,K(i),i,f)
    if 13<=f<17:
        for i in(0,1):dx,dy,h,w,inc=C[i];estrella(im,cx+dx+inc,cy+dy-h,(12,15,9,5)[f-13],WH,MG[2])
    if f>=4:salpica(im,cx,cy-6,f-4,12,5,3,18,.55,1)
    if f>=13:salpica(im,cx,cy-4,f-13,12,6,8,18,.55,1.2,(1.5,3),.6)
    if f>=21:salpica(im,cx,cy-60,f-21,24,6.2,11,28,.50,1.5,(1.8,4.2),.35)
    if f>=24:brasas(im,cx,cy,52,110,f,int(26*(1-(f-24)/32)),5)
    if f>47:limpia(im,(f-47)/9)
    return im
# ------------------------------------------------ ulti: el dragon de magma
def piel(im,m,a,s,x,y,f,sd=0,luz=1,piedra=0.):   # escamas de obsidiana con vetas vivas, pegadas a la pieza
    c,d=cos(-a),sin(-a);u=((X-x)*c-(Y-y)*d)/s;v=((X-x)*d+(Y-y)*c)/s;im[grow(m)]=RO[0];im[m]=RO[1];up=m&~np.roll(m,int(4*s),0);im[up]=RO[2];im[m&~np.roll(m,int(2*s),0)]=RO[3]
    n=fbm(u*.105+sd,v*.13+sd*1.7,sd)-.5;ve=m&(abs(n)<.034);lo=m&~np.roll(m,-int(3*s),0)
    if piedra<1:
        im[ve]=MG[1];im[ve&(np.sin(u*.22-f*.55)>-.25)]=MG[2];im[ve&(np.sin(u*.22-f*.55)>.55)]=MG[3]
        if luz:im[lo]=MG[0];im[m&~np.roll(m,-1,0)]=MG[2]
    else:im[ve]=RO[0]
CR=[(-16,-6),(-13,-18),(-2,-26),(10,-25),(20,-17),(34,-14),(48,-15),(58,-9),(61,-1),(56,4),(42,2),(28,4),(12,6),(0,8),(-12,6)]
MD=[(-12,3),(4,8),(24,11),(42,9),(52,4),(56,9),(48,17),(28,22),(6,20),(-9,14)]
C1=[(-4,-22),(-20,-33),(-38,-35),(-56,-50),(-51,-28),(-34,-19),(-10,-9)];C1p=[(-44,-39),(-58,-52),(-51,-28),(-44,-26)]
C2=[(-12,-7),(-30,-13),(-46,-8),(-32,0),(-12,5)];C2p=[(-34,-12),(-48,-8),(-35,-1)]
def dragon(im,hx,hy,th,ab,f,bx_,by_,cx_,cy_,sc=1.,piedra=0.,rug=0):
    B=[((1-t)**2*bx_+2*t*(1-t)*cx_+t*t*(hx-8*cos(th)),(1-t)**2*by_+2*t*(1-t)*cy_+t*t*(hy-8*sin(th))) for t in np.linspace(0,1,34)]
    # crin de fuego a lo largo del lomo
    if piedra<1:
        for i in range(3,32,2):
            (x0,y0),(x1,y1)=B[i-1],B[i+1];l=math.hypot(x1-x0,y1-y0)+.01;nx,ny=(y1-y0)/l,-(x1-x0)/l
            if nx>0:nx,ny=-nx,-ny
            x,y=B[i];r=(20-7*i/33)*sc;h=(15+6*sin(f*.9+i*1.7))*sc;P_=[(x+nx*r*.5-(x1-x0)/l*7,y+ny*r*.5-(y1-y0)/l*7),(x+nx*(r+h)-(x1-x0)/l*5*sin(f*.6+i),y+ny*(r+h)-5),(x+nx*r*.5+(x1-x0)/l*7,y+ny*r*.5+(y1-y0)/l*7)];m=pm(P_);im[grow(m)]=MG[0];im[m]=MG[1];im[pm([(a*.6+x*.4+nx*r*.35,b*.6+y*.4+ny*r*.35) for a,b in P_])]=MG[2]
    M=np.zeros((H,W),bool);BE=np.zeros((H,W),bool)
    for i,(x,y) in enumerate(B):
        r=(20-7*i/33)*sc;M|=np.hypot(X-x,Y-y)<r
        (x0,y0),(x1,y1)=B[max(0,i-1)],B[min(33,i+1)];l=math.hypot(x1-x0,y1-y0)+.01;nx,ny=-(y1-y0)/l,(x1-x0)/l
        if nx<0:nx,ny=-nx,-ny
        BE|=(np.hypot(X-x-nx*r*.55,Y-y-ny*r*.55)<r*.52)
    piel(im,M,.6,sc,bx_,by_,f,3,1,piedra);b=M&BE;n=int(0)
    al=np.zeros((H,W))+99
    for i,(x,y) in enumerate(B):d=np.hypot(X-x,Y-y);k=d<al;al=np.where(k,d,al);n=np.where(k,i,n)
    if piedra<1:im[b]=MG[1];im[b&(n%4<2)]=MG[2];im[b&(n%4==0)]=RO[0]
    else:im[b]=RO[2];im[b&(n%4==0)]=RO[0]
    au,al_=th-ab*.42,th+ab*.62;T=lambda P_,a:tr_(P_,a,sc,hx,hy)
    # cuerno de atras y boca encendida
    for P_,Pp in((C2,C2p),):m=pm(T(P_,au));piel(im,m,au,sc,hx,hy,f,8,0,1);q=pm(T(Pp,au));im[q&m]=MG[2] if piedra<1 else RO[3]
    if ab>.18:
        a=T([(-4,6),(16,4),(40,1),(55,2)],au);c=T([(50,8),(34,12),(14,11),(-4,8)],al_);m=pm(a+c);im[m]=(70,8,16);
        if piedra<1:
            z=fbm(X*.12-f*.5,Y*.12+f*.2,5);im[m&(z>.42)]=MG[0];d=np.hypot(X-hx-10*cos(th),Y-hy-10*sin(th));im[m&(d+z*22<36*sc)]=MG[1];im[m&(d+z*22<28*sc)]=MG[2];im[m&(d+z*22<20*sc)]=MG[3]
    m=pm(T(MD,al_));piel(im,m,al_,sc,hx,hy,f,6,1,piedra)
    for u,l in((50,11),(41,8),(32,7),(23,6)):q=pm(T([(u-3.4,10),(u+.5,10-l),(u+3.4,9)],al_));im[grow(q)]=RO[0];im[q]=(255,240,206)
    m=pm(T(CR,au));piel(im,m,au,sc,hx,hy,f,1,1,piedra)
    for u,l in((53,13),(44,8),(35,8),(26,7),(17,6)):q=pm(T([(u-3.6,1),(u-.5,2+l),(u+3.6,1)],au));im[grow(q)&~m]=RO[0];im[q]=(255,240,206)
    m=pm(T(C1,au));piel(im,m,au,sc,hx,hy,f,8,0,1);q=pm(T(C1p,au));im[q&m]=MG[2] if piedra<1 else RO[3]
    if piedra<1:im[pm(T([(-52,-46),(-58,-52),(-51,-34)],au))]=MG[3]
    m=pm(T([(46,-14),(54,-26),(57,-10)],au));im[grow(m)]=RO[0];im[m]=RO[2]   # cuernito de la nariz
    m=pm(T([(4,-20),(22,-16),(30,-10),(16,-11),(6,-13)],au));im[m]=RO[0]
    e=pm(T([(8,-14),(20,-13),(24,-8),(12,-8)],au));im[grow(e)]=RO[0];im[e]=(255,240,150) if piedra<1 else RO[1]
    if piedra<1:im[pm(T([(15,-13),(17,-13),(17,-8),(15,-8)],au))]=MG[0];x,y=T([(18,-15)],au)[0];(estrella(im,x,y,7+3*sin(f*.8),MG[3],MG[1]) if rug else None)
    x,y=T([(54,-6)],au)[0];disc(im,x,y,2,MG[2] if piedra<1 else RO[0])
def poza(im,cx,cy,rx,f,frente,vi=1.,sq=.17):   # lago de lava con placas de costra; frente=1 solo la mitad de adelante
    r=np.sqrt(((X-cx)/rx)**2+((Y-cy)/(rx*sq))**2);z=fbm(X*.07+cos(f*.06)*2+9,Y*.26+f*.05,2)-.5;d=r+z*.22;h=(Y>=cy) if frente else (Y<cy);m=(d<1)&h
    im[(d<1.09)&(d>=1)&h]=RO[0];im[m]=MG[0];im[m&(d<.93)]=MG[1];im[m&(d<.80)]=MG[2];im[m&(d<.50)&(z>-.02)]=MG[3];c=fbm(X*.10-f*.03,Y*.34+4,7);im[m&(c>.60-.35*(1-vi))]=RO[1];im[m&(c>.66-.35*(1-vi))]=RO[2] if vi<.5 else RO[1]
def kf(f,K):   # interpola entre cuadros clave
    for (a,A),(b,Bb) in zip(K,K[1:]):
        if a<=f<=b:t=(f-a)/(b-a);t=t*t*(3-2*t);return [u+(w-u)*t for u,w in zip(A,Bb)]
    return K[-1][1] if f>K[-1][0] else K[0][1]
KD=[(24,(66,176,-1.35,.1,60)),(31,(70,74,-.85,.75,34)),(34,(68,58,-.32,1.25,24)),(40,(66,56,-.28,1.3,22)),(43,(58,50,-.42,1.35,14)),(45,(108,82,.42,1.3,40)),(46,(124,104,.50,.10,56)),(49,(127,109,.52,.04,58)),(55,(124,106,.46,.16,56)),(90,(124,106,.46,.16,56))]
_ST=None
def uls(f):
    global _ST
    im=new();cx,cy=112,144;g=eo((f+1)/8);vi=1 if f<58 else cl(1-(f-58)/16);poza(im,cx,cy,96*g,f,0,vi)
    for x0,t0,h,w,sd in((52,8,92,17,1),(172,18,98,18,2)):
        if t0<=f<t0+20:
            k=f-t0;hh=h*(eo((k+1)/3) if k<7 else 1-eo((k-7)/11));geiser(im,x0,cy+1,hh,w*(1.2 if k<2 else 1 if k<7 else 1-(k-7)/16),f,1,sd)
            if k in(1,2):pinta(im,pm([(x0+cos(i*pi/9)*(40 if i%2==0 else 15),cy-26+sin(i*pi/9)*(38 if i%2==0 else 15)) for i in range(18)]),WH if k==1 else NEG,MG[2])
            corona(im,x0,cy,28,k,MG,.26,.9,sd,18)
    if 28<=f<32:pinta(im,pm([(66+cos(i*pi/10)*((50,64,44,26)[f-28] if i%2==0 else 18),cy-22+sin(i*pi/10)*((44,58,40,22)[f-28] if i%2==0 else 18)) for i in range(20)]),WH if f==28 else MG[3],MG[2])
    if 24<=f<74:
        hx,hy,th,ab,kx=kf(min(f,56),KD);pd=0. if f<56 else 1.
        if 33<=f<41:hx+=1.5*sin(f*2.4);ab+=.08*sin(f*1.7)
        if f<56:
            if 28<=f<50:   # anillo al salir
                corona(im,64,cy,44,f-28,MG,.24,1.1,5,22)
            t=new();dragon(t,hx,hy,th,ab,f,60,168,kx,96,1.,0.,1 if 33<=f<46 else 0)
        else:t=new();dragon(t,hx,hy,th,ab,56,60,168,kx,96,1.,1.)
        m=~((t==np.array(G)).all(2))&(Y<cy+2)
        if f>=56:   # se vuelve piedra y se cae a pedazos
            k=(f-56)/17;n=np.kron(np.random.default_rng(8).random((H//7+1,W//7+1)),np.ones((7,7)))[:H,:W];de=cl(k*1.3-.15);ca=np.zeros((H,W),bool);o=im
            for by in range(0,H,7):
                for bx1 in range(0,W,7):
                    b=n[by,bx1];s=(slice(by,min(H,by+7)),slice(bx1,min(W,bx1+7)))
                    if not m[s].any():continue
                    u=de*1.5-b*.5-(1-(by/H))*.0
                    if u<=0:o[s][m[s]]=t[s][m[s]];continue
                    dy=int(70*u*u+3*u);dx=int((b-.5)*26*u);y0,x0=by+dy,bx1+dx
                    if y0>=cy-2 or x0<0 or x0+7>W:continue
                    q=t[s];mm=m[s];y1=min(H,y0+q.shape[0]);qq=q[:y1-y0];ww=mm[:y1-y0];o[y0:y1,x0:x0+q.shape[1]][ww]=qq[ww]
        else:im[m]=t[m]
        if 33<=f<42:   # rugido
            for z in range(3):
                k=((f-33)+z*3)/9
                if 0<k<1.1:a=np.arctan2(Y-hy-6,X-hx-44);r=np.hypot(X-hx-30,Y-hy-4);mm=(abs(r-20-64*k)<1.6*(1.2-k))&(np.cos(a-th)>.62);im[mm]=MG[3] if k<.5 else MG[2]
        if 45<=f<49:   # mordida
            x,y=154,122;s=(58,78,52,30)[f-45]
            if f in(46,47):pinta(im,pm([(x+cos(i*pi/11)*(s if i%2==0 else s*.36),y+sin(i*pi/11)*(s*.8 if i%2==0 else s*.3)) for i in range(22)]),WH if f==46 else NEG,MG[2]);im[m&(X<150)]=t[m&(X<150)]
    if 46<=f<70:corona(im,152,cy-2,54,f-46,MG,.26,1.0,9,24)
    poza(im,cx,cy,96*g,f,1,vi)
    if 9<=f:salpica(im,52,cy-30,f-9,14,5.6,1,20,.5,1.2)
    if 19<=f:salpica(im,172,cy-30,f-19,14,5.6,2,20,.5,1.2)
    if 28<=f:salpica(im,62,cy-10,f-28,16,6.4,3,22,.5,1.1,(1.8,4),.45)
    if 46<=f:salpica(im,154,cy-22,f-46,30,7,4,28,.5,1.5,(1.8,4.6),.4)
    brasas(im,cx,cy,96,130,f,int(30*g*(1 if f<60 else cl(1-(f-60)/26))),6)
    if f>74:limpia(im,(f-74)/13)
    return im
F_=dict(a=(bas,26),s=(hab,56),u=(uls,88))
if __name__=='__main__':
    fn,n=F_[CUAL];L=[fn(f) for f in range(n)];R=resplandor(L,(110,56,24));c=10;S=np.zeros((H*-(-n//c),W*c,4),np.uint8)
    for i,q in enumerate(R):S[i//c*H:i//c*H+H,i%c*W:i%c*W+W]=q
    sal=os.environ.get('SAL','/tmp/sk/fx/');Image.fromarray(S).save(sal+f'px_garra_magma_{CUAL}.webp',lossless=True,quality=90,method=5);print(CUAL,n,W,H,os.path.getsize(sal+f'px_garra_magma_{CUAL}.webp')//1024,'KB')
    V_=eval(sys.argv[2]) if len(sys.argv)>2 else range(0,n,max(1,n//24));V_=list(V_);z=2;cc_=8 if CUAL!='u' else 6;O=Image.new('RGB',(W*z*cc_,H*z*-(-len(V_)//cc_)),(86,92,120))
    for i,f in enumerate(V_):q=Image.fromarray(R[f]).resize((W*z,H*z),0);O.paste(q,(i%cc_*W*z,i//cc_*H*z),q);ImageDraw.Draw(O).text((i%cc_*W*z+3,i//cc_*H*z+2),str(f),fill=(255,255,0))
    O.save(f'/tmp/sk/fx/v_{CUAL}.png')
