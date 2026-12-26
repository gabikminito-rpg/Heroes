"""laminas de Claude para la skin monstruo: las suyas con una calavera que salta en el golpe y huesos en las balas -> a/cl_M*.webp y datos/claude_m.json"""
import json,re,hashlib,glob,os
from g0 import *
from math import sin,cos,pi
PEL=pickle.load(open(DAT+'peluche.pkl','rb'))['claude'];t=open(RAIZ+'index.html',encoding='utf8').read();CLV=json.loads(re.search(r'CLV=/\*laminas\*/(\{.*?\})/\*fin\*/',t)[1]);out={}
def pega(f,s,x,y):
    h,w=s.shape[:2];x0,y0=int(x-w//2),int(y-h//2);a,b,c,d=max(0,y0),min(f.shape[0],y0+h),max(0,x0),min(f.shape[1],x0+w)
    if a<b and c<d:q=s[a-y0:b-y0,c-x0:d-x0];m=q[...,3]>0;f[a:b,c:d][m]=q[m]
def esc(s,z):h,w=s.shape[:2];H,W=max(1,int(h*z)),max(1,int(w*z));return s[(np.arange(H)/z).astype(int).clip(0,h-1)][:,(np.arange(W)/z).astype(int).clip(0,w-1)]
def hueso(a,n=44):
    yy,xx=np.mgrid[0:n,0:n]-n/2+.5;u=xx*cos(a)+yy*sin(a);v=-xx*sin(a)+yy*cos(a);m=(abs(u)<11)&(abs(v)<3)
    for i in(-1,1):
        for k in(-1,1):m|=(u-i*12)**2+(v-k*3.4)**2<20
    o=np.zeros((n,n,4),np.uint8);g=cv2.dilate(m.astype(np.uint8),np.ones((3,3),np.uint8))>0;o[g]=(26,18,30,255);o[m]=(214,196,168,255);o[m&~np.roll(np.roll(m,-2,0),-1,1)|m&(v<0)]=(255,248,228,255);return o
P0={'f':(105,206),'h':(105,206),'d':(105,206),'r':(100,100),'vf':(98,30),'vh':(98,30),'vr':(98,30),'vd':(98,30),'vn':(98,30)}
for k,(ax,ay) in P0.items():
    src,w,h,n,c=CLV[k];im=np.array(Image.open(RAIZ+src).convert('RGBA'))
    for j in range(n):
        f=im[j//c*h:j//c*h+h,j%c*w:j%c*w+w]
        if k[0]=='v':pega(f,hueso(j*pi/6),ax,ay);continue
        t0,t1=2,min(n-6,22)
        if not t0<=j<t1:continue
        u=(j-t0)/6;v=max(0,(j-t1+5)/5);z=(min(1,.4+u*.8)+.18*max(0,1-abs(u-1)*2))*(1-v)
        if z<.15:continue
        s=PEL['gr' if k!='r' else 'ch'][0 if j<t0+9 else 1];y=ay-(62+34*min(1,u)+4*sin(j*.7) if k!='r' else 0);pega(f,esc(s,z),ax,y)
    b=RAIZ+f'a/cl_M{k}_tmp.webp';Image.fromarray(im).save(b,lossless=True,quality=80,method=4);d=hashlib.md5(open(b,'rb').read()).hexdigest()[:6]
    for z in glob.glob(RAIZ+f'a/cl_M{k}_*.webp'):
        if z!=b:os.remove(z)
    os.rename(b,RAIZ+f'a/cl_M{k}_{d}.webp');out['M'+k]=[f'a/cl_M{k}_{d}.webp',w,h,n,c];print(k,os.path.getsize(RAIZ+out['M'+k][0])>>10,'KB')
json.dump(out,open(DAT+'claude_m.json','w'))
o=Image.new('RGB',(8*220,3*240),(70,80,100))
for q,k in enumerate('fhd'):
    src,w,h,n,c=out['M'+k];im=Image.open(RAIZ+src)
    for z in range(8):j=2+z*3;g=im.crop((j%c*w,j//c*h,j%c*w+w,j//c*h+h));o.paste(g,(z*220,q*240),g)
src,w,h,n,c=out['Mvf'];im=Image.open(RAIZ+src);g=im.crop((0,0,w*8,h));o.paste(g,(0,660),g);o.save('/home/claude/cm.png')
