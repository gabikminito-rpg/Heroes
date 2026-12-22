"""jefe final de la Torre Hardcore (piso 30): LA TORRE VIVA. Usa el motor de cap41_60"""
import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','cap41_60'))
from utj import *
from ent import fig,u_,mov,rayitas
PI=[(226,220,240),(160,154,190),(110,102,144),(64,56,96)];TE=[(206,150,255),(138,78,226),(92,46,172),(54,26,112)];ORO=[(255,240,160),(250,196,70),(190,128,34),(110,66,20)];LUZ=((190,60,230),(255,130,240),(255,244,210))
def cono(l,x,y0,y1,w,c=TE,t=0):   # techo de tejas
    l.p([(x-w,y1),(x,y0),(x+w,y1)],c[1]);l.p([(x-w,y1),(x,y0),(x-w*.35,y1)],c[0]);l.p([(x+w*.3,y1),(x,y0),(x+w,y1)],c[2])
    n=max(2,int((y1-y0)/7))
    for i in range(1,n):
        y=y0+(y1-y0)*i/n;q=w*i/n;l.ln([(x-q+1,y),(x,y+2),(x+q-1,y)],c[2] if i%2 else c[3],1)
    l.r(x-w-1,y1,x+w+1,y1+3,ORO[1]);l.r(x-w-1,y1,x+w+1,y1,ORO[0]);l.r(x-w-1,y1+3,x+w+1,y1+3,ORO[2])
def muro(l,xa0,xa1,xb0,xb1,y0,y1,seed=1,luz=0):   # muro de bloques; a=arriba b=abajo
    l.p([(xa0,y0),(xa1,y0),(xb1,y1),(xb0,y1)],PI[1]);w=xa1-xa0;l.p([(xa0,y0),(xa0+w*.2,y0),(xb0+w*.22,y1),(xb0,y1)],PI[0]);l.p([(xa1-w*.24,y0),(xa1,y0),(xb1,y1),(xb1-w*.28,y1)],PI[2])
    R=R_(seed);h=7;y=y0+h;r=0
    while y<y1:
        u=(y-y0)/(y1-y0);a=xa0+(xb0-xa0)*u;b=xa1+(xb1-xa1)*u;l.ln([(a,y),(b,y)],PI[2],1);l.ln([(b-w*.24,y),(b,y)],PI[3],1);x=a+(5 if r%2 else 11)
        while x<b-2:l.ln([(x,y-h+1),(x,y-1)],PI[2] if x<b-w*.24 else PI[3],1);x+=12
        if R.random()<.6:q=R.uniform(a+4,b-12);l.r(q,y-h+2,q+4,y-h+2,PI[0])
        y+=h;r+=1
def almena(l,x0,x1,y,h=9,n=5):   # corona de almenas
    l.r(x0,y,x1,y+h,PI[1]);l.r(x0,y,x0+(x1-x0)*.2,y+h,PI[0]);l.r(x1-(x1-x0)*.24,y,x1,y+h,PI[2]);l.r(x0,y+h-1,x1,y+h,PI[3]);z=(x1-x0+1)/(n*2-1)
    for i in range(n):a=x0+i*2*z;l.r(a,y-6,a+z-1,y+1,PI[0] if i<n//2 else PI[1] if i<n-1 else PI[2]);l.r(a,y-6,a+z-1,y-6,BL if i<n//2 else PI[0])
def puno(l,x,y,d,s=1):   # puño de bloques
    c=PI if d<0 else [PI[1],PI[2],PI[3],(44,38,70)];q=lambda v:v*s
    l.rr(x-q(15),y-q(12),x+q(14),y+q(12),c[1]);l.r(x-q(14),y-q(12),x+q(12),y-q(9),c[0]);l.r(x+q(8),y-q(9),x+q(14),y+q(11),c[2])
    for i in range(4):   # dedos separados
        a=x-q(17)+i*q(8.4);z=a+q(7);y0=y+q(0 if i in(1,2) else 1);y1=y+q(16 if i in(1,2) else 14);l.rr(a-1,y0-1,z+1,y1+1,OL);l.rr(a,y0,z,y1,c[1]);l.r(a+1,y0,z-1,y0+q(3),c[0]);l.r(a,y1-q(4),z,y1-1,c[2])
    l.rr(x-q(4),y-q(9),x+q(4),y-q(3),LUZ[0]);l.r(x-q(2),y-q(8),x+q(2),y-q(4),LUZ[1]);l.px(x,y-q(6),LUZ[2]);l.rr(x-q(17),y-q(19),x+q(16),y-q(12),ORO[1]);l.r(x-q(16),y-q(19),x+q(15),y-q(18),ORO[0]);l.r(x-q(16),y-q(13),x+q(15),y-q(12),ORO[2]);[l.r(x+q(v),y-q(16.6),x+q(v+2),y-q(14.6),ORO[3]) for v in(-12,-1,10)]
def bloque(l,x,y,i,k):   # piedra que vuela
    a=k*.5+i;w=5+i%3;P=[(x+cos(a+q)*w,y+sin(a+q)*w) for q in(.7,2.3,3.9,5.4)];l.p(P,PI[1+i%2]);l.ln([P[2],P[3]],PI[0],1)
def piso(l,x,y,i,k):   # un piso entero de la torre que cae
    l.r(x-17,y-20,x+16,y,PI[1]);l.r(x-17,y-20,x-11,y,PI[0]);l.r(x+9,y-20,x+16,y,PI[2]);l.r(x-20,y-24,x+19,y-19,ORO[1]);l.r(x-20,y-24,x+19,y-23,ORO[0]);l.r(x-19,y-1,x+18,y+2,PI[3])
    for q in(-9,2):l.rr(x+q,y-15,x+q+6,y-5,NG);l.r(x+q+1,y-14,x+q+5,y-6,LUZ[1] if (i+int(k/2))%2 else ORO[0]);l.r(x+q+3,y-14,x+q+3,y-6,NG)
def fut(im,f,dx,j):   # derrumbe: caen pisos completos y truena el suelo
    cae(im,f,piso,[(ZON[i][0],ZON[i][1]) for i in(2,0,3,5,1,7)],19,2.4,190,13,None,3.4,LUZ[1])
    for i,x in enumerate((CX-150,CX-112,CX-180)):
        k=f-34-i*3
        if 0<=k<5:rayoz(im,x,24,GY-4,i*5+int(k/2),LUZ[1],5,16)
    onda(im,CX-140,GY,f-40,LUZ[1],14,90)
@jefe('jt',None,(150,150,190),(CX-22,CX+20),('aplasta',lambda im,f,dx,j:chorro(im,f,bloque,8,CX-52,GY-16,4.5,-4.4,.5,16,.15,3)),('ruge',lambda im,f,dx,j:haz(im,CX-6,GY-32,CX-166,GY-14,f-13,24,LUZ,12)),('ruge',fut),col=(255,130,240),hit=(16,20,38),z=1.25)
def jt(l,s):
    a=s.m;t=s.t*2*pi/36;b=1.2*sin(t);so=getattr(s,'parte',0);k=max(0,1-abs(s.j+4)/7) if s.atk else 0;og=getattr(s,'ojo',1);W_=lambda i:LUZ[1] if (int(s.t/3)+i)%7<5 else LUZ[0]
    if so in(0,1):
        # torretas de los lados
        for d in(1,-1):
            x=CX+d*39;c0=x-9;muro(l,c0,x+9,x-7,x+7,42,80,3+d);l.p([(x-7,80),(x+7,80),(x+(-d)*5,92)],PI[3]);l.rr(x-3,52,x+3,63,NG);l.r(x-2,53,x+2,62,W_(d+2));l.r(x,53,x,62,NG);cono(l,x,14+b*.6,40,13);l.e(x,13+b*.6,2,2,ORO[0])
        # techo grande, bandera y campanario
        l.r(CX-1,-18,CX,4,ORO[2]);l.p([(CX,-18),(CX+17+2*sin(t),-15+1.6*sin(t+1)),(CX+12+2*sin(t),-11+1.4*sin(t+2)),(CX+16+2*sin(t),-6+1.4*sin(t+3)),(CX,-7)],RO[1]);l.p([(CX,-18),(CX+17+2*sin(t),-15+1.6*sin(t+1)),(CX,-14)],RO[2])
        muro(l,CX-17,CX+16,CX-17,CX+16,22,40,5);l.rr(CX-7,24,CX+6,38,NG);l.r(CX-5,25,CX+4,37,(60,20,84));l.e(CX-.5+2*sin(t*1),31,4.6,5,ORO[1]);l.e(CX-2+2*sin(t),29.4,1.8,2,ORO[0]);l.r(CX-6+2*sin(t),35,CX+5+2*sin(t),36,ORO[2]);cono(l,CX-.5,-4,22,24)
        # cuerpo
        muro(l,CX-28,CX+27,CX-36,CX+35,46,113,7);almena(l,CX-33,CX+32,40,9,6)
        # grietas con luz
        for P in([(CX+20,64),(CX+25,72),(CX+21,79),(CX+28,88),(CX+25,95)],[(CX-28,84),(CX-24,91),(CX-30,99),(CX-26,106)],[(CX+2,52),(CX-1,58),(CX+3,64)]):l.ln(P,LUZ[0],3);l.ln(P,LUZ[1] if s.o!=2 else LUZ[2],1)
        # cejas de piedra y ojos
        ojosG(l,CX-25,CX+7,61,s.o if og else 3,17,12);l.p([(CX-29,54),(CX-5,63),(CX-5,59),(CX-27,49)],PI[3]);l.p([(CX+28,54),(CX+4,63),(CX+4,59),(CX+26,49)],PI[3])
        # boca: portón con reja de dientes
        g=11*a;y0=80;l.p([(CX-23,y0+4),(CX-17,y0-2),(CX+16,y0-2),(CX+22,y0+4),(CX+24,113),(CX-25,113)],ORO[2]);l.p([(CX-21,y0+4),(CX-16,y0),(CX+15,y0),(CX+20,y0+4),(CX+21,112),(CX-22,112)],NG)
        if a>.15:l.e(CX-.5,104,16*a+3,9*a+2,LUZ[0]);l.e(CX-.5,105,11*a+2,6*a+1,LUZ[1]);l.e(CX-.5,106,6*a+1,3*a+.6,LUZ[2])
        for i in range(6):x=CX-19+i*6.6;l.p([(x,y0+1),(x+5,y0+1),(x+5,y0+11-g*.6),(x+2.5,y0+17-g*.7),(x,y0+11-g*.6)],BL);l.r(x+4,y0+1,x+5,y0+10-g*.6,CR)
        for i in range(5):x=CX-16+i*6.8;l.p([(x,113),(x+5,113),(x+2.5,101+g*.4)],BL)
        l.r(CX-19,y0+5-g*.3,CX+19,y0+6-g*.3,ORO[1])
        # cimiento de rocas
        for i,(x,r) in enumerate(((-40,7),(-27,8),(-12,7),(4,8),(20,7),(35,8),(45,5))):l.e(CX+x,115,r+1,5.4,PI[2 if i%2 else 3]);l.e(CX+x-1.4,113.6,r-2,3,PI[1 if i%2 else 2])
    if so in(0,2):
        for d in(1,-1):y=(96 if d<0 else 92)+2.4*sin(t+(1.4 if d>0 else 0))-26*k*(d<0);puno(l,CX+d*(64 if d<0 else 62),y,d,1 if d<0 else .9)
# entrada: la torre se arma piso por piso y al final abre los ojos
CORT=[(100,130),(80,100),(52,80),(38,52),(20,38),(-20,20)]   # de abajo hacia arriba
@entrada('jt',tt=51/72,cin=5.6,zm=.42)
def _(G,im,f):
    if f>=57:ruge(G,im,f,57);return
    a=fig(G,parte=1,sq=0,ojo=1 if f>=48 else 0,o=2 if f>=48 else 3,t=f%36,m=.9*u_(f,50,54),dx=((f%2)*2-1)*(50<=f<56));N=np.array(a)
    for i,(y0,y1) in enumerate(CORT):
        t0=2+i*6.4;k=f-t0
        if k<0:continue
        n=N.copy();n[:max(0,OFY+y0)]=0;n[OFY+y1:]=0;u=cl(k/6);y=-(1-u*u)*230;sac=2 if 6<=k<8 else 0;im.alpha_composite(mov(Image.fromarray(n,'RGBA'),0,y+sac))
        yy=OFY+y1;j=k-6
        if j>=0:golpe(im,CX-40+6*i,yy-3,j,1.7,ORO[1]);golpe(im,CX+38-6*i,yy-3,j,1.7,ORO[1]);polvo(im,CX,GY,j,9,(200,190,220),2.6-.2*i)
    if 40<=f<57:   # los puños salen del piso
        k=eo(u_(f,40,47));P=np.array(fig(G,parte=2,sq=0,t=f%36,dy=60*(1-k)-20*sin(pi*u_(f,44,51))));P[GY+3:]=0;im.alpha_composite(Image.fromarray(P,'RGBA'));[polvo(im,CX+x,GY,f-40,7,(200,190,220),1.6) for x in(-64,62)];[golpe(im,CX+x,GY-6,f-51,3,LUZ[1]) for x in(-64,62)]
    golpe(im,CX,GY-56,f-48,5,LUZ[1]);onda(im,CX,GY,f-51,LUZ[1],14,150);rayitas(im,f,LUZ[1],r0=78,r1=104) if 50<=f<57 else None
if __name__=='__main__':
    v=sys.argv[2] if len(sys.argv)>2 else 'idle'
    Q={'idle':[('idle',4),('idle',20),('a1',9),('a1',15),('a1',17),('a2',22)],'ult':[('ult',f) for f in(10,24,30,34,38,42)],'in':[('in',f) for f in(6,12,20,28,36,42,47,50,54,60)]}[v];z=2;x0=CX-104 if v=='in' else 0;w,h=(W-x0)*z,(H-(20 if v!='idle' else 60))*z;C=3 if v!='in' else 5;V=Image.new('RGB',(C*w,-(-len(Q)//C)*h),(140,146,140))
    for i,(m,f) in enumerate(Q):q=cuadro('jt',m,f).crop((x0,H-h//z,W,H)).resize((w,h),0);V.paste(q,(i%C*w,i//C*h),q)
    V.save(sys.argv[1])
