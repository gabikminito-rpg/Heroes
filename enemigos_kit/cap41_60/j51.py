"""jefes 51 a 60: cuerpos, ataques y ultis"""
from utj import *
import j41 as A,j47 as B
UN,HN,LD,PI_,CN,HJ,EG,MQ=B.UN,B.HN,B.LD,B.PI_,B.CN,B.HJ,A.EG,B.MQ
HU=[(255,255,250),(244,238,226),(210,198,196),(160,146,162)];NAR=(255,150,40);VE=[(226,255,214),(130,244,150),(60,196,110),(28,116,80)]
petal=lambda l,x,y,i,k:flor(l,x,y,6.4+(i%2)*1.4,(NAR,PC[0],(255,190,60))[i%3],(255,226,120),6,k*.4)
def mano(l,x,y,u,i,k):   # mano de hueso que sale de la tierra
    h=46*u;Y=y+4;d=1 if i%2 else -1;l.ln([(x,Y),(x+d*2,Y-h*.55)],HU[2],7);l.ln([(x-1,Y),(x+d*2-1,Y-h*.55)],HU[1],4);l.e(x+d*2,Y-h*.62,7,6,HU[1]);[l.ln([(x+d*2+q*3.4,Y-h*.66),(x+d*2+q*5.4,Y-h*.86),(x+d*2+q*4.4-2,Y-h*(1.06-abs(q)*.06))],HU[1 if q<1 else 2],3) for q in(-1.5,-.5,.5,1.5)];[flor(l,x+q,Y-2,4,NAR) for q in(-9,8)]
def craneo(l,x,y,s,a=0,o=0,cej=1,deco=1):   # calavera adornada con cara de jefe
    l.e(x,y,24*s,22*s,HU[1]);l.p([(x-19*s,y+8*s),(x+18*s,y+8*s),(x+14*s,y+22*s),(x-15*s,y+22*s)],HU[1]);l.e(x-8*s,y-10*s,12*s,7*s,HU[0]);l.p([(x+13*s,y+20*s),(x+20*s,y+10*s),(x+24*s,y),(x+19*s,y-13*s),(x+16*s,y+4*s)],HU[2])
    if deco:
        for ox,c in((-10,PC[0]),(9,PC[1])):[l.e(x+ox*s+cos(q*pi/5)*10*s,y+2*s+sin(q*pi/5)*8.6*s,2.4*s,2.4*s,c) for q in range(10)]
        flor(l,x-1,y-13*s,6*s,NAR);[l.e(x+u*s,y+v*s,1.6*s,1.6*s,c) for u,v,c in((-17,-6,PC[3]),(15,-7,PC[4]),(-19,10,PC[1]),(17,11,PC[0]))]
    [l.e(x+ox*s,y+2*s,8.6*s,7.4*s,NG) for ox in(-10,9)];ojosG(l,x-17*s,x+3*s,y-2*s,o,round(13*s),round(9*s),0);l.p([(x-1,y+8*s),(x-4*s,y+13*s),(x+2*s,y+13*s)],NG)
    if cej:l.p([(x-21*s,y-7*s),(x-4*s,y+1*s),(x-4*s,y-3*s),(x-19*s,y-11*s)],HU[3]);l.p([(x+20*s,y-7*s),(x+3*s,y+1*s),(x+3*s,y-3*s),(x+18*s,y-11*s)],HU[3])
    g=13*a*s;l.r(x-14*s,y+16*s,x+13*s,y+19*s+g,NG);l.p([(x-15*s,y+19*s+g),(x+14*s,y+19*s+g),(x+10*s,y+28*s+g),(x-11*s,y+28*s+g)],HU[1]);l.p([(x+7*s,y+19*s+g),(x+14*s,y+19*s+g),(x+10*s,y+28*s+g),(x+5*s,y+28*s+g)],HU[2]);n=7;[l.r(x-14*s+i*3.9*s,y+15*s,x-14*s+i*3.9*s+2.8*s,y+19*s,BL) for i in range(n)];[l.r(x-13*s+i*3.9*s,y+18*s+g,x-13*s+i*3.9*s+2.8*s,y+22*s+g,BL) for i in range(n-1)];[l.r(x-14*s+i*3.9*s+2.9*s,y+15*s,x-14*s+i*3.9*s+2.9*s,y+18*s,HU[3]) for i in range(n-1)]
# ================= 51 LA CATRINA
VT=[(255,150,210),(206,44,130),(150,28,104),(96,16,76)];VM=[(160,120,220),(96,60,170),(66,38,130),(40,22,88)]
@jefe('j51',None,(150,150,160),(CX-22,CX+20),('gira',None),('ruge',lambda im,f,dx,j:chorro(im,f,petal,9,CX-30,GY-62,5.4,-1.6,.16,11,1.4,2)),('ruge',lambda im,f,dx,j:(columnas(im,f,mano,25,8,CX-58,-18,1.5,20),[golpe(im,x,y-20,f-30-i*1.7,2.3,(255,190,80)) for i,(x,y) in enumerate(ZON[:7])])),col=(255,190,80),hit=(16,24,35))
def j51(l,s):
    a=s.m;b=1.2*sin(s.t/36*2*pi);t=s.t*2*pi/36;w=2.4*sin(t);k=max(0,1-abs(s.j+4)/7) if s.atk else 0
    # vestido
    l.p([(CX-13,72+b),(CX+12,72+b),(CX+24,90),(CX+46+w,117),(CX-48+w,117),(CX-26,90)],VT[1]);l.p([(CX-13,72+b),(CX-6,72+b),(CX-16,92),(CX-34+w,117),(CX-48+w,117),(CX-26,90)],VT[0]);l.p([(CX+6,72+b),(CX+12,72+b),(CX+24,90),(CX+46+w,117),(CX+26+w,117),(CX+12,92)],VT[2]);n=9
    for q,(y,x0,x1,c) in enumerate(((92,-28,25,VM[1]),(104,-38,35,OR[1]))):
        for i in range(n):u=i/n;v=(i+1)/n;l.p([(CX+x0+(x1-x0)*u+w*.6,y),(CX+x0+(x1-x0)*v+w*.6,y),(CX+x0+(x1-x0)*v+w*.6,y+5),(CX+x0+(x1-x0)*(u+v)/2+w*.6,y+9),(CX+x0+(x1-x0)*u+w*.6,y+5)],c if i<n-2 else tuple(int(z*.72) for z in c));l.px(CX+x0+(x1-x0)*(u+v)/2+w*.6,y+3,BL)
    [l.e(CX-46+i*10.2+w,117,6,4,BL if i<7 else HU[2]) for i in range(10)]
    l.p([(CX-13,54+b),(CX+12,54+b),(CX+9,74+b),(CX-10,74+b)],VT[1]);l.p([(CX+5,54+b),(CX+12,54+b),(CX+9,74+b),(CX+5,74+b)],VT[3]);[l.ln([(CX-7,58+q*5+b),(CX+6,58+q*5+b)],HU[1],2) for q in range(3)];l.r(CX-11,72+b,CX+10,75+b,OR[1]);flor(l,CX-2,56+b,5,PC[2],PC[0])
    # brazo de atras con flor
    l.ln([(CX+13,58+b),(CX+28,68+b),(CX+34,56+b-w)],HU[2],4);l.ln([(CX+12,57+b),(CX+24,64+b)],VT[2],6);l.e(CX+34,54+b-w,4,4,HU[1]);l.ln([(CX+35,50+b-w),(CX+40,34+b-w)],HJ[1],2);flor(l,CX+40,31+b-w,7,NAR)
    craneo(l,CX-1,30+b,.98,a,s.o)
    # sombrero
    l.e(CX+1,8+b,46,8,VM[2]);l.e(CX-3,6+b,42,6,VM[1]);l.e(CX-14,4+b,20,2.6,VM[0]);l.p([(CX-21,5+b),(CX-17,-11+b),(CX+16,-12+b),(CX+21,5+b)],VM[1]);l.p([(CX-21,5+b),(CX-17,-11+b),(CX-10,-11+b),(CX-13,5+b)],VM[0]);l.p([(CX+9,-12+b),(CX+16,-12+b),(CX+21,5+b),(CX+12,5+b)],VM[2]);l.r(CX-21,0+b,CX+20,4+b,VT[1]);[flor(l,CX+x,y+b,r,c) for x,y,r,c in((-20,-1,7,PC[0]),(-9,-4,8,NAR),(4,-3,7.4,PC[2]),(15,-1,7,PC[4]))]
    for i,(x,h) in enumerate(((20,-14),(27,-9),(32,-2))):l.p([(CX+14,-3+b),(CX+x-3,h+b-w*.4),(CX+x+3,h-3+b-w*.4),(CX+20,2+b)],(VT[0],PC[1],VT[1])[i])
    [l.e(CX-44+i*11,11+b+(abs(i-4)*-.4),2,2,OR[1]) for i in range(9)]
    # brazo con abanico
    x,y=CX-34-10*k,74+b-22*k;l.ln([(CX-13,58+b),(CX-26,68+b),(x,y)],HU[1],4);l.ln([(CX-12,57+b),(CX-24,65+b)],VT[1],7);l.e(x,y,4.4,4.4,HU[0]);e0=2.2-.5*k
    for i in range(7):
        e=e0+i*.29+.05*sin(t);l.p([(x,y),(x+cos(e)*24,y-sin(e)*24),(x+cos(e+.29)*24,y-sin(e+.29)*24)],(VM[1],VT[1])[i%2]);l.p([(x+cos(e)*18,y-sin(e)*18),(x+cos(e)*24,y-sin(e)*24),(x+cos(e+.29)*24,y-sin(e+.29)*24),(x+cos(e+.29)*18,y-sin(e+.29)*18)],OR[1 if i%2 else 0])
# ================= 52 DON HUESOS, EL TAQUERO
def tacoV(l,x,y,i,k):
    c=VE;l.p([(x-10,y+5),(x-9,y-2),(x-3,y-7),(x+4,y-7),(x+9,y-2),(x+10,y+5)],(250,206,110));l.p([(x+4,y-7),(x+9,y-2),(x+10,y+5),(x+5,y+5)],(206,146,60));[l.e(x+q,y-7+abs(q)*.4,2.6,2.2,c[1 if q%2 else 2]) for q in(-6,-3,0,3,6)];l.p([(x+8,y-3),(x+17+int(k)%3*2,y),(x+8,y+4)],c[1])
def machete(l,x,y,i,k):l.p([(x-5,y-26),(x+4,y-26),(x+5,y-6),(x-1,y+3),(x-6,y-4)],AC[1]);l.p([(x-5,y-26),(x-2,y-26),(x-3,y-2),(x-6,y-4)],AC[0]);l.r(x-3,y-37,x+2,y-26,MA[2]);l.r(x-3,y-37,x-2,y-26,MA[0]);l.r(x-6,y-28,x+5,y-26,OR[1])
VF=((40,150,90),(110,236,140),(236,255,220))
def fi52(im,x,y,j,i):golpe(im,x,y-6,j,2.4,VE[1]);det(im,lambda l:llama(l,x,y+3,24*(1-j/10),34*(1-j/10),j,VF),(16,60,46)) if j>1 else None
@jefe('j52',None,(150,150,160),(CX-22,CX+20),('embiste',None),('ruge',lambda im,f,dx,j:chorro(im,f,tacoV,7,CX-28,GY-74,5.6,-1.6,.17,11,1.7,1.8)),('ruge',lambda im,f,dx,j:cae(im,f,machete,ZON,22,2,180,13,fi52)),col=(130,250,150),hit=(16,24,35))
def j52(l,s):
    a=s.m;b=1.2*sin(s.t/36*2*pi);t=s.t*2*pi/36;co=getattr(s,'cortina',1);k=max(0,1-abs(s.j+4)/7) if s.atk else 0;P=[(196,130,230),(128,64,176),(90,40,134),(56,24,92)]
    [l.r(CX+x,14,CX+x+4,84,AC[2]) for x in(-46,42)];l.r(CX-42,20,CX+42,84,(34,22,48));[l.r(CX-40+i*17,26,CX-28+i*17,34,((120,60,140),(50,130,130),(170,60,100),(120,60,140),(50,130,130))[i]) for i in range(5)];l.r(CX-42,36,CX+42,38,P[3])
    if co>0:
        # trompo chico con fuego verde
        x=CX+30;[llama(l,x+q,82,10,34+q,t*2+q,VF) for q in(-6,7)];l.r(x,40,x+1,84,AC[1]);[l.r(x-4-i*1.3,78-i*4.4,x+5+i*1.3,81-i*4.4,CN[1 if i%2 else 2]) for i in range(8)];l.e(x,43,5,5.4,OR[1]);[l.p([(x-2+d,40),(x+d*2,33),(x+2+d,40)],HJ[1]) for d in(-2,0,2)]
        # taquero
        y0=46+b-26*k*0;l.p([(CX-26,84),(CX-22,66+b),(CX+12,66+b),(CX+16,84)],BL);l.p([(CX+4,66+b),(CX+12,66+b),(CX+16,84),(CX+8,84)],HU[2]);l.p([(CX-16,66+b),(CX+6,66+b),(CX-5,74+b)],UN[1])
        craneo(l,CX-6,42+b,.94,a,s.o,1,0);[l.p([(CX-6+d*2,63+b+12*a),(CX-6+d*12,60+b+12*a),(CX-6+d*18,65+b+12*a)],HN[1]) for d in(-1,1)] if 0 else [l.p([(CX-6,57+b),(CX-6+d*10,55+b),(CX-6+d*18,59+b),(CX-6+d*20,54+b),(CX-6+d*9,60+b)],HN[1]) for d in(-1,1)]
        l.p([(CX-26,24+b),(CX-24,12+b),(CX+12,12+b),(CX+15,24+b)],BL);l.p([(CX+4,12+b),(CX+12,12+b),(CX+15,24+b),(CX+6,24+b)],HU[2]);l.r(CX-26,20+b,CX+14,24+b,UN[1]);l.r(CX-26,20+b,CX+2,20+b,UN[0])
    # toldo
    n=8
    for i in range(n):x0=CX-54+i*13.5;c=(P[1],BL)[i%2];c=c if i<6 else tuple(int(v*.76) for v in c);l.p([(CX-46+i*11.5,0),(CX-46+(i+1)*11.5,0),(x0+13.5,17),(x0,17)],c);l.e(x0+6.75,17,6.8,4.4,c)
    l.r(CX-46,-3,CX+46,1,P[2]);l.r(CX-46,-3,CX+30,-3,P[0]);l.r(CX-28,-18,CX+27,-4,(26,16,40));l.r(CX-28,-18,CX+27,-17,P[1]);txc(l,CX,-15,'TACOS',VE[1] if int(s.t/3)%11 else VE[3],2)
    # cortina
    if co<1:
        yb=22+(84-22)*(1-co);l.r(CX-42,20,CX+42,yb,AC[2]);[l.r(CX-42,y,CX+42,y+1,AC[1] if (y//2)%2 else AC[3]) for y in range(22,int(yb),4)];l.r(CX-42,yb-3,CX+42,yb,AC[3]);l.r(CX-5,yb-4,CX+5,yb-1,OR[1])
    # mostrador
    l.r(CX-52,84,CX+52,112,P[1]);l.r(CX-52,84,CX-49,112,P[0]);l.r(CX+38,84,CX+52,112,P[2]);l.r(CX-56,81,CX+56,86,AC[1]);l.r(CX-56,81,CX+34,82,AC[0]);l.r(CX+36,83,CX+56,86,AC[2]);[l.p([(CX-52+i*13,87),(CX-39+i*13,87),(CX-45.5+i*13,96)],(OR[1],PC[0],PC[1])[i%3]) for i in range(8)]
    l.e(CX-2,102,7,6,HU[1]);l.r(CX-6,105,CX+2,110,HU[1]);[l.e(CX-2+d*3,102,2,2,P[3]) for d in(-1,1)];[l.ln([(CX-2+d*10,108),(CX-2+d*24,99)],HU[1],3) for d in(-1,1)];[l.p([(CX-46+i*8,81),(CX-43+i*8,76),(CX-39+i*8,81)],(250,206,110)) for i in range(3)];[l.r(CX+x,72,CX+x+4,81,c) for x,c in((44,UN[1]),(50,HJ[1]))]
    v=s.t*(.4 if s.atk else 0)
    for x in(-34,34):l.e(CX+x,115,11,11,HN[2]);l.e(CX+x,115,8.6,8.6,OR[1],2);[l.ln([(CX+x,115),(CX+x+cos(v+q*pi/3)*7,115+sin(v+q*pi/3)*7)],OR[2]) for q in range(6)];l.e(CX+x,115,2.4,2.4,OR[0])
    if co>=1 or getattr(s,'manos',0):   # brazos con cuchillos sobre la barra
        for d in(1,-1):
            q=k if d<0 else k*.7;x,y=CX-6+d*(32+8*q),70+b-10*q+1.6*sin(t+d);l.ln([(CX-6+d*16,72+b),(CX-6+d*26,78+b),(x,y)],BL if d<0 else HU[2],6);l.e(x,y,4.4,4.4,HU[1]);B.cuch(l,x+d*1,y-2,(-pi+.75-1.0*q) if d<0 else (-.75+.8*q),26)
# ================= 53 EL GRAN PIANO
PN=[(150,140,180),(62,54,90),(42,36,66),(24,20,42)]
def nota(l,x,y,i,k):
    c=PC[(i*2)%6];l.e(x-3,y+4,4.4,3.6,c);l.r(x,y-10,x+2,y+4,c)
    if i%2:l.e(x+9,y+2,4.4,3.6,c);l.r(x+12,y-12,x+14,y+2,c);l.p([(x,y-10),(x+14,y-13),(x+14,y-9),(x,y-6)],c)
    else:l.p([(x+2,y-10),(x+9,y-5),(x+8,y+1),(x+2,y-4)],c)
def tecla(l,x,y,u,i,k):
    h=(58+(i*37)%26)*u;n=i%3==2;c=(HN[1],HN[0],HN[2]) if n else ((250,248,240),BL,(200,196,210));l.r(x-7,y-h,x+7,y+5,c[0]);l.r(x-7,y-h,x-5,y+5,c[1]);l.r(x+4,y-h,x+7,y+5,c[2]);l.r(x-7,y-h,x+7,y-h+2,c[1]);l.p([(x-7,y-h),(x-3,y-h-4),(x+10,y-h-4),(x+7,y-h)],c[1]);[l.r(x-3,y-h+8,x+2,y-h+12,PC[i%6])]
def fu53(im,f,dx,j):
    columnas(im,f,tecla,25,9,CX-58,-16,1.4,18);[golpe(im,x,y-24,f-30-i*1.6,2.2,PC[i%6]) for i,(x,y) in enumerate(ZON[:7])]
    for i in range(8):
        k=f-26-i*2.6
        if 0<k<20:det(im,lambda l:nota(l,CX-60-i*15+6*sin(k*.5),GY-50-k*4.6,i,k))
@jefe('j53',None,(150,150,160),(CX-22,CX+20),('muerde',None),('ruge',lambda im,f,dx,j:chorro(im,f,nota,7,CX-34,GY-52,5.2,-1.0,.05,11,1.7,2.4)),('ruge',fu53),col=(200,160,255),hit=(16,23,35))
def j53(l,s):
    a=s.m;b=1.2*sin(s.t/36*2*pi);t=s.t*2*pi/36;ta=getattr(s,'tapa',1);w=2*sin(t)
    for x,y0,c in((40,86,PN[2]),(-34,96,PN[1]),(12,98,PN[1])):l.p([(CX+x-6,y0),(CX+x+6,y0),(CX+x+3,114),(CX+x-3,114)],c);l.r(CX+x-5,112,CX+x+5,115,OR[1]);l.e(CX+x,117,3,3,HN[2])
    # tapa abierta
    q=ta;l.p([(CX-26,42+b),(CX+52,34+b),(CX+58,34+b-46*q+w*q),(CX+30,30+b-52*q+w*q),(CX-6,34+b-44*q+w*q),(CX-30,38+b-20*q)],PN[1]);l.p([(CX-26,42+b),(CX+52,34+b),(CX+54,34+b-38*q+w*q),(CX+28,30+b-44*q+w*q),(CX-6,34+b-36*q+w*q),(CX-26,38+b-16*q)],(150,34,64));l.p([(CX-6,34+b-36*q+w*q),(CX-26,38+b-16*q),(CX-26,42+b),(CX-14,41+b)],(206,64,90));l.ln([(CX+44,36+b),(CX+48,8+b+26*(1-q))],AC[1],2);[l.ln([(CX-20+i*9,41-i*.8+b),(CX-6+i*8,36-i*.7+b)],OR[1]) for i in range(7)]
    l.p([(CX-32,42+b),(CX+54,34+b),(CX+60,50),(CX+54,88),(CX+22,98),(CX-40,98),(CX-42,56)],PN[1]);l.p([(CX+22,52),(CX+54,34+b),(CX+60,50),(CX+54,88),(CX+22,98)],PN[2]);l.p([(CX+44,40+b),(CX+54,34+b),(CX+60,50),(CX+54,88),(CX+44,92)],PN[3]);l.p([(CX-32,42+b),(CX+54,34+b),(CX+56,38+b),(CX+22,48+b),(CX-36,48+b)],PN[0]);l.r(CX-41,48+b,CX+23,66+b,PN[1]);l.r(CX-41,48+b,CX+23,49+b,PN[0]);[l.ln([(CX+30+i*7,54),(CX+35+i*7,48)],PN[0]) for i in range(3)]
    ojosG(l,CX-34,CX-3,50+b,s.o,17,11);g=17*a
    # teclado como dientes
    l.r(CX-46,67+b,CX+26,96+g*.6,NG);l.r(CX-36,84+g*.5,CX+16,90+g*.6,(214,60,90)) if a>.25 else None;n=9;z=72/n
    for i in range(n):x=CX-46+i*z;l.r(x,67+b,x+z-1.4,80+b+(i%2),BL if i<7 else HU[2]);l.r(x,79+b,x+z-1.4,80+b+(i%2),HU[2])
    [l.r(CX-46+(i+1)*z-2.6,67+b,CX-46+(i+1)*z+1.6,74+b,HN[2]) for i in range(n-1) if i%7 not in(2,6)]
    y=88+g*.6;[l.r(CX-46+i*z,y,CX-46+i*z+z-1.4,y+8,BL if i<7 else HU[2]) for i in range(n)] if 1 else 0;l.r(CX-50,y+7,CX+29,y+13,PN[1]);l.r(CX-50,y+7,CX+29,y+8,PN[0]);l.r(CX+18,y+8,CX+29,y+13,PN[3]);[l.r(CX+d,62+b,CX+d+5,y+9,PN[1 if d<0 else 2]) for d in(-51,25)];l.r(CX-51,62+b,CX-50,y+9,PN[0]);l.r(CX-51,62+b,CX+30,66+b,OR[1]);l.r(CX+18,62+b,CX+30,66+b,OR[2])
    # candelabro
    x=CX+38;l.r(x-1,14+b,x+1,38+b,OR[1]);l.ln([(x-10,18+b),(x-10,24+b),(x,28+b),(x+10,24+b),(x+10,18+b)],OR[1],2);[(l.r(x+d-2,8+b+abs(d)*.3,x+d+2,17+b,BL),llama(l,x+d,9+b+abs(d)*.3,5,10,s.t*.5+d)) for d in(-10,0,10)]
# ================= 54 EL GRAN PASTEL
RS=[(255,226,240),(255,168,204),(230,116,166),(176,70,130)];VA=[(255,250,224),(255,228,164),(228,184,112),(170,124,80)];MN=[(230,255,250),(166,232,222),(110,186,184),(66,130,140)];CB=((250,246,250),(226,56,86))
crem=lambda l,x,y,i,k:(l.e(x,y+2,8,5,RS[2] if i%2 else VA[2]),l.e(x,y,7.4,5,RS[1] if i%2 else VA[0]),l.e(x-.5,y-4,5,3.6,RS[1] if i%2 else VA[0]),l.e(x-1,y-7,2.6,2.4,RS[0] if i%2 else BL),l.e(x,y-10,2.4,2.4,UN[1]))
def velaD(l,x,y,i,k):   # vela gigante que cae
    c=PC[i%6];l.r(x-6,y-36,x+6,y+2,c);l.r(x-6,y-36,x-4,y+2,BL);[l.p([(x-6,y-6-q*9),(x+6,y-11-q*9),(x+6,y-8-q*9),(x-6,y-3-q*9)],BL) for q in range(4)];llama(l,x,y-36,11,18,k*.6)
def rollo(l,x0,x1,y0,y1,c,gota=1,sd=0):   # piso de pastel con betun que escurre
    l.r(x0,y0,x1,y1,c[1]);l.r(x0,y0,x0+3,y1,c[0]);l.r(x1-(x1-x0)*.2,y0,x1,y1,c[2]);l.r(x1-3,y0,x1,y1,c[3]);l.e((x0+x1)/2,y0,(x1-x0)/2+1,4.6,BL);n=max(3,int((x1-x0)/9));z=(x1-x0)/n;[(l.r(x0+i*z+.5,y0,x0+(i+1)*z-1.5,y0+4+((i*5+sd)%4)*2,BL if i<n-1 else HU[2]),l.e(x0+(i+.5)*z-.5,y0+4+((i*5+sd)%4)*2,z*.5-1,3,BL if i<n-1 else HU[2])) for i in range(n)]
@jefe('j54','G',(230,130,170),(CX-24,CX+22),('aplasta',lambda im,f,dx,j:chis(im,f,CX-60,GY-8,[RS[1],VA[0],BL],10,16,1.6)),('escupe',lambda im,f,dx,j:chorro(im,f,crem,7,CX-28,GY-46,5.2,-2.3,.19,11,1.7,1.9)),('ruge',lambda im,f,dx,j:cae(im,f,velaD,ZON,22,2,180,12,lambda im,x,y,j,i:(golpe(im,x,y-6,j,2.4,PC[i%6]),det(im,lambda l:(velaD(l,x,y+3,i,j)),OL) if j<8 else None))),col=(255,170,210),hit=(16,24,36))
def j54(l,s):
    a=s.m;b=1.4*sin(s.t/36*2*pi);t=s.t;k=max(0,1-abs(s.j+5)/7) if s.atk else 0;fu=getattr(s,'fuego',1)
    for d in(1,-1):   # brazos de baston
        x=CX+d*48;h=-16*k;P=[(CX+d*36,84),(x,80+h*.4),(x+d*2,66+h),(x-d*3,56+h),(x-d*11,58+h),(x-d*11,66+h)];Q=curva(P,22);l.ln(Q,CB[0] if d<0 else HU[2],8);[l.ln([Q[i],Q[min(len(Q)-1,i+1)]],CB[1] if d<0 else UN[2],8) for i in range(1,len(Q),4)]
    rollo(l,CX-40,CX+38,82,117,RS,1,2);[l.e(CX-36+i*10.4,116,6,4,BL if i<6 else HU[2]) for i in range(8)]
    rollo(l,CX-30,CX+28,46+b*.6,82,VA,1,1);rollo(l,CX-19,CX+17,22+b,47+b*.6,MN,1,3)
    [(l.e(CX+x,y,5,5,UN[1]),l.e(CX+x-1.6,y-1.8,1.8,1.6,UN[0])) for x,y in((-35,79),(33,79))];[(l.e(CX+x,y+b*.6,4.4,4.4,UN[1]),l.e(CX+x-1.4,y-1.6+b*.6,1.6,1.4,UN[0])) for x,y in((-25,43),(23,43))]
    for x,c in((-12,PC[0]),(-1,PC[1]),(10,PC[2])):l.r(CX+x-2,5+b+abs(x)*.2,CX+x+2,21+b,c);l.r(CX+x-2,5+b+abs(x)*.2,CX+x-2,21+b,BL);[l.r(CX+x-2,9+q*5+b,CX+x+2,10+q*5+b,BL) for q in range(3)];(llama(l,CX+x,5+b+abs(x)*.2,8,16*fu,t*.45+x) if fu>0 else None)
    l.p([(CX-27,51+b*.6),(CX-6,59+b*.6),(CX-6,55+b*.6),(CX-24,46+b*.6)],VA[3]);l.p([(CX+25,51+b*.6),(CX+3,59+b*.6),(CX+3,55+b*.6),(CX+22,46+b*.6)],VA[3]);ojosG(l,CX-24,CX+5,57+b*.6,s.o,15,11);bocaG(l,CX-24,76,CX+20,a,7,7,24,(96,26,60),(250,110,150));R=R_(6);[l.r(CX+x,y,CX+x+2,y,PC[i%6]) for i,(x,y) in enumerate([(R.randint(-37,33),R.randint(100,111)) for _ in range(12)]) if abs(x)>24 or a<.3]
# ================= 55 DJ CARAMELO
GO=[(255,190,200),(240,60,110),(190,34,96),(124,18,76)]
def disco(l,x,y,i,k):w=(9,6,2,6)[int(i+k*.7)%4];c=PC[i%6];l.e(x,y,w,9,HN[2]);l.e(x,y,w*.72,6.6,HN[1]);l.e(x,y,w*.42,4,c);l.e(x-w*.4,y-4,w*.2,2,HN[0])
def ecua(l,x,y,u,i,k):
    n=int((5+(i*5)%6)*u*1.3)+1;[(l.r(x-7,y-q*7-3,x+7,y-q*7+2,(PC[1],PC[1],PC[3],PC[3],PC[2],PC[2],PC[5],PC[0],PC[0],PC[4],PC[4])[min(10,q)]),l.r(x-7,y-q*7-3,x+4,y-q*7-3,BL)) for q in range(n)]
def fu55(im,f,dx,j):
    for i in range(4):
        k=f-20-i*5
        if 0<=k<16:l=L();r=10+k*9;l.e(CX-8,GY-58,r,r*.62,PC[(1,0,4,2)[i]],3);n=np.array(l.i);n[:,int(CX-10):]=0;n[GY+6:]=0;im.alpha_composite(orilla(Image.fromarray(n,'RGBA'),(60,20,70)))
    columnas(im,f,ecua,26,8,CX-62,-18,1.4,18);[golpe(im,x,y-20,f-30-i*1.7,2.2,PC[i%6]) for i,(x,y) in enumerate(ZON[:7])]
@jefe('j55',None,(150,150,160),(CX-22,CX+20),('aplasta',None),('ruge',lambda im,f,dx,j:chorro(im,f,disco,7,CX-30,GY-62,5.8,-1.0,.08,11,1.7,2.2)),('ruge',fu55),col=(255,130,200),hit=(16,24,35))
def j55(l,s):
    a=s.m;t=s.t*2*pi/18;b=2.2*abs(sin(t/2*1))*1.0-1;k=max(0,1-abs(s.j+4)/7) if s.atk else 0;q=int(s.t/3)
    # oso de gomita
    [l.e(CX+d*20-1,10+b,9,9,GO[1 if d<0 else 2]) for d in(-1,1)];[l.e(CX+d*20-1,11+b,5,5,GO[0]) for d in(-1,1)];l.p([(CX-26,60+b),(CX+24,60+b),(CX+30,88),(CX-32,88)],GO[1]);l.p([(CX+12,60+b),(CX+24,60+b),(CX+30,88),(CX+14,88)],GO[2]);l.e(CX-10,74,12,10,GO[0]);l.e(CX-8,76,12,10,GO[1])
    for d in(1,-1):   # brazos
        h=(-20*k-5*max(0,sin(t/2+d)));l.ln([(CX+d*24,66+b),(CX+d*38,70+h*.4),(CX+d*36,82+h)],GO[1 if d<0 else 2],13);l.e(CX+d*36,82+h,7.4,7,GO[1 if d<0 else 2]);l.e(CX+d*36-2,80+h,3,2.6,GO[0])
    l.e(CX,32+b,31,28,GO[2]);l.e(CX-1,31+b,30,27,GO[1]);l.e(CX-10,18+b,14,8,GO[0]);l.p([(CX+14,56+b),(CX+26,46+b),(CX+30,32+b),(CX+25,18+b),(CX+21,38+b)],GO[3]);l.e(CX-5,44+b,16,10,(255,120,150));l.e(CX-8,38+b,4.6,3,GO[3]);l.e(CX-20,14+b,3,2,BL)
    P=curva([(CX-31,28+b),(CX-24,2+b),(CX,-8+b),(CX+23,2+b),(CX+30,28+b)],20);l.ln(P,AC[2],6);l.ln(P,AC[0],2);[(l.rr(CX+d*31-6,18+b,CX+d*31+5,42+b,HN[1]),l.r(CX+d*31-6,19+b,CX+d*31-5,41+b,HN[0]),l.e(CX+d*31,30+b,3.6,7,(PC[1],PC[2],PC[0])[q%3])) for d in(-1,1)]
    ojosG(l,CX-22,CX+3,22+b,s.o,14,10);bocaG(l,CX-20,44+b,CX+11,a,6,5,17,(90,10,56),(255,190,210))
    # cabina con tornamesas de dona y paleta
    C=[(210,255,250),(120,216,220),(74,164,184),(44,108,140)];l.p([(CX-52,86),(CX+50,86),(CX+54,96),(CX-58,96)],HN[1]);l.p([(CX-52,86),(CX+50,86),(CX+51,88),(CX-53,88)],HN[0])
    for x,c in((-32,GO[1]),(30,PC[2])):l.e(CX+x,90,17,5.6,HN[2]);l.e(CX+x,89,15.4,4.6,(226,164,104));l.e(CX+x,88.6,13.4,3.8,c);l.e(CX+x,88.8,4,1.4,HN[2]);e=s.t*.35;[l.px(CX+x+cos(e+i*1.05)*9,88.6+sin(e+i*1.05)*2.7,BL) for i in range(6)]
    [l.r(CX-9+i*5,87-(i+q)%3,CX-7+i*5,91,PC[i]) for i in range(4)];l.r(CX-56,96,CX+53,119,C[1]);l.r(CX-56,96,CX-53,119,C[0]);l.r(CX+40,96,CX+53,119,C[2]);l.r(CX-56,117,CX+53,119,C[3]);[l.e(CX-52+i*9.6,97,5.6,4.4+(i*3)%4,BL if i<9 else HU[2]) for i in range(11)]
    for i in range(9):h=int(2+2.6*abs(sin(s.t*.4+i*1.3))+(1 if s.atk else 0));[l.r(CX-38+i*9,115-z*3.4,CX-32+i*9,116.6-z*3.4,(PC[0],PC[0],PC[4],PC[4],PC[1],PC[1])[min(5,z)]) for z in range(h)]
