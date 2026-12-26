"""Hilde, Dark Knight (premio del album): corta sus 5 clips (1000112416 a 2420: reposo, basico, habilidad, ultimate, entrada al reves).
   python3 hilde.py  -> a/hi_*_<huella>.webp y fx_kit/hilde.json (lo mete hilde_pon.py)"""
import os,json,hashlib,glob
from PIL import Image
from llave import *
R=range;S0=180/326;X0=612;FY=534;A_='../../../a/'
N_=dict(I=2416,A=2417,S=2418,U=2419,E=2420);V={}
def clip(k):
    if k not in V:V.clear();V[k]=lee(N_[k])
    return V[k]
YY,XX=np.mgrid[0:720,0:1280].astype(np.float32)
def limpio(f):
    f=f.astype(np.float32);bg=np.median(f[:40,:200].reshape(-1,3),0);m=np.maximum(f[...,0],f[...,2]);d=f[...,1]-m
    # el recuadro de la imagen original tiene otro verde: todo lo que sea casi puro verde es fondo
    d0=bg[1]-max(bg[0],bg[2]);al=1-np.clip((d-8)/(d0*.80-8),0,1);al[al<.05]=0;A=np.maximum(al,.05)[...,None];c=np.clip((f-(1-al[...,None])*bg)/A,0,255)
    r,g,b=c[...,0],c[...,1],c[...,2];c[...,1]=np.minimum(g,np.minimum(r,b)*1.0+0)            # nada verde: humo morado
    # humo aguado -> morado solido de la paleta
    hu=(al>.05)&(al<.93);v=c.max(2);k=np.clip(.55+v/255,0,1.6);tgt=np.stack([92*k,44*k,168*k],-1);w=(hu*.75)[...,None];c=c*(1-w)+tgt*w
    H=cv2.cvtColor(np.clip(c/255,0,1).astype(np.float32),cv2.COLOR_RGB2HSV);z=(H[...,2]>.16)&(H[...,2]<.72)&(H[...,1]<.62)&(H[...,0]>150)&(H[...,0]<262);H[...,0][z]=266;H[...,1][z]=np.maximum(H[...,1][z],.66);c=cv2.cvtColor(H,cv2.COLOR_HSV2RGB)*255
    al=np.clip((al-.10)/.62,0,1);q=np.dstack([np.clip(c,0,255),al*255]).astype(np.float32)
    a=q[...,3];n,L,E,_=cv2.connectedComponentsWithStats((a>8).astype(np.uint8),connectivity=8);mx=np.zeros(n);np.maximum.at(mx,L.ravel(),a.ravel());mal=(E[:,4]<30)|(mx<90);mal[0]=False;a[mal[L]]=0;a[:4]=0;a[-4:]=0;return np.clip(q,0,255).astype(np.uint8)
def cu(k,i):return limpio(clip(k)[i])
def orilla(q):
    """filo morado delgado para que no se pierda en fondos oscuros (se pone ya en tamano de hoja)"""
    a=q[...,3];s=(a>120).astype(np.uint8);g=cv2.dilate(s,cv2.getStructuringElement(cv2.MORPH_CROSS,(3,3)))-s;o=q.copy();m=(g>0)
    o[m]=np.array([118,66,206,235],np.uint8);return o
def baja(q,d):
    if d==0:return q
    return cv2.warpAffine(q,np.float32([[1,0,0],[0,1,d]]),(1280,720))
def une(a,b,t):
    p=lambda q:(lambda q:np.dstack([q[...,:3]*q[...,3:]/255,q[...,3]]))(q.astype(np.float32));m=p(a)*(1-t)+p(b)*t;al=np.maximum(m[...,3:],1e-3);return np.dstack([np.clip(m[...,:3]*255/al,0,255),m[...,3]]).astype(np.uint8)
def hoja(k,L,s,filo=1,tope=4096):
    u=np.zeros((720,1280),bool)
    for q in L:u|=q[...,3]>30
    ys,xs=np.nonzero(u);x0,y0,x1,y1=xs.min(),ys.min(),xs.max()+1,ys.max()+1;W=int(np.ceil((x1-x0)*s))+8;H=int(np.ceil((y1-y0)*s))+8;ax=round((X0-x0)*s+4,1);ay=round((FY-y0)*s+4,1)
    c=min(len(L),tope//W);o=np.zeros((H*-(-len(L)//c),W*c,4),np.uint8)
    for j,q in enumerate(L):
        z=achica(q[y0:y1,x0:x1].astype(np.float32),s,4,4,W,H);z=orilla(z) if filo else z;o[j//c*H:j//c*H+H,j%c*W:j%c*W+W]=z
    o[o[...,3]<10]=0;t='/tmp/hi_.webp';Image.fromarray(o).save(t,quality=86,alpha_quality=92,method=5);b=open(t,'rb').read()
    for v in glob.glob(f'{A_}hi_{k}_*.webp'):os.remove(v)
    f=f'{A_}hi_{k}_{hashlib.sha1(b).hexdigest()[:6]}.webp';open(f,'wb').write(b);r=dict(src=f[9:],fw=W,fh=H,ax=ax,ay=ay,n=len(L),c=c);print(k,r,o.shape,len(b)//1024,'KB',flush=True);return r
def fI_():
    I=[cu('I',i) for i in R(0,72,2)]
    for j in R(3):I[-3+j]=une(I[-3+j],I[0],(j+1)/4)
    return I
def fA_(r0):
    A=[cu('A',i) for i in list(R(4,31))+list(R(32,44,2))+list(R(44,60,2))];A[-1]=une(A[-1],r0,.5);return A
def fS_(r0):
    S=[cu('S',i) for i in R(2,60)];S[-1]=une(S[-1],r0,.5);return S
def fU_(r0):
    # el piso que truena estaba 116 px mas abajo que sus pies: se sube esa parte y ella se queda donde esta
    U=[];DY=116;C=556
    for i in list(R(2,50))+list(R(50,64,2)):
        q=cu('U',i)
        if i>=43:
            M=np.where(np.abs(XX-640)<74+np.clip((YY-470)*.3,0,30),YY>=C,YY>=452+12*np.sin(XX*.09)+7*np.sin(XX*.23));ab=q.copy();ab[~M]=0;ab[...,3]=(ab[...,3]*np.where(np.abs(XX-640)<104,np.clip((YY-C)/34,0,1),1)).astype(np.uint8);q=q.copy();q[M]=0;ab=cv2.warpAffine(ab,np.float32([[1,0,0],[0,1,-DY]]),(1280,720)).astype(np.float32)
            a=ab[...,3:]/255;b=q.astype(np.float32);B=b[...,3:]/255;o=a+B*(1-a);q=np.dstack([(ab[...,:3]*a+b[...,:3]*B*(1-a))/np.maximum(o,1e-3),o*255]).clip(0,255).astype(np.uint8)
        U.append(q)
    u=U[-1]
    for k in(.35,.7):U.append(une(u,r0,k))
    return U
def fE_():return [cu('E',i) for i in R(71,-1,-1)]
def extra():
    """entrada grande para cuando la ganas (12 cuadros por segundo), retrato y f.json"""
    G=[cu('E',i) for i in R(71,-1,-2)];f=hoja('g',G,.86);del G;j=json.load(open('/tmp/hi/f.json'));j['G']=f
    q=achica(cu('I',0).astype(np.float32),.465,0,0,595,335);x=round(620*.465)-68;o=orilla(q[82:218,x:x+136]);json.dump(j,open('/tmp/hi/f.json','w'),default=float);Image.fromarray(o).save('../../../a/n_hilde_p.webp',quality=94,method=6)
SOLO=__import__('sys').argv[1:]
if SOLO==['u']:
    r0=cu('I',0);fU=hoja('u',fU_(r0),S0,tope=8000);j=json.load(open('/tmp/hi/f.json'));j['U']=fU;json.dump(j,open('/tmp/hi/f.json','w'),default=float);fI,fA,fS,fE=j['I'],j['A'],j['S'],j['E']
elif SOLO==['extra']:
    extra();raise SystemExit
elif __name__=='__main__':
    I=fI_();r0=I[0];fI=hoja('i',I,S0,tope=16000);fh=hoja('hf',I,1,tope=16000);del I
    A=fA_(r0);fA=hoja('a',A,S0,tope=16000);del A
    S=fS_(r0);fS=hoja('s',S,S0,tope=16000);del S
    U=fU_(r0);fU=hoja('u',U,S0,tope=8000);del U
    E=fE_();fE=hoja('e',E,S0);del E
    json.dump(dict(I=fI,A=fA,S=fS,U=fU,E=fE,hf=fh),open('/tmp/hi/f.json','w'),default=float)
for n,f in(('i',fI),('a',fA),('s',fS),('u',fU),('e',fE)):
    im=Image.open('../../../'+f['src']);w,h=f['fw'],f['fh'];N=[int(z*(f['n']-1)/17) for z in R(18)];o=Image.new('RGB',(w*6,h*3),(96,66,70))
    for j,q in enumerate(N):t=im.crop((q%f['c']*w,q//f['c']*h,q%f['c']*w+w,q//f['c']*h+h));o.paste(t,(j%6*w,j//6*h),t)
    o.save(f'/tmp/hi/v_{n}.png')
