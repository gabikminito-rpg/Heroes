"""arma las hojas vestidas con el mismo acomodo que las originales. python3 sale5.py heroina"""
import sys
from v5 import *
from multiprocessing import Pool
NM=dict(aramis='rosa',dakota='galaxia',hoplita='fenix',hiedra='otono',patina='cisne');FIN=dict(aramis='',dakota='au',hoplita='',hiedra='asu',patina='su')
CC={'i':None,'a':'cA','s':'cS','u':'cU'}
def une(a,b,t):
    A,B=a[...,3:]/255.,b[...,3:]/255.;al=A*(1-t)+B*t;c=(a[...,:3]*A*(1-t)+b[...,:3]*B*t)/np.maximum(al,1e-4);return np.dstack([c,al*255]).round().astype(np.uint8)
def lleva(a,h,k):
    """el cuadro 0 del reposo, puesto en la hoja k"""
    (ox,oy),(px,py)=off(h,'i'),off(h,k);dx,dy=round(px-ox),round(py-oy);H,W_=fr5(h,k).shape[1:3];o=np.zeros((H,W_,4),np.uint8);h0,w0=a.shape[:2];x0,y0=max(0,dx),max(0,dy);x1,y1=min(W_,w0+dx),min(H,h0+dy);o[y0:y1,x0:x1]=a[y0-dy:y1-dy,x0-dx:x1-dx];return o
def uno(t):
    h,k=t;m=fr5(h,k);n=len(m);c=n if k=='i' else J[h][CC[k]];H,W_=m.shape[1:3];f_=k in FIN[h];cache={};L=[]
    for i in range(n):
        if f_ and i>=n-4:L.append(une(L[n-5],lleva(F5[h]('i',0).astype(np.uint8),h,k),(.2,.45,.7,.9)[i-(n-4)]));continue
        q=m[i].tobytes() if h in('aramis','dakota') else None
        if q in cache and q:L.append(cache[q]);continue
        a=F5[h](k,i).astype(np.uint8);L.append(a);cache[q]=a
    r=-(-n//c);o=np.zeros((H*r,W_*c,4),np.uint8)
    for i,a in enumerate(L):o[i//c*H:i//c*H+H,i%c*W_:i%c*W_+W_]=a
    p=f'/tmp/s5/out/lr_{h}_{NM[h]}_{k}.webp';Image.fromarray(o).save(p,quality=84,alpha_quality=92,method=5);np.savez_compressed(f'/tmp/s5/out/{h}_{k}.npz',np.stack(L));return p,o.shape,os.path.getsize(p)//1024
if __name__=='__main__':
    os.makedirs('/tmp/s5/out',exist_ok=True);T=[(h,k) for h in(sys.argv[1:] or NM) for k in 'uasi']
    with Pool(2) as P:
        for r in P.imap_unordered(uno,T):print(*r,flush=True)
