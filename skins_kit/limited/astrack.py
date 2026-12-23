"""Astra: sigue cabeza (con giro) y torso, y busca la punta del cetro -> asP.pkl"""
from vt import *
import pickle
N={'I':40,'A':65,'S':66,'U':72};BG=(110,150,110);Q=40
g=lambda a:cv2.cvtColor(np.where(a[...,3:]>90,a[...,:3],BG).astype(np.uint8),cv2.COLOR_RGB2GRAY)
r0=g(np.pad(np.array(cel('astra','I',0)),((Q,Q),(Q,Q),(0,0))))
CX,CY=118,46;BX,BY=116,112
def tpl(cx,cy,w,h,an):M=cv2.getRotationMatrix2D((cx+Q,cy+Q),-an,1);q=cv2.warpAffine(r0,M,(r0.shape[1],r0.shape[0]),borderValue=136);return q[cy+Q-h:cy+Q+h,cx+Q-w:cx+Q+w]
TT={an:tpl(CX,CY,38,24,an) for an in range(-16,17,2)};TB={an:tpl(BX,BY,17,14,an) for an in range(-16,17,4)}
P={}
for k in N:
    pr=None
    for j in range(N[k]):
        a=np.array(cel('astra',k,j));im=np.pad(g(a),Q,constant_values=136);best=None
        for an,t in TT.items():
            r=cv2.matchTemplate(im,t,cv2.TM_CCOEFF_NORMED)
            if pr:m=np.full(r.shape,-1.);x,y=pr[0]+CX+Q-38,pr[1]+CY+Q-24;m[max(0,y-34):y+35,max(0,x-20):x+21]=r[max(0,y-34):y+35,max(0,x-20):x+21];r=m
            _,s,_,p=cv2.minMaxLoc(r);s-=abs(an)*.0008
            if best is None or s>best[0]:best=(s,p[0]+38-Q-CX,p[1]+24-Q-CY,an)
        s,dx,dy,an=best;pr=(dx,dy);bt=None
        for a2,t in TB.items():
            r=cv2.matchTemplate(im,t,cv2.TM_CCOEFF_NORMED);x,y=dx+BX+Q-17,dy+BY+Q-14;m=np.full(r.shape,-1.);y0,x0=max(0,y-12),max(0,x-20);m[y0:y+13,x0:x+21]=r[y0:y+13,x0:x+21];_,s2,_,p=cv2.minMaxLoc(m);s2-=abs(a2)*.001
            if bt is None or s2>bt[0]:bt=(s2,p[0]+17-Q-BX,p[1]+14-Q-BY,a2)
        # punta: mancha palida mas ancha fuera del pelo
        h,s_,v=hsv(a);al=a[...,3];pal=(al>120)&(s_<.36)&(v>.62)&(h>130)&(h<215);yy,xx=np.mgrid[0:a.shape[0],0:a.shape[1]];pal&=~((np.hypot(xx-dx-116,(yy-dy-66))<50));pal&=~((yy>dy+120)&(np.abs(xx-dx-116)<62))
        d=cv2.distanceTransform(np.pad(pal.astype(np.uint8),1),cv2.DIST_L2,5)[1:-1,1:-1];_,md,_,pt=cv2.minMaxLoc(d);P[k,j]=(dx,dy,an,s,bt[1],bt[2],bt[3],bt[0],pt[0]-dx,pt[1]-dy,md)
    print(k,' '.join('%d:%d,%d,%d(%.2f)|%d,%d,%d(%.2f)|%d,%d(%.1f)'%(j,*P[k,j]) for j in range(N[k])))
pickle.dump(P,open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'asP.pkl'),'wb'))
