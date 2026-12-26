"""sigue la cabeza: P[i][k]=[(dx,dy,costo)] contra el cuadro 0 de reposo"""
from g0 import *
from concurrent.futures import ProcessPoolExecutor
BG=np.array([96,150,110],np.float32);g=80
def prep(a,p=g):
    a=np.pad(a,((p,p),(p,p),(0,0))).astype(np.float32);al=a[...,3:]/255;al=np.where(al>.5,1,al*.4);return cv2.GaussianBlur(a[...,:3]*al+BG*(1-al),(0,0),2.2)
def uno(t):
    i,k=t;cv2.setNumThreads(1);ex,ey=ojos(i);a0=hoja(i,'I')[0];h,w=a0.shape[:2];yy,xx=np.mgrid[0:h,0:w]
    m=(((xx-ex)/42)**2+((yy-ey+6)/40)**2<=1)&(yy<ey+25)&(a0[...,3]>120);W=m.astype(np.float32);W[(abs(yy-ey-1)<13)&(abs(xx-ex)<28)&m]=.3
    y0,x0=max(0,int(ey-48)),max(0,int(ex-44));y1,x1=y0+76,x0+88;T=prep(a0,0);T=np.pad(T,((0,90),(0,90),(0,0)),mode='edge')[y0:y1,x0:x1];W=np.pad(W,((0,90),(0,90)))[y0:y1,x0:x1];W3=np.repeat(W[...,None],3,2);md=lambda q:cv2.resize(q,(q.shape[1]//2,q.shape[0]//2),interpolation=cv2.INTER_AREA)
    T2,W2=md(T),np.repeat(md(W)[...,None],3,2);C=[];FRR=[]
    for f in hoja(i,k):p=prep(f);p=p[:p.shape[0]//2*2,:p.shape[1]//2*2];FRR.append(p);C.append(np.sqrt(np.maximum(cv2.matchTemplate(md(p),T2,cv2.TM_SQDIFF,mask=W2),0)/W2.sum()*3))
    lam=.5;F=C[0];B=[];S=[(dy,dx) for dy in range(-16,17,2) for dx in range(-16,17,2)]+[(dy,dx) for dy in range(-2,3) for dx in range(-2,3) if dy%2 or dx%2]
    for j in range(1,len(C)):
        E=np.full(F.shape,1e9,np.float32);Ai=np.zeros((*F.shape,2),np.int8)
        for dy,dx in S:G=np.roll(np.roll(F,dy,0),dx,1)+lam*np.hypot(dy,dx);q=G<E;E[q]=G[q];Ai[q]=(dy,dx)
        B.append(Ai);F=E+C[j]
    p=np.unravel_index(F.argmin(),F.shape);P=[p]
    for Ai in B[::-1]:dy,dx=Ai[P[-1]];P.append((P[-1][0]-dy,P[-1][1]-dx))
    O=[]
    for (y,x),p in zip(P[::-1],FRR):
        y,x=2*int(y),2*int(x);a,b=max(0,y-2),max(0,x-2);z=cv2.matchTemplate(p[a:y+3+76,b:x+3+88],T,cv2.TM_SQDIFF,mask=W3);v,_,(mx,my),_=cv2.minMaxLoc(z);O.append((int(b+mx-g-x0),int(a+my-g-y0),round(float(max(v,0)/W3.sum()*3)**.5,1)))
    return i,k,O
if __name__=='__main__':
    ids=sys.argv[1].split(',') if len(sys.argv)>1 else FR
    try:R=pickle.load(open(DAT+'pista.pkl','rb'))
    except Exception:R={}
    with ProcessPoolExecutor(2,max_tasks_per_child=2) as ex:
        for i,k,p in ex.map(uno,[(i,k) for i in ids for k in kas(i)]):R.setdefault(i,{})[k]=p;pickle.dump(R,open(DAT+'pista.pkl','wb'));print(i,k,'max',max(q[2] for q in p),flush=True)
    pickle.dump(R,open(DAT+'pista.pkl','wb'))
