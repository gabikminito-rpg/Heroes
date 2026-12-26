# exporta hojas del titan: cuerpo por movimiento, emblema, cara. Uso: expo.py id,id... [salida]
import sys,json,os,time
from multiprocessing import Pool
from g_sr import *
import mov
OUT='/home/claude/titan/juego/a'; LZG=(680,470,260,310); os.makedirs(OUT,exist_ok=True)
def junta(I,cols=8,arr=True):
    """recorta al marco comun y arma la hoja; regresa (hoja, ax, fy, fw, fh)"""
    B=[i.getbbox() for i in I]; B=[b for b in B if b]; x0=min(b[0] for b in B); x1=max(b[2] for b in B); y0=min(b[1] for b in B); y1=max(b[3] for b in B); w,h=x1-x0,y1-y0
    o=Image.new('RGBA',(w*min(cols,len(I)),h*(-(-len(I)//cols))))
    for k,i in enumerate(I): o.paste(i.crop((x0,y0,x1,y1)),(k%cols*w,k//cols*h))
    return o,x0,y0,w,h
def guarda(im,f):
    im.save(f'{OUT}/{f}.webp',lossless=True,quality=80,method=4,exact=False); return os.path.getsize(f'{OUT}/{f}.webp')
def cuerpo(id,P): return corta(titan(id,lz=LZG,**P)).transpose(0)
PIV=LZG[0]-1-(LZG[2]+80)   # x del centro ya volteado
def anim(a):
    id,nm,st=a; U,S,X,Y=mov.sec(st); I=[cuerpo(id,P) for P in U]; o,x0,y0,w,h=junta(I); z=guarda(o,f'tt_{id}_{nm}'); return nm,[w,h,PIV-x0,LZG[3]+SU-y0],z
def embl(id,n=8):
    I=[]
    for k in range(n): e=titan(id,'emblema',lz=(620,520,230,360),w=k*TAU/n); e.a[e.oy+SU:]=False; I.append(e.img().transpose(0))
    o,x0,y0,w,h=junta(I,4); z=guarda(o,f'tt_em_{id}'); return 'em',[w,h,620-1-(230+80)-x0,360+SU-y0],z
def uno(id):
    from datos import D; t=time.time(); A=D[id]['an']; L=[('in','in'),('idle','idle'),('idle2','idle2'),('a1',A[0]),('a2',A[1]),('ult',A[2]),('furia','furia'),('ko','ko')]; M={}; Z=0
    for a in L: nm,m,z=anim((id,)+a); M[nm]=m; Z+=z
    nm,m,z=embl(id); M['em']=m; Z+=z
    return id,M,Z,time.time()-t
if __name__=='__main__':
    ids=sys.argv[1].split(',') if len(sys.argv)>1 and sys.argv[1]!='todas' else list(H); f=os.path.join(os.path.dirname(os.path.abspath(__file__)),'meta.json'); J=json.load(open(f)) if os.path.exists(f) else {}
    with Pool(3) as p:
        for id,M,Z,t in p.imap_unordered(uno,ids): J[id]=M; print(id,Z//1024,'KB',round(t,1),'s',flush=True); json.dump(J,open(f,'w'))
