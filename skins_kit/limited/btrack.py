"""sigue la gorra (con giro) y el torso de Brisa en cada cuadro -> brP.pkl"""
from vt import *
import pickle
N={'I':40,'A':60,'S':66,'U':72};BG=(110,150,110)
g=lambda a:cv2.cvtColor(np.where(a[...,3:]>90,a[...,:3],BG).astype(np.uint8),cv2.COLOR_RGB2GRAY)
r0=g(np.pad(np.array(cel('brisa','I',0)),((30,30),(30,30),(0,0))))
CX,CY=84,28
def tpl(an):
    M=cv2.getRotationMatrix2D((CX+30,CY+30),-an,1);q=cv2.warpAffine(r0,M,(r0.shape[1],r0.shape[0]),borderValue=136);return q[CY+30-17:CY+30+17,CX+30-42:CX+30+42]
def tors(an):
    M=cv2.getRotationMatrix2D((84+30,124+30),-an,1);q=cv2.warpAffine(r0,M,(r0.shape[1],r0.shape[0]),borderValue=136);return q[124+30-20:124+30+20,84+30-18:84+30+18]
TT={an:tpl(an) for an in range(-16,17,2)};TB={an:tors(an) for an in(-16,-12,-8,-4,0,4,8,12,16)}
P={}
for k in N:
    pr=None
    for j in range(N[k]):
        im=np.pad(g(np.array(cel('brisa',k,j))),30,constant_values=136);best=None
        for an,t in TT.items():
            r=cv2.matchTemplate(im,t,cv2.TM_CCOEFF_NORMED)
            if pr:
                m=np.full(r.shape,-1.);x,y=pr[0]+CX+30-42,pr[1]+CY+30-17;y0,y1,x0,x1=max(0,y-34),y+35,max(0,x-24),x+25;m[y0:y1,x0:x1]=r[y0:y1,x0:x1];r=m
            _,s,_,p=cv2.minMaxLoc(r);s-=abs(an)*.0006
            if best is None or s>best[0]:best=(s,p[0]+42-30-CX,p[1]+17-30-CY,an)
        s,dx,dy,an=best;pr=(dx,dy);bt=None
        for a2,t in TB.items():
            r=cv2.matchTemplate(im,t,cv2.TM_CCOEFF_NORMED);x,y=dx+84+30-18,dy+124+30-20;m=np.full(r.shape,-1.);m[max(0,y-12):y+13,max(0,x-22):x+23]=r[max(0,y-12):y+13,max(0,x-22):x+23];_,s2,_,p=cv2.minMaxLoc(m);s2-=abs(a2)*.001
            if bt is None or s2>bt[0]:bt=(s2,p[0]+18-30-84,p[1]+20-30-124,a2)
        P[k,j]=(dx,dy,an,s,bt[1],bt[2],bt[3],bt[0])
    print(k,' '.join(f'{j}:{P[k,j][0]},{P[k,j][1]},{P[k,j][2]}({P[k,j][3]:.2f})|{P[k,j][4]},{P[k,j][5]},{P[k,j][6]}({P[k,j][7]:.2f})' for j in range(N[k])))
pickle.dump(P,open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'brP.pkl'),'wb'))
