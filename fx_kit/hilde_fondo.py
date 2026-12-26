"""fondo de la ficha de Hilde (180x280, pixel): catedral de noche con luna morada, velas y niebla"""
import numpy as np,random,math
from PIL import Image
W,H=180,280;Y,X=np.mgrid[0:H,0:W].astype(float);B=np.tile(np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16,(H//4+1,W//4+1))[:H,:W]
im=np.zeros((H,W,3),np.uint8);S=np.array([(12,6,26),(24,12,52),(44,20,88),(74,34,134),(112,56,178)])
v=np.clip(Y/200,0,1)*3.6;im[:]=S[np.clip(np.floor(v+(B-.5)*.9),0,4).astype(int)]
q=random.Random(4)
for i in range(46):x,y=q.randrange(W),q.randrange(120);im[y,x]=(226,206,255)if i%3 else(255,255,255)
d=np.hypot(X-90,Y-74)
for r,c in((52,(58,26,110)),(45,(88,42,152)),(37,(206,170,255)),(34,(238,224,255))):im[d+(B-.5)*(3 if r>40 else 0)<r]=c
for x,y,r in((80,62,6),(102,84,8),(96,58,3),(74,84,4)):im[(np.hypot(X-x,Y-y)<r)]=(206,180,246)
K=(9,5,18);P=(30,16,56);L=(58,34,98)
def arco(cx,w,top,g):                       # columnas y arco en punta
    for s in(-1,1):
        a=(X-cx)*s;m=(np.abs(a-w)<g)&(Y>top+26);im[m]=P;im[(np.abs(a-w+g*.6)<1.2)&(Y>top+26)]=L;im[(np.abs(np.abs(a-w)-g)<.6)&(Y>top+26)]=K
        r=np.hypot(X-(cx-s*w*.35),(Y-(top+30)))/1.35;m=(np.abs(r-w)<g*.8)&(Y<=top+30)&(a>=0);im[m]=P;im[(np.abs(r-w+g*.5)<1)&(Y<=top+30)&(a>=0)]=L
arco(90,82,18,9);arco(90,60,52,5)
for cx in(90,):
    m=(Y>206);im[m]=np.array([(20,10,40),(34,18,64),(50,28,90)])[np.clip(np.floor((1-np.abs(X-90)/95)*2+(B-.5)),0,2).astype(int)][m]
for k in range(1,9):
    y=206+int(k*k*1.15);im[min(H-1,y)]=K
for a in np.linspace(-1.35,1.35,11):
    for y in range(206,H):
        x=int(90+math.tan(a)*(y-168)*.9)
        if 0<=x<W:im[y,x]=K
def vela(x,y,h):
    im[y-h:y,x-2:x+3]=(210,196,232);im[y-h:y,x+1:x+3]=(140,120,176);im[y-h-1:y,x-3]=K;im[y-h-1:y,x+3]=K
    for r,c in((9,(70,34,120)),(5,(120,62,196))):
        e=np.hypot(X-x,Y-(y-h-5))+(B-.5)*4<r;im[e&(im.sum(2)<420)]=c
    for j,wd in enumerate((1,2,2,1,1)):im[y-h-2-j,x-wd//2:x+(wd+1)//2]=(255,250,255)if j<2 else(206,150,255)
for x,y,h in((14,226,16),(26,232,10),(5,234,9),(166,226,16),(154,232,10),(174,234,9),(38,214,8),(142,214,8)):vela(x,y,h)
for i in range(3):
    y0=236+i*14;m=np.abs(Y-y0-4*np.sin(X*.06+i*2)-2*np.sin(X*.17+i))<(3.2-i*.4)*(.6+.4*np.sin(X*.05+i*1.7));im[m&(B>.35)]=(92,54,150)
Image.fromarray(im).save('/home/claude/heroes/a/fh_hilde.webp',lossless=True);Image.fromarray(im).resize((540,840),0).save('/tmp/hi/fondo.png')
