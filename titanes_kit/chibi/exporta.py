import sys,json,os; sys.path[:0]=['/home/claude/titan','/home/claude/titan/chibi']
import numpy as np
from multiprocessing import Pool
from PIL import Image
OUT='/home/claude/titan/juego/a/'
# parte que se hornea en cada animacion (lo demas lo pinta el juego: katanas, tambores y alas del frente)
def parte(h,k):
    if h in NV2: return 'todo'
    return 'todo' if h in('mary','garra') or k=='ent' or k=='ko' and h!='lana' else 'cuerpo'
NV=('lana','garra','astra'); NV2=('brisa','ovillo','brigid')
def tabla(h):
    if h in NV2: from an_nuevas2 import ANN2; return ANN2[h]
    if h in NV: from an_nuevas import ANN; return ANN[h]
    from animc import anims; return anims(h)
def f(a):
    h,k,i=a
    from rigc import chibi,SU,ESC; import math
    q=tabla(h)[k][0](i)
    if h in NV2: from nuevas2 import NU; p=NU[h](parte(h,k),**q)
    elif h in NV: from nuevas import NU; p=NU[h](parte(h,k),**q)
    else: p=chibi(h,parte(h,k),**q)
    if h=='mary' and k=='cub': pass
    p.a[p.oy+SU:]=False
    return k,i,np.array(p.img())[:,::-1],p.W-1-p.ox-80,p.oy+SU,(q.get('tx',0),q.get('ty',0),q.get('by',0),q.get('baja',0))
def hoja(L,ax,fy,name,cols=8):
    m=np.zeros(L[0].shape[:2],bool)
    for a in L: m|=a[...,3]>0
    ys,xs=np.nonzero(m); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; w,h=x1-x0,y1-y0; n=len(L); o=np.zeros((h*-(-n//cols),w*cols,4),np.uint8)
    for i,a in enumerate(L): o[i//cols*h:i//cols*h+h,i%cols*w:i%cols*w+w]=a[y0:y1,x0:x1]
    o[o[...,3]==0]=0; Image.fromarray(o).save(OUT+name+'.webp',lossless=True,quality=100,method=6)
    return dict(fw=int(w),fh=int(h),cols=cols,n=n,ax=int(ax-x0),fy=int(fy-y0)),os.path.getsize(OUT+name+'.webp')//1024,o.shape
if __name__=='__main__':
    R=json.load(open(OUT+'../meta.json')) if os.path.exists(OUT+'../meta.json') else {}
    for h in sys.argv[1].split(','):
        A=tabla(h); K=sys.argv[2].split(',') if len(sys.argv)>2 else list(A); J=[(h,k,i) for k in K for i in range(A[k][1])]; D={k:[None]*A[k][1] for k in K}; OF={k:[None]*A[k][1] for k in K}
        with Pool(4) as P:
            for k,i,a,ax,fy,of in P.imap_unordered(f,J,6): D[k][i]=a; OF[k][i]=of
        R.setdefault(h,{'M':{},'O':{}})
        for k in K:
            nm={'ent':'in'}.get(k,k); me,kb,sh=hoja(D[k],ax,fy,f'tt_{h}_{nm}'); R[h]['M'][nm]=me; R[h]['O'][nm]=[[round(-v[0]*.9*1.18),round((v[1]*.92+v[2]*.6+v[3]*.72)*1.18)] for v in OF[k]]; print(h,nm,me['n'],(me['fw'],me['fh']),sh[:2],kb,'KB',flush=True)
        json.dump(R,open(OUT+'../meta.json','w'))
