"""Aurora: cabeza (fleco y cara) y bola de estambre en cada cuadro -> ovP.pkl"""
from vt import *
from vt import _el
import pickle
N={'I':36,'A':60,'S':66,'U':72};BG=(110,150,110);Q=40
g=lambda a:cv2.cvtColor(np.pad(np.where(a[...,3:]>90,a[...,:3],BG).astype(np.uint8),((Q,Q),(Q,Q),(0,0)),constant_values=130),cv2.COLOR_RGB2GRAY)
r0=g(np.array(cel('ovillo','I',0)));t0=r0[Q+4:Q+58,Q+66:Q+152]
P={}
for k in N:
    pr=None
    for j in range(N[k]):
        a=np.array(cel('ovillo',k,j));im=g(a);m=cv2.matchTemplate(im,t0,cv2.TM_CCOEFF_NORMED);yy,xx=np.mgrid[0:m.shape[0],0:m.shape[1]]
        if pr:ex,ey=pr[0]+Q+66,pr[1]+Q+4;m=np.where((abs(xx-ex)<22)&(abs(yy-ey)<36),m,-1)
        _,s,_,p=cv2.minMaxLoc(m);dx,dy=p[0]-Q-66,p[1]-Q-4;pr=(dx,dy)
        h,s_,v=hsv(a);Y,X=np.mgrid[0:a.shape[0],0:a.shape[1]];ro=(a[...,3]>200)&((h>322)&(h<357))&(s_>.36)&(v>.40)&~((X>dx+84)&(X<dx+150)&(Y>dy+50)&(Y<dy+102))
        l,c=cc(cv2.morphologyEx(ro.astype(np.uint8),cv2.MORPH_OPEN,_el(3)),60);q=max(c,key=lambda q:q[5]) if c else None
        P[k,j]=(dx,dy,round(s,2),(q[1]+q[3]/2-dx,q[2]+q[4]/2-dy,q[3],q[4],int(q[5])) if q else None)
    print(k,' '.join('%d:%d,%d(%.2f)%s'%(j,*P[k,j][:3],'' if not P[k,j][3] else '[%.0f,%.0f %dx%d]'%P[k,j][3][:4]) for j in range(N[k])))
pickle.dump(P,open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'ovP.pkl'),'wb'))
