"""saca_g.py id[,id] [ks] : las 54 de gorritos/ (frutas y monstruitos) sin gorro: dibujo original, ropa tenida y amiguito. Sale a gorritos/sal/"""
import os,sys
AM=os.path.dirname(os.path.abspath(__file__))+'/';sys.path[:0]=[AM+'../gorritos',AM]
from viste import *
from amigo import *
from concurrent.futures import ProcessPoolExecutor
COLA=('roxy','dojo')   # conservan su cola
def circa(f):
    r=((f.h<9)|(f.h>344))&(f.s>.68)&(f.v>.5)&(f.al>120)&(f.Y>20)&~f.piel;r=comp(r,20);r|=dil(r,2)&(f.v<=.5)&(f.v>.2)&((f.h<8)|(f.h>344))&(f.Y>30);return (f.ro|r)&~((f.h>=4)&(f.h<=40)&(f.Y<88)&(np.hypot(f.X,f.Y-40)>16)&(f.s>.35)&(f.v<.75)&~r)&((f.Y>86)|r|(np.abs(f.X)<24))
def libre(i,k,j):
    det=[];a=viste(i,k,j,det);f=det[0];o=f.o.copy();ro=f.ro&(f.Y>24)&~(f.cara&(f.Y<28));M=f.fx
    if i=='circa':ro=circa(f)
    L=f.l;lo,md,hi=rango(i,k);lo=max(min(lo,md-.09),.09);md=max(md,lo+.07);hi=max(hi,md+.14);RP=modelo(i)['cp']['ropa'];R=np.array([hx('#161a24')]+[hx(q) for q in RP],np.float32);xp=[.03,lo,lo+(md-lo)*.6,md+(hi-md)*.2,hi]
    for q in range(3):o[...,q][ro]=np.interp(L[ro],xp,R[:,q]).round().astype(np.uint8)
    if M.any() and AJ.get(i,{}).get('tfx',1):
        l=np.clip(L[M]*.55+f.v[M]*.45,0,1)
        for q in range(3):o[...,q][M]=np.interp(l,[.25,.5,.75,.97],R[1:,q]).round().astype(np.uint8)
    if i in COLA:
        b=f.atr[...,3]>0;z=np.zeros_like(o);z[b]=f.atr[b];al=o[...,3:]/255.;ab=(z[...,3:]>0)*1.;ao=al+ab*(1-al);o=np.dstack([((o[...,:3]*al+z[...,:3]*ab*(1-al))/np.maximum(ao,1e-6)).round().astype(np.uint8),(ao*255).round().astype(np.uint8)])
    es=(AJ.get(i,{}).get('esc') or {}).get(k,1);return np.pad(o,((EXT,0),(0,0),(0,0))),float(f.ex),float(f.ey+EXT),es
_b={}
def base(i):
    if i not in _b:a,x,y,_=libre(i,'I',0);_b[i]=(-4,techo(a,x-4)-y)
    return _b[i]
def cuadro(t):
    i,k,js=t;return js,[libre(i,k,j) for j in js]
def limpia(a):
    a[a[...,3]<10]=0;a[...,:3]=np.clip((a[...,:3].astype(np.int16)+3)//6*6,0,255);a[...,3]=np.where(a[...,3]>247,255,a[...,3]//8*8);a[a[...,3]==0]=0;m=a[...,3]>0
    if not m.any():return (a.shape,0,0,a[:1,:1].copy())
    ys=np.nonzero(m.any(1))[0];xs=np.nonzero(m.any(0))[0];return (a.shape,int(ys[0]),int(xs[0]),a[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1].copy())
def tiempos(i,k):
    a=A[i];n=meta(i,k)[3]
    if k.islower():fps=24;return fps,n/fps*.4
    fps=a.get('fps'+k,24);f={'I':0,'A':a.get('fireT',.6),'S':a.get('skFireT'),'U':a.get('uFireT')}[k];return fps,f if f is not None else n/fps*.4
def une(i,k,F_,M):
    f,w,h,n,c,ax,ay=meta(i,k);ys=np.nonzero(M.any(1))[0];xs=np.nonzero(M.any(0))[0];y0,y1,x0,x1=ys[0]-1,ys[-1]+2,xs[0]-1,xs[-1]+2;W_,H_=x1-x0,y1-y0
    cols=min(n,16000//W_) if k in 'IA' else min(n,16000//W_,math.ceil(math.sqrt(n*H_/W_*1.6)))
    if k=='I':assert cols==n,(i,W_*n)
    o=np.zeros((math.ceil(n/cols)*H_,cols*W_,4),np.uint8)
    for j,(_,y,x,a) in enumerate(F_):
        if a[...,3].any():Y=j//cols*H_+y-y0;X=j%cols*W_+x-x0;o[Y:Y+a.shape[0],X:X+a.shape[1]]=a
    p=f'{SAL}ga_{i}_{k.lower()}.webp';Image.fromarray(o).save(p,lossless=True,quality=60,method=2)
    d=dict(f=os.path.basename(p),w=int(W_),h=int(H_),n=n,c=int(cols),ax=round(float(ax+G-x0),2),ay=round(float(ay+G+EXT-y0),2));json.dump(d,open(f'{SAL}{i}_{k}.json','w'));return d
def marca(F_):
    M=np.zeros(F_[0][0][:2],bool)
    for _,y,x,a in F_:M[y:y+a.shape[0],x:x+a.shape[1]]|=a[...,3]>0
    return M
def una(i,ks=None):
    V={};b=base(i)
    for k in ks or kas(i):
        n=meta(i,k)[3];R=[None]*n;fps,fi=tiempos(i,k);F=[libre(i,k,j) for j in range(n)];R=[limpia(a) for a in monta(i,k,F,b,4,fps,fi)];del F
        if k in 'IA':V[k]=R
        else:une(i,k,R,marca(R))
        if len(V)==2:
            M=marca(V['I'])|marca(V['A']);[une(i,q,V[q],M) for q in 'IA'];V={}
    return i
if __name__=='__main__':
    os.makedirs(SAL,exist_ok=True);L=sys.argv[1].split(',') if sys.argv[1]!='*' else list(TODOS)
    with ProcessPoolExecutor(2,max_tasks_per_child=2) as ex:
        for i in ex.map(una,L):print(i,flush=True)
