"""Los 10 monstruos de El Museo: cada uno armado con las 6 piezas de su set.  Ver: python3 museo.py salida.png [zoom]"""
import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','cap41_60'))
from utj import *
import motorj,inspect
exec(inspect.getsource(motorj.hoja).replace('L(H0+18,18)','L(H0+70,70)').replace('OFY-18','OFY-70'),motorj.__dict__)   # mas espacio arriba: katana, cuernos, colas
R4=lambda *h:[tuple(int(x[i:i+2],16) for i in(0,2,4)) for x in h]
VE=R4('7ed08c','3f9a58','2b7443','1c5234');CRM=R4('fffbea','f4e8c8','d8c49a','a8916a');SAC=R4('ecd09a','cfa869','a67f48','735530');MAD=R4('d8a468','a9713c','7a4c28','53321c')
HOJ=R4('5cc06a','2f8a4a','216b3a','15482a');GR=R4('c4cddc','8792a6','5d687e','3b4458');CUE=R4('d08a4c','a5602c','78411e','4e2914');NAR=R4('ffab52','e8772a','b4531c','7a3412')
MOR=R4('a884f4','7444dc','532cb0','361a7c');LIL=R4('ece0ff','c8a8ff','9c7ce0','6c50b0');CI2=R4('dcffff','7cf0ff','3cb8dc','20789c');NEG=R4('5c5474','342e46','231e32','151220');RS=R4('ff9cb8','ff4f7e','cc2c5c','8a1a40')
BLA=R4('ffffff','e8ecf8','b8c0dc','8088b0');RJ=R4('ff7468','c82c3c','98182c','640c20');AZ=R4('5a7f9e','2c4b66','1e3449','122230');MEN=R4('b0ffd8','54dca0','2ea878','1a7454');CGR=R4('ffa070','ec5a3c','b83628','7c1f20')
ROS=R4('ffe0ec','ff9cc0','e06a98','a84070');PAN=R4('ffe2a8','eeb866','c48438','8a5624');ORO=OR;AZP=R4('5a6898','333e68','232b4c','161b32')
# ---- chibi: se dibuja con otra escala por partes (cuerpo chico, cabeza grande) y sale nitido
def _tr(n):
    g=getattr(motorj.L,n)
    def f(s,*a):
        q=getattr(s,'q',None)
        if not q:return g(s,*a)
        k,x0,y0,x1,y1=q[:5];X=lambda x:x1+(x-x0)*k;Y=lambda y:y1+(y-y0)*k;a=list(a)
        if len(q)>5 and q[5]:      # la mano de enfrente gira con su arma: (angulo, centro x, centro y)
            A,hx,hy=q[5:];c_,s_=cos(A),sin(A);R=lambda x,y:(hx+(x-hx)*c_-(y-hy)*s_,hy+(x-hx)*s_+(y-hy)*c_)
            if n in('p','ln'):a[0]=[R(x,y) for x,y in a[0]]
            elif n=='r':mx,my=(a[0]+a[2])/2,(a[1]+a[3])/2;u,v=R(mx,my);a[0]+=u-mx;a[2]+=u-mx;a[1]+=v-my;a[3]+=v-my
            else:a[0],a[1]=R(a[0],a[1])
        if n in('p','ln'):a[0]=[(X(x),Y(y)) for x,y in a[0]]
        elif n=='r':a[:4]=X(a[0]),Y(a[1]),X(a[2]),Y(a[3])
        elif n=='e':a[:4]=X(a[0]),Y(a[1]),a[2]*k,a[3]*k
        else:a[:2]=X(a[0]),Y(a[1])
        if n=='ln' and len(a)>2:a[2]=max(1,round(a[2]*k))
        return g(s,*a)
    setattr(motorj.L,n,f)
if not hasattr(motorj.L,'_ch'):motorj.L._ch=1;[_tr(n) for n in('p','r','e','ln','px')]
def cu(l,k=.66,dx=0):l.q=(k,CX,125,CX+dx,125)            # cuerpo: se encoge hacia el piso
def ca(l,y0,y1,k=1.12,dx=0):l.q=(k,CX,y0,CX+dx,y1)        # cabeza: la barbilla y0 queda en y1
IR=[(92,10,30),(220,30,52),(255,104,84),(255,196,140)]
def ojosG(l,x1,x2,y,o=0,w=9,h=7,neg=1,mar=NG,ir=IR):      # ojos chibi: grandes, redondos y con brillo
    w=max(w,14);h=h+6;y-=2
    for k,x in enumerate((x1,x2)):
        if x is None:continue
        cx=x+w/2-0;cy=y+h/2;sg=1 if k==0 else -1
        if o==1:l.ln([(cx-w*.45,cy+1),(cx,cy+3.4),(cx+w*.45,cy+1)],mar if neg else IR[2],2);continue
        l.e(cx,cy,w/2+1.6,h/2+1.6,mar);l.e(cx,cy,w/2,h/2,(255,250,244));l.e(cx+sg*.8,cy+.6,w*.40,h*.45,ir[0]);l.e(cx+sg*.8,cy+1.6,w*.35,h*.36,ir[1]);l.e(cx+sg*.8,cy+3.6,w*.25,h*.18,ir[2]);l.e(cx+sg*.8,cy+.4,w*.13,h*.2,(40,6,20));l.e(cx-w*.16,cy-h*.2,2.5,2.5,BL);l.e(cx+w*.2,cy+h*.2,1.2,1.2,BL)
        a,b=(cx-w/2-2,cx+w/2+2);u,v=(y-3,y+3.6) if k==0 else (y+3.6,y-3);l.p([(a,u-3),(b,v-3),(b,v),(a,u)],mar)
def bocaG(l,x0,y,x1,a,n=6,h0=4,h1=18,c=NG,len_=None):     # boquita con dos colmillos
    m=(x0+x1)/2;w=min(9.5,(x1-x0)/2);y+=3;h=4.4+6*a
    l.p([(m-w-1.4,y-1.4),(m+w+1.4,y-1.4),(m+w*.7+1,y+h+1),(m-w*.7-1,y+h+1)],NG);l.p([(m-w,y),(m+w,y),(m+w*.7,y+h),(m-w*.7,y+h)],(120,20,44));l.e(m,y+h-1,w*.5,1.6+a,(255,112,140));[l.p([(m+d*w*.86,y),(m+d*w*.3,y),(m+d*w*.58,y+4.6)],BL) for d in(-1,1)]
def chapas(l,x1,x2,y,c=(255,120,130)):[l.e(x,y,4,2.2,c) for x in(x1,x2)]
def bota(l,x,c,s=CRM,cu=None,d=0,z=1,punta=None):   # bota mirando a la izquierda
    y=125-d;l.r(x-5*z,y-20*z,x+6*z,y-8*z,c[1]);l.r(x-5*z,y-20*z,x-3*z,y-8*z,c[0]);l.r(x+4*z,y-20*z,x+6*z,y-8*z,c[2]);l.rr(x-14*z,y-11*z,x+6*z,y-2*z,c[1]);l.r(x-12*z,y-11*z,x-5*z,y-10*z,c[0]);l.r(x+3*z,y-9*z,x+6*z,y-3*z,c[2]);l.r(x-14*z,y-3*z,x+7*z,y,s[1]);l.r(x-14*z,y,x+7*z,y,s[2])
    if cu:l.r(x-7*z,y-23*z,x+8*z,y-18*z,cu[1]);l.r(x-7*z,y-23*z,x+3*z,y-22*z,cu[0]);l.r(x+5*z,y-22*z,x+8*z,y-18*z,cu[2])
    if punta:l.r(x-14*z,y-10*z,x-8*z,y-3*z,punta[1]);l.r(x-13*z,y-10*z,x-9*z,y-9*z,punta[0])
def puno(l,x,y,c,cu=None,z=1):   # guante cerrado
    if cu:l.rr(x-3*z,y-9*z,x+11*z,y-3*z,cu[1]);l.r(x-2*z,y-9*z,x+6*z,y-8*z,cu[0])
    l.rr(x-9*z,y-6*z,x+9*z,y+8*z,c[1]);l.r(x-7*z,y-6*z,x+5*z,y-5*z,c[0]);l.r(x+6*z,y-3*z,x+9*z,y+7*z,c[2]);[l.r(x-9*z+i*5*z,y+3*z,x-9*z+i*5*z,y+8*z,c[3]) for i in(1,2,3)];l.rr(x-9*z,y-1*z,x-1*z,y+3*z,c[0])
def rama(l,P,w0,w1,c):tent(l,P,w0,w1,c)
def hoja_(l,x,y,r,c,a=0):ux,uy=cos(a),sin(a);l.p([(x-ux*r,y-uy*r),(x-uy*r*.5,y+ux*r*.5),(x+ux*r,y+uy*r),(x+uy*r*.5,y-ux*r*.5)],c)
def filo(l,x0,y0,x1,y1,w,c):   # hoja de espada, brillo de un lado
    L_=math.hypot(x1-x0,y1-y0);ux,uy=(x1-x0)/L_,(y1-y0)/L_;nx,ny=-uy,ux;xb,yb=x1-ux*w*1.6,y1-uy*w*1.6
    l.p([(x0+nx*w,y0+ny*w),(xb+nx*w,yb+ny*w),(x1,y1),(xb-nx*w,yb-ny*w),(x0-nx*w,y0-ny*w)],c[1]);l.p([(x0+nx*w,y0+ny*w),(xb+nx*w,yb+ny*w),(x1,y1),(x0,y0)],c[2]);l.ln([(x0-nx*w*.5,y0-ny*w*.5),(xb-nx*w*.5,yb-ny*w*.5)],c[0],1)
def B(s,k=1.4):return k*sin(s.t/36*2*pi)
def J(n,**k):return jefe(n,None,**k)
# ================= 1 APRENDIZ: el Espantapajaros de practica
@J('m_apr',col=(120,220,130))
def m_apr(l,s):
    b=B(s);w=3*sin(s.t/36*2*pi+.6)
    cu(l)
    for d in(1,-1):x=CX+d*13;l.p([(x-9,84),(x+8,84),(x+7,108),(x-7,108)],SAC[1 if d<0 else 2]);l.r(x-6,97,x+6,99,SAC[3]);[l.ln([(x-6+i*3,104),(x-9+i*4,110)],ORO[i%2],2) for i in range(5)];bota(l,x+1,VE,CRM,CRM)
    # palo de los brazos y mangas de costal
    l.r(CX-60,52+b,CX+58,58+b,MAD[1]);l.r(CX-60,52+b,CX+58,53+b,MAD[0]);l.r(CX-60,57+b,CX+58,58+b,MAD[2])
    for d in(1,-1):
        c=SAC[1 if d<0 else 2];l.p([(CX+d*18,42+b),(CX+d*46,47+b),(CX+d*47,66+b),(CX+d*18,68+b)],c);l.p([(CX+d*18,60+b),(CX+d*47,60+b),(CX+d*47,66+b),(CX+d*18,68+b)],SAC[2 if d<0 else 3]);[l.ln([(CX+d*46,49+i*4+b),(CX+d*(52+i%2*3),47+i*5+b)],ORO[i%2],2) for i in range(5)]
    puno(l,CX+59,60+b,CRM,VE)
    # cuerpo de costal con el chaleco
    l.p([(CX-24,42+b),(CX+23,42+b),(CX+27,84),(CX+20,92),(CX-21,92),(CX-28,84)],SAC[1]);l.p([(CX-9,42+b),(CX+8,42+b),(CX+6,92),(CX-7,92)],CRM[1]);l.r(CX+2,46+b,CX+7,92,CRM[2])
    l.p([(CX-24,42+b),(CX-10,42+b),(CX-7,92),(CX-24,92),(CX-28,82)],VE[1]);l.p([(CX-24,42+b),(CX-19,42+b),(CX-21,92),(CX-24,92),(CX-28,82)],VE[0]);l.p([(CX+9,42+b),(CX+23,42+b),(CX+27,82),(CX+23,92),(CX+6,92)],VE[2]);l.r(CX-27,74,CX+26,80,CUE[2]);l.r(CX-27,74,CX+4,75,CUE[1]);l.r(CX-6,72,CX+5,82,ORO[1]);l.r(CX-3,75,CX+2,79,CUE[3]);l.r(CX-20,83,CX-12,90,VE[2]);l.r(CX+13,83,CX+21,90,VE[3])
    ca(l,43,84,1.18)
    # cabeza de costal
    l.e(CX-1,18+b,27,25,SAC[2]);l.e(CX-3,16+b,24.5,23,SAC[1]);l.e(CX-13,9+b,9,8,SAC[0]);[l.r(CX+q,30+b+abs(q)%3,CX+q,31+b+abs(q)%3,SAC[3]) for q in(-20,-17,16,19)]
    ojosG(l,CX-19,CX+4,12+b,s.o,13,9);bocaG(l,CX-15,28+b,CX+12,s.m,6,5,14,NG);[l.ln([(CX-18+i*6,26+b),(CX-17+i*6,36+b)],SAC[3]) for i in(0,6)]
    # gorra con liston
    l.p([(CX-29,6+b),(CX-25,-9+b),(CX-12,-17+b),(CX+9,-17+b),(CX+22,-9+b),(CX+27,6+b)],CUE[2]);l.p([(CX-29,6+b),(CX-25,-9+b),(CX-12,-17+b),(CX+2,-17+b),(CX-14,-8+b),(CX-19,6+b)],CUE[1]);l.p([(CX-31,1+b),(CX+28,1+b),(CX+29,9+b),(CX-32,9+b)],VE[1]);l.r(CX-31,1+b,CX+5,2+b,VE[0]);l.p([(CX+16,1+b),(CX+28,1+b),(CX+29,9+b),(CX+16,9+b)],VE[2]);l.r(CX-6,1+b,CX+4,9+b,CRM[1]);l.p([(CX+26,4+b),(CX+40,10+b+w),(CX+46,24+b+w),(CX+36,21+b+w),(CX+26,10+b)],VE[1]);l.p([(CX+36,12+b+w),(CX+46,24+b+w),(CX+36,21+b+w)],VE[2])
    ca(l,38,80,.86)
    # bufanda
    l.p([(CX-25,38+b),(CX+24,38+b),(CX+26,50+b),(CX-26,50+b)],NAR[1]);l.r(CX-25,38+b,CX+10,40+b,NAR[0]);l.p([(CX+8,38+b),(CX+24,38+b),(CX+26,50+b),(CX+8,50+b)],NAR[2]);l.p([(CX-20,46+b),(CX-6,46+b),(CX-8-w,72+b),(CX-22-w,72+b)],NAR[1]);l.p([(CX-20,46+b),(CX-16,46+b),(CX-18-w,72+b),(CX-22-w,72+b)],NAR[0]);l.p([(CX-20.5-w*.7,62+b),(CX-7.3-w*.7,62+b),(CX-7.7-w*.8,66+b),(CX-21-w*.8,66+b)],CRM[1]);[l.r(CX-21+i*4-w,72+b,CX-20+i*4-w,75+b,NAR[2]) for i in range(4)]
    cu(l,.74)
    # espada de madera
    x,y=CX-60,58+b;l.ln([(x+6,y+12),(x-4,y-10)],CUE[2],5);filo(l,x-4,y-10,x-24,y-62,6,SAC);l.p([(x-15,y-8),(x+6,y-16),(x+8,y-11),(x-13,y-3)],VE[1]);puno(l,x,y+2,CRM,VE)
# ================= 2 ARQUERA: el Tronco Cazador
@J('m_arq',col=(110,220,120))
def m_arq(l,s):
    b=B(s);w=2*sin(s.t/36*2*pi+.5);T=MAD
    ca(l,48,86,1.08)
    # cuernos de rama
    for d in(1,-1):
        c=T if d<0 else T[1:]+[T[3]];rama(l,[(CX+d*14,8+b),(CX+d*28,-6+b),(CX+d*40,-10+b),(CX+d*48,-24+b)],4.4,1.6,c);rama(l,[(CX+d*32,-8+b),(CX+d*34,-20+b),(CX+d*30,-28+b)],2.6,1.2,c);[hoja_(l,CX+d*x,y+b,6,HOJ[i%2+(d>0)],a) for i,(x,y,a) in enumerate(((49,-26,-.9),(54,-16,.4),(30,-30,-1.3),(42,-14,1)))]
    cu(l,.68)
    # capa por detras
    l.p([(CX-26,36+b),(CX+26,36+b),(CX+50+w,100),(CX+42,106),(CX+34,99),(CX+22,108),(CX-24,108),(CX-34,99),(CX-42,106),(CX-48+w,100)],HOJ[2]);l.p([(CX-26,36+b),(CX-14,36+b),(CX-30,100),(CX-42,106),(CX-48+w,100)],HOJ[1])
    # piernas de raiz con botas
    for d in(1,-1):x=CX+d*17;l.p([(x-9,86),(x+9,86),(x+7,108),(x-7,108)],T[1 if d<0 else 2]);bota(l,x,CUE,T[2:]+T[2:],HOJ)
    # brazo de atras
    rama(l,[(CX+24,50+b),(CX+44,56+b),(CX+50,76+b)],7,5.5,T[1:]+[T[3]]);puno(l,CX+51,82+b,CUE,HOJ)
    # tronco
    l.p([(CX-24,36+b),(CX+23,36+b),(CX+20,62),(CX+28,94),(CX-29,94),(CX-21,62)],T[1]);l.p([(CX-24,36+b),(CX-14,36+b),(CX-13,62),(CX-19,94),(CX-29,94),(CX-21,62)],T[0]);l.p([(CX+12,36+b),(CX+23,36+b),(CX+20,62),(CX+28,94),(CX+14,94),(CX+10,62)],T[2]);[l.ln([(CX+x,44+b),(CX+x+2,60),(CX+x-1,92)],T[2 if x<8 else 3]) for x in(-10,-2,6,15)]
    l.p([(CX-26,46+b),(CX-19,40+b),(CX+25,82),(CX+20,88)],CUE[3]);l.p([(CX-26,46+b),(CX-24,43+b),(CX+22,85),(CX+20,88)],CUE[2]);l.r(CX-28,82,CX+27,88,CUE[2]);l.r(CX-5,80,CX+4,90,ORO[1])
    ca(l,48,86,1.08)
    # capucha
    l.p([(CX-34,42+b),(CX-31,14+b),(CX-18,-6+b),(CX+3,-24+b),(CX+20,-4+b),(CX+30,14+b),(CX+33,42+b),(CX+18,48+b),(CX-19,48+b)],HOJ[1]);l.p([(CX-34,42+b),(CX-31,14+b),(CX-18,-6+b),(CX+3,-24+b),(CX-10,0+b),(CX-24,16+b),(CX-24,46+b)],HOJ[0]);l.p([(CX+3,-24+b),(CX+20,-4+b),(CX+30,14+b),(CX+33,42+b),(CX+22,47+b),(CX+21,14+b),(CX+8,-4+b)],HOJ[2])
    [hoja_(l,CX+x,y+b,6,HOJ[c],a) for x,y,a,c in((-32,40,1.7,2),(-24,47,1.3,1),(-13,49,1.6,2),(1,50,1.5,1),(13,49,1.7,2),(24,47,1.8,3),(31,41,1.4,2))]
    l.e(CX-1,22+b,22,23,(20,30,22));l.e(CX-1,27+b,18,17,T[2]);l.e(CX-4,25+b,14,14,T[1]);ojosG(l,CX-19,CX+4,12+b,s.o,13,10);l.p([(CX-3,22+b),(CX+1,22+b),(CX+3,30+b),(CX-6,30+b)],T[0]);bocaG(l,CX-13,33+b,CX+11,s.m,5,5,12,NG)
    # pluma amarilla
    l.p([(CX+22,2+b),(CX+36,-22+b),(CX+42,-20+b),(CX+38,2+b),(CX+28,10+b)],ORO[1]);l.p([(CX+36,2+b),(CX+42,-20+b),(CX+38,2+b),(CX+28,10+b)],ORO[2]);l.ln([(CX+24,8+b),(CX+38,-18+b)],ORO[0])
    cu(l,.7,-13)
    # brazo con el arco y la flecha
    rama(l,[(CX-24,52+b),(CX-40,60+b),(CX-54,56+b)],7,5.5,T);l.rr(CX-46,52+b,CX-39,67+b,CUE[1]);l.p([(CX-42,48+b),(CX-37,54+b),(CX-42,60+b),(CX-48,54+b)],MEN[1]);l.p([(CX-42,48+b),(CX-42,60+b),(CX-48,54+b)],MEN[0])
    x,y=CX-60,58+b;l.ln([(x+12,y-46),(x+22,y),(x+12,y+46)],CRM[1]);Q=curva([(x+12,y-46),(x-6,y-34),(x-8,y-14),(x-4,y),(x-8,y+14),(x-6,y+34),(x+12,y+46)],30);[l.e(qx,qy,3.4,3.4,HOJ[1 if i<16 else 2]) for i,(qx,qy) in enumerate(Q)];[l.px(qx-1.5,qy-1,HOJ[0]) for qx,qy in Q];l.r(x-8,y-7,x-1,y+7,CUE[2]);l.r(x-18,y-1,x+24,y+1,MAD[0]);l.p([(x-30,y),(x-18,y-6),(x-18,y+6)],GR[0]);l.p([(x-30,y),(x-18,y),(x-18,y+6)],GR[1]);puno(l,x+2,y+1,CUE)
# ================= 3 HERRERA: el Horno Martillo
FU=((214,60,26),(255,150,40),(255,236,140))
@J('m_her',col=(255,160,60))
def m_her(l,s):
    b=B(s);t=s.t*2*pi/36
    ca(l,46,74,.86,8)
    # chimeneas
    for i,(x,h) in enumerate(((CX+24,-30),(CX+39,-14))):l.r(x-6,h+b,x+6,46,GR[2+i]);l.r(x-6,h+b,x-4,46,GR[1+i]);l.r(x-8,h-3+b,x+8,h+3+b,GR[1+i]);k=(s.t/36+i*.5)%1;l.e(x+3*sin(t+i),h-8-14*k+b,5*(1-k)+1,4*(1-k)+1,(196,196,206))
    cu(l,.66)
    for d in(1,-1):x=CX+d*20;l.r(x-10,88,x+9,108,GR[2 if d<0 else 3]);l.r(x-10,88,x-7,108,GR[1 if d<0 else 2]);bota(l,x+1,GR[1:]+[GR[3]],GR[2:]+GR[2:],NAR,z=1,punta=GR)
    # brazo de atras
    l.p([(CX+30,46+b),(CX+52,50+b),(CX+58,76+b),(CX+44,80+b),(CX+32,64+b)],GR[2]);l.e(CX+38,50+b,12,11,GR[2]);l.e(CX+36,47+b,8,6,GR[1]);puno(l,CX+53,86+b,NAR,CUE,1.2)
    # cuerpo: caldera con mandil
    l.p([(CX-34,42+b),(CX+32,42+b),(CX+40,60+b),(CX+36,94),(CX-37,94),(CX-42,60+b)],GR[1]);l.p([(CX-34,42+b),(CX-24,42+b),(CX-30,60+b),(CX-28,94),(CX-37,94),(CX-42,60+b)],GR[0]);l.p([(CX+22,42+b),(CX+32,42+b),(CX+40,60+b),(CX+36,94),(CX+24,94),(CX+28,60+b)],GR[2])
    l.p([(CX-16,42+b),(CX+14,42+b),(CX+19,56+b),(CX+27,60+b),(CX+29,100),(CX-30,100),(CX-29,60+b),(CX-21,56+b)],CUE[1]);l.p([(CX-16,42+b),(CX-10,42+b),(CX-15,58+b),(CX-23,62+b),(CX-23,100),(CX-30,100),(CX-29,60+b),(CX-21,56+b)],CUE[0]);l.p([(CX+20,58+b),(CX+27,60+b),(CX+29,100),(CX+21,100)],CUE[2]);l.r(CX-38,60+b,CX+37,64+b,CUE[2])
    l.rr(CX-19,68+b,CX+17,93,(40,20,18));[llama(l,CX-13+i*9,92,11,17+4*sin(t*2+i*1.9),t+i,FU) for i in range(4)];[l.r(CX-13+i*8,68+b,CX-11+i*8,93,GR[3]) for i in range(4)];[l.r(x0,y0,x1,y1,GR[2]) for x0,y0,x1,y1 in((CX-20,67+b,CX+18,69+b),(CX-20,92,CX+18,94))]
    l.q=(.7,CX,125,CX+4,146)
    # insignia
    l.p([(CX+21,40+b),(CX+31,40+b),(CX+28,52+b),(CX+24,52+b)],RJ[1]);l.p([(CX+26,40+b),(CX+31,40+b),(CX+28,52+b),(CX+26,52+b)],(64,104,224));l.e(CX+26,57+b,7,7,ORO[2]);l.e(CX+25,56+b,6,6,ORO[1]);estr(l,CX+25.5,56.5+b,4.6,ORO[0])
    ca(l,44,83,1.14)
    # careta
    l.p([(CX-30,-10+b),(CX+28,-10+b),(CX+32,8+b),(CX+26,30+b),(CX+12,44+b),(CX-14,44+b),(CX-28,30+b),(CX-34,8+b)],GR[1]);l.p([(CX-30,-10+b),(CX-18,-10+b),(CX-24,8+b),(CX-18,32+b),(CX-8,44+b),(CX-14,44+b),(CX-28,30+b),(CX-34,8+b)],GR[0]);l.p([(CX+18,-10+b),(CX+28,-10+b),(CX+32,8+b),(CX+26,30+b),(CX+12,44+b),(CX+18,28+b),(CX+22,8+b)],GR[2]);l.r(CX-30,-12+b,CX+28,-7+b,GR[2]);l.r(CX-30,-12+b,CX+6,-11+b,GR[1])
    l.rr(CX-25,-2+b,CX+22,18+b,(24,20,28))
    ojosG(l,CX-20,CX+4,2+b,s.o,14,8,1,(24,20,28),[(150,50,20),(255,140,40),(255,214,90),(255,240,180)])
    [l.r(CX-16+i*7,24+b,CX-13+i*7,37+b-abs(i-2)*2+4*s.m,(255,140,40) if s.m>.3 else (34,28,40)) for i in range(5)];[l.e(CX+x,y+b,2,2,GR[3]) for x,y in((-29,20),(27,20))]
    cu(l,.72)
    # brazo con martillo
    l.e(CX-38,50+b,13,12,GR[1]);l.e(CX-41,47+b,8,7,GR[0]);l.p([(CX-48,54+b),(CX-34,58+b),(CX-44,78+b),(CX-60,72+b)],GR[1]);x,y=CX-56,76+b;l.ln([(x+13,y+26),(x-13,y-42)],MAD[2],8);l.ln([(x+11,y+26),(x-15,y-42)],MAD[1],4)
    ux,uy=.36,.93;P=lambda a,c:(x-15+a*uy*1+c*ux*-1,y-46-a*ux+c*uy*-1);l.p([P(-24,-13),P(20,-13),P(20,13),P(-24,13)],GR[1]);l.p([P(-24,5),P(20,5),P(20,13),P(-24,13)],GR[0]);l.p([P(-24,-13),P(20,-13),P(20,-8),P(-24,-8)],GR[2]);l.p([P(-29,-15),P(-23,-15),P(-23,15),P(-29,15)],BLA[2]);l.p([P(-6,-14),P(2,-14),P(2,14),P(-6,14)],NAR[1]);puno(l,x,y,NAR,CUE,1.25)
# ================= 4 HECHICERA: el Sombrero Hambriento
@J('m_mag',vuela=6,col=(120,240,255))
def m_mag(l,s):
    b=B(s);t=s.t*2*pi/36;w=3*sin(t)
    cu(l,.66)
    # zapatos colgando
    for d in(1,-1):x=CX+d*12;l.r(x-4,92,x+4,106,MOR[2 if d<0 else 3]);l.r(x-6,102,x+6,106,ORO[1]);l.p([(x-6,106),(x+6,106),(x+7,117),(x-14,117),(x-22,111),(x-23,104),(x-17,109),(x-7,111)],MOR[1 if d<0 else 2]);l.r(x-14,116,x+7,118,MOR[3]);l.e(x-23,103,2.4,2.4,CI2[1])
    # tunica deshilachada
    l.p([(CX-26,48+b),(CX+25,48+b),(CX+42+w*.6,98),(CX+33,92),(CX+26,103),(CX+14,95),(CX+3,105),(CX-8,95),(CX-19,104),(CX-28,93),(CX-42+w*.6,99)],MOR[1]);l.p([(CX-26,48+b),(CX-14,48+b),(CX-26,94),(CX-42+w*.6,99)],MOR[0]);l.p([(CX+13,48+b),(CX+25,48+b),(CX+42+w*.6,98),(CX+33,92),(CX+26,100)],MOR[2]);l.p([(CX-8,60+b),(CX+7,60+b),(CX+10,97),(CX+3,105),(CX-8,95),(CX-11,97)],LIL[1]);l.r(CX-34,74,CX+33,79,ORO[1]);l.r(CX+12,74,CX+33,79,ORO[2]);l.r(CX-34,74,CX,75,ORO[0]);[l.r(CX-2,y,CX+1,y+3,CI2[1]) for y in(84,92)]
    ca(l,66,96,1.04)
    # cara en la sombra, bajo el ala
    l.p([(CX-36,28+b),(CX+34,28+b),(CX+31,52+b),(CX+18,66+b+3*s.m),(CX-20,66+b+3*s.m),(CX-33,52+b)],(30,16,54));ojosG(l,CX-26,CX+6,31+b,s.o,18,10,0,(30,16,54));bocaG(l,CX-26,46+b,CX+24,max(s.m,.45),8,6,20,(12,6,24),(224,60,130))
    cu(l,.66)
    # amuleto
    [l.ln([(CX-1+d*15,64+b),(CX-1,76+b)],ORO[1],2) for d in(-1,1)];l.p([(CX-1,72+b),(CX+8,81+b),(CX-1,93+b),(CX-10,81+b)],CI2[1]);l.p([(CX-1,72+b),(CX-1,93+b),(CX-10,81+b)],CI2[0]);l.p([(CX+3,84+b),(CX+8,81+b),(CX-1,93+b)],CI2[2])
    ca(l,66,96,1.04)
    # sombrero
    l.p([(CX-32,22+b),(CX-22,-2+b),(CX-10,-18+b),(CX+6,-26+b),(CX+26+w,-27+b),(CX+40+w,-17+b),(CX+42+w,-8+b),(CX+31+w*.7,-14+b),(CX+20,-13+b),(CX+24,0+b),(CX+31,22+b)],MOR[1]);l.p([(CX-32,22+b),(CX-22,-2+b),(CX-10,-18+b),(CX+6,-26+b),(CX+16,-26+b),(CX-2,-14+b),(CX-14,2+b),(CX-18,22+b)],MOR[0]);l.p([(CX+20,-13+b),(CX+24,0+b),(CX+31,22+b),(CX+16,22+b),(CX+12,-4+b)],MOR[2]);[estr(l,CX+x,y+b,r,ORO[0],k=.4) for x,y,r in((-10,-2,4),(12,-17,3),(8,2,3),(-20,8,2.6))]
    l.p([(CX-33,12+b),(CX+29,12+b),(CX+32,24+b),(CX-34,24+b)],CI2[1]);l.p([(CX+14,12+b),(CX+29,12+b),(CX+32,24+b),(CX+15,24+b)],CI2[2]);l.r(CX-32,12+b,CX-4,13+b,CI2[0]);l.r(CX-8,10+b,CX+7,25+b,ORO[1]);l.r(CX-8,10+b,CX+4,11+b,ORO[0]);l.r(CX-4,14+b,CX+3,21+b,MOR[2])
    l.e(CX-1,28+b,58,8,MOR[2]);l.e(CX-3,26+b,56,6.4,MOR[1]);l.e(CX-12,24+b,40,3,MOR[0]);l.p([(CX-33,17+b),(CX+31,17+b),(CX+32,25+b),(CX-34,25+b)],CI2[1]);l.p([(CX+14,17+b),(CX+31,17+b),(CX+32,25+b),(CX+15,25+b)],CI2[2]);l.r(CX-8,15+b,CX+7,27+b,ORO[1]);l.r(CX-4,17+b,CX+3,23+b,MOR[2])
    cu(l,.8)
    # guantes que flotan y cetro
    puno(l,CX+56,66+b-w,LIL,MOR,1.15);l.e(CX+57,68+b-w,3,3,CI2[1]);x,y=CX-60,66+b+w;l.ln([(x+12,y+30),(x-10,y-32)],MOR[2],5);l.ln([(x+11,y+30),(x-11,y-32)],MOR[0],2);l.p([(x-22,y-30),(x-10,y-36),(x+1,y-34),(x-6,y-24)],ORO[1]);l.e(x-13,y-44,12,12,CI2[2]);l.e(x-14,y-45,10.6,10.6,CI2[1]);l.e(x-17,y-49,4.6,4.2,BL);[estr(l,x-13+cos(t+i*2.1)*20,y-44+sin(t+i*2.1)*17,3,CI2[0],k=.35,n=4) for i in range(3)];puno(l,x,y,LIL,MOR,1.15)
# ================= 5 ROCKERA: el Amplificador
@J('m_rock',col=(255,90,140))
def m_rock(l,s):
    b=B(s);t=s.t*2*pi/36;bb=1.4*abs(sin(t*2))
    cu(l,.68)
    for d in(1,-1):x=CX+d*17;l.p([(x-10,86),(x+9,86),(x+8,108),(x-8,108)],NEG[2 if d<0 else 3]);bota(l,x+1,NEG[1:]+[NEG[3]],BLA,RS);[l.ln([(x-4,107+i*3),(x+2,109+i*3)],BLA[1]) for i in range(2)]
    # brazo de atras
    l.p([(CX+22,48+b),(CX+42,52+b),(CX+54,74+b),(CX+42,82+b),(CX+24,66+b)],NEG[2]);l.ln([(CX+36,56+b),(CX+48,76+b)],NEG[1],2);puno(l,CX+52,84+b,NEG[1:]+[NEG[3]],RS,1.1)
    # chamarra
    l.p([(CX-32,46+b),(CX+30,46+b),(CX+33,92),(CX-34,92)],NEG[1]);l.p([(CX-32,46+b),(CX-23,46+b),(CX-26,92),(CX-34,92)],NEG[0]);l.p([(CX+18,46+b),(CX+30,46+b),(CX+33,92),(CX+20,92)],NEG[2]);l.p([(CX-13,46+b),(CX+11,46+b),(CX-1,76)],CRM[1]);[l.p([(CX-1+d*12,44+b),(CX-1+d*27,46+b),(CX-1+d*20,62+b),(CX-1+d*3,78)],NEG[0 if d<0 else 1]) for d in(-1,1)];l.r(CX-2,76,CX,92,GR[0]);l.r(CX-28,86,CX+28,91,NEG[3]);[l.r(CX-26+i*8,87,CX-23+i*8,90,GR[0]) for i in range(7)];estr(l,CX-24,70,5,RS[1]);l.e(CX+22,72,4,4,RS[1])
    [l.p([(CX+d*(26+i*6)-3,46+b+i*2),(CX+d*(29+i*7),36+b+i*2),(CX+d*(26+i*6)+3,46+b+i*2)],GR[0]) for d in(-1,1) for i in range(3)]
    ca(l,50,85,1.1)
    # cabeza: el amplificador
    AM=R4('b49a86','8a6e5e','624a42','42302e');l.p([(CX+33,-4+b),(CX+41,-9+b),(CX+41,42+b),(CX+33,49+b)],AM[3]);l.rr(CX-36,-5+b,CX+34,50+b,AM[1]);l.r(CX-35,-5+b,CX+33,-3+b,AM[0]);l.r(CX-36,-3+b,CX-34,48+b,AM[0]);l.r(CX+31,-2+b,CX+34,48+b,AM[2]);l.rr(CX-31,0+b,CX+29,47+b,NEG[2])
    ojosG(l,CX-26,CX+7,3+b,s.o,18,11,1,NEG[3]);r=bb;l.e(CX-1,32+b,27+r,15.5+r*.5,GR[1]);l.e(CX-1,32+b,24+r,13+r*.5,NEG[3]);bocaG(l,CX-19,25+b,CX+17,max(.35,s.m),6,6,17,(70,12,40),RS[1]);[l.e(CX+x,y+b,2,2,ORO[1]) for x,y in((-28,19),(26,19),(-28,44),(26,44))]
    # gorro de picos
    [l.p([(CX-26+i*10,-14+b+abs(i-2.5)*2),(CX-22+i*10+(i-2.5)*1.5,-34+b+abs(i-2.5)*4),(CX-17+i*10,-14+b+abs(i-2.5)*2)],GR[0 if i<3 else 1]) for i in range(6)]
    l.p([(CX-35,-2+b),(CX-31,-14+b),(CX-16,-22+b),(CX+13,-22+b),(CX+28,-14+b),(CX+33,-2+b)],NEG[2]);l.p([(CX-35,-2+b),(CX-31,-14+b),(CX-16,-22+b),(CX+2,-22+b),(CX-17,-13+b),(CX-23,-2+b)],NEG[0]);l.r(CX-38,-7+b,CX+36,0+b,RS[1]);l.r(CX-38,-7+b,CX+6,-6+b,RS[0]);l.r(CX+22,-7+b,CX+36,0+b,RS[2])
    # audifonos
    for d in(1,-1):x=CX-1+d*39;l.rr(x-7,6+b,x+7,34+b,NEG[1]);l.rr(x-5+(2 if d<0 else -2)*0,10+b,x+5,30+b,RS[1 if d<0 else 2]);l.r(x-4,11+b,x-2,28+b,RS[0 if d<0 else 1])
    cu(l,.72)
    # guitarra al frente
    x,y=CX-30,82+b;l.ln([(x+4,y-4),(x-34,y-62)],MAD[1],6);l.ln([(x+2,y-5),(x-36,y-62)],MAD[0],2);l.p([(x-30,y-58),(x-38,y-54),(x-48,y-72),(x-38,y-78)],NEG[2]);[l.e(x-47+i*4,y-64-i*4,1.8,1.8,GR[0]) for i in range(3)];l.p([(x-10,y-16),(x+6,y-22),(x+14,y-10),(x+26,y-10),(x+34,y+10),(x+18,y+26),(x+2,y+22),(x-8,y+8),(x-18,y+2)],RS[1]);l.p([(x-10,y-16),(x+6,y-22),(x+10,y-16),(x-4,y-8),(x-6,y+6),(x-18,y+2)],RS[0]);l.p([(x+26,y-10),(x+34,y+10),(x+18,y+26),(x+14,y+20),(x+24,y+6)],RS[2]);l.e(x+7,y+1,6,6,NEG[3]);[l.ln([(x-34+i*2,y-62+i),(x+16+i*2,y+13+i)],BLA[1]) for i in(0,1)]
    l.p([(CX-32,50+b),(CX-46,54+b),(CX-58,60+b),(CX-54,72+b),(CX-34,66+b)],NEG[1]);l.ln([(CX-34,52+b),(CX-54,60+b)],NEG[0],2);puno(l,CX-56,52+b+4,NEG[1:]+[NEG[3]],None,1.05)
# ================= 6 COSMICA: el Pulponauta
PU=R4('ff9ce0','e054b4','a83490','6c1c64')
@J('m_cos',col=(150,130,255))
def m_cos(l,s):
    b=B(s);t=s.t*2*pi/36;w=lambda i:4*sin(t+i)
    cu(l,.74)
    cu(l,.74,11)
    tent(l,[(CX+16,78+b),(CX+42,84),(CX+60,72+w(1)),(CX+54,52+w(1))],7,3.5,PU,PU[0]);l.rr(CX+44,34+w(1),CX+64,54+w(1),BLA[1]);l.r(CX+58,38+w(1),CX+64,53+w(1),BLA[2]);l.r(CX+44,49+w(1),CX+64,55+w(1),MOR[0]);[l.rr(CX+45+i*7,26+w(1),CX+50+i*7,38+w(1),BLA[1 if i<2 else 2]) for i in range(3)];l.e(CX+54,43+w(1),5,4,RS[1]);l.ln([(CX+46,46+w(1)),(CX+62,40+w(1))],ORO[1],1)
    cu(l,.74)
    for d in(1,-1):tent(l,[(CX+d*8,82),(CX+d*24,92),(CX+d*24,108)],8,6,PU if d<0 else PU[1:]+[PU[3]]);bota(l,CX+d*25,BLA,MOR,MOR);l.r(CX+d*25-9,117,CX+d*25-5,119,CI2[1])
    tent(l,[(CX+4,84),(CX+4,104),(CX+16,118),(CX+44,120+w(2)*.4)],6,2.4,PU[1:]+[PU[3]],PU[0]);tent(l,[(CX-6,84),(CX-4,106),(CX-18,120),(CX-52,116+w(3)*.6)],6.4,2.2,PU,PU[0])
    # traje
    l.p([(CX-28,52+b),(CX+27,52+b),(CX+31,82),(CX+20,94),(CX-21,94),(CX-32,82)],BLA[1]);l.p([(CX-28,52+b),(CX-19,52+b),(CX-22,94),(CX-32,82)],BLA[0]);l.p([(CX+16,52+b),(CX+27,52+b),(CX+31,82),(CX+20,94),(CX+15,94)],BLA[2]);l.rr(CX-17,67+b,CX+15,86,LIL[1]);l.r(CX-13,70+b,CX,79,CI2[1]);l.r(CX-13,70+b,CX-9,72+b,CI2[0]);[l.r(CX+5+i%2*5,70+b+i//2*5,CX+7+i%2*5,72+b+i//2*5,RS[1]) for i in range(4)];l.r(CX-13,81,CX+4,83,ORO[1])
    ca(l,56,88,1.06)
    # casco con pulpo adentro
    l.e(CX-1,20+b,40,37,BLA[2]);l.e(CX-3,18+b,37.5,35,BLA[1]);l.e(CX-14,2+b,18,12,BLA[0]);[l.rr(CX-1+d*40-5,10+b,CX-1+d*40+5,32+b,RS[1 if d<0 else 2]) for d in(-1,1)];l.p([(CX-28,46+b),(CX+27,46+b),(CX+29,56+b),(CX-30,56+b)],MOR[0]);l.r(CX+14,46+b,CX+28,56+b,MOR[1]);l.e(CX-1,20+b,31,28,MOR[3]);l.e(CX-1,20+b,29,26,(38,24,96));[l.px(CX+x,y+b,BL) for x,y in((-20,4),(18,2),(22,20),(-24,22),(6,-4),(-6,-3))]
    l.e(CX-1,22+b,22,19,PU[2]);l.e(CX-3,20+b,20,17.4,PU[1]);l.e(CX-10,11+b,8,5,PU[0]);[l.e(CX+x,y+b,2.4,1.9,PU[2]) for x,y in((8,8),(13,12),(3,6))];ojosG(l,CX-20,CX+4,17+b,s.o,13,10);bocaG(l,CX-11,33+b,CX+9,max(.15,s.m),5,5,12,NG)
    l.p([(CX-26,8+b),(CX-18,-2+b),(CX-12,-3+b),(CX-23,14+b)],(190,180,250));l.p([(CX-28,18+b),(CX-26,12+b),(CX-24,13+b),(CX-26,20+b)],(190,180,250))
    ca(l,58,94,.8)
    # mono
    for d in(-1,1):l.p([(CX-1,58+b),(CX-1+d*20,48+b),(CX-1+d*21,70+b)],RS[1 if d<0 else 2]);l.p([(CX-1,58+b),(CX-1+d*20,48+b),(CX-1+d*18,54+b)],RS[0 if d<0 else 1])
    l.rr(CX-6,53+b,CX+4,65+b,RS[2]);l.r(CX-5,54+b,CX+1,56+b,RS[1])
    cu(l,.74,-13)
    # tentaculo con el vaso
    tent(l,[(CX-20,76+b),(CX-44,86),(CX-62,74+w(0)),(CX-58,60+w(0))],8,4,PU,PU[0]);x,y=CX-58,40+w(0);l.ln([(x+2,y-18),(x+9,y-36),(x+15,y-38)],RS[1],4);l.p([(x-13,y-14),(x+13,y-14),(x+9,y+22),(x-9,y+22)],MOR[1]);l.p([(x-13,y-14),(x-7,y-14),(x-5,y+22),(x-9,y+22)],MOR[0]);l.p([(x+7,y-14),(x+13,y-14),(x+9,y+22),(x+4,y+22)],MOR[2]);l.rr(x-16,y-21,x+16,y-12,CRM[1]);l.r(x-15,y-13,x+15,y-11,LIL[1]);[l.r(x+q,y+r,x+q+1,y+r+1,BL) for q,r in((-6,0),(4,4),(-2,12),(5,14))];tent(l,[(x-14,y+22),(x,y+10),(x+13,y+6)],4,3,PU,PU[0])
# ================= 7 SAMURAI: el Escarabajo Kabuto
@J('m_sam',col=(255,120,90))
def m_sam(l,s):
    b=B(s);t=s.t*2*pi/36;w=4*sin(t*2)
    cu(l,.8,6)
    # abanicos como alas
    for ox,a0,c in((30,-1.45,1),(12,-1.95,0)):
        X,Y=CX+ox,52+b
        for i in range(7):
            a=a0-.62+i*.2+w*.012;a2=a+.2;r=58;l.p([(X,Y),(X+cos(a)*r,Y+sin(a)*r),(X+cos(a2)*r,Y+sin(a2)*r)],CRM[(i%2)+c]);l.p([(X+cos(a)*r*.62,Y+sin(a)*r*.62),(X+cos(a)*r*.86,Y+sin(a)*r*.86),(X+cos(a2)*r*.86,Y+sin(a2)*r*.86),(X+cos(a2)*r*.62,Y+sin(a2)*r*.62)],RJ[1+c] if 1<i<5 else CRM[(i%2)+c])
    # patas con sandalias
    for i,(x,x2) in enumerate(((CX+44,CX+62),(CX+20,CX+30),(CX-14,CX-20))):
        c=RJ if i==2 else RJ[1:]+[RJ[3]];l.p([(x-7,84),(x+7,84),(x2+5,102),(x2-6,102)],c[1]);l.p([(x-7,84),(x-3,84),(x2-3,102),(x2-6,102)],c[0]);l.r(x2-7,99,x2+6,103,ORO[1]);l.r(x2-4,103,x2+4,112,NEG[1]);l.p([(x2-13,113),(x2+9,113),(x2+11,118),(x2-15,118)],SAC[1]);l.r(x2-13,113,x2+3,114,SAC[0]);l.r(x2-10,118,x2-5,125,SAC[2]);l.r(x2+2,118,x2+7,125,SAC[2]);l.ln([(x2-6,113),(x2-1,108),(x2+4,113)],RJ[1],2)
    # caparazon por placas
    X,Y=CX+20,70+b;l.e(X,Y,52,33,RJ[2]);l.e(X-3,Y-2,49,30.5,RJ[1]);l.e(X-16,Y-16,24,10,RJ[0])
    for i,x in enumerate((X+34,X+16,X-2,X-20)):
        h=33*(1-((x-X)/52)**2)**.5;Q=curva([(x+7,Y-h+1),(x-2,Y-h*.3),(x-2,Y+h*.4),(x+6,Y+h-2)],12);l.ln(Q,RJ[3],3);l.ln([(q[0]-3,q[1]) for q in Q],ORO[1 if i>1 else 2],2)
    l.r(X-52,Y+12,X+50,Y+17,(30,18,40));l.r(X-52,Y+13,X+50,Y+14,ORO[1]);l.p([(X-50,Y+17),(X+50,Y+17),(X+38,Y+30),(X-38,Y+30)],NEG[1]);[l.r(X-36+i*13,Y+18,X-27+i*13,Y+30,RJ[1 if i<4 else 2]) for i in range(6)];[l.r(X-36+i*13,Y+28,X-27+i*13,Y+30,ORO[1]) for i in range(6)]
    ca(l,96,108,1.12,18)
    # cabeza
    hx=CX-34;l.p([(hx-25,50+b),(hx+24,50+b),(hx+22,80+b),(hx+10,94+b),(hx-14,94+b),(hx-24,80+b)],(38,26,38));l.p([(hx-22,74+b),(hx+20,74+b),(hx+12,96+b+5*s.m),(hx-14,96+b+5*s.m)],RJ[1]);l.p([(hx+8,74+b),(hx+20,74+b),(hx+12,96+b+5*s.m),(hx+6,96+b+5*s.m)],RJ[2]);ojosG(l,hx-23,hx+4,61+b,s.o,15,10);bocaG(l,hx-15,80+b,hx+12,s.m,6,5,13,NG)
    [l.p([(hx+d*15,90+b),(hx+d*24,92+b),(hx+d*(12-4*s.m),108+b),(hx+d*13,99+b)],ORO[1 if d<0 else 2]) for d in(-1,1)]
    # kabuto
    l.p([(hx-29,58+b),(hx-26,42+b),(hx-14,32+b),(hx+12,32+b),(hx+25,42+b),(hx+28,58+b)],RJ[1]);l.p([(hx-29,58+b),(hx-26,42+b),(hx-14,32+b),(hx,32+b),(hx-14,42+b),(hx-18,58+b)],RJ[0]);l.p([(hx+12,32+b),(hx+25,42+b),(hx+28,58+b),(hx+17,58+b),(hx+16,44+b)],RJ[2]);[l.p([(hx+d*24,54+b),(hx+d*40,62+b),(hx+d*42,74+b),(hx+d*25,70+b)],RJ[1 if d<0 else 2]) for d in(-1,1)];[l.ln([(hx+d*25,69+b),(hx+d*42,73+b)],ORO[1],2) for d in(-1,1)];l.p([(hx-31,56+b),(hx-12,48+b),(hx+10,48+b),(hx+30,56+b),(hx+12,60+b),(hx-14,60+b)],ORO[1]);l.p([(hx-31,56+b),(hx-12,48+b),(hx+2,48+b),(hx-12,55+b)],ORO[0])
    for d in(-1,1):Q=curva([(hx+d*5,46+b),(hx+d*18,36+b),(hx+d*30,24+b),(hx+d*30,8+b)],12);[l.e(x,y,4.6-i*.3,4.6-i*.3,ORO[1 if d<0 else 2]) for i,(x,y) in enumerate(Q)];[l.px(x-1.4,y-1.6,ORO[0]) for x,y in Q[:9]]
    # el cuerno es la katana
    l.ln([(hx-1,48+b),(hx-3,30+b)],RJ[3],9);[l.ln([(hx-5,44-i*5+b),(hx+2,40-i*5+b)],CRM[1],1) for i in range(3)];filo(l,hx-3,26+b,hx-12,-34+b,5,BLA);l.p([(hx-13,30+b),(hx+7,27+b),(hx+8,23+b),(hx-13,25+b)],ORO[1]);l.r(hx-13,25+b,hx,26+b,ORO[0]);l.e(hx-1,50+b,5.6,5.6,ORO[2]);l.e(hx-2,49+b,4,4,ORO[0])
    cu(l,.72,-8)
    # guantelete
    l.p([(hx+2,96+b),(hx+14,92+b),(hx+8,106+b),(hx-4,106+b)],RJ[2]);puno(l,hx-14,111+b*.5,RJ,ORO,1.05)
# ================= 8 GATA NINJA: la Nekomata
@J('m_nin',col=(100,240,180))
def m_nin(l,s):
    b=B(s);t=s.t*2*pi/36;w=4*sin(t)
    cu(l,.8,8)
    # dos colas con kunais
    for P,c,sg in(([(CX+34,92),(CX+66,84),(CX+66,52),(CX+50+w,30),(CX+58+w,8)],AZ[1:]+[AZ[3]],1),([(CX+28,90),(CX+50,74),(CX+44,48),(CX+30-w,24),(CX+34-w,0)],AZ,-1)):
        tent(l,P,7.5,4.4,c);x,y=P[-1];l.ln([(x+4,y+8),(x-3,y-8)],NEG[1],4);l.e(x+6,y+12,4.6,4.6,MEN[1]);l.e(x+6,y+12,2,2,c[2]);l.p([(x-2,y-7),(x-14,y-12),(x-13,y-34),(x+6,y-13)],BLA[1]);l.p([(x-2,y-7),(x-13,y-34),(x+6,y-13)],BLA[2]);l.ln([(x-2,y-8),(x-12,y-31)],BLA[0])
    cu(l,.68,2)
    # cuerpo agazapado
    l.e(CX+20,84,38,32,AZ[2]);l.e(CX+16,81,36,30,AZ[1]);l.e(CX+6,64,18,9,AZ[0]);l.p([(CX-8,54),(CX+4,54),(CX+44,108),(CX+30,112)],MEN[1]);l.p([(CX-8,54),(CX-3,54),(CX+34,110),(CX+30,112)],MEN[0]);l.p([(CX+42,100),(CX+58,104+w*.5),(CX+62,116),(CX+48,113),(CX+38,108)],MEN[2])
    # pata trasera con bota
    l.e(CX+38,98,17,17,AZ[2]);l.e(CX+35,96,14,14,AZ[1]);bota(l,CX+36,AZ[1:]+[AZ[3]],NEG[1:]+NEG[1:],MEN)
    # patas delanteras con garras
    for x,c in((CX+2,AZ[1:]+[AZ[3]]),(CX-28,AZ)):
        l.p([(x-9,74),(x+9,74),(x+8,114),(x-9,114)],c[1]);l.r(x-9,76,x-6,112,c[0]);l.r(x-10,104,x+9,110,MEN[1]);l.r(x-10,104,x,105,MEN[0]);l.e(x-3,118,14,8,c[1]);l.e(x-7,115,7,3,c[0]);[l.p([(x-16+i*7,119),(x-11+i*7,119),(x-15+i*7,127)],BL) for i in range(4)]
    # pecho cruzado
    l.p([(CX-40,58+b),(CX+8,58+b),(CX+2,84),(CX-32,84)],AZ[1]);l.p([(CX-40,58+b),(CX-32,58+b),(CX+2,84),(CX-14,84)],AZ[0]);l.p([(CX+8,58+b),(CX-2,58+b),(CX-32,84),(CX-20,84)],AZ[2])
    ca(l,56,92,1.08,6)
    # cabeza
    hx=CX-18
    for d in(1,-1):c=AZ[1 if d<0 else 2];l.p([(hx+d*10,2+b),(hx+d*34,-24+b),(hx+d*35,22+b)],c);l.p([(hx+d*18,2+b),(hx+d*30,-13+b),(hx+d*31,12+b)],ROS[1 if d<0 else 2])
    l.e(hx,30+b,37,30,AZ[2]);l.e(hx-2,28+b,34.6,28,AZ[1]);l.e(hx-14,11+b,15,7,AZ[0]);l.rr(hx-31,19+b,hx+29,37+b,(16,24,36));ojosG(l,hx-27,hx+6,22+b,s.o,20,12,0,(16,24,36));l.p([(hx-33,37+b),(hx+31,37+b),(hx+22,56+b+3*s.m),(hx-24,56+b+3*s.m)],MEN[1]);l.p([(hx-33,37+b),(hx-10,37+b),(hx-22,56+b),(hx-24,56+b)],MEN[0]);l.p([(hx+15,37+b),(hx+31,37+b),(hx+22,56+b),(hx+12,56+b)],MEN[2]);bocaG(l,hx-17,41+b,hx+15,max(.2,s.m),7,5,14,NG)
    l.p([(hx-7,-2+b),(hx+5,-2+b),(hx+3,12+b),(hx-1,16+b),(hx-5,12+b)],BLA[1]);l.p([(hx-1,1+b),(hx+2,6+b),(hx-1,12+b),(hx-4,6+b)],AZ[2]);l.r(hx-30,2+b,hx-8,4+b,MEN[1]);l.r(hx+6,2+b,hx+28,4+b,MEN[2])
    ca(l,58,95,.85,2)
    # cascabel
    l.r(hx-24,58+b,hx+22,63+b,RJ[0]);l.r(hx-24,62+b,hx+22,63+b,RJ[1]);l.e(hx-1,71+b,10,10,ORO[2]);l.e(hx-2,70+b,8.8,8.8,ORO[1]);l.e(hx-5,66+b,3.4,2.6,ORO[0]);l.r(hx-10,71+b,hx+8,72+b,ORO[3]);l.r(hx-2,73+b,hx,79+b,ORO[3])
# ================= 9 PIRATA: el Cangrejo Corsario
@J('m_pir',col=(255,200,80))
def m_pir(l,s):
    b=B(s);t=s.t*2*pi/36;w=2.5*sin(t)
    ca(l,100,112,.98)
    # cofre en la espalda
    X=CX+22;l.p([(X-34,20+b),(X+30,20+b),(X+34,72),(X-34,72)],MAD[1]);l.p([(X-36,22+b),(X-32,2+b),(X-18,-8+b),(X+16,-8+b),(X+30,2+b),(X+33,22+b)],MAD[1]);l.p([(X-36,22+b),(X-32,2+b),(X-18,-8+b),(X-6,-8+b),(X-20,4+b),(X-24,22+b)],MAD[0]);l.p([(X+16,-8+b),(X+30,2+b),(X+33,22+b),(X+34,72),(X+22,72),(X+20,4+b)],MAD[2]);l.r(X-36,20+b,X+33,27+b,ORO[1]);l.r(X-36,20+b,X,21+b,ORO[0]);[l.r(X+q,-8+b+abs(q)*.25,X+q+6,72,ORO[1 if q<10 else 2]) for q in(-22,17)];[l.e(X-10+i*7,-9+b-(i%2)*3,4,3.4,ORO[i%2]) for i in range(4)]
    cu(l,.6)
    # patas con botas
    for i,(x,x2) in enumerate(((CX+38,CX+58),(CX+20,CX+31),(CX-22,CX-14))):c=CGR if i==2 else CGR[1:]+[CGR[3]];l.p([(x-6,82),(x+6,82),(x2+5,106),(x2-5,106)],c[1]);l.p([(x-6,82),(x-3,82),(x2-2,106),(x2-5,106)],c[0]);bota(l,x2,CUE[1:]+[CUE[3]],NEG[1:]+NEG[1:],RJ);l.r(x2-10,115,x2-6,119,ORO[1])
    cu(l,.84,4)
    # garra de garfio atras
    tent(l,[(CX+34,66),(CX+54,62+b),(CX+58,50+w)],7,6,CGR[1:]+[CGR[3]]);x,y=CX+59,42+w;l.rr(x-8,y-2,x+8,y+12,RJ[1]);l.r(x-9,y-4,x+9,y,ORO[1]);Q=curva([(x,y-5),(x+1,y-14),(x+13,y-22),(x+10,y-38),(x-5,y-40),(x-11,y-29)],24);[l.e(px,py,3.6-(i/24)*1.8,3.6-(i/24)*1.8,GR[1]) for i,(px,py) in enumerate(Q)];[l.px(px-1,py-1.4,GR[0]) for px,py in Q[:20]]
    ca(l,100,112,1.04)
    # cuerpo con casaca
    l.e(CX-4,66+b,46,30,CGR[2]);l.e(CX-7,64+b,43,27.6,CGR[1]);l.e(CX-22,50+b,18,8,CGR[0])
    l.p([(CX-42,76+b),(CX+34,76+b),(CX+28,100),(CX-34,100)],RJ[1]);l.p([(CX-42,76+b),(CX-30,76+b),(CX-26,100),(CX-34,100)],RJ[0]);l.p([(CX+20,76+b),(CX+34,76+b),(CX+28,100),(CX+16,100)],RJ[2]);l.p([(CX-14,76+b),(CX+6,76+b),(CX+3,100),(CX-11,100)],CRM[1]);l.r(CX-40,88,CX+32,94,CUE[3]);l.r(CX-10,86,CX+2,96,ORO[1]);l.r(CX-7,89,CX-1,93,CUE[3]);[l.e(CX+q,82+b,2.4,2.4,ORO[1]) for q in(-24,-19,11,16)];[l.p([(CX-4+d*28,72+b),(CX-4+d*44,72+b),(CX-4+d*42,80+b),(CX-4+d*28,80+b)],ORO[1 if d<0 else 2]) for d in(-1,1)]
    # cara: un ojo con parche
    ojosG(l,CX-34,None,49+b,s.o,17,10)
    l.ln([(CX-40,40+b),(CX+34,62+b)],NEG[3],3);l.e(CX+13,55+b,12,10,NEG[2]);l.e(CX+10,52+b,8,5.6,NEG[1]);bocaG(l,CX-26,66+b,CX+16,max(.12,s.m),8,7,18,NG)
    # sombrero
    hy=32+b;l.p([(CX-54,hy+8),(CX-44,hy-10),(CX-22,hy-26),(CX-6,hy-36),(CX+12,hy-26),(CX+34,hy-10),(CX+44,hy+8),(CX+22,hy+14),(CX-6,hy+9),(CX-34,hy+14)],AZP[1]);l.p([(CX-54,hy+8),(CX-44,hy-10),(CX-22,hy-26),(CX-6,hy-36),(CX-6,hy-30),(CX-30,hy-10),(CX-40,hy+10)],AZP[0]);l.p([(CX+12,hy-26),(CX+34,hy-10),(CX+44,hy+8),(CX+28,hy+12),(CX+24,hy-6)],AZP[2]);l.ln([(CX-54,hy+8),(CX-34,hy+13),(CX-6,hy+8),(CX+22,hy+13),(CX+44,hy+8)],ORO[1],3)
    l.e(CX-6,hy-12,10,9,CRM[1]);l.r(CX-11,hy-6,CX-1,hy+1,CRM[1]);[l.e(CX-6+d*4,hy-12,2.6,3,NEG[3]) for d in(-1,1)];[l.r(CX-9+i*3,hy-3,CX-9+i*3,hy+1,NEG[3]) for i in range(3)]
    cu(l,.84,-4)
    # pinza con sable
    tent(l,[(CX-36,72+b),(CX-54,76+b),(CX-60,66+b)],7,6.4,CGR);x,y=CX-60,56+b;l.ln([(x+3,y+6),(x-4,y-12)],MAD[3],5);Q=curva([(x-6,y-14),(x-16,y-34),(x-17,y-52),(x-8,y-70)],14);l.p([(q[0]+6-i*.42,q[1]) for i,q in enumerate(Q)]+[(q[0]-6+i*.3,q[1]) for i,q in reversed(list(enumerate(Q)))],BLA[1]);l.p([(q[0]+6-i*.42,q[1]) for i,q in enumerate(Q)]+[(q[0]+1,q[1]) for q in Q[::-1]],BLA[2]);l.ln([(q[0]-3+i*.1,q[1]) for i,q in enumerate(Q[:-1])],BLA[0]);l.p([(x-16,y-10),(x+6,y-18),(x+8,y-13),(x-14,y-5)],ORO[1]);l.e(x-3,y+4,14,12,CGR[2]);l.e(x-4,y+3,12.6,10.8,CGR[1]);l.e(x-8,y-2,6,3.6,CGR[0]);l.p([(x-16,y+3),(x-2,y+2),(x-15,y+8)],CGR[3])
# ================= 10 PASTELERA: el Pastel Furioso
@J('m_pas',col=(255,170,200))
def m_pas(l,s):
    b=B(s);t=s.t*2*pi/36;w=2.5*sin(t);CK=R4('ffd98a','e8a850','bc7830','845020')
    cu(l,.66)
    for d in(1,-1):x=CX+d*22;l.r(x-6,98,x+6,110,PAN[1 if d<0 else 2]);l.rr(x-15,109,x+8,121,ROS[1 if d<0 else 2]);l.r(x-13,109,x-2,110,ROS[0]);l.r(x-15,120,x+8,125,PAN[2]);l.r(x-11,111,x+1,113,NEG[1]);l.e(x+2,116,3,3,RJ[1])
    # brazo de atras con la galleta de escudo
    tent(l,[(CX+34,66),(CX+50,70+b),(CX+56,76+b)],7,6,PAN[1:]+[PAN[3]]);x,y=CX+58,72+w;l.p([(x+cos(i*pi/3+.3)*21,y+sin(i*pi/3+.3)*21) for i in range(6)],CK[2]);l.p([(x-1.6+cos(i*pi/3+.3)*18.6,y-1.6+sin(i*pi/3+.3)*18.6) for i in range(6)],CK[1]);l.e(x-7,y-9,6,4,CK[0]);[l.e(x+q,y+r,2.8,2.6,CUE[3]) for q,r in((-8,2),(5,-8),(8,5),(-1,9),(0,-1))]
    # piso de abajo con mandil
    l.p([(CX-42,66+b),(CX+40,66+b),(CX+42,102),(CX-44,102)],PAN[1]);l.r(CX-43,68+b,CX-36,102,PAN[0]);l.r(CX+30,68+b,CX+41,102,PAN[2]);l.r(CX-43,86,CX+41,90,RJ[1]);l.r(CX+30,86,CX+41,90,RJ[2])
    l.p([(CX-26,66+b),(CX+24,66+b),(CX+29,104),(CX-31,104)],ROS[1]);l.p([(CX-19,72+b),(CX+17,72+b),(CX+21,99),(CX-23,99)],BLA[0]);l.p([(CX+8,72+b),(CX+17,72+b),(CX+21,99),(CX+10,99)],BLA[1]);[l.e(CX-28+i*7,104,4,3,BLA[0 if i<6 else 1]) for i in range(9)];l.r(CX-5,79,CX+3,93,RJ[1]);l.r(CX-8,82,CX+6,90,RJ[1])
    l.r(CX-44,62+b,CX+42,70+b,ROS[1]);l.r(CX+28,62+b,CX+42,70+b,ROS[2])
    for i,h in enumerate((9,5,12,6,4,7,5,11,6,9)):x=CX-40+i*9;c=ROS[1 if i<8 else 2];l.r(x-4,66+b,x+3,70+h+b,c);l.e(x-.5,70+h+b,3.6,3,c)
    l.r(CX-44,62+b,CX+10,63+b,ROS[0])
    ca(l,63,88,1.12)
    # piso de arriba: la cara
    l.p([(CX-33,14+b),(CX+31,14+b),(CX+33,63+b),(CX-35,63+b)],PAN[1]);l.r(CX-34,14+b,CX-28,63+b,PAN[0]);l.r(CX+23,14+b,CX+32,63+b,PAN[2]);ojosG(l,CX-25,CX+6,25+b,s.o,18,12);bocaG(l,CX-22,42+b,CX+20,max(.25,s.m),7,7,18,(70,14,30),RS[0])
    l.rr(CX-36,8+b,CX+34,19+b,BLA[0]);l.r(CX+20,9+b,CX+34,19+b,BLA[1])
    for i,h in enumerate((8,3,5,2,4,2,4,7)):x=CX-31+i*9;c=BLA[0 if i<6 else 1];l.r(x-4,14+b,x+3,18+h+b,c);l.e(x-.5,18+h+b,3.6,3,c)
    # fresas y velas
    for d in(-1,1):x=CX-1+d*29;l.p([(x-6,0+b),(x+6,0+b),(x+3,8+b),(x-3,8+b)],RJ[1 if d<0 else 2]);l.e(x,2+b,6.4,4.6,RJ[1 if d<0 else 2]);l.p([(x-6,-2+b),(x,-6+b),(x+6,-2+b),(x,1+b)],HOJ[1]);l.px(x-3,3+b,ORO[0]);l.px(x+2,4+b,ORO[0])
    # gorro de chef
    l.r(CX-19,-8+b,CX+17,10+b,BLA[1]);l.r(CX-19,-8+b,CX-13,10+b,BLA[0]);l.r(CX+9,-8+b,CX+17,10+b,BLA[2]);[l.e(CX+x,y+b,r,r*.84,BLA[c]) for x,y,r,c in((14,-14,14,2),(-16,-14,14,1),(-1,-19,16,1),(-17,-16,10,0),(-4,-23,10,0),(12,-16,10,1))];l.r(CX-20,2+b,CX+18,10+b,ROS[1]);l.r(CX-20,2+b,CX,3+b,ROS[0]);l.r(CX+9,2+b,CX+18,10+b,ROS[2]);l.e(CX-1,6+b,3,3,RJ[1])
    cu(l,.74)
    # brazo con el rodillo
    tent(l,[(CX-38,72+b),(CX-54,76+b),(CX-60,64+b)],7.4,6.4,PAN);x,y=CX-61,56+b;l.ln([(x+16,y+34),(x-20,y-48)],ROS[2],5);filo(l,x+11,y+22,x-15,y-37,7.4,SAC);l.p([(x-22,y-33),(x-9,y-39),(x-7,y-34),(x-20,y-28)],SAC[1]);[l.e(x+q,y+r,4,4,ROS[1]) for q,r in((16,34),(-20,-48))]
    l.rr(x-11,y-8,x+11,y+9,ROS[1]);l.r(x-9,y-8,x+4,y-7,ROS[0]);l.r(x+7,y-6,x+11,y+8,ROS[2]);l.rr(x-13,y+1,x-3,y+7,ROS[0]);l.ln([(x-4,y-5),(x+4,y+3)],ROS[0]);l.ln([(x+4,y-5),(x-4,y+3)],ROS[0]);l.r(x-6,y+10,x+11,y+14,BLA[0]);l.r(x-6,y+12,x+11,y+12,RJ[1])
if __name__=='__main__':
    z=int(sys.argv[2]) if len(sys.argv)>2 else 3;N=[n for n in J_ if n.startswith('m_')];x0,x1,y0=CX-84,CX+80,62;w,h=(x1-x0)*z,(H-y0)*z;C=5 if z<4 else 2;v=Image.new('RGB',(C*w,-(-len(N)//C)*h),(118,112,150))
    for i,n in enumerate(N):q=cuadro(n,'idle',4).crop((x0,y0,x1,H)).resize((w,h),0);v.paste(q,(i%C*w,i//C*h),q)
    v.save(sys.argv[1])
    if len(sys.argv)>3:[cuadro(n,'idle',4).save(os.path.join(sys.argv[3],n+'.png')) for n in N];print(len(N),v.size)
