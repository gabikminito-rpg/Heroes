"""ajustes de limpieza por heroina para motor2 (se suman a reglas.py)"""
import numpy as np
from reglas import *
LIM={}
# cuadros de paso (barridos por el movimiento): se usa el cuadro vecino, que si esta nitido
CAM={}
CAM['garra']=dict(A={2:1,3:4,20:21},S={24:23,47:46,48:49},U={22:21,36:35})
LIM['mary']=dict(tela=(0,))
LIM['susanoa']=dict(tela=(0,))
LIM['tama']=dict(casco=lambda f:1,cprop=1.2)
def kprop(f,p):   # manga cafe de Kiko: es traje, no arco
    if f.k=='A' and (f.j<4 or f.j>13):p=p&~(f.b(17.5,f.ych-1.8,25.6,f.ych+3)&(f.L<.45))
    return p
LIM['kiko']=dict(casco=lambda f:f.k=='I' or f.k=='S' and (f.j<3 or f.j>31),prop2=kprop,ropa=lambda f:REG['kiko']['ropa'](f)|(f.k=='A' and (f.j<4 or f.j>13))*(f.b(17.5,f.ych-1.8,25.6,f.ych+3)&f.on&(f.L<.45)))
LIM['yuzu']=dict(casco=lambda f:1,prop2=lambda f,p:p&False if de(f,'S',3,29) else p)
LIM['pip']=dict(casco=lambda f:f.k=='I' or f.k=='A' and (f.j<3 or f.j>33) or f.k=='S' and (f.j<2 or f.j>31))
nb=lambda f:de(f,'A',8,11)*(f.gri(.32,0,.36)&f.b(9,8,21,f.ych+1))
LIM['nori']=dict(cprop=1.6,propcab=lambda f:f.k=='A' and 7<=f.j<=11 or f.k=='S' and 16<=f.j<=25,prop2=lambda f,p:p&((f.X>20)|(f.Y<f.ych)) if de(f,'A',12,24) else p&~nb(f),ropa=lambda f:REG['nori']['ropa'](f)|nb(f),frenteA=lambda f,q:(q['ropa']|q['lin'])&nb(f)&f.A_)
LIM['mika']=dict(frenteA=lambda f,q:(q['ropa']|q['lin'])&((f.X<8.6)|(f.X>19.6))&(Y(f)<1)&(f.k=='S' and 5<=f.j<=31),
 fx=lambda f:(f.on&(f.X>24.2) if de(f,'A',1,2) else f.col(34,62,.25,1,.8)&(f.k=='S') if de(f,'S',28,31) else REG['mika']['fx'](f)))
for q in ('lana','brisa','astra','garra','ovillo','brigid'):LIM.setdefault(q,{})
LIM['astra'].update(r1=7,r2=5)
from espada import espada
from motor2 import casco,ero,K
from motor import cc,dil,el
import cv2
def poli(f,P):
    m=np.zeros(f.on.shape,np.uint8);cv2.fillPoly(m,[np.array([[x*f.u+0+Gx(f),y*f.uv+Gy(f)] for x,y in P],np.int32)],1);return m>0
Gx=lambda f:90+f.R['o'][0]+f.dx
Gy=lambda f:90+f.R['o'][1]+f.dy
def tramo(f,x0,y0,x1,y1,w):
    dx,dy=x1-x0,y1-y0;t=np.clip(((f.X-x0)*dx+(f.Y-y0)*dy)/(dx*dx+dy*dy),0,1);return np.hypot(f.X-x0-t*dx,f.Y-y0-t*dy)<=w
# ---- Bridget: espada completa, careta entera, sin las cruces blancas del cuerno
def careta2(f):
    from motor import cc,el
    if not hasattr(f,'_ca'):
        m=f.on&(f.L<.42)&(f.s<.55)&(Y(f)>.5)&(Y(f)<15)&~((f.X<8)&(f.k!='A')&(f.k!='U'));m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,el(4))>0;m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,el(6))>0;f._ca=cc(m,150)[0]
    return f._ca
CAM['brigid']=dict(A={7:6,8:10,9:10},S={7:6,8:10,9:10,29:28,30:33,31:33,32:33,48:47,49:50,51:52,57:56,61:60,63:62,64:66,65:66},U={5:4,8:9,19:18,20:23,21:23,22:23,24:23,25:26})
def brcar(f):
    m=careta2(f);r=f.k=='I' or f.k=='A' and f.j<7 or f.k=='S' and (f.j<6 or 24<=f.j<=28 or f.j>65) or f.k=='U' and f.j<21
    return m&(f.X>18.5) if r else m&(f.X>13) if f.k=='S' else m
def brfx(f):
    b=REG['brigid']['fx'](f)
    return b&~f.b(7,f.ych+.6,21.4,f.ych+10) if de(f,'U',26,71) else b
LIM['brigid']=dict(quita=(5,),enc=lambda f:espada(f,.8,2.3),prop=brcar,fx=brfx,limpia=lambda f:f.b(8,f.ych,21,f.ych+13),sinlin=1,propcab=lambda f:1,
 ropa2=lambda f:f.on&(f.s<.3)&(f.L>.3)&((Y(f)>12.6)&(f.k!='A' or f.j<7)|f.b(1.5,f.ych-1,10,f.ych+4)&bool(de(f,'U',30,71)))&~espada(f,.8,2.3)&~brcar(f))
# ---- Rider
def seg(f,x0,y0,x1,y1,w):
    dx,dy=x1-x0,y1-y0;t=np.clip(((f.X-x0)*dx+(f.Y-y0)*dy)/(dx*dx+dy*dy),0,1);return np.hypot(f.X-x0-t*dx,f.Y-y0-t*dy)<=w
RB={5:[(1.2,19.8,7,23.4),(23.4,30.8,29.6,33.6)],6:[(2.2,21.8,9,25),(23.4,30.4,31,33)],7:[(2.4,22.2,9,25.2),(23,29.8,31,32.6)],8:[(2.6,22.6,9,25.2),(22.6,29.2,31,32.4)],14:[(1.4,21.2,7.5,24)],15:[(-1.4,16.8,11.6,24.6)]}
for j in range(9,14):RB[j]=[(3,23.2,9.4,25.4),(23.4,29.8,31,32.2)]
def sable(f):   # la katana es sable + tsuba + mano: no es efecto
    if de(f,'U',17,28):
        q=f.b(-30,11.6,-3.6,19.6)&f.on&~((f.s>.55)&(f.v>.6)&((f.h>335)|(f.h<22)))&(f.al>200)
        return q&(np.abs(f.Y-15.4-(f.X+12)*.12)<(3.6 if True else 0))
    if de(f,'U',8,12):return f.on&(f.X>22.6)&(Y(f)>-7)&(np.abs(f.Y-23.5+(f.X-22)*.3)<3.4)&~((f.s>.5)&(f.v>.6)&((f.h>335)|(f.h<22)))
    if de(f,'U',13,13):return seg(f,10,27.6,47,25.4,1.1)&f.on
    m=espada(f,1.1 if de(f,'U',57,62) else 1.0)
    if f.k=='B' and f.j in RB:
        for q in RB[f.j]:m=m|seg(f,*q,1.2)&f.on
    return m
def rfx(f):
    r=((f.h>335)|(f.h<22))&(f.s>.45)&(f.v>.55)&(f.al>0);t=f.b(5,f.ych-1,23,f.ych+11)
    if de(f,'U',9,31):r&=~t|(f.v>.84)
    if de(f,'A',8,12) or de(f,'A',18,22):return cc(f.gri(.2,.8),16*f.c*f.c)[0]
    if de(f,'U',9,27):return (r|f.gri(.24,.86)&(Y(f)>2)&(Y(f)<12)&~f.b(10,f.ych-1,21.6,f.ych+5.6)|glo(f)|(f.al>0)&(Y(f)>5)&de(f,'U',15,18))&~sable(f)
    if de(f,'U',28,31):return r&(f.v>.84)&~f.A_&~f.b(-9,10,25,f.ych+16)|r&(np.abs(f.X-15)>17)|glo(f)
    if de(f,'U',32,58):return (r&(np.abs(f.X-15)>17)|glo(f))
    if de(f,'B',16,18):return f.gri(.35,.7)&(np.abs(f.X-14)>7)|f.col(150,215,.1)
    if de(f,'B',25,26):return ((f.h>335)|(f.h<80))&(f.s>.45)&f.on&(f.X>19)&((f.v>.5)|(f.X>24))
    if de(f,'B',27,35):return f.on&((f.h>335)|(f.h<80))&(f.s>.5)&((np.abs(f.X-15)>8.4)|(f.Y<1))
    return cero(f)
TR['rider','U']=(.2,.9)
CAM['rider']=dict(A={9:10},U={55:54,56:57})
LIM['rider']=dict(cara={'B':{j:30 for j in range(31,36)}},enc=sable,prop=cero,propcab=lambda f:1,isla=14,fx=rfx,fxatras=lambda f:~f.A_&(Y(f)<-1)&(f.k in 'UA'),
 ropa=lambda f:REG['rider']['ropa'](f)|(f.gri(.3,.4)|f.col(335,20,.3,1,.2))&(Y(f)>-.5))
# ---- Rin: guitarra
GR={0:([(1,6,11.5,13)],[(13.5,12.6),(17,13),(20,12.2),(23,16.6),(27,20.2),(21,21.8),(19.5,27.6),(15.6,22),(13.2,17)]),1:([(4,4,14.5,14.5)],[(14.6,14),(18,13),(21,12.4),(23,17),(27.4,23),(21,23),(19.6,28),(16,23)]),
 2:([(14,2,18,16)],[(17,16),(20.4,15.4),(23,17),(23.4,22),(27,26.8),(20,25.6),(16.4,30.6),(16.6,24)]),17:([(17.4,3,18.2,18)],[(16,20),(20,19.4),(22.4,20),(21.4,30.6),(18,27),(10.6,29.4),(15,24)]),
 18:([(13.6,3.4,18.6,17.4)],[(17.6,16.8),(20.4,14.2),(23,16.6),(25,22),(27.6,26.6),(20.6,25.4),(18,29.6),(17.6,22)]),19:([(6.4,3.4,14.4,15)],[(15.6,14.6),(18.6,12.4),(21.4,18),(26.4,22.8),(18.8,23.4),(17.4,30),(15,24)]),
 20:([(4,5.4,14,14)],[(15,14.4),(17.6,11),(20,15.4),(26.4,19.6),(20,21),(18,27.4),(14.8,20)]),21:([(2,6.2,12.6,12.4)],[(14.2,9.4),(18.4,12),(22.6,12),(27,14.6),(22.4,18.6),(21,25),(15.8,18),(14.4,13.4)]),
 22:([(2,8,12.6,12.6)],[(13.4,8.8),(18,11.6),(22.4,12),(26.4,13.4),(22.4,17.4),(21.4,24),(15.6,17.6),(14.2,13)]),23:([(1,9.6,12.6,13)],[(13.2,8.8),(17.4,11),(21.6,11.6),(26,13.2),(22.4,17),(21.8,23.6),(15.4,17.4),(14,13)])}
GS={4:[(9.5,27.3),(10.1,25.5),(12.4,24.6),(15.1,24.2),(17.8,23),(19.8,21.4),(21.9,21.2),(22.1,22.7),(20.8,24.7),(21,26.7),(22.2,28.8),(23.7,28.7),(23.9,30.4),(21.8,31.2),(19.6,32.2),(17.9,33.9),(15.4,35.2),(12.9,34.5),(10.9,31.8),(9.7,29)],13:[(11.1,25),(11.9,24),(13,23.4),(14.3,23.5),(15,25.2),(16.4,27.7),(18.2,27.9),(19.2,29.4),(21.4,29.6),(22,27.7),(21.1,25.6),(19.9,25.2),(19.2,24.3),(18,23.2),(18.8,22),(20.8,20),(22.6,19.7),(22.9,20.6),(22.4,22.2),(22.6,23),(23.2,25.2),(24.2,26.8),(25.8,26.8),(25.7,28.1),(24.3,29.1),(21.4,29.8),(19.7,31.7),(17.5,33.2),(15.1,33.3),(13.4,32),(12.1,29.7),(11.1,27.1)],
 26:[(8.9,26.7),(9.4,25),(10.7,24.1),(11.9,24),(11.9,25.4),(12.1,27.3),(13.6,27.8),(13.6,29.5),(15.2,30.3),(17.1,30.1),(17.5,28.6),(16.4,26.7),(16,24.5),(17,22.7),(20.2,21.2),(21.9,21.4),(21.8,22.5),(20.3,23.9),(20.6,25.4),(21,27),(21.6,28.7),(23,28.9),(22.9,30.1),(21.2,30.6),(18.4,31.1),(16.6,33),(14.7,34.3),(12.6,34.1),(10.6,32.1),(9.1,28.9)],
 28:[(6.9,25.4),(7.3,23.2),(9,22.1),(11,22.2),(10.3,25.4),(9.8,27.6),(10,29.5),(11.6,30.3),(12.9,29.8),(13.1,27.9),(13.8,25.4),(14,23.8),(17.2,22.4),(20.4,22),(21.5,22.9),(19.2,24.2),(19,25.1),(20.9,26),(19.2,27.6),(19.8,29.6),(21.5,29.9),(20.4,31.2),(14.7,31.6),(11,32.8),(8.6,31.9),(7.3,28.9)],
 3:[(7.5,26.7),(7.8,24.9),(9.1,23.8),(10.8,24.4),(12.9,25.1),(13.8,25.8),(15.4,26.4),(16.4,25.5),(16,23.9),(15.6,22.6),(18.4,20.6),(20.6,20.3),(20.5,21.4),(19,23.3),(18.7,24.5),(20.2,27.7),(21.8,27.7),(21.6,29.1),(19.3,29.7),(16.8,30.6),(14.6,32.2),(12.6,33.3),(10.9,32.8),(9.3,31.2),(8,28.9)]}
GP=[(5.2,23.1),(6,22.2),(10.8,22.5),(12.8,23.4),(14.5,25.9),(14.8,27.2),(16.3,28.6),(17.6,27.2),(16.6,25.6),(15.8,24.3),(17.6,21.2),(20.4,20.6),(21,23.3),(20.4,25),(20.8,27.2),(22.7,28.6),(21.4,30),(17,30.2),(15,31.6),(13,34),(10.3,33.8),(11.5,29.9),(11.2,27.7),(8.6,25.3),(5.8,24.4)]
GD={4:(1.2,1.4,19.1,25.2),5:(0,0,16.3,27),6:(-.2,-.2,15.2,27.1),7:(-.3,-.4,15.6,26.7),8:(-.7,-.8,16.5,25.2),9:(-1.1,-.9,16.8,24.2),10:(-1.5,-.8,16.7,23.5),11:(-1.7,-.9,16.2,23.8),12:(-2.3,-.9,15.1,25),13:(-2.5,-.7,13.9,26.5),14:(-2.9,-.6,13.3,26.7),15:(-2.5,.4,14,26.5)}
def guitA(f):   # guitarra negra del ataque, cuadros 4 a 15
    dx,dy,hx,hy=GD[f.j];m=poli(f,[(x+dx,y+dy) for x,y in GP])|seg(f,16.6+dx,25.4+dy,30+dx,21.2+dy,1.5)|f.e(31.4+dx,20.6+dy,4,3.4)|(f.X>25.5)&(f.Y>9)&(f.Y<21)&~f.A_
    sx=12.4+min(0,dx*.35);br=seg(f,sx,20.2,sx+1,23.4,1.9)|seg(f,sx+1,23.4,hx,hy,1.7)|f.e(hx,hy,1.7,1.7)
    return m&f.on&~br&~(f.piel&~(f.X>27+dx))
CAM['rin']=dict(A={3:4,16:15})
def guit2(f):
    if f.k=='A' and f.j in GD:return guitA(f)
    if f.k=='A' and f.j in GR:
        T_,P=GR[f.j];m=poli(f,P)&f.on&(f.L<.62)&(f.s<.5)
        for t in T_:m|=tramo(f,*t,1.5)&f.on&(f.s<.45)
        return m&~f.col(8,40,.1,.52,.74)
    if de(f,'B',5,35):
        o=0 if f.j>26 else 0;np_=f.on&~f.col(8,40,.1,.52,.74)
        if f.j<27:return guit(f)
        np_&=~((f.Y>31.4)&(f.X<19)&((f.L>.5)|(f.s>.5)&(f.v>.48)))
        return np_&(poli(f,[(10,33.6),(13,28),(20,25),(22.4,20.6),(24.6,22),(29,26.4),(29,28.4),(26,33),(22,36.6),(15,36.4)])|tramo(f,17,31,36.6,13,1.6)|f.e(35,14,3.4,3.4))
    if de(f,'S',3,28):
        cab=f.on&(f.X>(30.4 if f.j==3 else 32))&(f.Y>12)&(f.Y<24)
        if 4<=f.j<=10:
            d={4:(0,0),5:(0,.1),6:(.6,.9),7:(1,.9),8:(1,.7),9:(.8,.7),10:(.8,.5)}[f.j]
            return guit(f)&(f.X>20)|cab|poli(f,[(x+d[0],y+d[1]) for x,y in GS[4]])&f.on
        q=GS[3 if f.j==3 else 26 if f.j in(26,27) else 28 if f.j==28 else 13];d=(-.3,-.5) if f.j in(11,12) else (-.2,-.1)
        m=poli(f,[(x+d[0],y+d[1]) for x,y in q] if 11<=f.j<=25 else q)&f.on;from motor import banda
        return m|cab|f.on&~f.piel&(tramo(f,18.6,26.7,37.6,25.8,1.9) if f.j==28 else banda(f,18,6,41,-3.6,2)&(f.X>21.6)&~f.A_)
    return cero(f)
LIM['rin']=dict(prop=guit2,propcab=lambda f:f.k in 'AS')
# ---- Lienza: libreta y pincel por linea; las trenzas quedan dentro de la capucha
PIN={}
def _p(k,a,b,L,w=1.5,todo=0):
    for j in range(a,b+1):PIN[k,j]=(L,w,todo)
_p('A',5,7,[(0,32),(1.8,27)]);_p('A',8,10,[(-4.6,18.5),(5,25)]);_p('A',11,19,[(-3.4,11.6),(3.4,27.4)]);_p('A',20,22,[(-7,18),(5,29)],1.7);_p('A',23,23,[(-5,33),(5.4,29)])
_p('A',26,27,[(22.6,19.6),(36,29.6)],1.8);_p('A',28,29,[(25.4,19),(33.5,16.6),(38.4,17.4)],1.9);_p('A',30,31,[(28,16.6),(39.6,10.6)],1.9);_p('A',32,35,[(24.4,17),(34.6,9)],1.9);_p('A',36,41,[(23.6,17.4),(33.6,7.4)],1.9);_p('A',42,57,[(24.6,17),(33.6,8)],1.9)
_p('S',0,1,[(4.4,17.4),(5.4,31.6)]);_p('S',2,2,[(4.8,17),(2.8,30.6)]);_p('S',3,3,[(5.7,17),(-1.8,30)]);_p('S',4,4,[(6.8,18),(-4.4,26.4)]);_p('S',5,5,[(6,17.4),(-8,20)]);_p('S',6,6,[(11.6,17.8),(-4.6,24.4)]);_p('S',7,7,[(9,20),(-7,27.6)]);_p('S',8,8,[(8.8,20.4),(-2.6,31.4)]);_p('S',9,9,[(15,20.4),(19.4,33)]);_p('S',10,10,[(16.4,20),(31,29)])
_p('U',6,6,[(20.6,9),(25.4,4.4)],1.1);_p('U',8,8,[(3.8,1.6),(5.8,9)],.9);_p('U',9,9,[(2.6,16.6),(-6,11)],1.1);_p('U',10,10,[(4,25),(-4,24)],1.1);_p('U',11,11,[(9.6,29.4),(4.4,33)],1.1);_p('U',15,15,[(1.6,17.6),(-4.6,13.4)],1.1);_p('U',16,16,[(1,19),(-10,17)],1.7,1);_p('U',17,17,[(3.4,14.4),(-6,10)],1.2,1);_p('U',18,21,[(3.4,14.9),(-6.2,10.9)],1.2,1);_p('U',22,23,[(4,15.6),(-6.6,12)],1.2,1);_p('U',24,24,[(8,17),(-7.6,15)],1.2,1);_p('U',25,25,[(5,20),(-6.6,21)],1.3,1)
def lpin(f):
    if f.k=='I':return (f.col(330,50,.22,.8,.12,.78)|f.gri(.3,.5))&(f.X>22.4)&(f.Y>10)&(Y(f)<2.6)
    q=PIN.get((f.k,f.j))
    if q is None:return cero(f)
    L,w,todo=q;m=cero(f)
    for p,r in zip(L,L[1:]):m|=tramo(f,*p,*r,w)
    if todo:return m&f.on&~f.col(235,300,.3)
    amar=f.col(12,58,.24,1,.6)&~((f.h<20)&(f.s>.45));return m&f.on&~amar&~f.col(300,345,.62,1,.72)&~f.col(150,215,.3,1,.4)
def lfx(f):
    from motor import dil,cc
    b=REG['lienza']['fx'](f)
    if f.k=='U':
        if not 2<=f.j<=33:return cero(f)
        cu=f.on&(f.v>.42)&((f.h<70)&(f.s>.12)|(f.s<.16))&(np.hypot(f.X-14,(f.Y-20)*.8)<19);cu=cc(cu,60)[0]
        falda=f.b(5,f.ych+8,25,f.ych+17);osc=f.on&(f.L<.12)&~f.col(245,300,.5,1,.16);mo=f.col(245,300,.42,1,.13)&~(falda&(f.v<.3))
        osc&=~dil(cu,int(f.u*1.5))
        return (mo|cc(osc,12)[0])&~((np.abs(f.X-14.6)<6)&(Y(f)>7.6)&(Y(f)<13.6)&(f.s<.5)&(f.v<.4))&~((Y(f)>12.8)&(np.abs(f.X-15)<11)&~f.col(245,300,.5,1,.2))
    if de(f,'A',26,64):b|=f.on&(Y(f)>14)&(f.s>.45)&(f.v>.6)&~((f.h>345)|(f.h<20))
    if de(f,'A',34,64):b|=f.on&(f.L<.22)&dil(cc(b&(f.L>.25),90)[0],int(f.u*1.7))&(Y(f)>5.6)
    if de(f,'A',36,64):return (b|f.on&((f.X>24.6)|(f.X<2.4)))&~lpin(f)
    if de(f,'S',25,32):return b|f.col(60,335,.16,1,.4)&(f.X>14)
    return b
def lrel(f):
    from motor import el
    if de(f,'A',34,64) or de(f,'U',4,29) or de(f,'S',25,30):return cv2.morphologyEx(f.fxm.astype(np.uint8),cv2.MORPH_CLOSE,el(int(f.u*4)))>0
    return cero(f)
def lpel(f):
    top=f.col(26,56,.24,1,.45)&(Y(f)<(-.9 if de(f,'A',26,64) else -.2))&(f.X>6)&(f.X<23);izq=der=9
    lad=f.col(14,56,.28,.62,.5)
    if f.k=='S':
        izq=-99 if f.j<8 else 1.5 if f.j<12 else 8;der=9 if f.j<8 else 1 if f.j<12 else -1 if f.j<25 else 5
        lad=f.col(14,56,.28,1,.5)
    elif f.k=='A':izq=der=4 if f.j<23 else 5
    elif f.k=='U':izq=-99 if 8<=f.j<=17 else 3.6;der=3.6;lad&=~((f.j>17)&(f.X>3.4)&(f.X<9))
    elif f.k=='I':return top|f.col(20,56,.3,.62,.5)&(f.X<5.6)&(Y(f)<2.2)
    return (top|lad&((f.X<6.4)&(Y(f)<izq)|(f.X>22)&(Y(f)<der)))&~lman(f)
LMU={5:[(9,20),(15,18),(20,15.6),(23.6,17),(23.6,20),(20,22),(9,24)],6:[(8,21),(11,17),(15,12),(18,8.6),(21.4,8.4),(21.4,11),(17,17),(12,22)],7:[(6,9),(8,5.4),(10.4,5.4),(11.4,9),(11.4,15),(13,21),(7,21)],8:[(3.4,9),(6.6,8.6),(8.4,13),(11,17.5),(14,21),(10,22),(5,17)],14:[(12,18),(15,15),(19,13.4),(24.4,13.6),(24.4,16.4),(19,17.6),(15,21.4)]}
def lman(f):   # manga levantada enfrente de la barbilla
    if f.k=='U' and f.j in LMU:return poli(f,LMU[f.j])&f.on&~f.col(235,300,.4)
    if de(f,'A',26,57):return poli(f,[(8,19.4),(14,18.4),(21,15.6),(25.6,14.4),(25.6,20.4),(20,23),(8,23)])&f.on&(f.L>.3)&~(f.col(8,34,.1,.36,.8)&(f.X<20.6))
    return cero(f)
LIM['lienza']=dict(cprop=.8,ropa2=lambda f:(lman(f)&~lpin(f)) if f.k=='U' else cero(f),cara={'U':{6:3,7:9,14:12}},prop=lambda f:(f.gri(.2,.6)&(Y(f)>2)&(Y(f)<11.6)&((f.X<13) if f.k=='I' else (f.X>17.4)))|lpin(f),propcab=lambda f:f.k in 'AU',fx=lfx,relle=lrel,pelo=lpel,
 frenteA=lambda f,m:cv2.dilate(lman(f).astype(np.uint8),np.ones((3,3)))*np.uint8(1)>0,
 ropa=lambda f:(REG['lienza']['ropa'](f)|f.col(24,50,.1,1,.4)&(Y(f)>-1)&(np.abs(f.X-15)<9)&de(f,'A',26,64))&~((f.X>22)&(Y(f)<9)&(f.s>.3)&(f.k=='S'))|lman(f)&(f.s>.36)|lman(f)&(f.X<21))
# ---- Garra (Freya): solo el hacha se conserva; cinturon y botas son traje
def hacha2(f):
    from motor import cc,dil,el
    if not hasattr(f,'_ha'):
        torso=f.b(9.6,f.ych+.6,20.4,f.ych+15)|(Y(f)>11)&(f.X<20)&(f.k!='U');m=f.gri(.22,.38,.93)&f.on&((f.k!='A')|(f.v<.86))&~torso&~((f.h>8)&(f.h<60)&(f.s>.08))
        if de(f,'A',21,53):m&=f.Y>f.ych-5   # destellos junto al pelo: no son hacha
        m=cc(m,30)[0];q=dil(m,5,el)&f.on&~f.piel&(f.s<.45)|m
        w=dil(casco(m,30,99999,f),4,el)     # lo cafe pegado al metal es amarre; el resto que cae en la capucha es pelo
        q|=f.col(5,32,.35,.85,.15,.62)&dil(m,16,el)&~f.A_&(f.X>(20 if f.k=='I' else -9))&~f.piel&~torso&(w|~f.H_)
        f._ha=q&(w|~(f.H_|f.A_))
        if de(f,'U',40,68):f._ha=hachau(f)
    return f._ha
HACHA_U=[(24.3,29.4),(32,31.4),(32,28.4),(37,28.6),(39,31),(39,36),(37.6,37),(37.8,41.6),(33,42),(28.2,39.8),(25.4,36.2),(31,35.4),(24.3,32.6)]   # ultimate 40-68: el hacha queda clavada entre las llamas
def hachau(f):return poli(f,HACHA_U)&f.on&~((f.v>.58)&(f.s>.45))&~f.col(35,80,.12,1,.55)&~f.col(33,85,.3) if de(f,'U',40,68) else np.zeros_like(f.on)
def gfx(f):
    b=REG['garra']['fx'](f)
    if de(f,'S',38,45):b|=f.col(0,45,.6,1,.5)&(f.X>22)|f.col(345,360,.6,1,.5)&(f.X>22)
    if de(f,'U',11,39):b|=f.col(42,80,.2,1,.6)&(np.abs(f.X-14)>8)
    if de(f,'S',26,53) or de(f,'U',40,68):
        q=f.on&((Y(f)>18.2)|(np.abs(f.X-16)>19)&(f.s>.25))
        if f.k=='U':q&=~((f.X>1.5)&(f.X<24)&~((f.X>10)&(f.X<17))&(Y(f)<20.8)&(f.v<.62))   # las botas llegan hasta el piso
        b|=q
        if f.k=='U':b&=~((f.X>1.5)&(f.X<24.4)&(Y(f)>4)&(Y(f)<20.4)&(f.h<34)&(f.s<.7)&~((f.X>10)&(f.X<17)&(Y(f)>16)))
    if f.k=='A' and not 17<=f.j<=36:b&=~f.b(10,f.ych+2,20,f.ych+16)
    return b&~hachau(f)
LIM['garra']=dict(fxatras=lambda f:~f.A_&(Y(f)<-1)&bool(de(f,'U',15,40) or de(f,'A',14,18)),ropa2=lambda f:f.b(10,f.ych+4,19,f.ych+13)&~hacha2(f)&(f.k=='A'),r1=5,r2=4,sinlin=1,cara={'S':{j:30 for j in range(31,47)},'U':{j:27 for j in range(28,37)}},prop=hacha2,pelo=lambda f:f.col(0,26,.3,.72,.14,.52)&((f.Y<f.ych+1.6)|((f.X<9.4)|(f.X>25)&(not de(f,'U',5,37)))&(Y(f)<(6.6 if de(f,'S',25,47) else 10.5)))&~hacha2(f),fx=gfx,cprop=.8)
# ---- Lana: oveja sin pedazos de vestido, cayado completo con su mono
def ove2(f):
    from motor import cc,dil,el
    if not hasattr(f,'_ov'):
        z=f.on&f.e(31.4,f.dyo,6.8,6)&(f.X>24.6)&~bast(f);az=f.col(195,232,.16,1,.3);z&=~dil(az,2);n,l,st,ce=cv2.connectedComponentsWithStats(cv2.morphologyEx(z.astype(np.uint8),cv2.MORPH_OPEN,el(2)),connectivity=8)
        f._ov=z if n<2 else dil(l==1+st[1:,4].argmax(),3)&z
    return f._ov
def bast(f):return (f.col(5,30,.3,.8,.2,.75)|f.col(340,6,.3,.8,.2,.7)&(f.X>20))&~((Y(f)>12.6)&(f.X<24)&(f.X>8))
def ovm2(f,n):
    import reglas;reglas.ove=ove2;return ovm(f,n)
def cayado(f):
    from motor import cc,dil,el
    b=cc(bast(f),40)[0];mo=f.col(190,265,.08,1,.35)&(f.X>26.4)&(Y(f)<1.5)&(f.Y>8)&dil(b,16,el);return (dil(b,3,el)&f.on&(f.L<.3)|b|cc(mo,30)[0]|dil(mo,2,el)&f.on&(f.L<.3)&(f.X>26))&~((f.X<26)&~b&f.A_)
LIM['lana'].update(mueve=ovm2,prop=lambda f:cayado(f)|ove2(f),ropa=lambda f:(f.col(195,232,.16,1,.35)|f.gri(.16,.6)|f.col(20,50,.02,.22,.7))&(Y(f)>-.4)&~ove2(f)|f.col(5,30,.3,.8,.12,.6)&(Y(f)>12.6)&(f.X>8)&(f.X<24))
# ---- Aurora: el sueter es traje
def ovb(f):   # bola de estambre: mascara, centro y radio
    if not hasattr(f,'_ob'):
        m=f.col(335,14,.42,1,.35)&(Y(f)>-1)&(Y(f)<13)&((f.X<13.4) if f.k=='U' and f.j>11 or de(f,'A',15,63) else (f.X>14))
        n,l,st,ce=cv2.connectedComponentsWithStats(m.astype(np.uint8),connectivity=8);f._ob=(m*False,None,0)
        if n>1:
            q=1+st[1:,4].argmax()
            if st[q,4]>250:cx,cy=ce[q];f._ob=(m,((cx+.5-Gx(f))/f.u,(cy+.5-Gy(f))/f.uv),min(4.6,np.sqrt(st[q,4]/3.14)/f.u))
    return f._ob
def halo(f,b,n=11):   # orilla blanca del resplandor, por fuera del contorno negro
    from motor import dil
    m=f.on&(((f.h>=240)|(f.h<=12))&(f.s<.27)|(f.s<.09))&(f.v>.7);r=b|(f.al<=150)
    for _ in range(n):r|=dil(r,1)&m
    return r&f.on
def ovfx(f):
    b=REG['ovillo']['fx'](f)
    if de(f,'U',12,71):
        if de(f,'U',38,50):b|=f.on&(f.X>(30.6 if f.j<44 else 34))&(Y(f)<8)
        b&=~((Y(f)>16)&(f.al>225));b=halo(f,b)|b
        if f.j>47:b|=~dil(ovb(f)[0],6,el)&f.on&f.b(2,25.4,11,34)&(f.col(285,350,.06,1,.55)|(f.s<.16)&(f.v>.75))&~((f.v>.7)&(f.h>8)&(f.h<50))
    return b
def ovpalo(f,w=1.7):   # baston de la habilidad, por linea
    j=f.j;P=[(4,6.6),(6.2,18),(10,33.6)] if j<8 else [(2.4,6.2),(5.5,18),(9.2,33)] if j<12 else [(1.6,5.6),(5,18),(8.8,32.6)] if j<14 else [(-4,8.6),(4,21),(12.4,32.6)] if j<15 else [(31.8,6.6),(30.7,16),(28.6,22),(25.4,33.8)] if j<37 else [(35,6.6),(33,16),(30,22),(26,34)]
    m=cero(f)
    for a,b in zip(P,P[1:]):m|=seg(f,*a,*b,w)
    return m
def ovp(f):
    from motor import cc,dil
    ma=f.col(8,34,.38,.92,.13,.9)&(Y(f)<14.8);x=f.X
    ma&=((x<12)|((x>22.4)&(x<27)&(f.Y<27)&(Y(f)>.6) if f.k=='U' and f.j<12 else cero(f))) if f.k in "IUA" or f.j<15 else ovpalo(f)
    o,c,r=ovb(f);p=ma|o
    if c is not None and not (f.k=='U' and f.j>11):
        d=np.hypot(x-c[0],f.Y-c[1]);la=(x<c[0]+.6) if c[0]<13 else (x>c[0]-.2);p|=f.on&(d<r+6)&(d>r-1)&la&(f.Y<c[1]-1)&~f.col(228,325,.09)&~((x>10.6)&(x<21.6))&(Y(f)>-3.4)
    if de(f,'S',6,65):p&=ovpalo(f,2)|o
    p&=~f.col(165,210,.25);p=cc(p,40)[0]
    if c is not None:   # la mano que sostiene el estambre: misma mano, en color de patita
        m=ovmano(f)
        if m.any():
            for q,col in ((m&(f.L>.72),(255,246,234)),(m&(f.L<=.72),(222,203,192))):f.o[q,:3]=col
            p=p|cc(m,20)[0]
    return p|dil(p,3)&f.on&(f.L<.3)&~f.col(228,325,.09)&(ovpalo(f,3) if de(f,'S',6,65) else f.on)
def ovmano(f):
    o,c,r=ovb(f)
    return f.piel&(np.hypot(f.X-c[0],f.Y-c[1])<r+.8)&(f.Y>c[1]-.5) if c is not None else cero(f)
CAM['ovillo']=dict(S={15:17,16:17})
LIM['ovillo']=dict(cara={'S':{j:34 for j in range(36,50)}},r1=8,r2=4,brazos=1,manopiel=1,sinlin=1,prop=ovp,fxatras=lambda f:de(f,'U',12,71)*np.ones_like(f.on)>0,suelto=lambda f:(((f.X<8.4)|(f.X>25.4))&(f.Y>12)|((f.X<6.4)|(f.X>28))&(f.Y>6.4))&~((f.X>22)&((f.X<29.6)&(f.Y>17) if f.k=='S' else (f.Y>21))&bool(de(f,'S',15,43) or de(f,'U',38,48))),
 pelo=lambda f:f.col(245,300,.08,.6,.4)&((f.Y<f.ych+1.4)|(f.X<10.4)|(f.X>24.4))&~((f.X>29)&de(f,'U',38,50)),fx=ovfx,
 ropa=lambda f:REG['ovillo']['ropa'](f)|f.on&(f.v<.55)&(Y(f)>12)&(np.abs(f.X-15)<14)&~f.col(235,320,.2)|f.col(8,46,.05,.42,.55)&(Y(f)>-.2)|f.col(2,40,.05,.6,.45)&(Y(f)>-3)&(f.X>20)&(f.k=='U')&(f.j>12))
# ---- Cipria: sin mechones sueltos sobre las alas; rosas pegadas a la capucha
LIM['cipria']=dict(celmin=13,fx=lambda f:REG['cipria']['fx'](f)|(f.on&(Y(f)>4.6)&(np.abs(f.X-14.4)>7.4)&(f.L>.5)&~f.col(28,58,.3) if de(f,'S',7,33) else cero(f)),suelto=lambda f:cero(f),usa=(3,),prop=lambda f:cero(f),ropa=lambda f:(f.gri(.16,.5)|f.col(20,60,.1,1,.4))&(Y(f)>0)&(f.X>=8)&(f.X<=20.6)|f.gri(.2,.5)&(Y(f)>3)&((np.abs(f.X-14.4)<9.5)|(Y(f)<5)))
# ---- Zenobia
LIM['zenobia']=dict(suelto=lambda f:(f.X<8)&(f.Y>1))
# ---- Thordis: guantes oscuros = pezunas; brillos chicos sobre el cuerpo no son efecto
def tfx(f):
    from motor import cc
    m=REG['thordis']['fx'](f)&f.on
    if f.k=='I':m&=~f.A_
    t=f.b(6,f.ych+1,22,f.ych+16);g_=cc(m,260)[0];return m&~(t&~g_)&~(f.b(4,f.ych+5,20,f.ych+16)&(f.k!='S'))
def tgu(f):   # guantes levantados a los lados de la cara
    if not de(f,'B',5,20):return cero(f)
    from motor import cc,el
    m=f.on&(f.v<.6)&~((f.s>.58)&(f.v>.25)&~f.col(20,50,.3))&((f.X<(13.4 if f.j in (15,16,17) else 8))|(f.X>20))&(Y(f)>-12)&(Y(f)<.4);m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,el(5))>0;m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,el(5))>0
    return cc(m,260)[0]
LIM['thordis']=dict(fx=lambda f:tfx(f)|(f.on&(f.X>18.6)&(Y(f)>3.2)&(Y(f)<9.6) if de(f,'A',10,22) else cero(f)),prop=lambda f:cero(f),
 guante=lambda f:tgu(f)|f.on&(f.L<.42)&f.col(0,48,.12,1,.1,.62)&(Y(f)>-9)&(Y(f)<12)&((f.X>18)&~((Y(f)>4)&(f.X<20))|(Y(f)<-1)|(f.X<7)&(Y(f)<9)&~de(f,'A',5,22)*1>0),
 ropa=lambda f:(REG['thordis']['ropa'](f)|f.col(8,45,.2,1,.1,.62)&(Y(f)>-1)|f.on&(f.v<.6)&~((f.s>.58)&(f.v>.25))&(f.X<8)&(Y(f)>0)&(Y(f)<9)&de(f,'B',17,36))&~((f.X>20.6)&(Y(f)>3.4)&de(f,'A',5,22)),ropa2=tgu,frenteA=lambda f,m:tgu(f),alzada=lambda f:(f.Y<f.ych+1)&(f.k=='B') if f.k=='B' else cero(f))
# ---- Centella
CAM['centella']=dict(S={13:12},U={6:7,14:13,15:16})
def borra(f,m):
    f.on=f.on&~m;f.al=np.where(m,0,f.al).astype(f.al.dtype);f.o=f.o.copy();f.o[m]=0;f.a=f.a.copy();f.a[m]=0
def cepre(f):   # la punta del liston rojo que cuelga a la izquierda no va con la capucha
    if f.k=='I' or f.k=='A' and (f.j<2 or f.j>54):borra(f,(f.X<8.2)&(np.abs(Y(f)+.5)<2.6)&f.on)
def cefx(f):
    b=REG['centella']['fx'](f)&~(f.A_&((f.h<50)|(f.v<.86)))&~((f.h<44)&(f.X<9.6)&(np.abs(f.Y-15)<8)&de(f,'U',13,23))
    if f.k in 'US':b|=f.A_&f.col(50,100,.12,1,.35)&(f.X>f.R['op'][0]+5.6)
    return b
def cefin(f):   # dedos de la garra gigante
    if not de(f,'U',15,22):return
    e=f.e_;c=f.c;p=np.array(K(f.R['mano'][0]));z=(np.abs(f.a[...,:3].astype(int)-p).max(-1)<9)&(f.a[...,3]>0)&(f.X<9.6)&(Y(f)<3)&(Y(f)>-14)
    z=cc(z,60*c)[0];h=~z;z|=h&~cc(h,4*c*c)[0]
    if not z.any():return
    f.a[z]=(*p,255);w=(ero(z,c)&f.on).astype(np.float32);k=(4*c|1,)*2
    li=(w>0)&(f.L<cv2.blur(f.L*w,k)/(cv2.blur(w,k)+1e-6)-.05);m=comp2(e.c(li)>=.34,2);f.a[e.up(m)&ero(z,c)]=(*K(f.R['mano'][1]),255)
def comp2(m,n):
    from motor2 import comp
    return comp(m,n,4)
LIM['centella']=dict(fx=cefx,pre=cepre,fin=cefin,cara={'S':{**{j:4 for j in range(5,13)},**{j:34 for j in range(24,36)}}},fxatras=lambda f:~f.A_&(Y(f)<-1)&(f.k in 'US'),solofx=lambda f:de(f,'S',14,23),brazo=lambda f:(f.Y>f.ych-1.5)|de(f,'U',11,23)*(f.X<9.6)*(f.Y>4),alzada=lambda f:de(f,'U',13,23)*np.ones_like(f.on)>0,ropa=lambda f:REG['centella']['ropa'](f)|f.col(335,14,.55,1,.2)&(f.X<8)&(Y(f)>-8)&bool(de(f,'U',11,13)))
# ---- Lubu: alabarda medida cuadro por cuadro: [tramos del palo], (centro y radios de la cabeza)
HL={}
def hl(k,js,P,c,w=1.35):
    for j in js:HL[k,j]=(P,c,w)
hl('A',(0,1),[(-1,36.4),(33,13.6)],(28,16.4,7,7));hl('A',(2,),[(6,38.6),(16.5,9.5)],(17.3,6.8,6.2,8.2));hl('A',(3,),[(15.8,39),(11.9,21.6),(10.3,10)],(8.6,5.6,6.2,9.8))
hl('A',(4,),[(5,12.6),(12.9,18.3),(28.8,29)],(2.6,9.6,6.6,7));hl('A',(5,),[(-3,18.4),(10.4,16.2),(20.5,13.4)],(-3,20,5,6));hl('A',(6,),[(19,2.4),(8,17.2),(3.4,24)],(2.8,25.8,4.8,5.4))
hl('A',(7,),[(13.3,-.6),(10.6,6.4),(6.9,18),(4.6,27)],(3.9,30,5.4,9));hl('A',(8,),[(12.6,4),(8.4,18),(6.3,36.8)],(12.6,1.6,5.6,6.6));hl('A',(9,),[(2.4,31.6),(14.9,21.2),(24,12.6)],(26.4,10.4,6.6,6))
hl('A',range(10,21),[(20,31),(29,41)],(26,37,7.4,7.4))
hl('B',(5,6),[(-1,34.2),(11.7,31.8),(26,29.8)],(29.8,30,6.4,7.2));hl('B',(7,),[(.4,32.6),(12.6,25.4),(26,18.4)],(29.4,17.6,6.4,7.4));hl('B',(8,),[(.2,30.8),(11.2,20.2),(22,11.6)],(26.6,8,7.6,8.4))
hl('B',range(9,22),[(.6,28.6),(28,-7)],(20.8,.4,7,7));hl('B',(22,),[(2,31.8),(7.9,18.7),(15.6,6.8)],(18.8,.8,6.8,8.4));hl('B',(23,),[(6.9,38.4),(8.5,22.8),(11,8)],(12,3,7,10));hl('B',(24,),[(10.8,41),(8.7,26.8),(7.3,12)],(7.2,5.6,7.2,10))
hl('B',range(25,36),[(8.4,4.8),(8.4,41)],(9.4,35,7,7),1.5)
def lbmanga(f):return f.b(10.4,f.ych,15,f.ych+7)&f.on   # manga roja junto al palo
def lubal(f):
    if hasattr(f,'_lb'):return f._lb
    pi=f.col(8,40,.1,.52,.74);m=cero(f);q=HL.get((f.k,f.j))
    if q:
        P,c,w=q
        for a,b in zip(P,P[1:]):m|=seg(f,*a,*b,w)
        neg=(f.L<.19)&(f.s<.4);cl=f.on&~neg&~pi&~(f.b(-9,-9,45,45)&f.col(335,20,.5,1,.2)&((f.L>.42)&(f.k=='A')&(f.j>9)));z=f.e(*c)
        g=cc(cl&z&~((f.Y<6)&f.col(335,20,.4,1,.2)&(f.k=='B')&(f.j>24)),int(6*f.c*f.c))[0]|m&f.on;h=dil(g,int(f.c*1.1),el)&f.on&z&~pi
        if f.k=='B' and f.j>24:h&=~lbmanga(f);m&=~(f.col(335,20,.4,1,.2)&(f.Y<8))
        m=(m|h)&f.on&~pi
        if f.k=='A' and 10<=f.j<=20:m|=f.e(4,17,5,3.2)&f.on&(f.col(5,48,.3,1,.35)|f.gri(.3,.35)&(f.L<.6))
    if f.k=='B' and f.j==25:m&=~(f.gri(.25,.42)&(f.X<7))
    f._lb=m;return m
def lbpre(f):   # los penachos rojos del original no van: la capucha ya trae su crin
    fuera=~(f.A_|f.H_);m=fuera&((f.Y<14)|(f.X<6.6)&(f.Y<17.6)|(f.X<5)&(f.Y<25)&f.col(335,16,.4,1,.2)|(f.X>25.4)&(f.Y<21.6))&(f.al>0);rj=f.col(335,18,.4,1,.12)&~f.A_;m2=rj&(f.X<6.8)&(f.Y<25.4)|rj&(f.Y<9)&(f.X<15)&(f.k=='B')&(f.j>24)|f.on&(f.Y<4.8)&(f.X<14)&(f.k=='B')&(f.j>24)
    w=lubal(f)|lbfx(f);m&=~dil(w,1);m2&=~w;borra(f,dil(m&~w,2)&fuera&~dil(w,1)&(f.Y<22)|dil(m2,1)&~w&~f.A_)
    if not de(f,'A',2,20):   # colgajo suelto
        n,l,st,ce=cv2.connectedComponentsWithStats(f.on.astype(np.uint8),connectivity=8);k=[q for q in range(1,n) if f.X[int(ce[q][1]),int(ce[q][0])]<6 and st[q][4]<40*f.c*f.c or f.Y[int(ce[q][1]),int(ce[q][0])]<9 and st[q][4]<8*f.c*f.c];borra(f,dil(np.isin(l,k),1)&~lubal(f))
def lbfx(f):
    if de(f,'A',2,5):
        r=f.col(340,40,.3,1,.55)|f.gri(.3,.8)|f.col(20,70,.1,1,.7);b=(f.e(5.6,28.4,4.8,5) if f.j<4 else cero(f))|f.e(24.4,28.4,4.6,4.6)*(f.j<4)>0;q=r&b
        if f.j>3:q|=(f.col(340,70,.45,1,.62)|f.gri(.2,.86))&(f.X>24)&(f.Y>22)|(f.col(345,75,.4,1,.6)|f.gri(.24,.86))&(f.Y<14.4)&(f.X>8);q=cc(q,10*f.c*f.c)[0]
        return q&f.on&~lubal(f)
    if de(f,'A',6,9):return cc((REG['lubu']['fx'](f)|(f.col(340,75,.4,1,.6)|f.gri(.24,.86))&(f.Y<14))&~lubal(f),8*f.c*f.c)[0]
    if de(f,'A',10,20):return cc((REG['lubu']['fx'](f)&((f.X>16)|(f.Y>35))|f.col(340,60,.45,1,.3)&(f.X>23)&((f.Y>9)|(f.X>27)))&~lubal(f),4*f.c*f.c)[0]
    if de(f,'B',25,25):return f.gri(.2,.55)&(f.X<8.4)&(f.Y>14)&~lubal(f)|f.on&(f.al<235)&(f.X<7)&(f.Y>14)
    return cero(f)
LIM['lubu']=dict(ropa2=lambda f:f.gri(.45,.2)&f.b(6.6,f.ych-1.8,13.4,f.ych+4)&~lubal(f)&bool(de(f,'A',9,23)),cara={'A':{j:13 for j in range(14,20)}},pre=lbpre,prop=lubal,fx=lbfx,propcab=lambda f:1,isla=10,fxatras=lambda f:~f.A_&(Y(f)<-1)&(f.k=='A'))

# ---- Sora
def srfx(f):
    b=REG['sora']['fx'](f)
    if f.k=='B' and 9<=f.j<=32:
        b|=f.on&(f.L<.35)&(f.X>21.4)&(Y(f)>4.4);b&=~(dil(cc(f.col(8,40,.1,.6,.6)&(f.X>20)&(Y(f)>-6),8)[0],int(1.5*f.c),el)&(f.L<.32));b&=~(dil(f.col(208,238,.3,.75,.2,.52)&(f.X<30)&(Y(f)>-3),int(1.5*f.c),el)&(not de(f,'B',14,24)));b&=~((f.X<0)&dil(f.col(200,230,.4,1,.3)&(f.X<2),int(2.4*f.c),el));return cc(b,5)[0]
    if de(f,'S',9,14):b|=f.on&(f.L>.9)&(f.X>21)&(f.Y<16)&~f.A_
    b&=~(f.A_&~((f.s<.36)&(f.v>.9)))
    if de(f,'A',5,14):b&=~(f.col(190,240,.4,1,.1,.86)&(f.X<24.4)&(Y(f)>-1)&~f.gri(.3,.8))&~f.A_
    return b
def srprop(f):
    p=REG['sora']['prop'](f)&(Y(f)<12)
    if f.k=='B' and (f.j<3 or f.j>27):return f.on&(f.X>21)&(Y(f)>-1)&(Y(f)<10)&~f.piel&~f.col(200,240,.3,1,.1,.55)&(f.L>.2)&~srfx(f)
    if de(f,'I',3,9):p&=(Y(f)>.6)&(f.X>21.4)
    return p
LIM['sora']=dict(casco=lambda f:f.k in 'IA',cara={'B':{j:9 for j in range(12,26)},'A':{j:4 for j in range(5,15)},'I':{j:2 for j in range(3,10)}},fx=srfx,prop=srprop,
 pelo=lambda f:REG['sora']['pelo'](f)&~((f.X>20)&(f.Y>7)&(f.v<.62)&bool(de(f,'S',3,14)))&~((f.X>19)&(Y(f)>-3)&bool(de(f,'A',5,14))),
 ropa=lambda f:REG['sora']['ropa'](f)|f.col(190,240,.3,1,.1,.88)&(f.X>16)&(Y(f)>-3)&bool(de(f,'A',5,14)))
# ---- Astra: manga levantada y vuelo de la falda son traje; el cetro va por linea cuando cruza la cara
AB={('S',27):([(10.6,10.4),(16.2,10.6),(17.2,14.5),(16,18.5),(11,25),(10.2,18)],(20.8,0,17.8,13)),('S',28):([(12.6,18.6),(18,15.4),(23.5,14),(25,18),(20,20.4),(9,27.4),(8.6,22)],(29,8.6,22,14.4))}
for j in (5,6,7):AB['U',j]=([(12.2,15),(16,15),(17.4,20),(11,25),(8.6,20)],(13,8,18.4,15.6))
for j in (17,18):AB['U',j]=([(9.6,16.6),(16,13.2),(22,13),(22.6,17.4),(10,20)],(31,6.6,20.6,12.8))
for j in (19,20):AB['U',j]=([(10.2,12.2),(15.2,12.2),(16,18),(12,20.6),(10,17)],(13.4,-1,14.2,11.4))
for j in range(21,30):AB['U',j]=([(7.6,11.4),(13.2,10.2),(13.8,14),(15.4,18.8),(11,19.6),(8.2,14)],(-5,11.8,20.6,7))
AB['U',30]=([(9,9.4),(12.6,10),(15.4,15.4),(15.6,19),(11,19.6),(9.6,15)],(3.6,3,23,14.6))
def asnav(f):return f.on&((f.L<.24)|f.col(205,265,.3,1,.04,.48))
def asbra(f):
    q=AB.get((f.k,f.j))
    return poli(f,q[0])&asnav(f)&~f.piel&~seg(f,*q[1],1.4) if q else cero(f)
def ascet(f):
    p=cetro(f);q=AB.get((f.k,f.j))
    if q:p=p&~asbra(f)|seg(f,*q[1],1.4)&f.on&~f.piel
    return p&~asfal(f)
def asfal(f):
    if f.k=='I':m=(f.X>8.4)&(Y(f)>9)
    else:m=(Y(f)>7.4)&(np.abs(f.X-15.6)<9+np.clip((Y(f)-6)*1.8,0,(8.4 if not (de(f,'S',29,49) or de(f,'U',33,46)) else 17)))
    if de(f,'A',13,20):m&=f.X<24.6
    if de(f,'S',29,49) or de(f,'U',33,71):m&=f.X<27
    return m&f.on&(asnav(f)|f.col(150,206,.12,1,.3)|f.gri(.2,.6))&~glo(f)
CAM['astra']=dict(U={8:9,16:15,31:30,32:34,33:34})
LIM['astra'].update(prop=ascet,ropa2=lambda f:asbra(f)|asfal(f),frenteA=lambda f,q:(q['ropa']|q['lin'])&asbra(f),frente0=1)
def ascian(f):return f.col(165,196,.34,1,.72)&(np.abs(f.X-17)>9.6)&~(f.A_|f.H_)&bool(de(f,'S',22,48) or de(f,'U',17,44))
LIM['astra'].update(fx=lambda f:REG['astra']['fx'](f)|ascian(f),prop=lambda f:ascet(f)&~ascian(f))
CAM['lienza']=dict(S={25:24,26:28,27:28})
LIM['lienza'].setdefault('cara',{})['I']={7:6,8:6,9:6,10:6,11:6}
def licrema(f):   # franja crema del sueter: es traje, no piel
    x0,x1=(13,20) if f.k=='I' else (7,17.2)
    if f.k=='U' and 5<=f.j<=25 or f.k=='S' and 8<=f.j<=24:return cero(f)
    return f.b(x0,f.ych+.7,x1,f.ych+8.4)&f.col(12,62,.04,.6,.72)&~lpin(f)&f.on
_lr2=LIM['lienza']['ropa2'];LIM['lienza']['ropa2']=lambda f:_lr2(f)|licrema(f)
# ---- Yuzu y Pip: luz de la consola y cuello naranja son traje
LIM['yuzu'].update(ropa2=lambda f:f.b(11,f.ych-.9,23.4,f.ych+(3.2 if f.k=='I' else 4.4))&f.on&~f.piel&(f.v<.7)&~f.A_&~(f.gri(.0,.0,.0)) if f.k=='I' or de(f,'S',0,2) or de(f,'S',32,35) else f.b(11,f.ych,20.6,f.ych+6)&f.piel if de(f,'S',5,12) else cero(f))
def pipr2(f):
    m=f.col(4,45,.5,1,.3)&f.b(8,f.ych-1.6,24,f.ych+2.6)&~f.A_&bool(de(f,'A',14,29))
    if de(f,'A',29,34):m|=f.piel&f.b(10,f.ych+2,21,f.ych+9.4)
    return m
def pippr(f):
    p=REG['pip']['prop'](f)
    if de(f,'S',1,3):p|=f.col(26,52,.45,1,.35)&(Y(f)>1)&(Y(f)<12)&(f.X>9)&(f.X<22)
    return p
LIM['pip'].update(ropa2=pipr2,prop=pippr)
def yub(f):return f.b(11,f.ych-1.2,23.4,f.ych+2.4)&f.on&~f.piel&(f.v<.72)&bool(f.k=='I' or de(f,'S',0,2) or de(f,'S',32,35))
LIM['yuzu'].update(ropa2=lambda f:yub(f)|(f.b(11,f.ych,20.6,f.ych+6)&f.piel if de(f,'S',5,12) else cero(f)),frenteA=lambda f,q:(q['ropa']|q['lin'])&yub(f)&(f.Y>f.ych-.6))
def pipor(f):return f.col(4,45,.5,1,.3)&f.b(8,f.ych-2,24,f.ych+2.6)&bool(de(f,'A',14,29))
LIM['pip'].update(ropa2=lambda f:pipor(f)|(f.b(11,f.ych+3.6,17,f.ych+9)&f.on if de(f,'A',31,33) else cero(f)),frenteA=lambda f,q:(q['ropa']|q['lin'])&pipor(f))
# ---- Nori: martillo medido (mango + cabeza) y manga que cruza la cara
MZ={('A',1):([(13,24),(31,27.6)],[(34.6,19),(44.4,20.6),(44,30),(41.4,39),(30,37.4),(30.4,26)]),('A',2):([(1,14),(23,26.4)],[(-6,1.6),(5.4,6),(1.4,20),(-2,23),(-12,18),(-9.4,8)]),
 ('A',7):([(2,10),(23.4,22.4)],[(-4.8,-4.4),(5,.4),(2.4,11),(-2,17.6),(-12.6,12.4),(-9.4,2)]),('A',8):([(2,9),(24.6,21.4)],[(-4.2,-5.4),(5.4,-.4),(2.4,11),(-1.6,16.2),(-12.6,11),(-9.4,1)]),('A',9):([(4,7),(25.4,20.4)],[(-1.2,-6.4),(7.4,-2),(4.4,9),(1,15.2),(-10.2,9.8),(-7.4,0)]),
 ('A',10):([(11,-1),(16.4,9.4)],[(-1.6,-7),(16,-12),(20.6,-4),(12,-.4),(7,1.6),(3,3.8)]),('A',11):([(25,2),(25,27.4)],[(14.6,-9.8),(35,-9.8),(35,3.6),(14.6,3.6)]),
 ('S',5):([(4,19.6),(21.6,28.8)],[(0,11),(7.6,13.6),(6,22),(2,27.2),(-5,25),(-3,16)]),('S',13):([(2.4,26.4),(20.6,27.6)],[(-5.2,17.6),(3.2,17.6),(3.2,32.4),(-5.2,32.4)]),('S',14):([(0,19.2),(16,26)],[(-3.4,9.2),(2.4,12.8),(-.6,20.4),(-3.6,25.2),(-9.6,22.8),(-7.4,14.6)]),('S',15):([(0,14.4),(17,26.4)],[(-2.6,4.6),(4,8.4),(.4,16.4),(-3.4,20.4),(-9.6,17),(-7.4,9.6)])}
for j in(3,4,5,6):MZ['A',j]=([(1.4,12),(23,23)],[(-5.2,-.6),(5.4,3.6),(1.4,17),(-2.6,20.2),(-12.6,16),(-10,6)])
NMG={8:[(6.4,12),(10.4,12.8),(15,19),(12.4,22.6),(8,20)],9:[(7.4,10.8),(11.4,12.8),(16.4,20),(11,24),(8.6,18)],10:[(9.4,10.4),(15.6,9.8),(18,13),(17.4,22),(9.4,23)]}
nbro=lambda f:f.on&(f.col(205,270,.08,1,0,.42)|(f.L<.24))&~f.col(330,20,.3,1,.3)
def nb2(f):return poli(f,NMG[f.j])&nbro(f)&~nmz(f) if f.k=='A' and f.j in NMG else cero(f)
def nmz(f):
    P,H=MZ[f.k,f.j];m=poli(f,H)
    for a,b in zip(P,P[1:]):m|=seg(f,*a,*b,1.35)
    return m&f.on&~f.piel&~f.col(330,20,.24,1,.5)
def nprop(f):return nmz(f) if (f.k,f.j) in MZ else nmart(f)
CAM['nori']=dict(A={9:8,21:20,22:24,23:24},S={28:27,29:30})
LIM['nori'].update(prop=nprop,cara={'A':{8:7,9:7,10:7}},propcab=lambda f:(f.k,f.j) in MZ or f.k=='S' and 16<=f.j<=25,prop2=lambda f,p:p&((f.X>20)|(f.Y<f.ych)) if de(f,'A',12,24) else p,ropa=lambda f:REG['nori']['ropa'](f)|nb2(f),frenteA=lambda f,q:(q['ropa']|q['lin'])&nb2(f)&f.A_)
# ---- Mika: aro de estrellas por delante, cuerpo completo debajo
def mkfx(f):
    if de(f,'A',1,2):return f.on&(f.X>24.2)
    b=f.col(34,62,.25,1,.8)&(f.k=='S') if de(f,'S',28,31) else REG['mika']['fx'](f)
    if f.k=='S':b&=~((np.hypot(f.X-8.6,f.Y-8.4)<4)|f.H_&f.col(15,45,.3,1,.6)&(f.Y<11)&(f.X>17)&(f.X<25))
    return b
CAM['mika']=dict(S={6:5,7:8})
LIM['mika'].update(fx=mkfx,cara={'S':{8:12,9:12,10:12,11:12}})

def mkdeb(f):
    if not de(f,'S',7,22):return cero(f)
    return poli(f,[(6.4,f.ych+2),(21,f.ych+1),(20.4,f.ych+13.4),(8.6,f.ych+13.4)])
LIM['mika'].update(debajo=mkdeb)
# ---- Mary: mangas levantadas son traje; las alas no
MM={5:([(5.5,24),(13.5,25.6),(14.6,28.6),(6,30.4)],[(22,25.6),(31,24.6),(31.4,30.4),(22,30.4)]),6:([(5.2,21.4),(14,25.4),(14.8,28.8),(4.6,27.8)],[(22.6,25.2),(30.4,21.8),(31.8,27.2),(22.4,29.8)]),7:([(4.2,20.4),(8,21.2),(14.6,25.8),(14.2,29.2),(3.4,25.8)],[(22.6,25.8),(30.4,19.2),(33.2,24.2),(22.6,29.8)]),
 8:([(3.2,18.8),(6.6,18.2),(14.2,25.8),(14.2,29),(3.8,24.4)],[(22.6,25.8),(31,17.8),(34.2,22.8),(23,28.8)]),9:([(3.8,17.8),(7.8,16.2),(13.8,24.4),(14.8,28.2),(4.8,22)],[(25,22.8),(31.4,15.4),(32.8,20.8),(24,28.2)])}
for j in range(10,21):MM[j]=([(4.8,17.4),(8.8,13.8),(15.2,24.6),(15.4,28.2),(12,27),(5.2,19.6)],[(28,20.4),(29.2,14.4),(32.2,15.2),(32,19.8),(27,25.8)])
for j in range(21,36):MM[j]=([(25.6,24.8),(31.6,24.2),(32.2,30.6),(25.6,30.6)],)
def mrman(f):
    q=MM.get(f.j) if f.k=='B' else None
    if not q:return cero(f)
    m=cero(f)
    for P in q:m|=poli(f,P)
    return m&f.on&(f.gri(.26,.4)|f.col(18,62,.02,.6,.5)|(f.L<.3))&~mrpiel(f)&~(f.col(30,68,.1,1,.9)&(f.j>20))
def mrpiel(f):return f.col(340,40,.1,.52,.62)&(f.Y>6)|mrhand(f)&f.on&(f.L>.3)&(f.h<60)|mrhand(f)&f.on&(f.L>.5)
MH={5:[(0,22,5.6,29),(31,22,36,29)],6:[(-1,18,4.6,25),(30.6,18,36.4,25)],7:[(-3,15,4.6,21.6),(31,15,38,22)],8:[(-2,13,4,20.6),(30.6,13,37.4,20)],9:[(-1,10,5.6,17.4),(29.4,10,36.4,17)]}
for j in range(10,21):MH[j]=[(2,8,9.4,15.4),(28,8,35,15.4)]
def mrhand(f):
    m=cero(f)
    for b in (MH.get(f.j,[]) if f.k=='B' else []):m|=f.b(*b)
    return m
def mrropa(f):
    m=REG['mary']['ropa'](f)
    if f.k=='B' and 3<f.j<21:m&=(f.X>12.4)&(f.X<24.2)
    return m
LIM['mary'].update(prop=lambda f:REG['mary']['prop'](f)&~mrpiel(f)&~mrhand(f),ropa2=mrman,ropa=mrropa,piel=mrpiel,frenteA=lambda f,q:(q['ropa']|q['lin'])&mrman(f),brazo=lambda f:(f.Y>f.ych-1.5)|((f.X<6)|(f.X>27))&(f.k=='A' or f.k=='B' and f.j>20)|mrhand(f),alzada=lambda f:(f.Y<f.ych+1)&(f.k!='B')|mrhand(f))
# ---- Kagura: palo de la sombrilla
def kgpal(f):
    if de(f,'A',1,8):return f.on&(f.X<(6.6 if f.j<7 else 12))&(f.Y>(10 if f.j<8 else -4))&f.col(8,50,.12,.75,.2,.66)
    if f.k=='B' and 5<=f.j<=16:
        P=((15.4,-.6),(17.2,21.4)) if f.j<8 else ((13.4,1),(16.4,21.6)) if f.j<16 else ((13.4,5),(14.8,24))
        return seg(f,*P[0],*P[1],1.15)&f.on&~f.piel
    return cero(f)
LIM['kagura']=dict(prop=lambda f:REG['kagura']['prop'](f)|kgpal(f),propcab=lambda f:f.k=='B' and 5<=f.j<=16)
# ---- Thordis
_tfx=REG['thordis']['fx']
def thfx(f):
    if f.k=='I':return cero(f)
    b=_tfx(f)&~f.A_ if f.k=='S' else _tfx(f)
    if de(f,'A',5,14):b&=~f.b(9,f.ych+1,31 if 8<f.j<13 else 20,f.ych+16)
    return b
def thpre(f):   # motitas sueltas que salian como puntito azul
    if de(f,'A',9,12):borra(f,(f.X<-2)&(f.Y<9)&(f.al>0))
    if f.k=='I' or f.k=='A' and f.j<4 or f.k=='B' and f.j<17:
        n,l,st,_=cv2.connectedComponentsWithStats((f.al>0).astype(np.uint8),connectivity=8)
        if n>2:mx=1+st[1:,4].argmax();borra(f,(l>0)&(l!=mx))
        n,l,st,_=cv2.connectedComponentsWithStats((f.al>40).astype(np.uint8),connectivity=4);z=np.flatnonzero(st[:,4]<4*f.c*f.c);z=z[z>0];borra(f,np.isin(l,z)&(f.X<9)&(Y(f)>-6))
LIM['thordis'].update(fx=thfx,pre=thpre,cara={'S':{j:28 for j in range(6,28)}})
CAM['thordis']=dict(B={6:5,7:5,8:10,9:10,16:15})
LIM['atena']=dict(velo=60)
def thg(f):return f.b(20.3,f.ych-2,30.4,f.ych+(4 if f.j>17 else 3.6))&(f.al>150)&~f.A_&bool(de(f,'B',17,35))
_tg,_tr2=LIM['thordis']['guante'],LIM['thordis']['ropa2']
LIM['thordis'].update(guante=lambda f:(_tg(f)&~(f.X>18) if de(f,'B',17,35) else _tg(f))|thg(f)&(f.X>20.8),ropa2=lambda f:_tr2(f)|thg(f))
# ---- Atena: lanza de luz completa, por delante
def atlan(f):
    if f.k!='A' or not 3<=f.j<=22:return cero(f)
    j=f.j;y=f.col(30,90,.03,1,.72)|f.gri(.2,.8)
    if j==3:return seg(f,4.2,4,4.2,31,1.1)|poli(f,[(4,2.6),(7,8),(7,12),(1,12),(1,8)])&y
    if j<9:return seg(f,4.7,10,4.7,37.4,1.05)|poli(f,[(4.7,-5),(7.6,6),(6.6,13),(3,13),(1.8,6)])
    if j==9:return seg(f,-4.6,33,8,11,1.2)|poli(f,[(15,-1.6),(15,2),(10.6,12.6),(6,14),(5,10)])
    if j==10:return seg(f,-6,28.6,15,19.6,1.15)|poli(f,[(14.4,16.8),(28.8,13.4),(19,22.4),(16,23.8),(13.4,21)])
    return seg(f,-5.4,26.2,16,21.4,1.15)|poli(f,[(14,20),(21,18.6),(28.6,18),(28.6,22.4),(23,24.4),(15,23)])
LIM['atena'].update(fx=lambda f:REG['atena']['fx'](f)|atlan(f)&(f.al>0))
# ---- Cipria: las alas son sus brazos; fuera manos y mechones sueltos encima de las alas
def cipre(f):
    der=de(f,'A',11,20) or de(f,'B',25,35);m=((f.X<7.7)|((f.X>20.9) if not der else cero(f)))&(Y(f)>-1.4)&~f.A_&~f.H_&(f.al>0)&(np.abs(f.X-14.4)<16)
    m&=(f.L<.32)|f.col(10,62,.05,1,.3)|f.gri(.13,.4)&(f.k!='S');borra(f,m)
LIM['cipria'].update(pre=cipre)
# ---- Adama: brazos al frente son traje; hojas = efecto
AD={4:[(8.6,18),(16,18),(23,14),(26.4,15),(25,21),(20,22.6),(8.6,22.6)],14:[(13,19.4),(25,17.6),(25,23.4),(13,22.8)]}
for j in (5,6,7):AD[j]=[(7.2,9.6),(12.2,9.4),(14.6,20),(10.2,21.4)]
for j in range(8,14):AD[j]=[(2.6,12.6),(7.4,11.2),(14.2,20),(9.8,21.6)]
def adP(f):d=0 if f.j<15 else 1.8;return [(13.2,19+d*.6),(18.8,18.4+d*.6),(19.4,16.2+d),(20.4,14.6+d),(30.4,14.4+d),(30.4,20.4+d),(19.8,20.8+d),(13.2,22.4+d*.5)]
def adarm(f):
    if de(f,'A',6,16):d=0 if f.j<15 else 1.8;P=adP(f)
    elif f.k=='S' and f.j in AD:P=AD[f.j]
    else:return cero(f)
    return poli(f,P)&f.on&~adhoj(f)
def adhoj(f):
    if not(de(f,'A',7,18) or de(f,'B',11,35)):return cero(f)
    m=f.col(52,130,.16,1,.22,.85)&((f.X>19.4)|(Y(f)>5)&(f.X>15.6)&(f.k=='A'))
    if f.k=='B':m&=(f.X>21)|(f.X<-3)
    m&=~(f.H_|f.A_)
    if de(f,'A',6,16):m&=~poli(f,adP(f))
    return cc(m,6)[0]
def admue(f,n):
    if n==7 and de(f,'A',6,15):hy=17.6+(1.8 if f.j>14 else 0);return int(round(f.dx+(28.4-20.6)*f.u)),int(round(f.dy+(hy-28.6)*f.uv))
LIM['adama']=dict(hueY=-1,cara={'A':{j:6 for j in range(7,15)},'B':{j:20 for j in(12,16,17,18,19)}},mueve=admue,ropa2=adarm,frenteA=lambda f,q:(q['ropa']|q['lin'])&adarm(f),fx=lambda f:adhoj(f)|dil(adhoj(f),2)&(f.L<.42)&(f.X>19.4)&~adarm(f)&~f.A_ if (f.k=='A') else adhoj(f))
CAM['adama']=dict(S={5:4},B={13:12,14:12,15:16})
# ---- Apolonia: brazo al frente es traje
def aparm(f):
    if de(f,'A',11,21):P=[(8.6,18.5),(19.6,18.5),(20.8,13),(25.8,13),(25.6,20.8),(20.4,22.8),(8.6,22.2)]
    elif de(f,'A',22,23):P=[(8.6,18.8),(14,20.4),(20.4,20.6),(22,16.4),(26.2,16.8),(26.2,22.2),(20.6,24.2),(8.6,22.8)]
    elif de(f,'B',26,35):P=[(8,19),(19.6,18.9),(21.4,12.4),(26.8,12.4),(27.4,20),(24,22.8),(8.6,22.6)]
    elif de(f,'B',24,25):P=[(9,19),(14.6,13.4),(15.4,7),(19.6,7),(19.6,12),(23.4,13),(23,17),(17,20.4),(9,22)]
    else:return cero(f)
    return poli(f,P)&f.on&(f.al>150)
_afx=REG['apolonia']['fx']
LIM['apolonia']=dict(ropa2=aparm,frenteA=lambda f,q:(q['ropa']|q['lin'])&aparm(f),
 suelto=lambda f:REG['apolonia']['suelto'](f)&~((f.X<-1)&(f.Y<19)&(f.k=='A'))&~aparm(f))
# ---- Susanoa: brillo completo (sin corte recto) y espada sin teñir
_sfx,_spr=REG['susanoa']['fx'],REG['susanoa']['prop']
def ssfx(f):
    if f.k=='S' and 3<=f.j<=20:
        lu=f.col(165,300,.08,1,.62)
        if f.j<8:return (lu|f.gri(.2,.8))&((f.Y<4)|(f.X<3)|(f.X<9)&(Y(f)>-1)|(f.X>21)&~f.H_)&~f.A_&(f.al>0)|glo(f)&~f.A_&~(f.H_&(f.Y>4))
        b=(lu|f.gri(.2,.9))&(f.X>(17 if f.j<13 else 21))
        if f.j>12:b&=f.col(165,215,.2,1,.5)|f.col(215,300,.35,1,.6)|(f.X>24)&~dil(cc(f.on&(f.L<.3)&(f.X>20),20)[0],int(f.c*1.6),el)
        return b&~f.A_
    return _sfx(f)
def sspie(f):return f.on&(Y(f)>13)&(f.k in 'AB')&(f.X>9)
LIM['susanoa'].update(fx=ssfx,ropa2=sspie,cara={'S':{j:18 for j in (3,10,11,12,13,14,15)}},fxatras=lambda f:f.H_&(f.k=='S')&(f.j>12))
# ---- Tama: el remolino del vaso conserva su lila original (antes salia mitad verde, mitad lila)
def tmfx(f):
    b=REG['tama']['fx'](f)
    if de(f,'S',3,5) or de(f,'S',17,22):b|=(f.gri(.2,.8)|f.col(180,340,.03,.4,.8))&(Y(f)>4.4)&(Y(f)<13.4)&~f.b(10.4,20,19,28)&(f.al>0)
    return b
LIM['tama'].update(fx=tmfx,tinte=lambda f,X:X)
# ---- Lana: mangas azules, botas, baston y remolinos
CAM['lana']=dict(A={2:1,3:1,4:5,15:14,16:14,47:46,48:46,49:53,50:53,51:53,52:53},S={14:13,28:30,29:30},U={30:29,31:33,32:33})
def Yc(f,h):return f.ych+h
def lnaz(f):return f.col(192,234,.2,1,.3)
def lnman(f):   # manga que cruza la cabeza
    if de(f,'S',9,23):z=(f.Y>10)&(f.X>19)
    elif de(f,'S',24,27):z=(f.Y>15.4)
    elif de(f,'S',28,51):z=(f.X>21.6)&(f.Y>12)&~f.b(10,10,24.4,19)
    elif de(f,'U',36,71):z=(f.X<12.6)&(f.Y>8)&(f.X>3.6)
    else:return cero(f)
    m=cc(lnaz(f)&z,24)[0];return cv2.morphologyEx((m|dil(m,2)&(f.L<.3)&f.on).astype(np.uint8),cv2.MORPH_CLOSE,el(5))*f.on>0
def lnbota(f):
    if de(f,'S',9,27):return f.col(0,34,.3,.9,.1,.62)&(Y(f)>9.4)&(f.X>8)&(f.X<(30 if f.j<24 else 24))&~seg(f,20,Yc(f,-6),34.6,Yc(f,9.6),1.4)|f.b(20,f.ych+3,28.6,f.ych+11.5)&f.on&(f.gri(.2,.2))&bool(13<f.j<24)
    return f.col(5,30,.3,.85,.12,.62)&(Y(f)>(12 if f.k!='S' else 9.6))&(f.X>8)&(f.X<30)&~cayado(f)&~ove2(f) if f.k in 'SU' else cero(f)
LNP={33:[(-8,21),(-1,20),(24,27.4)],34:[(-8,21),(-1,20),(24,27.4)],35:[(0,11),(20.4,29.8)],36:[(0,11),(20.4,29.8)]}
def lnpal(f):
    m=cero(f);P=LNP.get(f.j,[]) if f.k=='U' else []
    if f.k=='S' and f.j in(15,16):P=[(20,13.4),(38.6,14)] if f.j==16 else [(20,12.6),(34,21)]
    for a,b in zip(P,P[1:]):m|=seg(f,*a,*b,1.5)&f.on&((f.L<.42)|f.col(0,110,.3,1,.15,.8))
    return m
def lnfx(f):
    b=REG['lana']['fx'](f)
    if de(f,'A',17,31):b|=(f.gri(.12,.3)|f.col(190,260,.02,.2,.5))&((f.X>26.5)|(f.X<6)&(Y(f)>4))&~(f.H_|f.A_)|(f.X>30.4)&(Y(f)<5.6)&f.on
    if de(f,'U',33,42):b|=f.gri(.3,.72)&((f.X<2)|(f.X<9)&(Y(f)>4)&(f.j>36)&f.col(150,200,.04,1,.6))
    return b&~lnpal(f)
_lnr=LIM['lana']['ropa'];_lnp=LIM['lana']['prop']
LIM['lana'].update(fx=lnfx,nofx=lambda f:dil(ove2(f),2)&f.on&~f.col(150,205,.12,1,.5)|lnpal(f)|lnbota(f),prop=lambda f:(_lnp(f)|lnpal(f))&~lnbota(f),ropa2=lambda f:lnman(f)|lnbota(f),frenteA=lambda f,q:(q['ropa']|q['lin'])&dil(lnman(f),2))
# ---- Brisa: mano de atras y puños dorados son traje
def brmano(f):
    if de(f,'A',15,59):return f.b(-1.4,f.ych+3,8,f.ych+11.6)&f.on&(f.al>200)&~f.col(200,250,.3,1,.1,.7)&~f.col(4,26,.35,.9,.15,.62)&((f.L>.55)|f.piel)
    if de(f,'U',44,71):return f.b(-3,f.ych+1.6,9,f.ych+10)&f.on&(f.al>200)&~f.col(338,10,.55,1,.2)&~f.col(155,215,.06,1,.62)&~f.col(4,26,.4,.9,.2,.66)
    return cero(f)
LIM['brisa'].update(nofx=brmano,ropa2=brmano)
# ---- repaso final
CAM['brigid']['A'].update({8:12,9:12,10:12,11:12});CAM['brigid']['U'].update({19:18,20:18,21:18,22:18,23:26,24:26,25:26})
CAM['garra']['A'].update({19:18});CAM['astra']['U'].update({5:4,6:4,7:9,8:9})
def ascian2(f):return (f.col(165,204,.3,1,.6)|f.col(30,165,.08,1,.7)|f.gri(.14,.86))&(f.X>27.6)&(Y(f)>-10)&(Y(f)<4)&~(f.A_|f.H_)&bool(de(f,'A',27,42))
LIM['astra'].update(fx=lambda f:REG['astra']['fx'](f)|ascian(f)|ascian2(f),prop=lambda f:ascet(f)&~ascian(f)&~ascian2(f))
# ---- segundo repaso
LIM['cipria'].setdefault('cara',{}).update(A={j:4 for j in range(5,12)},B={j:14 for j in range(15,25)})   # las manos sobre la boca quedaban como manchas negras
_cp=LIM['cipria']['pre']
def cipre2(f):
    _cp(f)
    if f.k=='B' or f.k=='A':
        z=((f.X<7.7)|(f.X>20.9)&(not(de(f,'A',11,20) or de(f,'B',25,35))))&(Y(f)>-1.4)&(np.abs(f.X-14.4)<16)&(f.al>0)&~f.A_&~f.H_
        n,l,st,_=cv2.connectedComponentsWithStats(z.astype(np.uint8),connectivity=8);q=np.flatnonzero(st[:,4]<1.6*f.c*f.c);borra(f,np.isin(l,q[q>0]))
LIM['cipria']['pre']=cipre2
LIM['thordis']['cara']['B']={5:4}
def brdeb(f):return poli(f,[(8,f.ych+2),(20,f.ych+1),(20.6,f.ych+9),(21,f.ych+14.4),(7,f.ych+14.4),(7.4,f.ych+8)]) if de(f,'A',15,16) else cero(f)
LIM['brisa'].update(debajo=brdeb)
_lnf=LIM['lana']['nofx'];LIM['lana']['nofx']=lambda f:_lnf(f)|(f.b(9,f.ych+1,22,f.ych+13.4)&f.on if de(f,'U',37,41) else cero(f))
def lnpie(f):return (f.b(6,f.ych+10.4,27.4,f.ych+22)&f.on&~dil(ove2(f),2)&~(f.gri(.25,.55)|f.col(195,232,.12,1,.5))) if de(f,'S',9,27) else cero(f)   # botas completas, con su contorno
_lp2,_lr2b=LIM['lana']['prop'],LIM['lana']['ropa2']
LIM['lana'].update(prop=lambda f:_lp2(f)&~lnpie(f),ropa2=lambda f:_lr2b(f)|lnpie(f))
CAM['astra']['U'].update({29:28,30:28,31:28})
for j in (19,20):AB['U',j]=([(9.6,10.4),(11.4,10.2),(12.4,14),(14.6,14),(15.2,11.6),(16.4,14),(17.2,20),(12,21),(11,17)],(13.4,-1,14.2,11.4))
LIM['astra']['r2']=lambda f:2 if de(f,'U',19,20) else 5
_afx2=LIM['astra']['fx']
def asfx(f):   # brillo encerrado en el pelo es pelo, no efecto (salian manchitas rosas)
    b=_afx2(f)
    if f.k not in 'US':return b
    n,l,st,_=cv2.connectedComponentsWithStats(b.astype(np.uint8),connectivity=4)
    if n<2:return b
    bo=b&dil(~f.on,1);c=np.bincount(l[bo],minlength=n);z=(c<np.sqrt(np.maximum(st[:,4],1))*.9)&(st[:,4]<420);z[0]=0;return b&~z[l]
LIM['astra']['fx']=asfx
# ---- detalles vistos en las fotos de comparacion
def lnpie(f):return (f.b(6,f.ych+(9 if f.j in(19,20) else 10.4),27.4,f.ych+22)&f.on&~dil(ove2(f),2)&~(f.gri(.25,.55)|f.col(195,232,.12,1,.5))) if de(f,'S',9,27) else cero(f)
def kkvaso(f):   # vaso de boba completo, con la mano que lo sostiene
    if f.k!='I':return cero(f)
    z=f.b(19,f.ych-1.4,29.6,f.ych+10.6)&f.on&~f.A_&~f.H_;m=z&(f.L>.24)&~f.col(212,268,.16,1,0,.6);m=cc(m,20)[0];return m|dil(m,int(f.c*1.1),el)&z&(f.L<.26)&~f.col(212,268,.3,1,.2,.6)
_kp,_kpr2,_kr=REG['kiko']['prop'],LIM['kiko']['prop2'],LIM['kiko']['ropa']
LIM['kiko'].update(prop=lambda f:_kp(f)|kkvaso(f),prop2=lambda f,p:_kpr2(f,p)|kkvaso(f),ropa=lambda f:_kr(f)&~kkvaso(f))
_yr=LIM['yuzu']['ropa2'];LIM['yuzu']['ropa2']=lambda f:_yr(f)|(f.b(10,f.ych-1.8,16,f.ych+1)&(f.piel|(f.L>.5))&~f.A_ if de(f,'S',3,14) else cero(f))
def yucu(f):return f.b(10,f.ych-.3,17,f.ych+1.4)&f.on&~f.col(150,205,.15,1,.2) if de(f,'S',5,14) else cero(f)   # cuello: puntito de piel entre pelo y traje
_yr3,_yfa=LIM['yuzu']['ropa2'],LIM['yuzu']['frenteA']
LIM['yuzu'].update(ropa2=lambda f:_yr3(f)|yucu(f),frenteA=lambda f,q:_yfa(f,q)|(q['ropa']|q['lin'])&yucu(f))
def lisuet(f):   # ultimate: franjas crema del sueter y de la manga del pincel son traje
    if not de(f,'U',8,25):return cero(f)
    m=f.b(2 if f.j in(9,10) or f.j>14 else 7,f.ych+.6,18 if f.j>13 else 21.6,f.ych+9.4)&f.on&f.col(8,64,.03,1,.5)&~lpin(f)
    if f.j in(11,12,13,14):m&=~f.b(7,f.ych-1,12.6,f.ych+2.2)
    return m
def lipech(f):return f.b(12.6,f.ych+.6,21.6,f.ych+9.4)&f.on&(f.L>.5)&~f.col(235,300,.3) if de(f,'U',8,25) else cero(f)
_lzr=LIM['lienza']['ropa2']
LIM['lienza']['ropa2']=lambda f:_lzr(f)|lisuet(f)|lipech(f)&f.b(12.6,f.ych+.6,17.6 if f.j>13 else 19.6,f.ych+9.4)
def tmrod(f):return dil(f.b(8,f.ych+9.8,22,f.ych+13)&f.on&f.col(0,60,.05,.8,.5),3)&f.b(8,f.ych+9.6,22,f.ych+13.4)&f.on&(f.L>.3) if de(f,'S',3,5) else cero(f)   # rodillas
_tmn,_tmr=LIM['tama'].get('nofx'),LIM['tama'].get('ropa2')
LIM['tama'].update(nofx=lambda f:(_tmn(f) if _tmn else cero(f))|tmrod(f),ropa2=lambda f:(_tmr(f) if _tmr else cero(f))|tmrod(f))
