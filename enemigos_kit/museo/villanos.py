"""Los 10 jefes de El Museo: villanos chibi (hombres, ojos rojos) con las 6 piezas de su set.  Ver: python3 villanos.py salida.png [zoom] [carpeta]"""
from museo import *
SK1=R4('ffe6cc','fbd0a8','dfa47c','b0744f');SK2=R4('f4c896','d89c66','b07444','80502c');SK3=R4('f0e4f0','dccae0','b49cc0','846a94')
V_={}
FG=dict(v_arq=0,v_cos=.35,v_mag=.4,v_rock=.55)   # cuanto gira el arma de cada quien
def giro(n,s):   # hacia atras, golpe hacia adelante (cae en j=0) y regresa
    if not s.atk:return 0
    j=s.j;a=.75*io((j+13)/8) if j<-4 else .75-2.1*io((j+4)/4.5) if j<1 else -1.35*(1-io((j-5)/12))
    return a*FG.get(n,1)*(.7 if s.modo=='a2' else 1)
def V(n,nom):
    def d(f):
        V_[n]=nom
        def g(l,s):GIR[0]=giro(n,s);f(l,s);GIR[0]=0
        J(n)(g);return f
    return d
def pel(l,b,P,c):l.p([(CX+x,y+b) for x,y in P],c)
def cabeza(l,b,sk):
    for d in(1,-1):l.e(CX-1+d*30,46+b,5,6.4,sk[1 if d<0 else 2]);l.e(CX-1+d*30,46+b,2.4,3.4,sk[2 if d<0 else 3])
    l.e(CX-1,38+b,30.5,27,sk[2]);pel(l,b,[(-31,40),(29,40),(28,54),(17,66),(-19,66),(-30,54)],sk[2]);l.e(CX-3,37+b,28.5,26,sk[1]);pel(l,b,[(-31,40),(24,40),(22,54),(12,65),(-19,65),(-30,54)],sk[1])
def cara(l,s,b,cj,sk,boca='son',ex=()):
    ir=IR;y=41+b
    for k,x in enumerate((CX-15,CX+11)):
        if 'parche' in ex and k==1:continue
        sg=1 if k==0 else -1
        if s.o==1:l.ln([(x-7,y+9),(x,y+11.4),(x+7,y+9)],NG,2)
        else:l.e(x,y+6,7.8,10,NG);l.e(x,y+6.4,6.4,8.6,ir[0]);l.e(x,y+8.4,5.7,6.4,ir[1]);l.e(x,y+11.4,4,3.2,ir[2]);l.e(x,y+6,2,3.2,(40,6,20));l.e(x-2.4,y+2,2.7,3,BL);l.e(x+2.6,y+9.4,1.2,1.2,BL)
        q=5*sg;l.p([(x-9,y-5-q*.55),(x+9,y-5+q*.55),(x+9,y-1.4+q*.55),(x-9,y-1.4-q*.55)],cj)
    if 'cicatriz' in ex:l.ln([(CX+22,36+b),(CX+24,58+b)],sk[3],2)
    a=s.m
    if boca=='son':
        if a>.3:l.p([(CX-7,59+b),(CX+4,59+b),(CX+1,62+b+3*a),(CX-4,62+b+3*a)],NG);l.r(CX-5,59+b,CX+2,60+b,BL)
        else:l.ln([(CX-7,59+b),(CX-3,61+b),(CX+2,60.4+b),(CX+5,58+b)],NG,2);l.p([(CX+0,61+b),(CX+4,60+b),(CX+2.4,64+b)],BL)
    elif boca=='dientes':l.p([(CX-8,58+b),(CX+6,58+b),(CX+3,63+b+3*a),(CX-5,63+b+3*a)],NG);l.r(CX-6,59+b,CX+4,61+b,BL);[l.r(CX-6+i*4,59+b,CX-6+i*4,61+b,CR) for i in(1,2)]
def fleco(l,b,c,P,al=12):   # pelo de enfrente: contorno de arriba y puntas P
    top=[(-33,46),(-34,30),(-27,al+8),(-14,al),(10,al),(25,al+8),(32,30),(31,46)];pel(l,b,top+P[::-1],c[1]);pel(l,b,[(-33,46),(-34,30),(-27,al+8),(-14,al),(-4,al),(-20,al+10),(-28,32),(-30,42)],c[0]);pel(l,b,[(10,al),(25,al+8),(32,30),(31,46),(27,38),(22,al+12)],c[2]);[l.r(CX+x,al+7+b,CX+x+5,al+9+b,c[0]) for x in(-14,-6,4)]
def pierna(l,c,bt,su,cu=None,ancho=8,**k):
    for d in(1,-1):x=CX+d*11;l.r(x-ancho+1,92,x+ancho-1,110,c[1 if d<0 else 2]);l.r(x-ancho+1,92,x-ancho+3,110,c[0 if d<0 else 1]);bota(l,x+1,bt if d<0 else bt,su,cu,z=.92,**k)
def torso(l,b,c,w=23,w2=17,y1=98):
    l.p([(CX-w,70+b),(CX-w+5,64+b),(CX+w-6,64+b),(CX+w-1,70+b),(CX+w2,y1),(CX-w2-1,y1)],c[1]);l.p([(CX-w,70+b),(CX-w+5,64+b),(CX-w+11,64+b),(CX-w2+6,y1),(CX-w2-1,y1)],c[0]);l.p([(CX+w-12,64+b),(CX+w-6,64+b),(CX+w-1,70+b),(CX+w2,y1),(CX+w2-7,y1)],c[2])
def brazo(l,b,d,c,x,y,g=6.8):q=c if d<0 else c[1:]+[c[3]];tent(l,[(CX+d*21,72+b),(CX+d*30,78+b),(x,y)] if d>0 else [(CX-14,89+b*.5),(CX-22,90+b*.5),(x+4,y+2)],g,g-.8,q,n=12)
def capa(l,b,c,w=0,y1=112,a=34):l.p([(CX-20,64+b),(CX+19,64+b),(CX+a+w,y1-4),(CX+a*.6+w,y1+3),(CX+6+w,y1-1),(CX-10+w,y1+4),(CX-a*.7+w,y1-1),(CX-a+w,y1+2)],c[2]);l.p([(CX-20,64+b),(CX-12,64+b),(CX-a*.7+w,y1-1),(CX-a+w,y1+2)],c[1]);[l.ln([(CX+x*.5,74+b),(CX+x+w,y1-2)],c[3]) for x in(-18,8,24)]
def hombrera(l,b,d,c,o=None,z=1):x=CX+d*24;l.e(x,71+b,10*z,8*z,c[1 if d<0 else 2]);l.e(x-2,68+b,6*z,3.6*z,c[0 if d<0 else 1]);(l.ln([(x-9*z,75+b),(x,78+b),(x+9*z,75+b)],o,2) if o else None)
# partes: cabeza enorme, cuerpo y piernas chiquitos
HK,HY=1.17,95
def hd(l,dy=0):ca(l,66,HY+dy,HK)
def cue(l,y0,k=.7,y1=97):l.q=(k,CX,y0,CX,y1)   # adornos del cuello, debajo de la barbilla
def bd(l):cu(l,.56)
def ma(l,dx=0):cu(l,.66,8+dx)      # mano de atras
GIR=[0]
def mf(l,dx=0):l.q=(.68,CX,125,CX-10+dx,125,GIR[0],CX-38,86)     # mano de enfrente con su arma: gira con GIR
MI=(CX-38,86);MD=(CX+37,88)
# ================= 1
@V('v_apr','El Aprendiz Renegado')
def v_apr(l,s):
    b=B(s);w=3*sin(s.t/36*2*pi+.6);P=R4('c07a48','8a4c28','62341a','40200e')
    hd(l);l.e(CX-1,40+b,34,29,P[2]);pel(l,b,[(-33,44),(-40,60),(-28,58),(-24,66),(24,66),(27,58),(39,60),(31,44)],P[2])
    ma(l);l.p([(CX+8,62+b),(CX+20,62+b),(CX+46+w,80+b),(CX+40+w,92+b),(CX+34+w,86+b)],NAR[2]);l.p([(CX+20,62+b),(CX+46+w,80+b),(CX+43+w,85+b)],NAR[1])
    bd(l)
    pierna(l,CUE[1:]+[CUE[3]],VE,CRM,CRM);ma(l);brazo(l,b,1,CRM,MD[0],MD[1]+b);puno(l,MD[0],MD[1]+b,CRM,VE,.9)
    bd(l);torso(l,b,VE);l.p([(CX-8,64+b),(CX+6,64+b),(CX+4,98),(CX-6,98)],CRM[1]);l.r(CX-19,87,CX+18,92,CUE[2]);l.r(CX-5,85,CX+4,94,ORO[1]);l.r(CX-3,87,CX+2,92,CUE[3]);l.r(CX-16,77+b,CX-11,82+b,VE[2]);l.r(CX+10,77+b,CX+15,82+b,VE[3])
    hd(l);cabeza(l,b,SK1);cara(l,s,b,P[3],SK1,'son',('cicatriz',))
    # vendita en la nariz y pelo
    l.r(CX-8,50+b,CX+3,53+b,CRM[0]);fleco(l,b,P,[(-33,46),(-29,34),(-25,42),(-19,31),(-12,40),(-6,30),(3,38),(9,29),(17,37),(22,31),(27,42),(31,46)],14)
    pel(l,b,[(-35,26),(-30,4),(-16,-7),(12,-7),(27,4),(33,26)],CUE[2]);pel(l,b,[(-35,26),(-30,4),(-16,-7),(0,-7),(-18,4),(-23,26)],CUE[1]);pel(l,b,[(-37,21),(34,21),(35,30),(-38,30)],VE[1]);l.r(CX-37,21+b,CX+6,22+b,VE[0]);pel(l,b,[(20,21),(34,21),(35,30),(20,30)],VE[2]);l.r(CX-8,21+b,CX+4,30+b,CRM[1])
    l.p([(CX+32,24+b),(CX+46,30+b+w),(CX+52,46+b+w),(CX+41,42+b+w),(CX+31,31+b)],VE[1]);l.p([(CX+42,32+b+w),(CX+52,46+b+w),(CX+41,42+b+w)],VE[2])
    cue(l,66,.84,94);pel(l,b,[(-24,60),(-10,66),(8,66),(22,60),(24,70),(8,76),(-12,76),(-26,70)],NAR[1]);pel(l,b,[(-24,60),(-10,66),(4,66),(4,69),(-12,69),(-25,64)],NAR[0]);pel(l,b,[(8,66),(22,60),(24,70),(8,76)],NAR[2])
    mf(l);x,y=MI;y+=b;l.ln([(x+5,y+11),(x-4,y-10)],CUE[2],5);filo(l,x-4,y-10,x-22,y-60,6,SAC);l.p([(x-15,y-9),(x+6,y-17),(x+8,y-12),(x-13,y-4)],VE[1]);brazo(l,b,-1,CRM,x,y);puno(l,x,y,CRM,VE,.95)
# ================= 2
@V('v_arq','El Arquero Sombrío')
def v_arq(l,s):
    b=B(s);w=2*sin(s.t/36*2*pi+.5);P=R4('fff0a8','f0c850','c4902c','8a5c1a')
    cu(l,.66);capa(l,b,HOJ,w,114,38);[hoja_(l,CX+x+w,y,6,HOJ[i%2+1],1.5) for i,(x,y) in enumerate(((-36,112),(-25,111),(-10,114),(6,110),(22,113),(35,108)))]
    bd(l)
    pierna(l,CUE[1:]+[CUE[3]],CUE,NEG,HOJ);ma(l);brazo(l,b,1,HOJ,MD[0],MD[1]+b);puno(l,MD[0],MD[1]+b,CUE,HOJ,.9)
    bd(l);torso(l,b,CUE);l.r(CX-19,87,CX+18,92,CUE[3]);l.r(CX-4,85,CX+4,94,ORO[1]);pel(l,b,[(-22,68),(-16,64),(18,90),(13,94)],CUE[3])
    hd(l);pel(l,b,[(-36,58),(-37,30),(-26,8),(-2,-12),(4,-10),(25,8),(34,30),(34,58),(22,70),(-24,70)],HOJ[2]);hd(l);cabeza(l,b,SK1);cara(l,s,b,P[3],SK1,'son')
    fleco(l,b,P,[(-33,46),(-28,44),(-27,36),(-20,42),(-14,33),(-4,46),(4,40),(12,30),(20,35),(27,42),(31,46)],14)
    pel(l,b,[(-38,60),(-39,30),(-28,6),(-2,-16),(6,-14),(27,6),(36,30),(35,60),(25,70),(28,44),(24,24),(10,14),(-12,14),(-26,24),(-30,44),(-26,70)],HOJ[1]);pel(l,b,[(-38,60),(-39,30),(-28,6),(-2,-16),(-8,2),(-26,16),(-33,36),(-30,58),(-26,70)],HOJ[0]);pel(l,b,[(6,-14),(27,6),(36,30),(35,60),(25,70),(30,44),(27,22),(12,6)],HOJ[2])
    pel(l,b,[(24,14),(36,-14),(43,-13),(41,8),(32,20)],ORO[1]);pel(l,b,[(38,8),(43,-13),(41,8),(32,20)],ORO[2]);l.ln([(CX+27,17+b),(CX+39,-10+b)],ORO[0]);cue(l,64,.75,95);l.p([(CX-1,64+b),(CX+6,71+b),(CX-1,79+b),(CX-8,71+b)],MEN[1]);l.p([(CX-1,64+b),(CX-1,79+b),(CX-8,71+b)],MEN[0])
    mf(l);x,y=MI[0]-4,MI[1]-4+b;l.ln([(x+14,y-40),(x+22,y),(x+14,y+34)],CRM[1]);Q=curva([(x+14,y-40),(x-3,y-31),(x-6,y-14),(x-3,y),(x-6,y+12),(x-3,y+26),(x+14,y+34)],28);[l.e(qx,qy,3.4,3.4,HOJ[1 if i<15 else 2]) for i,(qx,qy) in enumerate(Q)];[l.px(qx-1.4,qy-1,HOJ[0]) for qx,qy in Q];l.r(x-16,y-1,x+22,y+1,MAD[0]);l.p([(x-27,y),(x-16,y-5),(x-16,y+5)],GR[0]);l.p([(x-27,y),(x-16,y),(x-16,y+5)],GR[1]);brazo(l,b,-1,HOJ,x+2,y+1);l.rr(x+8,y-6,x+14,y+8,CUE[2]);l.e(x+11,y+1,2.6,2.6,MEN[1]);puno(l,x+2,y+1,CUE,None,.95)
# ================= 3
@V('v_her','El Herrero de Fuego')
def v_her(l,s):
    b=B(s);P=R4('ffb060','e8662a','b44418','742810');t=s.t*2*pi/36
    bd(l)
    pierna(l,GR[1:]+[GR[3]],GR[1:]+[GR[3]],NEG,NAR,9,punta=GR);ma(l);brazo(l,b,1,SK2,MD[0]+4,MD[1]+b,8.4);puno(l,MD[0]+4,MD[1]+b,NAR,CUE,1.05)
    bd(l);torso(l,b,SK2,28,21,99);pel(l,b,[(-13,64),(11,64),(14,76),(21,80),(24,104),(-26,104),(-22,80),(-16,76)],CUE[1]);pel(l,b,[(-13,64),(-8,64),(-11,77),(-18,81),(-20,104),(-26,104),(-22,80),(-16,76)],CUE[0]);pel(l,b,[(15,78),(21,80),(24,104),(17,104)],CUE[2]);l.r(CX-22,82+b,CX+21,86+b,CUE[3]);l.rr(CX-9,90+b,CX+8,99+b,CUE[2]);[llama(l,CX-5+i*5,99+b,6,8+2*sin(t*2+i*2),t+i,FU) for i in range(3)]
    hd(l);cabeza(l,b,SK2);cara(l,s,b,P[3],SK2,'')
    # barba y patillas de fuego
    pel(l,b,[(-31,44),(-25,50),(-18,55),(-8,54),(-2,57),(5,54),(15,55),(23,50),(29,44),(31,58),(22,70),(14,69),(9,79),(1,73),(-6,81),(-12,72),(-20,75),(-23,67),(-32,58)],P[1]);pel(l,b,[(-31,44),(-25,50),(-18,55),(-14,55),(-20,64),(-18,73),(-23,67),(-32,58)],P[0]);pel(l,b,[(15,55),(23,50),(29,44),(31,58),(22,70),(14,69),(9,79),(8,68)],P[2]);l.p([(CX-10,60+b),(CX+8,60+b),(CX+4,65+b+3*s.m),(CX-6,65+b+3*s.m)],NG);l.r(CX-8,60+b,CX+6,62+b,BL)
    fleco(l,b,P,[(-33,46),(-29,32),(-18,34),(-6,30),(8,33),(20,30),(27,36),(31,46)],16)
    # careta levantada
    pel(l,b,[(-36,28),(-33,2),(-20,-12),(16,-12),(30,2),(34,28),(20,33),(-22,33)],GR[1]);pel(l,b,[(-36,28),(-33,2),(-20,-12),(-8,-12),(-23,4),(-26,31)],GR[0]);pel(l,b,[(16,-12),(30,2),(34,28),(22,32),(20,4)],GR[2]);l.rr(CX-25,1+b,CX+23,14+b,(24,20,28));l.rr(CX-21,4+b,CX+19,11+b,FU[1]);l.r(CX-19,5+b,CX+2,6+b,FU[2]);[l.r(CX-13+i*6,19+b,CX-11+i*6,28+b,GR[3]) for i in range(5)];[l.e(CX-1+d*31,24+b,3,3,ORO[1]) for d in(-1,1)]
    cu(l,.66);pel(l,b,[(16,66),(25,66),(23,76),(19,76)],RJ[1]);l.e(CX+20.5,81+b,6.4,6.4,ORO[2]);l.e(CX+20,80+b,5.4,5.4,ORO[1]);estr(l,CX+20,80.4+b,4,ORO[0])
    mf(l);x,y=MI[0]-3,MI[1]+b;l.ln([(x+9,y+24),(x-9,y-34)],MAD[2],7);l.ln([(x+7,y+24),(x-11,y-34)],MAD[1],3);Q=lambda a,c:(x-11+a*.95-c*.3,y-40-a*.3-c*.95)
    l.p([Q(-19,-12),Q(17,-12),Q(17,12),Q(-19,12)],GR[1]);l.p([Q(-19,5),Q(17,5),Q(17,12),Q(-19,12)],GR[0]);l.p([Q(-19,-12),Q(17,-12),Q(17,-7),Q(-19,-7)],GR[2]);l.p([Q(-24,-14),Q(-18,-14),Q(-18,14),Q(-24,14)],BLA[2]);l.p([Q(-5,-13),Q(3,-13),Q(3,13),Q(-5,13)],NAR[1]);brazo(l,b,-1,SK2,x,y,8.4);puno(l,x,y,NAR,CUE,1.1)
# ================= 4
@V('v_mag','El Hechicero Oscuro')
def v_mag(l,s):
    b=B(s);t=s.t*2*pi/36;w=3*sin(t);P=R4('ffffff','d8d4ec','a8a0c8','746a98')
    ca(l,66,HY-4,.86);pel(l,b,[(-34,36),(32,36),(38+w,84),(30+w,102),(22+w,92),(12,100),(-14,100),(-23+w,92),(-32+w,104),(-40+w,84)],P[2]);[l.ln([(CX+d*30,50+b),(CX+d*33+w,94+b)],P[3]) for d in(-1,1)]
    bd(l)
    for d in(1,-1):x=CX+d*11;l.p([(x-6,106),(x+6,106),(x+7,125),(x-10,125),(x-19,119),(x-20,111),(x-13,116),(x-7,116)],MOR[1 if d<0 else 2]);l.r(x-6,106,x+6,109,ORO[1]);l.r(x-10,124,x+7,125,MOR[3]);l.e(x-20,110,2.4,2.4,CI2[1])
    ma(l);brazo(l,b,1,MOR,MD[0]+4,MD[1]-6+b,8);puno(l,MD[0]+4,MD[1]-8+b,LIL,MOR,.95);l.e(CX+41,68+b-w*.6,6,6,CI2[2]);l.e(CX+40.4,67+b-w*.6,4.6,4.6,CI2[1]);l.e(CX+39,65+b-w*.6,2,2,BL)
    cu(l,.62);l.p([(CX-22,70+b),(CX-17,64+b),(CX+16,64+b),(CX+21,70+b),(CX+31+w*.5,116),(CX-33+w*.5,116)],MOR[1]);l.p([(CX-22,70+b),(CX-17,64+b),(CX-12,64+b),(CX-22+w*.5,116),(CX-33+w*.5,116)],MOR[0]);l.p([(CX+9,64+b),(CX+16,64+b),(CX+21,70+b),(CX+31+w*.5,116),(CX+19+w*.5,116)],MOR[2]);l.p([(CX-6,64+b),(CX+5,64+b),(CX+10,116),(CX-11,116)],LIL[1]);l.r(CX-24,88,CX+23,92,ORO[1]);l.r(CX-24,88,CX,88,ORO[0]);[l.ln([(CX+a+w*.5,112),(CX+c+w*.5,112)],CI2[1],2) for a,c in((-31,-13),(12,29))]
    hd(l);cabeza(l,b,SK3);cara(l,s,b,P[3],SK3,'son');pel(l,b,[(-6,63),(3,63),(1,70),(-2,77),(-4,70)],P[1])
    fleco(l,b,P,[(-33,46),(-31,56),(-27,40),(-20,34),(-10,37),(-3,28),(6,37),(17,33),(25,40),(29,56),(31,46)],14)
    cue(l,66,.75,95);[l.ln([(CX-1+d*13,66+b),(CX-1,74+b)],ORO[1],2) for d in(-1,1)];l.p([(CX-1,70+b),(CX+7,78+b),(CX-1,88+b),(CX-9,78+b)],CI2[1]);l.p([(CX-1,70+b),(CX-1,88+b),(CX-9,78+b)],CI2[0]);l.p([(CX+3,81+b),(CX+7,78+b),(CX-1,88+b)],CI2[2])
    hd(l);y0=-3
    pel(l,b,[(-31,22+y0),(-22,-4+y0),(-10,-22+y0),(6,-32+y0),(26+w,-33+y0),(39+w,-22+y0),(41+w,-13+y0),(30+w*.7,-19+y0),(20,-17+y0),(24,0+y0),(30,22+y0)],MOR[1]);pel(l,b,[(-31,22+y0),(-22,-4+y0),(-10,-22+y0),(6,-32+y0),(15,-32+y0),(-3,-18+y0),(-14,0+y0),(-18,22+y0)],MOR[0]);pel(l,b,[(20,-17+y0),(24,0+y0),(30,22+y0),(16,22+y0),(12,-6+y0)],MOR[2]);[estr(l,CX+x,y+b,r,ORO[0],k=.4) for x,y,r in((-10,-8,4),(11,-24,3),(9,-6,3))]
    l.e(CX-1,24+b,49,7.4,MOR[2]);l.e(CX-3,22+b,47,6,MOR[1]);l.e(CX-10,20.4+b,34,2.8,MOR[0]);pel(l,b,[(-32,11),(30,11),(32,21),(-34,21)],CI2[1]);pel(l,b,[(14,11),(30,11),(32,21),(15,21)],CI2[2]);l.r(CX-8,9+b,CX+7,23+b,ORO[1]);l.r(CX-4,12+b,CX+3,19+b,MOR[2])
    mf(l);x,y=MI[0]-5,MI[1]+b;l.ln([(x+7,y+30),(x-6,y-26)],MOR[2],5);l.ln([(x+6,y+30),(x-7,y-26)],MOR[0],2);l.p([(x-18,y-25),(x-7,y-30),(x+4,y-28),(x-3,y-19)],ORO[1]);l.e(x-9,y-37,11,11,CI2[2]);l.e(x-10,y-38,9.6,9.6,CI2[1]);l.e(x-13,y-41,4,3.8,BL);[estr(l,x-9+cos(t+i*2.1)*18,y-37+sin(t+i*2.1)*16,3,CI2[0],k=.35,n=4) for i in range(3)];brazo(l,b,-1,MOR,x,y,8);puno(l,x,y,LIL,MOR,.95)
# ================= 5
@V('v_rock','El Rockero Infernal')
def v_rock(l,s):
    b=B(s);P=RS
    hd(l);pel(l,b,[(-33,40),(31,40),(38,62),(30,60),(30,74),(20,68),(-22,68),(-31,75),(-32,61),(-40,63)],P[2])
    bd(l)
    pierna(l,NEG,NEG[1:]+[NEG[3]],BLA,RS);[l.ln([(CX+d*11-3,108+i*3),(CX+d*11+3,110+i*3)],BLA[1]) for d in(-1,1) for i in(0,1)];ma(l);brazo(l,b,1,NEG,MD[0],MD[1]+b,7.6);puno(l,MD[0],MD[1]+b,NEG,RS,.95);[l.e(MD[0]-5+i*4,MD[1]+b,1.4,1.4,GR[0]) for i in range(3)]
    bd(l);torso(l,b,NEG,25,19);l.p([(CX-9,64+b),(CX+7,64+b),(CX+3,98),(CX-5,98)],CRM[1]);[l.p([(CX-1+d*8,62+b),(CX-1+d*21,65+b),(CX-1+d*16,78+b),(CX-1+d*4,88+b)],NEG[0 if d<0 else 1]) for d in(-1,1)];l.r(CX-20,93,CX+19,97,NEG[3]);[l.r(CX-18+i*6,94,CX-16+i*6,96,GR[0]) for i in range(6)];l.e(CX+15,83+b,3,3,RS[1])
    [l.p([(CX+d*(19+i*5)-3,66+b+i*2),(CX+d*(22+i*6),56+b+i*2),(CX+d*(19+i*5)+3,66+b+i*2)],GR[0]) for d in(-1,1) for i in range(3)]
    hd(l);cabeza(l,b,SK1);cara(l,s,b,NEG[2],SK1,'dientes');[l.p([(CX+x-2.6,53+b),(CX+x+2.6,53+b),(CX+x,60+b)],NEG[2]) for x in(-19,13)];l.e(CX+29,54+b,1.8,1.8,GR[0])
    fleco(l,b,P,[(-33,46),(-34,54),(-26,40),(-24,50),(-16,33),(-10,40),(-2,30),(12,36),(20,30),(27,44),(31,46)],14)
    [pel(l,b,[(-31+i*11,2+abs(i-2.5)*3.4),(-28+i*10.6+(i-2.5)*2,-20+abs(i-2.5)*4.6),(-21+i*11,2+abs(i-2.5)*3.4)],GR[0 if i<3 else 1]) for i in range(6)]
    pel(l,b,[(-35,27),(-31,8),(-17,-5),(13,-5),(28,8),(33,27)],NEG[1]);pel(l,b,[(-35,27),(-31,8),(-17,-5),(0,-5),(-18,8),(-23,27)],NEG[0]);pel(l,b,[(13,-5),(28,8),(33,27),(21,27),(18,8)],NEG[2]);l.p([(CX-37,20+b),(CX+34,20+b),(CX+35,28+b),(CX-38,28+b)],RS[1]);l.r(CX-37,20+b,CX+4,21+b,RS[0]);l.r(CX+20,21+b,CX+34,28+b,RS[2])
    cue(l,64,.72,97)
    for d in(1,-1):x=CX-1+d*20;l.rr(x-7,61+b,x+7,76+b,NEG[2]);l.rr(x-5,63+b,x+4,74+b,RS[1 if d<0 else 2])
    l.ln([(CX-18,68+b),(CX-1,73+b),(CX+16,68+b)],RS[1],4)
    mf(l);x,y=CX-26,97+b;l.ln([(x+4,y-4),(x-26,y-46)],MAD[1],6);l.ln([(x+2,y-5),(x-28,y-46)],MAD[0],2);l.p([(x-22,y-42),(x-31,y-38),(x-39,y-54),(x-29,y-60)],NEG[1]);[l.e(x-39+i*4,y-47-i*4,1.8,1.8,GR[0]) for i in range(3)];l.p([(x-10,y-14),(x+5,y-19),(x+12,y-9),(x+23,y-9),(x+29,y+7),(x+16,y+21),(x+1,y+18),(x-7,y+7),(x-16,y+2)],RS[1]);l.p([(x-10,y-14),(x+5,y-19),(x+9,y-13),(x-4,y-7),(x-5,y+5),(x-16,y+2)],RS[0]);l.p([(x+23,y-9),(x+29,y+7),(x+16,y+21),(x+12,y+16),(x+21,y+5)],RS[2]);l.e(x+6,y+1,5,5,NEG[3]);[l.ln([(x-27+i*2,y-46+i),(x+14+i*2,y+11+i)],BLA[1]) for i in(0,1)]
    brazo(l,b,-1,NEG,x-17,y-26,7.6);puno(l,x-17,y-27,NEG,RS,.95)
# ================= 6
@V('v_cos','El Astronauta Perdido')
def v_cos(l,s):
    b=B(s);t=s.t*2*pi/36;P=R4('a0f0ff','48b8f0','2c7cc4','1c4c88')
    bd(l);l.rr(CX-26,64+b,CX+25,100,LIL[2]);[l.r(CX+d*25-3,72+b,CX+d*25+2,94,MOR[1]) for d in(-1,1)]
    bd(l)
    pierna(l,BLA[1:]+[BLA[3]],BLA,MOR,MOR,9);[l.e(CX+d*11-3,117,2.6,2.6,CI2[1]) for d in(-1,1)];[l.e(CX+d*11-3+i*5,127,2,1.4,CI2[1]) for d in(-1,1) for i in(0,1)]
    ma(l);brazo(l,b,1,BLA,MD[0]+1,MD[1]+b,8.4);puno(l,MD[0]+1,MD[1]+b,BLA,MOR,1);l.e(MD[0],MD[1]+1+b,3.4,2.8,RS[1]);l.ln([(MD[0]-5,MD[1]+3+b),(MD[0]+5,MD[1]-1+b)],ORO[1])
    bd(l);torso(l,b,BLA,25,21,100);l.rr(CX-13,80+b,CX+12,95,LIL[1]);l.r(CX-10,83+b,CX,90,CI2[1]);l.r(CX-10,83+b,CX-6,84+b,CI2[0]);[l.r(CX+4+i%2*4,83+b+i//2*4,CX+5+i%2*4,84+b+i//2*4,RS[1]) for i in range(4)]
    ca(l,76,99,1.08);l.e(CX-1,37+b,42,39,BLA[2]);l.e(CX-3,35+b,39.5,37,BLA[1]);l.e(CX-15,13+b,17,10,BLA[0]);[l.rr(CX-1+d*41-5,28+b,CX-1+d*41+5,50+b,RS[1 if d<0 else 2]) for d in(-1,1)];l.p([(CX-26,66+b),(CX+25,66+b),(CX+27,75+b),(CX-28,75+b)],MOR[0]);l.p([(CX+13,66+b),(CX+25,66+b),(CX+27,75+b),(CX+14,75+b)],MOR[1])
    l.e(CX-1,40+b,34,30,MOR[3]);l.e(CX-1,40+b,32.4,28.4,(38,24,96));q=l.q;l.q=(1.08*.92,CX,40,CX,99-(76-42)*1.08)
    cabeza(l,b,SK1);cara(l,s,b,P[3],SK1,'son');fleco(l,b,P,[(-33,46),(-28,34),(-22,44),(-16,31),(-6,43),(0,30),(10,37),(16,28),(24,40),(31,46)],13);pel(l,b,[(-6,14),(-2,3),(4,10),(10,2),(12,14)],P[1]);l.q=q
    l.p([(CX-28,28+b),(CX-19,16+b),(CX-14,15+b),(CX-25,34+b)],(220,226,255));l.p([(CX-30,40+b),(CX-28,34+b),(CX-26,35+b),(CX-28,43+b)],(220,226,255))
    cue(l,68,.8,98)
    for d in(-1,1):l.p([(CX-1,76+b),(CX-1+d*15,68+b),(CX-1+d*16,85+b)],RS[1 if d<0 else 2]);l.p([(CX-1,76+b),(CX-1+d*15,68+b),(CX-1+d*13,73+b)],RS[0 if d<0 else 1])
    l.rr(CX-5,72+b,CX+3,81+b,RS[2])
    mf(l);x,y=MI[0]-6,MI[1]-6+b;l.ln([(x+2,y-14),(x+7,y-28),(x+13,y-30)],RS[1],4);l.p([(x-11,y-12),(x+11,y-12),(x+8,y+18),(x-8,y+18)],MOR[1]);l.p([(x-11,y-12),(x-6,y-12),(x-4,y+18),(x-8,y+18)],MOR[0]);l.p([(x+6,y-12),(x+11,y-12),(x+8,y+18),(x+3,y+18)],MOR[2]);l.rr(x-13,y-18,x+13,y-10,CRM[1]);[l.r(x+q,y+r,x+q+1,y+r+1,BL) for q,r in((-5,-4),(4,-1),(5,-7))];brazo(l,b,-1,BLA,x+3,y+7,8.4);puno(l,x+1,y+6,BLA,None,1)
# ================= 7
@V('v_sam','El Samurái Carmesí')
def v_sam(l,s):
    b=B(s);t=s.t*2*pi/36;w=3*sin(t);P=R4('5c4a60','34283a','221a28','120e16')
    # coleta y abanico
    ca(l,66,HY-2,.86,10);pel(l,b,[(20,30),(34,34),(48+w,60),(46+w,92),(38+w,104),(34+w,80),(26,62)],P[1]);pel(l,b,[(34,34),(48+w,60),(46+w,92),(41+w,70)],P[2])
    ma(l,8);X,Y=MD[0]+2,MD[1]+b
    for i in range(7):a=-1.95+i*.26+w*.01;a2=a+.26;r=33;l.p([(X,Y),(X+cos(a)*r,Y+sin(a)*r),(X+cos(a2)*r,Y+sin(a2)*r)],CRM[i%2]);l.p([(X+cos(a)*r*.55,Y+sin(a)*r*.55),(X+cos(a)*r*.86,Y+sin(a)*r*.86),(X+cos(a2)*r*.86,Y+sin(a2)*r*.86),(X+cos(a2)*r*.55,Y+sin(a2)*r*.55)],RJ[1]) if 1<i<5 else None
    bd(l)
    for d in(1,-1):x=CX+d*12;l.r(x-7,96,x+7,112,RJ[1 if d<0 else 2]);l.r(x-7,96,x-5,112,RJ[0 if d<0 else 1]);l.r(x-7,103,x+7,104,ORO[1]);l.r(x-6,112,x+5,117,BLA[1]);l.p([(x-13,117),(x+9,117),(x+9,121),(x-14,121)],SAC[1]);l.r(x-9,121,x-5,126,SAC[2]);l.r(x+2,121,x+6,126,SAC[2]);l.ln([(x-7,117),(x-2,113),(x+4,117)],RJ[1],2)
    ma(l,8);brazo(l,b,1,RJ,MD[0],MD[1]+b,7.6);puno(l,MD[0],MD[1]+b,RJ,ORO,.95)
    bd(l);torso(l,b,RJ,24,18);[(l.r(CX-19,y,CX+18,y+1,ORO[1])) for y in(84,91)];l.p([(CX-10,64+b),(CX+8,64+b),(CX-1,77+b)],CRM[1]);l.r(CX-19,78+b,CX+18,83+b,NEG[1]);l.e(CX-1,81+b,4.6,4.6,ORO[1]);l.e(CX-2,80+b,2,2,ORO[0])
    for i in range(4):x=CX-21+i*10.6;l.r(x,95,x+9,106,RJ[1 if i<3 else 2]);l.r(x,95,x+9,95,RJ[0]);l.r(x,104,x+9,106,ORO[1 if i<3 else 2])
    for d in(1,-1):
        for i in range(3):l.p([(CX+d*17,63+i*6+b),(CX+d*(32+i*2),66+i*6+b),(CX+d*(33+i*2),72+i*6+b),(CX+d*17,69+i*6+b)],RJ[(0,1,2)[i] if d<0 else (1,2,3)[i]]);l.ln([(CX+d*17,69+i*6+b),(CX+d*(33+i*2),72+i*6+b)],ORO[1],1)
    hd(l);pel(l,b,[(-33,40),(31,40),(33,60),(24,68),(-26,68),(-35,60)],P[2]);hd(l);cabeza(l,b,SK1);cara(l,s,b,P[2],SK1,'son',('cicatriz',));pel(l,b,[(-5,64),(2,64),(-1,72)],P[1])
    fleco(l,b,P,[(-33,46),(-36,60),(-27,46),(-24,36),(-16,40),(-5,33),(-1,44),(4,33),(14,38),(22,35),(26,46),(34,60),(31,46)],14)
    # kabuto
    pel(l,b,[(-36,28),(-32,8),(-18,-6),(15,-6),(29,8),(34,28)],RJ[1]);pel(l,b,[(-36,28),(-32,8),(-18,-6),(-2,-6),(-19,8),(-23,28)],RJ[0]);pel(l,b,[(15,-6),(29,8),(34,28),(22,28),(20,8)],RJ[2]);[l.ln([(CX-1+q*.5,-6+b),(CX-1+q,20+b)],RJ[3]) for q in(-14,14)]
    for d in(1,-1):
        for i in range(2):l.p([(CX-1+d*30,24+i*8+b),(CX-1+d*(44+i*3),30+i*8+b),(CX-1+d*(46+i*3),39+i*8+b),(CX-1+d*31,33+i*8+b)],RJ[1+i if d<0 else 2+i]);l.ln([(CX-1+d*31,33+i*8+b),(CX-1+d*(46+i*3),39+i*8+b)],ORO[1],2)
    pel(l,b,[(-38,28),(-16,19),(14,19),(36,28),(15,33),(-17,33)],ORO[1]);pel(l,b,[(-38,28),(-16,19),(4,19),(-14,27)],ORO[0])
    for d in(-1,1):Q=curva([(CX-1+d*4,18+b),(CX-1+d*17,9+b),(CX-1+d*28,-4+b),(CX-1+d*27,-24+b)],13);[l.e(x,y,5-i*.3,5-i*.3,ORO[1 if d<0 else 2]) for i,(x,y) in enumerate(Q)];[l.px(x-1.6,y-1.8,ORO[0]) for x,y in Q[:10]]
    l.e(CX-1,17+b,6.4,6.4,ORO[2]);l.e(CX-2,16+b,5,5,ORO[0]);l.e(CX-1,17+b,2.4,2.4,RJ[1])
    mf(l);x,y=MI[0]-3,MI[1]+b;l.ln([(x+6,y+14),(x-4,y-10)],RJ[3],6);[l.ln([(x+1-i*2.4,y+6-i*5),(x+6-i*2.4,y+3-i*5)],CRM[1]) for i in range(4)];filo(l,x-5,y-13,x-24,y-74,4.4,BLA);l.p([(x-14,y-9),(x+4,y-16),(x+6,y-12),(x-12,y-5)],ORO[1]);brazo(l,b,-1,RJ,x,y,7.6);puno(l,x,y,RJ,ORO,.98)
# ================= 8
@V('v_nin','El Ninja Felino')
def v_nin(l,s):
    b=B(s);t=s.t*2*pi/36;w=4*sin(t)
    ma(l);tent(l,[(CX+12,98),(CX+34,106),(CX+52,92),(CX+48+w,70),(CX+56+w,56)],6,4.4,AZ[1:]+[AZ[3]])
    for i,h in enumerate((0,7)):l.p([(CX+14,60+b),(CX+20,56+b),(CX+50+w,50+h+b),(CX+58+w*1.3,56+h*1.7+b),(CX+44+w,60+h+b)],MEN[1+i])
    bd(l)
    pierna(l,AZ[1:]+[AZ[3]],AZ,NEG,MEN);ma(l);brazo(l,b,1,AZ,MD[0],MD[1]+b);puno(l,MD[0],MD[1]+b,AZ,MEN,.95);[l.p([(MD[0]-8+i*5,MD[1]+7+b),(MD[0]-4+i*5,MD[1]+7+b),(MD[0]-7+i*5,MD[1]+15+b)],BL) for i in range(4)]
    bd(l);torso(l,b,AZ);l.p([(CX-18,64+b),(CX-10,64+b),(CX+14,88),(CX+6,88)],AZ[3]);l.p([(CX+16,64+b),(CX+8,64+b),(CX-16,88),(CX-8,88)],AZ[0]);l.r(CX-19,87,CX+18,93,MEN[1]);l.r(CX-19,87,CX,88,MEN[0]);l.p([(CX+8,92),(CX+15,92),(CX+18,108),(CX+11,106)],MEN[2])
    # capucha con orejas
    hd(l)
    for d in(1,-1):l.p([(CX-1+d*6,8+b),(CX-1+d*32,-18+b),(CX-1+d*35,28+b)],AZ[1 if d<0 else 2]);l.p([(CX-1+d*15,7+b),(CX-1+d*29,-8+b),(CX-1+d*31,18+b)],ROS[1 if d<0 else 2])
    l.e(CX-1,37+b,35,31,AZ[2]);l.e(CX-3,35+b,33,29,AZ[1]);l.e(CX-13,14+b,14,6,AZ[0])
    l.rr(CX-29,33+b,CX+27,56+b,SK1[2]);l.rr(CX-28,33+b,CX+24,55+b,SK1[1]);l.r(CX-28,33+b,CX+26,35+b,SK1[2]);cara(l,s,b,NEG[2],SK1,'')
    pel(l,b,[(-6,32),(6,32),(9,37),(4,41),(1,36),(-3,42)],NEG[1])
    pel(l,b,[(-34,52),(-14,55),(12,55),(32,52),(28,64),(14,71),(-16,71),(-30,64)],MEN[1]);pel(l,b,[(-34,52),(-14,55),(-6,55),(-20,69),(-30,64)],MEN[0]);pel(l,b,[(12,55),(32,52),(28,64),(14,71),(8,71)],MEN[2]);[l.ln([(CX-1+d*9,60+b),(CX-1+d*21,58+i*4+b)],MEN[3]) for d in(-1,1) for i in(0,1)];l.p([(CX-4,57+b),(CX+2,57+b),(CX-1,60+b)],NEG[1])
    pel(l,b,[(-35,22),(33,22),(34,31),(-36,31)],NEG[1]);l.rr(CX-16,20+b,CX+14,32+b,BLA[2]);l.rr(CX-16,20+b,CX+11,30+b,BLA[1]);l.r(CX-15,20+b,CX+6,21+b,BLA[0]);l.e(CX-1,27+b,3.6,3,AZ[2]);[l.e(CX-1+d*4.4,23+b,1.5,1.5,AZ[2]) for d in(-1,0,1)]
    cue(l,69,.78,95);l.ln([(CX-15,69+b),(CX-1,74+b),(CX+13,69+b)],RJ[0],4);l.e(CX-1,79+b,6.6,6.6,ORO[2]);l.e(CX-2,78+b,5.6,5.6,ORO[1]);l.e(CX-4,76+b,2,1.6,ORO[0]);l.r(CX-7,79+b,CX+5,79+b,ORO[3]);l.r(CX-2,80+b,CX,84+b,ORO[3])
    mf(l);x,y=MI[0]-3,MI[1]+b;l.ln([(x+5,y+11),(x-3,y-9)],NEG[1],5);l.e(x+7,y+15,5,5,MEN[1]);l.e(x+7,y+15,2.4,2.4,NEG[2]);l.p([(x-3,y-8),(x-17,y-15),(x-19,y-46),(x+7,y-20)],BLA[1]);l.p([(x-3,y-8),(x-19,y-46),(x+7,y-20)],BLA[2]);l.ln([(x-4,y-10),(x-18,y-43)],BLA[0]);brazo(l,b,-1,AZ,x,y);puno(l,x,y,AZ,MEN,.95)
# ================= 9
@V('v_pir','El Capitán Pirata')
def v_pir(l,s):
    b=B(s);w=2.5*sin(s.t/36*2*pi);P=R4('6a5648','40302a','2a1e1a','181010')
    hd(l);pel(l,b,[(-33,38),(31,38),(39,66),(31,78),(22,70),(-24,70),(-33,79),(-41,66)],P[1]);pel(l,b,[(20,38),(31,38),(39,66),(31,78),(24,70)],P[2])
    bd(l)
    pierna(l,CRM[1:]+[CRM[3]],CUE[1:]+[CUE[3]],NEG,RJ);[l.r(CX+d*11-6,114,CX+d*11-2,118,ORO[1]) for d in(-1,1)]
    ma(l,10);brazo(l,b,1,RJ,MD[0],MD[1]-2+b,7.6);x,y=MD[0]+1,MD[1]-6+b;l.rr(x-8,y-3,x+8,y+7,RJ[1]);l.r(x-9,y-6,x+9,y-2,ORO[1]);Q=curva([(x,y-7),(x+1,y-15),(x+12,y-22),(x+10,y-36),(x-3,y-38),(x-9,y-29)],22);[l.e(px,py,3.6-(i/22)*1.8,3.6-(i/22)*1.8,GR[1]) for i,(px,py) in enumerate(Q)];[l.px(px-1,py-1.4,GR[0]) for px,py in Q[:18]]
    cu(l,.64);l.p([(CX-24,70+b),(CX+23,70+b),(CX+29+w,112),(CX+17+w,109),(CX+14,96),(CX-15,96),(CX-19+w,110),(CX-31+w,112)],RJ[2]);l.p([(CX-24,70+b),(CX-14,70+b),(CX-19+w,110),(CX-31+w,112)],RJ[1])
    bd(l);torso(l,b,RJ,25,19);l.p([(CX-9,64+b),(CX+7,64+b),(CX+6,98),(CX-8,98)],CRM[1]);[l.e(CX-1+d*13,y+b,2.2,2.2,ORO[1]) for d in(-1,1) for y in(74,81)];l.r(CX-20,87,CX+19,93,CUE[3]);l.r(CX-6,85,CX+5,95,ORO[1]);l.r(CX-3,88,CX+2,92,CUE[3])
    for d in(-1,1):l.rr(CX-1+d*25-9,65+b,CX-1+d*25+8,71+b,ORO[1 if d<0 else 2]);[l.r(CX-1+d*25-8+i*4,72+b,CX-1+d*25-7+i*4,76+b,ORO[2]) for i in range(5)]
    hd(l);cabeza(l,b,SK2);cara(l,s,b,P[2],SK2,'',('parche',));l.ln([(CX-28,33+b),(CX+29,42+b)],NEG[3],2);l.e(CX+10,44+b,8.6,8,NEG[2]);l.e(CX+8,42+b,5.6,4,NEG[1])
    pel(l,b,[(-31,46),(-25,53),(-15,55),(-4,53),(6,55),(15,55),(23,53),(29,46),(30,60),(22,70),(12,73),(7,84),(0,75),(-7,85),(-14,74),(-24,70),(-32,60)],P[1]);pel(l,b,[(-31,46),(-25,53),(-17,55),(-22,64),(-18,72),(-24,70),(-32,60)],P[0]);pel(l,b,[(15,55),(23,53),(29,46),(30,60),(22,70),(12,73),(10,62)],P[2]);l.p([(CX-10,60+b),(CX+8,60+b),(CX+4,65+b+3*s.m),(CX-6,65+b+3*s.m)],NG);l.r(CX-8,60+b,CX+6,62+b,BL);l.r(CX+1,60+b,CX+3,62+b,ORO[1]);[l.rr(CX-1+q-2,77+b,CX-1+q+2,79+b,RJ[1]) for q in(-6,8)];l.e(CX-31,56+b,3,3,ORO[1])
    hy=24+b;l.p([(CX-50,hy+6),(CX-42,hy-10),(CX-22,hy-26),(CX-1,hy-38),(CX+20,hy-26),(CX+40,hy-10),(CX+48,hy+6),(CX+25,hy+12),(CX-1,hy+7),(CX-27,hy+12)],AZP[1]);l.p([(CX-50,hy+6),(CX-42,hy-10),(CX-22,hy-26),(CX-1,hy-38),(CX-1,hy-31),(CX-28,hy-11),(CX-35,hy+9)],AZP[0]);l.p([(CX+20,hy-26),(CX+40,hy-10),(CX+48,hy+6),(CX+32,hy+10),(CX+27,hy-8)],AZP[2]);l.ln([(CX-50,hy+6),(CX-27,hy+11),(CX-1,hy+6),(CX+25,hy+11),(CX+48,hy+6)],ORO[1],3);l.e(CX-1,hy-14,9.4,8.6,CRM[1]);l.r(CX-6,hy-8,CX+4,hy-1,CRM[1]);[l.e(CX-1+d*4,hy-14,2.6,3,NEG[3]) for d in(-1,1)];[l.r(CX-4+i*3,hy-5,CX-4+i*3,hy-1,NEG[3]) for i in range(3)]
    mf(l);x,y=MI[0]-3,MI[1]+b;l.ln([(x+3,y+6),(x-4,y-12)],MAD[3],5);Q=curva([(x-5,y-12),(x-14,y-30),(x-15,y-46),(x-6,y-64)],14);l.p([(q[0]+6-i*.42,q[1]) for i,q in enumerate(Q)]+[(q[0]-6+i*.3,q[1]) for i,q in reversed(list(enumerate(Q)))],BLA[1]);l.p([(q[0]+6-i*.42,q[1]) for i,q in enumerate(Q)]+[(q[0]+1,q[1]) for q in Q[::-1]],BLA[2]);l.p([(x-15,y-9),(x+6,y-16),(x+8,y-11),(x-13,y-4)],ORO[1]);brazo(l,b,-1,RJ,x,y,7.6);puno(l,x,y,CUE,ORO,.95);Q=curva([(x+7,y-13),(x+13,y-2),(x+4,y+11)],8);[l.e(px,py,1.8,1.8,ORO[1]) for px,py in Q]
# ================= 10
@V('v_pas','El Pastelero Cruel')
def v_pas(l,s):
    b=B(s);w=2*sin(s.t/36*2*pi);P=R4('ffb8d8','f070a8','c04480','802858');CK=R4('ffd98a','e8a850','bc7830','845020')
    bd(l)
    for d in(1,-1):x=CX+d*11;l.r(x-7,92,x+7,112,BLA[1 if d<0 else 2]);l.rr(x-14,110,x+7,122,ROS[1 if d<0 else 2]);l.r(x-12,110,x-2,111,ROS[0]);l.r(x-14,121,x+7,125,PAN[2]);l.r(x-10,112,x+1,114,NEG[1]);l.e(x+2,117,2.8,2.8,RJ[1])
    x,y=MD[0]+5,MD[1]-2+w*.5+b;ma(l);brazo(l,b,1,BLA,MD[0],MD[1]+b,7.6);l.p([(x+cos(i*pi/3+.3)*19,y+sin(i*pi/3+.3)*19) for i in range(6)],CK[2]);l.p([(x-1.6+cos(i*pi/3+.3)*16.6,y-1.6+sin(i*pi/3+.3)*16.6) for i in range(6)],CK[1]);l.e(x-6,y-8,5,3.4,CK[0]);[l.e(x+q,y+r,2.6,2.4,CUE[3]) for q,r in((-7,2),(5,-7),(7,5),(-1,9),(0,-1))]
    bd(l);torso(l,b,BLA,25,20,99);pel(l,b,[(-12,68),(10,68),(14,80),(20,82),(23,107),(-25,107),(-21,82),(-15,80)],ROS[1]);pel(l,b,[(-9,83),(7,83),(14,101),(-16,101)],BLA[0]);l.r(CX-21,82+b,CX+20,85+b,ROS[2]);[l.e(CX-22+i*7,107+b,4,2.8,BLA[0 if i<5 else 1]) for i in range(7)];l.r(CX-3,86+b,CX+1,97+b,RJ[1]);l.r(CX-6,89+b,CX+4,94+b,RJ[1])
    hd(l);pel(l,b,[(-33,40),(31,40),(32,56),(-34,56)],P[2]);hd(l);cabeza(l,b,SK1);cara(l,s,b,P[3],SK1,'')
    for d in(-1,1):Q=curva([(CX-1,58+b),(CX-1+d*8,61+b),(CX-1+d*17,61+b),(CX-1+d*22,57+b),(CX-1+d*19,55+b)],16);[l.e(x,y,2.8-i*.1,2.4-i*.08,P[1 if d<0 else 2]) for i,(x,y) in enumerate(Q)]
    l.p([(CX-6,62+b),(CX+4,62+b),(CX+2,65+b+3*s.m),(CX-4,65+b+3*s.m)],NG);l.r(CX-5,62+b,CX+3,62+b,BL)
    fleco(l,b,P,[(-33,46),(-30,34),(-22,38),(-14,31),(-4,38),(4,31),(13,38),(21,32),(27,38),(31,46)],16)
    [l.e(CX+x,y+b,r,r*.84,BLA[c]) for x,y,r,c in((16,-6,18,2),(-19,-6,18,1),(-1,-14,20,1),(-21,-9,12,0),(-5,-20,12,0),(13,-10,12,1))];pel(l,b,[(-30,2),(28,2),(31,20),(-33,20)],BLA[1]);pel(l,b,[(-30,2),(-20,2),(-22,20),(-33,20)],BLA[0]);pel(l,b,[(18,2),(28,2),(31,20),(20,20)],BLA[2]);[l.ln([(CX+x,4+b),(CX+x*1.05,14+b)],BLA[2]) for x in(-10,2,12)];pel(l,b,[(-34,17),(32,17),(33,27),(-35,27)],ROS[1]);l.r(CX-34,17+b,CX+4,18+b,ROS[0]);pel(l,b,[(19,17),(32,17),(33,27),(20,27)],ROS[2]);l.e(CX-1,22+b,4,4,RJ[1]);l.p([(CX-5,19+b),(CX-1,16+b),(CX+3,19+b)],HOJ[1])
    cue(l,66,.8,95);pel(l,b,[(-16,66),(-1,71),(14,66),(10,76),(-1,72),(-12,76)],RJ[1]);l.e(CX-1,71+b,3,3,RJ[2])
    mf(l);x,y=MI[0]-3,MI[1]+b;l.ln([(x+13,y+26),(x-17,y-46)],ROS[2],5);filo(l,x+9,y+17,x-13,y-36,7,SAC);l.p([(x-20,y-33),(x-7,y-38),(x-5,y-33),(x-18,y-28)],SAC[1]);[l.e(x+q,y+r,3.8,3.8,ROS[1]) for q,r in((13,26),(-17,-46))];brazo(l,b,-1,BLA,x,y,7.6)
    l.rr(x-10,y-8,x+10,y+8,ROS[1]);l.r(x-8,y-8,x+4,y-7,ROS[0]);l.r(x+7,y-6,x+10,y+7,ROS[2]);l.rr(x-12,y+0,x-3,y+6,ROS[0]);l.ln([(x-4,y-5),(x+4,y+3)],ROS[0]);l.ln([(x+4,y-5),(x-4,y+3)],ROS[0]);l.r(x-6,y+9,x+10,y+12,BLA[0]);l.r(x-6,y+10,x+10,y+10,RJ[1])
if __name__=='__main__':
    z=int(sys.argv[2]) if len(sys.argv)>2 else 3;N=list(V_);x0,x1,y0=CX-76,CX+72,60;w,h=(x1-x0)*z,(H-y0)*z;C=5 if z<4 else 2;v=Image.new('RGB',(C*w,-(-len(N)//C)*h),(118,112,150))
    for i,n in enumerate(N):
        a=cuadro(n,'idle',4)
        q=a.crop((x0,y0,x1,H)).resize((w,h),0);v.paste(q,(i%C*w,i//C*h),q)
        if len(sys.argv)>3:a.crop((92,50,280,234)).save(os.path.join(sys.argv[3],n.replace('v_','m_')+'.png'))
    v.save(sys.argv[1]);print(len(N),v.size)
