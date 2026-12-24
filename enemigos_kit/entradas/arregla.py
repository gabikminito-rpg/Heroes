# repara el arte cortado de origen: corona de la Hoja de despido y punta de la espada del Caballero (se corre UNA vez sobre las hojas originales)
import json,numpy as np,subprocess,io
from PIL import Image
G=json.load(open('/tmp/t/dgs.json'));R='/home/claude/heroes/'
def org(f):return Image.open(io.BytesIO(subprocess.run(['git','-C',R,'show','origin/main:a/'+f],capture_output=True).stdout)).convert('RGBA')
def cel(im,m,i):w,h=m['fw'],m['fh'];return np.array(im.crop((i%m['cols']*w,i//m['cols']*h,(i%m['cols']+1)*w,(i//m['cols']+1)*h)))
def arma(C,m,up,f):
    w,h=m['fw'],m['fh']+up;o=Image.new('RGBA',(w*m['cols'],h*-(-len(C)//m['cols'])));[o.paste(Image.fromarray(c),(i%m['cols']*w,i//m['cols']*h)) for i,c in enumerate(C)]
    o.save(R+'a/'+f,quality=88,method=6,alpha_quality=95);print(f,o.size)
def sube(c,up):return np.concatenate([np.zeros((up,c.shape[1],4),np.uint8),c])
vis=[]
# --- Caballero
m=G['cab']['M']['in'];im=org('cab_in.webp');UP=70;C=[]
def hoja_e(c,y):
    a=c[y,:,3]>150
    xs=np.where(a)[0]
    return xs
for i in range(m['n']):
    c=cel(im,m,i);d=sube(c,UP)
    if i>=27:
        f=lambda y:np.where(c[y,:,3]>200)[0]
        y1,y2=16,60;a=f(y1);b=f(y2);g=lambda x:x[(x>np.median(x)-40)&(x<np.median(x)+40)]
        a=g(a);b=g(b);c1,c2=(a[0]+a[-1])/2,(b[0]+b[-1])/2;W=a[-1]-a[0]+1;sl=(c1-c2)/(y2-y1)
        if i in(27,35,47):print('cab',i,'ancho',W,'centro',c1,c2)
        src=c[y1,a[0]:a[-1]+1].astype(float);L=58;T=30   # largo que falta y punta
        d[UP-L:UP+y1]=np.where(np.abs(np.arange(m['fw'])-c1)[None,:,None]<40,0,d[UP-L:UP+y1])
        for y in range(y1-1,-L,-1):
            cx=c1+sl*(y1-y);k=min(1,(y+L)/T);w=max(3,int(round(W*k)));x0=int(round(cx-w/2))
            xs=np.arange(w);r=src[np.clip(((xs+.5)/w*W).astype(int),0,W-1)].copy()
            if y<-L+3:r[:,:3]=src[0,:3]
            r[:,3]=255;d[UP+y,x0:x0+w]=r
    C.append(d)
arma(C,m,UP,'cab_in.webp');vis+=[C[i] for i in(26,28,38,47)]
# --- Hoja: corona del cuadro 40
m=G['hoja']['M']['in'];im=org(G['hoja']['p']+'_in.webp');UP=30;C=[]
def oro(c,ymax=52):
    q=c[:ymax].astype(int);return (q[...,3]>180)&(q[...,0]>190)&(q[...,1]>110)&(q[...,2]<120)&(q[...,0]-q[...,2]>90)
ref=cel(im,m,40);o=oro(ref);ys,xs=np.where(o);print('corona ref',xs.min(),xs.max(),ys.min(),ys.max())
from scipy.ndimage import binary_dilation,label
rx=(xs.min()+xs.max())/2;ry=ys.max();mk=np.zeros(ref.shape[:2],bool);mk[:52]=o;mk=binary_dilation(mk,iterations=5);mk[ry+1:]=False;mk&=ref[...,3]>120
py,px=np.where(mk)
DD={}
for i in range(m['n']):
    c=cel(im,m,i);d=sube(c,UP)
    if 19<=i<=36:
        q=oro(c,34)&(c[:34,:,1]>125);LB,nn=label(binary_dilation(q,iterations=2));tp=set(LB[:14].ravel())-{0};q&=np.isin(LB,[max(tp,key=lambda v:(LB==v).sum())]) if tp else False;yy,xx=np.where(q)
        if len(yy)>60 and i not in(20,21,22,23):DD[i]=(int(round((np.percentile(xx,1)+np.percentile(xx,99))/2-rx)),int(np.percentile(yy,99)-ry))
    C.append(d)
ks=sorted(DD)
for i in range(19,37):
    q=[DD[k] for k in ks if abs(k-i)<=2 and (k>=24)==(i>20)] or [DD[24]]
    dx,dy=[int(np.median([v[j] for v in q])) for j in(0,1)]
    if i>=35:dx,dy=DD[i]
    d=C[i];Y=py+dy+UP;X=px+dx;ok=(X>=0)&(X<m['fw'])&(Y>=0);d[Y[ok],X[ok]]=ref[py[ok],px[ok]]
arma(C,m,UP,G['hoja']['p']+'_in.webp');vis+=[C[i] for i in(19,20,21,22,24,30,35,36)]
m=G['caza']['M']['a2'];im=org(G['caza']['p']+'_a2.webp');vis+=[cel(im,m,i) for i in(6,7,8,9,16,17)]
O=Image.new('RGB',(6*340,3*330),(70,90,120))
for j,c in enumerate(vis):
    q=Image.fromarray(c[:330,max(0,c.shape[1]//2-170):c.shape[1]//2+170]);O.paste(q,(j%6*340,j//6*330),q)
O.save('/tmp/t/z.png')
