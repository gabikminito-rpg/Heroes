"""todas.py carpeta_salida [saltar.json] : aligera a/*.webp a otra carpeta (se puede seguir si se corta). No toca a/"""
import os,sys,json;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from alfa import *
from concurrent.futures import ProcessPoolExecutor
R=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../a')+'/';S=sys.argv[1].rstrip('/')+'/'
def uno(p):
    s=S+p
    if os.path.exists(s) or os.path.exists(s+'.no'): return
    b=open(R+p,'rb').read();N=[n for n,_ in trozos(b)];c=b
    try:
        if b'VP8L' in N and b'ANMF' not in N and len(b)>6e4:
            import imagequant
            A=np.array(Image.open(io.BytesIO(b)).convert('RGBA'));A[A[...,3]==0]=0
            if len(np.unique(A.view(np.uint32)))>2000:
                q=np.array(imagequant.quantize_pil_image(Image.fromarray(A),dithering_level=0,max_colors=256).convert('RGBA'));m=A[...,3]>200
                if np.abs(q[m][:,:3].astype(int)-A[m][:,:3]).mean()<2.6:
                    o=io.BytesIO();Image.fromarray(q).save(o,'WEBP',lossless=True,quality=90,method=4)
                    if len(o.getvalue())<len(b)*.8:c=o.getvalue()
        else:c=aligera(b)
    except Exception as e: print('X',p,e,flush=True)
    if len(c)<len(b)*.97:open(s+'.t','wb').write(c);os.rename(s+'.t',s)
    else:open(s+'.no','w').close()
if __name__=='__main__':
    os.makedirs(S,exist_ok=True);Q=set(json.load(open(sys.argv[2]))) if len(sys.argv)>2 else set();L=sorted((p for p in os.listdir(R) if p.endswith('.webp') and p not in Q),key=lambda p:-os.path.getsize(R+p))
    with ProcessPoolExecutor(2,max_tasks_per_child=10) as e:list(e.map(uno,L))
    print('LISTO')
