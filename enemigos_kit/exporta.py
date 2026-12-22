import sys,json,importlib,os,numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
Z=4;SAL='../a/'
def uno(a):
    mod,n=a
    M=importlib.import_module(mod)
    import motor
    MM=motor;G=MM.E_[n];out={'imp':G['imp']};tot=0
    for m in 'iwa':
        F=[MM.cuadro(n,m,f) for f in range(36)];u=None
        for q in F:
            b=q.getbbox();u=b if u is None else (min(u[0],b[0]),min(u[1],b[1]),max(u[2],b[2]),max(u[3],b[3]))
        x0,y0,x1,y1=max(0,u[0]-1),max(0,u[1]-1),min(MM.W,u[2]+1),min(MM.H,u[3]+1);w,h=x1-x0,y1-y0;S=Image.new('RGBA',(w*6,h*6))
        for i,q in enumerate(F):S.paste(q.crop((x0,y0,x1,y1)),(i%6*w,i//6*h))
        S=S.resize((S.width*Z,S.height*Z),0);p=SAL+f'sl_{n}_{m}.webp';S.save(p,lossless=True,method=6);tot+=os.path.getsize(p)
        out[m]={'fw':w*Z,'fh':h*Z,'cols':6,'n':36,'ax':(MM.CX-x0)*Z,'fy':(MM.GY+1-y0)*Z,'k':.4167}
        if m=='i':b=F[0].getbbox();k=Z*.4167;box=[round((MM.CX-b[0])*k),round((b[2]-MM.CX)*k),round((MM.GY+1-b[1])*k)]
    return n,out,box,tot
if __name__=='__main__':
    T=[];import motor
    for m in ('c07','c08','c10','c11','c13','c14','c16','c17','c19','c20'):
        a=set(motor.E_);importlib.import_module(m);T+=[(m,n) for n in motor.E_ if n not in a]
    with ProcessPoolExecutor(2) as ex:R=list(ex.map(uno,T))
    json.dump({'M':{n:o for n,o,b,t in R},'B':{n:b for n,o,b,t in R}},open('meta.json','w'),separators=(',',':'));print(len(R),sum(r[3] for r in R)//1024,'KB');print({n:b for n,o,b,t in R})
