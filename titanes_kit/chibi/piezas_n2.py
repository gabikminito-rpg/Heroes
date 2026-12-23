# piezas de Brisa, Aurora y Bridget: ráfaga de viento que crece, aguja de tejer, ovillo y tajo de plata. Se suman a piezas.json
import sys,json,math,random; sys.path[:0]=['/home/claude/titan','/home/claude/titan/chibi']
from lib2 import *; import tajo_r
from PIL import Image
OUT='/home/claude/titan/juego/a/'; M=json.load(open(OUT+'../piezas.json')) if __import__('os').path.exists(OUT+'../piezas.json') else {}; c='c'
def sv(a,n): a=np.array(a); a[a[...,3]==0]=0; Image.fromarray(a).save(OUT+n+'.webp',lossless=True,quality=100,method=6)
def tira(L,n,cols=None):
    l=max(p[1] for p in L); t=max(p[2] for p in L); w=l+max(p[0].shape[1]-p[1] for p in L); h=t+max(p[0].shape[0]-p[2] for p in L); cols=cols or len(L); o=np.zeros((h*-(-len(L)//cols),w*cols,4),np.uint8)
    for i,(a,x,y) in enumerate(L): Y=i//cols*h+t-y; X=i%cols*w+l-x; o[Y:Y+a.shape[0],X:X+a.shape[1]]=a
    sv(o,n); M[n]=dict(src='a/'+n+'.webp',cw=int(w),ch=int(h),ax=int(l),ay=int(t),fn=len(L),cols=cols); print(n,o.shape,flush=True)
def pz(fn,W=260,H=200,flip=False):
    p=T(W,H,W//2,H//2); fn(p); a=np.array(p.img()); a=a[:,::-1] if flip else a; ys,xs=np.nonzero(a[...,3])
    if not len(ys): return np.zeros((1,1,4),np.uint8),0,0
    return a[ys.min():ys.max()+1,xs.min():xs.max()+1],int((W-1-W//2 if flip else W//2)-xs.min()),int(H//2-ys.min())
ONLY=sys.argv[1].split(',') if len(sys.argv)>1 else None
def do(n): return not ONLY or n in ONLY
WI=('#ffffff','#c8f0ff','#6cc0ff','#2a78cc'); WO='#103462'
def rizo(p,x,y,r,a0,vu,w):
    """remolino: espiral que da 'vu' vueltas"""
    P=[]; n=int(10+vu*14)
    for i in range(n+1):
        u=i/n; t=a0+u*vu*2*math.pi; rr=r*(1-u*.78); P.append((x+math.cos(t)*rr,y+math.sin(t)*rr*.8))
    return p.taper(P,tuple(w*(1-.6*i/n) for i in range(n+1)))
def rafaga(k):
    """ráfaga de viento que mira a la derecha (se voltea): 0-19 nace chica y crece, 20-29 se deshace en remolinos"""
    def g(p):
        sc=.42+.62*min(1,k/19); rr=random.Random(7)
        with p.tf((0,0),0,(0,0),sc):
            if k<20:
                ph=k*.55; A=np.zeros_like(p.a); L=np.zeros_like(p.a)
                for b,(dy,ln,w) in enumerate(((-26,118,7),(-9,150,9),(9,140,8),(26,104,6))):
                    P=[];n=14
                    for i in range(n+1):
                        u=i/n; x=-ln+u*ln; y=dy*(1-.55*u)+math.sin(u*5+ph+b)*4.5*(1-u)
                        P.append((x,y))
                    A|=p.taper(P,tuple(w*(.35+.65*math.sin(math.pi*min(1,i/n*1.15))) for i in range(n+1)))
                A|=rizo(p,-6,-8,30,ph,1.5,9)
                A|=rizo(p,-40,16,16,ph+2,1.2,5)
                p.part(A,WI[2],WO); p.put(A&~sh(A,0,2),WI[1]); p.put(A&~sh(A,0,4)&~sh(A,2,0),WI[0]); p.put(A&~sh(A,0,-2),WI[3])
            else:
                u=(k-20)/9
                for i in range(7):
                    a=i/7*2*math.pi+.4; d=30+70*u; x=math.cos(a)*d*1.2-10; y=math.sin(a)*d*.6
                    r=max(3,15*(1-u)+3); A=rizo(p,x,y,r,a+u*6,1.3,max(2,6*(1-u)+2)); p.part(A,WI[1] if i%2 else WI[2],WO); p.put(A&~sh(A,0,2),WI[0])
    return g
if do('raf'): tira([pz(rafaga(k),420,260,flip=True) for k in range(30)],'tt_raf',6)
# aguja de tejer con su hilo: punta en el origen; 0 = horizontal, sube de 10 en 10 hacia abajo
AG=('#ffffff','#dfe4f2','#a8b0c8','#5a6080'); RJ=('#ffd0dc','#ff5a7a','#c81e44','#5a0a1c')
def aguja(p):
    m=p.taper([(-76,0),(-20,0),(0,0)],(5.4,4.4,.6)); p.part(m,AG[2],'#2a1a30'); p.put(m&~sh(m,0,1),AG[0]); p.put(m&~sh(m,0,-1),AG[3])
    q=p.disc(-80,0,5.6); p.part(q,'#ff8ac4','#2a1a30'); p.put(q&~sh(q,1,1),'#ffd0ec')
    h=p.taper([(-84,1),(-100,7),(-118,4),(-136,9)],(2.4,2.4,2.4,1.4)); p.part(h,RJ[1],'#3a0a1c')
def rot(fn,a):
    def g(p):
        with p.tf((0,0),a): fn(p)
    return g
if do('agu'): tira([pz(rot(aguja,a),360,300,flip=True) for a in range(-30,61,10)],'tt_agu')
# ovillo rojo que rueda (4 cuadros) y nudo en forma de moño
def ovi(k):
    def g(p):
        q=p.disc(0,0,11); p.part(q,RJ[1],RJ[3]);
        for i in range(4):
            t=math.radians(k*22.5+i*45); p.put(p.line([(math.cos(t)*10,math.sin(t)*10),(-math.cos(t)*10,-math.sin(t)*10)])&q,RJ[2])
        p.put(q&~sh(q,2,2),RJ[0])
    return g
if do('ovi'): tira([pz(ovi(k)) for k in range(4)],'tt_ovi')
def nudo(p):
    for s_ in (1,-1): m=p.poly([(0,0,c),(9*s_,-6,c),(10*s_,4,c)]); p.part(m,RJ[1],RJ[3]); p.put(m&~sh(m,0,1),RJ[0])
    q=p.disc(0,0,3); p.part(q,RJ[2],RJ[3])
    for s_ in (1,-1): m=p.taper([(0,1),(4*s_,8),(3*s_,13)],(2.6,2.4,1.4)); p.part(m,RJ[1],RJ[3])
if do('nud'): tira([pz(nudo)],'tt_nud')
# tajo de plata de Bridget: el de Rider en lila y plata, nace chico y crece
tajo_r.PLA=[(44,20,104),(104,72,196),(168,146,238),(222,214,255),(255,255,255)]
def taj(e0,e1,n,pal):
    L=[]
    for j in range(30):
        sc=e0+(e1-e0)*min(1,j/19); a,ax,ay=tajo_r.cuadro(j,round(sc*50)/50,0,pal); a=a[:,::-1]; x,y=int(a.shape[1]-ax),int(ay); ys,xs=np.nonzero(a[...,3])
        if not len(ys): L.append((np.zeros((1,1,4),np.uint8),0,0)); continue
        L.append((a[ys.min():ys.max()+1,xs.min():xs.max()+1],int(x-xs.min()),int(y-ys.min())))
    tira(L,n,6)
if do('tajp'): taj(.30,.74,'tt_tajp','PLA')
if do('tajq'): taj(.16,.36,'tt_tajq','PLA')
json.dump(M,open(OUT+'../piezas.json','w'))
