"""sigue la cabeza en cada cuadro: P[i][k] = [(dx,dy,costo)] respecto al cuadro 0 de reposo (px)"""
import sys;sys.path.insert(0,'/home/claude/w')
from hojas_c import *
import cv2,pickle
from concurrent.futures import ProcessPoolExecutor
D=pickle.load(open('piezas.pkl','rb'));M=100
def prep(a,g=70):
    a=a.astype(np.float32);al=a[...,3:]/255;al=np.where(al>.5,1,al*.4);c=a[...,:3]*al+np.array([96,150,110],np.float32)*(1-al);c=np.pad(c,((g,g),(g,g),(0,0)),constant_values=0);
    m=np.pad(al,((g,g),(g,g),(0,0)));c=c+np.array([96,150,110],np.float32)*(np.pad(np.ones_like(al),((g,g),(g,g),(0,0)))==0)
    return cv2.GaussianBlur(c,(0,0),2.2)
def plant(i):   # zona de plantilla: abertura + casquete de pelo de arriba
    R=D[i];u,v=R['u'];ox,oy=R['o'];cx,cy,rx,ry=R['op'];h,w=hoja(i,'I')[0].shape[:2];yy,xx=np.mgrid[0:h,0:w];X=(xx+.5-ox)/u;Y=(yy+.5-oy)/v
    m=(((X-cx)/(rx+1))**2+((Y-cy)/(ry+3))**2<=1)&(Y<R['ych']+.5)&(hoja(i,'I')[0][...,3]>120)
    ojos=(abs(X-cx)<rx*.75)&(Y>cy-ry*.12)&(Y<cy+ry*.42);return m,ojos
def uno(a):
    i,k=a;g=70;m,oj=plant(i);W=m.astype(np.float32);W[oj&m]=.25;ys,xs=np.where(m);y0,y1,x0,x1=ys.min()//2*2,(ys.max()+2)//2*2,xs.min()//2*2,(xs.max()+2)//2*2
    T=prep(hoja(i,'I')[0],0);T=np.pad(T,((0,20),(0,20),(0,0)),mode='edge')[y0:y1,x0:x1];W=np.pad(W,((0,20),(0,20)))[y0:y1,x0:x1];W3=np.repeat(W[...,None],3,2);md=lambda q:cv2.resize(q,(q.shape[1]//2,q.shape[0]//2),interpolation=cv2.INTER_AREA)
    T2,W2=md(T),np.repeat(md(W)[...,None],3,2);C=[];FR=[]
    for f in hoja(i,k):p=prep(f,g);p=p[:p.shape[0]//2*2,:p.shape[1]//2*2];FR.append(p);C.append((cv2.matchTemplate(md(p),T2,cv2.TM_SQDIFF,mask=W2)/W2.sum()*3)**.5)
    lam=.5;F=C[0];B=[];n=len(C);S=[(dy,dx) for dy in range(-16,17,2) for dx in range(-16,17,2)]+[(dy,dx) for dy in range(-2,3) for dx in range(-2,3) if dy%2 or dx%2]
    for j in range(1,n):
        E=np.full(F.shape,1e9,np.float32);Ai=np.zeros((*F.shape,2),np.int8)
        for dy,dx in S:
            G=np.roll(np.roll(F,dy,0),dx,1)+lam*np.hypot(dy,dx);q=G<E;E[q]=G[q];Ai[q]=(dy,dx)
        B.append(Ai);F=E+C[j]
    p=np.unravel_index(F.argmin(),F.shape);P=[p]
    for Ai in B[::-1]:dy,dx=Ai[P[-1]];P.append((P[-1][0]-dy,P[-1][1]-dx))
    O=[]
    for (y,x),p in zip(P[::-1],FR):
        y,x=2*y,2*x;a,b=max(0,y-2),max(0,x-2);z=cv2.matchTemplate(p[a:y+3+T.shape[0],b:x+3+T.shape[1]],T,cv2.TM_SQDIFF,mask=W3);v,_,(mx,my),_=cv2.minMaxLoc(z);O.append((int(b+mx-g-x0),int(a+my-g-y0),round(float(max(v,0)/W3.sum()*3)**.5,1)))
    return i,k,O
if __name__=='__main__':
    L=[(i,k) for i in (sys.argv[1:] or IDS) for k in KS(i)];cv2.setNumThreads(1)
    try:R=pickle.load(open('pista.pkl','rb'))
    except Exception:R={}
    with ProcessPoolExecutor(4) as ex:
        for i,k,p in ex.map(uno,L):R.setdefault(i,{})[k]=p;print(i,k,'max',max(q[2] for q in p),p[::max(1,len(p)//8)],flush=True)
    pickle.dump(R,open('pista.pkl','wb'))
