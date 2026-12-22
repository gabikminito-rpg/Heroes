import sys,json; sys.path[:0]=['/home/claude/titan','/home/claude/titan/chibi']
from rigc import *; from lib2 import *; import tajo_r, random
from tomo import tomo
from PIL import Image
OUT='/home/claude/titan/juego/a/'; M={}
def sv(a,n): a=np.array(a); a[a[...,3]==0]=0; Image.fromarray(a).save(OUT+n+'.webp',lossless=True,quality=100,method=6)
def tira(L,n,cols=None):
    """L = [(img volteada, px, py)] piv; todas en celdas iguales"""
    l=max(p[1] for p in L); t=max(p[2] for p in L); w=l+max(p[0].shape[1]-p[1] for p in L); h=t+max(p[0].shape[0]-p[2] for p in L); cols=cols or len(L); o=np.zeros((h*-(-len(L)//cols),w*cols,4),np.uint8)
    for i,(a,x,y) in enumerate(L): Y=i//cols*h+t-y; X=i%cols*w+l-x; o[Y:Y+a.shape[0],X:X+a.shape[1]]=a
    sv(o,n); M[n]=dict(src='a/'+n+'.webp',cw=int(w),ch=int(h),ax=int(l),ay=int(t),fn=len(L),cols=cols); print(n,o.shape)
def rec(p,suelo=False):
    if suelo: p.a[p.oy+SU:]=False
    a=np.array(p.img())[:,::-1]; ys,xs=np.nonzero(a[...,3]); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; ax=p.W-1-p.ox-80; ay=p.oy+SU; return a[y0:y1,x0:x1],int(ax-x0),int(ay-y0)
# katanas de la espalda: 8 posiciones, normal y encendida; el pivote es el suelo de la titan
tira([rec(chibi('rider','atras',w=0,**{'k%d'%k:int(k==i) for k in range(8)},**{'b%d'%i:b})) for b in (0,1) for i in range(8)],'tt_kat',8)
# tambores: 7 posiciones, apagado y prendido; aro
import rig_centella as RC
def tam(i,on):
    p=T(*LZ['centella'])
    with p.tf((80,SU),0,(0,0),ESC), p.tf((80,100),0,(0,6),.88):
        a=math.radians([-10,20,52,90,128,160,190][i]); RC.tambor(p,80+math.cos(a)*93.5,78-math.sin(a)*93.5,15.5*(1.06 if on else 1),a,on)
    return p
tira([rec(tam(i,o)) for o in (0,1) for i in range(7)],'tt_tam',7)
tira([rec(chibi('centella','atras',w=0,lit=0,**{'v%d'%k:0 for k in range(7)}))],'tt_aro')
# alas cerradas al frente de Mary, una por una
tira([rec(chibi('mary','alasf',w=0,cap=1,**{'e%d'%k:int(k==i) for k in range(6)}),True) for i in range(6)],'tt_ala',6)
# proyectiles
from rig_rider import hoja,GO
from rig_mary import lanza,pluma
def pz(fn,W=260,H=140):
    p=T(W,H,W//2,H//2); fn(p); a=np.array(p.img())[:,::-1]; ys,xs=np.nonzero(a[...,3]); return a[ys.min():ys.max()+1,xs.min():xs.max()+1],int(W//2-xs.min()),int(H//2-ys.min())
def kv(p):
    hoja(p,-30,0,34,0,7,5); p.vol(p.taper([(-32,-6),(-32,6)],(3,3)),GO,1,'#2a0610'); p.part(p.taper([(-50,0),(-34,0)],(4,4)),'#4a1020','#2a0610')
def rot(fn,a):
    def g(p):
        with p.tf((0,0),a): fn(p)
    return g
tira([pz(rot(kv,a)) for a in range(0,91,10)],'tt_kvue')   # 0 = horizontal, 90 = hacia abajo
tira([pz(rot(lambda p:lanza(p,0,0,0,150),a)) for a in range(0,61,10)],'tt_lan')
tira([pz(lambda p,k=k:pluma(p,0,0,math.radians(k*45),14,4.5)) for k in range(8)],'tt_plu')
# tajo de Rider (el de fuego original): nace chico y crece; dos tamanos
def taj(e0,e1,n):
    L=[]
    for j in range(30):
        sc=e0+(e1-e0)*min(1,j/19); a,ax,ay=tajo_r.cuadro(j,round(sc*50)/50); a=a[:,::-1]; L.append((a,int(a.shape[1]-ax),int(ay)))
    # recorta cada cuadro a lo que se ve
    Q=[]
    for a,x,y in L:
        ys,xs=np.nonzero(a[...,3]); 
        if not len(ys): Q.append((np.zeros((1,1,4),np.uint8),0,0)); continue
        y0,x0=ys.min(),xs.min(); Q.append((a[y0:ys.max()+1,x0:xs.max()+1],int(x-x0),int(y-y0)))
    tira(Q,n,6)
taj(.34,.74,'tt_tajo'); taj(.30,1.18,'tt_luna'); taj(.16,.34,'tt_tajito')
# golpazo
def est(k,R=40):
    p=T(R*4,R*4,R*2,R*2); rr=random.Random(3); u=[.45,.85,1.05,1.12,1.15,1.17,1.18][k]; pal=('#fffbd6','#ffe14a','#f08a14','#7a3a08')
    if k<5:
        P=[]; n=11
        for i in range(n*2): a=i*math.pi/n+.3; r=R*u*((.92+.4*rr.random()) if i%2==0 else .46); P.append((math.cos(a)*r,math.sin(a)*r,'c'))
        m=p.poly(P,.45); p.part(m,pal[2],pal[3]); p.put(p.poly([(x*.78,y*.78,'c') for x,y,_ in P],.45),pal[1]); p.put(p.poly([(x*.52,y*.52,'c') for x,y,_ in P],.45),pal[0])
        if k>=3: h=p.disc(0,0,R*(.3 if k==3 else .55)); p.a[h]=False
    if k>=2: r=R*(.7+.22*k); m=p.disc(0,0,r)&~p.disc(0,0,max(1,r-(8-k))); p.part(m,pal[1],pal[3]) if k<6 else p.put(m,pal[1])
    return np.array(p.img()),R*2,R*2
tira([est(k) for k in range(7)],'tt_est')
for k in ('rider','centella','mary'): sv(tomo(k),'tomo_'+k)
json.dump(M,open(OUT+'../piezas.json','w'))
