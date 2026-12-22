"""jefes 56 a 60"""
from j51 import *
import j51 as D
# ================= 56 MECHA NEÓN
MC=[(186,178,248),(104,94,178),(72,62,138),(42,36,90)];LN=((30,130,190),CY,(236,255,255));LM=((170,30,110),MG,(255,236,250))
def fu56(im,f,dx,j):   # reja de laser que se cierra y truena
    X0,X1,Y0,Y1=CX-186,CX-72,GY-96,GY+4;v=cl((f-14)/8);w=cl((50-f)/6)
    if v>0 and w>0:
        l=L();n=6
        for i in range(n):
            q=cl(v*1.6-i*.1);x=X0+(X1-X0)*i/(n-1);y=Y0+16+(Y1-Y0-16)*i/(n-1);t=2 if f>=30 and f%2 else 1
            if q>0:l.r(x-t,Y1-(Y1-Y0)*q,x+t,Y1,CY);l.r(x,Y1-(Y1-Y0)*q,x,Y1,BL);l.r(X1-(X1-X0)*q,y-t,X1,y+t,MG);l.r(X1-(X1-X0)*q,y,X1,y,BL)
        im.alpha_composite(orilla(l.i,(30,20,80)))
    for i,(x,y) in enumerate(ZON):golpe(im,x,y-20,f-30-i*1.5,3,(CY,MG)[i%2]);rayoz(im,x,Y0+6,y-6,i*3+int(f/2),(CY,MG)[i%2],3,8) if 0<=f-30-i*1.5<4 else None
@jefe('j56','G',(80,72,140),(CX-22,CX+20),('aplasta',None),('ruge',lambda im,f,dx,j:haz(im,CX-14,GY-54,CX-164,GY-14,f-13,23,LN,10)),('ruge',fu56),col=(110,240,250),hit=(16,20,35))
def j56(l,s):
    a=s.m;b=1.4*sin(s.t/36*2*pi);t=s.t;k=max(0,1-abs(s.j+5)/7) if (s.atk and s.modo=='a1') else 0;q=int(t/3)%6;gl=lambda P,c,w=3:(l.ln(P,c,w),l.ln(P,tuple(min(255,int(v*.35+166)) for v in c),1))
    # canones de los hombros
    for d,c in((1,MC[2]),(-1,MC[1])):x=CX+d*30;l.p([(x-6,40+b),(x-8,14+b),(x+7,14+b),(x+6,40+b)],c);l.r(x-9,10+b,x+8,16+b,MC[0 if d<0 else 1]);l.e(x-.5,11+b,6,2.6,(CY,MG)[d>0]);l.e(x-.5,11+b,3,1.2,BL)
    # brazo de atras
    l.p([(CX+28,52+b),(CX+44,50+b),(CX+48,66+b),(CX+34,70+b)],MC[2]);l.p([(CX+34,70+b),(CX+48,66+b),(CX+54,90+b),(CX+40,96+b)],MC[3]);gl([(CX+42,72+b),(CX+47,88+b)],MG);l.rr(CX+36,92+b,CX+56,106+b,MC[2]);[l.r(CX+38+i*6,100+b,CX+42+i*6,109+b,MC[3]) for i in range(3)]
    for d in(1,-1):x=CX+d*17;c=MC[1 if d<0 else 2];l.p([(x-10,88),(x+9,88),(x+12,119),(x-14,119)],c);l.p([(x-10,88),(x-6,88),(x-9,119),(x-14,119)],MC[0 if d<0 else 1]);gl([(x,92),(x+1,108)],(CY,MG)[d>0]);l.r(x-14,112,x+12,119,MC[2 if d<0 else 3])
    l.p([(CX-16,78+b*.5),(CX+15,78+b*.5),(CX+20,94),(CX-20,94)],MC[3]);l.p([(CX-38,42+b),(CX+36,40+b),(CX+40,60+b),(CX+20,84+b),(CX-20,84+b),(CX-42,62+b)],MC[1]);l.p([(CX-38,42+b),(CX-6,41+b),(CX-28,58+b),(CX-20,84+b),(CX-42,62+b)],MC[0]);l.p([(CX+20,40+b),(CX+36,40+b),(CX+40,60+b),(CX+20,84+b),(CX+16,60+b)],MC[2])
    l.e(CX-3,62+b,13,13,MC[3]);l.e(CX-3,62+b,10.6,10.6,CY);l.e(CX-3,62+b,7,7,(170,250,255));l.e(CX-5,60+b,3,2.6,BL);[l.ln([(CX-3+cos(t*.06+i*2.09)*4,62+b+sin(t*.06+i*2.09)*4),(CX-3+cos(t*.06+i*2.09)*12,62+b+sin(t*.06+i*2.09)*12)],MC[3],2) for i in range(3)];gl([(CX-34,46+b),(CX-18,52+b)],CY);gl([(CX+32,44+b),(CX+14,52+b)],MG);gl([(CX-22,80+b),(CX+18,80+b)],CY,2)
    # cabeza
    l.r(CX-8,34+b,CX+7,42+b,MC[3]);l.p([(CX-22,8+b),(CX-10,-3+b),(CX+9,-3+b),(CX+21,8+b),(CX+18,32+b),(CX+8,39+b),(CX-10,39+b),(CX-19,32+b)],MC[1]);l.p([(CX-22,8+b),(CX-10,-3+b),(CX,-3+b),(CX-14,8+b),(CX-14,34+b),(CX-19,32+b)],MC[0]);l.p([(CX+9,-3+b),(CX+21,8+b),(CX+18,32+b),(CX+8,39+b),(CX+12,10+b)],MC[2]);[l.p([(CX+d*17,8+b),(CX+d*36,-14+b),(CX+d*21,16+b)],MC[0 if d<0 else 2]) for d in(-1,1)];[gl([(CX+d*21,8+b),(CX+d*32,-8+b)],(CY,MG)[d>0],2) for d in(-1,1)];l.p([(CX-4,-3+b),(CX-1,-15+b),(CX+3,-3+b)],MG)
    l.r(CX-18,10+b,CX+17,23+b,(14,10,34));l.r(CX-18,10+b,CX+17,10+b,CY);ojosG(l,CX-16,CX+3,12+b,s.o,13,9,0);bocaG(l,CX-12,27+b,CX+10,a,6,4,11,(14,10,34))
    # hombreras y brazo de enfrente
    [l.p([(CX+d*24,38+b),(CX+d*48,34+b),(CX+d*56,46+b),(CX+d*46,58+b),(CX+d*28,56+b)],MC[1 if d<0 else 2]) for d in(-1,1)];l.p([(CX-24,38+b),(CX-48,34+b),(CX-56,46+b),(CX-40,42+b)],MC[0]);[gl([(CX+d*30,50+b),(CX+d*49,46+b)],(CY,MG)[d>0]) for d in(-1,1)]
    h=-34*k;l.p([(CX-50,58+b),(CX-36,58+b),(CX-34,72+b+h*.4),(CX-52,72+b+h*.4)],MC[2]);l.p([(CX-55,70+b+h*.5),(CX-34,72+b+h*.5),(CX-36,94+b+h),(CX-58,92+b+h)],MC[1]);l.p([(CX-55,70+b+h*.5),(CX-49,70+b+h*.5),(CX-52,92+b+h),(CX-58,92+b+h)],MC[0]);gl([(CX-44,76+b+h*.6),(CX-46,90+b+h)],CY);l.rr(CX-61,92+b+h,CX-35,108+b+h,MC[1]);l.r(CX-60,92+b+h,CX-38,93+b+h,MC[0]);l.r(CX-40,94+b+h,CX-35,107+b+h,MC[2]);[l.r(CX-60+i*8,101+b+h,CX-54+i*8,112+b+h,MC[2 if i%2 else 0]) for i in range(3)];[l.r(CX-59+i*8,96+b+h,CX-55+i*8,97+b+h,CY) for i in range(3)]
# ================= 57 EL SHOGUN
SG=[(255,130,110),(196,40,46),(140,26,44),(90,16,36)];AZN=[(120,120,170),(62,60,104),(42,40,78),(26,24,52)];SK=((250,130,180),(255,190,214),(255,240,248))
def tajoV(l,x,y,i,k):arcoG(l,x+12,y,12,22,2.0,4.3,SK[0]);arcoG(l,x+13,y,14,20,2.2,4.1,BL)
def fu57(im,f,dx,j):   # mil cortes y petalos
    for i in range(11):
        k=f-20-i*2.2
        if 0<=k<7:
            R=R_(i*5+2);x,y=ZON[i%9];y-=18;e=R.uniform(-.9,.9)+(pi/2 if i%3==0 else 0);r=52*min(1,(k+1)/2.4);w=5*(1-k/7);ux,uy=cos(e),sin(e);l=L();[l.p([(x-ux*r,y-uy*r),(x-uy*w*q,y+ux*w*q),(x+ux*r,y+uy*r),(x+uy*w*q,y-ux*w*q)],c) for q,c in((1,SK[0]),(.55,BL))];im.alpha_composite(orilla(l.i,(130,30,70)))
    l=L()
    for i in range(40):
        k=f-16-(i%10)*.8
        if k>0:x=CX-20-((i*37+k*5.2)%190);y=GY-96+((i*23+k*3.1)%104)+4*sin(k*.3+i);l.p([(x-3,y),(x,y-2),(x+3.4,y),(x,y+1.6)],SK[i%2])
    im.alpha_composite(l.i);[golpe(im,x,y-16,f-36-i*1.2,2.4,SK[1]) for i,(x,y) in enumerate(ZON)]
@jefe('j57','G',(60,50,80),(CX-20,CX+18),('estoca',lambda im,f,dx,j:det(im,lambda l:(arcoG(l,CX-44,GY-50,40,64,1.9,4.2,SK[1]),arcoG(l,CX-44,GY-50,46,60,2.1,4.0,BL)),(150,40,80)) if -1<=j<5 else None),('ruge',lambda im,f,dx,j:chorro(im,f,tajoV,5,CX-36,GY-62,6.4,-.2,.0,11,2.4,1.6)),('estoca',fu57),col=(255,180,210),hit=(16,22,34))
def j57(l,s):
    a=s.m;b=1.2*sin(s.t/36*2*pi);t=s.t*2*pi/36;k=max(0,1-abs(s.j+4)/7) if s.atk else 0;w=2*sin(t);oj=getattr(s,'ojos',1)
    # bandera de la espalda y brazo de atras
    l.r(CX+31,-12+b,CX+33,60,MA[2]);l.p([(CX+34,-10+b),(CX+54+w,-8+b),(CX+52-w,16+b),(CX+54+w,36+b),(CX+34,34+b)],SG[1]);l.p([(CX+46+w*.6,-9+b),(CX+54+w,-8+b),(CX+52-w,16+b),(CX+54+w,36+b),(CX+46+w*.6,35+b)],SG[2]);l.e(CX+42,12+b,6,6,BL)
    l.p([(CX+22,52+b),(CX+36,54+b),(CX+42,78+b),(CX+28,82+b)],AZN[2]);l.e(CX+35,84+b,6,5.6,AZN[3])
    # faldon por placas
    for d in(1,-1):l.r(CX+d*15-9,92,CX+d*15+8,119,AZN[1 if d<0 else 2]);l.r(CX+d*15-9,92,CX+d*15-7,119,AZN[0 if d<0 else 1]);[l.r(CX+d*15-9,y,CX+d*15+8,y+1,AZN[3]) for y in(100,108)]
    for r_,(y,w0) in enumerate(((78,24),(88,30),(98,36))):
        for i in range(5):x=CX-w0-1+i*(2*w0/5);c=SG if (i+r_)%2==0 else AZN;l.r(x,y,x+2*w0/5-1.5,y+11,c[1 if i<4 else 2]);l.r(x,y,x+2*w0/5-1.5,y,c[0]);l.r(x,y+9,x+2*w0/5-1.5,y+11,OR[1 if i<4 else 2])
    l.p([(CX-27,48+b),(CX+25,48+b),(CX+24,80+b),(CX-26,80+b)],AZN[1]);l.p([(CX-27,48+b),(CX-19,48+b),(CX-19,80+b),(CX-26,80+b)],AZN[0]);l.p([(CX+15,48+b),(CX+25,48+b),(CX+24,80+b),(CX+15,80+b)],AZN[2]);[[l.r(CX-24+i*8,y+b,CX-20+i*8,y+2+b,SG[1 if i<5 else 2]) for i in range(6)] for y in(58,65,72)];l.r(CX-27,76+b,CX+25,82+b,OR[1]);l.r(CX+14,76+b,CX+25,82+b,OR[2]);l.e(CX-2,79+b,4.6,4.4,SG[1]);l.e(CX-3,78+b,1.6,1.4,BL)
    # hombreras
    for d in(1,-1):
        for i in range(4):x0=CX+d*(23+i*1.4);x1=CX+d*(43+i*2.6);y=44+i*7+b;c=(SG[1],AZN[1])[i%2] if d<0 else (SG[2],AZN[2])[i%2];l.r(min(x0,x1),y,max(x0,x1),y+7,c);l.r(min(x0,x1),y,max(x0,x1),y,(SG[0],AZN[0])[i%2] if d<0 else c);l.r(min(x0,x1),y+6,max(x0,x1),y+7,OR[1 if d<0 else 2])
    # mascara
    l.p([(CX-21,18+b),(CX+20,18+b),(CX+19,38+b),(CX+8,52+b),(CX-10,52+b),(CX-20,38+b)],(26,20,34));l.p([(CX-20,30+b),(CX+19,30+b),(CX+18,40+b),(CX+8,53+b+6*a),(CX-10,53+b+6*a),(CX-19,40+b)],SG[1]);l.p([(CX+10,30+b),(CX+19,30+b),(CX+18,40+b),(CX+8,53+b+6*a)],SG[2]);l.p([(CX-4,28+b),(CX+2,28+b),(CX+4,36+b),(CX-6,36+b)],SG[0]);[l.ln([(CX-1+d*6,37+b),(CX-1+d*18,34+b)],BL,3) for d in(-1,1)]
    ojosG(l,CX-19,CX+4,19+b,s.o if oj else 3,14,10);bocaG(l,CX-13,39+b,CX+11,a,6,4,15,NG);[l.ln([(CX-1+q,54+b+7*a),(CX-1+q*1.4,62+b+7*a)],BL) for q in(-4,-1,2,5)]
    # casco con cuernos de luna
    l.p([(CX-26,20+b),(CX-24,4+b),(CX-14,-6+b),(CX+12,-6+b),(CX+22,4+b),(CX+24,20+b),(CX+12,15+b),(CX-14,15+b)],AZN[1]);l.p([(CX-26,20+b),(CX-24,4+b),(CX-14,-6+b),(CX-6,-6+b),(CX-17,6+b),(CX-18,16+b)],AZN[0]);l.p([(CX+12,-6+b),(CX+22,4+b),(CX+24,20+b),(CX+14,15+b),(CX+14,4+b)],AZN[2]);[l.ln([(CX-1+q*.5,-6+b),(CX-1+q,14+b)],AZN[3]) for q in(-12,-5,4,11)]
    for d in(1,-1):
        for i in range(3):x0=CX-1+d*22;l.p([(x0,14+i*7+b),(x0+d*(12+i*3),18+i*7+b),(x0+d*(14+i*3),25+i*7+b),(x0,22+i*7+b)],(SG[1],AZN[1],SG[1])[i] if d<0 else (SG[2],AZN[2],SG[2])[i]);l.ln([(x0,22+i*7+b),(x0+d*(14+i*3),25+i*7+b)],OR[1 if d<0 else 2],2)
    l.p([(CX-24,17+b),(CX-14,11+b),(CX+12,11+b),(CX+22,17+b),(CX+12,20+b),(CX-14,20+b)],OR[1]);l.p([(CX-24,17+b),(CX-14,11+b),(CX+2,11+b),(CX-12,15+b)],OR[0])
    for d in(-1,1):Q=curva([(CX-1+d*2,9+b),(CX-1+d*14,2+b),(CX-1+d*25,-8+b),(CX-1+d*24,-22+b)],12);[l.e(x,y,5.4-i*.36,5.4-i*.36,OR[1 if d<0 else 2]) for i,(x,y) in enumerate(Q)];[l.px(x-1.6,y-2,OR[0]) for x,y in Q[:9]]
    l.e(CX-1,6+b,6,6,SG[1]);l.e(CX-2.6,4+b,2.4,2,SG[0])
    # brazo con katana
    x,y=CX-46-8*k,80+b-20*k;l.ln([(CX-34,64+b),(CX-44,72+b-6*k),(x,y)],AZN[1],10);l.ln([(CX-36,62+b),(CX-46,70+b-6*k)],SG[1],4);e=-1.95-.5*k;ux,uy=cos(e),sin(e);nx,ny=-uy,ux;l.ln([(x-ux*14,y-uy*14),(x+ux*6,y+uy*6)],AZN[3],6);[l.e(x-ux*(12-q*6),y-uy*(12-q*6),1.6,1.6,BL) for q in range(3)];Q=[(x+ux*(8+i*8)+nx*(-.05*(i*i)),y+uy*(8+i*8)+ny*(-.05*(i*i))) for i in range(9)];l.p([(p+nx*3,q+ny*3) for p,q in Q[:-1]]+[Q[-1]]+[(p-nx*3,q-ny*3) for p,q in Q[:-1]][::-1],AC[1]);l.ln([(p+nx*2,q+ny*2) for p,q in Q],BL,2);l.ln([(x+ux*7-nx*8,y+uy*7-ny*8),(x+ux*7+nx*8,y+uy*7+ny*8)],OR[1],5);l.e(x,y,5.6,5.4,AZN[2]);l.e(x-1.6,y-1.6,2.4,2,AZN[0])
# ================= 58 EL DRAGÓN NEÓN
DR=[(150,255,230),(40,186,170),(26,122,134),(16,70,96)];DM=[(255,200,240),(250,80,190),(180,40,150),(110,20,104)]
def segm(l,x,y,r,ux,uy,i,t):   # un anillo del cuerpo
    l.e(x+1,y+1,r+1,r+1,DR[3]);l.e(x,y,r,r,DR[2]);l.e(x-r*.12,y-r*.14,r*.86,r*.84,DR[1]);l.e(x-r*.34,y-r*.4,r*.34,r*.28,DR[0]);nx,ny=uy,-ux
    if ny>0:nx,ny=-nx,-ny
    if i%2==0:l.p([(x+nx*r*.7-ux*4,y+ny*r*.7-uy*4),(x+nx*(r+7)+ux*2,y+ny*(r+7)+uy*2),(x+nx*r*.7+ux*4,y+ny*r*.7+uy*4)],DM[1 if (int(t/3)+i)%5 else 0])
    l.e(x-nx*r*.5,y-ny*r*.5,r*.42,r*.36,DM[0] if (int(t/3)+i)%6==0 else (214,250,240))
def cuerpoD(l,P,t,r0=14,r1=4):
    n=len(P)
    for i in range(n-1,-1,-1):
        x,y=P[i];x2,y2=P[max(0,i-1)] if i else P[1];d=max(.1,math.hypot(x2-x,y2-y));u=i/(n-1);r=r0*(1-u)**.6+r1*u if 0 else r0-(r0-r1)*u**1.4
        if i==n-1:ux,uy=(x-x2)/d,(y-y2)/d;[l.p([(x,y),(x+ux*16+uy*q,y+uy*16-ux*q),(x+uy*4*(1 if q>0 else -1),y-ux*4*(1 if q>0 else -1))],DM[1 if q else 0]) for q in(-10,10,0)]
        segm(l,x,y,r,(x2-x)/d,(y2-y)/d,i,t)
def cabezaD(l,x,y,s_,a,t,o):
    w=2.4*sin(t*2*pi/18)
    [l.p([(x+14,y-10+i*7),(x+36+(i%2)*6,y-16+i*8+w*(1 if i%2 else -1)),(x+16,y-2+i*7)],DM[1 if i%2 else 2]) for i in range(5)]
    for d,c in((1,OR[2]),(-1,OR[1])):q=[(x+(2 if d<0 else 12),y-18),(x+(6 if d<0 else 20),y-32),(x+(20 if d<0 else 34),y-42)];l.ln(q,c,5);l.ln([q[1],(q[1][0]-6 if d<0 else q[1][0]+10,q[1][1]-10)],c,4);l.ln([(q[0][0]-1,q[0][1]),(q[1][0]-1,q[1][1])],OR[0] if d<0 else OR[1],1)
    g=13*a;l.p([(x+14,y+8),(x-28,y+12+g*.6),(x-34,y+18+g),(x-24,y+23+g),(x+6,y+22+g*.7),(x+22,y+12)],DR[2]);l.p([(x-28,y+12+g*.6),(x-34,y+18+g),(x-24,y+20+g),(x+2,y+18+g*.7),(x+2,y+14+g*.5)],DR[1]);l.p([(x-30,y+8),(x+10,y+8),(x+6,y+14+g*.6),(x-28,y+14+g*.8)],(70,14,70));l.p([(x-22,y+13+g*.7),(x,y+11+g*.5),(x-4,y+15+g*.6),(x-20,y+17+g*.8)],DM[1]) if a>.2 else None;[l.p([(x-30+i*8,y+14+g*(.86-i*.07)),(x-25+i*8,y+14+g*(.86-i*.07)),(x-29+i*8,y+6+g*(.7-i*.07))],BL) for i in range(4)] if a>.1 else None
    l.p([(x-10,y-20),(x+14,y-22),(x+25,y-8),(x+22,y+10),(x+8,y+13),(x-30,y+10),(x-41,y+4),(x-40,y-5),(x-26,y-9)],DR[1]);l.p([(x-10,y-20),(x+14,y-22),(x+4,y-15),(x-22,y-5),(x-39,y-3),(x-40,y-5),(x-26,y-9)],DR[0]);l.p([(x+14,y-22),(x+25,y-8),(x+22,y+10),(x+8,y+13),(x+16,y-6)],DR[2]);l.e(x-34,y-5,5.6,4,DR[1]);l.e(x-36,y-5,2,1.6,DR[3]);[l.p([(x-36+i*8,y+9),(x-30+i*8,y+9),(x-33+i*8,y+17-(i%2)*2)],BL) for i in range(6)]
    l.p([(x-22,y-14),(x-4,y-6),(x-4,y-10),(x-18,y-20)],DR[3]);l.p([(x+20,y-15),(x+4,y-6),(x+4,y-10),(x+16,y-20)],DR[3]);ojosG(l,int(x)-20,int(x)+4,y-12,o,14,9);[l.ln(curva([(x-34,y+d),(x-48,y+d-6+w),(x-56,y+d+4-w),(x-64,y+d-2+w)],10),DM[1],2) for d in(0,6)];[l.p([(x-22+i*7,y+21+g),(x-20+i*7,y+31+g+w*(1 if i%2 else -1)),(x-15+i*7,y+21+g)],DM[1 if i%2 else 2]) for i in range(4)]
CD=[(CX-6,42),(CX+16,34),(CX+36,42),(CX+42,62),(CX+22,74),(CX-8,74),(CX-32,82),(CX-34,102),(CX-8,112),(CX+22,110),(CX+44,100),(CX+58,82)]
fueN=lambda l,x,y,i,k:(l.e(x+4,y-1,5+k*.1,4.4,DM[2] if i%2 else DR[2]),l.e(x,y,5.6+k*.1,5,DM[1] if i%2 else CY),l.e(x-1,y,3,2.6,BL))
def fu58(im,f,dx,j):   # tormenta digital: lluvia de codigo y rayos
    l=L();v=cl((f-10)/6)*cl((54-f)/6)
    for i in range(15):
        x=CX-190+i*9.4;y0=(i*53+f*(7+i%4))%150-30;n=5+(i*7)%5
        for q in range(n):
            y=y0-q*7+GY-120
            if 0<y<GY and v>.3:l.r(x,y,x+4,y+4,BL if q==0 else (CY if i%2 else MG) if q<3 else (DR[2] if i%2 else DM[2]));l.r(x+1+(q+i)%2,y+1,x+2+(q+i)%2,y+3,(20,16,50)) if q else None
    im.alpha_composite(l.i)
    for i,(x,y) in enumerate(ZON):
        k=f-27-i*2
        if 0<=k<5:rayoz(im,x,0,y-4,i*9+int(k/2),(CY,MG)[i%2],5,16*(1 if i%2 else -1))
        golpe(im,x,y-10,k,2.8,(CY,MG)[i%2])
@jefe('j58',None,(150,150,160),(CX-22,CX+20),('muerde',None),('ruge',lambda im,f,dx,j:chorro(im,f,fueN,10,CX-52,GY-74,5.6,.1,.03,11,1.15,1.6)),('ruge',fu58),vuela=8,col=(120,250,240),hit=(16,20,34))
def j58(l,s):
    t=s.t;P=getattr(s,'pts',None)
    if P is None:P=[(x+1.8*sin(t*2*pi/36+i*.6),y+2.2*sin(t*2*pi/36+i*.8+1)) for i,(x,y) in enumerate(curva(CD,30))]
    lz=getattr(s,'cab',1);cuerpoD(l,P[1:] if lz else P,t)
    if lz:
        for x,y,d in((CX-38,96,-1),(CX+30,76,1)):l.ln([(x,y),(x+d*8,y+7),(x+d*5,y+16)],DR[1 if d<0 else 2],6);[l.p([(x+d*5+q*4-2,y+15),(x+d*5+q*4+2,y+15),(x+d*5+q*5-1,y+23)],OR[1]) for q in(-1,0,1)]
        cabezaD(l,P[0][0]-8,P[0][1]-6,1,s.m,t,s.o)
# ================= 59 EL REY TORMENTA
NU=[(246,250,255),(176,190,228),(120,134,186),(76,86,138)];AMA=[(255,252,214),(255,222,80),(236,160,40),(160,96,24)]
def rayoP(l,x,y,z=1,c=AMA):l.p([(x-3*z,y-11*z),(x+6*z,y-11*z),(x+2*z,y-2*z),(x+7*z,y-2*z),(x-5*z,y+13*z),(x-1*z,y+2*z),(x-6*z,y+2*z)],c[1]);l.p([(x-3*z,y-11*z),(x+1*z,y-11*z),(x-3*z,y),(x-6*z,y+2*z)],c[0])
def corona59(l,w):l.p([(CX-26,24+w),(CX-30,2+w),(CX-17,12+w),(CX-9,-9+w),(CX+1,8+w),(CX+11,-10+w),(CX+18,11+w),(CX+31,0+w),(CX+27,23+w)],AMA[1]);l.p([(CX-26,24+w),(CX-30,2+w),(CX-18,12+w),(CX-18,24+w)],AMA[0]);l.p([(CX+18,11+w),(CX+31,0+w),(CX+27,23+w),(CX+16,23+w)],AMA[2]);l.r(CX-27,20+w,CX+27,26+w,AMA[2]);l.r(CX-27,20+w,CX+14,21+w,AMA[0]);[l.e(CX+x,23+w,2.8,2.6,c) for x,c in((-16,PC[1]),(0,UN[1]),(16,PC[1]))];[l.e(CX+x,y+w,2.6,2.6,AMA[0]) for x,y in((-30,1),(-9,-10),(11,-11),(31,-1))]
ray59=lambda l,x,y,i,k:rayoP(l,x,y,.95)
def fu59(im,f,dx,j):   # un tornado cruza de lado a lado
    u=(f-14)/38;X=CX-60-150*io(u)*1.0 if u<1 else CX-210
    if 0<=u<1.05:
        l=L();h=128*cl((f-14)/8)*cl((54-f)/6);n=22
        for q in range(n):
            z=q/n;y=GY+3-h*z;r=6+34*z**1.3;x=X+9*sin(z*4+f*.35)*z;c=(NU[1],NU[2],NU[1],NU[0])[(q+int(f/2))%4];l.e(x,y,r,3.6+z*3,c);l.ln([(x-r*.8,y+1),(x+r*.1,y+3+z*2)],NU[3] if q%3==0 else c,1)
        for q in range(12):e=f*.5+q*.9;z=(q*.083+.1);r=(12+42*z);l.r(X+cos(e)*r-1,GY-h*z+sin(e)*5-1,X+cos(e)*r+2,GY-h*z+sin(e)*5+1,(HN[1],MA[1],NU[0])[q%3])
        im.alpha_composite(orilla(l.i,(50,56,104)));polvo(im,X,GY,f%8,9,(220,228,246),2.4)
    for i,(x,y) in enumerate(sorted(ZON,key=lambda p:-p[0])):
        k=f-24-i*2.6
        if 0<=k<4:rayoz(im,x,4,y-6,i*3+int(k/2),AMA[1],4,-12)
        golpe(im,x,y-10,k,2.6,AMA[1])
@jefe('j59',None,(150,150,160),(CX-22,CX+20),('aplasta',lambda im,f,dx,j:chis(im,f,CX-60,GY-8,[AMA[1],BL],10,16,1.6)),('escupe',lambda im,f,dx,j:chorro(im,f,ray59,6,CX-34,GY-62,6.2,-.4,.04,11,1.9,2.4)),('ruge',fu59),vuela=10,col=(255,230,110),hit=(16,22,34))
def j59(l,s):
    a=s.m;t=s.t*2*pi/36;w=2*sin(t);k=max(0,1-abs(s.j+5)/7) if s.atk else 0;f_=s.atk and int(s.t)%6<2
    for q,(c,o) in enumerate(((NU[3],(3,5)),(NU[2],(0,2)))):[l.e(CX+x+o[0],y+o[1]+w*z,r,r*.86,c) for x,y,r,z in((-34,74,17,1),(-20,52,22,-1),(4,40,26,1),(28,54,22,-1),(40,76,17,1),(0,80,30,0),(-16,94,15,1),(18,94,16,-1))]
    [l.e(CX+x,y+w*z,r,r*.84,NU[1]) for x,y,r,z in((-34,73,15,1),(-20,51,20,-1),(3,39,24,1),(26,53,20,-1),(37,75,15,1),(-2,76,30,0))];[l.e(CX+x,y+w*z,r,r*.6,NU[0]) for x,y,r,z in((-27,42,11,-1),(-6,26,13,1),(22,42,9,-1),(-40,66,8,1))]
    # corona de rayos
    if getattr(s,'corona',1):corona59(l,w)
    # cejas, cara y barba de nube
    l.p([(CX-32,36+w),(CX-6,46+w),(CX-6,40+w),(CX-28,28+w)],NU[0]);l.p([(CX+30,36+w),(CX+5,46+w),(CX+5,40+w),(CX+26,28+w)],NU[0]);ojosG(l,CX-26,CX+7,45+w,s.o,17,12);bocaG(l,CX-23,65+w,CX+20,a,7,7,20,(40,44,96),AMA[1])
    g=12*a;[l.e(CX+x,y+w+g*(z),r,r*.8,NU[0] if x<12 else NU[1]) for x,y,r,z in((-28,76,9,.3),(26,76,9,.3),(-20,88,10,.8),(18,88,10,.8),(-6,92,12,1),(8,93,11,1),(-2,104,9,1),(0,113,5,1))];[l.e(CX+x,y+w+g,r,r*.6,NU[1]) for x,y,r in((-8,97,6),(8,99,5))]
    for d in(1,-1):   # manos de nube con rayo
        x,y=CX+d*52,(74 if d>0 else 76)+w*d*1.4-22*k*(1 if d<0 else .6);[l.e(x+q*7,y+v,r,r*.86,NU[2]) for q,v,r in((-1,1,9),(1,1,9),(0,-5,9))];[l.e(x-1+q*7,y-1+v,r,r*.8,NU[1 if d>0 else 0]) for q,v,r in((-1,1,7),(1,1,7),(0,-5,7))];rayoP(l,x-d*0,y-22,1.0) if d<0 else None
    [rayoP(l,CX+x,112+abs(x)*-.3,.62) for x in(-32,34)] if f_ or int(s.t/4)%5<3 else None
# ================= 60 EL DEVORADOR
VO=[(150,90,220),(66,34,120),(38,18,78),(18,8,42)];RM=[(255,190,240),(240,80,190),(170,40,150),(96,16,96)];HV=((120,30,170),(240,90,220),(255,240,255))
PLA=(((250,170,90),(206,110,60)),((120,200,250),(60,120,200)),((160,230,140),(80,160,90)),((250,210,110),(200,140,50)),((230,150,250),(150,80,190)))
def planeta(l,x,y,r,i):c,o=PLA[i%5];l.e(x,y,r,r,o);l.e(x-r*.18,y-r*.18,r*.82,r*.82,c);l.e(x-r*.4,y-r*.45,r*.3,r*.24,BL);l.e(x,y,r*1.7,r*.4,(255,236,200),1.4) if i%2==0 else l.ln([(x-r*.6,y+r*.1),(x+r*.5,y+r*.3)],o,2)
def fu60(im,f,dx,j):   # hoyo negro que se traga todo y revienta
    X,Y=CX-130,GY-54;v=eo((f-8)/16)*(1 if f<44 else max(0,1-(f-44)/3))
    if v>0:
        l=L();r=30*v
        for i in range(34):   # brazos de luz que giran
            q=((i*.0618*3+f*.03)%1);e=i*2.39996-f*.22-3*(1-q);R=r+58*(1-q)*v;c=(HV[1],PLA[1][0],HV[2],HV[0])[i%4];x,y=X+cos(e)*R,Y+sin(e)*R*.62;l.ln([(x,y),(x+cos(e+1.4)*7,y+sin(e+1.4)*5)],c,2)
        l.e(X,Y,r*1.9,r*.6,HV[0]);l.e(X,Y,r*1.66,r*.46,HV[1]);l.e(X,Y,r*1.3,r*.3,HV[2]);l.e(X,Y,r*1.08,r*1.08,HV[1]);l.e(X,Y,r*.98,r*.98,(10,4,24));k=L();k.e(X,Y+r*.16,r*1.7,r*.42,HV[1]);k.e(X,Y+r*.1,r*1.5,r*.3,HV[2]);z=np.array(k.i);z[:round(Y+r*.16)]=0;l.i.alpha_composite(Image.fromarray(z,'RGBA'));im.alpha_composite(orilla(l.i,(50,10,70)))
        for i in range(5):
            u=((f*.03+i*.2)%1);e=i*1.257+u*7;R=96*(1-u)
            if f<44:det(im,lambda l:planeta(l,X+cos(e)*R,Y+sin(e)*R*.6,2+5.4*(1-u*.7),i))
    if f>=44:
        l=L();k=f-44;[l.e(X,Y,8+k*q,(8+k*q)*.72,c,max(1.4,6-k*.4)) for q,c in((9,HV[1]),(7,HV[2]),(5,HV[0])) if k<14];n=np.array(l.i);n[GY+8:]=0;im.alpha_composite(orilla(Image.fromarray(n,'RGBA'),(60,10,80)));[golpe(im,x,y-14,k-i*.7,3.4,HV[1]) for i,(x,y) in enumerate(ZON)]
@jefe('j60',None,(150,150,160),(CX-22,CX+20),('muerde',None),('ruge',lambda im,f,dx,j:haz(im,CX-36,GY-46,CX-168,GY-14,f-13,24,HV,13)),('ruge',fu60),col=(240,100,220),hit=(16,20,44),z=1.3)
def j60(l,s):
    a=s.m;b=1.5*sin(s.t/36*2*pi);t=s.t*2*pi/36;so=getattr(s,'parte',0);k=max(0,1-abs(s.j+4)/7) if s.atk else 0;og=getattr(s,'ojo',1)
    if so in(0,1):
        # cuerpo de sombra con estrellas
        w=[2.4*sin(t+i*.9) for i in range(12)];Q=[(CX-44,119),(CX-52+w[0],96),(CX-44,76),(CX-50+w[1],56),(CX-40,38+b),(CX-34,18+b),(CX-20,6+b),(CX,1+b),(CX+21,6+b),(CX+35,18+b),(CX+42,38+b),(CX+52+w[2],54),(CX+47,76),(CX+56+w[3],94),(CX+48,119)];l.p(Q,VO[1]);l.p([(CX-44,119),(CX-52+w[0],96),(CX-44,76),(CX-50+w[1],56),(CX-40,38+b),(CX-34,18+b),(CX-20,6+b),(CX-4,2+b),(CX-24,16+b),(CX-32,40+b),(CX-36,60),(CX-34,84),(CX-36,119)],VO[0]);l.p([(CX+21,6+b),(CX+35,18+b),(CX+42,38+b),(CX+52+w[2],54),(CX+47,76),(CX+56+w[3],94),(CX+48,119),(CX+28,119),(CX+34,84),(CX+32,50)],VO[2])
        R=R_(8);[l.px(CX+R.randint(-32,34),R.randint(6,34)+b,((255,240,255),(200,160,250))[i%2]) for i in range(16)]
        for d in(1,-1):   # cuernos
            C_=[VO[0],RM[2],RM[3],VO[3]];P=curva([(CX+d*26,16+b),(CX+d*42,6+b),(CX+d*48,-8+b),(CX+d*38,-17+b)],12);[l.e(x,y,7.6-i*.5,7.6-i*.5,C_[1 if d<0 else 2]) for i,(x,y) in enumerate(P)];[l.e(x-1.4,y-1.6,2.6-i*.18,2.2-i*.16,RM[1]) for i,(x,y) in enumerate(P[:10])]
        l.p([(CX-9,4+b),(CX-1,-16+b),(CX+8,4+b)],RM[2]);l.p([(CX-9,4+b),(CX-1,-16+b),(CX-1,4+b)],RM[1])
        # ojo central y ojos
        if og:
            l.p([(CX-13,20+b),(CX-1,11+b),(CX+12,20+b),(CX-1,28+b)],(250,236,250));l.e(CX-1,19.6+b,6.6,7,RM[1]);l.e(CX-1,19.6+b,4.4,5,RO[2]);l.e(CX-1,19.6+b,1.6,6,NG);l.px(CX-4,17+b,BL)
            [l.e(CX+x,y+b,r,r*.8,RO[1]) or l.px(CX+x-1,y+b-1,RO[2]) for x,y,r in((-24,24,2.6),(23,24,2.6),(-30,33,2),(29,33,2))]
        l.p([(CX-34,34+b),(CX-6,45+b),(CX-6,40+b),(CX-31,27+b)],VO[3]);l.p([(CX+33,34+b),(CX+4,45+b),(CX+4,40+b),(CX+30,27+b)],VO[3]);ojosG(l,CX-29,CX+8,41+b,s.o if og else 3,18,13)
        # hocico enorme con galaxia adentro
        g=20*a;n=9;x0,x1=CX-36,CX+34;y0=62+b;l.r(x0,y0,x1,y0+14+g,(14,4,30));l.e(CX-1,y0+9+g*.6,26,4+g*.34,HV[0]);l.e(CX-1,y0+9+g*.6,17,2.4+g*.22,HV[1]);l.e(CX-1,y0+9+g*.6,8,1.2+g*.12,HV[2]);z=(x1-x0)/n;[l.p([(x0+i*z,y0),(x0+i*z+z-1,y0),(x0+i*z+z/2,y0+10+(i%2)*4)],BL) for i in range(n)];[l.p([(x0+(i+.5)*z,y0+15+g),(x0+(i+.5)*z+z-1,y0+15+g),(x0+(i+1)*z,y0+6+g-(i%2)*3)],BL) for i in range(n-1)];l.p([(x0-4,y0+13+g),(x1+4,y0+13+g),(x1-4,y0+22+g*.8),(x0+4,y0+22+g*.8)],VO[2])
        l.e(CX+1,112,15,6,RM[2]) if 0 else None;[l.p([(CX-46+i*15,119),(CX-40+i*15+w[4+i],108-(i%2)*4),(CX-32+i*15,119)],VO[3]) for i in range(6)]
        # anillo de planetas
    if so in(0,2):
        for d in(1,-1):   # garras enormes
            x=CX+d*51;y=(98 if d<0 else 95)+b*(1 if d<0 else -1)-24*k*(d<0);c=[VO[0],VO[1],VO[2]] if d<0 else [VO[1],VO[2],VO[3]];l.e(x,y,15,13,c[1]);l.e(x-4,y-4,8,6,c[0]);[(l.ln([(x-10+q*7,y+4),(x-13+q*7,y+15)],c[1 if q%2==0 else 2],6),l.p([(x-16+q*7,y+15),(x-10+q*7,y+15),(x-15+q*7,y+25)],RM[0 if d<0 else 1])) for q in range(4)]
    if so==0:
        for i in range(5):e=t+i*2*pi/5;z=sin(e);planeta(l,CX+cos(e)*62,2+b+z*9,4.4+z*1.2,i) if z>-.35 or abs(cos(e))>.75 else None
