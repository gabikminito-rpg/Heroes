import os,json
os.environ['SZ']='224,160'
exec(open('./eng.py').read())
from PIL import ImageDraw,ImageFont
G=(0,255,0);sin,cos,pi=math.sin,math.cos,math.pi
def size(w,h):
    global W,H,X,Y,BAY,NOI
    W,H=w,h;Y,X=np.mgrid[0:H,0:W].astype(float);BAY=np.tile(np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16,(H//4+1,W//4+1))[:H,:W];NOI=np.random.default_rng(3).random((H,W))
# paletas oscuro -> claro
GOLD=[(110,54,10),(190,112,22),(240,172,48),(255,218,104),(255,246,196),WH]
RED=[(46,6,16),(118,10,28),(200,26,42),(244,78,62),(255,176,134),WH]
MAG=[(56,14,72),(116,30,132),(190,58,184),(242,122,212),(255,204,238),WH]
PINK=[(110,30,70),(200,70,120),(250,130,170),(255,180,204),(255,222,234),WH]
ELEC=[(110,64,0),(214,140,0),(255,204,20),(255,238,90),(255,252,200),WH]
ICE=[(24,44,110),(46,100,190),(96,170,236),(158,218,252),(214,242,255),WH]
LEAF=[(14,44,24),(30,86,38),(62,138,52),(118,190,72),(190,232,120),(240,252,200)]
MINT=[(16,66,74),(34,122,122),(80,190,170),(150,232,204),(214,252,232),WH]
WATER=[(12,40,92),(22,82,150),(40,140,204),(96,200,232),(186,240,250),WH]
STEEL=[(34,40,66),(76,90,128),(136,154,190),(196,212,234),(236,244,255),WH]
BLUE=[(16,24,84),(34,58,160),(66,108,232),(130,172,255),(204,224,255),WH]
BRZ=[(66,26,12),(130,62,24),(196,112,44),(236,166,84),(255,222,156),WH]
WOOD=[(50,26,18),(92,52,30),(140,84,46),(188,126,74),(222,176,120),(244,220,176)]
VOID=[(10,6,20),(34,14,62),(72,30,124),(124,58,196),(190,130,240),WH]
CMY=[(20,200,226),(255,208,30),(240,40,140)];CMYD=[(10,110,150),(196,120,0),(140,10,84)]
def sft(m,dx,dy):
    o=np.zeros_like(m);h,w=m.shape
    o[max(0,dy):h+min(0,dy),max(0,dx):w+min(0,dx)]=m[max(0,-dy):h+min(0,-dy),max(0,-dx):w+min(0,-dx)];return o
def sh3(im,m,p,r=2,o=None):
    """relleno con borde oscuro, luz arriba-izquierda y sombra abajo-derecha. p=paleta"""
    if not m.any():return
    im[grow(m)]=o or p[0];im[m]=p[2];im[m&~sft(m,-r,-r)]=p[1];im[m&~sft(m,r,r)]=p[3];im[m&~sft(m,1,1)&~sft(m,r+1,r+1)&sft(m,0,-1)]=p[4]
def pm(pts):
    i=Image.new('1',(W,H));ImageDraw.Draw(i).polygon([(float(x),float(y)) for x,y in pts],fill=1);return np.array(i)
def tr(pts,a=0,s=1,dx=0,dy=0,sx=1):
    c,n=cos(a),sin(a);return[(dx+s*(x*sx*c-y*n),dy+s*(x*sx*n+y*c)) for x,y in pts]
def cir(x,y,r,sq=1):return np.hypot(X-x,(Y-y)/sq)<r
def line(a,b,w):return seg(a,b,1)[0]<w
def path(pts,w0,w1=None,hump=0):
    w1=w0 if w1 is None else w1;m=np.zeros((H,W),bool);n=max(1,len(pts)-1)
    for i in range(n):
        t=i/n;w=w0+(w1-w0)*t
        if hump:w=.4+hump*sin(pi*min(1,t+.03))
        x0,x1=sorted((pts[i][0],pts[i+1][0]));y0,y1=sorted((pts[i][1],pts[i+1][1]));a,b,c,d=int(max(0,x0-w-2)),int(min(W,x1+w+3)),int(max(0,y0-w-2)),int(min(H,y1+w+3))
        if a<b and c<d:
            xx,yy=X[c:d,a:b],Y[c:d,a:b];dx,dy=pts[i+1][0]-pts[i][0],pts[i+1][1]-pts[i][1];k=np.clip(((xx-pts[i][0])*dx+(yy-pts[i][1])*dy)/(dx*dx+dy*dy+1e-6),0,1);m[c:d,a:b]|=np.hypot(xx-pts[i][0]-k*dx,yy-pts[i][1]-k*dy)<w
    return m
def three(im,m,c0,c1,c2,inner=None):
    im[grow(m)]=c0;im[m]=c1
    if inner is not None:im[inner]=c2
PET=[(0,-1),(.35,-.72),(.62,-.2),(.5,.4),(0,1),(-.5,.4),(-.62,-.2),(-.35,-.72)]
def petal(im,x,y,s,a,p,fl=1):
    m=pm(tr(PET,a,s,x,y,fl))
    if s>3.4:sh3(im,m,p,1)
    else:im[m]=p[3]
def leaf(im,x,y,s,a,p=LEAF,fl=1):
    m=pm(tr([(0,-1.2),(.5,-.4),(.5,.3),(0,1.1),(-.5,.3),(-.5,-.4)],a,s,x,y,fl))
    if s>3:im[grow(m)]=p[0];im[m]=p[3];im[m&(((X-x)*cos(a)+(Y-y)*sin(a))>0)]=p[2];im[path(tr([(0,-1),(0,1)],a,s,x,y),.6)&m]=p[4]
    else:im[m]=p[3]
def flower(im,x,y,s,a,p=PINK,c=(255,220,90)):
    for i in range(5):b=a+i*TAU/5;petal(im,x+cos(b)*s*.75,y+sin(b)*s*.75,s*.72,b+pi/2,p)
    im[cir(x,y,max(1.2,s*.34))]=c
def star5(im,x,y,s,a,p,r=1):
    m=pm([(x+cos(a-pi/2+i*pi/5)*s*(1 if i%2==0 else .46),y+sin(a-pi/2+i*pi/5)*s*(1 if i%2==0 else .46)) for i in range(10)])
    if s>4:sh3(im,m,p,r)
    else:im[m]=p[3]
def heart(im,x,y,s,p=PINK):
    a,b=(X-x)/s,(Y-y)/s;m=(np.hypot(a+.5,b+.35)<.56)|(np.hypot(a-.5,b+.35)<.56)|((abs(a)+b*.95<1.02)&(b>-.2));im[grow(m)]=p[0];im[m]=p[2];disc(im,x-s*.6,y-s*.6,max(1,int(s*.4)),WH)
def plus(im,x,y,s,p=GOLD):
    m=((abs(X-x)<s*.36)&(abs(Y-y)<s))|((abs(Y-y)<s*.36)&(abs(X-x)<s));im[grow(m)]=p[1];im[m]=p[4]
def flake(im,x,y,s,a,p=ICE):
    m=np.zeros((H,W),bool)
    for i in range(6):
        b=a+i*TAU/6;e=(x+cos(b)*s,y+sin(b)*s);m|=line((x,y),e,.8 if s<14 else 1.5)
        if s>5:
            for k in((.55,.34),(.8,.22)) if s>12 else((.6,.34),):
                q=(x+cos(b)*s*k[0],y+sin(b)*s*k[0])
                for d in(-1,1):m|=line(q,(q[0]+cos(b+d*.95)*s*k[1],q[1]+sin(b+d*.95)*s*k[1]),.7 if s<14 else 1.2)
    if s>5:im[grow(m)]=p[1]
    if s>18:im[grow(grow(m))&~grow(m)]=p[0]
    im[m]=WH if s>5 else p[4]
def crystal(im,x,y,h,w,a,p=ICE):
    if h<2:return
    f=lambda q:tr([(u*w,-v*h) for u,v in q],a,1,x,y);m=pm(f([(-.5,0),(-.5,.7),(0,1),(.5,.7),(.5,0)]));im[grow(m)]=p[0];im[m]=p[2];im[pm(f([(-.5,0),(-.5,.7),(0,1),(-.08,.62),(-.08,0)]))&m]=p[4];im[pm(f([(.22,0),(.22,.66),(0,1),(.5,.7),(.5,0)]))&m]=p[1];im[path(f([(-.3,.15),(-.3,.62)]),.7)&m]=WH
class Sp:
    def __init__(s,sd=1):s.q=random.Random(sd);s.l=[]
    def add(s,n,x,y,v,up=0,life=(8,18),k='px',p=GOLD,sx=0,sy=0,g=.25,sz=(2,2),arc=(0,TAU),vy=.8):
        q=s.q
        for _ in range(n):
            a=q.uniform(*arc);u=v*q.uniform(.35,1);s.l.append([x+q.uniform(-sx,sx),y+q.uniform(-sy,sy),cos(a)*u,sin(a)*u*vy-up*q.uniform(.5,1),q.randint(*life),k,p,g,q.uniform(*sz),q.random()*TAU,q.uniform(-.4,.4),0])
    def draw(s,im):
        for t in s.l:
            t[0]+=t[2];t[1]+=t[3];t[3]+=t[7];t[2]*=.97;t[4]-=1;t[9]+=t[10];t[11]+=1
            if t[4]<=0 or not(-12<t[0]<W+12 and -30<t[1]<H+12):continue
            x,y,k,p,z=t[0],t[1],t[5],t[6],t[8]*(1 if t[4]>5 else .35+.13*t[4])
            if k=='px':disc(im,x,y,2 if t[4]>6 else 1,p[3] if t[4]%3 else p[4])
            elif k=='gl':glint(im,x,y,z*3,(p[1],p[3]))
            elif k=='pet':petal(im,x,y,z,t[9],p,max(.3,abs(cos(t[11]*.25+t[9]))))
            elif k=='leaf':leaf(im,x,y,z,t[9],p,max(.35,abs(cos(t[11]*.25))))
            elif k=='fl':flake(im,x,y,z,t[9],p)
            elif k=='st':star5(im,x,y,z,t[9],p)
            elif k=='ht':heart(im,x,y,z,p)
            elif k=='coin':
                m=(np.hypot((X-x)/max(.25,abs(cos(t[11]*.45))),Y-y)<z);im[grow(m)]=GOLD[0];im[m]=GOLD[3];im[m&(X<x)]=GOLD[4]
            elif k=='blob':m=cir(x,y,z);im[grow(m)]=p[1];im[m]=p[3]
            elif k=='rock':m=pm(tr([(-1,-.4),(0,-1),(1,-.3),(.7,.8),(-.6,.9)],t[9],z,x,y));sh3(im,m,p,1)
        s.l=[t for t in s.l if t[4]>0]
def hit(im,x,y,j,p,z=1,sq=1,n=8):
    """impacto: anillo + destello corto"""
    if 0<=j<n:
        im[ring(x,y,(8+6.5*j)*z,max(1.5,(7-j)*z**.5),sq)]=p[4] if j<n*.4 else p[2]
        if j<6:glint(im,x,y,[20,32,26,18,11,6][j]*z**.72,(p[1],p[3]))
def swirl(im,cx,cy,Rm,ph,p,sq=1,arms=3,tw=6,dark=.0):
    if Rm<3:return
    r=np.hypot(X-cx,(Y-cy)/sq);t=np.arctan2((Y-cy)/sq,X-cx);l=np.log(np.maximum(r,2));e=Rm*(1+.09*np.cos(arms*t+tw*l-arms*ph));v=.6*(.5+.5*np.cos(arms*t+tw*l-arms*ph))**1.3+.24*(.5+.5*np.cos((2*arms+1)*t+1.8*tw*l-(2*arms+1)*ph));v=v*(1.2-r/(Rm+1)*.75)+.7*np.clip(1-r/(Rm*.45+1),0,1)**1.6-dark;m=r<e;grad(im,m,np.clip(v,0,.999),p);im[m&(r>e-2.2)]=p[1];return m
def beam(im,x,w,y0,y1,f,p):
    if w<1:return
    u=abs(X-x)/w;m=(u<1+.1*np.sin(Y*.3-f*1.4))&(Y>=y0)&(Y<=y1);v=1-u*.95+.13*np.sin(Y*.22-f*1.7+X*.4);grad(im,m,np.clip(v,0,.999),p[1:],.4)
def slash(im,cx,cy,R,w,a0,a1,j,p,sq=1,hold=3,last=9):
    """media luna que barre y se adelgaza"""
    if not 0<=j<last:return None
    m,d,s=cres(cx,cy,R,w,a0,a1,eo((j+1)/3),sq,cl((j-hold)/(last-hold))**1.2);im[grow(grow(m))&~grow(m)]=p[0];im[grow(m)&~m]=p[1];im[m]=p[2];im[m&(d<.66)]=p[3];im[m&(d<.36)]=WH;return m
def thrust(im,a,b,j,w,p,last=11,gl=1):
    if not 0<=j<last:return
    dx,dy=b[0]-a[0],b[1]-a[1];ta=cl((j-3)/(last-2))**1.3;a2=(a[0]+dx*ta,a[1]+dy*ta);b2=b if j else (a[0]+dx*.7,a[1]+dy*.7);w=w*[.7,1,.85,.7,.58,.48,.4,.32,.26,.2,.16,.12,.1][min(12,j)]
    d,k=seg(a2,b2,1);t=d/np.maximum(w*k**1.1*np.clip((1-k)*7,0,1)**.8,.001);im[t<1.4]=p[0];im[t<1.08]=p[1];im[t<.82]=p[3];im[t<.55]=WH
    if j<7 and gl:glint(im,a[0]+dx*.75,a[1]+dy*.75,[14,26,20,14,9,6,3][j]*gl,(p[1],p[3]))
def zap(im,a,b,sd,amp,p=ELEC,th=0):
    m=bolt(a,b,random.Random(sd),amp)
    if th:m=grow(m)|sft(m,1,0)
    g=grow(m);im[grow(g)]=p[1];im[g]=p[3];im[m]=WH
class Fire:
    def __init__(s):s.h=np.zeros((H,W))
    def step(s,f,cool=1):
        u=np.zeros_like(s.h);u[:-2]=s.h[2:];wv=np.sin(Y*.16+f*.7)+.6*np.sin(X*.11+Y*.09+f*.45);u=np.take_along_axis(u,np.clip((X+np.round(wv*.8)).astype(int),0,W-1),1);u=(u*2+np.roll(u,1,1)+np.roll(u,-1,1)+np.roll(u,1,0))/5;u[:,:2]=0;u[:,-2:]=0
        n=.5+.25*np.sin(X*.42+1.3*np.sin((Y+f*3)*.13)+f*.2)+.25*np.sin(X*.23-(Y+f*4)*.21);s.h=np.maximum(0,u-(.014+.12*n**1.5)*cool)
    def draw(s,im,p):m=s.h>.17;im[grow(m)]=p[0];grad(im,m,(s.h-.1)/.86,p,.35)
def cracks(im,x,y,f,c,p,n=6,sd=5,st=11):
    r=random.Random(sd)
    for s in(-1,1):
        a=(x,y)
        for z in range(n):
            b=(a[0]+s*r.uniform(st*.7,st),y+z%2*7-3+r.uniform(-2,3))
            if abs(b[0]-x)<=f*14:im[line(a,b,2.5)]=p[0];im[line(a,b,1.3)]=c
            a=b
def text(im,t,x,y,s,a=0,c=WH,o=None):
    ft=ImageFont.load_default_imagefont() if hasattr(ImageFont,'load_default_imagefont') else ImageFont.load_default();b=ft.getbbox(t);i=Image.new('L',(b[2]+2,b[3]+2));ImageDraw.Draw(i).text((1,0),t,font=ft,fill=255);i=i.crop(i.getbbox());i=i.resize((int(i.width*s),int(i.height*s)),0)
    if a:i=i.rotate(-a*180/pi,expand=True,resample=0)
    m=np.zeros((H,W),bool);A=np.array(i)>127;x0,y0=int(x-i.width/2),int(y-i.height/2)
    for yy,xx in zip(*np.nonzero(A)):
        if 0<=y0+yy<H and 0<=x0+xx<W:m[y0+yy,x0+xx]=1
    if o:im[grow(m)]=o
    im[m]=c;return m
META={}
def make(id,k,w,h,n,fn,fade=9,cols=10,z=1,init=None):
    size(w,h);S=type('S',(),{})();S.p=Sp(sum(map(ord,id+k)));S.f=Fire()
    if init:init(S)
    fr=[]
    for f in range(n):
        im=new();fn(im,f,S);S.p.draw(im);dissolve(im,(f-(n-fade-1))/fade);fr.append(im)
    nm=f'px_{id}_{k}';c=[x for x in fr];allm=0
    game(nm,fr,cols,z);META[nm]=[w*z,h*z,n,cols]
    o=Image.new('RGB',(W*8,H))
    for j in range(8):
        q=fr[int((j+.4)*(n-1)/8)].copy();q[(q==np.array(G)).all(2)]=(74,78,92);o.paste(Image.fromarray(q),(j*W,0))
    o.save(f'lr/{id}_{k}.png');np.save(f'lr/{id}_{k}.npy',np.stack(fr))
FN=16
def proj(id,head,trail,end,fly=None):
    """basico que vuela: punta a la derecha, 16 de vuelo + 10 de final"""
    def fn(im,f,S):
        cx,cy=W-49,H/2;e=f-FN+1
        if e<=0:trail(im,f,S,cx,cy);head(im,f,S,cx,cy)
        else:end(im,e,S,cx,cy)
    make(id,'a',132,88,26,fn,6,9,2)

exec(open('./tajo.py').read())
LUBP=[(84,4,22),(170,14,36),(232,48,58),(255,132,116),(255,232,220)]
STP=[(44,26,130),(88,66,220),(146,132,255),(206,200,255),(255,255,255)]
AUP=[(34,66,158),(70,126,228),(140,196,255),(210,234,255),(255,255,255)]
AGP=[(14,70,150),(36,136,206),(96,204,236),(184,240,250),(255,255,255)]
MEP=[(130,8,30),(206,24,44),(250,84,52),(255,196,84),(255,248,196)]
VIP=[(50,104,160),(100,168,212),(170,220,242),(220,243,252),(255,255,255)]
def slash(im,cx,cy,R,w,a0,a1,j,p,sq=1,hold=3,last=9):
    p=ROS if p is PINK else MEP if p is RED else p if len(p)==5 else LUBP
    tajo(im,('arc',cx,cy,R,a0,a1,sq),j,int(last*1.7),p,w*1.5,int(cx*7+cy*3+R),.3,1.3,3,12,12)
def tcorte(im,a,b,j,T,p,w,sd=0,**k):tajo(im,('line',a[0],a[1],b[0],b[1]),j,T,p,w,sd,.28,1.5,3,14,16,**k)
def tproj(id,pal,sd,ex=None):
    def fn(im,f,S):
        cx,cy=W-49,H/2
        if ex and f<20:ex(im,f,S,cx,cy,0)
        tajo(im,('arc',cx-31,cy,34,1.8,-1.8,1.02),f,27,pal,27,sd,.6,1.3,5,22,20,.12)
        if ex and f<20:ex(im,f,S,cx,cy,1)
    make(id,'a',132,88,26,fn,3,9,2)

def thrust(im,a,b,j,w,p,last=11,gl=1):
    q=p if len(p)==5 else {BLUE[2]:AUP,GOLD[2]:ORO,BRZ[2]:BRO}.get(tuple(p[2]),VIP if tuple(p[4])==(244,252,255) else ESP)
    b=(a[0]+(b[0]-a[0])*.92,a[1]+(b[1]-a[1])*.92)
    punta(im,a,b,j,int(last*1.3),q,w*1.9,int(a[1]*3+b[1]+w))
