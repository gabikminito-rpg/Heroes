"""jefes 21 a 30: cuerpos, ataques y ultis"""
from motorj import *
bola=lambda c,c2,r=3,cr=.0:lambda l,x,y,i,k:(l.e(x,y,r+(i%2)*.8+k*cr,r+(i%2)*.8+k*cr,c),l.e(x-r*.3,y-r*.35,r*.4,r*.35,c2))
def esfera(l,x,y,r,c,ry=None):ry=ry or r;l.e(x+r*.04,y+ry*.03,r,ry,c[2]);l.e(x-r*.05,y-ry*.06,r*.93,ry*.92,c[1]);l.e(x-r*.34,y-ry*.4,r*.42,ry*.34,c[0])
# ================= 21 EL REY DE ARENA
AR=[(255,242,196),(238,204,132),(204,160,92),(154,112,68)]
def torre(l,x,y0,y1,w,c,n=3):
    l.r(x-w,y0,x+w,y1,c[1]);l.r(x-w,y0,x-w+2,y1,c[0]);l.r(x+w*.45,y0,x+w,y1,c[2]);l.r(x+w-1,y0,x+w,y1,c[3]);l.r(x-w-2,y0-3,x+w+2,y0+1,c[1]);l.r(x-w-2,y0-3,x+w*.3,y0-3,c[0]);l.r(x+w*.5,y0-3,x+w+2,y0+1,c[2]);s=(2*w+5)/(2*n-1)
    for i in range(n):a=x-w-2+i*2*s;l.r(a,y0-8,a+s-1,y0-3,c[1 if i<n-1 else 2]);l.r(a,y0-8,a+s-1,y0-8,c[0])
def fa21(im,f,dx,j):chorro(im,f,bola((226,186,112),(255,240,190),5),6,CX-26,GY-46,5.4,-2.6,.24,12,1.8,1.4)
def fu21(im,f,dx,j):
    onda(im,CX-40,GY,j-3,(238,204,132),14,150)
    def ola(l,x,y,u,i,k):h=(34+i*3)*u;l.p([(x-15,y+3),(x-12,y-h*.5),(x-18-3*u,y-h),(x-4,y-h*.92),(x+7,y-h*.55),(x+14,y+3)],AR[1]);l.p([(x+2,y-h*.7),(x+7,y-h*.55),(x+14,y+3),(x+5,y+3)],AR[2]);l.p([(x-18-3*u,y-h),(x-4,y-h*.92),(x-8,y-h*.8)],AR[0]);[l.r(x-10+q*5,y-h*(.3+.14*q),x-8+q*5,y-h*(.3+.14*q)+1,AR[0]) for q in range(4)]
    columnas(im,f,ola,27,7,CX-52,-20,1.6,14)
@jefe('j21','G',(210,164,96),(CX-24,CX+22),('aplasta',lambda im,f,dx,j:polvo(im,CX-46,GY,j,9,AR[1],2.6)),('escupe',fa21),('aplasta',fu21),col=(255,226,150),hit=(16,24,33))
def j21(l,s):
    w=1.4*sin(s.t*.35);a=s.m
    def bandera(x,y,c,h=13):l.r(x,y-h,x+1,y,MA[2]);l.p([(x+2,y-h),(x+7,y-h+1+w),(x+13,y-h+3-w),(x+13,y-h+7-w),(x+7,y-h+6+w),(x+2,y-h+7)],c)
    torre(l,CX+26,54,117,11,[AR[1],AR[2],AR[3],(120,84,56)]);torre(l,CX+2,30,70,15,AR,4);bandera(CX+1,22,(60,140,214),16);bandera(CX+26,46,(224,70,74))
    l.r(CX+14,60,CX+36,72,AR[2]) if 0 else None;l.r(CX-30,64,CX+30,118,AR[1]);l.r(CX+14,64,CX+30,118,AR[2]);[l.r(CX-30+i*9,58,CX-25+i*9,64,AR[1 if i<5 else 2]) or l.r(CX-30+i*9,58,CX-25+i*9,58,AR[0]) for i in range(7)];l.r(CX-30,64,CX+12,65,AR[0]);torre(l,CX-32,50,118,11,AR);bandera(CX-32,42,(224,70,74))
    [l.r(CX+x,y,CX+x+3,y+7,(110,76,54)) for x,y in((-35,60),(23,64),(0,42))];[l.px(CX+x,y,AR[3]) for x,y in((-24,70),(8,60),(-10,36),(6,52),(-38,84),(-26,98),(20,90),(26,104),(-2,68),(12,74))]
    ojosG(l,CX-20,CX+5,70,s.o,13,9);l.p([(CX-23,64),(CX-6,71),(CX-6,68),(CX-22,60)],AR[3]);l.p([(CX+21,64),(CX+4,71),(CX+4,68),(CX+20,60)],AR[3]);bocaG(l,CX-20,87,CX+17,a,6,8,25,(66,34,34),(230,90,90))
    l.p([(CX-50,119),(CX-40,107),(CX-22,113),(CX+20,113),(CX+40,107),(CX+50,119)],AR[1]);l.p([(CX+14,113),(CX+20,113),(CX+40,107),(CX+50,119),(CX+18,119)],AR[2]);l.p([(CX-50,119),(CX-40,107),(CX-32,110),(CX-40,114)],AR[0])
    x,y=CX-37,113;l.p([(x+cos(q*1.2566-1.57)*7*(1 if h==0 else .45),y+sin(q*1.2566-1.57)*7*(1 if h==0 else .45)) if 0 else (x+cos((q+h*.5)*1.2566-1.57)*(7 if h==0 else 3),y+sin((q+h*.5)*1.2566-1.57)*(7 if h==0 else 3)) for q in range(5) for h in(0,1)],(240,116,80));l.e(CX+34,114,5,3.6,(250,230,204));[l.ln([(CX+34,116),(CX+34+d,111)],(220,160,130)) for d in(-3,0,3)]
    l.p([(CX-9,31),(CX-11,20),(CX-5,25),(CX+2,16),(CX+9,25),(CX+15,20),(CX+13,31)],OR[1]);l.p([(CX-9,31),(CX-11,20),(CX-6,25),(CX-6,31)],OR[0]);l.r(CX+7,27,CX+13,31,OR[2]);l.e(CX+2,27,2,2,(226,50,70))
# ================= 22 EL GALEÓN MALDITO
VN=[(196,132,92),(140,84,60),(98,56,48),(64,36,40)];VL=[(96,92,124),(58,54,80),(38,34,56)]
bala=lambda l,x,y,i,k:(l.e(x,y,5.6,5.6,(50,52,70)),l.e(x-1.6,y-2,2,1.6,(170,178,204)))
def fa22(im,f,dx,j):[polvo(im,CX-44,GY-34,f-13-i*4,6,(236,232,226),1.8) for i in range(3)];chorro(im,f,bala,3,CX-46,GY-38,6.6,-1.5,.2,13,4,.2)
def fu22(im,f,dx,j):[polvo(im,CX-40,GY-34,f-18-i*3,7,(236,232,226),2.2) for i in range(3)];cae(im,f,bala,ZON,22,2.2,170,11,lambda im,x,y,j,i:(golpe(im,x,y-6,j,2.2,(255,150,60)),polvo(im,x,y,j,7,(110,100,110),2)))
def olas(l,t,c=((60,160,210),(130,214,240),(236,250,255)),w=54):
    q=[(CX-w,119)]+[(CX-w+i*4,112-3*sin(i*.7-t*.35)-2*(i%2)) for i in range(int(w/2)+1)]+[(CX+w,119)];l.p(q,c[0]);l.ln(q[1:-1],c[2],2);[l.r(CX-w+6+i*13+3*sin(t*.2+i),116,CX-w+12+i*13+3*sin(t*.2+i),116,c[1]) for i in range(int(w/7))]
@jefe('j22',None,(150,150,160),(CX-22,CX+20),('embiste',lambda im,f,dx,j:polvo(im,CX-60,GY,j,9,(200,236,250),2.6)),('escupe',fa22),('escupe',fu22),col=(150,226,255),hit=(16,28,34))
def j22(l,s):
    a=s.m;b=1.5*sin(s.t/36*2*pi);w=2*sin(s.t*.35)
    for x,h in((CX+22,22),(CX-8,8)):l.r(x,h+b,x+3,80,VN[1]);l.r(x,h+b,x,80,VN[0]);l.r(x+3,h+b,x+3,80,VN[3])
    l.p([(CX+4,30+b),(CX+40,30+b),(CX+44+w,48),(CX+40,62),(CX+30,58),(CX+20,63),(CX+6,60),(CX+9,46)],VL[1]);l.p([(CX+34,30+b),(CX+40,30+b),(CX+44+w,48),(CX+40,62),(CX+35,60)],VL[2]);l.r(CX+2,27+b,CX+43,30+b,VN[1])
    l.p([(CX-32,18+b),(CX+18,18+b),(CX+14+w,36),(CX+19,56),(CX+8,51),(CX-4,58),(CX-18,52),(CX-31,57),(CX-37-w,36)],VL[1]);l.p([(CX-32,18+b),(CX-26,18+b),(CX-31-w,36),(CX-26,54),(CX-31,57),(CX-37-w,36)],VL[0]);l.p([(CX+11,18+b),(CX+18,18+b),(CX+14+w,36),(CX+19,56),(CX+10,52),(CX+8,36)],VL[2]);l.r(CX-36,15+b,CX+21,18+b,VN[1]);l.r(CX-36,15+b,CX+21,15+b,VN[0])
    q=(236,228,210);l.e(CX-10,34,8,7,q);l.r(CX-14,38,CX-6,43,q);l.e(CX-13,34,2,2.2,VL[2]);l.e(CX-7,34,2,2.2,VL[2]);l.r(CX-11,37,CX-10,39,VL[2]);[l.r(x,41,x,43,VL[2]) for x in(CX-12,CX-10,CX-8)];l.ln([(CX-22,44),(CX+2,50)],q,2);l.ln([(CX+2,44),(CX-22,50)],q,2);l.p([(CX-6,8+b),(CX-18-w,5+b),(CX-6,1+b)],(224,60,70))
    l.p([(CX-50,66),(CX-34,72),(CX+24,72),(CX+28,58),(CX+50,56),(CX+44,98),(CX+34,116),(CX-26,116),(CX-40,98)],VN[1]);l.p([(CX+28,58),(CX+50,56),(CX+44,98),(CX+34,116),(CX+22,116),(CX+30,92)],VN[2]);l.ln([(CX-50,66),(CX-34,72),(CX+24,72),(CX+28,58),(CX+50,56)],OR[1],3);[l.ln([(CX-42,82+i*10),(CX+44-i*3,82+i*10)],VN[2]) for i in range(3)];l.p([(CX-50,66),(CX-34,72),(CX-34,78),(CX-46,74)],VN[0])
    l.ln([(CX-46,70),(CX-68,56)],VN[1],4);l.ln([(CX-46,69),(CX-67,55)],VN[0],1);l.ln([(CX-66,56),(CX-34,20)],(214,186,140));[(l.r(CX+x,62,CX+x+6,68,(255,214,110)),l.r(CX+x+3,62,CX+x+3,68,VN[3])) for x in(31,40)]
    ojosG(l,CX-33,CX-10,75,s.o,13,9);bocaG(l,CX-34,91,CX+8,a,7,6,19,NG,(220,70,90));[(l.e(CX+x,y,6,6,VN[3]),l.r(CX+x-9,y-3,CX+x+1,y+3,(74,78,104)),l.r(CX+x-9,y-3,CX+x+1,y-2,(140,148,176)),l.e(CX+x-9,y,2,3.6,NG)) for x,y in((22,84),(33,94))]
    olas(l,s.t)
# ================= 23 LA ISLA VIVA
RC=[(196,184,170),(142,128,122),(102,88,92),(68,56,66)];VD=[(170,226,110),(92,178,84),(56,134,74),(36,94,64)]
def moneda(l,x,y,i,k):w=(4,2.6,.8,2.6)[int(i+k)%4];l.e(x,y,w,4.2,OR[1]);l.e(x-w*.3,y-1,w*.4,2,OR[0])
def palma(l,x,y,h,dx,t):
    for i in range(h):u=i/h;l.r(x+dx*u*u-2,y-i,x+dx*u*u+2,y-i,MA[1] if (i//4)%2 else MA[2]);l.px(x+dx*u*u-2,y-i,MA[0])
    tx,ty=x+dx,y-h
    for a,c in((205,VD[1]),(165,VD[2]),(240,VD[1]),(330,VD[2]),(290,VD[1]),(15,VD[2])):
        ca,sa=cos(math.radians(a)),sin(math.radians(a));P=[];Q=[]
        for k in range(7):u=k/6;px=tx+ca*20*u;py=ty+sa*10*u*(1-u)+13*u*u-5*u+sin(t*.3+a)*1.2*u;w=3.4*(1-abs(u-.35));P.append((px,py-w));Q.append((px,py+w*.6))
        l.p(P+Q[::-1],c);l.ln(P[1:5],VD[0])
    [l.e(tx+d,ty+3,2.4,2.4,MA[3]) for d in(-3,2)]
def fu23(im,f,dx,j):cae(im,f,moneda,[(x,y) for x,y in ZON for _ in(0,)]+[(x+9,y-5) for x,y in ZON[:6]],22,1.3,170,11,lambda im,x,y,j,i:(golpe(im,x,y-4,j,1.5,OR[1]),chis(im,j+14,x,y-4,[OR[0],OR[1]],4,14,.7)))
@jefe('j23','G',(120,104,104),(CX-26,CX+24),('muerde',None),('escupe',lambda im,f,dx,j:chorro(im,f,moneda,10,CX-30,GY-34,5.4,-2.4,.22,11,1.2,2.2)),('ruge',fu23),col=OR[1],hit=(16,22,33))
def j23(l,s):
    a=s.m;w=1.4*sin(s.t*.35);l.r(CX+22,16,CX+25,66,VN[1]);l.r(CX+22,16,CX+22,66,VN[0]);l.r(CX+8,24,CX+42,26,VN[1]);l.p([(CX+10,27),(CX+40,27),(CX+43+w,42),(CX+37,50),(CX+31,45),(CX+26,54),(CX+18,47),(CX+11,51)],VL[1]);l.p([(CX+34,27),(CX+40,27),(CX+43+w,42),(CX+37,50),(CX+34,47)],VL[2]);l.e(CX+25,36,5,4.4,(236,228,210));l.r(CX+23,39,CX+27,41,(236,228,210));l.px(CX+23,36,NG);l.px(CX+27,36,NG);l.r(CX+22,35,CX+23,36,NG);l.r(CX+27,35,CX+28,36,NG)
    torre(l,CX-6,34,70,12,AR,3);l.r(CX-8,42,CX-4,50,(110,76,54));torre(l,CX+12,48,70,8,[AR[1],AR[2],AR[3],AR[3]],2);l.r(CX-6,14,CX-5,26,MA[2]);l.p([(CX-4,14),(CX+8,17+w),(CX-4,21)],(224,60,70));palma(l,CX-30,68,26,-8,s.t)
    l.p([(CX-48,72),(CX-34,62),(CX+36,62),(CX+50,74),(CX+46,82),(CX-46,82)],AR[1]);l.p([(CX-48,72),(CX-34,62),(CX+6,62),(CX-30,70)],AR[0]);l.p([(CX+24,62),(CX+36,62),(CX+50,74),(CX+46,82),(CX+26,82)],AR[2])
    l.p([(CX-50,78),(CX+50,78),(CX+46,102),(CX+36,119),(CX-36,119),(CX-48,102)],RC[1]);l.p([(CX+24,80),(CX+50,78),(CX+46,102),(CX+36,119),(CX+20,119),(CX+30,100)],RC[2]);[l.p([(CX-50+i*14.4,79),(CX-37+i*14.4,79),(CX-44+i*14.4,86+(i*5)%5)],AR[1 if i<5 else 2]) for i in range(7)];l.ln([(CX-46,94),(CX-40,88),(CX-36,94)],RC[0],2);l.ln([(CX+34,96),(CX+40,104)],RC[3],2)
    l.r(CX-30,97,CX+17,100+17*a,NG);[l.e(CX-26+i*8,100+15*a,5,4,OR[1 if i%2 else 0]) for i in range(6)] if a>.25 else None;ojosG(l,CX-31,CX-3,83,s.o,14,9);l.p([(CX-36,78),(CX-16,85),(CX-16,81),(CX-34,74)],RC[3]);l.p([(CX+15,78),(CX-4,85),(CX-4,81),(CX+13,74)],RC[3]);n=7
    for i in range(n):x=CX-30+i*6.8;l.p([(x,97),(x+6,97),(x+3,102+3*a)],BL);(l.p([(x+3,100+17*a),(x+9,100+17*a),(x+6,95+15*a)],BL) if a>.25 and i<n-1 else 0)
    l.p([(CX+28,108),(CX+33,100),(CX+38,108),(CX+33,114)],(90,220,230));l.px(CX+32,104,BL);[l.e(CX+x,y,3,2,VD[1]) for x,y in((-40,112),(-36,115),(40,90),(-46,84))]
# ================= 24 EL TRACTOR TORO
def rued(l,x,y,r,t,c=(50,52,68)):
    l.e(x,y,r,r,c)
    for i in range(int(r*.9)):a=t+i*2*pi/int(r*.9);l.r(x+cos(a)*r*.96-1,y+sin(a)*r*.96-1,x+cos(a)*r*.96+1,y+sin(a)*r*.96+1,(86,90,112))
    l.e(x,y,r*.66,r*.66,OR[2]);l.e(x-r*.05,y-r*.05,r*.6,r*.6,OR[1]);[l.e(x+cos(t+i*1.2566)*r*.38,y+sin(t+i*1.2566)*r*.38,r*.1,r*.1,OR[3]) for i in range(5)];l.e(x,y,r*.17,r*.17,OR[0])
def paca(l,x,y,i,k):l.r(x-7,y-5,x+7,y+5,(236,194,92));l.r(x-7,y-5,x+7,y-4,(255,236,160));l.r(x-3,y-5,x-2,y+5,(196,60,60));l.r(x+3,y-5,x+4,y+5,(196,60,60));l.r(x-7,y+4,x+7,y+5,(190,140,58))
def fu24(im,f,dx,j):
    def surco(l,x,y,u,i,k):h=30*u;l.p([(x-13,y+3),(x-9,y-h*.6),(x-3,y-h),(x+4,y-h*.7),(x+12,y+3)],(150,98,62));l.p([(x-3,y-h),(x+4,y-h*.7),(x+12,y+3),(x+3,y+3)],(110,68,50));[l.ln([(x+d,y-h*.7),(x+d*1.6,y-h-8*u)],(250,206,80) if d else (110,178,76),2) for d in(-5,0,5)]
    columnas(im,f,surco,27,7,CX-56,-20,1.5,14)
@jefe('j24',None,(150,150,160),(CX-22,CX+20),('embiste',lambda im,f,dx,j:polvo(im,CX+40,GY,f-9,8,(190,150,110),2.4)),('escupe',lambda im,f,dx,j:chorro(im,f,paca,4,CX-40,GY-50,5.6,-2.8,.26,12,3,.6)),('embiste',fu24),col=(255,190,90),hit=(16,25,33))
def j24(l,s):
    R=[(255,140,110),(220,52,48),(156,30,44),(104,18,38)];a=s.m;q=(1 if int(s.t)%4<2 else 0);v=s.t*(.5 if s.atk else .0)+(0 if s.atk else .0);b=-q
    l.r(CX+4,16+b,CX+8,50,(60,62,80));l.r(CX+4,16+b,CX+5,50,(130,134,160));l.r(CX+2,14+b,CX+10,17+b,(90,94,116))
    for i in range(3):u=((s.t*.055+i*.33)%1);r=2.5+6*u;l.e(CX+7+9*u+2*sin(i*2+s.t*.2),11-13*u+b*0,r,r*.85,((120,114,126),(160,154,166),(196,190,200))[i]) if u<.9 else 0
    l.r(CX+14,28+b,CX+46,32+b,R[1]);l.r(CX+12,26+b,CX+48,29+b,R[1]);l.r(CX+12,26+b,CX+40,26+b,R[0]);[l.r(CX+x,32+b,CX+x+2,64,R[2]) for x in(15,43)];l.r(CX+18,33+b,CX+42,56,(120,190,220));l.p([(CX+20,33),(CX+28,33),(CX+20,50)],(206,240,250));l.r(CX+26,46+b,CX+38,66,(70,52,66))
    l.p([(CX-42,54+b),(CX-34,48+b),(CX+14,46+b),(CX+18,52+b),(CX+18,94),(CX-42,94)],R[1]);l.p([(CX-42,54+b),(CX-34,48+b),(CX+14,46+b),(CX+18,52+b)],R[0]);l.r(CX+8,54+b,CX+18,94,R[2]);[l.r(CX-2+i*4,64,CX+i*4,80,R[3]) for i in range(3)];l.r(CX-44,54+b,CX-10,98,R[2]);l.r(CX-44,54+b,CX-11,55+b,R[0]);l.p([(CX+12,66),(CX+50,60),(CX+52,84),(CX+12,92)],R[2])
    for d,x in((-1,CX-40),(1,CX-13)):l.ln([(x,54+b),(x+d*9,48+b),(x+d*13,38+b),(x+d*9,29+b)],(246,232,204),5);l.ln([(x+d*9,48+b),(x+d*13,38+b),(x+d*9,28+b)],(206,180,146),2);l.e(x+d*8.6,29+b,1.6,2,NG)
    ojosG(l,CX-40,CX-22,60+b,s.o,12,9);bocaG(l,CX-42,76+b,CX-13,a,5,8,24,NG,(230,80,90));l.e(CX-27.5,73+b,4,2.6,(60,26,36));u=2*sin(s.t*.3);l.e(CX-27.5,78+b+u*.3,4,4,OR[1],1.6)
    if s.atk and s.j<2:[l.e(CX-48-i*4+(int(s.t)%3),74-i,3.4-i*.8,2.8-i*.6,(236,232,232)) for i in range(3)]
    rued(l,CX+34,92,26,v,);rued(l,CX-26,107,12,v*2.1);l.r(CX+20,60,CX+50,66,R[1]);l.r(CX+20,60,CX+50,60,R[0]);l.r(CX+44,61,CX+50,66,R[2])
# ================= 25 LA GRAN FOGATA
def tronco(l,x0,y0,x1,y1,w=11):
    l.ln([(x0,y0),(x1,y1)],MA[1],w);d=math.hypot(x1-x0,y1-y0);nx,ny=-(y1-y0)/d,(x1-x0)/d;nx,ny=(nx,ny) if ny<0 else (-nx,-ny);l.ln([(x0+nx*3.4,y0+ny*3.4),(x1+nx*3.4,y1+ny*3.4)],MA[0],2);l.ln([(x0-nx*3.6,y0-ny*3.6),(x1-nx*3.6,y1-ny*3.6)],MA[3],2);[l.ln([(x0+(x1-x0)*u,y0+(y1-y0)*u),(x0+(x1-x0)*(u+.12),y0+(y1-y0)*(u+.12))],MA[2],1) for u in(.2,.45,.7)];l.e(x0,y0,w*.44,w*.5,(222,176,120));l.e(x0,y0,w*.22,w*.26,MA[2])
def bfue(l,x,y,i,k):r=min(8,4+k*.4);l.e(x,y,r,r*.85,(236,76,30));l.e(x-1,y,r*.66,r*.55,(255,170,50));l.e(x-2,y,r*.33,r*.3,(255,248,200))
def fcol(im,f,dx,j,cs=((226,66,34),(255,150,48),(255,232,140))):columnas(im,f,lambda l,x,y,u,i,k:llama(l,x,y+4,26,(52+4*(i%3))*u,k*.9+i,cs),27,7,CX-54,-20,1.5,14)
@jefe('j25','G',(120,76,52),(CX-22,CX+20),('aplasta',lambda im,f,dx,j:chis(im,f,CX-60,GY-10,[(255,170,60),(255,240,170),(240,90,40)],10,16,1.6)),('escupe',lambda im,f,dx,j:chorro(im,f,bfue,6,CX-22,GY-56,5.6,-.9,.1,12,2,.9)),('ruge',fcol),col=(255,170,60),hit=(16,23,33))
def j25(l,s):
    t=s.t*2*pi/9;a=s.m;k=getattr(s,'fuego',1)
    if getattr(s,'troncos',5)>=5:
        [l.e(CX+cos(q)*44,113+sin(q)*5,8,6,RC[1 if cos(q)<.4 else 2]) or l.e(CX+cos(q)*44-2,111+sin(q)*5,4,2.4,RC[0]) for q in [3.6+i*.42 for i in range(7)]]
    for i,(x0,x1) in enumerate(((-34,16),(34,-14),(-18,8),(20,-4))):
        if getattr(s,'troncos',5)>i:tronco(l,CX+x0,112,CX+x1,72,10)
    if k>0:
        F=((214,58,32),(250,134,40),(255,206,84),(255,246,190))
        def fl(c,e,oy):
            P=[(CX-32*e,106-oy)];
            for x,h in((-36,44),(-29,60),(-24,50),(-17,82),(-11,66),(-2,104),(6,72),(13,88),(20,56),(27,66),(34,42),(32,30)):P.append((CX+x*e+2.4*sin(t+x*.4),106-oy-h*e*k+(3*sin(t*1+x) if h>60 else 1.5*sin(t+x))))
            l.p(P+[(CX+31*e,106-oy)],c)
        fl(F[0],1,0);fl(F[1],.82,2);fl(F[2],.6,5) if k>.5 else None
        [l.r(CX+x+3*sin(t+x),100-((s.t*2.2+x*5)%90),CX+x+3*sin(t+x)+1,101-((s.t*2.2+x*5)%90),F[2]) for x in(-40,38,-28,26,44)] if k>.9 else None
        if k>.8:
            for x in(-19,4):l.p([(CX+x-2,58),(CX+x+15,64) if x<0 else (CX+x+15,58),(CX+x+13,72),(CX+x,72)] if x>=0 else [(CX+x-1,58),(CX+x+15,64),(CX+x+14,72),(CX+x+1,72)],(96,20,26))
            ojosG(l,CX-17,CX+6,62,s.o,12,8,0);bocaG(l,CX-19,78,CX+16,a,6,6,22,(96,20,26),(255,206,84))
    if getattr(s,'troncos',5)>=5:tronco(l,CX-42,113,CX+38,107,12);[l.e(CX+x,115,8,6,RC[1 if x<20 else 2]) or l.e(CX+x-2,113,4,2.4,RC[0]) for x in(-48,-33,-17,0,17,33,47)]
# ================= 26 EL ESPANTACUERVOS
def cuervo(l,x,y,i,k,t=None,c=(40,36,56)):
    w=sin((k if t is None else t)*1.3+i)*6;l.e(x,y,5.4,3.4,c);l.e(x-5,y-2,3,2.8,c);l.p([(x-7,y-2),(x-12,y),(x-7,y+1)],OR[1]);l.p([(x-3,y-1),(x+4,y-1),(x+5,y-3-w)],(74,68,100));l.p([(x+4,y),(x+10,y-2),(x+10,y+2)],c);l.px(x-6,y-3,RO[2])
@jefe('j26','R',(110,120,146),(CX-26,CX+24),('embiste',lambda im,f,dx,j:polvo(im,CX+36,GY,f-9,7,(190,150,110),2)),('ruge',lambda im,f,dx,j:chorro(im,f,cuervo,7,CX-10,GY-70,6,-.5,.12,11,1.9,1.6)),('ruge',lambda im,f,dx,j:(fcol(im,f,dx,j),cae(im,f,cuervo,ZON[:5],24,3,120,9))),col=(255,170,60),hit=(16,24,33))
def j26(l,s):
    P=[(255,232,150),(236,190,90),(190,136,58),(136,90,42)];Z=[(120,150,196),(70,96,146),(46,64,108),(30,40,76)];a=s.m;w=2*sin(s.t*.3);t=s.t*2*pi/9;b=1.6*sin(s.t/36*2*pi)
    br=-10*max(0,1-abs(s.j+4)/6) if s.atk else 0;l.r(CX-2,60,CX+3,104,MA[2]);l.r(CX-52,58+b,CX+50,62+b,MA[1]);l.r(CX-52,58+b,CX+50,58+b,MA[0])
    for d in(-1,1):
        X=CX+d*47;Y=60+b+(br if d<0 else 0);l.p([(CX+d*12,52+b),(CX+d*44,54+b),(X+d*2,66+b),(CX+d*32,70+b),(CX+d*14,70+b)],Z[1 if d<0 else 2]);[l.ln([(X-d*2,60+b),(X+d*7,52+q*5+b+w*.3)],P[1 if q%2 else 0],2) for q in range(5)]
    l.ln([(CX-52,100),(CX-52,26+br)],MA[1],3);[l.ln([(CX-52+q,34+br),(CX-52+q,18+br)],AC[1],2) for q in(-7,0,7)];l.ln([(CX-59,34+br),(CX-45,34+br)],AC[2],3)
    l.p([(CX-18,52+b),(CX+18,52+b),(CX+22,88),(CX+14,84),(CX+7,92),(CX-2,84),(CX-11,92),(CX-21,86)],Z[1]);l.p([(CX+8,52+b),(CX+18,52+b),(CX+22,88),(CX+14,84),(CX+9,89)],Z[2]);l.p([(CX-14,66),(CX-6,65),(CX-6,74),(CX-14,75)],(206,70,60));[l.ln([(CX-14+i*2,64+i%2*12),(CX-13+i*2,67+i%2*8)],P[0]) for i in range(5)];l.p([(CX-10,52+b),(CX+9,52+b),(CX,62+b)],P[1])
    l.e(CX-1,38+b,18,16,P[1]);l.e(CX-6,33+b,9,7,P[0]);l.p([(CX+8,51+b),(CX+16,43+b),(CX+17,33+b),(CX+11,42+b)],P[2]);ojosG(l,CX-14,CX+4,30+b,s.o,11,8);l.r(CX-14,43+b,CX+11,45+b+8*a,(70,24,30));[l.r(CX-13+i*5,41+b,CX-12+i*5,47+b+(7*a if a>.2 else 0),(70,24,30)) for i in range(5)] if a<.3 else [l.p([(CX-13+i*5,43+b),(CX-8+i*5,43+b),(CX-10.5+i*5,47+b)],P[0]) for i in range(5)]
    for x,h in((-14,22),(-3,30),(10,24)):llama(l,CX+x,20+b,15,h,t+x)
    l.p([(CX-27,24+b),(CX+25,24+b),(CX+16,19+b),(CX+11,8+b),(CX-1,12+b),(CX-10,7+b),(CX-15,19+b)],(110,60,56));l.p([(CX-27,24+b),(CX-15,19+b),(CX-10,7+b),(CX-6,9+b),(CX-9,22+b)],(160,96,76));l.r(CX-14,17+b,CX+15,20+b,(224,70,60));l.ln([(CX-24,24+b),(CX+22,24+b)],(255,170,60))
    cuervo(l,CX+38,49+b,2,0,.3)
    R=[(255,140,110),(220,52,48),(156,30,44)];l.p([(CX-38,92),(CX+34,92),(CX+38,112),(CX-42,112)],R[1]);l.r(CX-38,92,CX+34,93,R[0]);l.p([(CX+20,94),(CX+34,92),(CX+38,112),(CX+20,112)],R[2]);[l.r(CX-36+i*8,98,CX-32+i*8,106,(60,26,40)) for i in range(4)];llama(l,CX-22,110,20,12,t);l.e(CX+26,102,4,4,(255,236,150));l.r(CX-44,110,CX+40,114,(70,74,96))
# ================= 27 EL CARRUSEL
def caba(l,x,y,c,e=1,at=0):
    l.e(x,y,7*e,4*e,c[1]);l.p([(x-4*e,y),(x-9*e,y-8*e),(x-5*e,y-10*e),(x+1*e,y-3*e)],c[1]);l.p([(x-8*e,y-11*e),(x-14*e,y-7*e),(x-12*e,y-5*e),(x-5*e,y-7*e)],c[1]);l.ln([(x-5*e,y-10*e),(x+1*e,y-3*e)],c[2],2);[l.ln([(x+q*e,y+2*e),(x+(q+z_)*e,y+8*e)],c[1],2) for q,z_ in((-5,-3),(-2,2),(3,-2),(6,3))];l.ln([(x+7*e,y-1*e),(x+11*e,y+4*e)],c[2],2);l.r(x-2*e,y-4*e,x+3*e,y-2*e,c[0]);l.px(x-10*e,y-9*e,RO[1])
CB=[((60,150,220),(250,246,250),(236,84,150)),((250,190,70),(120,90,150),(250,220,120)),((90,200,150),(240,170,120),(150,60,60))]
globo=lambda l,x,y,i,k:(l.e(x,y,6,7,((250,90,110),(90,170,250),(255,206,80),(130,220,140))[i%4]),l.r(x-3,y-4,x-2,y-2,BL),l.ln([(x,y+7),(x+1,y+13)],BL))
def fu27(im,f,dx,j):
    for i in range(6):
        k=f-26-i*1.6
        if 0<=k<16:l=L();x=CX-40-k*8.4;y=GY-10-(i%3)*15+sin(k*.8)*4;caba(l,x,y,CB[i%3],1.25);im.alpha_composite(orilla(l.i));golpe(im,ZON[i][0],ZON[i][1]-10,k-11,1.8,(255,150,210))
@jefe('j27',None,(150,150,160),(CX-22,CX+20),('embiste',None),('escupe',lambda im,f,dx,j:(chorro(im,f,globo,7,CX-24,GY-60,5,-1.4,.08,11,1.8,1.6))),('ruge',fu27),vuela=0,col=(255,170,220),hit=(16,24,36))
def j27(l,s):
    R,B,N=(232,64,96),(255,246,232),(250,196,70);a=s.m;g=s.t*(.32 if s.atk else 2*pi/36);enc=getattr(s,'luces',99)
    l.e(CX,104,44,11,(120,50,110));l.r(CX-44,104,CX+44,111,(176,70,130));l.e(CX,111,44,8,(176,70,130));l.r(CX+24,104,CX+43,113,(120,44,100));l.e(CX,103,42,9.6,(232,176,150));l.e(CX-6,102,30,6,(250,206,176))
    [l.p([(CX-42+i*12,108),(CX-37+i*12,104.6),(CX-32+i*12,108),(CX-37+i*12,112)],N) for i in range(8)];l.r(CX-7,44,CX+7,104,(250,206,120));l.r(CX-7,44,CX-4,104,(255,240,190));l.r(CX+4,44,CX+7,104,(206,146,70))
    H_=sorted([(sin(g+i*2*pi/5),i) for i in range(5)])
    for d,i in H_:
        x=CX+cos(g+i*2*pi/5)*33;y=84+d*7+4*sin(g*2+i*2);
        if d<-.2:l.r(x,44,x+1,100+d*6,OR[2]);caba(l,x,y,[CB[i%3][0],tuple(int(v*.72) for v in CB[i%3][1]),CB[i%3][2]],.85)
        else:l.r(x-1,44,x+1,104+d*6,OR[1]);l.r(x-1,44,x-1,104+d*6,OR[0]);caba(l,x,y,CB[i%3],1.1)
    n=8
    for i in range(n):
        x0,x1=CX-48+i*12,CX-36+i*12;c=R if i%2 else B;c=c if i<6 else tuple(int(v*.74) for v in c);l.p([(x0,34),(x1,34),(CX+(x1-CX)*.12,10),(CX+(x0-CX)*.12,10)],c);l.e((x0+x1)/2,46+2,6,4,c)
    l.r(CX-49,32,CX+48,48,N);l.r(CX-49,32,CX+48,33,OR[0]);l.r(CX+34,34,CX+48,48,OR[2]);l.r(CX-49,46,CX+48,48,OR[2])
    ojosG(l,CX-26,CX+1,35,s.o,14,9);[(l.e(CX+x,40,2.4,2.4,((255,255,230) if (i+int(s.t/5))%2 else (255,140,90)) if i<enc else (110,70,60))) for i,x in enumerate((-45,-37,24,32,40))];bocaG(l,CX-24,50,CX+13,a,6,4,19,(80,20,50),(255,120,150))
    l.r(CX-1,-0+0,CX+1,10,MA[1]);l.e(CX,9,5,4,N);w=1.5*sin(s.t*.35);l.p([(CX+2,0),(CX+15,3+w),(CX+2,8)],(90,190,220))
# ================= 28 EL CONDE ATAÚD
def murc(l,x,y,i,k,t=None):w=4*sin((k if t is None else t)*1.2+i);c=(60,34,80);l.e(x,y,3,3.4,c);l.p([(x-2,y-1),(x-10,y-5-w),(x-13,y+1-w),(x-8,y),(x-5,y+3)],c);l.p([(x+2,y-1),(x+10,y-5-w),(x+13,y+1-w),(x+8,y),(x+5,y+3)],c);l.r(x-2,y-1,x-1,y-1,RO[2]);l.r(x+1,y-1,x+2,y-1,RO[2]);l.p([(x-3,y-3),(x-2,y-6),(x-1,y-3)],c);l.p([(x+1,y-3),(x+2,y-6),(x+3,y-3)],c)
def mano(l,x,y,u,i,k):h=44*u;c=[(170,226,130),(110,180,96),(70,130,80)];l.p([(x-6,y+4),(x-5,y-h*.62),(x+5,y-h*.62),(x+7,y+4)],c[1]);l.p([(x+1,y+4),(x+2,y-h*.62),(x+5,y-h*.62),(x+7,y+4)],c[2]);[l.ln([(x+d*.7,y-h*.6),(x+d*1.3+sin(k*.8)*1.4,y-h*(1 if abs(d)<5 else .82))],c[0 if d<0 else 1],3) for d in(-7,-2,3,7)];l.ln([(x-5,y+2),(x-9,y+4)],(96,70,60),3)
def fu28(im,f,dx,j):columnas(im,f,mano,26,7,CX-60,-19,1.5,16);cae(im,f,murc,ZON[:4],22,3,110,8,lambda im,x,y,j,i:golpe(im,x,y-10,j,1.4,(200,120,255)))
@jefe('j28','G',(90,60,70),(CX-14,CX+12),('muerde',None),('ruge',lambda im,f,dx,j:chorro(im,f,murc,8,CX-10,GY-60,5.6,-1,.13,11,1.7,1.8)),('ruge',fu28),col=(200,120,255),hit=(16,24,33))
def j28(l,s):
    M=[(170,110,96),(112,66,70),(76,42,56),(48,26,42)];V=[(236,80,110),(176,34,72),(120,20,58)];ab=getattr(s,'tapa',1);al=getattr(s,'alas',1);a=s.m;w=2.4*sin(s.t*.3)
    for d in((-1,1) if al>.05 else ()):
        X=lambda v:CX+d*(20+(v-20)*al);l.p([(X(20),46),(X(38),22-w),(X(56),18-w),(X(50),32),(X(54),44),(X(42),46),(X(40),58),(X(30),56),(X(22),70)],(74,44,98) if d<0 else (52,30,76));[l.ln([(X(22),50),(X(q),y)],(118,78,146) if d<0 else (80,50,108),2) for q,y in((54,20-w),(42,46),(31,55))]
    q=lambda e,dx=0:[(CX-14*e+dx,14+4*(1-e)),(CX+13*e+dx,14+4*(1-e)),(CX+29*e+dx,42),(CX+17*e+dx,119-5*(1-e)*2),(CX-18*e+dx,119-5*(1-e)*2),(CX-30*e+dx,42)]
    l.p([(x+6,y-2 if y<119 else y) for x,y in q(1)],M[3]);l.p(q(1),M[1]);l.p([(CX-14,14),(CX-8,14),(CX-23,42),(CX-12,119),(CX-18,119),(CX-30,42)],M[0]);l.p(q(.8),V[2]);l.p([(CX-11,18),(CX-4,18),(CX-18,44),(CX-10,112),(CX-14,112),(CX-24,42)],V[1]);l.p(q(.62),(26,14,32))
    l.e(CX-1,46,13,14,(26,14,32));ojosG(l,CX-14,CX+3,40,s.o,11,8,0) if ab>.3 else None
    if ab>.3:bocaG(l,CX-14,57,CX+12,a,5,5,22,(70,10,30),(220,60,90));l.p([(CX-10,57),(CX-6,57),(CX-8,66)],BL);l.p([(CX+5,57),(CX+9,57),(CX+7,66)],BL);l.p([(CX-14,88),(CX-1,96),(CX+12,88),(CX+7,104),(CX-1,98),(CX-9,104)],V[1]);l.e(CX-1,96,3,3,OR[1])
    # tapa: ab=1 abierta hacia la derecha, 0 cerrada
    if ab<.98:
        e=1-ab;sx=.12+.88*e;P=[(CX+29-(29-(x-CX))*sx,y) for x,y in q(1)];l.p(P,M[1]);l.p([(CX+29-(29-(x-CX))*sx,y) for x,y in q(.82)],M[2]);cx=CX+29-30*sx;l.r(cx-2*sx,34,cx+2*sx,84,OR[1]);l.r(cx-11*sx,46,cx+11*sx,51,OR[1]);l.ln([P[0],P[5],P[4]],M[0],2)
    else:
        l.p([(CX+28,20),(CX+40,14),(CX+47,42),(CX+39,117),(CX+20,119),(CX+30,44)],M[2]);l.p([(CX+31,24),(CX+38,20),(CX+44,42),(CX+36,112),(CX+25,113),(CX+33,44)],M[1]);l.r(CX+37,38,CX+39,84,OR[1]);l.p([(CX+33,48),(CX+43,46),(CX+43,50),(CX+33,52)],OR[1])
    for d in((-1,1) if al>.5 else ()):
        x=CX+d*30;y=74+2*sin(s.t*.3+d)-(8*max(0,1-abs(s.j+3)/6) if s.atk else 0);l.ln([(CX+d*21,62),(x,y)],(60,40,80),6);l.e(x,y,5,5,(206,196,220));[l.ln([(x-1+k*3,y+2),(x-3+k*3,y+9)],BL,2) for k in(-1,0,1)]
# ================= 29 LA CAJA SORPRESA
CF=[(250,90,150),(255,206,80),(90,200,230),(140,220,120)]
bomba=lambda l,x,y,i,k:(l.e(x,y,5.4,5.4,CF[i%4]),l.e(x-2,y-2,1.8,1.6,BL),l.r(x,y-8,x+1,y-5,NG),l.e(x+1,y-9,2,2,(255,230,120)))
def fu29(im,f,dx,j):
    cae(im,f,bomba,ZON,22,2,170,11,lambda im,x,y,j,i:(golpe(im,x,y-6,j,2.1,CF[i%4]),chis(im,j+14,x,y-8,CF,6,14,.9)))
@jefe('j29','G',(90,60,110),(CX-22,CX+20),('latigo',lambda im,f,dx,j:golpe(im,CX-108,GY-50,j,2.6,(255,150,210))),('escupe',lambda im,f,dx,j:chorro(im,f,bomba,6,CX-20,GY-80,5.4,-2.2,.22,12,2,1.6)),('ruge',fu29),col=(255,150,210),hit=(16,25,34))
def j29(l,s):
    C=[(170,110,220),(110,62,166),(74,40,122),(48,24,86)];a=s.m;alt=getattr(s,'alto',1);t=s.t*2*pi/36;k=s.k if s.atk and s.modo=='a1' else 0;hx=CX-2+3*sin(t)*alt-max(0,k)*62-min(0,k)*8;hy=42+2.5*sin(t*2)+max(0,k)*24+(1-alt)*46;ml=getattr(s,'manivela',s.t*(.4 if s.atk else 2*pi/36))
    # resorte
    if alt>.05:
        x0,y0=CX+1,74;n=9
        for i in range(n):
            u=i/n;v=(i+1)/n;bx=lambda u:(x0+(hx+2-x0)*u,y0+(hy+18-y0)*u);p,q=bx(u),bx(v);w=10;l.ln([(p[0]-w,p[1]),(q[0]+w,q[1]-1)],AC[2],4);l.ln([(q[0]+w,q[1]-1),(q[0]-w,q[1])],AC[1],3)
    ta=getattr(s,'tapa',1);l.p([(CX-28,72),(CX+24,72),(CX+36,66),(CX-14,66)],(40,20,60))
    if ta>.5:l.p([(CX-14,66),(CX+36,66),(CX+44,42),(CX-6,42)],C[2]);l.p([(CX-9,63),(CX+34,63),(CX+40,45),(CX-3,45)],(236,70,110))
    if alt>.05:
        # cabeza de calabaza con gorro de bufon
        O=[(255,190,96),(240,124,36),(196,84,26)];w=2*sin(t*2)
        l.p([(hx-14,hy-12),(hx-32,hy-14-w),(hx-37,hy-3-w),(hx-26,hy-4),(hx-13,hy-3)],(236,64,110));l.p([(hx-6,hy-14),(hx-10,hy-32),(hx+2+w,hy-40),(hx+4,hy-28),(hx+8,hy-14)],(90,190,230));l.p([(hx+4,hy-14),(hx+22,hy-22),(hx+33,hy-12+w),(hx+24,hy-8),(hx+14,hy-2)],C[1]);[l.e(x,y,3.6,3.6,OR[1]) for x,y in((hx-37,hy-1-w),(hx+3+w,hy-41),(hx+34,hy-10+w))]
        [l.e(hx+d,hy+4,r,15,O[c]) for d,r,c in((12,9,2),(-13,9,1),(6,11,1),(-6,11,1),(-9,5,0))];l.r(hx-18,hy-10,hx+17,hy-7,OR[1]);l.r(hx-18,hy-10,hx+4,hy-10,OR[0]);ojosG(l,hx-15,hx+3,hy-3,s.o,11,8);l.e(hx-1,hy+7,3,2.6,(226,40,60));bocaG(l,hx-15,hy+11,hx+12,a,5,5,17,(70,20,30),(255,120,150));[l.p([(hx-14+i*7,hy+18+(12*a if a>.3 else 0)),(hx-7+i*7,hy+18+(12*a if a>.3 else 0)),(hx-10.5+i*7,hy+25+(12*a if a>.3 else 0))],(236,64,110) if i%2 else (90,190,230)) for i in range(4)]
    if ta<=.5:l.p([(CX-30,72),(CX+24,72),(CX+36,66),(CX-18,66)],C[0])
    l.p([(CX+24,72),(CX+36,66),(CX+36,112),(CX+24,119)],C[3]);l.r(CX-30,72,CX+24,119,C[1]);l.r(CX-30,72,CX+24,74,OR[1]);l.r(CX-30,116,CX+24,119,OR[2]);l.r(CX-30,75,CX-28,115,C[0])
    st=lambda x,y,r,c:l.p([(x+cos(i*pi/5-1.57)*(r if i%2==0 else r*.45),y+sin(i*pi/5-1.57)*(r if i%2==0 else r*.45)) for i in range(10)],c)
    st(CX-3,95,17,(255,206,80));st(CX-3,95,10,(240,90,130));[st(x,y,5,c) for x,y,c in((CX-23,82,CF[2]),(CX+17,82,CF[3]),(CX-23,109,CF[3]),(CX+17,109,CF[2]))];l.ln([(CX+36,92),(CX+43,92)],AC[2],3);l.ln([(CX+43,92),(CX+43+cos(ml)*9,92+sin(ml)*9)],AC[1],3);l.e(CX+43+cos(ml)*9,92+sin(ml)*9,3.4,3.4,RO[1])
# ================= 30 REX FÓSIL
HU=[(255,252,236),(238,226,196),(198,178,144),(146,124,104)]
def hueso(l,x,y,i,k):a=k*.6+i;c,d=cos(a)*7,sin(a)*7;l.ln([(x-c,y-d),(x+c,y+d)],HU[1],4);[l.e(x+q*c+d*.24*z_,y+q*d-c*.24*z_,2.8,2.8,HU[1]) for q in(-1,1) for z_ in(-1,1)];l.ln([(x-c,y-d-1),(x+c,y+d-1)],HU[0],1)
def meteor(l,x,y,i,k):l.p([(x-4,y-4),(x+22,y-46),(x+27,y-36),(x+5,y+4)],(236,86,36));l.p([(x-2,y-4),(x+16,y-34),(x+19,y-28),(x+4,y+2)],(255,190,70));l.e(x,y,8,8,(110,80,84));l.e(x-2,y-2,4,3.4,(190,130,110));l.e(x+3,y+3,2,2,(70,48,56))
@jefe('j30','G',(204,184,150),(CX-8,CX+20),('muerde',None),('ruge',lambda im,f,dx,j:chorro(im,f,hueso,7,CX-30,GY-70,5.6,-1.6,.18,11,1.8,1.6)),('aplasta',lambda im,f,dx,j:cae(im,f,meteor,ZON,24,2,190,12,lambda im,x,y,j,i:(golpe(im,x,y-8,j,2.8,(255,150,60)),polvo(im,x,y,j,8,(120,96,96),2.2)))),col=(255,170,90),hit=(16,24,34))
def j30(l,s):
    a=s.m;b=1.6*sin(s.t/36*2*pi);w=2.2*sin(s.t*.3);T=[(CX+12,82),(CX+26,80),(CX+38,72+w*.4),(CX+50,62+w),(CX+60,50+w*1.6)]
    for (x0,y0),(x1,y1),r in zip(T,T[1:],(6,5,4,3)):l.ln([(x0,y0),(x1,y1)],HU[2],r+1);[l.e(x0+(x1-x0)*u,y0+(y1-y0)*u-r*.6,2,r*.8,HU[1]) for u in(.2,.7)]
    for x0,q in((20,((14,84),(26,96),(16,108),(22,119))),(-6,((0,86),(8,98),(-6,108),(-4,119)))):l.ln([(CX+x,y) for x,y in q],HU[2 if x0==20 else 1],7);[l.e(CX+x,y,4,4,HU[2 if x0==20 else 0]) for x,y in q[1:3]]
    l.e(CX+4,80+b*.5,17,11,HU[2]);l.e(CX+2,78+b*.5,14,8,HU[1]);P=[(CX+4,76),(CX-4,64),(CX-6,52),(CX-2,44)];l.ln([(x,y+b) for x,y in P],HU[1],9);[l.r(CX-14+q[0],q[1]+b,CX-2+q[0],q[1]+2+b,HU[2]) for q in((8,72),(3,65),(1,58),(2,51))]
    for i in range(5):y=60+i*6;x=CX-10+i*2.4;l.ln([(CX-2+i*2,y+b),(x-12,y+3+b),(x-13,y+9+b),(x-5,y+11+b)],HU[0 if i%2 else 1],3)
    l.ln([(CX-14,72+b),(CX-26,78+b+w),(CX-24,85+b+w)],HU[1],4);[l.ln([(CX-24,85+b+w),(CX-28+q*3,91+b+w)],HU[0],2) for q in(0,1,2)]
    y=b-6*a*.5;g=17*a;l.p([(CX+18,24+y),(CX+26,34+y),(CX+22,50+y),(CX+8,54+y),(CX-40,50+y),(CX-52,46+y),(CX-54,36+y),(CX-46,28+y),(CX-24,24+y),(CX-14,14+y),(CX+6,12+y)],HU[1]);l.p([(CX-54,36+y),(CX-46,28+y),(CX-24,24+y),(CX-14,14+y),(CX+6,12+y),(CX-6,18+y),(CX-18,28+y),(CX-42,33+y)],HU[0]);l.p([(CX+6,12+y),(CX+18,24+y),(CX+26,34+y),(CX+22,50+y),(CX+8,54+y),(CX+14,38+y),(CX+8,24+y)],HU[2])
    l.e(CX-3,29+y,9.5,9,NG);l.e(CX-32,34+y,6,4.6,HU[3]);l.e(CX-47,36+y,2.6,2.4,NG);l.e(CX+14,38+y,4,6,HU[3])
    if s.o==1:l.r(CX-9,30+y,CX+3,31+y,RO[1])
    else:l.e(CX-4,29+y,5.4,5.4,RO[1]);l.e(CX-5,28+y,2.8,2.8,RO[2]);l.px(CX-6,27+y,(255,240,200));l.p([(CX-14,18+y),(CX+8,24+y),(CX+8,20+y),(CX-12,14+y)],HU[2])
    if a>.06:l.p([(CX+10,52+y),(CX-40,50+y),(CX-38,54+y+g),(CX+4,56+y+g*.5)],NG)
    l.p([(CX+18,48+y),(CX+20,56+y+g*.3),(CX+6,62+y+g*.7),(CX-36,62+y+g),(CX-47,56+y+g),(CX-42,53+y+g),(CX+2,54+y+g*.55)],HU[1]);l.p([(CX+6,62+y+g*.7),(CX-36,62+y+g),(CX-47,56+y+g),(CX-34,59+y+g),(CX+4,58+y+g*.65)],HU[2]);l.ln([(CX-40,53+y+g),(CX+2,54+y+g*.55)],HU[0])
    [l.p([(CX-50+i*8,46.6+y+(i>0)*3),(CX-44+i*8,47+y+(i>0)*3),(CX-47+i*8,55+y+(i%2)*2)],BL) for i in range(7)];[l.p([(CX-42+i*8,54+y+g*(1-i*.08)),(CX-37+i*8,54+y+g*(1-i*.08)),(CX-39.5+i*8,48+y+g*(1-i*.08))],BL) for i in range(5)]
