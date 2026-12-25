"""basico de Melisa: la gota de miel de su propio clip (1000112121) como proyectil.  python3 gota.py  (desde la raiz del repo)
Hoja 9x3 de 264x176: 0-15 vuelo, 16-25 salpicadura. La estela es la de antes; lo demas en cuadricula de 2 px."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from llave import *
from PIL import Image
import math,random
S='a/px_zumbi_a.webp';v0=np.array(Image.open(S).convert('RGBA'));W,H=264,176;v=lee(2121);G=[]
for i in(34,36,38):
    q=llave(v[i]);al=q[...,3].copy();al[:,:985]=0;n,l,E,_=cv2.connectedComponentsWithStats((al>40).astype(np.uint8));k=1+int(np.argmax(E[1:,4]));x,y,w,h,_=E[k];q[...,3]*=l==k
    c=q[y:y+h,max(x,x+w-86):x+w].copy();hs=cv2.cvtColor((c[...,:3]/255).astype(np.float32),cv2.COLOR_RGB2HSV);t=hs[...,0];m=t>40;hs[...,0][m]=34;hs[...,1][m]=np.minimum(1,hs[...,1][m]*1.05);c[...,:3]=cv2.cvtColor(hs,cv2.COLOR_HSV2RGB)*255
    h2,w2=c.shape[0]//2,c.shape[1]//2;p=c.copy();p[...,:3]*=p[...,3:]/255;p=cv2.resize(p,(w2,h2),interpolation=cv2.INTER_AREA);a=p[...,3:];p[...,:3]=p[...,:3]*255/np.maximum(a,1)
    o=np.dstack([np.clip(p[...,:3]//20*20+8,0,255),np.where(a[...,0]>110,255,0)]).astype(np.uint8);G.append(np.kron(o,np.ones((2,2,1),np.uint8)))
def pega(d,s,x,y):
    h,w=s.shape[:2];m=s[...,3]>0;d[y:y+h,x:x+w][m]=s[m]
C=[(255,246,196),(255,205,72),(242,150,30),(150,74,16)]
def bola(d,x,y,r):
    for j in range(-r-1,r+2):
        for i in range(-r-1,r+2):
            e=math.hypot(i,j)
            if e>r+.6:continue
            c=C[3] if e>r-.4 else C[0] if i<0 and j<0 and e<r*.75 else C[1] if i+j<1 else C[2];X,Y=(int(x)//2+i)*2,(int(y)//2+j)*2
            if 0<=X<W-1 and 0<=Y<H-1:d[Y:Y+2,X:X+2]=(*c,255)
random.seed(4);PT=[(random.uniform(-2.9,.35),random.uniform(56,104),random.choice([3,4,4,5,6,7])) for _ in range(15)];O=np.zeros((H*3,W*9,4),np.uint8);cx,cy=168,88
for f in range(26):
    x,y=f%9*W,f//9*H
    if f<16:
        d=v0[y:y+H,x:x+W].copy();d[:,112:]=0;g=G[[0,1,2,1][f//2%4]];pega(d,g,190-g.shape[1],88-g.shape[0]//2+round(math.sin(f*math.pi/4))*2)
    else:
        d=np.zeros((H,W,4),np.uint8);u=(f-16)/9
        if f<20:
            for r,c in((34+f%16*13,C[2]),(28+f%16*13,C[1]),(18+f%16*8,C[0])):
                yy,xx=np.mgrid[0:H//2,0:W//2];an=np.arctan2(yy-cy/2,xx-cx/2);m=np.hypot(xx-cx/2,yy-cy/2)<r/2*(1+.22*np.sin(an*7+1));m=np.kron(m,np.ones((2,2),bool));d[m]=(*c,255)
        for a,vl,r in PT:
            q=1-(1-u)**2;rr=round(r*(1-u*.85))
            if f>16 and rr>0:bola(d,cx+math.cos(a)*vl*q,cy+math.sin(a)*vl*q*.8+62*u*u,rr)
    O[y:y+H,x:x+W]=d
Image.fromarray(O).save(sys.argv[1] if len(sys.argv)>1 else S,lossless=True,method=6)
