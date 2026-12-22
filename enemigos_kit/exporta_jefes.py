import sys,json,os
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
import entradas as E
SAL='../a/'
def uno(a):
    n,m=a;F=E.tira(n,m);B=[q.getbbox() for q in F if q.getbbox()];x0=max(0,min(b[0] for b in B)-1);y0=max(0,min(b[1] for b in B)-1);x1=min(E.W,max(b[2] for b in B)+1);y1=min(E.H,max(b[3] for b in B)+1);w,h=x1-x0,y1-y0
    S=Image.new('RGBA',(w*6,h*-(-len(F)//6)));[S.paste(q.crop((x0,y0,x1,y1)),(i%6*w,i//6*h)) for i,q in enumerate(F)];p=f'{SAL}{n}_{m}.webp';S.save(p,lossless=True,method=6)
    return n,m,dict(fw=w,fh=h,cols=6,n=len(F),ax=E.CX-x0,fy=E.GY+1-y0,k=1.3333),os.path.getsize(p),S.size
if __name__=='__main__':
    T=[(n,m) for n in E.E_ for m in('in','idle','a1','ult')]
    with ProcessPoolExecutor(2) as ex:R=list(ex.map(uno,T))
    M={}
    for n,m,d,t,z in R:M.setdefault(n,{})[m]=d
    json.dump(M,open('jefes.json','w'),separators=(',',':'));print(sum(r[3] for r in R)//1024,'KB',max(r[3] for r in R)//1024,max(r[4] for r in R),max(r[4][1] for r in R))
