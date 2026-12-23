# piezas sueltas de Lana, Freya y Astra + sus tomos. Se suman a piezas.json
import sys,json,math,random; sys.path[:0]=['/home/claude/titan','/home/claude/titan/chibi']
from nuevas import *; import tajo_r; from tomo import tomo
from PIL import Image
OUT='/home/claude/titan/juego/a/'; M=json.load(open(OUT+'../piezas.json')); c='c'
def sv(a,n): a=np.array(a); a[a[...,3]==0]=0; Image.fromarray(a).save(OUT+n+'.webp',lossless=True,quality=100,method=6)
def tira(L,n,cols=None):
    l=max(p[1] for p in L); t=max(p[2] for p in L); w=l+max(p[0].shape[1]-p[1] for p in L); h=t+max(p[0].shape[0]-p[2] for p in L); cols=cols or len(L); o=np.zeros((h*-(-len(L)//cols),w*cols,4),np.uint8)
    for i,(a,x,y) in enumerate(L): Y=i//cols*h+t-y; X=i%cols*w+l-x; o[Y:Y+a.shape[0],X:X+a.shape[1]]=a
    sv(o,n); M[n]=dict(src='a/'+n+'.webp',cw=int(w),ch=int(h),ax=int(l),ay=int(t),fn=len(L),cols=cols); print(n,o.shape,flush=True)
def rec(p,flip=True):
    a=np.array(p.img()); a=a[:,::-1] if flip else a; ys,xs=np.nonzero(a[...,3]); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; ax=p.W-1-p.ox-80 if flip else p.ox+80; return a[y0:y1,x0:x1],int(ax-x0),int(p.oy+SU-y0)
def pz(fn,W=200,H=200,flip=False):
    p=T(W,H,W//2,H//2); fn(p); a=np.array(p.img()); a=a[:,::-1] if flip else a; ys,xs=np.nonzero(a[...,3]); 
    if not len(ys): return np.zeros((1,1,4),np.uint8),0,0
    return a[ys.min():ys.max()+1,xs.min():xs.max()+1],int((W-1-W//2 if flip else W//2)-xs.min()),int(H//2-ys.min())
ONLY=sys.argv[1].split(',') if len(sys.argv)>1 else None
def do(n): return not ONLY or n in ONLY
# ---- LANA: las 3 ovejas en su lugar (pivote = suelo de la titan)
if do('ov'): tira([rec(lana('atras',w=0,**{'o%d'%k:int(k==i) for k in range(3)})) for i in range(3)],'tt_ov',3)
def corre(k):
    """oveja al galope, mira a la derecha (se voltea al exportar)"""
    def g(p):
        u=k/6*2*math.pi; by=-abs(math.sin(u))*5; W4=('#6a6488','#48425e','#322c46','#1c1828')
        with p.tf((0,0),-6*math.cos(u),(0,by),1.18):
            for x0,ph,dk in ((-9,.5,1),(9,.1,1),(-6,0,0),(12,.62,0)):
                a=math.sin(u+ph*6.28)*46
                with p.tf((x0,8),-a): m=p.taper([(x0,6),(x0+.6,12),(x0,18)],(5.4,4.4,4)); p.vol(m,W4 if not dk else ('#48425e','#322c46','#282038','#14101e'),1)
            lanita(p,[(-14,-2,6),(-13,4,6),(-5,-6,8.6),(4,-5,8),(7,4,7.6),(-4,6,7.6),(-2,0,9)])
            lanita(p,[(-20,-3,3.6)])
            h=p.poly([(9,-10),(17,-11),(23,-5),(22,3),(16,6),(10,3)]); p.vol(h,W4,1)
            m=p.taper([(11,-9),(6,-13),(3,-8),(7,-4)],(4.4,3.8,2.6,.8)); p.vol(m,HN,1)
            e=p.poly([(14,-5.6,c),(20.6,-3.6,c),(20,.4),(15.4,.2)]); p.put(e,'#8fd4ff'); p.put(p.disc(17.6,-2.4,1.2),'#ffffff')
            lanita(p,[(11,-12.4,4.4),(16,-13,3.8)])
    return g
if do('ovc'): tira([pz(corre(k),flip=True) for k in range(6)],'tt_ovc')
def letra(k):
    AZ=('#ffffff','#bfe4ff','#6fb0ee'); OZ='#17305e'
    def z(p,s_):
        P=[(-7,-8,c),(7,-8,c),(7,-4.4,c),(-1.2,4.2,c),(7,4.2,c),(7,8,c),(-7,8,c),(-7,4.4,c),(1.2,-4.2,c),(-7,-4.2,c)]
        with p.tf((0,0),0,(0,0),s_): m=p.poly(P,.45); p.part(m,AZ[1],OZ); p.put(m&~sh(m,0,1),AZ[0]); p.put(m&~sh(m,0,-1),AZ[2])
    def nota(p,doble):
        L=[(-6,6),(6,4)] if doble else [(-2,6)]
        A=np.zeros_like(p.a)
        for x,y in L:
            with p.tf((x,y),-20): A|=p.disc(x,y,4.4,3.3)
            A|=p.poly([(x+2.4,y-1,c),(x+4.4,y-1,c),(x+4.4,-10,c),(x+2.4,-9.6,c)],.4)
        A|=p.poly([(-3.6,-10,c),(10.4,-12,c),(10.4,-7.6,c),(-3.6,-5.6,c)],.4) if doble else p.poly([(.4,-10,c),(2.4,-10,c),(8,-4),(6,1.4,c),(5.4,-3),(2.4,-5,c)],.4)
        p.part(A,AZ[1],OZ); p.put(A&~sh(A,0,1),AZ[0]); p.put(A&~sh(A,-1,-1),AZ[2])
    return lambda p: z(p,1.15) if k==0 else z(p,.72) if k==1 else nota(p,k==3)
if do('zz'): tira([pz(letra(k)) for k in range(4)],'tt_zz')
# ---- golpes de estrella: Lana (cielo) y Astra (cosmico)
def est(k,pal,R=40,n=11,seed=3):
    p=T(R*4+16,R*4+16,R*2+8,R*2+8); rr=random.Random(seed); u=[.45,.85,1.05,1.12,1.15,1.17,1.18][k]
    if k<5:
        P=[]
        for i in range(n*2): a=i*math.pi/n+.3; r=R*u*((.92+.4*rr.random()) if i%2==0 else .46); P.append((math.cos(a)*r,math.sin(a)*r,c))
        m=p.poly(P,.45); p.part(m,pal[2],pal[3]); p.put(p.poly([(x*.78,y*.78,c) for x,y,_ in P],.45),pal[1]); p.put(p.poly([(x*.52,y*.52,c) for x,y,_ in P],.45),pal[0])
        if k>=3: h=p.disc(0,0,R*(.3 if k==3 else .55)); p.a[h]=False
    if k>=2: r=R*(.7+.22*k); m=p.disc(0,0,r)&~p.disc(0,0,max(1,r-(8-k))); p.part(m,pal[1],pal[3]) if k<6 else p.put(m,pal[1])
    return np.array(p.img()),p.ox,p.oy
if do('esa'): tira([est(k,('#ffffff','#cfeaff','#7fb8f0','#23407a')) for k in range(7)],'tt_esa')
if do('esc'): tira([est(k,('#ffffff','#8ff7e0','#7a5ad8','#1a1448'),46,8,5) for k in range(7)],'tt_esc')
# ---- FREYA
def llama(k):
    def g(p):
        P=[(0,8,c),(-5.4,5),(-6,0),(-3,-4),(-3.4+(k%3-1)*.8,-9,c),(.6,-6),(1.6+(k%2)*1.6,-11-(k%2),c),(4,-5),(6,0),(5.4,5)]
        m=p.poly(P,.45)
        if k==0: p.part(m,'#4a3a40','#17110a'); p.put(m&~sh(m,1,1),'#6a5860'); return
        p.part(m,'#ea5c1c','#3a0f06'); p.put(p.poly([(x*.68,y*.68+2.2,*t) for x,y,*t in P],.45),'#ffa838'); p.put(p.poly([(x*.38,y*.38+3.6,*t) for x,y,*t in P],.45),'#fff2b4')
    return g
if do('lla'): tira([pz(llama(k)) for k in range(5)],'tt_lla')
RK=('#a08a84','#6e5a58','#4a3a40','#22161c'); LV=('#fff2b4','#ffc046','#f0641c','#7a1c0c')
def roca(k):
    """picos de roca con lava que salen del suelo: 0-1 grieta, 2-5 suben, 6-8 se deshacen. y=0 es el suelo"""
    def g(p):
        up=[0,.12,.62,1.08,1.0,1.0,.8,.45,.12][k]; gl=[1,1,1,1,1,.8,.6,.3,.1][k]
        w=[14,26,34,38,38,38,36,30,20][k]; m=p.poly([(-w,0,c),(-w*.4,-3),(0,-2),(w*.5,-3.4),(w,0,c),(w*.4,4),(-w*.5,3.6)],.45); p.part(m,LV[2] if gl>.5 else RK[2],LV[3]); p.put(ero(m,1),LV[1] if gl>.5 else RK[1]); 
        if gl>.7: p.put(ero(m,2),LV[0])
        if up<=.05: return
        S_=[(-22,30,-16,8),(22,34,15,9),(-9,52,-5,10),(11,46,7,9.5),(1,62,1,11)]
        for x,h,an,ww in S_:
            hh=h*up
            if hh<4: continue
            tx=x+math.sin(math.radians(an))*hh; P=[(x-ww,2,c),(x-ww*.72+(tx-x)*.45,-hh*.5,c),(tx,-hh,c),(x+ww*.62+(tx-x)*.5,-hh*.56,c),(x+ww,2,c)]; m=p.poly(P,.45); p.vol(m,RK,2); p.put(m&(p.xx<x-ww*.1+(tx-x)*.5)&(p.yy<-3),RK[0]); p.put(m&(p.xx>x+ww*.35+(tx-x)*.5),RK[2])
            if gl>.25: p.put(p.line([(x,1),(x-ww*.2+(tx-x)*.3,-hh*.3),(x+ww*.2+(tx-x)*.5,-hh*.52),(tx,-hh*.8)]),LV[1],m); p.put(m&(p.yy>-5),LV[2]); p.put(m&(p.yy>-2.4),LV[1])
        rr=random.Random(k*7+1)
        if k>=2:
            for i in range(9): a=rr.random()*math.pi; r=(16+10*k)*(.6+.6*rr.random()); x,y=math.cos(a)*r*1.1,-math.sin(a)*r*1.2-6+(k*k)*.5; q=p.poly([(x-3,y,c),(x,y-3,c),(x+3,y,c),(x,y+3,c)],.4) if i%2 else p.disc(x,y,1.6); p.part(q,RK[1] if i%2 else LV[1],OL)
    return g
if do('roc'): tira([pz(roca(k),220,240) for k in range(9)],'tt_roc')
tajo_r.LAV=[(122,28,12),(214,74,22),(255,138,40),(255,206,86),(255,250,214)]
def taj(e0,e1,n,pal):
    L=[]
    for j in range(30):
        sc=e0+(e1-e0)*min(1,j/19); a,ax,ay=tajo_r.cuadro(j,round(sc*50)/50,0,pal); a=a[:,::-1]; x,y=int(a.shape[1]-ax),int(ay); ys,xs=np.nonzero(a[...,3])
        if not len(ys): L.append((np.zeros((1,1,4),np.uint8),0,0)); continue
        L.append((a[ys.min():ys.max()+1,xs.min():xs.max()+1],int(x-xs.min()),int(y-ys.min())))
    tira(L,n,6)
if do('tajf'): taj(.36,.86,'tt_tajf','LAV')
# ---- ASTRA
if do('rue'): tira([rec(astra('atras',w=0,by=0,lit=l)) for l in (0,1)],'tt_rue')
if do('efg'): tira([pz(lambda p,k=k:(estrella(p,0,0,15,('#ffffff','#fff2b4','#f2bd45','#5a3a8a'),.36,k*22.5,'#1a1448'),estrella(p,0,0,7,('#ffffff','#ffffff','#8ff7e0','#fff'),.4,k*22.5+45,'#fff2b4'))) for k in range(4)],'tt_efg')
if do('es2'): tira([pz(lambda p,k=k:estrella(p,0,0,9,('#ffffff','#d8fff4','#8ff7e0','#5a3a8a'),.36,k*22.5,'#1a1448')) for k in range(4)],'tt_es2')
def marca(k):
    def g(p):
        r=16+1.6*math.sin(k/6*2*math.pi); LU=('#ffffff','#c9a8f2','#7a5ad8','#1a1448')
        a=p.disc(0,0,r)&~p.disc(0,0,r-3.4)
        for q in range(4): t=math.radians(q*90+k*15); a&=~p.disc(math.cos(t)*r,math.sin(t)*r,3.4)
        p.part(a,LU[1],LU[3]); p.put(a&~sh(a,1,1),LU[0]); p.put(a&~sh(a,-1,-1),LU[2])
        estrella(p,0,0,9.6+1.4*math.sin(k/6*2*math.pi),('#ffffff','#fff2b4','#f2bd45','#8a5a1c'),.36,0,LU[3])
    return g
if do('mrk'): tira([pz(marca(k)) for k in range(6)],'tt_mrk')
def meteoro(k):
    """baja hacia la izquierda: la cola va arriba a la derecha"""
    def g(p):
        V=('#ffffff','#8ff7e0','#7a5ad8','#1a1448'); f=k/6*2*math.pi
        with p.tf((0,0),45):
            for j,(ln,w,col) in enumerate(((86,38,V[2]),(68,28,'#46c8d8'),(50,19,V[1]),(30,11,V[0]))):
                o=4-j; P=[(-w*.5,4),(-w*.42,-ln*.3),(-w*.24+math.sin(f)*2,-ln*.62),(-w*.32+math.sin(f+1)*3,-ln*.86,c),(-w*.05,-ln*.6),(math.sin(f+2)*3,-ln-4*math.cos(f),c),(w*.12,-ln*.56),(w*.34+math.sin(f+3)*3,-ln*.8,c),(w*.3,-ln*.42),(w*.5,4),(0,w*.52)]
                m=p.poly(P,.45); p.part(m,col,V[3]) if j==0 else p.put(m,col)
        r=p.poly([(-13,-3),(-8,-12),(3,-13),(12,-7),(13,4),(6,12),(-5,13),(-12,7)],.45); p.vol(r,('#b6a0e0','#6a54a8','#42347a','#1a1448'),2)
        for x,y,q in ((-4,-4,3.4),(5,3,2.8),(-5,6,2.2)): m=p.disc(x,y,q); p.put(m,'#2c2260'); p.put(m&~sh(m,-1,-1),'#8ff7e0')
    return g
if do('met'): A=[pz(meteoro(k),240,240) for k in range(6)]; tira(A+[(a[:,::-1],a.shape[1]-1-x,y) for a,x,y in A],'tt_met',6)
if do('tomo'):
    for k in ('lana','garra','astra'): sv(tomo(k),'tomo_'+k)
json.dump(M,open(OUT+'../piezas.json','w'))
