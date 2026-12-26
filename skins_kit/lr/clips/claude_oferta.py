"""Reposo de la tarjeta de la oferta navidena: el clip real (1000112347) bajado a su pixel original (3.71 px del video = 1 pixel del dibujo), sin suavizar.
   python3 claude_oferta.py -> a/cno_ella_<huella>.webp"""
import glob,hashlib,io,os
from llave import *
from PIL import Image
V=lee(2347);A_='../../../a/'
def fase(ax,x0,x1,y0,y1):
    d=np.zeros((x1-x0) if ax else (y1-y0))
    for i in range(0,72,6):
        g=cv2.cvtColor(np.array(V[i]),cv2.COLOR_RGB2GRAY).astype(np.float64);d+=np.abs(np.diff(g,axis=ax))[y0:y1,x0:x1].sum(0 if ax else 1)
    d-=d.mean();t=np.arange(len(d));p=max((abs((d*np.exp(-2j*np.pi*t/p)).sum()),p) for p in np.arange(3.6,3.85,.002))[1];z=(d*np.exp(-2j*np.pi*t/p)).sum();return p,((np.angle(z)*-p/2/np.pi)%p)+(x0 if ax else y0)+1
q=[llave(np.array(V[i])) for i in range(72)];u=np.zeros((720,1280),bool)
for a in q:u|=cv2.morphologyEx((a[...,3]>200).astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5),np.uint8))>0
ys,xs=np.nonzero(u);X0,X1,Y0,Y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1;(px,ox),(py,oy)=fase(1,X0,X1,Y0,Y1),fase(0,X0,X1,Y0,Y1);print('pixel',px,py)
gx=ox+px*np.arange(-3,int((X1-ox)/px)+4);gy=oy+py*np.arange(-3,int((Y1-oy)/py)+4)
def baja(a):
    a=a.copy();a[...,1]=np.minimum(a[...,1],np.maximum(a[...,0],a[...,2])+18);o=np.zeros((len(gy),len(gx),4),np.float32)
    for j,y in enumerate(gy):
        for i,x in enumerate(gx):
            c=a[int(round(y+.8)):int(round(y+py-.8))+1,int(round(x+.8)):int(round(x+px-.8))+1].reshape(-1,4)
            if len(c) and np.median(c[:,3])>140:o[j,i,:3]=np.median(c[c[:,3]>140][:,:3],0);o[j,i,3]=255
    o=o.astype(np.uint8);k,L,st,_=cv2.connectedComponentsWithStats((o[...,3]>0).astype(np.uint8),connectivity=8)
    for n in range(1,k):
        if st[n,4]<12:o[L==n]=0
    al=np.pad(o[...,3]>0,1);ed=al[1:-1,1:-1]&~(al[:-2,1:-1]&al[2:,1:-1]&al[1:-1,:-2]&al[1:-1,2:]);r,g,b=[o[...,c].astype(int) for c in range(3)];o[ed&(g>r*.93)&(g>b+22),:3]=(74,42,20);return o
def pega(a):                                # calcomania: orilla blanca y contorno ciruela
    a=np.pad(a,((2,2),(2,2),(0,0)));m=(a[...,3]>0).astype(np.uint8);k=np.ones((3,3),np.uint8);h=cv2.morphologyEx(cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_CROSS,(3,3))),cv2.MORPH_CLOSE,k);g=cv2.dilate(h,k);o=np.zeros_like(a);o[g>0]=(90,35,64,255);o[h>0]=(255,)*4;o[m>0]=a[m>0];return o
F=[baja(q[i]) for i in range(0,72,2)]
# quieto lo que casi no cambia: evita que tiemble por la compresion del video
for i in range(1,len(F)):
    d=np.abs(F[i][...,:3].astype(int)-F[i-1][...,:3]).max(2);s=(d<20)&(F[i][...,3]==F[i-1][...,3]);F[i][s]=F[i-1][s]
D=lambda a,b:float(np.abs(F[a].astype(int)-F[b]).mean());m=min((D(b,a),a,b) for a in range(0,12) for b in range(a+20,36));F=F[m[1]:m[2]];print('tramo',m,'(el ultimo cuadro es casi igual al primero)')
print('cierre del ciclo',np.abs(F[-1].astype(int)-F[0]).mean(),'normal',np.mean([np.abs(F[i].astype(int)-F[i-1]).mean() for i in range(1,len(F))]))
F=[pega(f) for f in F];u=np.max([f[...,3] for f in F],0);ys,xs=np.nonzero(u);F=[f[ys.min():ys.max()+1,xs.min():xs.max()+1] for f in F];h,w=F[0].shape[:2];o=np.zeros((h*-(-len(F)//9),w*9,4),np.uint8)
for i,f in enumerate(F):o[i//9*h:i//9*h+h,i%9*w:i%9*w+w]=f
b=io.BytesIO();Image.fromarray(o).save(b,'WEBP',lossless=True,method=6);b=b.getvalue()
for v in glob.glob(A_+'cno_ella_*.webp'):os.remove(v)
f=f'cno_ella_{hashlib.sha1(b).hexdigest()[:6]}.webp';open(A_+f,'wb').write(b);print(f,'cuadro',w,h,'cuadros',len(F),len(b)//1024,'KB')
c=Image.new('RGB',(w*3*6,h*3),(60,80,130))
for j,i in enumerate((0,4,8,12,16,19)):t=Image.fromarray(F[i]).resize((w*3,h*3),0);c.paste(t,(j*w*3,0),t)
c.save('/tmp/nv/IDL.png')
