"""efectos de Brisa "Capitana del cielo" con el kit de ../../fx_kit. python3 brisa_fx.py a|s|u  (o ver)
a = bala de cañon con viento (16 de vuelo + 10 de golpe) · s = torbellino con monedas y plumas (golpes 12, 24, 36) · u = barco pirata volador, 5 cañonazos y uno gigante (40, 53, 68, 82, 96, 113)"""
import os,sys
from PIL import ImageDraw
AQ=os.path.dirname(os.path.abspath(__file__));KIT=os.environ.get('FXKIT') or next(p for p in (os.path.join(AQ,'..','..','fx_kit'),'/home/claude/heroes/fx_kit') if os.path.isdir(p))
CUAL=sys.argv[1] if len(sys.argv)>1 else 'a';SZ_=dict(a=(264,176),s=(128,112),u=(290,190))[CUAL];os.environ['SZ']='%d,%d'%SZ_
_cwd,_f=os.getcwd(),__file__;os.chdir(KIT);__file__=os.path.join(os.getcwd(),'kit.py');exec(open('kit.py').read());exec(open('tajo.py').read());os.chdir(_cwd);__file__=_f;size(*SZ_)
pi=math.pi;sin,cos=math.sin,math.cos
VT=[(8,50,86),(16,118,152),(64,210,208),(206,252,240),(255,206,84),(70,112,124)]   # viento turquesa con orilla de oro
VO=[(120,60,12),(236,146,28),(255,212,84),(255,252,220),(64,214,214),(110,92,70)]   # polvora dorada con orilla turquesa
OR=[(96,48,10),(196,118,22),(250,186,48),(255,232,128),(255,252,222)]
FE=[(12,14,26),(34,40,62),(66,78,108),(122,140,172),(214,228,244)]   # fierro
MA=[(34,14,14),(92,42,26),(140,72,38),(186,108,56),(226,160,96)]   # madera
def moneda(im,x,y,s,fa):
    w=max(.9,s*abs(cos(fa)));m=((X-x)/w)**2+((Y-y)/s)**2<=1
    if s<2:im[m]=OR[2];return
    im[grow(m)]=OR[0];im[m]=OR[2];im[m&(X<x-w*.15)]=OR[3];im[m&(Y>y+s*.45)]=OR[1]
    if w>s*.6:im[((X-x)/w)**2+((Y-y)/s)**2<=.22]=OR[1]
def pluma(im,x,y,s,a,p=VT):
    m=pm(tr([(-1.1,0),(-.6,-.34),(.2,-.36),(.95,-.1),(1.1,0),(.7,.22),(.35,.14),(.1,.34),(-.3,.18),(-.6,.26)],a,s,x,y))
    if s<4:im[m]=p[3];return
    im[grow(m)]=p[0];im[m]=WH;im[m&(((Y-y)*cos(a)-(X-x)*sin(a))>s*.05)]=p[2];im[line((x-cos(a)*s*1.4,y-sin(a)*s*1.4),(x+cos(a)*s*.7,y+sin(a)*s*.7),.7)]=p[1]
def bala(im,x,y,R,f,cara=1):   # bala de fierro con cincho de oro
    d=np.hypot(X-x,Y-y);m=d<R;im[grow(m)]=FE[0];im[m]=FE[1];im[m&(np.hypot(X-x+R*.18,Y-y+R*.2)<R*.80)]=FE[2]
    a=f*.40;u=((X-x)*cos(a)+(Y-y)*sin(a))/R;v=(-(X-x)*sin(a)+(Y-y)*cos(a))/R
    if R>7:c=m&(abs(v+.0-.25*(u*u-1))<.15);im[c]=OR[2];im[c&(v>.25*(u*u-1)+.04)]=OR[1];im[m&(np.hypot(u-.0,v-.62)<.13)]=OR[3];im[m&(np.hypot(u,v+.78)<.12)]=OR[3]
    im[np.hypot(X-x+R*.40,Y-y+R*.44)<R*.26]=FE[3];im[np.hypot(X-x+R*.46,Y-y+R*.50)<R*.14]=FE[4]
def helice(im,x0,y0,L_,A0,f,frente,p=VT,n=3,w=4.2,vuel=1.15):   # hebras de viento enrolladas detras de la bala
    for i in range(n):
        ph=i*TAU/n-f*TAU/8;N=240;S=[[]]
        for k in range(N):
            t=k/(N-1);an=ph+t*vuel*TAU;A=A0*(1+.25*sin(pi*t))*(1-t*.55);fr=cos(an)>0
            if fr==bool(frente):S[-1].append((x0-L_*t,y0+sin(an)*A,t))
            elif S[-1]:S.append([])
        for s in S:
            if len(s)<3:continue
            M=np.zeros((H,W),bool);C=np.zeros((H,W),bool)
            for x,y,t in s:r=w*(1-t)**.7*(.35+.65*abs(sin(t*7+i*1.3+.6)))*min(1,t*9+.25);(M.__ior__(np.hypot(X-x,Y-y)<max(.6,r)),C.__ior__(np.hypot(X-x,Y-y+r*.3)<r*.5) if r>1.2 else 0)
            im[grow(M)]=p[0];im[M]=p[2] if frente else p[1];im[C]=WH if frente else p[2]
def limpia(im,k):
    if k>0:im[_nb()<k]=G
def suelta(im,cx,cy,j,n,v,sd=0,T=24,g=.4,up=1.2,mon=.6,s=(2.2,3.6)):   # monedas y plumas que saltan
    q=random.Random(sd)
    for i in range(n):
        a=-pi/2+q.uniform(-1,1)*up;w=v*q.uniform(.4,1.1);t=j-q.uniform(0,2);z=q.uniform(*s);mo=q.random()<mon;r=q.uniform(-.4,.4);tt=T*q.uniform(.6,1)
        if not 0<=t<tt:continue
        if mo:x,y=cx+cos(a)*w*t,cy+sin(a)*w*t+g*t*t/2;y=y if y<H-10 else H-10-abs(sin((y-H)*.3))*3;moneda(im,x,y,z*(1 if t<tt*.75 else .7),t*.75+i)
        else:e=eo(t/tt);x,y=cx+cos(a)*w*7*e+4*sin(t*.35+i),cy+sin(a)*w*6*e+t*.55;pluma(im,x,y,z*2.1*(1-.5*t/tt),r+a+.5*sin(t*.35+i))
def pica(im,x,y,j,R,p=VT,sd=0,n=10):   # golpe blanco y negro
    if not 0<=j<4:return
    q=random.Random(sd);s=(1,1.25,.8,.45)[j]*R;pinta(im,pm([(x+cos(i*pi/n+.15)*s*(q.uniform(.85,1.25) if i%2==0 else .36),y+sin(i*pi/n+.15)*s*(q.uniform(.8,1.1) if i%2==0 else .34)) for i in range(n*2)]),WH if j==0 else NEG if j==1 else p[3],p[4])
# ------------------------------------------------ basico
def bas(f):
    im=new();cx,cy=174,88
    if f<16:
        helice(im,cx-6,cy,128,33,f,0)
        for i in range(5):   # plumas y monedas que arrastra
            t=((f+i*3.2)%16)/16;x=cx-24-112*t;y=cy+(20-8*t)*sin(i*2.4+f*TAU/16);(moneda(im,x,y,4.6*(1-.4*t),f*TAU/16+i) if i%2 else pluma(im,x,y,9*(1-.35*t),.3*sin(f*TAU/8+i)))
        r=np.hypot(X-cx+4,(Y-cy)/1.05);a=np.arctan2(Y-cy,X-cx);m=(r<37+1.5*sin(f*TAU/8))&(r>30+abs(a)*4.5)&(abs(a)<1.35);im[grow(m)]=VT[0];im[m]=VT[2];im[m&(r>33.5+abs(a)*2.2)]=WH   # ola de choque adelante
        bala(im,cx,cy,24,f*TAU/16/.40)
        helice(im,cx-6,cy,128,33,f,1)
        return im
    j=f-16
    if j>=1:impacto(im,cx,cy,46,2+(j-1)*2.0,VT,3,22)
    pica(im,cx,cy,j,74,VT,2,11)
    if j>=2:suelta(im,cx,cy,j*1.7,18,6.2,4,18,.5,3.1,.55,(3.6,5.4))
    if j>=1:
        for i in range(3):e=eo(j/6);pinta(im,cinta_m([(cx+cos(i*2.1+t*2.0+j*.25)*(20+52*e)*(.7+.3*t),cy+sin(i*2.1+t*2.0+j*.25)*(20+52*e)*(.7+.3*t)) for t in np.linspace(0,1,50)],lambda t,j=j:4.2*(1-j/10)*sin(pi*t)+.3,0,1,max(0,(j-4)/6)),WH,VT[1])
    if j>6:limpia(im,(j-6)/5)
    return im
# ------------------------------------------------ habilidad: torbellino
def torb(im,cx,yb,h,w,f,fr=0,p=VT):
    if h<6:return
    C=lambda v:cx+(4.5*np.sin(v*3.2-f*.21))*v;HW=lambda v:w*(.13+.87*np.clip(v,0,1)**1.35)
    for lado in(0,1):
        if lado==1:
            v=(yb-Y)/h;hw=HW(v)*(1+.07*np.sin(v*15-f*.8));u=(X-C(v))/np.maximum(hw,.5);m=(abs(u)<1)&(v>=0)&(v<=1);an=np.arcsin(np.clip(u,-1,1))
            z=.62*fbm(an*1.15-f*.42+9,v*4.6+an*.9-f*.03,1)+.38*fbm(an*2.6-f*.62,v*10+an*1.5,4)-.10*u-.04
            to=((X-C(1))/w)**2+((Y-yb+h)/(w*.20))**2;tp=to<1;mm=m|tp;im[grow(mm)]=p[0]
            im[m]=p[1];im[m&(z<.33)]=p[0];im[m&(z>.47)]=p[2];im[m&(z>.58)]=p[3];im[m&(z>.70)]=WH;g=abs(fbm(an*.9-f*.42+3,v*3.1+an*1.2,8)-.5)<.022;im[m&g]=p[4]
            a=np.arctan2((Y-yb+h)/(w*.20),X-C(1));im[tp]=p[2];im[to<.80]=p[1];im[to<.62]=p[0];s=np.sin(a*2+np.sqrt(to)*7-f*.55);im[(to<.80)&(s>.55)]=p[2];im[(to<.92)&(to>.72)&(s>-.2)]=WH
        for i in range(6):   # hebras que lo rodean
            v=((i*.618+f*.011)%1)*.94+.06;y=yb-h*v;r=float(HW(v))*1.22+2;a0=i*1.9-f*.40;c=float(C(np.array(v)));P_=[]
            for k in range(34):
                a=a0+k/33*2.7
                if (sin(a)>0)==bool(lado):P_.append((c+cos(a)*r,y+sin(a)*r*.24))
            if len(P_)>4:M=cinta_m(P_,lambda t:.3+1.7*sin(pi*t),0,1);im[grow(M)]=p[0];im[M]=WH if i%3 else p[4]
def nubes(im,cx,cy,R,f,k,n=7,p=VT):   # polvo de nube al pie
    for i in range(n):
        a=i*TAU/n+f*.16;x,y=cx+cos(a)*R,cy+sin(a)*R*.28;r=(5.5+1.5*sin(f*.4+i*2))*k
        if r<1:continue
        m=cir(x,y,r);im[grow(m)]=p[0];im[m]=p[2];im[m&cir(x-1,y-1.5,r*.8)]=p[3];im[m&cir(x-1.5,y-2.2,r*.45)]=WH
def hab(f):
    im=new();cx,cy=64,102;k=eo((f+1)/8)*(1 if f<44 else 1-.25*(f-44)/22);pu=max(0,1-min([f-h for h in(12,24,36) if f>=h] or [9])/5);h=88*k;w=(35+5*pu)*k
    if f<44:nubes(im,cx,cy,21*k,f,k,4)
    torb(im,cx,cy,h,w,f)
    for i in range(9):   # monedas y plumas que dan vueltas
        v=((i*.37+f*.013)%1)*.85+.08;a=i*2.4+f*.34;r=w*(.13+.87*v**1.35)*1.28+4;x,y=cx+cos(a)*r+4.5*sin(v*3.2-f*.21)*v,cy-h*v+sin(a)*r*.25
        if f>4 and sin(a)>-.15 and f<54:(moneda(im,x,y,3.3,f*.5+i) if i%3 else pluma(im,x,y,6.5,a+1.2))
    if f<48:nubes(im,cx,cy+3,24*k,f+9,k,5)
    for z,h0 in enumerate((12,24,36)):
        j=f-h0
        if j<0:continue
        if j<16:corona(im,cx,cy-1,(30,34,42)[z],j,VT,.26,.7,z,16)
        pica(im,cx+(-6,8,0)[z],cy-(30,44,38)[z],j,(30,34,48)[z],VT,z,10)
        suelta(im,cx,cy-34,j if j>1 else -1,(8,9,18)[z],(3.4,3.6,4.6)[z],z+3,20,.42,1.5,.7,(2.2,3.2))
        if 2<=j<8:pinta(im,cinta_m([(cx+cos(t*TAU*.8+j*.5+z)*(18+4*j),cy-36+sin(t*TAU*.8+j*.5+z)*(18+4*j)*.6) for t in np.linspace(0,1,50)],lambda t,j=j:2.6*(1-j/9)*sin(pi*t)+.3),WH,VT[1])
    if f>50:limpia(im,(f-50)/14)
    return im
# ------------------------------------------------ ulti: el barco pirata volador
def barco(im,ox,oy,a,f,disp=(),luz=0.):   # ox,oy = centro del casco; mira a la derecha
    T=lambda P_:tr(P_,a,1,ox,oy);pt=lambda x,y:T([(x,y)])[0];w=f*.32
    def pl(P_,c,o=None):m=pm(T(P_));(im.__setitem__(grow(m),o) if o else 0);im[m]=c;return m
    def ln(A_,c,r=1.0,o=None):m=np.zeros((H,W),bool);Q=T(A_);[m.__ior__(line(Q[i],Q[i+1],r)) for i in range(len(Q)-1)];(im.__setitem__(grow(m),o) if o else 0);im[m]=c
    # ala de atras
    def ala(bx,by,S,ab,d):
        n=8
        for i in range(n):
            u=i/(n-1);an=pi+(.95-1.55*u)*1.0*ab-.15*(1-ab)+.55*(1-abs(ab));l=S*(1.05-.55*(1-u))*(1 if i else .9);x0,y0=bx-u*3,by-u*5*ab
            C_=[(x0+cos(an)*l*t-0*t,y0-sin(an)*l*t*(-1)*(-1)+7*t*t*(1-u)) for t in np.linspace(0,1,14)];C_=T(C_);M=cinta_m(C_,lambda t:4.6*(.55+.6*sin(pi*min(1,t*.8+.1)))*(1 if t<.8 else (1-t)/.2*.8+.2))
            im[grow(M)]=VT[0];im[M]=(VT[1] if d else VT[3] if i%2 else WH);h_=cinta_m([(x,y+1.6) for x,y in C_],lambda t:2.0*sin(pi*t)+.3,.15,1);im[h_&M]=VT[0] if d else VT[2]
    fl=sin(f*.42);ala(-22,4,40,.35+.75*fl,1)
    # palos y cabos
    ln([(-26,-6),(-26,-42)],MA[2],1.6,MA[0]);ln([(4,2),(4,-62)],MA[3],2.0,MA[0]);ln([(34,-2),(34,-48)],MA[2],1.7,MA[0]);ln([(48,-4),(82,-20)],MA[3],1.8,MA[0])
    for A_ in([(4,-60),(34,-46),(80,-20)],[(4,-60),(-26,-40),(-46,-8)],[(34,-46),(52,-4)],[(4,-58),(-14,0)],[(4,-58),(22,0)]):ln(A_,MA[0],.5)
    b=1+.10*sin(w);v2=1.6*sin(w+1)
    def vela(x0,x1,y0,y1,pz,cal=0,rayas=4):   # vela inflada hacia la derecha
        N=12;I_=[];D_=[]
        for i in range(N+1):t=i/N;s=sin(pi*t);y=y0+(y1-y0)*t;I_.append((x0+s*pz*.62*b-t*2,y));D_.append((x1+s*pz*b+t*1.5+.8*sin(w*1.3+t*4),y))
        P_=I_+D_[::-1];m=pm(T(P_));im[grow(m)]=VT[0];im[m]=(238,250,244)
        c,s_=cos(-a),sin(-a);u=(X-ox)*c-(Y-oy)*s_;v=(X-ox)*s_+(Y-oy)*c;t=np.clip((v-y0)/(y1-y0),0,1);xi=x0+np.sin(pi*t)*pz*.62*b-t*2;xd=x1+np.sin(pi*t)*pz*b;k=(u-xi)/np.maximum(xd-xi,1);r=(np.floor(k*(rayas*2+1))%2)==1
        im[m&r]=(44,190,186);im[m&(k<.16)]=(190,222,226);im[m&r&(k<.2)]=(22,130,146);im[m&(t>.86)]=(176,214,220);im[m&r&(t>.86)]=(18,118,138);im[m&(k>.80)&(t<.8)&~r]=WH;im[m&(t<.09)]=OR[2]
        if cal:
            x,y=pt((x0+x1)/2+pz*.80,(y0+y1)/2);F=["..wwwww..",".wwwwwww.",".wkkwkkw.",".wkkwkkw.",".wwwkwww.","..wwwww..","..wkwkw..","g.......g",".gg...gg.","...ggg...",".gg...gg."];x,y=int(round(x)),int(round(y))
            q=m&(np.hypot(X-x,(Y-y))<9.5);im[q]=(22,30,52)
            for j_,l in enumerate(F):
                for i_,h_ in enumerate(l):
                    yy,xx=y+j_-6,x+i_-4
                    if h_!='.' and 0<=yy<H and 0<=xx<W:im[yy,xx]=(255,250,234) if h_=='w' else (22,30,52) if h_=='k' else OR[2]
    vela(-36,-16,-38,-20,6,0,2);vela(-14,18,-34,-6,10,1,3);vela(-8,14,-56,-38,7,0,2);vela(22,42,-42,-26,7,0,2);vela(18,44,-22,-6,8,0,2)
    for x,y0 in((-26,-38),(4,-56),(4,-34),(34,-42),(34,-22)):l=12 if x!=4 else 17;ln([(x-l,y0),(x+l,y0)],MA[2],1.2,MA[0])
    m=pm(T([(42,-10),(74,-19),(44,-40),(50,-22+v2)]));im[grow(m)]=VT[0];im[m]=(238,250,244);im[pm(T([(42,-10),(74,-19),(50,-18)]))]=(44,190,186)   # foque
    # bandera
    Q=[(4-i*2.0,-64+2.2*sin(i*.55+f*.55)*(i/11)) for i in range(12)];m=pm(T(Q+[(x,y+10) for x,y in Q[::-1]]));im[grow(m)]=(8,10,20);im[m]=(26,32,54);x,y=pt(-7,-59+1.4*sin(3.3+f*.55)*.5);im[cir(x,y,2.6)]=(255,250,234);im[(abs(X-x)<.6)&(abs(Y-y+.3)<.6)]=(26,32,54);disc(im,*pt(4,-65),2,OR[3])
    # casco
    CA=[(-50,-18),(-28,-15),(-26,-4),(20,-2),(26,-8),(52,-9),(62,-13),(56,2),(44,15),(26,23),(-26,24),(-42,17),(-50,4)]
    m=pm(T(CA));im[grow(grow(m))]=MA[0];im[m]=MA[2];c,s_=cos(-a),sin(-a);u=(X-ox)*c-(Y-oy)*s_;v=(X-ox)*s_+(Y-oy)*c;cu=v+ (u/44)**2*5
    im[m&(cu>10)]=MA[1];im[m&(cu<2)]=MA[3];im[m&((np.floor(cu)%5)==0)]=MA[0];im[m&((np.floor(cu)%5)==1)&(cu<10)]=MA[3];im[m&(((np.floor(u)+13*np.floor(cu/5))%26)==0)]=MA[0];im[m&(cu>19)]=(16,96,112);im[m&(cu>19)&(cu<21)]=(64,210,208)
    for q0,q1,c1 in((-1.2,1.4,OR[2]),(-1.2,-.1,OR[3]),(12.6,14.2,OR[2])):im[m&(cu>q0)&(cu<q1)]=c1
    pl([(-54,-23),(-26,-20),(-26,-15),(-54,-18)],OR[2],MA[0]);pl([(-54,-23),(-26,-20),(-26,-18.6),(-54,-21.6)],OR[3]);pl([(24,-13),(63,-18),(63,-14),(24,-8.5)],OR[2],MA[0]);pl([(24,-13),(63,-18),(63,-16.6),(24,-11.6)],OR[3])
    for x in(-46,-37):q=pl([(x-2.6,-11),(x+2.6,-10.6),(x+2.6,-4),(x-2.6,-4)],(120,250,240),OR[1]);im[q&(Y>pt(x,-7)[1])]=(44,190,206)
    for x in range(-22,20,6):ln([(x,-3),(x,-8)],OR[1],.7)
    ln([(-25,-8.5),(21,-7)],OR[2],1.0,MA[0])
    for i,x in enumerate((-20,-4,12,28)):   # cañones
        q=pl([(x-4,3.2),(x+4,3.2),(x+4,10),(x-4,10)],(16,10,18),OR[2]);re=0
        for d in disp:
            if d[0]==i and 0<=f-d[1]<6:re=3*(1-(f-d[1])/6)
        X0,Y0=pt(x+1,7-re);X1,Y1=pt(x+5,13-re);im[grow(line((X0,Y0),(X1,Y1),2.9))]=FE[0];im[line((X0,Y0),(X1,Y1),2.9)]=FE[2];im[line((X0-.8,Y0-.8),(X1-.8,Y1-.8),1.0)]=FE[3]
    # mascaron: aguila de oro
    pl([(58,-13),(70,-20),(78,-17),(72,-14),(76,-11),(68,-9),(60,-4)],OR[2],MA[0]);pl([(60,-13),(70,-19),(75,-17),(66,-13)],OR[3]);disc(im,*pt(72,-17),1,(160,20,30))
    if luz>0:x,y=pt(76,-17);estrella(im,x,y,8+9*luz,WH,VT[2])
    ala(-24,8,46,.35+.75*fl,0);x,y=pt(-23,8);pinta(im,cir(x,y,5),OR[2],MA[0]);im[cir(x-1,y-1,2.4)]=OR[4]
TI=[(31,40,124),(44,53,212),(59,68,166),(73,82,240),(87,96,116)]   # sale, pega, x
def pos(f):
    if f<28:e=1-(1-f/28)**3;return -76+200*e,92-8*e
    if f<118:t=(f-28)/90;return 124+74*t,84
    t=(f-118)/38;return 198+200*t*t,84-50*t*t
def nav(f):
    x,y=pos(f);re=0
    for a,b,c in TI:
        if 0<=f-a<8:re=(1-(f-a)/8)
    g=(1-(f-104)/9) if 104<=f<113 else 0
    return x,y+3*sin(f*.13)-3*re-7*max(0,g),.035*sin(f*.10+1)-.05*re-(.10*g if g>0 else 0)-(.12*min(1,(f-118)/14) if f>118 else 0)
def boom(im,x,y,j,R,sd):
    if j<0:return
    if j<20:corona(im,x,y+2,R*1.05,j,VT,.26,.8,sd,20)
    if 1<=j<20:impacto(im,x,y-R*.55,R*.80,j+1,VO if sd%2 else VT,sd,20)
    pica(im,x,y-R*.45,j,R*1.7,VT,sd,10);suelta(im,x,y-R*.4,j if j>1 else -1,10,3.8,sd+7,22,.42,1.4,.7,(2.2,3.4))
def uls(f):
    im=new();gy=174
    bx,by,ba=nav(f)
    # estela de nubes
    if f<150:
        for i in range(15):
            t=((f*.022+i*.137)%1);x0,y0,_=nav(max(0,f-t*22));x=x0-40-46*t+(i%5)*22*(1-t);y=y0+25+8*sin(i*2.1)+6*t;r=(9.5-7.5*t)*(1 if i%2 else .75)
            if r>1.5 and x>-12:m=cir(x,y,r,.8);im[grow(m)]=VT[1];im[m]=VT[3];im[m&cir(x-1,y-2,r*.75,.8)]=WH;im[m&(Y>y+r*.35)]=VT[2]
    D=[(i%4,a) for i,(a,b,c) in enumerate(TI)];luz=cl((f-92)/12) if f<105 else 0
    if bx<380:barco(im,bx,by,ba,f,D,luz)
    PU=(-20,-4,12,28)
    for i,(a,b,x1) in enumerate(TI):   # cañonazos
        j=f-a;x0,y0,an=nav(a);x0+=PU[i%4]+6;y0+=16
        if 0<=j<5:
            X0,Y0=bx+PU[i%4]+7,by+17;estrella(im,X0,Y0,(15,19,12,7,4)[j],WH if j<2 else OR[3],OR[1]);
        if 0<=j<12:
            for z in range(4):r=(3+j*.55)*(1-j/13);x,y=x0+4*z-6+z*j*.2,y0+3-j*.5-z%2*3;m=cir(x,y,r);im[grow(m)]=VO[5];im[m]=(232,240,240)
        if 1<=j<b-a:
            t=j/(b-a);px=lambda t:x0+(x1-x0)*t;py=lambda t:y0+(gy-8-y0)*t**1.35
            S=[(px(max(0,t-.40*z/20)),py(max(0,t-.40*z/20))) for z in range(21)];M=cinta_m(S,lambda t:5.6*(1-t)**.7+.3);im[grow(M)]=VT[0];im[M]=VT[2];im[cinta_m(S,lambda t:2.8*(1-t)**.7+.2)]=WH;bala(im,px(t),py(t),6.4,f)
        boom(im,x1,gy,f-b,23,i)
    # el cañonazo gigante: baja del mascaron
    if 96<=f<104:   # carga
        x,y=bx+80,by-14;k=(f-96)/8
        for i in range(9):an=i*TAU/9+f*.2;r=26*(1-k)+4;pinta(im,line((x+cos(an)*r,y+sin(an)*r),(x+cos(an)*(r+8*(1-k)),y+sin(an)*(r+8*(1-k))),.9),VT[3],VT[1])
    if 104<=f<113:
        t=(f-104)/9;x0,y0,_=nav(104);x0+=74;y0-=10;x=x0+(176-x0)*t;y=y0+(gy-22-y0)*t**1.5-26*sin(pi*t)*(1-t);R=9+10*t
        S=[(x0+(176-x0)*u,y0+(gy-22-y0)*u**1.5-26*sin(pi*u)*(1-u)) for u in np.linspace(t,max(0,t-.55),24)];M=cinta_m(S,lambda t:R*1.25*(1-t)**.7+.4);im[grow(M)]=VT[0];im[M]=VT[1];im[cinta_m(S,lambda t:R*.85*(1-t)**.7+.3)]=VT[2];im[cinta_m(S,lambda t:R*.4*(1-t)**.7+.3)]=WH;bala(im,x,y,R,f)
    j=f-113
    if j>=0:
        cx=176
        if j<26:corona(im,cx,gy+1,80,j,VT,.24,.75,9,26)
        if j<24:corona(im,cx,gy,50,j-2,VO,.26,.95,5,22)
        if 1<=j<28:impacto(im,cx,gy-44,46,j*.85+1,VT,2,26)
        if 2<=j<26:burbujas(im,cx,gy-34,34,j-2,[VT[0],VT[2],VT[3],WH,VT[4],VT[5]],4,26,12)
        pica(im,cx,gy-42,j,98,VT,5,12)
        for i in range(3):
            if 1<=j<20:e=eo(j/12);pinta(im,cinta_m([(cx+cos(i*2.1+t*2.1+j*.2)*(26+78*e),gy-42+sin(i*2.1+t*2.1+j*.2)*(20+46*e)) for t in np.linspace(0,1,80)],lambda t,j=j:4.6*(1-j/20)*sin(pi*t)+.3,0,1,max(0,(j-8)/12)),WH,VT[1])
        suelta(im,cx,gy-40,j if j>2 else -1,34,6.0,21,40,.36,1.35,.72,(2.6,4.6))
        q=random.Random(8)   # lluvia de monedas
        for i in range(20):
            t=j-6-q.uniform(0,14);x=q.uniform(62,276);v=q.uniform(3.4,5)
            if t>0:y=-6+v*t+.05*t*t;(moneda(im,x,min(y,gy+q.uniform(-4,5)),3,t*.7+i) if y<gy+40 else None)
    if f>144:limpia(im,(f-144)/11)
    im[(X<18)&(BAY>X/18)]=G
    return im
F_=dict(a=(bas,26),s=(hab,66),u=(uls,156))
def _uno(f):return F_[CUAL][0](f)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    fn,n=F_[CUAL];pru=len(sys.argv)>2;V_=list(eval(sys.argv[2])) if pru else list(range(n))
    with ProcessPoolExecutor(2) as ex:L=list(ex.map(_uno,V_,chunksize=4))
    R=resplandor(L,(110,56,24))
    if not pru:
        c=dict(a=9,s=11,u=12)[CUAL];S=np.zeros((H*-(-n//c),W*c,4),np.uint8)
        for i,q in enumerate(R):S[i//c*H:i//c*H+H,i%c*W:i%c*W+W]=q
        sal=os.environ.get('SAL','/tmp/sk/fx/');p=sal+f'px_brisa_cielo_{CUAL}.webp';Image.fromarray(S).save(p,lossless=True,quality=90,method=5);print(CUAL,n,W,H,S.shape,os.path.getsize(p)//1024,'KB')
        k=max(1,n//24);V_=V_[::k];R=R[::k]
    z=2;cc_=dict(a=5,s=8,u=5)[CUAL];O=Image.new('RGB',(W*z*cc_,H*z*-(-len(V_)//cc_)),(86,92,120))
    for i,f in enumerate(V_):q=Image.fromarray(R[i]).resize((W*z,H*z),0);O.paste(q,(i%cc_*W*z,i//cc_*H*z),q);ImageDraw.Draw(O).text((i%cc_*W*z+3,i//cc_*H*z+2),str(f),fill=(255,255,0))
    O.save(f'/tmp/sk/fx/v_{CUAL}.png');print(O.size)
