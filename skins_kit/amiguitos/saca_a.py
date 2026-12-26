"""saca_a.py id[,id] : las 27 de animalitos/ sin capucha: dibujo original, ropa tenida, colita y amiguito. Sale a animalitos/cuadros/sal_limpio/"""
import os,sys
AM=os.path.dirname(os.path.abspath(__file__))+'/';sys.path[:0]=[AM+'../animalitos/cuadros',AM];os.chdir(AM+'../animalitos/cuadros')
from motor3 import *
import motor3 as MM3,math,json
from hojas_c import *
import amigo as AMI
from amigo import EXT,OJO,TOP
from concurrent.futures import ProcessPoolExecutor
ART=json.load(open(AQ+'datos/art.json'));CEL={i:4 for i in 'astra ovillo brigid brisa garra lana'.split()}
def libre(i,k,j):
    d=[];tr=MM3.viste(i,k,j,det=d)
    if not d or not hasattr(d[0],'m_'):return np.pad(tr,((EXT,0),(0,0),(0,0))),None,None,1
    f=d[0];T=TIN.get(i,{});C=T.get('C',f.R['C']);c=f.c;fxm=f.cla['fx'];o=f.o.copy();o[fxm]=f.FX[fxm];m=f.m_
    lo,md,hi=rango(i,k);L=lum(f.o);lo=max(min(lo,md-.09),.09);md=max(md,lo+.07);hi=max(hi,md+.14);xp=np.array([.03,lo,lo+(md-lo)*.6,md+(hi-md)*.2,hi],np.float32);R=np.array([K(C[4]),K(C[3]),K(C[2]),K(C[1]),K(C[0])],np.float32)
    if 'R' in T:R=np.array([K(q) for q in T['R']],np.float32)
    for q in range(3):o[...,q][m]=np.interp(L[m],xp,R[:,q]).round().astype(np.uint8)
    bo=m&dil((f.al<120)&~fxm,c)&(L<max(lo+.1,T.get('bor',.3)))
    for q in range(3):o[...,q][bo]=(R[0][q]*.75+o[...,q][bo]*.25).astype(np.uint8)
    a=np.zeros_like(o);t=f.e_.up(f.B_);b=t[...,3]>0;a[b]=t[b];al=o[...,3:].astype(np.float32)/255;ab=(a[...,3:]>0).astype(np.float32);ao=al+ab*(1-al)
    a=np.dstack([((o[...,:3]*al+a[...,:3]*ab*(1-al))/np.maximum(ao,1e-6)).round().astype(np.uint8),(ao*255).round().astype(np.uint8)])
    x=float(f.xx[0,0]+.5-f.X[0,0]*f.u+16*f.u);y=float(f.yy[0,0]+.5-f.Y[0,0]*f.uv+f.ych*f.uv);return np.pad(a,((EXT,0),(0,0),(0,0))),x,y+EXT,1
def pelo_limpio(j,q):   # Centella, Habilidad: en su clip el pelo se borra al frenar; se toma el del arranque
    s,xs,ys,_=libre('centella','S',2);a,x,y,_=q;dx,dy=int(round(x-xs)),int(round(y-ys));y1=int(ys)-52;m=np.zeros(s.shape[:2],bool);m[:y1,max(0,int(xs)-60):int(xs)+50]=1;m&=s[...,3]>150;Y_,X_=np.nonzero(m);ok=(Y_+dy>=0)&(X_+dx>=0)&(X_+dx<a.shape[1]);a[Y_[ok]+dy,X_[ok]+dx]=s[Y_[ok],X_[ok]];return q
def base(i):
    a,x,y,_=libre(i,'I',0);b=Image.fromarray((a[...,3]>40).astype(np.uint8)).getbbox();cx=b[0]+OJO[i]-4;t=b[1]+TOP[i] if i in TOP else AMI.techo(a,cx);return cx-x,t-y
def limpia(a):
    a[a[...,3]<10]=0;m=a[...,3]>0
    if not m.any():return (a.shape,0,0,a[:1,:1].copy())
    ys=np.nonzero(m.any(1))[0];xs=np.nonzero(m.any(0))[0];return (a.shape,int(ys[0]),int(xs[0]),a[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1].copy())
def marca(M,F_):
    for _,y,x,a in F_:M[y:y+a.shape[0],x:x+a.shape[1]]|=a[...,3]>0
def une(i,k,F_,M=None):
    f,w,h,n,c,ax,ay=meta(i,k)
    if M is None:M=np.zeros(F_[0][0][:2],bool)
    marca(M,F_);ys=np.nonzero(M.any(1))[0];xs=np.nonzero(M.any(0))[0];y0,y1,x0,x1=ys[0]-1,ys[-1]+2,xs[0]-1,xs[-1]+2;W_,H_=x1-x0,y1-y0
    cols=(min(n,16000//W_)) if k in 'IA' else 6 if k=='B' else min(n,16000//W_,math.ceil(math.sqrt(n*H_/W_*1.6)))
    o=np.zeros((math.ceil(n/cols)*H_,cols*W_,4),np.uint8)
    for j,(_,y,x,a) in enumerate(F_):
        if a[...,3].any():Y=j//cols*H_+y-y0;X=j%cols*W_+x-x0;o[Y:Y+a.shape[0],X:X+a.shape[1]]=a
    p=f'{SAL}aa_{i}_{k.lower()}.webp';Image.fromarray(o).save(p,lossless=True,quality=60,method=2)
    json.dump(dict(f=os.path.basename(p),w=int(W_),h=int(H_),n=n,c=int(cols),ax=round(float(ax+G-x0),2),ay=round(float(ay+G+EXT-y0),2)),open(f'{SAL}{i}_{k}.json','w'))
def tiempos(i,k):
    a=ART[i];n=meta(i,k)[3]
    if k=='B':fps=ult()[i].get('fps',24);return fps,n/fps*.4
    fps=a.get('fps'+k) or 20;f={'I':0,'A':a.get('fireT'),'S':a.get('skFireT'),'U':a.get('uFireT')}[k];return fps,f if f is not None else n/fps*.4
def cabeza(F):   # cuadros sin cabeza encontrada: se toma la mas cercana
    ok=[j for j,f in enumerate(F) if f[1] is not None];return [f if f[1] is not None else (f[0],*F[min(ok,key=lambda q:abs(q-j))][1:3],1) for j,f in enumerate(F)]
def una(i):
    import hojas_c,lib,gc
    b=base(i);V={}
    for k in KS(i):
        if i=='rider' and k=='B':continue   # su lamina B esta vacia en el juego
        n=meta(i,k)[3];F=cabeza([libre(i,k,j) if (i,k)!=('centella','S') or j<24 else pelo_limpio(j,libre(i,k,j)) for j in range(n)]);hojas_c._h.clear();gc.collect();fps,fi=tiempos(i,k);R=[limpia(a) for a in AMI.monta(i,k if k!='B' else 'U',F,b,CEL.get(i,5),fps,fi)];del F
        if k in 'IA':V[k]=R
        else:une(i,k,R)
        if len(V)==2:
            M=np.zeros(R[0][0][:2],bool);[marca(M,q) for q in V.values()];[une(i,q,V[q],M.copy()) for q in 'IA'];V={}
    return i
if __name__=='__main__':
    os.makedirs(SAL,exist_ok=True);L=sys.argv[1].split(',') if sys.argv[1]!='*' else list(OJO)
    with ProcessPoolExecutor(2,max_tasks_per_child=1) as ex:
        for i in ex.map(una,L):print(i,flush=True)
