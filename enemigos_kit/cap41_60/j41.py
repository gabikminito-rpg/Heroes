"""jefes 41 a 50: cuerpos, ataques y ultis"""
from utj import *
# ================= 41 EL PEZ ABISAL
AZ=[(120,170,230),(56,90,166),(36,58,120),(22,34,82)];LU=[(255,255,230),(255,240,130),(250,180,60)]
burbL=lambda l,x,y,i,k:(l.e(x,y,5.4,5.4,LU[2]),l.e(x-.6,y-.6,4,4,LU[1]),l.e(x-1.6,y-1.8,1.8,1.6,LU[0])) if i%2==0 else (l.e(x,y,4.4,4.4,CI[1]),l.e(x,y,2.8,2.8,(44,96,170)),l.e(x-1.6,y-1.6,1.4,1.2,BL))
def fu41(im,f,dx,j):   # dos quijadas gigantes de luz que se cierran
    X,Y=CX-130,GY-34;v=cl((f-14)/8)*cl((52-f)/7);g=64*(1-io((f-20)/12))+3 if f<38 else 3+22*eo((f-38)/12)
    if v<=0:return
    w=58*v;M=L();M.r(X-w*.86,Y-g,X+w*.86,Y+g,(20,14,40));im.alpha_composite(M.i) if g>4 else None;l=L()
    for d in(-1,1):
        y=Y+d*g;k=L();k.e(X,y,w,34*v,AZ[2]);k.e(X-3,y,w*.94,30*v,AZ[1]);k.e(X-w*.34,y+d*13*v,w*.36,9*v,AZ[0]);[k.e(X+q*w,y+d*(26-abs(q)*22)*v,3,2.4,CI[1]) for q in(-.62,-.3,.1,.45,.7)];z=np.array(k.i);yy=round(y);z[(yy if d<0 else 0):(H if d<0 else yy)]=0;l.i.alpha_composite(Image.fromarray(z,'RGBA'));l.d=ImageDraw.Draw(l.i);l.r(X-w*.9,min(y,y-d*3),X+w*.9,max(y,y-d*3),(214,96,150));n=8
        for i in range(n):x=X-w*.84+i*w*1.68/n;l.p([(x,y-d*2),(x+w*1.68/n-1,y-d*2),(x+w*.84/n,y-d*(19+5*(i%2))*v)],BL);l.r(x+w*1.68/n-3,y-d*3,x+w*1.68/n-2,y-d*5,CR)
    im.alpha_composite(orilla(l.i,(20,30,80)));[golpe(im,X+q,Y,f-33-abs(q)/24,3,(255,240,130)) for q in(-44,0,40)];onda(im,X,GY-8,f-34,CI[1],12,90)
@jefe('j41',None,(150,150,160),(CX-22,CX+20),('muerde',None),('escupe',lambda im,f,dx,j:chorro(im,f,burbL,7,CX-34,GY-60,5.2,-1.6,.13,11,1.7,1.7)),('ruge',fu41),vuela=8,col=(255,240,130),hit=(16,23,33))
def j41(l,s):
    a=s.m;w=3*sin(s.t*2*pi/18);q=2*sin(s.t*2*pi/36);so=getattr(s,'solo',0);lz=getattr(s,'luz',1)
    if so!=2:
        l.p([(CX+34,66),(CX+56,40+w),(CX+52,60),(CX+60,84-w),(CX+52,80),(CX+34,78)],AZ[2]);l.p([(CX+34,66),(CX+56,40+w),(CX+52,58)],AZ[1]);[l.ln([(CX+38,70),(CX+54,y)],AZ[3]) for y in(52+w*.6,68,78-w*.6)]
        l.p([(CX-8,30),(CX+4,14+q),(CX+12,24),(CX+20,12-q),(CX+27,28),(CX+38,26+q),(CX+34,46)],AZ[2]);[l.ln([(CX+x,40),(CX+x1,y)],AZ[1],2) for x,x1,y in((2,4,16+q),(16,19,14-q),(26,36,28+q))]
        l.e(CX,66,43,40,AZ[2]);l.e(CX-2,64,41,38,AZ[1]);l.e(CX-12,46,24,16,AZ[0]);l.e(CX-6,58,34,30,AZ[1]);l.p([(CX+12,104),(CX+30,94),(CX+41,76),(CX+40,56),(CX+30,80)],AZ[3])
        [l.e(CX+x,y,2,2,CI[1] if (int(s.t/6)+i)%3 else CI[0]) for i,(x,y) in enumerate(((22,46),(30,56),(33,68),(28,80),(12,38)))];l.p([(CX+12,78),(CX+34,92+w),(CX+28,102+w),(CX+14,96)],AZ[2]);[l.ln([(CX+14,84),(CX+x,y+w)],AZ[1]) for x,y in((32,93),(28,100),(20,99))]
        g=9*a;l.p([(CX-46,70),(CX+16,68),(CX+20,84+g*.4),(CX+8,100+g),(CX-26,106+g),(CX-44,96+g)],(20,14,40));l.p([(CX-26,92+g*.6),(CX+4,88+g*.6),(CX+2,98+g),(CX-22,102+g)],(200,60,110));l.p([(CX-50,84+g*.8),(CX-44,100+g),(CX-24,111+g),(CX+10,105+g),(CX+24,88+g*.4),(CX+17,86+g*.4),(CX+6,97+g),(CX-24,101+g),(CX-40,92+g)],AZ[1]);l.p([(CX-24,111+g),(CX+10,105+g),(CX+24,88+g*.4),(CX+8,100+g)],AZ[2])
        for i in range(6):x=CX-43+i*10;l.p([(x,68+(i%2)),(x+8,68),(x+4,81+(i%2)*5+a*2)],BL);l.r(x+6,69,x+7,70,CR)
        for i in range(5):x=CX-40+i*11;y=94+g-abs(i-1.6)*1.3+(3 if i==0 else 0);l.p([(x,y+3),(x+8,y+3),(x+3,y-11-(i%2)*4)],BL)
        l.p([(CX-47,72),(CX-44,64),(CX+16,62),(CX+20,70)],AZ[1]);ojosG(l,CX-32,CX-5,45,s.o,15,11);l.p([(CX-36,40),(CX-15,49),(CX-15,45),(CX-34,36)],AZ[3]);l.p([(CX+14,40),(CX-6,49),(CX-6,45),(CX+12,36)],AZ[3])
    if so!=1:
        P=curva([(CX-4,30),(CX-2,8),(CX-20,-7+q),(CX-46,-2+q*1.4),(CX-54,12+q*1.6)],16);l.ln(P,AZ[2],4);l.ln(P,AZ[0],1) if so!=2 else None;x,y=P[-1];r=8+.9*sin(s.t*.35)+(2 if s.atk else 0)
        for i in range(8):e=i*pi/4+s.t*.05;l.p([(x+cos(e)*(r+4+(i%2)*3),y+3+sin(e)*(r+4+(i%2)*3)),(x+cos(e+.3)*r*.9,y+3+sin(e+.3)*r*.9),(x+cos(e-.3)*r*.9,y+3+sin(e-.3)*r*.9)],LU[2])
        l.e(x,y+3,r,r,LU[2]);l.e(x,y+3,r*.8,r*.8,LU[1]);l.e(x-1.4,y+1.4,r*.46,r*.42,LU[0])
# ================= 42 EL SEÑOR VOLCÁN
RV=[(156,116,122),(104,72,86),(74,50,66),(48,32,48)]
bomba=lambda l,x,y,i,k,r=7:(l.e(x+4,y-2,r,r*.9,LV[2]),l.e(x+8,y-4,r*.6,r*.6,LV[2]),l.e(x,y,r,r,RV[1]),l.e(x-2,y-2,r*.5,r*.4,RV[0]),l.ln([(x-4,y+2),(x,y),(x+3,y+4)],LV[1],2))
def fu42(im,f,dx,j):
    if 12<f<48:
        l=L();h=cl((f-12)/8)*cl((48-f)/8);Y1=OFY+8;Y0=Y1-104*h
        for q,c in((1,LV[2]),(.66,LV[1]),(.34,LV[0])):
            n=9;P=[];Q=[]
            for i in range(n+1):u=i/n;y=Y1+(Y0-Y1)*u;r=(11+15*u*u+2.4*sin(i*1.9+f*.9))*q*(.6+.4*h);P.append((CX-r,y));Q.append((CX+r,y))
            l.p(P+Q[::-1],c);[l.e(CX+x*q,Y0+yy*q+2*sin(f*.8+x),r*q,r*q*.8,c) for x,yy,r in((-21,3,12),(-8,-5,13),(9,-4,13),(22,4,12))]
        for i in range(10):
            k=(f*1.3+i*4)%22;e=pi*(.12+.76*((i*.618)%1));l.e(CX+cos(e)*k*4.4,Y0+6-sin(e)*k*3+k*k*.24,3.4*(1-k/26),3.4*(1-k/26),LV[2 if i%2 else 1])
        im.alpha_composite(orilla(l.i,(110,24,24)))
    cae(im,f,lambda l,x,y,i,k:bomba(l,x,y,i,k,10),ZON,22,2,170,10,lambda im,x,y,j,i:(golpe(im,x,y-8,j,2.6,LV[1]),det(im,lambda l:llama(l,x,y+3,22*(1-j/10),26*(1-j/10),f*.6),(110,24,24)) if j>1 else None))
@jefe('j42','G',(86,60,72),(CX-24,CX+22),('aplasta',lambda im,f,dx,j:chis(im,f,CX-60,GY-8,LV[:3],10,16,1.6)),('escupe',lambda im,f,dx,j:chorro(im,f,bomba,6,CX-26,GY-66,5.2,-2.4,.2,11,1.9,1.8)),('ruge',fu42),col=(255,170,70),hit=(16,24,35))
def j42(l,s):
    a=s.m;b=1.4*sin(s.t/36*2*pi);t=s.t*.35;h=getattr(s,'lava',1);br=-13*max(0,1-abs(s.j+5)/7) if s.atk else 0;pu=.5+.5*sin(t)
    for d in(1,-1):
        X=lambda v:CX+d*v;c=RV[1 if d<0 else 2];l.p([(X(30),60+b),(X(46),58+b),(X(56),80+b+br),(X(46),86+b+br),(X(32),76+b)],c);l.p([(X(40),82+b+br),(X(58),78+b+br),(X(61),98+b+br),(X(52),108+b+br),(X(38),104+b+br)],RV[1 if d<0 else 2]);l.p([(X(40),82+b+br),(X(50),80+b+br),(X(44),92+b+br),(X(39),98+b+br)],RV[0 if d<0 else 1]);l.ln([(X(44),84+b+br),(X(50),92+b+br),(X(47),101+b+br)],LV[1 if pu>.5 else 2],2);[l.r(X(42+q*6)-2,103+b+br,X(42+q*6)+2,109+b+br,c) for q in range(3)]
    l.p([(CX-48,119),(CX-42,92),(CX-32,64+b),(CX-22,34+b),(CX-17,22+b),(CX+16,22+b),(CX+22,34+b),(CX+32,64+b),(CX+43,92),(CX+48,119)],RV[1]);l.p([(CX-48,119),(CX-42,92),(CX-32,64+b),(CX-22,34+b),(CX-17,22+b),(CX-8,22+b),(CX-16,50+b),(CX-28,86),(CX-34,119)],RV[0]);l.p([(CX+8,22+b),(CX+16,22+b),(CX+22,34+b),(CX+32,64+b),(CX+43,92),(CX+48,119),(CX+30,119),(CX+27,88),(CX+18,50+b)],RV[2]);l.p([(CX+22,40+b),(CX+32,64+b),(CX+43,92),(CX+48,119),(CX+40,119),(CX+36,92)],RV[3])
    if h>0:
        for q,(k,c) in enumerate(((1,LV[2]),(.6,LV[1]),(.26,LV[0]))):
            l.p([(CX-19*k,20+b),(CX+18*k,20+b),(CX+20*k,30+b),(CX+22*k+3,46+b),(CX+16*k+4,40+b),(CX+9*k,34+b),(CX+4*k,42+b*1.0),(CX-3*k,34+b),(CX-9*k-1,36+b),(CX-20*k-3,54+b),(CX-19*k,30+b)],c)
        if s.modo!='ult':[llama(l,CX+x,22+b,13,hh*h,t+x) for x,hh in((-9,20),(8,22),(0,32))]
        else:[llama(l,CX+x,22+b,13,hh,t+x) for x,hh in((-9,20),(8,22))]
    for P in(((-38,96),(-30,102),(-34,112),(-28,118)),((34,74),(28,84),(34,94)),((14,108),(20,112),(18,118))):l.ln([(CX+x,y) for x,y in P],LV[1 if pu>.5 else 2],2)
    l.p([(CX-28,52+b),(CX-4,60+b),(CX-4,54+b),(CX-24,45+b)],RV[3]);l.p([(CX+26,52+b),(CX+3,60+b),(CX+3,54+b),(CX+22,45+b)],RV[3]);ojosG(l,CX-24,CX+5,58+b,s.o,16,11);n=7;h1=6+16*a;l.r(CX-26,78+b,CX+22,78+b+h1,LV[3]);l.r(CX-24,80+b+h1*.45,CX+20,78+b+h1,LV[2]);l.r(CX-20,80+b+h1*.7,CX+16,78+b+h1,LV[1]) if a>.2 else None;s_=48/n;[l.p([(CX-26+i*s_,78+b),(CX-26+i*s_+s_-1,78+b),(CX-26+i*s_+s_/2,83+b+3*a)],RV[3]) for i in range(n)];[l.p([(CX-23+i*s_,79+b+h1),(CX-23+i*s_+s_-1,79+b+h1),(CX-23+i*s_+s_/2,74+b+h1-2*a)],RV[3]) for i in range(n-1)] if a>.2 else None
# ================= 43 KRAKEN DE MAGMA
KR=[(220,130,190),(142,62,132),(98,40,102),(62,24,72)]
def pulpo(l,x,y,u,i,k):   # tentaculo que brota
    h=(58+(i%3)*8)*u;d=1 if i%2 else -1;tent(l,[(x,y+4),(x+d*6,y-h*.35),(x-d*4,y-h*.7),(x+d*9,y-h),(x+d*3,y-h*1.08)],8,2.6,KR,LV[1],20)
@jefe('j43',None,(150,150,160),(CX-22,CX+20),('latigo',None),('escupe',lambda im,f,dx,j:chorro(im,f,bomba,6,CX-28,GY-54,5.2,-2.2,.18,11,1.9,1.8)),('ruge',lambda im,f,dx,j:(columnas(im,f,pulpo,26,8,CX-60,-17,1.5,17),[golpe(im,x,y-14,f-29-i*1.8,2.2,LV[1]) for i,(x,y) in enumerate(ZON[:7])])),col=(255,150,90),hit=(16,24,35))
def j43(l,s):
    a=s.m;b=1.6*sin(s.t/36*2*pi);t=s.t*2*pi/36;K=max(0,s.k) if (s.atk and s.modo=='a1') else 0;so=getattr(s,'solo',0);N=getattr(s,'nt',9)
    T=[((22,98),(44,96),(52,78),(44,64),(50,54)),((-20,100),(-40,100),(-54,88),(-50,72),(-58,64)),((14,104),(34,112),(54,108),(60,94)),((-14,106),(-34,116),(-54,112),(-60,100)),((4,108),(18,118),(36,119),(44,113)),((-6,108),(-20,119),(-38,120),(-46,115))]
    def tt(i):
        P=[(CX+x+2.4*sin(t+i+q*.9)*(q/3),y+2*cos(t+i*1.3+q)*(q/3)) for q,(x,y) in enumerate(T[i])]
        if i==1 and K>0:P=[(CX-20,100),(CX-40-26*K,96-26*K),(CX-60-50*K,84-6*K),(CX-60-78*K,72+34*K)]
        tent(l,P,9.4-(i>1)*1.2,2.4,KR if i%2 else [KR[1],KR[2],KR[3],KR[3]],LV[1])
    if so!=2:[tt(i) for i in(0,1,2,3) if i<N]
    if so!=1:
        esfera(l,CX+4,44+b,34,KR,38);l.e(CX-10,24+b,14,9,KR[0]);l.p([(CX+20,76+b),(CX+34,62+b),(CX+38,40+b),(CX+32,20+b),(CX+28,50+b)],KR[3]);l.p([(CX-26,70),(CX+30,70),(CX+26,104),(CX-24,104)],KR[1]);l.p([(CX+16,70),(CX+30,70),(CX+26,104),(CX+14,104)],KR[2])
        c=LV[1 if sin(t*2)>0 else 2];[l.ln([(CX+x,y+b) for x,y in P],c,2) for P in(((6,8),(10,16),(4,22),(9,30)),((26,30),(20,36),(25,44)),((-22,28),(-16,32),(-19,38)),((30,58),(23,62),(26,70)))];[(l.e(CX+x,y+b,r,r*.8,KR[3]),l.e(CX+x,y+b,r*.55,r*.45,c)) for x,y,r in((20,14,4),(-6,12,3),(31,48,3))]
        [l.p([(CX+x-6,14+b+q),(CX+x+x*.24,-8+b+q),(CX+x+6,14+b+q)],RV[1 if x<8 else 2]) for x,q in((-14,2),(4,-4),(22,3))];l.p([(CX-28,46+b),(CX-7,55+b),(CX-7,50+b),(CX-24,40+b)],KR[3]);l.p([(CX+26,46+b),(CX+4,55+b),(CX+4,50+b),(CX+22,40+b)],KR[3]);ojosG(l,CX-25,CX+6,53+b,s.o,16,12);bocaG(l,CX-24,74+b*.6,CX+20,a,7,7,22,(70,16,40),LV[2])
    if so!=2:[tt(i) for i in(4,5) if i<N]
# ================= 44 EL TREN BANDIDO
FE=[(150,154,184),(84,88,122),(56,58,90),(34,36,62)];BN_=[(255,150,140),(222,50,60),(160,30,52),(106,20,44)]
def dina(l,x,y,i,k):
    e=k*.4;[l.ln([(x-cos(e)*7+q*2.6*sin(e),y-sin(e)*7-q*2.6*cos(e)),(x+cos(e)*7+q*2.6*sin(e),y+sin(e)*7-q*2.6*cos(e))],BN_[1 if q<1 else 2],4) for q in(-1,0,1)];l.e(x,y,3,5,(60,50,60));xx,yy=x+cos(e)*11,y+sin(e)*11;l.e(xx,yy,3,3,LV[1]);l.e(xx,yy,1.4,1.4,BL)
carbon=lambda l,x,y,i,k:(l.e(x+4,y-1,5,4,LV[2]),l.e(x,y,5.4,5,(50,48,66)),l.e(x-1.6,y-1.6,2,1.6,(120,118,146)))
def humo(im,f,x,y,n=5,s=1,c=((226,222,234),(190,186,206))):
    l=L()
    for i in range(n):u=((f*.05+i/n)%1);l.e(x+u*30*s+3*sin(i*2+f*.1),y-u*46*s,(4+9*u)*s,(4+8*u)*s,c[i%2]) if u<.92 else None
    b=orilla(l.i,(110,106,130));b.alpha_composite(im);im.paste(b,(0,0))
def fu44(im,f,dx,j):humo(im,f*2,CX-24+dx,GY-122,7,1.3);[polvo(im,CX+30+dx*.6,GY,(f+q*3)%9,6,(206,170,130),2) for q in range(3) if f<40];cae(im,f,dina,ZON,21,2,170,10,lambda im,x,y,j,i:(golpe(im,x,y-8,j,3,LV[1]),polvo(im,x,y,j,8,(110,100,112),2.4)))
@jefe('j44',None,(150,150,160),(CX-22,CX+20),('embiste',lambda im,f,dx,j:(humo(im,f*2,CX-24+dx,GY-122,5),chis(im,f,CX-70,GY-6,[(255,226,130),(255,160,60)],9,15,1.4))),('escupe',lambda im,f,dx,j:(humo(im,f*2,CX-24+dx,GY-122,6,1.2),chorro(im,f,carbon,8,CX-36,GY-62,5.4,-2.0,.18,11,1.5,1.8))),('embiste',fu44),col=(255,190,90),hit=(16,24,34))
def j44(l,s):
    a=s.m;v=s.t*(.5 if s.atk else 0);b=(1 if int(s.t)%4<2 else 0) if s.atk else .9*sin(s.t/36*4*pi)
    l.r(CX+18,34+b,CX+54,98,BN_[1]);l.r(CX+18,34+b,CX+20,98,BN_[0]);l.r(CX+44,34+b,CX+54,98,BN_[2]);l.r(CX+26,44+b,CX+42,62+b,(44,40,66));l.r(CX+28,46+b,CX+40,60+b,(255,214,120));l.r(CX+33,46+b,CX+34,60+b,BN_[3]);l.p([(CX+12,34+b),(CX+16,26+b),(CX+56,26+b),(CX+60,34+b)],FE[1]);l.p([(CX+12,34+b),(CX+16,26+b),(CX+34,26+b),(CX+30,34+b)],FE[0]);l.r(CX+18,90,CX+54,92,OR[1])
    l.r(CX-6,44+b,CX+20,92,FE[1]);l.r(CX-6,44+b,CX+20,50+b,FE[0]);l.r(CX-6,80,CX+20,92,FE[2]);[l.r(CX+x,42+b,CX+x+3,92,OR[1 if x<8 else 2]) for x in(2,13)];l.e(CX+8,40+b,7,6,OR[1]);l.e(CX+6,38+b,3,2.4,OR[0])
    l.p([(CX-30,30+b),(CX-34,14+b),(CX-14,14+b),(CX-18,30+b)],FE[1]);l.p([(CX-30,30+b),(CX-34,14+b),(CX-28,14+b),(CX-26,30+b)],FE[0]);l.p([(CX-19,14+b),(CX-14,14+b),(CX-18,30+b),(CX-22,30+b)],FE[3])
    # sombrero en la chimenea
    l.e(CX-24,13+b,24,5.4,MA[2]);l.e(CX-26,12+b,21,4,MA[1]);l.p([(CX-38,12+b),(CX-37,-6+b),(CX-30,-10+b),(CX-24,-7+b),(CX-18,-10+b),(CX-11,-6+b),(CX-10,12+b)],MA[1]);l.p([(CX-38,12+b),(CX-37,-6+b),(CX-30,-10+b),(CX-32,12+b)],MA[0]);l.p([(CX-18,-10+b),(CX-11,-6+b),(CX-10,12+b),(CX-17,12+b)],MA[2]);l.r(CX-38,6+b,CX-10,10+b,BN_[1]);l.r(CX-17,6+b,CX-10,10+b,BN_[2]);estr(l,CX-26,7+b,4.6,OR[0])
    # frente con cara
    l.e(CX-18,64+b,36,35,FE[3]);l.e(CX-21,63+b,35,35,FE[1]);l.e(CX-21,63+b,35,35,OR[1],3);l.e(CX-22,62+b,31,31,FE[1]);l.e(CX-30,48+b,15,11,FE[0]);l.p([(CX-10,92+b),(CX+4,82+b),(CX+9,64+b),(CX+4,48+b),(CX,70+b)],FE[2]);[l.e(CX-21+cos(i*pi/4+.4)*33.4,63+b+sin(i*pi/4+.4)*33.4,1.7,1.7,OR[0]) for i in range(8)]
    ojosG(l,CX-44,CX-17,48+b,s.o,16,11);bocaG(l,CX-43,66+b,CX+1,a,7,6,17,NG,(230,80,90));l.p([(CX-50,84+b),(CX-20,93+b),(CX+10,82+b),(CX+6,92+b),(CX-12,101+b),(CX-20,108+b),(CX-30,101+b),(CX-46,94+b)],BN_[1]);l.p([(CX-50,84+b),(CX-20,93+b),(CX-22,97+b),(CX-47,90+b)],BN_[0]);[l.e(CX+x,y+b,1.4,1.4,BL) for x,y in((-36,93),(-26,97),(-14,98),(-4,94),(-20,103))];l.p([(CX+8,83+b),(CX+20,78+b),(CX+18,88+b)],BN_[2])
    l.r(CX-46,98,CX+56,105,FE[2]);l.r(CX-46,98,CX+56,99,FE[0]);l.p([(CX-44,101),(CX-60,119),(CX-18,119),(CX-14,101)],BN_[1]);[l.ln([(CX-40+i*7,102),(CX-55+i*10,118)],BN_[3 if i%2 else 0],2) for i in range(4)];l.r(CX-61,117,CX-16,119,OR[1])
    for x,r in((0,8),(22,11),(46,11)):
        l.e(CX+x,119-r+7,r,r,FE[3]);l.e(CX+x,126-r,r,r,OR[1],2);l.e(CX+x,126-r,2.6,2.6,OR[1]);[l.ln([(CX+x,126-r),(CX+x+cos(v+i*pi/3)*(r-2),126-r+sin(v+i*pi/3)*(r-2))],FE[0]) for i in range(6)]
    q=6*cos(v);l.ln([(CX+22+q,115+4*sin(v)),(CX+46+q,115+4*sin(v))],AC[1],3)
# ================= 45 LA GRAN ESFINGE
PI=[(255,236,180),(234,192,122),(192,142,86),(140,96,64)];LZ_=[(130,200,240),(44,116,190),(30,78,150),(20,48,104)]
def obel(l,x,y,u,i,k):h=(62+8*(i%3))*u;l.p([(x-8,y+5),(x-6,y-h+10),(x+6,y-h+10),(x+8,y+5)],PI[1]);l.p([(x+2,y+5),(x+2,y-h+10),(x+6,y-h+10),(x+8,y+5)],PI[2]);l.p([(x-6,y-h+10),(x,y-h),(x+6,y-h+10)],OR[1]);l.p([(x-6,y-h+10),(x,y-h),(x-1,y-h+10)],OR[0]);[l.r(x-3,y-h+16+q*9,x,y-h+17+q*9,PI[3]) for q in range(int(h/9)-1) if q<6]
SOL=((250,170,50),(255,226,110),(255,252,226))
def fu45(im,f,dx,j):
    v=cl((f-6)/12)*cl((58-f)/8);X,Y=CX-128,GY-128
    if v>0:l=L();r=17*v;[l.p([(X+cos(e)*(r+16*v+(i%2)*6),Y+sin(e)*(r+16*v+(i%2)*6)),(X+cos(e+.16)*r,Y+sin(e+.16)*r),(X+cos(e-.16)*r,Y+sin(e-.16)*r)],SOL[0]) for i,e in enumerate([q*pi/6+f*.05 for q in range(12)])];l.e(X,Y,r,r,SOL[0]);l.e(X,Y,r*.84,r*.84,SOL[1]);l.e(X-3,Y-3,r*.46,r*.42,SOL[2]);im.alpha_composite(orilla(l.i,(140,80,20)))
    columnas(im,f,obel,26,8,CX-58,-18,1.5,18);[golpe(im,x,y-18,f-30-i*1.7,2.3,SOL[1]) for i,(x,y) in enumerate(ZON[:7])]
@jefe('j45',None,(150,150,160),(CX-22,CX+20),('aplasta',lambda im,f,dx,j:polvo(im,CX-46,GY,j,9,PI[1],2.8)),('ruge',lambda im,f,dx,j:[haz(im,CX+x-dx*0,GY-86,CX-156+x,GY-10,f-13,22,SOL,6,x<-9) for x in(8,-15)]),('ruge',fu45),col=(255,226,120),hit=(16,20,35))
def j45(l,s):
    a=s.m;b=1.3*sin(s.t/36*2*pi);w=3*sin(s.t*2*pi/36);sq=getattr(s,'solo',0)
    P=curva([(CX+48,96),(CX+62,88),(CX+58,66+w),(CX+64,56+w)],14);l.ln(P,PI[2],4);l.e(P[-1][0],P[-1][1],5,5,PI[3]);l.e(CX+32,88,26,30,PI[2]);l.e(CX+28,84,23,26,PI[1]);l.e(CX+22,72,13,10,PI[0]);l.e(CX+42,104,14,15,PI[3]);l.p([(CX-24,70),(CX+28,68),(CX+32,119),(CX-28,119)],PI[1]);l.p([(CX+14,70),(CX+28,68),(CX+32,119),(CX+18,119)],PI[2]);[l.ln([(CX-18+q*9,92+(q%2)*2),(CX-14+q*9,97+(q%2)*2),(CX-10+q*9,92+(q%2)*2)],PI[2]) for q in range(4)]
    # tocado
    l.p([(CX-30,14+b),(CX-14,3+b),(CX+12,3+b),(CX+28,14+b),(CX+42,58+b),(CX+36,82+b),(CX+18,86+b),(CX+20,50+b),(CX-22,50+b),(CX-20,86+b),(CX-38,82+b),(CX-44,58+b)],LZ_[1]);l.p([(CX+12,3+b),(CX+28,14+b),(CX+42,58+b),(CX+36,82+b),(CX+18,86+b),(CX+20,50+b)],LZ_[2])
    n=np.array(l.i);yy,xx=np.mgrid[0:l.i.height,0:W];z=(n[...,2]>140)&(n[...,0]<60)&(((yy-l.oy-b+abs(xx-CX)*.35).astype(int)%9)<4);n[z]=(*OR[1],255);z2=z&(xx>CX+18);n[z2]=(*OR[2],255);l.i=Image.fromarray(n,'RGBA');l.d=ImageDraw.Draw(l.i)
    l.e(CX-1,42+b,25,33,PI[1]);l.e(CX-9,30+b,13,13,PI[0]);l.p([(CX+8,73+b),(CX+20,60+b),(CX+24,42+b),(CX+18,24+b),(CX+16,48+b)],PI[2]);l.p([(CX-27,21+b),(CX-14,10+b),(CX+12,10+b),(CX+25,21+b),(CX+24,27+b),(CX-1,22+b),(CX-26,27+b)],OR[1]);l.p([(CX-27,21+b),(CX-14,10+b),(CX-6,10+b),(CX-18,21+b),(CX-26,27+b)],OR[0]);l.ln([(CX-1,16+b),(CX-4,4+b),(CX+2,-6+b),(CX-4,-10+b)],OR[1],5);l.e(CX-5,-9+b,5,4,OR[1]);l.px(CX-7,-10+b,RO[1]);l.e(CX-1,14+b,3,3,(60,200,170))
    ojosG(l,CX-23,CX+5,32+b,s.o,15,10);[l.p([(CX+d*24-1,42+b),(CX+d*24-1,45+b),(CX+d*(32),48+b)],LZ_[3]) for d in(-1,1)];l.p([(CX-3,42+b),(CX+1,42+b),(CX+3,50+b),(CX-6,50+b)],PI[2]);bocaG(l,CX-17,54+b,CX+15,a,6,5,18,NG,(230,90,90));l.p([(CX-6,75+b),(CX+4,75+b),(CX+3,94+b),(CX-5,94+b)],LZ_[1]);[l.r(CX-6,y+b,CX+4,y+1+b,OR[1]) for y in(79,84,89)]
    l.p([(CX-26,84+b),(CX-6,88+b),(CX-6,96+b),(CX-28,92+b)],OR[1]) if 0 else None
    for d in(1,-1):
        x=CX+d*24-4;k=-16*max(0,1-abs(s.j+5)/7) if (s.atk and d<0) else 0;c=PI[1 if d<0 else 2];l.rr(x-13,96+k,x+13,119+k,c);l.r(x-13,97+k,x-11,118+k,PI[0 if d<0 else 1]);l.r(x-12,96+k,x+11,97+k,PI[0]);[l.r(x-6+q*8,108+k,x-6+q*8,119+k,PI[3]) for q in range(2)];[l.p([(x-12+q*8.4,119+k),(x-6+q*8.4,119+k),(x-10+q*8.4,124+k)],BL) for q in range(3)];l.r(x-13,100+k,x+13,103+k,LZ_[1]);l.r(x-13,100+k,x+13,100+k,OR[1])
# ================= 46 EL ESCORPIÓN FARAÓN
EG=[(255,226,130),(226,164,50),(166,108,36),(108,64,36)];VN_=[(230,255,170),(140,226,90),(70,160,70)]
ven=lambda l,x,y,i,k:(l.e(x,y,5,4.6,VN_[2]),l.e(x-.6,y-.4,3.8,3.4,VN_[1]),l.e(x-1.8,y-1.6,1.4,1.2,VN_[0]),l.e(x+6,y-1,2.2,2,VN_[2]))
def aguij(l,x,y,i,k):l.p([(x,y+4),(x-7,y-10),(x-5,y-20),(x+5,y-20),(x+7,y-10)],EG[1]);l.p([(x,y+4),(x-7,y-10),(x-5,y-20),(x-1,y-20)],EG[0]);l.e(x,y-24,8,7,(70,60,100));l.e(x-2,y-26,3,2.4,(140,130,180));l.e(x,y+1,1.6,2.4,VN_[1])
@jefe('j46',None,(150,150,160),(CX-22,CX+20),('latigo',None),('escupe',lambda im,f,dx,j:chorro(im,f,ven,8,CX-36,GY-40,5.4,-2.2,.19,11,1.5,1.9)),('ruge',lambda im,f,dx,j:cae(im,f,aguij,ZON,22,2,180,13,lambda im,x,y,j,i:(golpe(im,x,y-6,j,2.4,VN_[1]),det(im,lambda l:l.e(x,y,(10+j)*(1-j/10),(4+j*.3)*(1-j/10),VN_[1]),(40,90,50)) if j>1 else None))),col=(180,240,110),hit=(16,24,35))
def j46(l,s):
    a=s.m;b=1.3*sin(s.t/36*2*pi);t=s.t*2*pi/36;K=max(0,s.k) if (s.atk and s.modo=='a1') else (.25 if s.atk and s.j>-8 and s.j<6 else 0);O=[(92,82,130),(58,50,92),(40,34,68),(24,20,46)]
    # cola de vagon: segmentos de metal y oro
    P=curva([(CX+38,92),(CX+58,74),(CX+56,40+b),(CX+36-30*K,16+b),(CX+6-60*K,8+b+16*K),(CX-8-86*K,26+b+44*K)],9)
    for i,(x,y) in enumerate(P[:-1]):
        r=11-i*.55;l.e(x+1,y+1,r+1,r+1,O[3]);l.e(x,y,r,r,O[1]);l.e(x-r*.3,y-r*.35,r*.45,r*.36,O[0]);x2,y2=P[i+1];mx,my=(x+x2)/2,(y+y2)/2;l.e(mx,my,r*.62,r*.62,EG[1]);l.e(mx-1.4,my-1.6,r*.26,r*.24,EG[0])
    x,y=P[-1];x0,y0=P[-2];d=math.hypot(x-x0,y-y0);ux,uy=(x-x0)/d,(y-y0)/d;l.e(x,y,9.6,9.6,EG[1]);l.e(x-3,y-3,4,3.4,EG[0]);l.p([(x-uy*7,y+ux*7),(x+ux*22-uy*2,y+uy*22+ux*2),(x+uy*7,y-ux*7)],EG[1]);l.p([(x-uy*7,y+ux*7),(x+ux*22-uy*2,y+uy*22+ux*2),(x,y)],EG[0]);l.e(x+ux*20,y+uy*20,2.4,2.4,VN_[1])
    for i in range(3):
        for d,c in((1,O[2]),(-1,O[1])):x0=CX+20-i*12;k=3*max(0,sin(t*2+i*2+(d>0)))*(1 if s.atk else .4);l.ln([(x0,94),(x0+(14 if d>0 else 4)+i*2,84-k+(d<0)*5),(x0+(24 if d>0 else 12)+i*2,119-k*.6)],c,5);l.ln([(x0,93),(x0+(14 if d>0 else 4)+i*2,83-k+(d<0)*5)],O[0],1)
    esfera(l,CX+18,88,30,O,20);[l.p([(CX+4+i*13,70+i*1.5),(CX+9+i*13,69+i*2),(CX+12+i*13,104),(CX+6+i*13,106)],EG[1 if i<2 else 2]) for i in range(3)]
    # tocado y cara
    l.p([(CX-42,54+b),(CX-32,42+b),(CX+4,42+b),(CX+14,54+b),(CX+20,92),(CX+8,100),(CX+6,72),(CX-34,72),(CX-34,100),(CX-46,92)],LZ_[1]);n=np.array(l.i);yy,xx=np.mgrid[0:l.i.height,0:W];z=(n[...,2]>170)&(n[...,0]<60)&(((yy-l.oy+abs(xx-CX+14)*.35).astype(int)%8)<4);n[z]=(*EG[1],255);l.i=Image.fromarray(n,'RGBA');l.d=ImageDraw.Draw(l.i)
    l.p([(CX-38,58+b),(CX+10,58+b),(CX+8,88+b),(CX-4,98+b),(CX-24,98+b),(CX-36,88+b)],O[1]);l.p([(CX-38,58+b),(CX-20,58+b),(CX-32,74+b),(CX-32,90+b),(CX-36,88+b)],O[0]);l.p([(CX+10,58+b),(CX+8,88+b),(CX-4,98+b),(CX+1,80+b),(CX+2,62+b)],O[2]);l.p([(CX-41,58+b),(CX-34,48+b),(CX+6,48+b),(CX+13,58+b),(CX-14,54+b)],EG[1]);l.p([(CX-41,58+b),(CX-34,48+b),(CX-22,48+b),(CX-30,56+b)],EG[0]);l.ln([(CX-14,50+b),(CX-17,40+b),(CX-12,33+b),(CX-17,30+b)],EG[1],4);l.e(CX-17,30+b,3.4,3,EG[0])
    ojosG(l,CX-34,CX-9,63+b,s.o,15,10);bocaG(l,CX-32,78+b,CX+4,a,6,5,16,NG,(150,226,90))
    # pinzas
    for d in(1,-1):
        kx=-14*max(0,1-abs(s.j+3)/6) if s.atk else 0;q=5+4*sin(t*2+d)+(5*a);x,y=(CX-46+kx,94+b*1.4) if d<0 else (CX-16+kx*.6,106+b);c=[EG[0],EG[1],EG[2]] if d<0 else [EG[1],EG[2],EG[3]];l.ln([(CX-24 if d<0 else CX-2,98),(x+15,y-1)],O[1 if d<0 else 2],7);l.e(x+6,y,11,9,c[1]);l.e(x+3,y-3,6,4,c[0]);l.p([(x+2,y-8),(x-10,y-10-q*.5),(x-22,y-3-q*.6),(x-12,y-3-q*.2),(x-2,y)],c[1]);l.p([(x+2,y-8),(x-10,y-10-q*.5),(x-22,y-3-q*.6),(x-12,y-7-q*.4)],c[0]);l.p([(x+2,y+8),(x-10,y+9+q*.4),(x-20,y+3+q*.5),(x-11,y+3+q*.2),(x-2,y+1)],c[2])
