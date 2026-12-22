"""ayudas nuevas para los fondos 41 a 60"""
from fe import *
FT={'A':'757755','B':'','C':'','D':''}
_F="""A 010 101 111 101 101|B 110 101 110 101 110|C 011 100 100 100 011|D 110 101 101 101 110|E 111 100 110 100 111|F 111 100 110 100 100|G 011 100 101 101 011|H 101 101 111 101 101|I 111 010 010 010 111|J 001 001 001 101 010|K 101 101 110 101 101|L 100 100 100 100 111|M 10001 11011 10101 10001 10001|N 1001 1101 1011 1001 1001|O 010 101 101 101 010|P 110 101 110 100 100|Q 010 101 101 111 011|R 110 101 110 101 101|S 011 100 010 001 110|T 111 010 010 010 010|U 101 101 101 101 111|V 101 101 101 101 010|W 10001 10001 10101 11011 10001|X 101 101 010 101 101|Y 101 101 010 010 010|Z 111 001 010 100 111|0 111 101 101 101 111|1 010 110 010 010 111|2 110 001 010 100 111|3 110 001 010 001 110|4 101 101 111 001 001|5 111 100 110 001 110|6 011 100 110 101 010|7 111 001 010 010 010|8 010 101 010 101 010|9 010 101 011 001 110|! 010 010 010 000 010|$ 011 110 010 011 110|- 000 000 111 000 000"""
FT={q.split(' ')[0]:q.split(' ')[1:] for q in _F.split('|')}
def txt(l,x,y,s,c,z=1,esp=1):   # letrerito 3x5
    for ch in s:
        if ch in FT:
            for j,row in enumerate(FT[ch]):
                for i,v in enumerate(row):
                    if v=='1':l.r(x+i*z,y+j*z,x+i*z+z-1,y+j*z+z-1,c)
        x+=(len(FT[ch][0])+esp)*z if ch in FT else 2*z
def tw(s,z=1,esp=1):return sum((len(FT[ch][0])+esp)*z if ch in FT else 2*z for ch in s)-esp*z
def txc(l,x,y,s,c,z=1,esp=1):txt(l,x-tw(s,z,esp)/2,y,s,c,z,esp)
_B=np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])/16
def halo(f,x,y,rx,ry,c,k=.5,y1=None):   # brillo en 3 escalones con trama
    yy,xx=np.mgrid[0:H,0:W];d=(((xx-x)/rx)**2+((yy-y)/ry)**2)**.5;v=np.clip(1-d,0,1)*3+_B[yy%4,xx%4]*.9-.45;q=np.clip(np.round(v),0,3)/3*k
    if y1 is not None:q[y1:]=0
    f.a=(f.a*(1-q[...,None])+np.array(c)*q[...,None]).astype(np.uint8)
def haz(f,x0,w0,x1,w1,y0,y1,c,k=.3,tr=1):   # rayo de luz de arriba a abajo
    yy,xx=np.mgrid[0:H,0:W];u=(yy-y0)/(y1-y0);cx=x0+(x1-x0)*u;w=w0+(w1-w0)*u;m=(yy>=y0)&(yy<y1)&(abs(xx-cx)<w)
    if tr:m&=((xx+yy)%2==0)|(abs(xx-cx)<w*.6)
    f.a[m]=(f.a[m]*(1-k)+np.array(c)*k).astype(np.uint8)
def picado(f,y,cs,w=17,h=15,caida=5,seed=1,hilo=(70,54,64),k=1):   # papel picado
    n=-(-W//w)+1;R=random.Random(seed)
    for i in range(n):
        x=i*w-5;c=cs[i%len(cs)];yy=y+caida*sin(pi*((i%4)+.5)/4);l=C();l.r(x,yy,x+w-3,yy+h,c)
        for q in range(5):l.p([(x+q*3,yy+h),(x+q*3+2,yy+h),(x+q*3+1,yy+h+3)],c)
        a=np.array(l.i);m=lambda X,Y:a.__setitem__((slice(max(0,round(Y)),max(0,round(Y)+1)),slice(max(0,round(X)),max(0,round(X)+1))),0)
        cx=x+(w-3)/2;t=(i+seed)%3
        P=[(0,3),(-3,3),(3,3),(-5,6),(5,6),(0,7),(-2,9),(2,9),(-5,11),(5,11),(0,12)] if t==0 else [(-3,4),(3,4),(-2,4),(2,4),(-3,5),(3,5),(0,7),(-3,9),(-1,9),(1,9),(3,9),(-5,3),(5,3),(-5,12),(5,12)] if t==1 else [(0,2),(-1,4),(1,4),(-2,6),(2,6),(-1,8),(1,8),(0,10),(-5,5),(5,5),(-5,9),(5,9),(-4,12),(4,12)]
        [m(cx+u,yy+v) for u,v in P];l.i=Image.fromarray(a,'RGBA');f.pon(l,None,(2,2,.82));f.r(x-2,yy,x+w,yy,hilo)
def estrellas(f,n,y1,cs=((236,240,255),(170,186,226)),seed=6,y0=0):
    R=random.Random(seed)
    for _ in range(n):x,y=R.randint(0,W-1),R.randint(y0,y1);f.a[y,x]=R.choice(cs)
def burbujas(f,P,c=(196,240,250)):
    for x,y,r in P:l=C();l.aro(x,y,r,1,c);l.px(x-r*.4,y-r*.4,(255,255,255));f.pon(l,None,None)
def pez(l,x,y,s,c,d=1):l.e(x,y,5*s,3*s,c);l.p([(x+d*4*s,y),(x+d*8*s,y-3*s),(x+d*8*s,y+3*s)],dk(c,.8));l.px(x-d*3*s,y-s*.6,OUT);l.ln([(x-2*s,y-2*s),(x+2*s,y-2*s)],lt(c,.4))
def grietas(f,n,c,seed=4,y0=HY+20,k=1,largo=26,cs2=None):
    R=random.Random(seed);l=C()
    for _ in range(n):
        x,y=R.randint(10,230),R.randint(y0,H-12);t=(y-112)/(H-112);P=[(x,y)];a=R.uniform(0,6.28)
        for q in range(4):a+=R.uniform(-.8,.8);x+=cos(a)*largo*t*.5;y+=sin(a)*largo*t*.28;P.append((x,max(HY+4,y)))
        l.ln(P,c,2 if t>.55 and cs2 else 1)
        if cs2:l.ln(P,cs2,1)
    f.pon(l,None,None)
