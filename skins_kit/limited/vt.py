"""herramientas para vestir a una heroína sobre sus cuadros originales: máscaras por color, rampas de luz y piezas dibujadas en la misma rejilla de pixel"""
import numpy as np,cv2,math,sys
from PIL import Image,ImageDraw
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from hoja import cel,A as ART
sin,cos,pi=math.sin,math.cos,math.pi
def K(c):
    if isinstance(c,str):
        c=c.lstrip('#');c=''.join(q*2 for q in c) if len(c)==3 else c;return tuple(int(c[i:i+2],16) for i in(0,2,4))
    return tuple(int(v) for v in c)
def hsv(a):q=cv2.cvtColor(a[...,:3],cv2.COLOR_RGB2HSV).astype(np.float32);return q[...,0]*2,q[...,1]/255,q[...,2]/255
def cc(m,mn=6):n,l,st,c=cv2.connectedComponentsWithStats(m.astype(np.uint8),connectivity=8);return l,[(i,*st[i],*c[i]) for i in range(1,n) if st[i][4]>=mn]
_el=lambda r:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1))
def dil(m,r):return cv2.dilate(m.astype(np.uint8),_el(r))>0
def ero(m,r):return cv2.erode(m.astype(np.uint8),_el(r))>0
def ramp(L,S):x=[q[0] for q in S];C=[K(q[1]) for q in S];return np.stack([np.interp(L,x,[c[k] for c in C]) for k in range(3)],-1)
class P:   # pieza en rejilla de u px; coordenadas = px del cuadro (se dividen entre u)
    def __init__(s,W,H,u=2):s.u=u;s.i=Image.new('RGBA',(W//u+1,H//u+1));s.d=ImageDraw.Draw(s.i);s.d.fontmode='1'
    def q(s,v):return math.floor(v/s.u+1e-6)
    def p(s,L,c):s.d.polygon([(s.q(x),s.q(y)) for x,y in L],fill=(*K(c),255));return s
    def ln(s,L,c,w=1):s.d.line([(s.q(x),s.q(y)) for x,y in L],fill=(*K(c),255),width=w);return s
    def r(s,x0,y0,x1,y1,c):s.d.rectangle((s.q(x0),s.q(y0),s.q(x1),s.q(y1)),fill=(*K(c),255));return s
    def px(s,x,y,c):
        x,y=s.q(x),s.q(y)
        if 0<=x<s.i.width and 0<=y<s.i.height:s.i.putpixel((x,y),(*K(c),255))
        return s
    def e(s,x,y,rx,ry,c,ang=0):
        yy,xx=np.mgrid[0:s.i.height,0:s.i.width];X,Y=(xx+.5)*s.u-x,(yy+.5)*s.u-y;ca,sa=cos(ang),sin(ang);m=((X*ca+Y*sa)/rx)**2+((-X*sa+Y*ca)/ry)**2<=1;return s.m(m,c)
    def m(s,m,c):a=np.array(s.i);a[m]=(*K(c),255);s.i=Image.fromarray(a,'RGBA');s.d=ImageDraw.Draw(s.i);s.d.fontmode='1';return s
    def poly(s,L):t=Image.new('L',s.i.size);ImageDraw.Draw(t).polygon([(s.q(x),s.q(y)) for x,y in L],fill=1);return np.array(t)>0
    def som(s,c,L=None,m=None):   # sombra o luz: solo sobre lo ya pintado
        m=s.poly(L) if L is not None else m;m=m&(np.array(s.i)[...,3]>0);return s.m(m,c)
    def ori(s,c='#120a1a'):   # contorno
        a=np.array(s.i);m=a[...,3]>0;g=m.copy();g[1:]|=m[:-1];g[:-1]|=m[1:];g[:,1:]|=m[:,:-1];g[:,:-1]|=m[:,1:];a[g&~m]=(*K(c),255);s.i=Image.fromarray(a,'RGBA');s.d=ImageDraw.Draw(s.i);s.d.fontmode='1';return s
    def sale(s,W,H):return np.array(s.i.resize((s.i.width*s.u,s.i.height*s.u),0))[:H,:W]
def pega(o,t,mask=None):m=t[...,3]>0;m=m if mask is None else m&mask;o[m]=t[m];return o
def detras(o,t):   # pone t atrás de lo que ya hay
    al=o[...,3:4]/255.;r=o.copy();m=t[...,3]>0;r[...,:3]=np.where(m[...,None],o[...,:3]*al+t[...,:3]*(1-al),o[...,:3]).astype(np.uint8);r[...,3]=np.where(m,255,o[...,3]);return r
class V:   # cuadro abierto para vestir
    def __init__(s,id,k='I',j=0,pad=(0,0,0,0)):
        a=np.array(cel(id,k,j));l,t,r,b=pad;a=np.pad(a,((t,b),(l,r),(0,0)));s.a=a;s.H,s.W=a.shape[:2];s.h,s.s,s.v=hsv(a);s.L=a[...,:3].mean(2)/255;s.al=a[...,3];s.on=s.al>90;s.yy,s.xx=np.mgrid[0:s.H,0:s.W];s.o=a[...,:3].astype(float)
    def box(s,x0,y0,x1,y1):return (s.xx>=x0)&(s.xx<x1)&(s.yy>=y0)&(s.yy<y1)
    def col(s,h0,h1,s0=0,s1=1.01,v0=0,v1=1.01):h=((s.h>=h0)&(s.h<=h1)) if h0<=h1 else ((s.h>=h0)|(s.h<=h1));return s.on&h&(s.s>=s0)&(s.s<=s1)&(s.v>=v0)&(s.v<=v1)
    def pin(s,m,R):s.o[m]=(ramp(s.L,R) if isinstance(R,list) else R)[m]
    def fin(s):return np.dstack([np.clip(s.o,0,255),np.where(s.al>200,255,s.al)]).astype(np.uint8)
def B4(H,W,u=2):t=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16;return np.tile(t,(H//(4*u)+1,W//(4*u)+1)).repeat(u,0).repeat(u,1)[:H,:W]
def grad(u,R1,R2,u4,pasos=4):q=np.clip(np.floor(np.clip(u,0,1)*pasos+u4*.9)/pasos,0,1)[...,None];return R1*(1-q)+R2*q
def zonas(f,Z,lin=None,mn=5,suelta=()):   # Z={nombre:semilla}; lo que no entra toma la zona vecina. Devuelve {nombre:mascara}
    N=list(Z);R=np.zeros((f.H,f.W),np.uint8)
    for i,n in enumerate(N):
        m=Z[n]&(R==0)
        if n not in suelta:
            l,c=cc(m,mn);m=np.isin(l,[q[0] for q in c])
        R[m]=i+1
    lin=(f.L<.2)&(f.al>60) if lin is None else lin;lin&=(R==0);falta=(R==0)&~lin&(f.al>6)
    base=(R>0);_,lb=cv2.distanceTransformWithLabels((~base).astype(np.uint8),cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);mp=np.zeros(lb.max()+1,np.uint8);mp[lb[base]]=R[base];R[falta]=mp[lb[falta]]
    D={n:R==i+1 for i,n in enumerate(N)};D['lin']=lin;return D
def bm(s,F,x,y,C):   # mapa de letras; x,y = esquina en px
    for j,q in enumerate(F):
        for i,k in enumerate(q):
            if k in C:s.px(x+i*s.u,y+j*s.u,C[k])
    return s
P.bm=bm
ROSA=["..ddd..",".dppld.","dplpppd","dpdllpd","dppddpd",".dpppd.","g.ddd.g","gg...gg"]
def rosa(c,x,y,cs=('#ffb0dc','#e0409c','#8a1a6a','#3f8a4a')):return c.bm(ROSA,x,y,dict(l=cs[0],p=cs[1],d=cs[2],g=cs[3]))
