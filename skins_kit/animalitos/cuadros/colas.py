import sys
from motor import *
import motor
from concurrent.futures import ProcessPoolExecutor
motor.COL={}
def u(t):
    d=[];viste(*t,det=d);return t,(getattr(d[0],'sh',{}) if d else {})
if __name__=='__main__':
    ids=sys.argv[1:] or IDS;L=[(i,k,j) for i in ids for k in KS(i) for j in range(len(hoja(i,k)))]
    try:C=pickle.load(open('colas.pkl','rb'))
    except Exception:C={}
    with ProcessPoolExecutor(4) as ex:R=dict(ex.map(u,L,chunksize=8))
    from collections import defaultdict
    S=defaultdict(dict)
    for (i,k,j),q in R.items():
        for n,v in q.items():S[i,k,n][j]=v
    for (i,k,n),q in S.items():
        N=len(hoja(i,k));xs=np.array([q.get(j,(np.nan,np.nan)) for j in range(N)],float)
        for c in(0,1):
            v=xs[:,c];ok=~np.isnan(v);v=np.interp(np.arange(N),np.where(ok)[0],v[ok]);p=np.pad(v,3,mode='edge');v=np.array([np.median(p[a:a+7]) for a in range(N)]);p=np.pad(v,2,mode='edge');xs[:,c]=np.convolve(p,np.ones(5)/5,'valid')
        for j in range(N):C[i,k,j,n]=(int(round(xs[j,0])),int(round(xs[j,1])))
        print(i,k,n,'max',np.abs(xs).max(0))
    pickle.dump(C,open('colas.pkl','wb'))
