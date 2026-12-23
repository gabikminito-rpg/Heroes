# arenas de Brisa, Aurora y Bridget (mismo formato que arenas.py: 240x427, horizonte en y=172)
from arenas import *
def nube(A,x,y,q,c1,c2,cl=H):
    for dx,dy,k in ((0,0,1),(-q*.8,q*.3,.75),(q*.8,q*.3,.75),(-q*1.4,q*.6,.5),(q*1.4,q*.6,.5)): disc(A,x+dx,y+dy,q*k,c1,cl=cl)
    for dx,dy,k in ((-2,-2,.8),(-q*.8,q*.1,.55),(q*.7,q*.1,.55)): disc(A,x+dx,y+dy,q*k,c2,cl=cl)
def brisa():
    """pista de aterrizaje sobre un mar de nubes, al atardecer, con mangas de viento"""
    A=np.zeros((H,W,3),np.uint8); r=random.Random(7); grad(A,['#3a5ab4','#6a8ce0','#ffb47a','#ffd8a0'],0,HZ)
    disc(A,186,120,30,'#ffe6b0'); disc(A,186,120,24,'#fff4d8')
    for i in range(9): x=r.randint(-10,250); y=r.randint(20,90); nube(A,x,y,r.randint(6,11),'#ffd2b0','#fff0e0')
    for i in range(30): x=i*9-8+r.randint(-3,3); nube(A,x,150+r.randint(-6,6),r.randint(8,13),'#f4c0b8','#fff4ee',cl=HZ)
    # rachas de viento en el cielo
    for x0,y0 in ((20,60),(120,36),(60,110)):
        for u in range(40): R(A,x0+u,y0+math.sin(u*.2)*2,1,1,'#ffffff')
        for a in range(0,300,15): t=math.radians(a); rr=5*(1-a/400); R(A,x0+40+math.sin(t)*rr,y0-rr+math.cos(t)*rr,1,1,'#ffffff')
    # pista: asfalto con lineas, luces y nubes a los lados
    grad(A,['#5a6a8a','#4a5674','#3a4460','#2c3450'],HZ,H)
    for y in range(HZ,H):
        k=(y-HZ)/(H-HZ); hw=26+170*k
        for x in (int(120-hw),int(120+hw)):
            if 0<=x<W: R(A,x,y,2,1,'#f2f4fa')
        if (y-HZ)%int(10+30*k)<int(4+14*k): R(A,120-1-3*k,y,2+6*k,1,'#ffe066')
        A[y,:max(0,int(120-hw-1))]=hx('#c4cde8'); A[y,min(W,int(120+hw+2)):]=hx('#c4cde8')
    yy,xx=np.ogrid[:H,:W]; hwA=26+170*((yy-HZ)/(H-HZ)); edge=(np.abs(xx-120)>hwA+3)
    for i in range(70):
        y=r.randint(HZ+2,H+10); k=(y-HZ)/(H-HZ); hw=26+170*k; side=r.choice((-1,1)); x=120+side*(hw+8+r.uniform(0,60)); q=4+18*k
        m=(((xx-x)/(q*1.3))**2+((yy-y)/q)**2<=1)&edge; A[m]=hx('#a4b0d8'); m2=(((xx-x+1)/(q*1.1))**2+((yy-y+2)/(q*.8))**2<=1)&edge; A[m2]=hx('#eef2ff'); m3=(((xx-x+2)/(q*.6))**2+((yy-y+3)/(q*.4))**2<=1)&edge; A[m3]=hx('#ffffff')
    for k in range(1,9):
        y=HZ+int(k*k*3.4+k*4); hw=26+170*((y-HZ)/(H-HZ))
        for x in (120-hw-4,120+hw+4):
            if 0<=x<W: disc(A,x,y,1+k*.35,'#ffe066'); disc(A,x,y,.6+k*.2,'#ffffff')
    R(A,0,HZ,W,2,'#ffe8c8')
    # mangas de viento
    for x in (16,224):
        R(A,x,HZ-62,2,64,'#d8dce8'); R(A,x+1,HZ-62,1,64,'#8a90a8')
        for s_,col in enumerate(('#ff5a3a','#ffffff','#ff5a3a','#ffffff')):
            d=1 if x<120 else -1; xx=x+2 if d>0 else x-10
            R(A,xx+d*s_*8 if d>0 else xx-s_*8,HZ-62+s_,9,7-s_,col)
    return A
def ovillo():
    """taller de estambre encantado de noche: estantes de madejas, ventana con luna y hilos que cuelgan"""
    A=np.zeros((H,W,3),np.uint8); r=random.Random(11); grad(A,['#2a1a44','#3e2662','#56347e','#6a4290'],0,HZ)
    # ventana redonda con luna
    disc(A,120,70,44,'#24163a'); disc(A,120,70,40,'#c8a0f0'); disc(A,120,70,36,'#1c2c6a'); disc(A,132,58,14,'#fff2d0'); disc(A,138,54,12,'#1c2c6a')
    for i in range(20): R(A,r.randint(90,150),r.randint(40,100),1,1,'#ffffff') if True else None
    for a in range(0,360,45): t=math.radians(a); [R(A,120+math.cos(t)*q,70+math.sin(t)*q,2,2,'#24163a') for q in range(0,37)]
    disc(A,120,70,5,'#24163a')
    # estantes con madejas de colores
    for x0 in (2,170):
        for y0 in (40,84,128):
            R(A,x0,y0+22,68,5,'#7a4a2a'); R(A,x0,y0+22,68,1,'#b07a4c'); R(A,x0,y0+27,68,1,'#2a160a')
            for k in range(5): c=r.choice([('#ff7ab0','#ffc6dc'),('#3ab4a8','#9ae8dc'),('#b07ae8','#e8c8ff'),('#f2bd45','#fff2b4')]); disc(A,x0+7+k*13,y0+14,7,c[0]); disc(A,x0+5+k*13,y0+12,4,c[1])
    # hilos que cuelgan del techo con ovillos
    for x,L,col in ((76,40,'#ff7ab0'),(98,24,'#b07ae8'),(150,34,'#3ab4a8'),(166,18,'#ff7ab0')):
        R(A,x,0,1,L,col); disc(A,x,L+5,5,col); disc(A,x-1,L+4,3,'#ffffff')
    R(A,0,HZ-6,W,6,'#4a2a1a'); R(A,0,HZ-6,W,1,'#8a5a3a')
    # piso de duela con tapete tejido redondo
    grad(A,['#8a5a3a','#74482c','#5e3a22','#46280f'],HZ,H)
    for k in range(14):
        y=HZ+int(k*k*1.3+k*3)
        if y<H: R(A,0,y,W,1,'#3a1e0c')
    for i in range(18): x=r.randint(0,W); y=r.randint(HZ+4,H-4); R(A,x,y,r.randint(6,20),1,'#9a6a46')
    yy,xx=np.ogrid[:H,:W]
    for k,col in enumerate(('#ff7ab0','#ffc6dc','#3ab4a8','#9ae8dc','#b07ae8','#e8c8ff','#ff7ab0')):
        e=((xx-120)/(104-k*13))**2+((yy-300)/(70-k*9))**2; A[e<=1]=hx(col)
    for k in range(7): e=((xx-120)/(104-k*13))**2+((yy-300)/(70-k*9))**2; A[(e<=1)&(e>=.94)]=hx('#5a2a4a')
    # ovillos sueltos en el piso
    for x,y,q,col in ((22,214,9,'#3ab4a8'),(218,236,11,'#ff7ab0'),(14,380,13,'#b07ae8'),(226,392,12,'#f2bd45')): disc(A,x,y,q+1,'#2a160a'); disc(A,x,y,q,col); disc(A,x-q*.3,y-q*.3,q*.45,'#ffffff')
    return A
def brigid():
    """sala de esgrima de marmol: pista iluminada, estandartes lila y ventanales de luna"""
    A=np.zeros((H,W,3),np.uint8); r=random.Random(5); grad(A,['#1a1838','#2a2a58','#3c3c74','#4c4c86'],0,HZ)
    # ventanales en arco con luna
    for x0 in (30,120,210):
        for y in range(20,HZ-20):
            hw=22 if y>48 else int(math.sqrt(max(0,22**2-(48-y)**2)))
            R(A,x0-hw,y,hw*2,1,'#3a3a7a' if (y//6)%2 else '#34346e')
        R(A,x0-1,20,2,HZ-40,'#1a1838'); R(A,x0-22,96,44,2,'#1a1838')
    disc(A,124,54,12,'#f4f0ff',cl=HZ); disc(A,128,50,10,'#3a3a7a',cl=HZ)
    # columnas de marmol
    for x in (74,166):
        R(A,x-9,0,18,HZ,'#d8d4ec'); R(A,x-9,0,4,HZ,'#ffffff'); R(A,x+5,0,4,HZ,'#9a96c0')
        for y in range(4,HZ,12): R(A,x-3,y,1,8,'#b8b2d8')
    # estandartes lila con florete
    for x in (74,166):
        R(A,x-14,10,28,70,'#6e52c8'); R(A,x-14,10,28,3,'#e8dcff'); R(A,x-14,77,28,3,'#e8dcff')
        for k in range(6): R(A,x-14+k*5,80+(k%2)*4,5,4,'#6e52c8')
        R(A,x,22,1,44,'#ffffff'); R(A,x-5,58,11,2,'#ffffff'); disc(A,x,66,2,'#f2bd45')
    R(A,0,HZ-8,W,8,'#8a86b4'); R(A,0,HZ-8,W,2,'#ffffff')
    # piso de marmol a cuadros con la pista de esgrima al centro
    for y in range(HZ,H):
        k=(y-HZ)/(H-HZ); s_=int(10+30*k)
        for x in range(W):
            X=int((x-120)/(1+k*2.4)+1000)
            A[y,x]=hx('#c8c4e4') if ((X//14)+((y-HZ)//max(4,s_//2)))%2 else hx('#a8a4cc')
        hw=40+60*k; R(A,120-hw,y,hw*2,1,'#3a3a6a'); R(A,120-hw,y,2,1,'#ffffff'); R(A,120+hw-2,y,2,1,'#ffffff')
        if abs((y-HZ)-(H-HZ)*.5)<1+2*k: R(A,120-hw,y,hw*2,1,'#ffffff')
    for k in range(1,8):
        y=HZ+int(k*k*4.2+k*5)
        if y<H: hw=40+60*((y-HZ)/(H-HZ)); R(A,120-hw,y,hw*2,1,'#5a5a8e')
    R(A,0,HZ,W,2,'#ffffff')
    return A
if __name__=='__main__':
    OUT='/home/claude/titan/juego/a/'
    for k in sys.argv[1].split(','):
        im=Image.fromarray(globals()[k]()).quantize(64,dither=0).convert('RGB'); im.save(OUT+f'bgtt_{k}.webp',lossless=True,quality=100,method=6); print(k)
