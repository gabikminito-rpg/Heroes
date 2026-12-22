import os as _o
_o.makedirs("game",exist_ok=True);_o.makedirs("lr",exist_ok=True)
import numpy as np, random, math
from PIL import Image
import os
W,H=map(int,os.environ.get('SZ','224,160').split(','));TAU=2*math.pi;G=(0,255,0);WH=(255,255,255)
Y,X=np.mgrid[0:H,0:W].astype(float)
B8=np.array([[0,32,8,40,2,34,10,42],[48,16,56,24,50,18,58,26],[12,44,4,36,14,46,6,38],[60,28,52,20,62,30,54,22],[3,35,11,43,1,33,9,41],[51,19,59,27,49,17,57,25],[15,47,7,39,13,45,5,37],[63,31,55,23,61,29,53,21]])/64
BAY=np.tile(np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16,(H//4+1,W//4+1))[:H,:W]
NOI=np.random.default_rng(3).random((H,W))
cl=lambda v,a=0.,b=1.:max(a,min(b,v))
eo=lambda k:1-(1-cl(k))**3
def new():
    im=np.zeros((H,W,3),np.uint8);im[:]=G;return im
def grad(im,m,val,pal,d=.9):
    n=len(pal);l=np.clip(np.floor(val*n+(BAY-.47)*d),0,n-1).astype(int)
    im[m]=np.array(pal,np.uint8)[l][m]
def grow(m):
    o=m.copy();o[1:]|=m[:-1];o[:-1]|=m[1:];o[:,1:]|=m[:,:-1];o[:,:-1]|=m[:,1:];return o
def ring(cx,cy,R,th,sq=1):
    r=np.hypot(X-cx,(Y-cy)/sq);return (r<R)&(r>R-th)
def star(cx,cy,s,rot=0):
    if s<=0:return np.zeros((H,W),bool)
    x,y=X-cx,Y-cy
    if rot:x,y=(x+y)*.7071,(y-x)*.7071
    return np.sqrt(abs(x))+np.sqrt(abs(y))<math.sqrt(s)
def glint(im,cx,cy,s,pal):
    cx,cy=round(cx),round(cy)
    im[star(cx,cy,s*1.5)|star(cx,cy,s,1)]=pal[0];im[star(cx,cy,s*1.15)|star(cx,cy,s*.6,1)]=pal[1];im[star(cx,cy,s*.75)]=WH
def seg(a,b,w):
    dx,dy=b[0]-a[0],b[1]-a[1];L2=dx*dx+dy*dy+1e-6
    k=((X-a[0])*dx+(Y-a[1])*dy)/L2;kk=np.clip(k,0,1)
    d=np.hypot(X-a[0]-kk*dx,Y-a[1]-kk*dy)
    return d,kk
def taper(a,b,w):
    d,k=seg(a,b,w);return d/np.maximum(w*np.sin(math.pi*np.clip(k,0,1))**.7,.01)
def cres(cx,cy,R,w,a0,a1,p,sq=1,q=0):
    """media luna: devuelve (mascara, posicion 0 borde ext..1 int, s)"""
    x,y=X-cx,(Y-cy)/sq;r=np.hypot(x,y);a=np.arctan2(y,x);sp=a1-a0
    s=((a-a0)%TAU if sp>0 else (a0-a)%TAU)/abs(sp)
    wd=w*np.sin(math.pi*np.clip(s,0,1))**.8
    m=(s<p)&(s>=q)&(r<R)&(r>R-wd);return m,(R-r)/np.maximum(wd,.01),s
def disc(im,x,y,s,c):
    x,y=int(round(x)),int(round(y))
    if -s<x<W and -s<y<H:im[max(0,y):max(0,y+s),max(0,x):max(0,x+s)]=c
def dissolve(im,k):
    if k>0:im[NOI<k]=G
def bolt(p,s,q,amp):
    pts=[p,s]
    while amp>1:
        o=[pts[0]]
        for a,b in zip(pts,pts[1:]):
            dx,dy=b[0]-a[0],b[1]-a[1];L=math.hypot(dx,dy)+1e-6;d=q.uniform(-amp,amp);o+=[((a[0]+b[0])/2-dy/L*d,(a[1]+b[1])/2+dx/L*d),b]
        pts=o;amp*=.55
    m=np.zeros((H,W),bool)
    for a,b in zip(pts,pts[1:]):
        n=int(max(abs(b[0]-a[0]),abs(b[1]-a[1])))+1
        for i in range(n+1):
            x=round(a[0]+(b[0]-a[0])*i/n);y=round(a[1]+(b[1]-a[1])*i/n)
            if 0<=x<W and 0<=y<H:m[y,x]=1
    return m
def save(name,fr,ms=50):
    ims=[Image.fromarray(f) for f in fr]
    allc=sorted({c for i in ims for _,c in i.getcolors(99999)});assert len(allc)<=256
    # nada parecido al verde croma
    for c in allc:
        if c!=G:assert not(c[1]>c[0]+70 and c[1]>c[2]+70),c
    pi=Image.new('P',(1,1));pi.putpalette(sum(map(list,allc),[])+[0,255,0]*(256-len(allc)))
    b=[i.resize((W*4,H*4),0).quantize(palette=pi,dither=0) for i in ims]
    b[0].save(f'out/ulti_{name}.gif',save_all=True,append_images=b[1:],duration=ms,loop=0,disposal=1)
    c=10;r=math.ceil(len(ims)/c);sh=Image.new('RGB',(W*c,H*r),G)
    for i,x in enumerate(ims):sh.paste(x,(i%c*W,i//c*H))
    sh.save(f'out/hoja_{name}_{c}x{r}.png')
    n=12;ck=Image.new('RGB',(W*2*4,H*2*3))
    for j in range(n):ck.paste(ims[int((j+.6)*len(ims)/n)].resize((W*2,H*2),0),(j%4*W*2,j//4*H*2))
    ck.save(f'chk_{name}.png');print(name,len(ims),'cuadros',len(allc),'colores')

def game(name,fr,cols=10,k=1):
    n=len(fr);r=math.ceil(n/cols);A=np.zeros((H*r,W*cols,4),np.uint8)
    for i,f in enumerate(fr):
        m=~((f[...,0]==0)&(f[...,1]==255)&(f[...,2]==0));y,x=i//cols*H,i%cols*W;A[y:y+H,x:x+W,:3][m]=f[m];A[y:y+H,x:x+W,3]=m*255
    im=Image.fromarray(A)
    if k>1:im=im.resize((im.width*k,im.height*k),0)
    im.save(f'game/{name}.webp',lossless=True,quality=90,method=5,exact=False)
    print('  ',name,W,H,'n',n,'cols',cols,'k',k,os.path.getsize(f'game/{name}.webp')//1024,'KB')
def chk(name,fr,n=8,z=2):
    c=Image.new('RGB',(W*z*n,H*z),(70,70,80))
    for j in range(n):
        f=fr[int(j*(len(fr)-1)/(n-1))].copy();g=(f==np.array(G)).all(2);f[g]=(74,78,92);c.paste(Image.fromarray(f).resize((W*z,H*z),0),(j*W*z,0))
    c.save(f'ck_{name}.png')
def gif(name,fr,ms=50,z=4):
    ims=[Image.fromarray(f) for f in fr];allc=sorted({c for i in ims for _,c in i.getcolors(99999)})
    pi=Image.new('P',(1,1));pi.putpalette(sum(map(list,allc),[])+[0,255,0]*(256-len(allc)))
    b=[i.resize((W*z,H*z),0).quantize(palette=pi,dither=0) for i in ims];b[0].save(f'out/{name}.gif',save_all=True,append_images=b[1:],duration=ms,loop=0,disposal=1)
