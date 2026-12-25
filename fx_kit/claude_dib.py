"""dibujos de claude_fx.py (se cargan con el kit y el tamano ya puestos)"""
pi=math.pi;sin,cos=math.sin,math.cos
FU,HI,LU,HO=P('fuego'),P('hielo'),P('luz'),P('hoja')
VE=[(18,78,40),(48,156,62),(142,226,88),(242,255,206),(255,214,80),(84,108,84)]                    # verde lima del Rebote
OR=[(94,44,8),(178,98,14),(236,166,34),(255,212,84),(255,240,168),WH]                                # oro de monedas y calavera
LIN=(46,20,8)
def moneda(im,x,y,r,t,cruz=1):
    """doblon que gira: t = angulo"""
    a=abs(cos(t))*r;m=np.hypot((X-x)/max(1.2,a),(Y-y)/r)<1;im[grow(m)&~m]=LIN;im[m]=OR[1]
    n=np.hypot((X-x+a*.12)/max(.9,a*.80),(Y-y+r*.08)/(r*.82))<1;im[n]=OR[3]
    if a>r*.45 and r>4:im[n&(np.hypot((X-x)/max(1,a*.5),(Y-y)/(r*.5))<1)]=OR[2];im[n&(abs(X-x)<a*.16)&(abs(Y-y)<r*.42)]=OR[4]
    im[n&(np.hypot(X-x+a*.35,Y-y+r*.4)<r*.24)]=WH
def calavera(im,x,y,s,p,abre=0,ojo=(255,96,40),panu=1,huesos=1,lin=LIN):
    """calavera pirata: s = medio ancho del craneo; abre 0..1 = boca que se rie"""
    if huesos:
        for d in(-1,1):
            A,B=(x-d*s*1.75,y+s*1.35),(x+d*s*1.75,y-s*.55);m=seg(A,B,1)[0]<s*.17
            for q,e in((A,-d),(B,d)):
                for o in(-1,1):m|=cir(q[0]+e*s*.02+o*s*.10,q[1]+o*s*.17*d,s*.22)
            im[grow(grow(m)) if s>30 else grow(m)]=lin;sh3(im,m,p,max(1,int(s*.06)),lin)
    ja=y+s*(.86+.42*abre);m=(np.hypot((X-x)/(s*.56),(Y-ja)/(s*.42))<1)&(Y>ja-s*.22);im[grow(grow(m)) if s>30 else grow(m)]=lin;sh3(im,m,p,max(1,int(s*.07)),lin)
    c=(np.hypot((X-x)/s,(Y-y)/(s*.90))<1)|((abs(X-x)<s*.62-(Y-y-s*.6)*.18)&(Y>y)&(Y<y+s*1.02));im[grow(grow(c)) if s>30 else grow(c)]=lin;sh3(im,c,p,max(1,int(s*.09)),lin)
    if abre>.15:im[(abs(X-x)<s*.46)&(Y>y+s*1.0)&(Y<ja-s*.02)]=lin
    for i in range(-2,3):im[(abs(X-x-i*s*.21)<max(.6,s*.03))&(Y>y+s*.80)&(Y<y+s*1.02)]=lin
    for i in range(-1,2):im[(abs(X-x-i*s*.21)<max(.6,s*.03))&(Y>ja-s*.2)&(Y<ja+s*.10)]=lin
    for d in(-1,1):
        e=np.hypot((X-x-d*s*.42)/(s*.27),(Y-y-s*.12-(X-x-d*s*.42)*d*-.22)/(s*.30))<1;im[e]=lin
        if ojo:im[cir(x+d*s*.40,y+s*.14,s*.14)]=ojo;im[cir(x+d*s*.40,y+s*.12,s*.07)]=WH
    im[pm([(x,y+s*.38),(x-s*.13,y+s*.64),(x+s*.13,y+s*.64)])]=lin
    if panu:                                             # la panoleta azul de Claude
        AZ=[(20,34,92),(44,74,164),(84,126,220),(150,188,250),WH,WH];b=c&(Y<y-s*.26+((X-x)/s)**2*s*.16);sh3(im,b,AZ,max(1,int(s*.07)),(12,18,52))
        for i,(u,v) in enumerate(((-.55,-.42),(-.2,-.6),(.18,-.48),(.52,-.5),(0,-.78),(-.38,-.72),(.36,-.74))):im[cir(x+u*s,y+v*s,max(1,s*.055))&b]=WH
        for o in(.0,.34):q=pm([(x-s*.86,y-s*.30),(x-s*(1.42-o*.5),y-s*.38+o*s),(x-s*(1.22-o*.6),y+s*.02+o*s)]);im[grow(q)]=(12,18,52);im[q]=AZ[1+(o>0)]
def cristal(im,x,y,a,l,w,g=1,rot=0):
    """pico de hielo con dos caras; a = angulo hacia donde crece"""
    l*=g
    if l<4:return
    u,v=cos(a),sin(a);n=(-v,u);Q=lambda s,t:(x+u*l*s+n[0]*w*t,y+v*l*s+n[1]*w*t);T=[Q(0,-.62),Q(.70,-1),Q(1,0),Q(.62,1),Q(0,.62)];m=pm(T);im[grow(m)]=HI[0];im[m]=HI[1]
    c=pm([Q(0,-.62),Q(.70,-1),Q(1,0),Q(.66,.05),Q(0,0)]);im[c]=HI[2];im[pm([Q(.05,-.40),Q(.66,-.72),Q(.62,-.30),Q(.05,-.12)])]=HI[3];im[pm([Q(.70,-1),Q(1,0),Q(.66,.05)])]=WH
    q=pm([Q(.62,1),Q(1,0),Q(.66,.05)]);im[q]=HI[2]
def limpio(im):return ~((im[...,0]==0)&(im[...,1]==255)&(im[...,2]==0))
def neg(im,j,p,R,cx,cy,sd=0,sq=1):
    """cuadro de impacto: estrella blanca y luego negra"""
    q=random.Random(sd);n=13;T=[]
    for i in range(n*2):a=i*pi/n+sd;l=R*(q.uniform(.95,1.6) if i%2==0 else q.uniform(.36,.52));T.append((cx+cos(a)*l,cy+sin(a)*l*sq))
    m=pm(T);im[grow(grow(grow(m)))]=p[2];im[grow(m)]=p[3];im[m]=WH if j==0 else NEG
def esquirlas(im,cx,cy,R,t,p,n,sd=0,hielo=0,sube=0):
    q=random.Random(sd)
    for i in range(n):
        a=q.uniform(0,TAU);v=R*q.uniform(.45,1.15);l=q.uniform(.6,1);u=t/l
        if not 0<=u<1:continue
        x,y=cx+cos(a)*v*eo(u*1.3),cy+sin(a)*v*eo(u*1.3)*.9+R*.5*u*u-sube*u;z=q.uniform(4,10)*(1-u*.8)
        if hielo:cristal(im,x,y,a+u*5*(1 if i%2 else -1),z*1.9,z*.45)
        else:estrella(im,x,y,z,WH if i%2 else p[3],p[1])

def gira(im,cx,cy,R,j,p,T=12,w=7,n=3,sq=1,sd=0):
    """onda: tres brochazos que se abren (en vez de un aro parejo)"""
    if not 0<=j<T:return
    Z=R*(.35+.75*eo((j+1)/T));[pincel(im,cx,cy,Z,sd+i*TAU/n+j*.05,sd+i*TAU/n+j*.05+TAU/n*.86,j,T,p,w,3,sq,sd+i,2) for i in range(n)]
def doble(im,cx,cy,R,f,g,L=40):
    """remolino de dos colores: un brazo de lumbre y uno de hielo"""
    A,B=new(),new();vortice(A,cx,cy,R,f,FU,1,g,2,False,3,L);vortice(B,cx,cy,R,f,HI,1,g,2,False,8,L);dx,dy=X-cx,Y-cy;r=np.hypot(dx,dy)/(R*g);a=np.arctan2(dy,dx);s=np.sin(a+np.log(np.maximum(r,.03))*1.35-TAU*((f/L)%1)+1.1)
    m=s>0;im[m&limpio(A)]=A[m&limpio(A)];im[~m&limpio(B)]=B[~m&limpio(B)];im[(r<.13)]=WH;im[(r>=.13)&(r<.16)]=LU[2]
def hongo(im,cx,py,S,j,p,T=40,sd=5):
    """hongo de humo con textura: tallo de lumbre, copa de muchas bolas alumbradas por abajo, rayos que le corren por encima y bolas blancas con picos en la base"""
    if not 0<=j<T:return
    q=random.Random(sd);k=j/T;g=eo((j+1.5)/9);s0=eo((j+2)/4);ap=cl((k-.52)/.44)
    if k<.8:m=(np.hypot((X-cx)/(S*.62*s0),(Y-py)/(S*.085*s0))<1)&(fbm(X*.12,Y*.4,2)>.95*cl((k-.5)/.3));im[m]=(34,18,26)
    LU_=[]
    for i in range(74):
        h=(i+.5)/74;a=q.uniform(0,TAU);d=q.random()**.55
        if h<.34:x,y,rr=cos(a)*.15*d,-(.10+h*1.35)+q.uniform(-.04,.04),q.uniform(.045,.10)
        else:x,y,rr=cos(a)*.43*d,-.76+sin(a)*.25*d,q.uniform(.075,.15)*(1.12-.35*d)
        LU_.append((x,y,rr,q.uniform(0,3),q.random()))
    LU_.sort(key=lambda b:b[1]-.25*(1-b[2]*6))
    n=fbm((X-cx)*.055+5,(Y*.05+j*.16),4);u=np.clip((py-Y)/(S*.62*g),0,1);wd=S*(.17+.10*(1-u)**2+.05*u)*(1-cl((k-.34)/.25));m=(abs(X-cx)<wd*(.75+.7*(n-.3)))&(Y<py)&(py-Y<S*.62*g)
    im[grow(m)]=p[0];im[m]=p[1];im[m&(n+.5*(1-u)>.72)]=p[2];im[m&(n+.6*(1-u)>1.0)]=p[3]
    HU=[(26,16,24),(52,36,46),(84,62,68),(118,92,92)]
    for x,y,rr,dl,z in LU_:
        t=j-1-dl-(-y)*3.2
        if t<0:continue
        e=eo((t+1)/6);X0=cx+x*S*(.35+.65*e)*(1+.10*k);Y0=py+y*S*(.55+.45*e)*(.72+.28*g)-S*.13*k*k;R=S*rr*(.55+.45*e)*1.18*(1-.35*ap)
        m=cir(X0,Y0,R);h=cl((ap-z*.35)/.65)
        if h>0:m&=~cir(X0+R*.25*cos(z*9),Y0+R*.42,R*(.25+.95*h))
        if h>=1:continue
        lum=cl(1.15+y*1.15)*cl(1.25-k*2.1)+.55*cl(1-k*7)                      # luz de la lumbre: mas abajo y al principio
        c=(p[3],p[2],p[1],p[0]) if lum>1.0 else (p[2],p[1],p[0],(70,14,24)) if lum>.62 else (p[1],p[0],(84,26,34),HU[0]) if lum>.34 else (HU[3],HU[2],HU[1],HU[0])
        im[grow(m)&~m]=c[3];im[m]=c[2]
        if lum>.34:im[m&cir(X0,Y0+R*.30,R*.80)]=c[1];im[m&cir(X0-R*.05,Y0+R*.48,R*.46)]=c[0]
        else:
            im[m&cir(X0-R*.16,Y0-R*.20,R*.76)]=c[1];im[m&cir(X0-R*.30,Y0-R*.38,R*.36)]=c[0]
            if k<.6 and y>-.80:im[m&~cir(X0,Y0-R*.16,R*.98)]=p[0] if k<.42 else (84,26,34)
    if j<16:                                               # base: bolas blancas y picos
        for i in range(17):
            a=-pi*(i+.5)/17+q.uniform(-.06,.06);l0=S*(.16+.30*eo(j/7))*q.uniform(.7,1);l1=l0+S*q.uniform(.12,.30)*(1-j/16)**.7;x0,y0=cx+cos(a)*l0*1.15,py-S*.06+sin(a)*l0*.8;x1,y1=cx+cos(a)*l1*1.15,py-S*.06+sin(a)*l1*.8;w=2.6*(1-j/17);m=pm([(x0-sin(a)*w,y0+cos(a)*w),(x1,y1),(x0+sin(a)*w,y0-cos(a)*w)]);im[grow(m)]=p[1];im[m]=WH if j<9 else p[3]
    for i in sorted(range(15),key=lambda i:(i*7%15)%2*20+(i*4)%15):
        fr_=(i*7%15)%2;t=j-q.uniform(0,3);x=cx+(i-7)/7*S*(.42 if not fr_ else .34)+q.uniform(-5,5);y=py-S*(q.uniform(.10,.19) if not fr_ else q.uniform(.0,.07));R=S*q.uniform(.06,.115)
        if t<0 or t>22:continue
        kk=t/22;e=eo((t+1)/3);C=(WH,p[3],p[2],p[1]) if kk<.35 else (p[3],p[2],p[1],p[0]) if kk<.62 else (p[1],p[0],(84,26,34),HU[0]);m=cir(x,y-kk*7,R*e)
        if kk>.6:m&=~cir(x+R*.2,y-kk*7+R*.3,R*(kk-.6)/.4*1.1)
        im[grow(m)&~m]=C[3];im[m]=C[2];im[m&cir(x-R*.12,y-kk*7-R*.14,R*.78)]=C[1];im[m&cir(x-R*.22,y-kk*7-R*.26,R*.48)]=C[0]
    SR=P('sangre')
    for z in range(11):                                    # rayos rojos que corren por la copa
        t=j-5-z*2.1;a=z*2.4+.6
        if 0<=t<9 and ap<.35:A_=(cx+cos(a)*S*.42,py-S*.80+sin(a)*S*.25);B_=(cx+cos(a+1.15)*S*.44,py-S*.80+sin(a+1.15)*S*.27);trueno(im,A_,B_,t,[SR[1],SR[2],SR[2],SR[3],SR[4],SR[5]],3.4,S*.09,z+sd,8,True)
def nube(im,cx,cy,R,j,p,sd=0,T=24,n=44,sq=.84):
    """explosion con textura: muchas bolas chicas que nacen blancas, se queman de afuera hacia adentro y acaban en ganchitos"""
    if not 0<=j<T:return
    q=random.Random(sd);k=j/T;ap=cl((k-.46)/.50);e=eo((j+1.2)/5);B=[]
    if j<9:
        for i in range(19):a=i*TAU/19+q.uniform(-.1,.1);l0=R*(.5+.55*e);l1=l0+R*q.uniform(.25,.62)*(1-j/9)**.6;w=2.8*(1-j/10);m=pm([(cx+cos(a)*l0-sin(a)*w,cy+sin(a)*l0*sq+cos(a)*w),(cx+cos(a)*l1,cy+sin(a)*l1*sq),(cx+cos(a)*l0+sin(a)*w,cy+sin(a)*l0*sq-cos(a)*w)]);im[grow(m)]=p[1];im[m]=WH if j<5 else p[3]
    for i in range(n):a=q.uniform(0,TAU);d=q.random()**.55;B.append((cos(a)*d,sin(a)*d*sq,q.uniform(.17,.31)*(1.2-.42*d),d,q.random()))
    B.sort(key=lambda b:b[1]*.7-b[3]*.6)
    hu=[tuple(int(c*z) for c in p[5]) for z in(.42,.72,1.05,1.45)];hu=[tuple(min(255,c) for c in h) for h in hu]
    for bx,by,rr,d,z in B:
        x=cx+bx*R*(.30+.76*e);y=cy+by*R*(.30+.76*e)-R*.42*k*k;r_=R*rr*(.5+.6*e)*(1-.30*ap);h=cl((ap-z*.35)/.62)
        if h>=1:continue
        m=cir(x,y,r_)
        if h>0:m&=~cir(x+r_*.3*cos(z*9),y+r_*.42,r_*(.25+.95*h))
        cal=1.32-k*2.7-d*.34+(z-.5)*.30                      # que tan caliente sigue esta bola
        c=(WH,p[3],p[2],p[1]) if cal>.92 else (p[3],p[2],p[1],p[0]) if cal>.62 else (p[2],p[1],p[0],hu[0]) if cal>.34 else (p[1],p[0],hu[1],hu[0]) if cal>.10 else (hu[3],hu[2],hu[1],hu[0])
        im[grow(m)&~m]=c[3];im[m]=c[2]
        if .10<cal<=.62:im[m&cir(x-(x-cx)*.10,y-(y-cy)*.10+r_*.16,r_*.78)]=c[1];im[m&cir(x-(x-cx)*.18,y-(y-cy)*.18+r_*.24,r_*.44)]=c[0]
        else:im[m&cir(x-r_*.15,y-r_*.18,r_*.78)]=c[1];im[m&cir(x-r_*.28,y-r_*.34,r_*.42)]=c[0]
def hoyo(im,cx,cy,R,f,g=1,L=40,ang=-.24,frente=None):
    """hoyo negro de oro: galaxia morada que gira, corona blanca, disco inclinado que pasa por enfrente y monedas en orbita"""
    if g<.06:return
    VA=P('vacio');vortice(im,cx,cy,R,f,[VA[0],VA[1],VA[2],(255,190,250),LU[1],VA[5]],.80,g,4,False,2,L);Z=R*g;h=Z*.40;w=TAU*f/L
    dx,dy=X-cx,Y-cy;r=np.hypot(dx,dy);a=np.arctan2(dy,dx);ca,sa=cos(ang),sin(ang);u=dx*ca+dy*sa;v=(-dx*sa+dy*ca)/.27;rd=np.hypot(u,v);ad=np.arctan2(v,u)
    fl=fbm(np.cos(ad-w*2)*2.2+9,np.sin(ad-w*2)*2.2+9+rd/Z*5,3)
    def disco(m):
        D=(rd<Z*(1.02+.10*(fl-.5)))&(rd>h*1.12)&m;q_=rd/Z;im[grow(D)&m]=LU[0]
        for lim,c in((9,LU[1]),(.90,LU[2]),(.74,LU[3])):im[D&(q_+.30*(fl-.5)<lim)]=c
        im[D&(abs(q_-.80-.03*np.sin(ad*2-w*3))<.022)&(fl>.42)]=LU[0];im[D&(abs(q_-.62)<.03)&(np.cos(ad-w*3)>.2)]=WH;im[D&(q_>.96)&(fl>.5)]=LU[1]
    disco(dy*ca-dx*sa<0)
    c=h*(1+.03*sin(w*2));im[r<c*1.24+2*np.sin(a*5-w*3)]=LU[1];im[r<c*1.17+1.5*np.sin(a*4+w*2)]=LU[3];im[r<c*1.09]=WH;im[r<c]=NEG;im[(r<c)&(r>c*.86)&(fbm(np.cos(a-w)*2+9,np.sin(a-w)*2+9,6)>.5)]=(96,30,20)
    disco((dy*ca-dx*sa>=0)&((r>c*.0)))
    for i in range(12):                                    # monedas sobre el anillo
        an=i*TAU/12+w*1.0;x,y=cos(an)*Z*(.98+.12*(i%3)),sin(an)*Z*.27*(.98+.12*(i%3))
        if sin(an)<0 and np.hypot(x,y)<c*1.15:continue
        moneda(im,cx+x*ca-y*sa,cy+x*sa+y*ca,(5+2.4*sin(an))*min(1,g),an*3+f*.4)
    for i in range(6):t=(f*.045+i*.37)%1;an=i*TAU/6+.4;estrella(im,cx+cos(an)*Z*1.0,cy+sin(an)*Z*.86,17*sin(pi*t)*(1 if i%2 else .65),WH,LU[1])
def lluvia(im,M,j,t0,cx,cy,piso,L):
    for a,v,r,o,l in M:
        u=(j-t0)/L/l
        if 0<=u<1:
            x=cx+cos(a)*v*.66*eo(u*1.4);y=cy+sin(a)*v*u*2+(piso-cy)*2.1*u*u;y=piso-abs(sin((y-piso)*.08))*6 if y>piso else y;moneda(im,x,y,r*(1 if u<.8 else 1-(u-.8)*4),o+j*.62)
            if u<.8 and int(o*9+j)%8==0:estrella(im,x+3,y-4,8,WH,OR[3])
def monedas(n,sd,v=(70,150),r=(4.5,8)):q=random.Random(sd);return [(q.uniform(-pi*.95,-pi*.05),q.uniform(*v),q.uniform(*r),q.uniform(0,6),q.uniform(.75,1.05)) for _ in range(n)]
# ---------------------------------------------------------------- balas en vuelo
def vuelo(k):
    p=dict(f=FU,h=HI,r=VE,d=LU,n=FU)[k];F=[]
    for f in range(12):
        im=new();x=92
        if k=='h':
            cometa(im,x-8,30,13,f*1.33,p,sd=4,aro=False);cristal(im,x-16,30,0,48,9.5)
            for i in range(4):u=(f/12+i/4)%1;cristal(im,x-12-u*60,30+(12+7*u)*(1 if i%2 else -1),pi*(1+.12*(1 if i%2 else -1)),17*(1-u),4.4*(1-u)+1)
        else:
            cometa(im,x,30,{'f':14,'r':13,'d':14,'n':13}[k],f*1.33,p,'oscuro' if k in'dn' else 'luz',k!='n',dict(f=1,r=7,d=2,n=5)[k])
            if k=='d':
                for i in range(4):u=(f/12+i/4)%1;moneda(im,x-22-u*62,30+13*sin(i*2.4+u*3),5.5*(1-u*.55),f*.52+i)
                calavera(im,x+1,28,8,[OR[1],OR[3],OR[4],WH,WH,WH],.25+.25*sin(f*TAU/6),(255,84,30),0,0,NEG)
            if k=='r':
                for s in(0,pi):T=[(x+10-u*82,30+sin(u*8-f*TAU/12+s)*(3+17*u*(1.3-u))) for u in[z/50 for z in range(51)]];m=cinta_m(T,lambda u:2.3*(1-u)+.4);im[grow(m)]=VE[0];im[m]=WH if s else VE[4]
        F.append(im)
    return F
# ---------------------------------------------------------------- golpes
def g_f():
    F=[]
    for j in range(34):
        im=new();cx,cy,py=105,122,200
        if j>=1:corona(im,cx,py,76,j-1,FU,.24,.7,3,24)
        if j<2:neg(im,j,FU,60,cx,cy,2)
        if j>=13:nube(im,cx,cy+2,72,j-13,FU,5,21,44)
        if 2<=j<12:vortice(im,cx,cy,84,j*2.3,FU,1,eo((j-.6)/3.4),5,False,3)
        if j==12:m=limpio(im)&(Y<194);im[grow(m)]=FU[2];im[m]=WH
        esquirlas(im,cx,cy,96,(j-2)/24,FU,20,4,0,18)
        F.append(im)
    return F
def g_h():
    q=random.Random(8);C=[]
    for i in range(13):u=(i-6)/6;C.append((105+u*50+q.uniform(-3,3),202-abs(u)*3+(i%2)*4,-pi/2+u*.86+q.uniform(-.08,.08),(126 if i%2==0 else 80)*(1-.42*abs(u))*q.uniform(.9,1.06),(17 if i%2==0 else 11)*(1-.25*abs(u)),abs(u)*2.2))
    C.sort(key=lambda c:c[1]);F=[]
    for j in range(34):
        im=new();fin=j-19;cx,cy=105,130
        if fin<0:
            g=eo((j+1)/4);charco(im,cx,203,88*g,HI,j*2,40,.17,2)
            for x,y,a,l,w,d in C:cristal(im,x,y,a,l,w,(eo((j-d)/3.2)*(1.10 if j-d<4 else 1)) if j>d else 0)
            if j<2:neg(im,j,HI,50,cx,cy,3)
            tajo_rayo(im,('arc',cx,cy+14,82,-3.5,.5,.62),j-2,15,HI,24,3)       # viento helado que se enrosca
            tajo_rayo(im,('arc',cx,cy+34,88,.2,3.6,.36),j-4,15,HI,20,7)
            for i in range(5):
                x,y,a,l,w,d=C[(i*5+2)%13];t=(j*.13+i*.37)%1
                if j>5:estrella(im,x+cos(a)*l*(.3+.65*t),y+sin(a)*l*(.3+.65*t),11*sin(pi*t),WH,HI[4])
            if j>=16:
                for i in range(7):T=rayo_pts((cx+(i-3)*14,204),(cx+(i-3)*24,96+abs(i-3)*18),6,9,i+3);m=cinta_m(T,1.4);im[m&limpio(im)]=WH if j>=18 else HI[0]
        else:
            impacto(im,cx,cy,60,fin,HI,5,15);esquirlas(im,cx,cy,104,(fin+1)/15,HI,34,3,1);esquirlas(im,cx,cy,84,(fin+1)/14,HI,12,9)
        F.append(im)
    return F
def g_r():
    F=[]
    for j in range(28):
        im=new();cx,cy=100,100
        if j<2:neg(im,j,VE,54,cx,cy,4)
        elif j<11:vortice(im,cx,cy,78,j*2.6,VE,1,eo((j-.6)/3.2),3,True,6)
        elif j==11:vortice(im,cx,cy,82,28,VE,1,1,3,True,6);m=limpio(im);im[grow(m)]=VE[2];im[m]=WH
        else:
            impacto(im,cx,cy,54,j-10,VE,3,18)
            for z in range(3):s=z*TAU/3+j*.12;t=j-11-z;pincel(im,cx,cy,60+z*10,s,s+1.9,t,14,VE,14,5,1,z+11,2) if t>=0 else 0
        esquirlas(im,cx,cy,92,(j-2)/20,VE,16,6)
        F.append(im)
    return F
def g_d():
    M=monedas(26,5);F=[]
    for j in range(32):
        im=new();cx,cy,py=105,126,202
        corona(im,cx,py,74,j-2,LU,.22,.75,7,22)
        for z,(x0,x1) in enumerate(((30,72),(182,140),(96,106))):trueno(im,(x0,0),(x1,py-4),j-z*1,P('rayo'),6 if z<2 else 8,24,z+2)
        if j<2:neg(im,j,LU,58,cx,cy,1)
        else:
            impacto(im,cx,cy,50,j,LU,1,24)
            if j<11:s=1-(j-2)/9;estrella(im,cx,cy,64*s**.8,WH,LU[1]);estrella(im,cx,cy,22*s**.8,LU[2],None,1)
        lluvia(im,M,j,1,cx,cy,212,29);F.append(im)
    return F
# ---------------------------------------------------------------- combos
def g_x():
    q=random.Random(4);F=[]
    for j in range(44):
        im=new();cx,cy,py=150,150,276
        if j<2:neg(im,j,FU if j==0 else HI,112,cx,cy,2)
        else:
            corona(im,cx,py,116,j-2,FU,.20,.8,5,30)
            g=eo((j-1)/3)*(1-cl((j-30)/8))
            for i in range(11):u=(i-5)/5;cristal(im,cx+u*112,py+10-abs(u)*8,-pi/2+u*.95,(84+30*(i%2))*(1-.25*abs(u)),13,g)
            if j>=19:nube(im,cx,cy,112,j-19,FU,9,25,64)
            if j<18:doble(im,cx,cy,118,j*1.9,eo((j-.4)/4.5))
            if j==18:doble(im,cx,cy,122,34,1);m=limpio(im);im[grow(m)]=HI[2];im[m]=WH
            for z in range(3):a=z*2.1+.4;trueno(im,(cx+cos(a)*30,cy+sin(a)*30),(cx+cos(a)*140,cy+sin(a)*128),j-4-z*4,HI if z%2 else FU,5,20,z+4)
        esquirlas(im,cx,cy,146,(j-3)/28,HI,28,3,1,20);esquirlas(im,cx,cy,140,(j-3)/26,FU,22,8,0,30)
        F.append(im)
    return F
def g_g():
    M=monedas(44,12,(110,230),(6,11));q=random.Random(3);F=[]
    for j in range(62):
        im=new();cx,cy,py=150,146,284;R=126
        if j<2:
            m=abs(Y-cy)<(16 if j==0 else 9)*np.clip(1-abs(X-cx)/152,0,1)**.5;im[grow(grow(m))]=LU[2];im[m]=WH;neg(im,j,LU,98,cx,cy,1)
        elif j<39:                                        # hoyo dorado que se traga las monedas, con la calavera adentro
            k=j-2;g=eo((k+1)/7)*(1+.03*sin(k*.9))*(1-.90*cl((j-32)/7)**2);charco(im,cx,py,124*min(1,g*1.1),[P('vacio')[0],P('vacio')[1],LU[1],LU[3]],j,40,.13,3);hoyo(im,cx,cy,R,j*1.15,g)
            for z in range(6):a=z*2.4+.5;trueno(im,(cx+cos(a)*52,cy+sin(a)*52),(cx+cos(a)*146,cy+sin(a)*140),k-5-z*4,P('vacio') if z%2 else P('rayo'),5,18,z+9)
        else:
            k=j-39
            if k<2:neg(im,k,LU,106,cx,cy,3)
            else:
                corona(im,cx,py,120,k-2,LU,.18,.8,3,21);impacto(im,cx,cy,84,k,LU,3,22);nube(im,cx,cy,72,k-2,LU,3,20,40)
        lluvia(im,M,j,40,cx,cy,298,21);F.append(im)
    return F
def g_c():
    M=monedas(16,9,(110,220),(4.5,8));F=[]
    for j in range(42):
        im=new();cx,py=150,286
        if j<2:neg(im,j,FU,110,cx,190,6)
        else:
            corona(im,cx,py,128,j-2,FU,.19,1.0,4,28)
            hongo(im,cx,py-6,222,j-2,FU,40)
        esquirlas(im,cx,190,146,(j-3)/28,FU,28,8,0,30);lluvia(im,M,j,2,cx,190,296,34);F.append(im)
    return F
def g_p():
    F=[]
    for j in range(42):
        im=new();cx,cy=110,104;g=eo((j+1)/5)*(1-cl((j-35)/7)**2)
        if g>.08:dominio(im,cx,cy,96,j,LU,.36,g,3)
        corona(im,cx,cy,86,j,LU,.36,.8,5,20);F.append(im)
    return F
def g_b():
    F=[]
    for j in range(9):
        im=new();x,y=22,36;k=j/9
        if j<2:
            q=random.Random(j);T=[(x-10,y),(x+4,y-9),(x+14,y-26),(x+20,y-9),(x+44,y-15),(x+32,y-3),(x+60,y),(x+32,y+4),(x+44,y+15),(x+20,y+9),(x+14,y+26),(x+4,y+9)];m=pm(T);im[grow(grow(m))]=FU[1];im[grow(m)]=FU[2];im[m]=WH
        else:
            burbujas(im,x+12,y,15,j+1,FU,2,14,7);esquirlas(im,x+14,y,34,(j-1)/8,LU,8,3)
        F.append(im)
    return F
def g_n():
    F=[]
    for j in range(18):
        im=new();neg(im,j,FU,30,55,55,3) if j<2 else nube(im,55,57,38,j-2,FU,6,16,26);gira(im,55,55,46,j-1,FU,9,6);esquirlas(im,55,55,50,(j-1)/14,FU,10,2);F.append(im)
    return F
# ---------------------------------------------------------------- galeon fantasma: casco negro, orilla y lumbre azul (loop de 16)
def g_u():
    F=[];N=16;NO=(10,12,34);OS=(18,24,62);ME=(30,44,104);CL_=(58,92,176);LZ=HI[2]
    for j in range(N):
        im=new();w=TAU*j/N;bo=2.5*sin(w);S=np.zeros((H,W),bool)
        Q=lambda x,y:(x+.02*(y-150)*sin(w),y+22+bo+(x-170)*.012*sin(w+1)*2)
        B=lambda L:pm([Q(*z) for z in L]);capas=[]
        def caja(L,c,lz=None):
            m=B(L);capas.append((m,c,lz));return m
        vi=sin(w)
        for x,h in((104,96),(170,122),(232,92)):capas.append((line(Q(x,150),Q(x,150-h),2.8),OS,None))
        capas.append((line(Q(262,140),Q(326,106),3),OS,None))
        for a,b in(((170,30),(262,140)),((170,30),(74,120)),((232,60),(320,108)),((104,56),(66,118))):capas.append((line(Q(*a),Q(*b),.9),ME,None))
        q=random.Random(6)
        def vela(x,y0,y1,w_,sk=0):
            pa=9+3*vi;L=[(x-w_,y0)]+[(x-w_-pa*.35*sin(pi*u),y0+(y1-y0)*u) for u in(.3,.7)]+[(x-w_*1.08,y1)]+[(x+w_*(-1.08+2.16*u)+pa*.6,y1-7*sin(pi*u)+(5 if i%2 else -4)) for i,u in enumerate((.14,.28,.42,.56,.70,.84))]+[(x+w_*1.08+pa*.4,y1)]+[(x+w_+pa*sin(pi*u),y1-(y1-y0)*u) for u in(.25,.5,.75)]+[(x+w_,y0)]
            m=B(L)
            for i in range(3):ax,ay=Q(x+w_*q.uniform(-.7,.8),y0+(y1-y0)*q.uniform(.35,.85));m&=~(np.hypot((X-ax)/1.0,(Y-ay)/1.7)<(q.uniform(2,4.4) if not sk or abs(ax-x)>w_*.5 else 0))   # velas rotas
            capas.append((m,OS,('v',x+pa*.3,w_,y0,y1)));capas.append((line(Q(x-w_*1.14,y0),Q(x+w_*1.14,y0),2.2),ME,None));return m
        vela(104,58,84,20);vela(104,90,128,27);vela(232,62,86,19);vela(232,92,130,26);vela(170,34,58,22);vela(170,64,126,38,1)
        fl=[Q(170,12)]+[Q(170-u*34,12+3*sin(u*6-w)) for u in(.33,.66,1)]+[Q(170-u*34+(6 if u>.9 else 0),25+3*sin(u*6-w)) for u in(1,.66,.33)]+[Q(170,25)];capas.append((pm(fl),(196,24,52),None))
        caja([(56,102),(98,110),(100,146),(64,150)],NO);caja([(52,140),(100,146),(250,146),(290,130),(274,164),(250,200),(92,200),(66,172)],NO,'c')
        for m,c,z in capas:S|=m
        # lumbre azul: el contorno del barco se deshilacha hacia arriba (y hacia atras)
        Fu=np.zeros((H,W))
        for u in range(0,34,2):
            m=np.zeros((H,W),bool);dy=u;dx=int(u*.35);m[:H-dy,:W-dx]=S[dy:,dx:];n=fbm(X*.075+3+u*.01,(Y+0)*.05+2,3)*.5+.5*(lambda t:(1-abs(2*t-1))*fbm(X*.09+7,Y*.05+t*3.2,5)+abs(2*t-1)*fbm(X*.09+7,Y*.05+((t+.5)%1)*3.2,9))((j/N)%1);Fu=np.maximum(Fu,np.where(m,1-u/34.-(.62-n)*2.2,0))
        for t,c in((.10,HI[0]),(.34,HI[1]),(.60,HI[2]),(.86,HI[3])):im[(Fu>t)&~S]=c
        for m,c,z in capas:
            im[grow(m)]=NO;im[m]=c
            if z and z!='c':
                _,x,w_,y0,y1=z;cx_,_y=Q(x,0);u=(X-cx_)/w_;im[m&(u<-.35)]=ME;im[m&(u<-.72)]=CL_
                for s in(-.5,0,.5):l=line(Q(x+s*w_,y0+3),Q(x+s*w_*1.1,y1-9),.7);im[l&m]=NO
            if z=='c':
                for y in(160,174,187):l=line(Q(60,y-3),Q(276-(y-150)*.5,y-2),.8);im[l&m]=ME
                im[m&(Y<171+bo)&(X<250)]=OS
        cx,cy=Q(173+3*vi,92);calavera(im,cx,cy,14,[HI[0],HI[1],HI[2],HI[3],WH,WH],.35+.3*sin(w*2),(255,80,30),1,0,NO)
        for a,b in(((54,142),(100,148)),((100,148),(250,148)),((250,148),(288,132))):l=line(Q(*a),Q(*b),1.9);im[grow(l)]=NO;im[l]=LU[1];im[line(Q(*a),Q(*b),.7)]=LU[2]
        for i in range(3):cx,cy=Q(70+i*10,122);im[(abs(X-cx)<3.4)&(abs(Y-cy)<5)]=LU[0];im[(abs(X-cx)<2.2)&(abs(Y-cy)<3.8)]=LU[2] if (j//4+i)%3 else LU[3]
        for i in range(6):
            cx,cy=Q(98+i*28,167);im[(abs(X-cx)<7)&(abs(Y-cy)<6.6)]=LU[0];im[(abs(X-cx)<5.4)&(abs(Y-cy)<5)]=(6,6,20);im[cir(cx,cy+.5,3.6)]=ME;im[cir(cx,cy+.5,2)]=(255,120,40)
        cx,cy=Q(292,134);calavera(im,cx,cy,8,[LU[0],LU[1],LU[2],LU[3],WH,WH],0,(255,80,30),0,0,NO)
        for z,(y,c,a) in enumerate(((212,HI[0],5),(222,HI[1],4),(233,HI[2],3))):          # olas de lumbre fria
            s=1 if z%2 else -1;t=y+a*np.sin(X*TAU/85+w*s+z*2)+2.4*np.sin(X*TAU/42.5-w*s+z);m=(Y>t)&(Y<t+16-z*3)&(abs(X-170)<160-z*20+8*np.sin(Y*.6+z));im[m]=c;im[m&(Y<t+1.7)]=HI[2+(z>0)];im[m&(Y>t+7)&(Y<t+8.6)&(np.sin(X*TAU/42.5+w*s+z)>.35)]=HI[min(3,z+1)]
        for i in range(14):                                                        # brasas que suben
            t=((j/N)+(i*.382)%1)%1;x=60+(i*53)%230+6*sin(t*6+i);y=172-t*130;r=2.2*(1-t)
            if r>.6:im[cir(x,y,r)]=HI[3] if i%2 else HI[2]
        F.append(im)
    return F
KK=K
if K[0]=='N':K=K[1:];exec(open('claude_navi_dib.py').read())
F=vuelo(K[1]) if K[0]=='v' else globals()['g_'+K]()
assert len(F)==TAM[K][2],(K,len(F))
if K not in('u',) and K[0]!='v':
    d=np.minimum(np.minimum(X+1,W-X),np.minimum(Y+1,H-Y))/7
    for im in F:im[(d<1)&(d<BAY*.55+NOI*.45)]=G
cols=8 if W>140 else 12;R=[im if im.shape[2]==4 else im for im in resplandor(F)];S=np.zeros((H*-(-len(R)//cols),W*cols,4),np.uint8)
for i,A in enumerate(R):S[i//cols*H:i//cols*H+H,i%cols*W:i%cols*W+W]=A
Image.fromarray(S).save(f'game/cl_{KK}.webp',lossless=True,method=6);print(KK,os.path.getsize(f'game/cl_{KK}.webp')//1024,'KB',flush=True)
n=12;c=Image.new('RGB',(W*6,H*2),(96,84,72))
for j in range(n):t=Image.fromarray(R[min(len(R)-1,int(j*len(R)/n+(.0 if K[0]=='v' else .4)))]);c.paste(t,(j%6*W,j//6*H),t)
c.save(f'/tmp/cl/fx_{KK}.png')
