"""saca.py id[,id] [ks] : viste y guarda las hojas en sal/ con sus medidas"""
from viste import *
from concurrent.futures import ProcessPoolExecutor
os.makedirs(SAL,exist_ok=True)
def trozo(t):
    i,k,js=t;o=[]
    for j in js:
        a=viste(i,k,j);a[a[...,3]<10]=0;m=a[...,3]>0;ys=np.nonzero(m.any(1))[0];xs=np.nonzero(m.any(0))[0]
        a[...,:3]=np.clip((a[...,:3].astype(np.int16)+3)//6*6,0,255);a[...,3]=np.where(a[...,3]>247,255,a[...,3]//8*8);a[a[...,3]==0]=0
        o.append((a.shape,0,0,a[:1,:1].copy()) if not len(ys) else (a.shape,int(ys[0]),int(xs[0]),a[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1].copy()))
    return js,o
def une(i,k,F_,M):
    f,w,h,n,c,ax,ay=meta(i,k);ys=np.nonzero(M.any(1))[0];xs=np.nonzero(M.any(0))[0];y0,y1,x0,x1=ys[0]-1,ys[-1]+2,xs[0]-1,xs[-1]+2;W_,H_=x1-x0,y1-y0
    cols=min(n,16000//W_) if k in 'IA' else min(n,16000//W_,math.ceil(math.sqrt(n*H_/W_*1.6)))
    if k=='I':assert cols==n,(i,W_*n)
    o=np.zeros((math.ceil(n/cols)*H_,cols*W_,4),np.uint8)
    for j,(_,y,x,a) in enumerate(F_):
        if a[...,3].any():Y=j//cols*H_+y-y0;X=j%cols*W_+x-x0;o[Y:Y+a.shape[0],X:X+a.shape[1]]=a
    p=f'{SAL}go_{i}_{k.lower()}.webp';Image.fromarray(o).save(p,lossless=True,quality=80,method=4)
    d=dict(f=os.path.basename(p),w=int(W_),h=int(H_),n=n,c=int(cols),ax=round(float(ax+G-x0),2),ay=round(float(ay+G-y0),2),kb=os.path.getsize(p)//1024);json.dump(d,open(f'{SAL}{i}_{k}.json','w'));return d
def marca(F_):
    M=np.zeros(F_[0][0][:2],bool)
    for _,y,x,a in F_:M[y:y+a.shape[0],x:x+a.shape[1]]|=a[...,3]>0
    return M
if __name__=='__main__':
    for i in sys.argv[1].split(','):
        ks=sys.argv[2] if len(sys.argv)>2 else kas(i);V={}
        with ProcessPoolExecutor(2) as ex:
            for k in ks:
                n=meta(i,k)[3];R={}
                for js,o in ex.map(trozo,[(i,k,list(range(a,n,4))) for a in range(4)]):R.update(zip(js,o))
                R=[R[j] for j in range(n)]
                if k in 'IA':V[k]=R
                else:print(i,k,une(i,k,R,marca(R)),flush=True)
                if len(V)==2:
                    M=marca(V['I'])|marca(V['A'])
                    try:[print(i,q,une(i,q,V[q],M),flush=True) for q in 'IA']
                    except AssertionError:   # reposo muy ancho: se recorta a lo que usa el reposo a los lados
                        raise
                    V={}
