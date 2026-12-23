exec(open('/tmp/fx4/base.py').read())
exec(open('/tmp/fx4/tajo.py').read())
import tajo_r
RSA=[(34,6,18),(118,12,36),(204,30,58),(252,104,116),(255,204,206),WH]
RSN=[(12,6,14),(46,22,40),(86,44,66),(136,74,98),(206,140,156),WH]      # rosa negra
ESPI=[(10,14,12),(24,44,30),(44,78,44),(88,130,70),(160,190,120),WH]     # tallo con espinas
PRS=[(96,8,30),(186,22,50),(240,70,88),(255,156,160),(255,236,232)];tajo_r.ROSA=PRS
MAGE=[(48,10,92),(120,28,170),(222,60,214),(255,140,240),(255,222,255),WH]
CIAN=[(10,38,104),(18,104,186),(44,200,244),(150,242,255),(230,255,255),WH]
ORA=[(130,60,8),(206,124,20),(250,190,50),(255,232,130),(255,250,210),WH]
FEN=[(92,14,8),(186,42,10),(248,110,22),(255,184,52),(255,240,160),WH];PFE=[(140,18,8),(226,62,14),(255,136,28),(255,206,74),(255,250,200)]
OTO=[(76,22,10),(160,44,18),(228,100,28),(255,172,52),(255,228,130),WH];MAPL=[(70,10,14),(150,24,24),(222,60,34),(252,134,58),(255,212,140),WH]
CIS=[(10,6,18),(36,26,54),(70,52,100),(122,96,166),(200,176,236),WH];CRI=[(48,6,24),(128,14,44),(216,40,70),(255,124,136),(255,216,220),WH]
def rosa_(im,x,y,s,a=0,p=RSA,ab=1,q2=None):
    """rosa vista de frente; ab = que tan abierta (0 boton .. 1)"""
    q2=q2 or p
    if s<3:im[cir(x,y,max(1,s))]=p[2];return
    for n,(r,z,o,P_) in enumerate(((.92,.62,0,p),(.62,.52,.6,p),(.34,.42,1.3,q2))):
        r*=.35+.65*ab
        for i in range(5 if n<2 else 3):
            b=a+o+i*TAU/(5 if n<2 else 3);u,v=x+cos(b)*s*r*.62,y+sin(b)*s*r*.62;m=ell(u,v,s*z*.62,s*z*.72,b);sh3(im,m,P_,max(1,int(s*.09)))
    c=cir(x,y,s*.24);im[grow(c)]=p[0];im[c]=q2[2]
    m=path([(x+s*.2*(t/12)*cos(a+t*.8),y+s*.2*(t/12)*sin(a+t*.8)) for t in range(13)],max(.6,s*.035));im[m&cir(x,y,s*.3)]=p[0]
def espina(im,P_,w,p=ESPI,k=1,paso=7,pu=RSA):
    """tallo con espinas a lo largo de P_ hasta la fraccion k"""
    n=max(2,int(len(P_)*k));P_=P_[:n];m=path(P_,w,w*.5);e=np.zeros((H,W),bool)
    for i in range(2,n-1,paso):
        x,y=P_[i];dx,dy=P_[i+1][0]-P_[i-1][0],P_[i+1][1]-P_[i-1][1];L=math.hypot(dx,dy)+.01;s=1 if (i//paso)%2 else -1;nx,ny=-dy/L*s,dx/L*s;e|=pm([(x-dx/L*2.4,y-dy/L*2.4),(x+dx/L*2.4,y+dy/L*2.4),(x+nx*(w+4.4)+dx/L*1.5,y+ny*(w+4.4)+dy/L*1.5)])
    im[grow(m|e)]=p[0];im[e]=p[3];im[m]=p[2];im[m&~sft(m,1,1)]=p[3]
def petalos(im,x,y,j,T,n,R,p,sd=0,g=26,s0=6):
    q=random.Random(sd);k=j/T
    if not 0<=k<1:return
    for i in range(n):
        a=q.uniform(0,TAU);d=R*q.uniform(.3,1)*eo(k*1.5);xx=x+cos(a)*d+4*sin(j*.35+i);yy=y+sin(a)*d*.75+g*k*k;s=s0*q.uniform(.6,1.1)*(1-k)**.5
        if k<q.uniform(.6,1):petal(im,xx,yy,s,a+j*.2+i,p if i%3 else RSN,max(.35,abs(cos(j*.25+i))))
def riel(im,j,esc,giro,pal,x,y,fl=1):
    """el tajo de Rider: nace chico y va creciendo; el frente cae en x,y"""
    if not 0<=j<30:return
    a,ax,ay=tajo_r.cuadro(j,esc,giro,pal)
    if fl<0:a=a[:,::-1];ax=a.shape[1]-ax
    x0,y0=round(x-ax),round(y-ay);h,w=a.shape[:2]
    for yy in range(max(0,-y0),min(h,H-y0)):
        xs=np.nonzero(a[yy,:,3])[0];ok=(xs+x0>=0)&(xs+x0<W);im[yy+y0,xs[ok]+x0]=a[yy,xs[ok],:3]
def tubo(im,P_,w,p,f=0):
    """linea de energia: borde, cuerpo y nucleo"""
    im[grow(grow(path(P_,w,w*.8)))]=p[0];im[grow(path(P_,w*.85,w*.7))]=p[1];im[path(P_,w*.7,w*.6)]=p[2];im[path(P_,w*.42,w*.3)]=p[4]
def saturno(im,x,y,R,a,p=MAGE,q=CIAN,lu=0,n=0):
    """planeta con anillo; n luces prendidas"""
    if R<2:return
    t=tr([(0,0)],0)[0];u=(X-x)*cos(a)+(Y-y)*sin(a);v=-(X-x)*sin(a)+(Y-y)*cos(a);an=lambda r0,r1:(np.hypot(u/1.0,v/.26)<R*r1)&(np.hypot(u,v/.26)>R*r0)
    at=an(1.42,1.96)&(v<0);im[grow(at)]=q[0];im[at]=q[2];im[at&an(1.6,1.72)]=q[1]
    m=cir(x,y,R);im[grow(m)]=p[0];sh3(im,m,p,max(2,int(R*.18)));b=(np.sin(v/R*7+.6)>.35)&m;im[b]=p[1];im[b&(u<-R*.1)]=p[2]
    ad=an(1.42,1.96)&(v>=0);im[grow(ad)]=q[0];im[ad]=q[3];im[ad&an(1.6,1.72)]=q[1]
    for i in range(lu):
        g=.35+i*(pi-.7)/(lu-1);xx,yy=R*1.69*cos(g),R*.26*1.69*sin(g);X_,Y_=x+xx*cos(a)-yy*sin(a),y+xx*sin(a)+yy*cos(a);o=cir(X_,Y_,max(1.4,R*.13));im[grow(o)]=q[0];im[o]=ORA[3] if i<n else q[1]
def supernova(im,x,y,j,p,q,z=1,T=16):
    if not 0<=j<T:return
    if j<2:im[star(round(x),round(y),70*z)]=WH;im[star(round(x),round(y),46*z,1)]=p[4]
    r=np.hypot(X-x,Y-y);a=np.arctan2(Y-y,X-x);R=(10+42*eo(j/9))*z;w=R*(.62*(1-j/T)**1.3)
    m=(r<R*(1+.16*np.cos(a*8+j*.3)+.08*np.cos(a*13-j*.5)))&(r>(R-w)*(1+.1*np.cos(a*7)));grad(im,m,np.clip((r-(R-w))/(w+.1),0,.999)*.9,q[4:0:-1] if j<6 else p[4:0:-1],.6);im[grow(m)&~m]=p[0]
    if j<9:
        for i in range(8):b=i*TAU/8+.2;L=R*(1.5-.05*j);im[line((x+cos(b)*R*.9,y+sin(b)*R*.9),(x+cos(b)*L,y+sin(b)*L),1.5*(1-j/10))]=q[3] if i%2 else WH
