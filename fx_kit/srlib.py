_d='./'
exec(open(_d+'urlib.py').read())
exec(open(_d+'ur1.py').read().split('def gen(')[0].replace("exec(open('./urlib.py').read())",''))
exec(open(_d+'ur2.py').read().split('exec(open(')[0] if 0 else open(_d+'ur2.py').read().split("exec(open('./ur1.py')")[0].replace("exec(open('./urlib.py').read())",''))
import sys
WIND=[(40,70,110),(90,140,180),(160,206,230),(214,238,248),(244,252,255),WH]
LAV=[(50,34,96),(104,76,170),(160,130,226),(204,184,250),(236,228,255),WH]
CRIM=[(28,4,16),(96,8,30),(190,20,46),(244,64,64),(255,160,120),WH]
SKY=[(24,40,120),(50,100,210),(96,170,255),(170,216,255),(226,242,255),WH]
PLUM=[(34,16,60),(84,40,124),(136,76,180),(186,130,224),(224,196,250),WH]
MAR=[(16,50,60),(24,104,110),(60,170,160),(140,220,200),(220,250,236),WH]
def swapped(fn,**k):
    old={a:globals()[a] for a in k}
    def g(*a):
        globals().update(k)
        try:return fn(*a)
        finally:globals().update(old)
    return g
def gg(f,n,a=8,b=8):return eo(f/a)*(1-cl((f-(n-b-9))/b))
def tornado(im,cx,yb,h,w,f,p,n=8,g=1):
    for i in range(n):
        u=i/(n-1);y=yb-u*h*g;R=(w*.2+w*.8*u**1.2)*g
        for s in range(2):a=f*.62+i*.85+s*pi;m,d,_=cres(cx+4*sin(f*.22+i*.6)*u*2,y,R,4+w*.09*u+2,a,a+2.6,1,.3);im[grow(m)]=p[0] if s else p[1];im[m]=p[2] if s else p[3];im[m&(d<.42)]=WH
def comet(im,x,y,ux,uy,L,s,f,p):
    for w,c,l in((s*1.5,p[0],1),(s*1.2,p[1],.95),(s*.9,p[2],.84),(s*.6,p[3],.7),(s*.34,p[4],.55)):
        d,k=seg((x+ux*L*l,y+uy*L*l),(x,y),1);im[d<w*k**.8*(1+.22*np.sin(k*14+f*1.4))]=c
def halo(im,x,y,R,p,w=2.4,sq=.3):m=ring(x,y,R,w,sq);im[grow(m)]=p[1];im[m]=p[4]
def ally(id,fn,n=50):make(id,'s',96,120,n,fn)
def E_(id,n,fn):make(id,'s',144,144,n,fn)
def U_(id,n,fn):make(id,'u',224,160,n,fn)
def bx(im,pts,p,r=2):return sh3(im,pm(pts),p,r)
def ell(im,x,y,rx,ry,p,r=2):m=np.hypot((X-x)/max(rx,.1),(Y-y)/max(ry,.1))<1;sh3(im,m,p,r);return m
def shot(id,head,trail,p,k='px',**q):basic(id,head,trail,p,k,**q)
def glove(im,x,y,s,a,p=RED):
    T=lambda q:tr(q,a,s,x,y);sh3(im,pm(T([(-1.5,-.5),(-.8,-.55),(-.8,.55),(-1.5,.5)])),[(90,80,100),(190,186,204),(236,236,246),WH,WH,WH],1)
    m=cir(*T([(.1,-.08)])[0],s*.86)|cir(*T([(-.45,.1)])[0],s*.62);sh3(im,m,p,max(1,int(s*.16)));q=cir(*T([(-.05,.5)])[0],s*.4);sh3(im,q,p,1)
def drape(im,g):pass
def arrow(im,x,y,L,a,p=STEEL,fl=RED,w=1):
    m=path(tr([(0,0),(-L,0)],a,1,x,y),1.3*w);im[grow(m)]=WOOD[0];im[m]=WOOD[4];poly3(im,[(5,0),(-6,-4.6),(-3,0),(-6,4.6)],p,1,a,w,x,y)
    for d in(-1,1):poly3(im,[(-L+8*w,0),(-L-4*w,d*5.5*w),(-L-9*w,d*5.5*w),(-L-1*w,0)],fl,1,a,1,x,y)
RB=[PINK,ORG,GOLD,LEAF,SKY,LAV]
def clock(im,x,y,R,ah,am,p=PLUM):
    m=cir(x,y,R);sh3(im,m,GOLD,3);m=cir(x,y,R*.86);im[m]=(248,242,226);im[m&(np.hypot(X-x,Y-y)>R*.8)]=p[2]
    for i in range(12):b=i*TAU/12;im[line((x+cos(b)*R*.64,y+sin(b)*R*.64),(x+cos(b)*R*.75,y+sin(b)*R*.75),1.7 if i%3==0 else .8)]=p[1]
    for a,L,w in((ah,.42,2.2),(am,.66,1.4)):q=path([(x-cos(a)*R*.1,y-sin(a)*R*.1),(x+cos(a)*R*L,y+sin(a)*R*L)],w*R/40);im[q]=p[0]
    im[cir(x,y,R*.07+1)]=GOLD[2]
def gear(im,x,y,R,a,p=GOLD,n=8,hole=.38):
    r=np.hypot(X-x,Y-y);t=np.arctan2(Y-y,X-x)-a;m=(r<R*np.where(np.cos(n*t)>0,1.0,.78))&(r>R*hole);sh3(im,m,p,max(1,int(R*.1)));im[(r<R*(hole+.2))&(r>R*(hole+.1))&m]=p[1]
