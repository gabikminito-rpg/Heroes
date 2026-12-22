"""jefes 31 a 40: cuerpos, ataques y ultis"""
from motorj import *
import j21 as A
bola,tronco,torre,cuervo,hueso,HU,RC,VD,AR=A.bola,A.tronco,A.torre,A.cuervo,A.hueso,A.HU,A.RC,A.VD,A.AR
NM=[(150,156,186),(84,90,122),(56,60,92),(36,38,66)]
def carrete(l,x,y,r,t,c=NM,w=2):
    l.e(x+3,y,r,r,c[3]);l.e(x,y,r,r,c[1]);l.e(x,y,r,r,c[0],w);l.e(x,y,r-w-2,r-w-2,c[2],1.4)
    for i in range(5):q=t+i*1.2566;l.e(x+cos(q)*r*.54,y+sin(q)*r*.54,r*.24,r*.24,NG)
    l.e(x,y,r*.2,r*.2,OR[1]);l.e(x-1,y-1,r*.08,r*.08,OR[0])
def cinta(l,P,w=5):
    l.ln(P,(44,40,54),w+5);l.ln(P,(226,192,134),w-1)
    for i in range(len(P)-1):
        (x0,y0),(x1,y1)=P[i],P[i+1];d=max(.1,math.hypot(x1-x0,y1-y0));nx,ny=-(y1-y0)/d,(x1-x0)/d;q=w*.5+1.2;l.px(x0+nx*q,y0+ny*q,BL);l.px(x0-nx*q,y0-ny*q,BL)
        if i%4==0:l.ln([(x0+nx*w*.4,y0+ny*w*.4),(x0-nx*w*.4,y0-ny*w*.4)],(44,40,54),1)
LZ=((236,206,110),(255,236,170),(255,255,246))
# ================= 31 EL PROYECTOR
def fu31(im,f,dx,j):
    haz(im,CX-58,GY-58,CX-160,GY-10,j,26,LZ,17,0)
    for i,(x,y) in enumerate(ZON):golpe(im,x,y-8,j-5-i*1.7,2,(255,226,130))
@jefe('j31','G',(90,60,56),(CX-22,CX+18),('embiste',None),('ruge',lambda im,f,dx,j:(haz(im,CX-54,GY-58,CX-164,GY-16,f-13,22,LZ,8),)),('ruge',fu31),col=(255,236,150),hit=(16,20,34))
def j31(l,s):
    a=s.m;t=s.t*(.4 if s.atk else 2*pi/180);b=1.4*sin(s.t/36*2*pi);k=(s.atk and s.modo!='a1' and s.j>-7 and s.j<8)
    for x0,x1 in((-12,-30),(10,30),(0,4)):l.ln([(CX+x0,92),(CX+x1,119)],MA[2 if x0==0 else 1],7);l.ln([(CX+x0-2,92),(CX+x1-2,119)],MA[0 if x0!=0 else 1],1)
    carrete(l,CX+22,26+b,20,t*1.2);carrete(l,CX-14,22+b,22,t);cinta(l,[(CX+36,40+b),(CX+42,54),(CX+38,66)],3)
    caja3(l,CX-30,46+b,56,44,14,7,NM);l.r(CX-28,84+b,CX+24,87+b,OR[1]);l.r(CX-28,84+b,CX+24,84+b,OR[0]);[l.r(CX+29,50+i*6+b,CX+37,52+i*6+b,NM[2]) for i in range(5)]
    l.p([(CX-30,54+b),(CX-44,50+b),(CX-44,80+b),(CX-30,76+b)],AC[2]);l.p([(CX-30,54+b),(CX-44,50+b),(CX-44,58+b),(CX-30,60+b)],AC[0]);l.r(CX-50,46+b,CX-44,84+b,AC[1]);l.r(CX-50,46+b,CX-49,84+b,AC[0]);l.r(CX-45,47+b,CX-44,84+b,AC[3]);l.e(CX-50,65+b,4.6,16,(255,240,170) if k else (90,180,220));l.e(CX-51,60+b,1.8,5,BL)
    ojosG(l,CX-26,CX+4,52+b,s.o,14,10);bocaG(l,CX-26,68+b,CX+20,a,7,6,15,NG,(230,80,90));l.e(CX+34,82+b,3,3,(255,70,70) if int(s.t/6)%2 or s.atk else (110,30,44))
# ================= 32 TIRANO DE PELÍCULA
def fu32(im,f,dx,j):
    columnas(im,f,lambda l,x,y,u,i,k:(cinta(l,[(x+4*sin(q*.6+k*.5),y-q*7*u) for q in range(9)],8)),26,7,CX-62,-19,1.5,15)
    for i,(x,y) in enumerate(ZON[:6]):golpe(im,x,y-26,j-3-i*2,2.2,(255,214,90))
def estre(l,x,y,i,k):l.p([(x+cos(k*.3+q*pi/5)*(8 if q%2==0 else 3.6),y+sin(k*.3+q*pi/5)*(8 if q%2==0 else 3.6)) for q in range(10)],OR[1]);l.e(x-1,y-1,2,2,OR[0])
@jefe('j32','G',(80,84,116),(CX-18,CX+22),('muerde',None),('ruge',lambda im,f,dx,j:chorro(im,f,estre,6,CX-38,GY-66,5.6,-1.9,.2,11,1.9,1.8)),('ruge',fu32),col=OR[1],hit=(16,24,36))
def j32(l,s):
    a=s.m;t=s.t*(.4 if s.atk else 2*pi/180);b=1.4*sin(s.t/36*2*pi)
    carrete(l,CX+30,58,20,t);cinta(l,[(CX+40,74),(CX+50+2*sin(s.t*.3),84),(CX+44,98),(CX+54,106),(CX+48+2*sin(s.t*.3+1),116)],5);caja3(l,CX-14,70,46,44,12,7,NM);l.r(CX-14,106,CX+32,109,OR[1]);[l.r(CX+18,76+i*6,CX+28,78+i*6,NM[2]) for i in range(4)]
    l.p([(CX-10,80),(CX-10,96),(CX-3,88)],(224,60,70));l.p([(CX+8,80),(CX+8,96),(CX+1,88)],(224,60,70));l.e(CX-1,88,3,3,(255,130,120))
    l.ln([(CX-12,92),(CX-26,96),(CX-30,88+b)],HU[1],5);l.p([(CX-44,76+b),(CX-32,82+b),(CX-32,92+b),(CX-46,98+b)],(224,60,70));l.r(CX-32,83+b,CX-24,91+b,BL);l.p([(CX-46,75+b),(CX-43,75+b),(CX-44,99+b),(CX-47,99+b)],(255,150,140))
    y=b+14-6*a*.5;g=15*a;l.p([(CX+20,24+y),(CX+28,34+y),(CX+24,50+y),(CX+8,56+y),(CX-38,50+y),(CX-50,46+y),(CX-52,36+y),(CX-44,28+y),(CX-22,24+y),(CX-12,14+y),(CX+8,12+y)],HU[1]);l.p([(CX-52,36+y),(CX-44,28+y),(CX-22,24+y),(CX-12,14+y),(CX+8,12+y),(CX-4,18+y),(CX-16,28+y),(CX-40,33+y)],HU[0]);l.p([(CX+8,12+y),(CX+20,24+y),(CX+28,34+y),(CX+24,50+y),(CX+8,56+y),(CX+14,38+y)],HU[2]);l.e(CX-46,36+y,2.6,2.4,NG);l.e(CX-30,34+y,5,4,HU[3])
    l.p([(CX-34,22+y),(CX+30,14+y),(CX+31,18+y),(CX-33,27+y)],(150,30,56)) if 0 else None
    l.e(CX+6,9+y,25,8,(150,30,56));l.e(CX+2,5+y,21,7,(206,46,76));l.e(CX-4,3+y,12,3,(246,110,130));l.r(CX+4,-6+y,CX+6,0+y,(150,30,56))
    carrete(l,CX-1,31+y,11,t*1.5,AC,2);l.e(CX-1,31+y,5,5,RO[1] if s.o!=1 else AC[2]);l.e(CX-2,30+y,2.4,2.4,RO[2] if s.o!=1 else AC[2]);l.p([(CX-14,20+y),(CX+11,24+y),(CX+11,19+y),(CX-12,15+y)],HU[2])
    if a>.06:l.p([(CX+10,52+y),(CX-38,50+y),(CX-36,54+y+g),(CX+4,56+y+g*.5)],NG)
    N_=(48,46,66);l.p([(CX+20,48+y),(CX+20,58+y+g*.3),(CX+4,64+y+g*.7),(CX-36,64+y+g),(CX-46,57+y+g),(CX-41,53+y+g),(CX+2,54+y+g*.55)],N_);[l.p([(CX-38+i*10,56+y+g*(1-i*.09)),(CX-33+i*10,56+y+g*(1-i*.09)),(CX-37+i*10,63+y+g*(1-i*.09)),(CX-42+i*10,63+y+g*(1-i*.09))],BL) for i in range(5)]
    [l.p([(CX-48+i*8,46.6+y+(i>0)*3),(CX-42+i*8,47+y+(i>0)*3),(CX-45+i*8,54+y+(i%2)*2)],BL) for i in range(7)];[l.p([(CX-40+i*8,54+y+g*(1-i*.08)),(CX-35+i*8,54+y+g*(1-i*.08)),(CX-37.5+i*8,48+y+g*(1-i*.08))],BL) for i in range(5)]
# ================= 33 EL GRAN NEVADO
NV=[(255,255,255),(230,240,252),(184,204,234),(136,160,204)]
bnv=lambda l,x,y,i,k,r=7:(l.e(x,y,r,r,NV[2]),l.e(x-1,y-1,r*.86,r*.86,NV[1]),l.e(x-r*.35,y-r*.4,r*.4,r*.34,NV[0]))
def bolon(l,x,y,r):l.e(x,y,r,r*.94,NV[1]);l.e(x+r*.3,y+r*.3,r*.68,r*.6,NV[2]);l.e(x-r*.04,y-r*.06,r*.82,r*.76,NV[1]);l.e(x-r*.34,y-r*.42,r*.42,r*.3,NV[0]);l.p([(x+r*.55,y+r*.72),(x+r*.96,y+r*.1),(x+r*.86,y-r*.3),(x+r*.8,y+r*.3)],NV[3])
def fu33(im,f,dx,j):
    def ola(l,x,y,u,i,k):h=(46+(i%3)*7)*u;l.e(x,y-h*.45,17,h*.5,NV[1]);l.e(x-5,y-h*.62,10,h*.3,NV[0]);l.e(x+6,y-h*.25,11,h*.28,NV[2]);l.r(x-17,y-3,x+17,y+3,NV[1])
    columnas(im,f,ola,27,8,CX-52,-18,1.5,15);[bnv_(im,f,i) for i in range(5)]
def bnv_(im,f,i):
    k=f-29-i*2.2
    if 0<k<16:l=L();x=CX-50-k*8.6;y=GY-52-i*7+abs(sin(k*.5+i))*-16+k*1.6;bnv(l,x,y,i,k,8+i%3*2);im.alpha_composite(orilla(l.i))
@jefe('j33','G',(120,130,160),(CX-18,CX+16),('aplasta',lambda im,f,dx,j:polvo(im,CX-46,GY,j,9,NV[1],2.6)),('escupe',lambda im,f,dx,j:chorro(im,f,bnv,6,CX-22,GY-84,5.6,-1.2,.15,12,1.9,1.2)),('aplasta',fu33),col=(200,236,255),hit=(16,24,35))
def j33(l,s):
    a=s.m;w=1.6*sin(s.t*.3);b=1.3*sin(s.t/36*2*pi);n=getattr(s,'partes',3);so=getattr(s,'solo',0);P_=lambda q:so==q if so else n>=q;R=[(255,140,130),(222,56,66),(160,32,56)];br=-16*max(0,1-abs(s.j+5)/7) if s.atk else 0
    if P_(3):
        for d in(-1,1):l.ln([(CX+d*24,66),(CX+d*42,54+w*d*.4+br),(CX+d*54,40+w+br)],MA[2 if d>0 else 1],5);[l.ln([(CX+d*49,46+w+br),(CX+d*(49+q),34+w+br+abs(q-6)*.6)],MA[2 if d>0 else 1],2) for q in(0,6,13)]
    if P_(1):bolon(l,CX,92,31)
    if P_(2):bolon(l,CX-1,60+b*.4,24);[(l.e(CX-8,y,3,3,(40,36,54)),l.px(CX-9,y-1,(120,124,150))) for y in(64,74)];l.e(CX-10,88,3.2,3.2,(40,36,54));l.e(CX-8,100,3.2,3.2,(40,36,54))
    if P_(3):
        bolon(l,CX-2,33+b,20);l.p([(CX-20,44+b),(CX+17,44+b),(CX+20,52+b),(CX-1,56+b),(CX-22,51+b)],R[1]);l.p([(CX-20,44+b),(CX+4,45+b),(CX-1,48+b),(CX-20,47+b)],R[0]);l.p([(CX+8,51+b),(CX+20,49+b),(CX+27+w,76),(CX+16+w,79)],R[2]);l.p([(CX+8,51+b),(CX+13,50+b),(CX+20+w,78),(CX+16+w,79)],R[1]);[l.r(CX+16+w+q*3,79-q,CX+17+w+q*3,83-q,R[0]) for q in range(4)]
        T=[(110,114,150),(54,54,84),(36,34,60)];l.e(CX,17+b,27,5,T[1]);l.e(CX-6,15.6+b,17,2,T[0]);l.r(CX-15,-6+b,CX+14,16+b,T[1]);l.r(CX-15,-6+b,CX-12,14+b,T[0]);l.r(CX+8,-6+b,CX+14,16+b,T[2]);l.e(CX-.5,-6+b,14.6,3.4,T[0]);l.r(CX-15,9+b,CX+14,14+b,R[1]);l.r(CX+8,9+b,CX+14,14+b,R[2]);l.p([(CX-10,15+b),(CX+18,20+b),(CX+18,17+b)],NV[1]) if 0 else None
        ojosG(l,CX-17,CX+3,25+b,s.o,11,8);l.p([(CX-3,34+b),(CX-34,38+b),(CX-3,40+b)],(255,140,50));l.p([(CX-3,38+b),(CX-34,38+b),(CX-3,40+b)],(206,96,30));bocaG(l,CX-14,41+b,CX+10,a,5,4,16,NG,(230,80,90))
# ================= 34 LA PERFORADORA
AM=[(255,240,150),(250,196,50),(206,144,30),(140,92,28)]
def broca(l,x,y,L_,r,t,c=AC):   # cono hacia la izquierda con espiral que gira
    n=int(L_)
    for i in range(n):
        u=i/n;h=r*(1-u)**.85+1;X=x-i;q=((i*.22+t)%2.2);l.r(X,y-h,X,y+h,c[1] if q<1.3 else c[3]);l.r(X,y-h,X,y-h*.45,c[0] if q<1.3 else c[2]);l.r(X,y+h*.5,X,y+h,c[2] if q<1.3 else c[3])
roc=lambda l,x,y,i,k:(l.p([(x-8,y+3),(x-6,y-5),(x+1,y-8),(x+8,y-3),(x+7,y+5),(x-2,y+7)],(150,112,92)),l.p([(x-6,y-5),(x+1,y-8),(x+2,y-3),(x-5,y-1)],(200,160,134)),l.p([(x+2,y-3),(x+8,y-3),(x+7,y+5),(x-2,y+7)],(104,74,68)))
rocG=lambda l,x,y,i,k:(l.p([(x-13,y+2),(x-10,y-10),(x+1,y-15),(x+12,y-8),(x+13,y+3),(x+3,y+9),(x-8,y+8)],(150,112,92)),l.p([(x-10,y-10),(x+1,y-15),(x+3,y-6),(x-8,y-2)],(200,160,134)),l.p([(x+3,y-6),(x+12,y-8),(x+13,y+3),(x+3,y+9)],(104,74,68)))
def oruga(l,x0,x1,y0,y1,t):
    l.e(x0+8,(y0+y1)/2,9,(y1-y0)/2,(52,52,70));l.e(x1-8,(y0+y1)/2,9,(y1-y0)/2,(52,52,70));l.r(x0+8,y0,x1-8,y1,(52,52,70));n=int((x1-x0)/8)
    for i in range(n):x=x0+4+(i*8-t*2)%(x1-x0-8);l.r(x,y0,x+3,y0+2,(100,102,128));l.r(x1-(x-x0)-4,y1-2,x1-(x-x0)-1,y1,(100,102,128))
    for i in range(4):x=x0+10+i*(x1-x0-20)/3;l.e(x,(y0+y1)/2,5.4,5.4,(130,134,160));l.e(x,(y0+y1)/2,2.2,2.2,(60,62,84))
@jefe('j34',None,(150,150,160),(CX-22,CX+20),('embiste',lambda im,f,dx,j:(polvo(im,CX+38,GY,f-9,8,(176,140,116),2),chis(im,f,CX-96,GY-40,[(255,226,130),(255,160,60)],9,15,1.3))),('escupe',lambda im,f,dx,j:chorro(im,f,roc,6,CX-50,GY-52,5.4,-2.4,.24,11,1.9,1.8)),('ruge',lambda im,f,dx,j:cae(im,f,rocG,ZON,23,2,170,11,lambda im,x,y,j,i:(golpe(im,x,y-8,j,2.2,(255,200,110)),polvo(im,x,y,j,8,(176,140,116),2.2)))),col=AM[1],hit=(16,24,37))
def j34(l,s):
    a=s.m;v=s.t*(.55 if s.atk else 2.2/12);b=(1 if int(s.t)%4<2 else 0)*(1 if s.atk else 0);oruga(l,CX-34,CX+48,94,119,s.t*(1 if s.atk else 0))
    broca(l,CX-34,64+b,44,23,v);l.r(CX-38,40+b,CX-32,88+b,AC[2]);l.r(CX-38,40+b,CX-37,88+b,AC[0]);l.r(CX-33,40+b,CX-32,88+b,AC[3]);[l.e(CX-35,y+b,1.6,1.6,AC[0]) for y in(45,64,83)]
    caja3(l,CX-32,42+b,52,52,14,8,AM);l.r(CX-32,86+b,CX+20,93+b,(50,48,62));[l.p([(CX-30+i*9,93+b),(CX-25+i*9,86+b),(CX-21+i*9,86+b),(CX-26+i*9,93+b)],AM[1]) for i in range(6)];l.p([(CX+22,50+b),(CX+32,45+b),(CX+32,66+b),(CX+22,71+b)],(60,60,84));[l.ln([(CX+22,55+i*5+b),(CX+32,50+i*5+b)],AM[2]) for i in range(3)]
    l.p([(CX-18,42+b),(CX-12,22+b),(CX+16,22+b),(CX+22,42+b)],(110,200,230));l.p([(CX-14,40+b),(CX-9,24+b),(CX-3,24+b),(CX-8,40+b)],(220,250,255));l.r(CX-16,18+b,CX+22,23+b,AM[1]);l.r(CX-16,18+b,CX+14,18+b,AM[0]);l.r(CX+14,19+b,CX+22,23+b,AM[3]);l.r(CX+19,23+b,CX+22,42+b,AM[2]);l.e(CX+3,14+b,5,4.4,(255,120,50) if int(s.t/5)%2 else (206,60,40));l.r(CX+30,24+b,CX+34,44+b,(80,80,104));l.r(CX+28,22+b,CX+36,25+b,(120,122,150))
    ojosG(l,CX-28,CX+2,50+b,s.o,14,10);bocaG(l,CX-28,67+b,CX+15,a,7,6,17,NG,(230,80,90))
# ================= 35 TITÁN DE HIELO
HI=[(240,252,255),(158,220,250),(92,164,226),(54,108,182)];CV=[(240,214,255),(190,120,240),(126,66,190)]
def cri(l,x,y,w,h,inc,c):l.p([(x-w,y),(x-w+inc*.7,y-h*.7),(x+inc,y-h),(x+w+inc*.7,y-h*.68),(x+w,y)],c[1]);l.p([(x-w,y),(x-w+inc*.7,y-h*.7),(x+inc,y-h),(x-w*.2+inc*.7,y-h*.62),(x-w*.3,y)],c[0]);l.p([(x+w*.35,y),(x+w*.35+inc*.7,y-h*.62),(x+inc,y-h),(x+w+inc*.7,y-h*.68),(x+w,y)],c[2])
esqh=lambda l,x,y,i,k:(l.p([(x-10,y+1),(x-1,y-4),(x+7,y-2),(x+7,y+3),(x-1,y+5)],HI[1]),l.p([(x-10,y+1),(x-1,y-4),(x+7,y-2),(x,y)],HI[0]))
@jefe('j35','G',(110,170,220),(CX-22,CX+20),('aplasta',lambda im,f,dx,j:chis(im,f,CX-64,GY-8,[HI[0],HI[1]],9,16,1.4)),('escupe',lambda im,f,dx,j:chorro(im,f,esqh,6,CX-20,GY-74,6.2,-.9,.12,12,1.8,1.2)),('aplasta',lambda im,f,dx,j:columnas(im,f,lambda l,x,y,u,i,k:(cri(l,x,y+4,9,(58+10*(i%3))*u,-9,HI),cri(l,x+9,y+4,5,(34+6*(i%2))*u,5,CV)),27,8,CX-58,-18,1.4,17)),col=(170,230,255),hit=(16,24,36))
def j35(l,s):
    a=s.m;b=1.5*sin(s.t/36*2*pi);v=s.t*(.5 if s.atk else 2.2/18);br=-14*max(0,1-abs(s.j+5)/7) if s.atk else 0
    cri(l,CX+24,52+b,7,38,9,CV);cri(l,CX+12,46+b,8,42,3,HI);cri(l,CX-22,48+b,6,30,-7,CV)
    for d in(1,-1):
        x=CX+d*36
        if d>0:l.p([(x-10,46+b),(x+10,44+b),(x+16,62+b),(x+12,84+b+br),(x-4,84+b+br),(x-8,66+b)],HI[2]);l.p([(x-8,84+b+br),(x+15,82+b+br),(x+17,100+b+br),(x+8,106+b+br),(x-8,104+b+br)],HI[2]);l.p([(x+4,84+b+br),(x+15,82+b+br),(x+17,100+b+br),(x+8,106+b+br)],HI[3]);[l.r(x-6+q*6,98+b+br,x-3+q*6,105+b+br,HI[1]) for q in range(3)]
        else:l.p([(x+10,46+b),(x-10,44+b),(x-15,60+b),(x-10,76+b+br),(x+6,76+b+br),(x+8,64+b)],HI[1]);l.p([(x-10,44+b),(x-15,60+b),(x-12,70+b),(x-6,50+b)],HI[0])
    l.p([(CX-30,40+b),(CX+30,38+b),(CX+36,62+b),(CX+24,104),(CX-24,104),(CX-34,62+b)],HI[1]);l.p([(CX-30,40+b),(CX-8,39+b),(CX-22,60+b),(CX-16,104),(CX-24,104),(CX-34,62+b)],HI[0]);l.p([(CX+14,39+b),(CX+30,38+b),(CX+36,62+b),(CX+24,104),(CX+10,104),(CX+22,64+b)],HI[2]);l.p([(CX-24,100),(CX+24,100),(CX+30,119),(CX-30,119)],HI[2]);l.p([(CX-24,100),(CX-6,100),(CX-10,119),(CX-30,119)],HI[1])
    l.p([(CX-1,72),(CX+12,84),(CX-1,100),(CX-13,84)],CV[1]);l.p([(CX-1,72),(CX+4,84),(CX-1,100),(CX-13,84)],CV[0]);l.p([(CX+4,84),(CX+12,84),(CX-1,100)],CV[2]);[l.e(CX+x,y+b,r,4.4,NV[0 if x<8 else 1]) for x,y,r in((-34,43,11),(-22,40,9),(34,42,11),(24,39,9))]
    l.p([(CX-20,22+b),(CX-12,12+b),(CX+10,11+b),(CX+19,22+b),(CX+17,48+b),(CX+6,56+b),(CX-10,56+b),(CX-19,47+b)],HI[1]);l.p([(CX-20,22+b),(CX-12,12+b),(CX+2,12+b),(CX-12,22+b),(CX-14,46+b),(CX-19,47+b)],HI[0]);l.p([(CX+10,11+b),(CX+19,22+b),(CX+17,48+b),(CX+6,56+b),(CX+12,30+b)],HI[3]);[l.p([(CX+x-4,14+b),(CX+x+4,14+b),(CX+x+x*.12,2+b-(4 if x==0 else 0))],HI[0 if x<4 else 2]) for x in(-10,0,10)]
    ojosG(l,CX-16,CX+3,27+b,s.o,12,9);bocaG(l,CX-15,41+b,CX+11,a,5,5,17,(20,30,70),(120,190,240));broca(l,CX-34,88+b+br,30,13,v,[(236,250,255),(140,190,226),(90,130,190),(50,80,140)]);l.r(CX-37,72+b+br,CX-27,104+b+br,HI[2]);l.r(CX-37,72+b+br,CX-35,104+b+br,HI[0])
# ================= 36 EL EXPERIMENTO
VB=[(230,255,170),(130,230,96),(70,170,84),(36,104,70)];MT=[(232,238,248),(170,180,204),(114,124,154),(72,78,110)]
burb=lambda l,x,y,i,k:(l.e(x,y,5+(i%3)*1.4,5+(i%3)*1.4,VB[1]),l.e(x+1.6,y+1.8,2.6,2.2,VB[2]),l.e(x-2,y-2,1.8,1.6,VB[0]))
def fu36(im,f,dx,j):
    for i,(x,y) in enumerate(ZON):
        k=f-26-i*2.1
        if 0<=k<5:rayoz(im,x,0 if i%2 else 6,y-4,i*7+int(k/2),(150,250,130),4,14)
        golpe(im,x,y-8,k,2.5,(150,240,110))
        if 2<=k<12:l=L();r=4+k*1.2;[l.e(x+q*7,y-4-k*1.6-abs(q)*2,r*(.8 if q else 1)*(1-k/14),r*(.8 if q else 1)*(1-k/14),VB[1 if q else 0]) for q in(-1,1,0)];im.alpha_composite(orilla(l.i))
@jefe('j36','G',(120,126,150),(CX-22,CX+20),('aplasta',lambda im,f,dx,j:chis(im,f,CX-62,GY-10,VB[:2],9,16,1.4)),('escupe',lambda im,f,dx,j:chorro(im,f,burb,7,CX-24,GY-60,5.2,-2,.2,11,1.7,1.9)),('ruge',fu36),col=(160,250,120),hit=(16,24,34))
def j36(l,s):
    a=s.m;b=1.6*sin(s.t*2*pi/18);w=2*sin(s.t*.3);niv=getattr(s,'nivel',1);vivo=niv>.92
    l.ln([(CX+30,30),(CX+46,34),(CX+48,70),(CX+38,96)],MT[2],5);l.ln([(CX+29,29),(CX+45,33),(CX+47,70)],MT[0],1);l.ln([(CX-26,24),(CX-40,20),(CX-46,32)],MT[2],4)
    l.rr(CX-34,24,CX+33,102,(176,214,226));l.r(CX+24,26,CX+33,101,(120,164,190));y0=100-66*niv
    if niv>.02:
        q=[(CX-32,100)]+[(CX-32+i*4,y0+b*sin(i*.7+s.t*.35)) for i in range(17)]+[(CX+32,100)];l.p(q,VB[2]);l.p([(CX-32,100)]+[(CX-32+i*4,y0+b*sin(i*.7+s.t*.35)) for i in range(14)]+[(CX+20,100)],VB[1]);l.ln(q[1:-1],VB[0],2);[l.e(CX+x+sin(s.t*.2+x),100-((s.t*1.4+p)%60),r,r,VB[0]) for x,p,r in((-24,0,2),(-14,26,1.6),(22,12,2.4),(12,40,1.6),(27,50,1.6)) if 100-((s.t*1.4+p)%60)>y0+4]
    if niv>.5:
        c=[(150,90,190),(104,56,150),(70,34,110)] ;k=cl((niv-.5)/.42)
        for d,x1,y1 in((-1,-28,88),(1,26,92),(-1,-20,98),(1,16,98)):l.ln([(CX+d*8,72),(CX+x1*.7,80+w*d),(CX+x1*k,y1-w*d*.6)],c[1 if d<0 else 2],5)
        l.e(CX-2,62,22*k,21*k,c[1]);l.e(CX-8,54,11*k,8*k,c[0]);l.p([(CX+6,80),(CX+16,74),(CX+20,62),(CX+16,52),(CX+13,66)],c[2]) if k>.9 else None
        if vivo:ojosG(l,CX-20,CX+3,52,s.o,13,10);bocaG(l,CX-19,68,CX+14,a,6,5,18,(36,14,54),(250,120,170));l.e(CX-3,42,4,4.6,BL);l.e(CX-4,42,2,2.6,(60,130,220));l.e(CX+8,41,2.6,3,BL);l.e(CX+7.4,41,1.3,1.6,(60,130,220))
    l.r(CX-31,28,CX-28,96,(240,254,255));l.r(CX-26,28,CX-25,60,(240,254,255));l.r(CX-38,14,CX+37,25,MT[1]);l.r(CX-38,14,CX+37,15,MT[0]);l.r(CX+24,16,CX+37,25,MT[3]);l.r(CX-38,24,CX+37,25,MT[2]);[l.e(CX+x,20,2,2,MT[3]) for x in(-32,-18,-4,10,24)]
    l.r(CX-22,6,CX+21,14,MT[2]);l.r(CX-22,6,CX+16,7,MT[0]);[(l.r(CX+x-2,0 if 0 else 1,CX+x+2,6,MT[2]),l.e(CX+x,1,4,3.4,MT[0])) for x in(-14,14)]
    if (s.atk or int(s.t/4)%4==0) and vivo:R=R_(int(s.t/2));P=[(CX-14,0)]+[(CX-14+i*5.6,-1+R.uniform(-4,4)+1) for i in range(1,5)]+[(CX+14,0)];l.ln(P,(150,250,130),2);l.ln(P,BL,1)
    l.r(CX-40,100,CX+39,119,MT[1]);l.r(CX-40,100,CX+39,102,MT[0]);l.r(CX+26,102,CX+39,119,MT[3]);l.r(CX-40,117,CX+39,119,MT[2]);[l.p([(CX-38+i*10,115),(CX-33+i*10,106),(CX-28+i*10,106),(CX-33+i*10,115)],(250,200,60) if i%2==0 else (50,48,62)) for i in range(4)];l.e(CX+14,110,6.4,6.4,BL);q=-.8+niv*1.6+.2*sin(s.t*.5);l.ln([(CX+14,111),(CX+14+sin(q)*5,111-cos(q)*5)],RO[1],1);[l.r(CX+28+i*4,108,CX+29+i*4,111,((255,90,90),(120,240,140))[(int(s.t/5)+i)%2]) for i in range(3)]
# ================= 37 COMANDANTE COHETE
BN=[(255,255,255),(230,236,248),(174,184,212),(120,130,168)];RJ=[(255,146,130),(226,52,60),(160,28,52),(108,18,44)]
def misil(l,x,y,i,k):l.p([(x-10,y),(x-4,y-4),(x+6,y-4),(x+6,y+4),(x-4,y+4)],BN[1]);l.p([(x-10,y),(x-4,y-4),(x-4,y+4)],RJ[1]);l.p([(x+3,y-4),(x+8,y-8),(x+8,y-3)],RJ[1]);l.p([(x+3,y+4),(x+8,y+8),(x+8,y+3)],RJ[2]);l.p([(x+7,y-3),(x+14+int(k)%3*2,y),(x+7,y+3)],(255,170,60))
def misV(l,x,y,i,k):l.p([(x,y),(x-5,y-7),(x-5,y-18),(x+5,y-18),(x+5,y-7)],BN[1]);l.p([(x,y),(x-5,y-7),(x+5,y-7)],RJ[1]);l.p([(x-5,y-16),(x-10,y-22),(x-5,y-22)],RJ[1]);l.p([(x+5,y-16),(x+10,y-22),(x+5,y-22)],RJ[2]);l.p([(x-3,y-18),(x+3,y-18),(x+1,y-28-int(k)%3*3)],(255,170,60))
@jefe('j37',None,(150,150,160),(CX-22,CX+20),('aplasta',lambda im,f,dx,j:polvo(im,CX-40,GY,j,9,(236,232,240),3)),('ruge',lambda im,f,dx,j:chorro(im,f,misil,5,CX-28,GY-66,6.4,-.6,.05,11,2.2,1.6)),('ruge',lambda im,f,dx,j:cae(im,f,misV,ZON,22,2,170,11,lambda im,x,y,j,i:(golpe(im,x,y-8,j,2.6,(255,150,60)),polvo(im,x,y,j,8,(236,226,226),2)))),col=(255,170,90),hit=(16,24,36))
def j37(l,s):
    a=s.m;fu=getattr(s,'fuego',0);pt=getattr(s,'patas',1);w=int(s.t)%3
    if s.atk and s.modo=='a1' and -9<s.j<0:fu=1
    if fu:
        for x in(-14,0,14):llama(l,CX+x,133 if 0 else 112,13,-(18+w*4)*fu,s.t,((236,80,36),(255,170,56),(255,248,200)))
    for d in(-1,1):
        X=lambda v:CX+d*v;l.p([(X(22),66),(X(44),92),(X(46),112),(X(36),108),(X(22),104)],RJ[1 if d<0 else 2]);l.p([(X(22),66),(X(44),92),(X(40),94),(X(22),76)],RJ[0 if d<0 else 1])
        if pt>0:l.ln([(X(18),100),(X(28),100+19*pt-4)],MT[2],4);l.r(min(X(22),X(36)),100+19*pt-4,max(X(22),X(36)),100+19*pt,MT[1 if d<0 else 3])
    l.p([(CX-24,40),(CX+23,40),(CX+26,70),(CX+22,104),(CX-23,104),(CX-27,70)],BN[1]);l.p([(CX-24,40),(CX-16,40),(CX-19,70),(CX-15,104),(CX-23,104),(CX-27,70)],BN[0]);l.p([(CX+10,40),(CX+23,40),(CX+26,70),(CX+22,104),(CX+10,104),(CX+14,70)],BN[2]);l.p([(CX+19,40),(CX+23,40),(CX+26,70),(CX+22,104),(CX+18,104),(CX+22,70)],BN[3])
    l.p([(CX-24,40),(CX-18,24),(CX-9,10),(CX-1,2),(CX+7,10),(CX+17,24),(CX+23,40)],RJ[1]);l.p([(CX-24,40),(CX-18,24),(CX-9,10),(CX-1,2),(CX-8,20),(CX-14,40)],RJ[0]);l.p([(CX+7,10),(CX+17,24),(CX+23,40),(CX+12,40),(CX+8,24)],RJ[2]);l.r(CX-2,-6,CX-1,3,MT[2]);l.e(CX-1.5,-7,2.6,2.6,(255,220,90))
    l.r(CX-25,38,CX+24,42,OR[1]);l.r(CX-25,38,CX+10,38,OR[0]);l.r(CX+14,39,CX+24,42,OR[3]);st=lambda x,y,r,c:l.p([(x+cos(i*pi/5-1.57)*(r if i%2==0 else r*.45),y+sin(i*pi/5-1.57)*(r if i%2==0 else r*.45)) for i in range(10)],c);st(CX-2,27,8,OR[1]);st(CX-3,26,3.6,OR[0])
    ojosG(l,CX-21,CX+4,48,s.o,14,10);bocaG(l,CX-20,65,CX+15,a,6,6,20,NG,(230,80,90));l.r(CX-24,93,CX+23,98,RJ[1]);l.r(CX+10,93,CX+23,98,RJ[2]);l.p([(CX-16,104),(CX+15,104),(CX+19,111),(CX-20,111)],MT[3]);l.p([(CX-16,104),(CX-6,104),(CX-8,111),(CX-20,111)],MT[1]);l.e(CX-1,103,3,2.4,OR[1])
# ================= 38 LA NODRIZA
LX=((90,220,120),(170,255,170),(246,255,240));PL=[(236,220,255),(160,140,206),(112,94,164),(74,58,122)]
def fu38(im,f,dx,j):
    for i,(x,y) in enumerate(ZON):
        k=f-25-i*2
        if 0<=k<9:
            l=L();v=min(1,(9-k)/4);
            for c,q in zip(LX,(9,6,3)):l.p([(x-q*v,y+2),(x-q*v*.5,0),(x+q*v*.5,0),(x+q*v,y+2)],c);l.e(x,y+2,q*v*1.5,q*v*.6,c)
            im.alpha_composite(orilla(l.i,(30,90,50)));golpe(im,x,y-6,k-1,2.2,LX[1])
@jefe('j38',None,(150,150,160),(CX-22,CX+20),('embiste',None),('ruge',lambda im,f,dx,j:haz(im,CX-22,GY-40,CX-160,GY-6,f-12,24,LX,8)),('ruge',fu38),vuela=12,col=(170,255,170),hit=(16,20,34))
def j38(l,s):
    a=s.m;w=2*sin(s.t*.3);t=int(s.t/4)
    for x0,d in((-34,-1),(-14,-.5),(16,.5),(36,1)):q=[(CX+x0,92),(CX+x0+d*5+w,102),(CX+x0+d*2-w,110),(CX+x0+d*9+w*1.4,118)];l.ln(q,PL[2 if d<0 else 3],5);l.e(q[-1][0],q[-1][1],3.4,3,(110,230,140))
    l.e(CX,46,31,34,(150,214,226));c=[(150,240,150),(84,196,110),(44,130,84)];b=1.4*sin(s.t*.35);l.e(CX-1,44+b,21,18,(250,160,186));l.e(CX-8,37+b,11,7,(255,206,220));l.p([(CX+6,60+b),(CX+16,54+b),(CX+19,44+b),(CX+14,34+b),(CX+11,48+b)],(200,96,136));[l.ln(q,(206,100,140),2) for q in([(CX-14,34+b),(CX-8,38+b),(CX-12,43+b)],[(CX+2,28+b),(CX-1,35+b),(CX+5,39+b)],[(CX+12,40+b),(CX+6,45+b)])];l.e(CX-15,26,6,10,(236,252,255));l.p([(CX+18,20),(CX+27,30),(CX+30,48),(CX+25,60),(CX+24,38)],(96,160,190))
    l.e(CX,80,57,17,PL[3]);l.e(CX,75,57,15,PL[1]);l.e(CX-10,71,42,8,PL[0]);l.p([(CX+20,88),(CX+50,82),(CX+57,75),(CX+44,72),(CX+36,82)],PL[2]);l.e(CX,90,26,7,PL[3]);l.e(CX,92,20,5,LX[1] if s.atk and s.j>-6 else (70,150,96))
    for i in range(9):x=CX-48+i*12;l.e(x,84+(4-abs(i-4))*1.3,3,3,((255,90,120),(255,220,90),(110,240,250))[(i+t)%3]);l.px(x-1,83+(4-abs(i-4))*1.3,BL)
    l.r(CX-32,58,CX+30,72,PL[3]);l.r(CX-32,58,CX+30,59,PL[0]);ojosG(l,CX-25,CX+9,60,s.o,15,9);bocaG(l,CX-22,73,CX+20,a,7,5,14,NG,(230,120,250));l.ln([(CX-20,14),(CX-26,4+w)],PL[1],2);l.e(CX-26,3+w,2.6,2.6,(255,90,120));l.ln([(CX+18,14),(CX+24,4-w)],PL[2],2);l.e(CX+24,3-w,2.6,2.6,(255,90,120))
# ================= 39 EL TRONO MALDITO
def espada(l,x,y,i,k):l.r(x-2,y-22,x+2,y-4,AC[1]);l.r(x-2,y-22,x-1,y-5,AC[0]);l.p([(x-2,y-4),(x+2,y-4),(x,y+3)],AC[0]);l.r(x-7,y-25,x+7,y-22,OR[1]);l.r(x-1,y-33,x+1,y-25,(150,40,60));l.e(x,y-34,2.6,2.6,OR[0])
espH=lambda l,x,y,i,k:(l.r(x-6,y-1,x+8,y+1,AC[1]),l.r(x-6,y-1,x+8,y-1,AC[0]),l.p([(x-13,y),(x-6,y-2),(x-6,y+2)],AC[0]),l.r(x+8,y-5,x+10,y+5,OR[1]),l.r(x+10,y-1,x+16,y+1,(150,40,60)))
def fi39(im,x,y,j,i):golpe(im,x,y-6,j,2,(255,120,140));l=L();espada(l,x,y+2,0,0);im.alpha_composite(orilla(l.i))
@jefe('j39','G',(206,150,60),(CX-26,CX+24),('aplasta',None),('ruge',lambda im,f,dx,j:chorro(im,f,espH,6,CX-28,GY-70,6.6,-1,.12,11,1.9,1.9)),('ruge',lambda im,f,dx,j:cae(im,f,espada,ZON,22,2,180,13,fi39)),col=(255,120,140),hit=(16,24,36))
def j39(l,s):
    T=[(236,90,120),(176,36,70),(124,22,56),(82,14,44)];a=s.m;b=1.2*sin(s.t/36*2*pi);l.p([(CX+28,34),(CX+38,30),(CX+42,110),(CX+30,117)],OR[3])
    l.p([(CX-30,116),(CX-32,34),(CX-22,22),(CX+20,22),(CX+30,34),(CX+30,116)],OR[1]);l.p([(CX-30,116),(CX-32,34),(CX-22,22),(CX+4,22),(CX-20,28),(CX-26,38),(CX-25,116)],OR[0]);l.p([(CX+20,22),(CX+30,34),(CX+30,116),(CX+24,116),(CX+24,38)],OR[2]);l.p([(CX-24,94),(CX-25,40),(CX-17,29),(CX+15,29),(CX+24,40),(CX+24,94)],T[1]);l.p([(CX-24,94),(CX-25,40),(CX-17,29),(CX-8,29),(CX-18,42),(CX-17,94)],T[0]);l.p([(CX+15,29),(CX+24,40),(CX+24,94),(CX+16,94),(CX+17,44)],T[2])
    [l.e(CX+x,y,1.5,1.5,OR[1]) for x,y in((-10,35),(8,35),(-1,42),(-20,58) if 0 else (-1,34))];l.p([(CX-24,24),(CX-28,4+b),(CX-15,14),(CX-1,-4+b),(CX+13,14),(CX+26,4+b),(CX+23,24)],OR[1]);l.p([(CX-24,24),(CX-28,4+b),(CX-18,12),(CX-17,24)],OR[0]);l.p([(CX+13,14),(CX+26,4+b),(CX+23,24),(CX+14,24)],OR[2]);l.r(CX-24,20,CX+23,25,OR[2]);l.r(CX-24,20,CX+8,21,OR[0]);[l.e(CX+x,y+b,3,3,c) for x,y,c in((-28,4,(226,50,80)),(-1,-4,(90,200,240)),(26,4,(226,50,80)))];l.e(CX-1,17,4,4.6,(226,50,80));l.px(CX-2,15,BL)
    ojosG(l,CX-21,CX+5,44,s.o,15,11);l.p([(CX-24,38),(CX-5,47),(CX-5,43),(CX-23,34)],T[3]);l.p([(CX+23,38),(CX+3,47),(CX+3,43),(CX+22,34)],T[3]);bocaG(l,CX-20,63,CX+18,a,7,7,24,NG,(230,80,90));l.r(CX-26,92,CX+26,100,T[1]);l.r(CX-26,92,CX+14,93,T[0]);l.r(CX+16,93,CX+26,100,T[2]);l.r(CX-28,100,CX+28,117,OR[1]);l.r(CX-28,100,CX+28,101,OR[0]);l.r(CX+14,102,CX+28,117,OR[2]);l.e(CX-1,109,5,5,(90,200,240));l.e(CX-2,107,2,1.8,BL)
    for d in(-1,1):
        X=CX+d*38;k=-12*max(0,1-abs(s.j+4)/6) if s.atk else 0;c=OR[1 if d<0 else 2];l.r(X-5,80,X+5,117,c);l.r(X-5,80,X-4,117,OR[0 if d<0 else 1]);l.p([(X-11,72+k),(X+9,72+k),(X+11,84+k),(X-13,84+k)],c);l.r(X-11,72+k,X+8,73+k,OR[0 if d<0 else 1]);l.e(X-2,68+k,5,5,(226,50,80));l.e(X-3,66+k,2,1.8,BL);[l.p([(X-13+q*7,84+k),(X-8+q*7,84+k),(X-12+q*7,93+k)],BL) for q in range(3)]
# ================= 40 EL SEÑOR DEL TIEMPO
BZ=[(255,220,160),(212,146,78),(156,96,56),(100,58,46)]
def eng(l,x,y,r,t,c,n=10,h=.34):
    for i in range(n):a=t+i*2*pi/n;w=pi/n*.62;l.p([(x+cos(a-w)*r*.9,y+sin(a-w)*r*.9),(x+cos(a-w*.7)*r*1.22,y+sin(a-w*.7)*r*1.22),(x+cos(a+w*.7)*r*1.22,y+sin(a+w*.7)*r*1.22),(x+cos(a+w)*r*.9,y+sin(a+w)*r*.9)],c[1])
    l.e(x,y,r,r,c[1]);l.e(x,y,r*.92,r*.92,c[0],1.4);l.e(x,y,r*(h+.12),r*(h+.12),c[2]);l.e(x,y,r*h,r*h,c[3])
engp=lambda l,x,y,i,k:eng(l,x,y,7+(i%2)*1.6,-k*.5,BZ if i%2 else OR,8)
def caratula(im,x,y,r,t,k,c=(255,214,110)):   # reloj de luz en el piso
    if k<=0:return
    l=L();l.e(x,y,r,r*.26,c,2.2);l.e(x,y,r*.8,r*.2,c,1.2)
    for i in range(12):a=i*pi/6;l.ln([(x+cos(a)*r*.84,y+sin(a)*r*.22),(x+cos(a)*r*.96,y+sin(a)*r*.25)],BL,2)
    for a,q in((t,.74),(t*.12,.5)):l.ln([(x,y),(x+cos(a)*r*q,y+sin(a)*r*q*.26)],BL,3)
    n=np.array(l.i);n[(YY+XX)%2==0,3]=np.where(n[(YY+XX)%2==0,3]>0,255 if k>.6 else 0,0);im.alpha_composite(orilla(Image.fromarray(n,'RGBA'),(120,70,30)))
def fu40(im,f,dx,j):
    b=Image.new('RGBA',(W,H));caratula(b,CX-128,GY-10,74,f*.5-1.57,cl((f-8)/14)*cl((60-f)/6));b.alpha_composite(im);im.paste(b,(0,0))
    for i,(x,y) in enumerate(ZON):
        k=f-29-i*2.3
        if 0<=k<4:rayoz(im,x,0,y-2,i*5+int(k),(255,206,90),4,-10)
        golpe(im,x,y-6,k,2.6,(255,214,110))
    for t0 in(28,38,48):onda(im,CX-128,GY-8,f-t0,(255,214,110),11,80)
ROM=['XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI']
def romL(l,x,y,s,c):
    w=sum({'I':2,'V':4,'X':4}[q] for q in s)-1;x-=w/2
    for q in s:
        if q=='I':l.r(x,y-2,x,y+2,c);x+=2
        elif q=='V':l.ln([(x,y-2),(x+1,y+2),(x+2,y-2)],c);x+=4
        else:l.ln([(x,y-2),(x+2,y+2)],c);l.ln([(x+2,y-2),(x,y+2)],c);x+=4
@jefe('j40','G',(120,80,60),(CX-22,CX+20),('estoca',None),('ruge',lambda im,f,dx,j:chorro(im,f,engp,6,CX-24,GY-60,5.6,-1.6,.18,11,1.9,1.8)),('ruge',fu40),col=(255,214,110),hit=(16,24,36))
def j40(l,s):
    a=s.m;b=1.6*sin(s.t/36*2*pi);t=s.t*(.3 if s.atk else 2*pi/72);H_=getattr(s,'hora',None);C=[(120,92,170),(74,52,120),(48,32,86),(30,18,60)]
    l.p([(CX-34,60),(CX+36,58),(CX+56+b,112),(CX+44,108),(CX+38,117),(CX+26,110),(CX-24,110),(CX-38,117),(CX-44,107),(CX-54-b,112)],C[2]);l.p([(CX-34,60),(CX-24,58),(CX-36,104),(CX-44,107),(CX-54-b,112)],C[1])
    eng(l,CX-40,42+b,13,t,OR,9);eng(l,CX+42,40+b,14,-t,[OR[1],OR[2],OR[3],(80,50,40)],9);eng(l,CX+30,88,12,t*1.1,[BZ[1],BZ[2],BZ[3],(60,34,40)],9)
    l.p([(CX-22,84),(CX+22,84),(CX+28,118),(CX-28,118)],BZ[1]);l.p([(CX-22,84),(CX-12,84),(CX-18,118),(CX-28,118)],BZ[0]);l.p([(CX+12,84),(CX+22,84),(CX+28,118),(CX+16,118)],BZ[2]);l.r(CX-13,88,CX+12,114,(50,28,44));p=sin(s.t*2*pi/36)*8;l.ln([(CX,86),(CX+p,104)],OR[1],2);l.e(CX+p,106,5.4,5.4,OR[1]);l.e(CX+p-1.6,104,2,1.8,OR[0]);l.r(CX-29,115,CX+28,119,BZ[3])
    y=52+b;l.e(CX+3,y+2,38,37,BZ[3]);l.e(CX,y,38,37,OR[2]);l.e(CX-1,y-1,36.6,35.6,OR[1]);l.e(CX-1,y-1,36.6,35.6,OR[0],1.4);l.e(CX,y,31.6,31,(90,54,48));l.e(CX,y,30.4,29.8,(255,238,196));l.e(CX+4,y+4,25,24,(250,222,166));l.e(CX-1,y-1,25,24,(255,244,212))
    [romL(l,CX+sin(i*pi/6)*25.5,y-cos(i*pi/6)*25,ROM[i],(96,54,48)) for i in range(12)]
    ojosG(l,CX-19,CX+4,y-13,s.o,14,10);bocaG(l,CX-17,y+4,CX+16,a,6,6,20,NG,(230,80,90));h=H_ if H_ is not None else t*.6-1;[(l.ln([(CX,y-1),(CX+cos(q)*r,y-1+sin(q)*r)],(70,34,46),w)) for q,r,w in((h,19,3),(h*.12-2,13,4))];l.e(CX,y-1,3.4,3.4,(70,34,46));l.e(CX-.5,y-1.5,1.6,1.6,OR[0])
    l.p([(CX-24,y-28),(CX-28,y-46),(CX-14,y-37),(CX,y-52),(CX+14,y-37),(CX+27,y-46),(CX+23,y-28),(CX,y-35)],OR[1]);l.p([(CX-24,y-28),(CX-28,y-46),(CX-20,y-41),(CX-17,y-31)],OR[0]);l.p([(CX+14,y-37),(CX+27,y-46),(CX+23,y-28),(CX+13,y-32)],OR[2]);[l.e(CX+x,y+q,2.8,2.8,c) for x,q,c in((-28,-46,(110,210,250)),(0,-52,(236,60,90)),(27,-46,(110,210,250)))]
    k=-1.2*max(0,1-abs(s.j+5)/6) if s.atk else 0
    for d in(-1,1):   # manecillas como brazos
        q=(pi+.35+.08*sin(s.t*2*pi/36)+k*.9) if d<0 else (-.35+.08*sin(s.t*2*pi/36+1));x0,y0=CX+d*34,76+b;x1,y1=x0+cos(q)*30,y0-sin(q)*30*(1 if d<0 else -1)*-1;y1=y0+(14 if d<0 else 12)+(-26*max(0,1-abs(s.j+5)/6) if s.atk else 0);nx,ny=-(y1-y0)/30,(x1-x0)/30
        l.ln([(CX+d*24,70+b),(x0,y0)],C[1],7);l.p([(x0+nx*3,y0+ny*3),(x0+(x1-x0)*.6+nx*6,y0+(y1-y0)*.6+ny*6),(x1,y1),(x0+(x1-x0)*.6-nx*6,y0+(y1-y0)*.6-ny*6),(x0-nx*3,y0-ny*3)],AC[1 if d<0 else 2]);l.ln([(x0,y0),(x1,y1)],AC[0],1);l.e(x0,y0,4.6,4.6,OR[1])
