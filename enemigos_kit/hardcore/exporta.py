"""exporta b_viva_* a ../../a/ y medidas a jefe.json"""
import sys,os,json
sys.path.insert(0,'../cap41_60')
from exporta60 import caja,hoja,SAL
import jtorre as J,motorj as M
def uno(m):F=[M.cuadro('jt',m,f) for f in range(M.NF[m])];c=caja(F,M.W,M.H);S,w,h=hoja(F,c);p=f'{SAL}b_viva_{m}.webp';S.save(p,lossless=True,method=6);return m,dict(fw=w,fh=h,cols=6,n=len(F),ax=M.CX-c[0],fy=M.GY+1-c[1],k=1.3333),os.path.getsize(p)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(2) as ex:R=list(ex.map(uno,['in','idle','a1','a2','ult']))
    json.dump({m:d for m,d,_ in R},open('jefe.json','w'),separators=(',',':'));print(sum(r[2] for r in R)//1024,'KB',R)
