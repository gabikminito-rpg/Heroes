# arenas de los Titanes: 240x427, horizonte en y=172, piso despejado abajo (pixel art)
import sys; sys.path[:0]=['/home/claude/titan']
import numpy as np, random, math
from PIL import Image
W,H,HZ=240,427,172
B4=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16
hx=lambda s:tuple(int(s[i:i+2],16) for i in(1,3,5))
def grad(A,cols,y0,y1):
    n=len(cols)-1; C=np.array([hx(c) for c in cols])
    for y in range(y0,y1):
        u=(y-y0)/(y1-y0)*n; k=min(n-1,int(u)); f=u-k; f=round(f*4)/4; A[y]=np.where((B4[y%4,np.arange(W)%4]<f)[:,None],C[k+1],C[k])
def disc(A,cx,cy,r,col,ry=None,cl=H):
    ry=ry or r; yy,xx=np.ogrid[:H,:W]; m=(((xx-cx)/(r+.2))**2+((yy-cy)/(ry+.2))**2<=1)&(yy<cl); A[m]=hx(col)
def R(A,x,y,w,h,col): A[max(0,int(y)):max(0,int(y+h)),max(0,int(x)):max(0,int(x+w))]=hx(col)
def rider():
    A=np.zeros((H,W,3),np.uint8); r=random.Random(4); grad(A,['#14060f','#2c0a1a','#5c1226','#a42c34'],0,HZ)
    disc(A,120,96,72,'#6e1222'); disc(A,120,96,69,'#c4303a'); disc(A,113,89,60,'#dc4a48'); disc(A,108,83,48,'#e65c52')
    for x,y,q in ((84,66,9),(146,118,12),(108,130,7),(150,64,7),(92,104,5),(126,58,5)): disc(A,x,y,q,'#b82a36'); disc(A,x+1,y+1,q-2,'#cc3a40')
    for x,y,w in ((-6,58,58),(168,84,80),(40,140,70),(150,150,60)): R(A,x,y,w,3,'#4a0f20'); R(A,x+8,y+5,w*.7,2,'#4a0f20'); R(A,x+4,y-2,w*.5,2,'#6e1828')
    # cerros
    for x in range(W): h=18+int(9*math.sin(x*.045+1)+5*math.sin(x*.11)); R(A,x,HZ-h,1,h,'#2a0a18'); R(A,x,HZ-h,1,2,'#6e1828')
    # torii
    for x in (26,214): R(A,x-7,66,14,HZ-62,'#120509'); R(A,x-7,66,3,HZ-62,'#5a1420'); R(A,x-9,HZ-8,18,8,'#1c0a10')
    R(A,0,46,W,6,'#5a1a26'); R(A,0,52,W,10,'#1a0810'); R(A,0,49,W,2,'#8a2a34'); R(A,10,80,W-20,7,'#1a0810'); R(A,10,80,W-20,2,'#5a1a26'); R(A,112,62,16,18,'#1a0810'); R(A,115,65,10,12,'#e0a83c')
    grad(A,['#5a1626','#3a1020','#26101a','#1a0a12'],HZ,H)
    for i in range(70): y=r.randint(HZ+2,H-2); w=int(4+(y-HZ)*.09); R(A,r.randint(-6,W),y,w+r.randint(0,10),1 if y<260 else 2,r.choice(['#6e1c2e','#2a0c18','#481424']))
    for i in range(90): x=r.randint(0,W); h=r.randint(5,13); R(A,x,HZ-h+4,1,h,'#16060c')
    def flor(x,y,k):
        R(A,x,y,1,k*5,'#2c3a22')
        for a in range(8): 
            t=a*.785; 
            for q in range(1,k*2+2): R(A,x+math.cos(t)*q,y-k+math.sin(t)*q*.8,1,1,'#ff4a4c' if q<k*2 else '#ff9a7a')
        R(A,x-1,y-k-1,2,2,'#7a0f20')
    for i in range(26):
        x=r.choice([r.randint(0,34),r.randint(206,239)]) if i<16 else r.randint(0,239); y=r.randint(HZ+6,HZ+16) if i>=16 else r.randint(HZ+20,H-12); flor(x,y,1 if y<230 else 2 if y<330 else 3)
    for i in range(40): x,y=r.randint(0,W-3),r.randint(0,H-6); R(A,x,y,r.choice([2,3]),2,r.choice(['#ff5a56','#d8384a','#ff9a8a']))
    return A
def centella():
    A=np.zeros((H,W,3),np.uint8); r=random.Random(7); grad(A,['#0c0e20','#1a1e3c','#343860','#6c5a68','#a87a5a'],0,HZ)
    for i in range(64): x,y,q=r.randint(-10,W+10),(r.randint(0,34) if i<24 else r.randint(24,72)),r.randint(10,22); disc(A,x,y,q,'#0a0b18'); disc(A,x-2,y-3,q-3,'#181b34'); disc(A,x-4,y-6,max(2,q-8),'#262a4c')
    def bolt(x,y,n,s):
        P=[(x,y)]
        for k in range(n): x+=r.randint(-10,10); y+=r.randint(8,14); P.append((x,y))
        for c_,w in (('#8a6a1c',s+2),('#ffe14a',s),('#fffbd6',max(1,s-1))):
            for (a,b),(c,d) in zip(P,P[1:]):
                for q in range(24): u=q/23; R(A,a+(c-a)*u-w/2,b+(d-b)*u,w,1,c_)
    bolt(34,74,8,2); bolt(204,70,9,2); bolt(60,72,4,1); bolt(180,72,5,1)
    x=-4
    while x<W: w=r.randint(14,24); h=r.randint(18,64); R(A,x,HZ-h,w,h,'#14162c'); R(A,x,HZ-h,w,1,'#2e3256'); [R(A,x+3+q%3*5,HZ-h+4+q//3*8,2,3,'#ffc75a') for q in range(3*(h//8)) if r.random()>.55 and 3+q%3*5<w-2]; x+=w+r.randint(-3,3)
    # azotea con cancha
    grad(A,['#4a4660','#383550','#2a2840','#1e1c30'],HZ,H); R(A,0,HZ,W,2,'#8a84a8'); R(A,0,HZ+2,W,5,'#5a5674'); R(A,0,HZ+7,W,1,'#1a1828')
    for k in range(9): y=HZ+14+k*k*3+k*4; R(A,0,y,W,1+k//3,'#24223a')
    for k in range(-7,8):
        for y in range(HZ+8,H): X=120+k*(14+(y-HZ)*.17); R(A,X,y,1 if y<300 else 2,1,'#24223a') if 0<=X<W else None
    yy,xx=np.ogrid[:H,:W]; e=((xx-120)/104)**2+((yy-292)/74)**2; m=(e<=1)&(e>=.93); A[m]=hx('#f2bd45'); e2=((xx-120)/90)**2+((yy-292)/63)**2; A[(e2<=1)&(e2>=.975)]=hx('#8a6a34')
    z=[(136,250),(96,298),(116,298),(104,334),(146,284),(124,284),(142,250)]
    from PIL import ImageDraw; I=Image.fromarray(A); d=ImageDraw.Draw(I); d.polygon(z,fill='#4e4a6c',outline='#6c668e'); A=np.array(I)
    for i in range(70): x,y=r.randint(0,W),r.randint(0,H-8); R(A,x,y,1,5,'#5a6490')
    return A
def mary():
    A=np.zeros((H,W,3),np.uint8); r=random.Random(9); grad(A,['#2f5fae','#5a98d8','#9cd0f2','#ffe9c0'],0,HZ)
    for k in range(9):
        a=k*20-80
        for y in range(0,HZ):
            x0=120+math.tan(math.radians(a))*(y+24); w=3+y*.07; xs=np.arange(max(0,int(x0-w)),max(0,min(W,int(x0+w))))
            if len(xs): s=xs[B4[y%4,xs%4]<.32]; A[y,s]=hx('#fff3cc')
    for i in range(30): x,y,q=r.randint(-10,W+10),r.randint(140,HZ),r.randint(8,16); disc(A,x,y,q,'#cfe4f6',cl=HZ); disc(A,x-1,y-3,q-3,'#ffffff',cl=HZ)
    grad(A,['#f6f0e8','#eae4ee','#d8dcf0','#c2cfe8'],HZ+4,H); R(A,0,HZ,W,5,'#f6f0e8'); R(A,0,HZ+1,W,2,'#ffffff'); R(A,0,HZ+5,W,1,'#b8a8c0')
    for x in (16,52,188,224):
        s=1 if x in(16,224) else .74; w=int(20*s); y0=int(26/s); R(A,x-w/2-1,y0,w+2,HZ-y0+4,'#8a7a98'); R(A,x-w/2,y0,w,HZ-y0+4,'#f4eee6'); R(A,x+w/2-4,y0,3,HZ-y0+4,'#d6c9d2')
        for q in range(0,w-3,4): R(A,x-w/2+q+2,y0+10,1,HZ-y0-14,'#cfc2cc')
        R(A,x-w/2-4,y0,w+8,7,'#f2bd45'); R(A,x-w/2-4,y0,w+8,2,'#fff0b0'); R(A,x-w/2-4,y0+5,w+8,2,'#a86e24'); R(A,x-w/2-4,HZ-4,w+8,9,'#f2bd45'); R(A,x-w/2-4,HZ+3,w+8,2,'#a86e24')
    # piso de marmol con nubes en las orillas
    for k in range(9): y=HZ+14+k*k*3+k*4; R(A,0,y,W,1+k//4,'#cfc8dc')
    for k in range(-7,8):
        for y in range(HZ+8,H): X=120+k*(14+(y-HZ)*.17); R(A,X,y,1,1,'#cfc8dc') if 0<=X<W else None
    yy,xx=np.ogrid[:H,:W]; e=((xx-120)/100)**2+((yy-290)/70)**2; A[(e<=1)&(e>=.93)]=hx('#f2bd45'); A[(e<=.86)&(e>=.83)]=hx('#e4c88a')
    for i in range(12): a=i*.5236; x,y=120+math.cos(a)*84,290+math.sin(a)*58; disc(A,x,y,4,'#f2bd45',3); disc(A,x,y,2,'#7ff3ff',1.4)
    for i in range(46):
        l=r.random()<.5; y=r.randint(HZ+16,H); k=(y-HZ)/255; x=(-4 if l else W+4)+(1 if l else -1)*r.uniform(-12,14+10*k); q=int(9+12*k); disc(A,x,y,q,'#cfe0f4'); disc(A,x-1,y-3,q-3,'#ffffff')
    return A
if __name__=='__main__':
    OUT='/home/claude/titan/juego/a/'; L=[]
    for k in ('rider','centella','mary'):
        A=globals()[k](); im=Image.fromarray(A).quantize(64,dither=0).convert('RGB'); im.save(OUT+f'bgtt_{k}.webp',lossless=True,quality=100,method=6); L.append(im)
    # prueba con titan encima
    o=Image.new('RGB',(240*3*3,427*3))
    for n,(k,im) in enumerate(zip(('rider','centella','mary'),L)): o.paste(im.resize((720,1281),0),(n*720,0))
    o.resize((1440,854),Image.LANCZOS).save('/tmp/v/ar.png')
    import os; print([os.path.getsize(OUT+f'bgtt_{k}.webp')//1024 for k in ('rider','centella','mary')])
