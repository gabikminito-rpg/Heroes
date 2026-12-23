"""cuadros de las 5 LR con clip, medidos contra la figura quieta (150-181 x 192)"""
import sys,json
sys.path.insert(0,'/home/claude/heroes/skins_kit/lr');sys.path.insert(0,'/tmp/sk')
import numpy as np,cv2
from PIL import Image,ImageDraw
D='/home/claude/heroes/a/';J=json.load(open('/tmp/s5/m0.json'));AX=dict(aramis=72,dakota=76,hoplita=73,hiedra=80,patina=91)
CB=dict(aramis=(4,8,144,82),dakota=(4,8,142,62),hoplita=(46,8,120,72),hiedra=(28,8,128,84),patina=(46,8,152,92))
_f={}
PAD={('hiedra','s'):10}   # aire arriba para los cuernos
def fr5(h,k):
    if (h,k) not in _f:_f[h,k]=np.pad(np.load(f'/tmp/s5/{h}_{k}.npz')['arr_0'],((0,0),(PAD.get((h,k),0),0),(0,0),(0,0)))
    return _f[h,k]
def off(h,k):
    """cuanto hay que sumar a una coordenada de la figura quieta para caer en la hoja k"""
    m=J[h];ax,ay={'i':(m['ax'],m['ay']),'a':(m['ax'],m['ay']),'s':(m['sax'],m['say']),'u':(m['uax'],m['uay'])}[k];return ax-AX[h],ay-188+PAD.get((h,k),0)
def quieta(h):return np.array(Image.open(f'{D}n_{h}_i.webp').convert('RGBA'))
def plano(a):
    q=a.astype(np.float32);al=q[...,3:]/255;return q[...,:3]*al+np.float32([96,104,126])*(1-al)
def sigue(h,k,cb=None,rad=(46,40),tpl=None):
    """posicion de la cabeza: (dx,dy,error) contra la figura quieta, ya con el acomodo de la hoja"""
    x0,y0,x1,y1=cb or CB[h];Q=quieta(h) if tpl is None else tpl;T=plano(Q)[y0:y1,x0:x1];M=(Q[y0:y1,x0:x1,3]>200).astype(np.float32);M=np.dstack([M]*3);n=M.sum();ox,oy=off(h,k);R=[]
    for a in fr5(h,k):
        P=plano(a);X,Y=round(x0+ox),round(y0+oy);px=rad[0]+60;P=cv2.copyMakeBorder(P,px,px,px,px,cv2.BORDER_CONSTANT,value=(96,104,126));w=P[Y+px-rad[1]:Y+px+rad[1]+y1-y0,X+px-rad[0]:X+px+rad[0]+x1-x0]
        r=cv2.matchTemplate(w,T,cv2.TM_SQDIFF,mask=M);_,_,mn,_=cv2.minMaxLoc(r);R.append((mn[0]-rad[0]+X-x0,mn[1]-rad[1]+Y-y0,float(np.sqrt(max(0,r[mn[1],mn[0]])/n))))
    return R
if __name__=='__main__':
    for h in sys.argv[1:] or CB:
        for k in 'iasu':
            R=sigue(h,k);ox,oy=off(h,k);print(h,k,'base',round(ox),round(oy),' '.join(f'{i}:{x-round(ox)},{y-round(oy)}{"!"*(e>34)}' for i,(x,y,e) in enumerate(R)),'err max',round(max(r[2] for r in R)))
