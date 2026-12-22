"""ayudas para los jefes 41 a 60"""
from motorj import *
LV=[(255,244,170),(255,176,60),(240,92,36),(150,36,32)]
CY,MG,VI=(70,230,240),(255,80,180),(150,90,240)
PC=[(255,90,150),(80,200,220),(255,200,70),(130,210,110),(190,120,230),(255,140,70)]
CI=[(170,250,255),(70,220,240),(40,150,190),(24,80,130)]
def bola(c,c2,r=3,cr=.0):return lambda l,x,y,i,k:(l.e(x,y,r+(i%2)*.8+k*cr,r+(i%2)*.8+k*cr,c),l.e(x-r*.3,y-r*.35,r*.4,r*.35,c2))
def esfera(l,x,y,r,c,ry=None):ry=ry or r;l.e(x+r*.04,y+ry*.03,r,ry,c[2]);l.e(x-r*.05,y-ry*.06,r*.93,ry*.92,c[1]);l.e(x-r*.34,y-ry*.4,r*.42,ry*.34,c[0])
def curva(P,n=20):   # pasa por todos los puntos
    P=[P[0]]+list(P)+[P[-1]];O=[];m=len(P)-3
    for i in range(n+1):
        u=min(m-1e-6,i/n*m);j=int(u);t=u-j;a,b,c,d=P[j:j+4];O.append(tuple(.5*((2*b[q])+(-a[q]+c[q])*t+(2*a[q]-5*b[q]+4*c[q]-d[q])*t*t+(-a[q]+3*b[q]-3*c[q]+d[q])*t**3) for q in(0,1)))
    return O
def tent(l,P,w0,w1,c,vent=None,n=26):   # tentaculo o cola gruesa que se adelgaza
    Q=curva(P,n);z=len(Q)
    for k,(ox,oy,q) in enumerate(((.8,.8,c[2]),(-.3,-.4,c[1]))):
        for i,(x,y) in enumerate(Q):r=w0+(w1-w0)*i/(z-1);l.e(x+ox*r*.2,y+oy*r*.2,r*(1 if k==0 else .84),r*(1 if k==0 else .84),q)
    for i,(x,y) in enumerate(Q):
        r=w0+(w1-w0)*i/(z-1)
        if i%2==0:l.e(x-r*.35,y-r*.4,r*.3,r*.26,c[0])
        if vent and i%3==1 and r>2.2:
            a=Q[min(z-1,i+1)];b=Q[max(0,i-1)];d=max(.1,math.hypot(a[0]-b[0],a[1]-b[1]));nx,ny=(a[1]-b[1])/d,-(a[0]-b[0])/d;l.e(x-nx*r*.5,y-ny*r*.5,r*.34,r*.34,vent)
    return Q
def estr(l,x,y,r,c,t=-1.57,k=.45,n=5):l.p([(x+cos(t+i*pi/n)*(r if i%2==0 else r*k),y+sin(t+i*pi/n)*(r if i%2==0 else r*k)) for i in range(n*2)],c)
def flor(l,x,y,r,c,c2=(255,214,90),n=6,t=0):[l.e(x+cos(t+i*2*pi/n)*r*.6,y+sin(t+i*2*pi/n)*r*.6,r*.48,r*.48,c) for i in range(n)];l.e(x-r*.2,y-r*.2,r*.4,r*.4,tuple(min(255,int(v*.6+102)) for v in c));l.e(x,y,r*.34,r*.34,c2)
_F="""A 010 101 111 101 101|B 110 101 110 101 110|C 011 100 100 100 011|D 110 101 101 101 110|E 111 100 110 100 111|G 011 100 101 101 011|I 111 010 010 010 111|K 101 101 110 101 101|L 100 100 100 100 111|M 10001 11011 10101 10001 10001|N 1001 1101 1011 1001 1001|O 010 101 101 101 010|R 110 101 110 101 101|S 011 100 010 001 110|T 111 010 010 010 010|U 101 101 101 101 111|V 101 101 101 101 010"""
FT={q.split(' ')[0]:q.split(' ')[1:] for q in _F.split('|')}
def txc(l,x,y,s,c,z=1):
    w=sum((len(FT[h][0])+1)*z if h in FT else 2*z for h in s)-z;x-=w/2
    for h in s:
        if h not in FT:x+=2*z;continue
        [[l.r(x+i*z,y+j*z,x+i*z+z-1,y+j*z+z-1,c) for i,v in enumerate(r) if v=='1'] for j,r in enumerate(FT[h])];x+=(len(FT[h][0])+1)*z
def arcoG(l,x,y,r0,r1,a0,a1,c,k=1):   # tajo en media luna
    n=14;P=[(x+cos(a0+(a1-a0)*i/n)*r1,y+sin(a0+(a1-a0)*i/n)*r1*k) for i in range(n+1)];Q=[(x+cos(a0+(a1-a0)*i/n)*(r1-(r1-r0)*sin(pi*i/n)),y+sin(a0+(a1-a0)*i/n)*(r1-(r1-r0)*sin(pi*i/n))*k) for i in range(n+1)];l.p(P+Q[::-1],c)
def det(im,dib,c=OL):l=L();dib(l);im.alpha_composite(orilla(l.i,c))   # dibuja con orilla
def atras(im,dib,c=OL):   # lo mismo, pero detras de lo ya dibujado
    l=L();dib(l);b=orilla(l.i,c);b.alpha_composite(im);im.paste(b,(0,0))
