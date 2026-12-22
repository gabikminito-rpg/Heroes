"""jefes 47 a 50"""
from utj import *
import j41
# ================= 47 EL CASCANUECES
UN=[(255,150,140),(218,50,56),(158,30,50),(104,20,42)];PI_=[(255,232,204),(244,200,160),(206,150,116),(150,98,84)];AZU=[(120,160,230),(50,86,180),(34,58,132),(22,36,88)];HN=[(108,104,134),(56,52,80),(36,34,58),(22,20,40)]
nuez=lambda l,x,y,i,k,r=6:(l.e(x,y,r,r*.9,MA[1]),l.e(x-r*.3,y-r*.3,r*.5,r*.4,MA[0]),l.ln([(x-r*.2,y-r*.8),(x+r*.2,y),(x-r*.1,y+r*.8)],MA[3]),l.px(x+r*.5,y+r*.2,MA[3]))
def soldadito(l,x,y,u,i,k):
    h=44*u;Y=y+4;[l.r(x+d*4-2,Y-h*.26,x+d*4+2,Y,HN[1]) for d in(-1,1)];l.r(x-7,Y-h*.6,x+7,Y-h*.24,UN[1]);l.r(x+3,Y-h*.6,x+7,Y-h*.24,UN[2]);l.ln([(x-6,Y-h*.58),(x+5,Y-h*.28)],BL,2);l.r(x-6,Y-h*.8,x+6,Y-h*.58,PI_[1]);l.r(x-6,Y-h*1.12,x+6,Y-h*.78,HN[1]);l.r(x-6,Y-h*1.12,x-4,Y-h*.8,HN[0]);l.r(x-6,Y-h*.84,x+6,Y-h*.8,OR[1]);l.r(x-4,Y-h*.72,x-3,Y-h*.68,RO[1]);l.r(x+2,Y-h*.72,x+3,Y-h*.68,RO[1]);l.r(x-4,Y-h*.64,x+4,Y-h*.62,NG);l.ln([(x-10,Y-h*.2),(x-14,Y-h*1.2)],MA[1],2);l.p([(x-16,Y-h*1.16),(x-14.6,Y-h*1.44),(x-12,Y-h*1.16)],AC[0])
@jefe('j47','G',(60,56,84),(CX-14,CX+12),('estoca',lambda im,f,dx,j:det(im,lambda l:arcoG(l,CX-52,GY-52,34,56,2.0,4.0,(255,250,230)),(150,130,90)) if 0<=j<5 else None),('ruge',lambda im,f,dx,j:chorro(im,f,nuez,8,CX-22,GY-74,5.8,-1.4,.16,11,1.5,1.7)),('ruge',lambda im,f,dx,j:(columnas(im,f,soldadito,25,8,CX-58,-18,1.5,19),[golpe(im,x,y-20,f-31-i*1.7,2.2,(255,226,130)) for i,(x,y) in enumerate(ZON[:7])])),col=(255,214,110),hit=(16,24,35))
def j47(l,s):
    a=s.m;b=1.2*sin(s.t/36*2*pi);t=s.t*2*pi/36;sal=getattr(s,'saludo',0);k=max(0,1-abs(s.j+5)/7) if (s.atk and s.modo=='a1') else 0
    # brazo derecho (atras) con sable
    l.p([(CX+20,60+b),(CX+31,62+b),(CX+35,84+b),(CX+24,86+b)],UN[2]);l.r(CX+24,84+b,CX+36,88+b,OR[2]);l.e(CX+30,91+b,5,4.6,PI_[2])
    # piernas y saco
    for d in(1,-1):l.r(CX+d*12-7,96,CX+d*12+6,119,HN[1 if d<0 else 2]);l.r(CX+d*12-7,96,CX+d*12-5,119,HN[0 if d<0 else 1]);l.r(CX+d*12-7,96,CX+d*12+6,99,BL)
    l.p([(CX-24,58+b),(CX+22,58+b),(CX+26,102),(CX-28,102)],UN[1]);l.p([(CX-24,58+b),(CX-17,58+b),(CX-20,102),(CX-28,102)],UN[0]);l.p([(CX+13,58+b),(CX+22,58+b),(CX+26,102),(CX+14,102)],UN[2]);l.r(CX-28,98,CX+26,102,OR[1]);l.r(CX+14,98,CX+26,102,OR[2]);l.r(CX-26,86+b,CX+24,91+b,HN[1]);l.r(CX-6,84+b,CX+4,93+b,OR[1]);l.r(CX-3,87+b,CX+1,90+b,HN[1]);l.ln([(CX-22,60+b),(CX+20,86+b)],BL,3);l.ln([(CX+18,60+b),(CX-24,86+b)],BL,3);[(l.e(CX+d*8-1,y+b,2,2,OR[1]),l.px(CX+d*8-2,y-1+b,OR[0])) for y in(70,79) for d in(-2.2,2.2)]
    # cabeza
    l.rr(CX-25,14+b,CX+23,62+b,PI_[1]);l.r(CX-24,14+b,CX-20,60+b,PI_[0]);l.r(CX+15,15+b,CX+23,60+b,PI_[2]);[(l.p([(CX+d*24-1,20+b),(CX+d*33-1,26+b),(CX+d*32-1,46+b),(CX+d*24-1,52+b)],BL if d<0 else (214,208,220))) for d in(-1,1)]
    g=14*a;l.p([(CX-15,54+b),(CX+13,54+b),(CX+11,68+b+g),(CX-1,78+b+g),(CX-13,68+b+g)],BL);l.p([(CX+5,60+b+g),(CX+13,58+b+g),(CX+11,68+b+g),(CX-1,78+b+g)],(214,208,220));[l.ln([(CX+x,62+b+g),(CX+x*.6,73+b+g)],(200,194,210)) for x in(-8,-2,5)]
    l.r(CX-18,46+b,CX+16,52+b+g,NG);l.r(CX-12,50+b+g*.7,CX+10,52+b+g,(214,70,86)) if a>.25 else None;l.r(CX-18,52+b+g,CX+16,57+b+g,PI_[1]);l.r(CX+8,52+b+g,CX+16,57+b+g,PI_[2]);[l.r(CX-17+i*4.8,46+b,CX-13.6+i*4.8,49+b+a*2,BL) for i in range(7)];[l.r(CX-17+i*4.8,49+b+g-a*2,CX-13.6+i*4.8,52+b+g,BL) for i in range(7)]
    l.p([(CX-3,36+b),(CX+2,36+b),(CX+4,43+b),(CX-6,43+b)],PI_[2]);[l.p([(CX-1,42+b),(CX+d*10-1,41+b),(CX+d*24-1,45+b),(CX+d*27-1,39+b),(CX+d*22-1,49+b),(CX+d*8-1,48+b)],HN[1 if d<0 else 2]) for d in(-1,1)];[l.e(CX+d*17-1,39+b,3.4,2.6,(250,130,130)) for d in(-1,1)]
    ojosG(l,CX-20,CX+4,25+b,s.o,14,10);l.p([(CX-23,20+b),(CX-5,27+b),(CX-5,23+b),(CX-21,16+b)],HN[1]);l.p([(CX+21,20+b),(CX+3,27+b),(CX+3,23+b),(CX+19,16+b)],HN[1])
    # sombrero
    l.p([(CX-24,14+b),(CX-27,-14+b),(CX+25,-14+b),(CX+22,14+b)],HN[1]);l.p([(CX-24,14+b),(CX-27,-14+b),(CX-21,-14+b),(CX-18,14+b)],HN[0]);l.p([(CX+12,14+b),(CX+14,-14+b),(CX+25,-14+b),(CX+22,14+b)],HN[2]);l.r(CX-28,-17+b,CX+26,-13+b,OR[1]);l.r(CX+14,-17+b,CX+26,-13+b,OR[2]);l.r(CX-28,-17+b,CX+10,-17+b,OR[0]);l.p([(CX-28,14+b),(CX+24,14+b),(CX+20,20+b),(CX-32,19+b)],HN[2]);l.r(CX-25,9+b,CX+23,13+b,OR[1]);estr(l,CX-1,-1+b,9,OR[1]);estr(l,CX-1.6,-1.6+b,5,OR[0]);[l.ln([(CX-24+i*8,-12+b),(CX-20+i*8,-8+b),(CX-16+i*8,-12+b)],OR[2]) for i in range(6)]
    # brazo izquierdo (frente)
    [l.e(CX+d*26-1,60+b,9,5,OR[1 if d<0 else 2]) for d in(-1,1)];[l.r(CX+d*26-1+q*4-1,63+b,CX+d*26-1+q*4,67+b,OR[2 if d<0 else 3]) for d in(-1,1) for q in(-1.6,-.5,.6,1.6)]
    if sal:l.ln([(CX-28,64+b),(CX-42,52+b),(CX-26,24+b)],UN[1],8);l.e(CX-26,22+b,5,5,PI_[1])
    else:
        hx,hy=CX-44-12*k,86+b-24*k;l.ln([(CX-29,65+b),(CX-40-4*k,76+b-8*k),(hx,hy)],UN[1],9);l.ln([(CX-31,63+b),(CX-42-4*k,74+b-8*k)],UN[0],2);l.e(hx,hy+2,5.6,5.4,PI_[1]);e=-1.95-.35*k;ux,uy=cos(e),sin(e);l.p([(hx-uy*2.6,hy+ux*2.6),(hx+ux*52-uy*2,hy+uy*52+ux*2),(hx+ux*60,hy+uy*60),(hx+ux*52+uy*3,hy+uy*52-ux*3),(hx+uy*2.6,hy-ux*2.6)],AC[1]);l.ln([(hx,hy),(hx+ux*58,hy+uy*58)],AC[0],2);l.ln([(hx-uy*9,hy+ux*9-1),(hx+uy*9,hy-ux*9-1)],OR[1],4);l.e(hx,hy+3,4.4,4.4,PI_[1])
# ================= 48 LA MÁQUINA MALDITA
MQ=[(214,150,255),(130,70,214),(88,44,156),(54,26,104)];BIC=("1......1","11.11.11",".111111.",".111111.",".111111.",".111111.","..1..1..",".11..11.")
def fantas(l,x,y,i,k):   # bicho pixel de un ojo
    c=PC[(i*2+1)%6];z=2.2;o=tuple(int(v*.7) for v in c);[[l.r(x-8.8+u*z,y-9+v*z,x-8.8+u*z+z-1,y-9+v*z+z-1,c if u<5 else o) for u,q in enumerate(r) if q=='1'] for v,r in enumerate(BIC)];l.r(x-5,y-3,x+1,y+1,BL);l.r(x-4,y-2,x-1,y+1,NG)
TET=(((1,0),(0,1),(1,1),(2,1),(1,2)),((0,0),(2,0),(0,1),(1,1),(2,1)),((0,0),(1,0),(2,0),(0,1),(2,1),(0,2),(1,2),(2,2)),((0,0),(1,0),(0,1),(1,1),(0,2)),((0,0),(1,1),(0,1),(2,1),(2,2)))
def bloq(l,x,y,i,k,z=7):
    c=PC[i%6];P=TET[i%5];w=max(p[0] for p in P)+1;h=max(p[1] for p in P)+1
    for a,b in P:X,Y=x-w*z/2+a*z,y-(h-b)*z;l.r(X,Y,X+z-1,Y+z-1,c);l.r(X,Y,X+z-1,Y+1,tuple(min(255,int(v*.5+128)) for v in c));l.r(X,Y+z-2,X+z-1,Y+z-1,tuple(int(v*.62) for v in c));l.r(X+z-1,Y,X+z-1,Y+z-1,tuple(int(v*.62) for v in c))
def fu48(im,f,dx,j):
    cae(im,f,bloq,ZON,20,1.8,170,10,lambda im,x,y,j,i:(golpe(im,x,y-8,j,2.6,PC[i%6]),det(im,lambda l:bloq(l,x,y+3,i,0),OL) if j<8 else None))
    if 38<=f<54 and f%6<4:det(im,lambda l:(txc(l,CX-126,GY-104,'GAME',(255,90,120),5),txc(l,CX-126,GY-74,'OVER',(255,90,120),5)) if 0 else (l.ln([(CX-170,GY-90),(CX-84,GY-90)],(0,0,0),1) if 0 else txG(l,CX-127,GY-112,'GAME',(255,96,130),4),txG(l,CX-127,GY-86,'OVER',(255,96,130),4)),(60,14,50))
def txG(l,x,y,s,c,z):   # 3x5 con V y E
    F=dict(G='011100101101011',A='010101111101101',M='101111111101101',E='111100110100111',O='111101101101111',V='101101101101010',R='110101110101101');w=len(s)*4*z-z;x-=w/2
    for h in s:[l.r(x+(i%3)*z,y+(i//3)*z,x+(i%3)*z+z-1,y+(i//3)*z+z-1,c) for i,v in enumerate(F[h]) if v=='1'];x+=4*z
@jefe('j48','G',(70,60,110),(CX-20,CX+20),('embiste',None),('ruge',lambda im,f,dx,j:chorro(im,f,fantas,6,CX-28,GY-70,5.4,-.5,.02,11,2.1,2.6)),('ruge',fu48),col=(120,240,250),hit=(16,24,34))
def j48(l,s):
    a=s.m;b=1.2*sin(s.t/36*2*pi);t=s.t;pt=getattr(s,'pant',1);w=3*sin(t*2*pi/36);ab=getattr(s,'brazos',1)
    # brazos de cable con palanca y boton
    if ab:
        k=-16*max(0,1-abs(s.j+4)/7) if s.atk else 0;P=curva([(CX+34,66),(CX+48,72),(CX+54,88+w),(CX+48,100+w)],12);l.ln(P,HN[1],5);l.ln(P,HN[0],1);l.rr(CX+41,98+w,CX+56,110+w,HN[1]);[l.e(CX+x,y+w,2,2,c) for x,y,c in((45,102,PC[0]),(51,102,PC[1]),(48,106,PC[2]))]
    caja3(l,CX-32,26+b,60,90,12,8,MQ);l.r(CX-32,108,CX+28,116,MQ[3])
    # marquesina
    q=int(t/4)%2;caja3(l,CX-37,3+b,70,20,13,8,[(255,250,200),(255,206,70),(200,140,40),(150,90,30)]);l.r(CX-35,5+b,CX+31,21+b,(60,16,60));txc(l,CX-2,8+b,'OVER' if 0 else 'GAME',(255,110,160) if pt else (110,50,90),2);[l.e(CX-34+i*7.2,4+b,1.4,1.4,BL if (i+q)%2 and pt else OR[2]) for i in range(10)];[l.e(CX-34+i*7.2,22+b,1.4,1.4,BL if (i+q)%2==0 and pt else OR[2]) for i in range(10)]
    # pantalla
    l.r(CX-29,27+b,CX+25,74+b,HN[2]);l.r(CX-26,30+b,CX+22,71+b,(22,20,44) if pt else (14,12,26))
    if pt:
        [l.r(CX-26,y+b,CX+22,y+b,(34,34,66)) for y in range(31,71,3)];ojosG(l,CX-22,CX+3,35+b,s.o,15,11);bocaG(l,CX-21,52+b,CX+17,a,7,5,17,(6,6,20),(230,80,120));[l.px(CX-24+((i*17+int(t))%44),32+b+(i*7)%5,CI[1]) for i in range(5)]
    else:l.ln([(CX-24,46+b),(CX-14,32+b)],(50,50,80),2)
    l.r(CX+29,30+b,CX+30,70+b,CY);l.r(CX+36,24+b,CX+37,64+b,MG)
    # tablero
    l.p([(CX-32,75+b),(CX+28,75+b),(CX+34,86+b),(CX-40,86+b)],MQ[0]);l.r(CX-40,86+b,CX+34,91+b,MQ[2]);l.r(CX-40,86+b,CX+34,86+b,MQ[1]);jx=5*sin(t*.35)*(1.6 if s.atk else .6);l.e(CX-22,80+b,5,2.4,HN[1]);l.ln([(CX-22,80+b),(CX-22+jx,70+b)],AC[1],3);l.e(CX-22+jx,67+b,5,5,UN[1]);l.e(CX-23.6+jx,65.4+b,2,1.8,UN[0]);[l.e(CX+x,80+b+(int(t/5+i)%4==0),4,2.4,c) for i,(x,c) in enumerate(((-6,PC[1]),(4,PC[2]),(14,PC[3]),(23,PC[0])))]
    # puerta de monedas
    l.r(CX-20,95,CX+16,112,HN[1]);l.r(CX-20,95,CX+16,96,HN[0]);[(l.r(CX+x,98,CX+x+10,108,HN[2]),l.r(CX+x+4,100,CX+x+6,105,OR[1])) for x in(-17,3)];[l.r(CX-19+i*5,110,CX-17+i*5,112,BL) for i in range(8)]
    if ab:
        hx,hy=CX-52,86-w+k;P=curva([(CX-34,64),(CX-48,66+k*.3),(CX-58,76-w+k*.7),(hx,hy)],12);l.ln(P,HN[1],5);l.ln(P,HN[0],1);l.rr(hx-9,hy,hx+7,hy+13,UN[1]);l.r(hx-8,hy,hx+5,hy+1,UN[0]);l.r(hx+4,hy+2,hx+7,hy+12,UN[2]);[l.p([(hx-9+q*5.4,hy+13),(hx-5+q*5.4,hy+13),(hx-8+q*5.4,hy+20)],BL) for q in range(3)]
# ================= 49 MEGA ROBOT
LD=[[(255,150,140),(222,50,56),(164,30,48),(110,20,40)],[(150,200,255),(50,120,220),(34,82,166),(22,52,116)],[(255,244,160),(250,200,50),(206,146,30),(146,96,24)],[(180,240,160),(84,186,90),(54,136,74),(34,90,58)],AC]
def lad(l,x,y,w,h,c,n=None,bot=1):   # pieza de armar
    l.r(x,y,x+w,y+h,c[1]);l.r(x,y,x+w,y,c[0]);l.r(x,y,x+1,y+h,c[0]);l.r(x+w-max(2,w*.16),y+1,x+w,y+h,c[2]);l.r(x,y+h,x+w,y+h,c[3]);n=n or max(1,int(w/9))
    if bot:[(l.r(x+w*(i+.5)/n-2.6,y-3,x+w*(i+.5)/n+2.6,y-1,c[1]),l.r(x+w*(i+.5)/n-2.6,y-3,x+w*(i+.5)/n+1,y-3,c[0])) for i in range(n)]
def puno(l,x,y,i,k,z=1,c=LD[0]):
    l.rr(x-13*z,y-10*z,x+10*z,y+10*z,c[1]);l.r(x-12*z,y-10*z,x+6*z,y-9*z,c[0]);l.r(x+5*z,y-8*z,x+10*z,y+9*z,c[2]);[l.r(x-13*z,y-9*z+q*5*z,x-6*z,y-6*z+q*5*z,c[0]) for q in range(4)];[l.r(x-13*z,y-5.4*z+q*5*z,x-5*z,y-5*z+q*5*z,c[3]) for q in range(3)];l.r(x+10*z,y-6*z,x+16*z,y+6*z,AC[1]);l.r(x+10*z,y-6*z,x+16*z,y-5*z,AC[0])
punoV=lambda l,x,y,i,k:(puno(l,x,y,i,k,.86,LD[(0,1,2,3)[i%4]]),llama(l,x+15,y+7,12,-0.1,0) if 0 else l.p([(x+14,y-5),(x+26+int(k)%3*3,y),(x+14,y+5)],LV[1]),l.p([(x+14,y-2.6),(x+20+int(k)%3*2,y),(x+14,y+2.6)],LV[0]))
def punoD(l,x,y,i,k):   # puño gigante de frente que cae
    c=LD[(0,1,2)[i%3]];l.r(x-9,y-56,x+9,y-26,AC[1]);l.r(x-9,y-56,x-7,y-26,AC[0]);l.r(x+5,y-56,x+9,y-26,AC[2]);[l.r(x-9,y-52+q*8,x+9,y-51+q*8,AC[3]) for q in range(3)];l.rr(x-19,y-30,x+19,y+2,c[1]);l.r(x-18,y-30,x+12,y-28,c[0]);l.r(x+12,y-28,x+19,y+1,c[2]);[l.r(x-18+q*9.4,y-10,x-11+q*9.4,y+2,c[0]) for q in range(4)];[l.r(x-10+q*9.4,y-10,x-10+q*9.4,y+2,c[3]) for q in range(3)]
@jefe('j49',None,(150,150,160),(CX-22,CX+20),('aplasta',None),('ruge',lambda im,f,dx,j:chorro(im,f,punoV,4,CX-46,GY-54,6.4,-.4,.0,11,2.9,1)),('ruge',lambda im,f,dx,j:cae(im,f,punoD,[ZON[i] for i in(0,2,3,5,7)],22,3.4,180,13,lambda im,x,y,j,i:(golpe(im,x,y-10,j,3.6,(255,226,120)),polvo(im,x,y,j,9,s=2.8),det(im,lambda l:punoD(l,x,y+2,i,0)) if j<4 else None))),col=(255,226,90),hit=(16,20,36))
def j49(l,s):
    a=s.m;b=1.4*sin(s.t/36*2*pi);t=s.t;P_=getattr(s,'partes',(1,2,3,4,5));k=max(0,1-abs(s.j+5)/7) if (s.atk and s.modo=='a1') else 0
    if 5 in P_:   # brazo de atras
        lad(l,CX+32,52+b,17,13,LD[2],2);lad(l,CX+35,66+b,13,16,LD[1],1);puno(l,CX+42,92+b,0,0,.82,[LD[0][1],LD[0][2],LD[0][3],LD[0][3]])
    if 1 in P_:
        for d in(1,-1):c=LD[1];x=CX+d*17;lad(l,x-9,98,18,12,c if d<0 else [c[1],c[2],c[3],c[3]],2,0);lad(l,x-14,109,26,14,LD[0] if d<0 else [LD[0][1],LD[0][2],LD[0][3],LD[0][3]],2,0);l.r(x-14,120,x+12,123,LD[0][3])
        lad(l,CX-24,88+b*.3,46,11,LD[2],4,0)
    if 2 in P_:
        lad(l,CX-31,48+b,60,40,LD[0],6);l.r(CX-31,60+b,CX+29,60+b,LD[0][2]);l.r(CX-31,74+b,CX+29,74+b,LD[0][2]);l.r(CX-21,54+b,CX+17,82+b,HN[1]);l.r(CX-19,56+b,CX+15,80+b,(18,30,60))
        hh=('0110110','1111111','1111111','0111110','0011100','0001000');z=2.4+.3*(int(t/6)%2);[[l.r(CX-2+(u-3.5)*z,68+b+(v-3)*z,CX-2+(u-3.5)*z+z,68+b+(v-3)*z+z,(255,80,120) if v<3 else (220,40,96)) for u,q in enumerate(r) if q=='1'] for v,r in enumerate(hh)];[l.r(CX-18,y+b,CX+14,y+b,(30,50,90)) for y in(58,78)]
    if 4 in P_:
        lad(l,CX-7,40+b,13,8,AC,1,0);lad(l,CX-23,6+b,44,35,LD[2],4);l.r(CX-19,11+b,CX+17,37+b,HN[1]);l.r(CX-17,13+b,CX+15,35+b,(18,30,60));ojosG(l,CX-16,CX+3,14+b,s.o,12,8);bocaG(l,CX-15,25+b,CX+12,a,6,4,11,(6,8,24),(230,80,120));[lad(l,CX+d*27-5-1,16+b,9,16,LD[1],1,0) for d in(-1,1)];l.r(CX-3,-6+b,CX+1,3+b,AC[1]);l.e(CX-1,-9+b,4.6,4.6,(255,80,100) if int(t/6)%2 else (255,170,170));l.e(CX-2.4,-10.4+b,1.6,1.4,BL)
    if 3 in P_:
        lad(l,CX-50,50+b,19,14,LD[2],2);lad(l,CX-50,65+b-22*k,14,17,LD[1],1,0);puno(l,CX-46-4*k,94+b-46*k,0,0,1.0,LD[0])
# ================= 50 EL TROMPO DE PASTOR
CN=[(255,176,110),(232,104,50),(182,66,40),(120,38,36)];HJ=[(180,236,130),(90,180,84),(56,132,72),(34,92,58)]
pinr=lambda l,x,y,i,k:(l.e(x,y,7,6.6,OR[2]),l.e(x-.5,y-.5,6,5.6,OR[1]),l.e(x,y,2.4,2.2,OR[2]),[l.px(x+cos(q*1.05+k*.4)*4.4,y+sin(q*1.05+k*.4)*4.2,OR[0]) for q in range(6)])
def pina(l,x,y,r=13,t=0):
    for i,(d,h) in enumerate(((-11,12),(11,12),(-6,18),(6,18),(0,22))):l.p([(x+d*.3-4,y-r*.9),(x+d+sin(t+i)*1,y-r*.9-h),(x+d*.3+4,y-r*.9)],HJ[1 if i%2 else 2]);l.ln([(x+d*.3-1,y-r*.9),(x+d+sin(t+i)*1,y-r*.9-h+3)],HJ[0])
    l.e(x,y,r,r*1.1,OR[2]);l.e(x-1,y-1,r*.92,r*1.0,OR[1]);[l.ln([(x-r*.8+q*r*.4,y-r*.8),(x-r*.4+q*r*.4,y+r*.8)],OR[2]) for q in range(4)];[l.ln([(x+r*.8-q*r*.4,y-r*.8),(x+r*.4-q*r*.4,y+r*.8)],OR[2]) for q in range(4)];l.e(x-r*.4,y-r*.5,r*.3,r*.26,OR[0])
def cuch(l,x0,y0,e,L_=40,m=None):
    ux,uy=cos(e),sin(e);nx,ny=-uy,ux;l.p([(x0+nx*4,y0+ny*4),(x0+ux*L_+nx*5,y0+uy*L_+ny*5),(x0+ux*(L_+9)-nx*3,y0+uy*(L_+9)-ny*3),(x0-nx*3,y0-ny*3)],AC[1]);l.ln([(x0+nx*3,y0+ny*3),(x0+ux*L_+nx*4,y0+uy*L_+ny*4)],AC[0],2);l.ln([(x0,y0),(x0-ux*12,y0-uy*12)],MA[3],6);l.ln([(x0-ux*1,y0-uy*1),(x0-ux*11,y0-uy*11)],MA[1],3)
@jefe('j50','G',(110,112,136),(CX-22,CX+20),('gira',None),('ruge',lambda im,f,dx,j:chorro(im,f,pinr,8,CX-22,GY-84,5.6,-1.8,.18,11,1.5,1.9)),('ruge',lambda im,f,dx,j:cae(im,f,lambda l,x,y,i,k:pina(l,x,y-10,11,k),ZON,21,2,170,10,lambda im,x,y,j,i:(golpe(im,x,y-8,j,2.6,OR[1]),chis(im,j+14,x,y-6,[OR[1],OR[0],HJ[1]],6,14,1.2)))),col=(255,190,80),hit=(16,24,35))
def j50(l,s):
    a=s.m;b=1.2*sin(s.t/36*2*pi);t=s.t;nc=getattr(s,'capas',12);pi_=getattr(s,'pina',1);fu=getattr(s,'fuego',1);k=max(0,1-abs(s.j+5)/7) if s.atk else 0
    if fu:   # parrilla con fuego atras
        [llama(l,CX+x,100,16,(h+6*sin(t*.5+x))*fu,t*.4+x) for x,h in((-34,46),(-22,64),(22,66),(35,48))]
    l.r(CX-2,-2,CX+1,110,AC[2]);l.r(CX-2,-2,CX-2,110,AC[0])
    if fu:
        for d in(1,-1):   # brazos con cuchillos
            e=(pi+.5-.9*k) if d<0 else (-.5+.7*k);w=2*sin(t*2*pi/36+d);x1,y1=CX+d*44,68+w-10*k;l.ln([(CX+d*24,58),(CX+d*36,66+w),(x1,y1)],CN[1 if d<0 else 2],8);l.ln([(CX+d*24,56),(CX+d*36,64+w)],CN[0 if d<0 else 1],2);cuch(l,x1+d*2,y1-2,e if d<0 else e,34)
    R=R_(3)
    for i in range(12):   # capas de carne de abajo hacia arriba
        if i>=nc:break
        y=99-i*6.4+b*i/12;w=(15+i*2.2-max(0,i-9)*5)*(1);o=1.6*sin(i*2.1+t*.0);c=[CN[1],(214,84,44),(242,124,62)][i%3];l.rr(CX-w+o,y-6,CX+w+o,y,c);l.r(CX-w+o+1,y-6,CX+w*.3+o,y-6,CN[0]);l.r(CX-w+o,y-5,CX-w+o+3,y-1,CN[0]);l.r(CX+w*.62+o,y-5,CX+w+o,y,CN[2]);l.r(CX+w*.88+o,y-4,CX+w+o,y,CN[3]);l.r(CX-w+o+2,y,CX+w+o-2,y,CN[2]);[l.r(CX+q+o,y-4+(i%2),CX+q+o+3,y-3+(i%2),CN[3] if i%2 else CN[0]) for q in(-w*.5,w*.1,w*.4)]
    if nc>=11:ojosG(l,CX-23,CX+5,40+b,s.o,15,11);l.p([(CX-27,35+b),(CX-7,43+b),(CX-7,39+b),(CX-25,30+b)],CN[3]);l.p([(CX+25,35+b),(CX+4,43+b),(CX+4,39+b),(CX+23,30+b)],CN[3]);bocaG(l,CX-19,58+b,CX+16,a,6,6,20,NG,(240,90,90))
    if pi_:pina(l,CX-1,10+b,16,t*2*pi/36)
    l.p([(CX-36,104),(CX+34,104),(CX+38,119),(CX-40,119)],AC[1]);l.r(CX-38,101,CX+36,106,AC[0]);l.r(CX+16,102,CX+36,106,AC[2]);l.p([(CX+18,107),(CX+34,107),(CX+38,119),(CX+22,119)],AC[3]);l.r(CX-40,118,CX+38,119,AC[3]);[l.e(CX+x,112,3,3,c) for x,c in((-28,UN[1]),(-19,OR[1]),(-10,HJ[1]))];l.r(CX+2,110,CX+14,114,(40,40,60));l.r(CX+4,111,CX+8,113,(120,250,140))
