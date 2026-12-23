"""exporta las hojas vestidas con el mismo acomodo que las originales"""
import sys
import numpy as np
from PIL import Image
sys.argv=sys.argv[:1]+sys.argv[1:]
import importlib
V=importlib.import_module('viste4');B=importlib.import_module('base4')
from multiprocessing import Pool
NM=dict(atena='buho',lubu='jade',kagura='farol',lienza='neon')
def uno(t):
    id,k=t;f,w,h,c,n=B.H[id][k];r=-(-n//c);o=Image.new('RGBA',(w*c,h*r))
    for i in range(n):a=getattr(V,id)(k,24 if (id,k,i)==('lienza','s',25) else i);a=a if isinstance(a,Image.Image) else Image.fromarray(np.asarray(a).astype(np.uint8),'RGBA');o.paste(a,(i%c*w,i//c*h))
    p=f'/tmp/sk/out/{id}_{NM[id]}_{k}.webp';o.save(p,quality=90,method=6,alpha_quality=100,exact=False);o.save(p.replace('.webp','.png'));return p,o.size
if __name__=='__main__':
    import os;os.makedirs('/tmp/sk/out',exist_ok=True);q=sys.argv[1:] or list(NM);L=[(i,k) for i in q for k in B.H[i]]
    with Pool(2) as P:
        for r in P.imap_unordered(uno,L):print(*r,flush=True)
