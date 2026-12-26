"""viste y guarda las hojas ya limpias en sal_limpio/. python3 saca.py id[,id] [ks]   (ks: letras de IASUB)"""
import sys,os,pickle,json,math
from motor2 import *
from motor3 import viste   # gorrito, colita y ropa tenida
from hojas_c import *
os.makedirs(SAL,exist_ok=True)
def trozo(t):
    i,k,js=t;o=[]
    for j in js:
        a=viste(i,k,j);a=a.copy();a[a[...,3]<10]=0;m=a[...,3]>0;ys=np.nonzero(m.any(1))[0];xs=np.nonzero(m.any(0))[0]
        o.append((a.shape,0,0,a[:1,:1].copy()) if not len(ys) else (a.shape,int(ys[0]),int(xs[0]),a[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1].copy()))   # recortado: ocupa menos memoria
    return js,o
def marca(M,F_):
    for _,y,x,a in F_:M[y:y+a.shape[0],x:x+a.shape[1]]|=a[...,3]>0
def une(i,k,F_,M=None):
    f,w,h,n,c,ax,ay=meta(i,k)
    if M is None:M=np.zeros(F_[0][0][:2],bool)
    marca(M,F_)
    ys=np.nonzero(M.any(1))[0];xs=np.nonzero(M.any(0))[0];y0,y1,x0,x1=ys[0],ys[-1]+1,xs[0],xs[-1]+1
    x0-=1;y0-=1;x1+=1;y1+=1;W_,H_=x1-x0,y1-y0
    cols=(min(n,16000//W_)) if k in 'IA' else min(n,max(6 if k=='B' else 1,min(16000//W_,math.ceil(math.sqrt(n*H_/W_*1.6)))))
    if k=='B':cols=6
    o=np.zeros((math.ceil(n/cols)*H_,cols*W_,4),np.uint8)
    for j,(_,y,x,a) in enumerate(F_):
        if a[...,3].any():Y=j//cols*H_+y-y0;X=j%cols*W_+x-x0;o[Y:Y+a.shape[0],X:X+a.shape[1]]=a
    p=f'{SAL}an_{i}_{k.lower()}.webp';Image.fromarray(o).save(p,lossless=True,quality=100,method=6,exact=False)   # sin perdida: con perdida embarraba las orillas y pesaba mas
    d=dict(f=os.path.basename(p),w=int(W_),h=int(H_),n=n,c=int(cols),ax=round(float(ax+G-x0),2),ay=round(float(ay+G-y0),2),kb=os.path.getsize(p)//1024,W=o.shape[1],H=o.shape[0]);json.dump(d,open(f'{SAL}{i}_{k}.json','w'));return d
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    ids=sys.argv[1].split(',');ks=sys.argv[2] if len(sys.argv)>2 else None
    with ProcessPoolExecutor(int(os.environ.get('NP','4'))) as ex:
        for i in ids:
            V={}
            for k in KS(i):
                if ks and k not in ks:continue
                n=meta(i,k)[3];Z=[(i,k,list(range(a,n,8))) for a in range(8)];R={}
                for js,o in ex.map(trozo,Z):R.update(zip(js,o))
                R=[R[j] for j in range(n)]
                if k in 'IA':V[k]=R
                else:print(i,k,une(i,k,R),flush=True)
                if len(V)==2:   # reposo y ataque comparten celda y apoyo en el juego
                    assert V['I'][0][0]==V['A'][0][0] and meta(i,'I')[5:]==meta(i,'A')[5:];M=np.zeros(R[0][0][:2],bool)
                    for q in V.values():marca(M,q)
                    for q in 'IA':print(i,q,une(i,q,V[q],M.copy()),flush=True)
                    V={}
