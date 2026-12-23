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
def oct_piso(A,r,lin,HZ=HZ):
    for k in range(9): y=HZ+14+k*k*3+k*4; R(A,0,y,W,1+k//4,lin)
def aro(A,col,col2,cx=120,cy=290,a=102,b=72):
    yy,xx=np.ogrid[:H,:W]; e=((xx-cx)/a)**2+((yy-cy)/b)**2; A[(e<=1)&(e>=.93)]=hx(col); A[(e<=.86)&(e>=.83)]=hx(col2)
def lana():
    """pastizal de nubes a la luz de la luna"""
    A=np.zeros((H,W,3),np.uint8); r=random.Random(21); grad(A,['#141a44','#26326e','#4a5ea6','#93a8dc'],0,HZ)
    for i in range(70): x,y=r.randint(0,W),r.randint(0,120); R(A,x,y,1,1,r.choice(['#ffffff','#bcd0ff','#7f96d8']))
    for x,y in ((22,38),(204,66),(62,84),(178,24),(96,30)): R(A,x-2,y,5,1,'#fff2b4'); R(A,x,y-2,1,5,'#fff2b4'); R(A,x,y,1,1,'#ffffff')
    disc(A,120,72,46,'#3c4e92'); disc(A,120,72,40,'#ffe9a8'); disc(A,116,68,36,'#fff6d0')
    for x,y,q in ((104,58,6),(130,86,8),(100,88,4),(134,56,4)): disc(A,x,y,q,'#f2d488'); disc(A,x+1,y+1,q-2,'#fbe4a4')
    for x,y,h in ((12,0,30),(36,0,52),(206,0,44),(230,0,26)): R(A,x,y,1,h,'#8fa4dc'); disc(A,x,h+5,5,'#f2bd45'); disc(A,x-1,h+4,3,'#fff2b4')
    for lay,(c1,c2,yy0) in enumerate((('#5a70b8','#7f96d8',150),('#8ea6e0','#b9ccf4',162))):
        for i in range(26): x,q=i*10-6+r.randint(-3,3),r.randint(9,17); disc(A,x,yy0+r.randint(-4,8),q,c1,cl=HZ); disc(A,x-1,yy0-3+r.randint(-2,4),q-4,c2,cl=HZ)
    grad(A,['#7fb0a8','#5a8f94','#44707e','#2f4f68'],HZ,H); R(A,0,HZ,W,2,'#b4e0c4'); R(A,0,HZ+2,W,2,'#8cc4b4')
    for x in range(-4,W,22): R(A,x,HZ-14,5,20,'#e8ecfa'); R(A,x+4,HZ-14,1,20,'#a4b2dc'); R(A,x,HZ-14,5,1,'#ffffff')
    for y in (HZ-9,HZ-1): R(A,0,y,W,3,'#d4dcf4'); R(A,0,y+3,W,1,'#6a7cb8')
    for i in range(260):
        y=r.randint(HZ+8,H-3); x=r.randint(0,W); k=1+(y-HZ)//90; R(A,x,y,1,2+k,r.choice(['#9cd8bc','#3c6878','#74b0a4'])); R(A,x+1+k//2,y+1,1,1+k,r.choice(['#9cd8bc','#3c6878']))
    for i in range(34):
        x=r.choice([r.randint(0,40),r.randint(200,239)]) if i<24 else r.randint(0,239); y=r.randint(HZ+14,H-8); k=1+(y>300); c_=r.choice(['#ffffff','#ffd6ec','#fff2b4']); R(A,x-k,y,k,k,c_); R(A,x+k,y,k,k,c_); R(A,x,y-k,k,k,c_); R(A,x,y+k,k,k,c_); R(A,x,y,k,k,'#f2bd45')
    for i in range(30):
        l=i%2; y=r.randint(HZ+60,H+6); k=(y-HZ)/255; x=(-8 if l else W+8)+(1 if l else -1)*r.uniform(-6,10*k); q=int(9+13*k); disc(A,x,y,q,'#a9bdea'); disc(A,x-1,y-3,q-3,'#eef4ff')
    return A
def garra():
    """campamento salvaje al pie del volcan"""
    A=np.zeros((H,W,3),np.uint8); r=random.Random(33); grad(A,['#2a1420','#6a2a28','#c25a2c','#f6a848'],0,HZ)
    for x,y,w in ((-10,30,90),(120,52,120),(30,84,80),(170,104,80),(-10,118,60)): R(A,x,y,w,4,'#4a1c24'); R(A,x+10,y+4,w*.7,3,'#4a1c24'); R(A,x+6,y-2,w*.5,2,'#8a3a2c')
    # volcan
    for x in range(W):
        d=abs(x-150); h=112-max(0,d-13)*1.12+3*math.sin(x*.5); 
        if h>4: R(A,x,HZ-h,1,h,'#3a1a1e'); R(A,x,HZ-h,1,2,'#7a3428'); 
        if h>4 and x<150: R(A,x,HZ-h+2,max(1,1),h*.5,'#4e2424')
    for P in ([(146,62),(143,80),(149,98),(142,120),(146,150)],[(156,62),(160,84),(156,104),(166,130),(170,166)]):
        for (a,b),(c,d) in zip(P,P[1:]):
            for q in range(30): u=q/29; R(A,a+(c-a)*u-2,b+(d-b)*u,5,1,'#e8501c'); R(A,a+(c-a)*u-1,b+(d-b)*u,2,1,'#ffd23c')
    R(A,138,58,26,4,'#ffd23c'); R(A,136,61,30,3,'#e8501c')
    for i in range(26): x,y,q=150+r.randint(-22,26),r.randint(4,52),r.randint(6,15); disc(A,x,y,q,'#2a1218'); disc(A,x-2,y+2,q-3,'#4a2024' if y<36 else '#8a3420')
    for x in range(W): h=20+int(9*math.sin(x*.06)+6*math.sin(x*.17+2)); R(A,x,HZ-h,1,h,'#24100f'); R(A,x,HZ-h,1,2,'#5a2418')
    # costillas gigantes
    for f in (-1,1):
        for k in range(3):
            x0=120+f*(74+k*19); 
            C_=[(x0+f*(math.sin(q/90*2.6)*11),HZ+7-q/90*(96-k*20),8*(1-q/90*.82)) for q in range(91)]
            for x,y,w in C_: R(A,round(x-w/2)-1,y-1,round(w)+2,3,'#3a2016')
            for x,y,w in C_: R(A,round(x-w/2),y,round(w),1,'#ecd8a8'); R(A,round(x+w/2)-2,y,2,1,'#b48c58')
    grad(A,['#9a5a32','#7a4228','#5a2e20','#3c1e18'],HZ,H); R(A,0,HZ,W,2,'#d8904c'); R(A,0,HZ+2,W,3,'#8a4c2c')
    for i in range(110): y=r.randint(HZ+6,H-3); k=1+(y-HZ)//80; x=r.randint(-4,W); R(A,x,y,3*k+r.randint(0,6),k,r.choice(['#4a2418','#b06a3a','#6a3822']))
    # circulo de piedras
    for i in range(22):
        a=i*2*math.pi/22; x,y=120+math.cos(a)*102,290+math.sin(a)*70; k=.7+(y-220)/200; disc(A,x,y+2,9*k,'#24120e',5*k); disc(A,x,y,8*k,'#7a6a62',5.4*k); disc(A,x-1,y-1.6*k,6*k,'#a89486',3.4*k)
    # antorchas
    for x in (20,220):
        R(A,x-2,HZ-26,4,40,'#3a2016'); R(A,x-2,HZ-26,1,40,'#8a5a34')
        for q,c_ in ((9,'#e8501c'),(6,'#ff9a2c'),(3,'#fff0a0')): disc(A,x,HZ-32,q*.8,c_,q); 
    for i in range(46): x,y=r.randint(0,W),r.randint(10,H-6); R(A,x,y,1+(y>260),1+(y>260),r.choice(['#ffd23c','#ff7a2c']))
    return A
def astra():
    """observatorio flotando en el espacio"""
    A=np.zeros((H,W,3),np.uint8); r=random.Random(44); grad(A,['#070a1e','#101a42','#223a78','#3a6aa8'],0,HZ)
    yy,xx=np.mgrid[:H,:W]; g=B4[yy%4,xx%4]
    for cx,cy,rx,ry,c1 in ((60,60,80,30,'#3a2a78'),(180,110,90,28,'#1f5a86'),(40,130,70,20,'#4a3a90')): d=1-np.sqrt(((xx-cx)/rx)**2+((yy-cy)/ry)**2); A[(d*1.1>g)&(yy<HZ)]=hx(c1)
    for i in range(150): x,y=r.randint(0,W-1),r.randint(0,HZ-1); R(A,x,y,1,1,r.choice(['#ffffff','#8ff7e0','#c9a8f2','#6a86c8']))
    # planeta grande con aro
    disc(A,190,58,33,'#0c1230'); disc(A,190,58,31,'#6a48a8'); disc(A,186,54,27,'#8a62c8'); disc(A,181,49,19,'#b08ae4')
    for y in (48,60,72): 
        for x in range(150,232): 
            if (x-190)**2+(y-58)**2<30**2: R(A,x,y,1,3,'#7450b4')
    for q in range(400):
        a=q/400*6.283; x,y=190+math.cos(a)*50,58+math.sin(a)*9-math.cos(a)*10
        if not(math.sin(a)<0 and (x-190)**2+(y-58)**2<31**2): R(A,x,y,2,2,'#f2bd45'); R(A,x,y,1,1,'#fff2b4')
    disc(A,40,40,11,'#0c1230'); disc(A,40,40,10,'#46c8d8'); disc(A,38,38,7,'#8ff7e0')
    for x,y,q in ((92,26,4),(24,92,3),(138,120,3),(110,70,2)): R(A,x-q,y,q*2+1,1,'#ffffff'); R(A,x,y-q,1,q*2+1,'#ffffff')
    # columnas con cristal
    for x in (14,226):
        R(A,x-9,HZ-62,18,70,'#0c1230'); R(A,x-7,HZ-62,14,70,'#2c3e80'); R(A,x-7,HZ-62,4,70,'#4a64b4'); R(A,x-11,HZ-66,22,6,'#f2bd45'); R(A,x-11,HZ-66,22,2,'#fff2b4'); R(A,x-11,HZ+2,22,7,'#f2bd45'); R(A,x-11,HZ+7,22,2,'#8a5a1c')
        for q in range(16): w=(q if q<11 else (16-q)*2); R(A,x-w/2,HZ-84+q,w,1,'#a8fff0'); R(A,x-w/2,HZ-84+q,w/2,1,'#ffffff')
    grad(A,['#3a56a4','#26397c','#1a2660','#101842'],HZ,H); R(A,0,HZ,W,2,'#8ff7e0'); R(A,0,HZ+2,W,3,'#46c8d8'); R(A,0,HZ+5,W,1,'#0c1230')
    oct_piso(A,r,'#1a2660')
    for k in range(-7,8):
        for y in range(HZ+8,H): X=120+k*(14+(y-HZ)*.17); R(A,X,y,1,1,'#1a2660') if 0<=X<W else None
    for i in range(90): x,y=r.randint(0,W-1),r.randint(HZ+10,H-2); R(A,x,y,1+(y>300),1+(y>300),r.choice(['#5a7ad0','#8ff7e0','#c9a8f2']))
    aro(A,'#f2bd45','#46c8d8')
    P=[(56,280),(84,250),(118,262),(146,238),(182,268),(162,316),(110,330),(74,312)]
    for a,b in zip(P,P[1:]+[P[2]]):
        for q in range(60): u=q/59; R(A,a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u,1,1,'#46c8d8')
    for x,y in P: R(A,x-3,y,7,1,'#fff2b4'); R(A,x,y-3,1,7,'#fff2b4'); R(A,x-1,y-1,3,3,'#ffffff')
    return A
if __name__=='__main__':
    OUT='/home/claude/titan/juego/a/'; L=[]
    KS=sys.argv[1].split(',') if len(sys.argv)>1 else ('rider','centella','mary')
    for k in KS:
        A=globals()[k](); im=Image.fromarray(A).quantize(64,dither=0).convert('RGB'); im.save(OUT+f'bgtt_{k}.webp',lossless=True,quality=100,method=6); L.append(im)
    # prueba con titan encima
    o=Image.new('RGB',(240*3*3,427*3))
    for n,(k,im) in enumerate(zip(KS,L)): o.paste(im.resize((720,1281),0),(n*720,0))
    o.resize((1440,854),Image.LANCZOS).save('/tmp/v/ar.png')
    import os; print([os.path.getsize(OUT+f'bgtt_{k}.webp')//1024 for k in KS])
