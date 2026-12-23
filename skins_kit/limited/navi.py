"""Skins de Navidad de las Limited: sus mismos cuadros vestidos. Usa las máscaras y rastreos que ya hacen los otros *2.py"""
from vt import *
import vt,pickle,os
from vt import _el
PA=lambda f,u=2:vt.P(f.W,f.H,u)
from math import atan2
OJ='#120a12'
def lim(c,n=2):   # quita pixeles sueltos que asoman del contorno
    a=np.array(c.i)
    for _ in range(n):
        m=a[...,3]>0;v=np.zeros(m.shape,int);v[1:]+=m[:-1];v[:-1]+=m[1:];v[:,1:]+=m[:,:-1];v[:,:-1]+=m[:,1:];a[m&(v<2)]=0
    c.i=Image.fromarray(a,'RGBA');c.d=ImageDraw.Draw(c.i);c.d.fontmode='1';return c
def raya(X,Y,p=7,k=1.,an=.5):return ((X+Y*k)/p%1)<an
def dulce(f,m,X,Y,p=9,k=1.,an=.5):   # bastón de dulce
    r=raya(X,Y,p,k,an);L=np.clip(f.L*1.25,0,1);f.pin(m&r,ramp(L,[(.1,'#7a0a1c'),(.35,'#d8203a'),(.6,'#f04a5a'),(.9,'#ff9aa4')]));f.pin(m&~r,ramp(L,[(.1,'#b89aa0'),(.35,'#f0e4e4'),(.6,'#ffffff')]))
RO=[(.1,'#4a0614'),(.25,'#8a1022'),(.42,'#c41c30'),(.60,'#e8364a'),(.80,'#f8606c'),(1,'#ff9a9a')]
VE=[(.1,'#062a1c'),(.25,'#0c4a2e'),(.42,'#167044'),(.60,'#279a5c'),(.80,'#5ac882'),(1,'#a8f0b8')]
OR=[(.1,'#1c0c04'),(.24,'#6a3208'),(.42,'#c07a18'),(.6,'#f0b02e'),(.8,'#ffde6a'),(1,'#fff8d0')]
PLU=[(.1,'#1a1626'),(.26,'#6a7498'),(.5,'#c4cce4'),(.72,'#eef2fc'),(.86,'#ffffff')]
def acebo(c,x,y,e=1):   # hojitas y bayas; x,y esquina
    return c.bm(["..g...g..","ggdg.gdgg",".gdgrgdg.","..grrrg..","...rwr...","....r...."] if e else [".g.g.","gdrdg",".rwr.","..r.."],x,y,dict(g='#2f9a4a',d='#176034',r='#e0243c',w='#ffb0b0'))
def orla(c,L,r=5,cs=('#ffffff','#dfe6f6','#aab6d6')):   # borde de peluche por una linea
    n=0
    for (x0,y0),(x1,y1) in zip(L,L[1:]):
        k=max(1,int(math.hypot(x1-x0,y1-y0)/(r*1.15)))
        for i in range(k):t=i/k;x,y=x0+(x1-x0)*t,y0+(y1-y0)*t;n+=1;c.e(x,y,r+(n%2)*.7,r*.92,cs[1])
    n=0
    for (x0,y0),(x1,y1) in zip(L,L[1:]):
        k=max(1,int(math.hypot(x1-x0,y1-y0)/(r*1.15)))
        for i in range(k):t=i/k;x,y=x0+(x1-x0)*t,y0+(y1-y0)*t;c.e(x-.8,y-1.4,r*.66,r*.5,cs[0]);c.px(x+r*.4,y+r*.5,cs[2])
    return c
def estr(c,x,y,r,o='#f0a020',y1='#ffd84a',w='#fff8d0',ori=1,ro=0.):
    P_=[(x+cos(-pi/2+ro+i*pi/5)*(r if i%2==0 else r*.46),y+sin(-pi/2+ro+i*pi/5)*(r if i%2==0 else r*.46)) for i in range(10)];c.p(P_,o);c.p([(x+(a-x)*.74-.6,y+(b-y)*.74-.8) for a,b in P_],y1);c.e(x-1,y-1.4,r*.2,r*.2,w);return c
def pompon(c,x,y,r):return c.e(x,y,r,r,'#c4cce4').e(x-.8,y-1,r*.84,r*.82,'#eef2fc').e(x-r*.3,y-r*.35,r*.42,r*.38,'#ffffff')
# ------------------------------------------------------------------ Brisa
def brisa(k='I',j=0,zz=0):
    import brisa2 as M
    Z=M.viste(k,j,1)[1];f=M.abre(k,j);X,Y=f.X,f.Y;W,H=f.W,f.H;q=lambda L:[(x+f.dx,y+f.dy) for x,y in L];ca,sa=cos(f.an),sin(f.an);qr=lambda L:[((x-84)*ca-(y-28)*sa+84+f.dx,(x-84)*sa+(y-28)*ca+28+f.dy) for x,y in L]
    f.pin(Z['azul'],[(.03,'#4a0614'),(.10,'#8a1022'),(.18,'#c41c30'),(.28,'#e8364a'),(.45,'#ff8a8a')]);f.pin(Z['tr'],PLU);f.pin(Z['rojo'],[(.1,'#0c3a24'),(.25,'#1c7a48'),(.4,'#36a862'),(.7,'#9ae8a8')])
    f.pin(Z['met'],[(.15,'#6a3208'),(.35,'#b8741c'),(.55,'#f0b42e'),(.8,'#ffe88a')]);f.pin(Z['vid'],[(.4,'#ff8a1e'),(.65,'#ffc83a'),(.85,'#fff0a0'),(1,'#ffffff')])
    pz=Z['pan']&(Y>f.ty+140);f.pin(pz,[(.03,'#2a0410'),(.12,'#6a0c1e'),(.22,'#a81c30'),(.4,'#d83a48')]);xm=78;bo=np.zeros((H,W),bool);bl=bo.copy()
    for m in(pz&(X<xm),pz&(X>=xm)):yy=np.where(m.sum(1)>4)[0];yb=yy[-1];bo|=m&(f.yy>yb-24);bl|=m&(f.yy>yb-29)&(f.yy<=yb-22)
    f.pin(bo,[(.03,'#0e0a12'),(.12,'#241c2a'),(.22,'#443a4e')]);f.o[bl]=K('#eef2fc');f.o[bl&(f.yy%4<2)&(f.xx%6<2)]=K('#b8c2de')
    g=Z['gorra'];o=f.fin();XR,YR=f.XR,f.YR;o[g&((YR<34)|(XR<30)|(XR>138))]=0;o[dil(g,2)&(YR<26)&(XR>12)&(XR<146)&~Z['pelo']&~Z['piel']]=0;f.pin(g,[(0,'#4a0614'),(.3,'#a8182c')])
    # gorro de Santa: bola hacia atrás
    c=PA(f).p(qr([(30,42),(34,20),(46,2),(66,-10),(90,-12),(112,-4),(128,12),(138,36),(134,44),(84,38)]),'#c41c30').som('#e8364a',qr([(38,24),(50,4),(68,-6),(92,-9),(110,-2),(96,2),(70,6),(52,24)])).som('#8a1022',qr([(104,-4),(130,12),(140,40),(118,38),(116,16)]))
    c.p(qr([(66,-10),(50,-14),(32,-10),(18,2),(10,16),(16,24),(26,14),(40,8),(54,10),(62,4)]),'#c41c30').som('#e8364a',qr([(64,-9),(50,-13),(34,-9),(22,0),(14,12),(24,6),(38,-2),(54,-2)])).som('#8a1022',qr([(18,24),(26,14),(40,8),(54,10),(62,4),(60,0),(40,3),(24,10)]));lim(c).ori('#1c060c');som=c.sale(W,H)
    c=pompon(PA(f),*qr([(13,24)])[0],10).ori('#2a2438');som=pega(som,c.sale(W,H))
    c=orla(PA(f),qr([(22,42),(36,46),(60,43),(84,40),(108,42),(134,47),(144,44)]),7.4).ori('#2a2438');som=pega(som,c.sale(W,H))
    # lentes de aviadora sobre el peluche
    x,y=qr([(84,27)])[0];c=PA(f).ln(qr([(34,34),(58,27),(84,25),(112,27),(134,34)]),'#5a2c18',3)
    for d in(-15,15):c.e(x+d,y,12,9.5,'#7a3a10').e(x+d,y,10.6,8.2,'#f0b42e').e(x+d,y,8,6,'#1a6a8a').e(x+d-1,y-1,6.4,4.6,'#3ab4d8').p([(x+d-6,y+2),(x+d-1,y-5),(x+d+2,y-5),(x+d-3,y+3)],'#c8f6ff')
    c.r(x-3,y-2,x+2,y+1,'#ffe88a').ori('#1c060c');som=pega(som,c.sale(W,H));pega(o,som)
    c=PA(f);acebo(c,*q([(66,102)])[0],0);pega(o,c.sale(W,H),~Z['piel'])
    # vivo de peluche al frente y cascabel
    c=PA(f)
    for i in range(6):c.e(*q([(80+i*.4,104+i*6)])[0],4.2,3.8,'#c4cce4')
    for i in range(6):c.e(*q([(79+i*.4,103+i*6)])[0],3.6,3,'#ffffff')
    pega(o,c.sale(W,H),f.on&~Z['rojo']&~Z['pelo']&~Z['piel']&(Y>100)&(Y<142))
    # cinturón negro con hebilla
    ha,hb_,hc=M.hem(k,j);xl,xr=M.lado(f);hy=lambda x:ha*(x-75)**2+hb_*(x-75)+hc;cu=(Z['azul']|Z['tr']|Z['pan'])&(X>=xl-3)&(X<=xr+3);yh=hy(X)
    ban=cu&(Y>yh-9)&(Y<yh-2);o[ban]=(*K('#1a1420'),255);bf=cu&(Y>=yh-2)&(Y<yh+5);o[bf]=(*K('#eef2fc'),255);o[bf&(Y>yh+2)]=(*K('#b8c2de'),255);xb=(xl+xr)/2;yb=hy(xb)-5;c=PA(f).bm(["yyyy","y..y","y..y","yyyy"],*q([(xb-4,yb-4)])[0],dict(y='#ffd04a'));pega(o,c.sale(W,H));return (o,Z) if zz else o
# ------------------------------------------------------------------ Freya
def garra(k='I',j=0,zz=0):
    import garra2 as M
    M.PT=44;Z=M.viste(k,j,1)[1];f=M.abre(k,j);X,Y=f.X,f.Y;W,H=f.W,f.H;q=lambda L:[(x+f.dx,y+f.dy) for x,y in L]
    f.pin(Z['pelo'],[(.10,'#3a140a'),(.18,'#7a3014'),(.25,'#b45a22'),(.32,'#e08a38'),(.42,'#ffc270')]);f.pin(Z['fur'],[(.45,'#7a86ac'),(.62,'#c4cce4'),(.78,'#eef2fc'),(.92,'#ffffff')])
    f.pin(Z['met'],[(.2,'#123a5c'),(.42,'#2a7ab0'),(.52,'#4ab0e0'),(.62,'#8adcf8'),(.72,'#c4f2ff'),(.85,'#eafcff'),(.95,'#ffffff')]);f.pin(Z['hb'],OR)
    C=Z['cue'];qt=k=='I' or (k=='A' and (j<2 or j>45)) or (k=='S' and j<7) or (k=='U' and j<6);cen=(X>190)&(X<260)&(Y>108)&(Y<160);man=C&M.pol(f,[(226,150),(256,128),(262,120),(272,112),(284,112),(268,140),(236,182),(218,178)]) if qt else C&~cen&(Y<180);bot=C&(Y>176)&~man;tor=C&~man&~bot;ar=Z['piel']&(Y>112)&(Y<158)&((X>194)&(X<258) if not qt else True)
    mano=ar&(M.pol(f,[(224,134),(262,118),(278,132),(262,152),(238,170),(222,160)])) if qt else np.zeros_like(ar);cam=ar&~mano;cam&=~((Y<121)&(abs(X-226)<15));pie=((Z['piel']&(Y<(192 if qt else 200))&(X>176)&(X<290))|(Z['cue']&~man&(Y<=180)&(qt|(Y<150))))&(Y>=158)&~M.pol(f,[(224,134),(262,118),(278,132),(262,152),(240,168),(222,160)]) if qt else ((Z['piel']&(Y<206)&(X>170)&(X<290)&(Y>=160)))
    def cuadros(m,k0):   # cuadros de leñadora: rojo, vino y negro con hilo claro
        a,b_=((X+3)//2).astype(int)%8,((Y+1)//2).astype(int)%8;A,B_=a<4,b_<4;Lm=np.clip((f.L-k0[0])/(k0[1]-k0[0]),0,1);R=[ramp(Lm,[(0,'#7a0c1c'),(.5,'#d8283c'),(1,'#ff6a6a')]),ramp(Lm,[(0,'#3a0812'),(.5,'#861426'),(1,'#b83448')]),ramp(Lm,[(0,'#12080e'),(.5,'#2c1620'),(1,'#54303e')])];f.pin(m,np.where((A&B_)[...,None],R[2],np.where((A|B_)[...,None],R[1],R[0])))
    cuadros(cam,(.35,.74));cuadros(tor&(Y<158),(.08,.34))
    Lj=np.where(Z['piel'],np.clip((f.L-.3)/.45,0,1),np.clip((f.L-.08)/.28,0,1));f.pin(pie,ramp(Lj,[(0,'#101c3c'),(.4,'#22407a'),(.75,'#3a68b0'),(1,'#6a9ae0')]))
    f.pin(bot,[(.10,'#1c100c'),(.18,'#4a2816'),(.26,'#7a4826'),(.36,'#b07840')]);f.pin(man,[(.08,'#1c0e08'),(.16,'#5a3218'),(.24,'#96602e'),(.32,'#c88e4a'),(.42,'#f0c07a')])
    if (k=='S' and j>24) or (k=='U' and j>11):
        ext=~((abs(X-226)<54)&(Y>30)&(Y<206));gor=(cv2.morphologyEx(man.astype(np.uint8),cv2.MORPH_OPEN,_el(6))>0)&(X>262)&(Y>140);gor=dil(gor,2)&man;f.pin(gor,[(.05,'#123a5c'),(.14,'#2a7ab0'),(.24,'#4ab0e0'),(.36,'#8adcf8'),(.5,'#eafcff')]);man&=~gor
        nf=dil(Z['fu'],3)&(Z['pelo']|man|Z['piel']|Z['fur']|Z['lin'])&ext&(f.s>.45)&(f.v>.25);Z['fu']=Z['fu']|nf
    f.pin(Z['fu'],[(.2,'#123a7a'),(.38,'#1c6ac0'),(.5,'#3aa0e8'),(.6,'#74d0fc'),(.72,'#b0ecff'),(.84,'#e0fbff'),(.95,'#ffffff')]);f.pin(Z['cy'],[(.35,'#1c5ab0'),(.52,'#3a90e0'),(.66,'#6ac8fa'),(.78,'#a4e8ff'),(.88,'#dcf8ff'),(.95,'#ffffff')])
    al0=f.al.copy();o=f.fin();tr_=(Z['fu']|Z['cy'])&(al0<215);o[...,3][tr_]=al0[tr_];c=PA(f);l_,cs=cc(Z['met'],420)
    for t_ in cs[:2]:
        x,y=t_[6],t_[7]
        if qt:x,y=q([(284,132)])[0]
        for i in range(3):a_=i*pi/3+.3+(0 if qt else j*.05);c.ln([(x-cos(a_)*10,y-sin(a_)*10),(x+cos(a_)*10,y+sin(a_)*10)],'#ffffff')
        c.e(x,y,3,3,'#1c5a8a')
        if qt:break
    pega(o,c.sale(W,H),Z['met'])
    # cinto con hebilla de oro y cascabeles
    c=PA(f).p(q([(194,146),(224,152),(242,150),(242,156),(224,159),(194,153)]),'#241418').bm(["yyyy","y..y","yyyy"],*q([(212,148)])[0],dict(y='#ffd04a'));pega(o,c.sale(W,H),(C|Z['hb'])&~man)
    # gorro verde de nieve con vuelta de peluche
    c=PA(f).p(q([(186,58),(186,34),(198,16),(218,6),(242,7),(258,18),(268,36),(270,58),(228,50)]),'#167044').som('#2fae62',q([(190,42),(202,18),(220,9),(242,9),(230,18),(212,28),(204,48)])).som('#0c4a2e',q([(248,9),(260,18),(272,58),(254,54),(254,30)]))
    for i in range(6):x0=196+i*13;c.ln(q([(x0,48),(228+(x0-228)*.45,10)]),'#0f5a38')
    for i in range(13):x0=190+i*6;y0=38-9*sin(pi*(i+.5)/13);c.px(*q([(x0,y0-(2 if i%2 else 0))])[0],'#ffffff').px(*q([(x0+2,y0+(0 if i%2 else -2))])[0],'#ffffff').px(*q([(x0,y0-10-(2 if i%2 else 0))])[0],'#f04a5a').px(*q([(x0+2,y0-10+(0 if i%2 else -2))])[0],'#f04a5a')
    lim(c).ori('#06180e');t=c.sale(W,H);c=orla(PA(f),q([(180,60),(194,54),(212,50),(230,49),(248,51),(264,57),(274,62)]),7.6).ori('#2a2438');t=pega(t,c.sale(W,H));c=pompon(PA(f),*q([(230,-3)])[0],13).ori('#2a2438');t=pega(c.sale(W,H),t)
    c=PA(f);acebo(c,*q([(236,37)])[0]);t=pega(t,c.ori('#12240e').sale(W,H));tp=dil(Z['met'],1)|((Z['fu']|Z['cy'])&(al0>150)&(cv2.blur((Z['fu']|Z['cy']).astype(np.float32),(9,9))>.5));pega(o,t,~tp)
    return (o,Z) if zz else o
# ------------------------------------------------------------------ Aurora
def ovillo(k='I',j=0,zz=0):
    import ovillo2 as M
    Z=M.viste(k,j,1)[1];f=M.abre(k,j);X,Y=f.X,f.Y;W,H=f.W,f.H;b=B4(H,W);q=lambda L:[(x+f.dx,y+f.dy) for x,y in L]
    r=np.hypot((X-112)/1.05,(Y-60));u=np.clip((r-66)/34,0,1)*(((Y>74)&(abs(X-112)>26))|(X<54)|(Y>112));R1=ramp(f.L,[(.30,'#8a7a9a'),(.45,'#b8a4c0'),(.55,'#dccadc'),(.65,'#f2e4ee'),(.74,'#fff6fa'),(.9,'#ffffff')]);R2=ramp(f.L,[(.30,'#7a0a24'),(.45,'#b81a38'),(.55,'#e0304c'),(.65,'#f4566a'),(.74,'#ff8492'),(.9,'#ffc4c8')]);rz=raya(X,Y,19,.55,.5);f.pin(Z['pelo'],R1);f.pin(Z['pelo']&(u>.42)&rz,R2);f.pin(Z['pelo']&(u>.42)&(u<=.5)&rz,ramp(f.L,[(.30,'#a04a60'),(.55,'#ff9aa8'),(.74,'#ffd0d4'),(.9,'#ffffff')]))
    dulce(f,Z['palo'],X,Y,13,1.);f.pin(Z['copo'],[(.35,'#8a94b8'),(.5,'#c4cce4'),(.62,'#eef2fc'),(.75,'#ffffff')]);f.pin(Z['bola'],[(.3,'#0c4a2e'),(.45,'#167044'),(.58,'#2fae62'),(.72,'#6ad88a'),(.85,'#c0ffc8')]);f.pin(Z['hilo'],[(.25,'#0c4a2e'),(.45,'#2fae62'),(.6,'#7ae89a'),(.8,'#dcffe0')]);dulce(f,Z['agu'],X,Y,9,-1.)
    sw=Z['blu']|Z['man'];Lw=np.clip((f.L-.4)*1.5,0,1);S1=ramp(Lw,[(.0,'#5a0a18'),(.35,'#a01628'),(.6,'#d0283c'),(.8,'#e84052'),(1,'#f86a74')]);S2=ramp(Lw,[(0,'#8a94b8'),(.5,'#e0e6f4'),(.8,'#ffffff')]);S3=ramp(Lw,[(0,'#0c3a24'),(.5,'#1c7a48'),(1,'#4ac07a')])
    f.pin(sw,S1);xi=((X-112)//2).astype(int);yi=((Y-100)//2).astype(int);pe=(Z['man']|(Z['blu']&(abs(X-112)<30)))&(Y<134);ma_=Z['blu']&~pe;de=Z['man']&(Y>=134)
    zi=np.abs(xi%6-3)
    for y0,S in((5,S2),(8,S3),(13,S2)):f.pin(pe&(yi-y0==(zi>1).astype(int)),S)
    f.pin(ma_&((Y//2).astype(int)%7<1),S2);f.pin(ma_&((Y//2).astype(int)%7==3)&(xi%2==0),S3)
    f.pin(de,ramp(Lw,[(0,'#8a94b8'),(.35,'#c4cce4'),(.6,'#eef2fc'),(1,'#ffffff')]));bo_=de&~ero(cv2.morphologyEx(de.astype(np.uint8),cv2.MORPH_CLOSE,_el(3))>0,2);f.pin(bo_,S1)
    for cx in(-8,0,8):
        for dx,dy in((0,0),(1,1),(-1,1),(1,-1),(-1,-1),(2,0),(-2,0),(0,2),(0,-2)):f.pin(de&~bo_&(xi==cx+dx)&(yi==23+dy),S1 if cx else S3)
    f.pin(Z['fal'],[(.2,'#062a1c'),(.38,'#0f5434'),(.5,'#1c7a48'),(.65,'#46b070')]);f.pin(Z['bota'],[(.08,'#2a1410'),(.18,'#5a2e1e'),(.3,'#8a5030')]);f.pin(Z['mag'],ramp(f.L*.35+f.v*.65-f.s*.35,[(.15,'#14663a'),(.38,'#2fae62'),(.52,'#74dc92'),(.66,'#bcf6c4'),(.80,'#fff4b8'),(.93,'#ffffff')]));al0=f.al.copy();o=f.fin();tr_=Z['mag']&(al0<215);o[...,3][tr_]=al0[tr_];r_=np.where((Z['fal']).sum(1)>8)[0];yb=r_[-1]
    m=Z['fal']&(f.yy>yb-5);o[m]=(*K('#eef2fc'),255);o[m&(f.xx%6<2)]=(*K('#b8c2de'),255)
    # aguja de bastones, cuello alto y gorro con pompón
    c=PA(f).p(q([(94,101),(132,101),(134,110),(92,110)]),'#e84052')
    for x in range(94,134,4):c.ln(q([(x,102),(x,109)]),'#a01628')
    c.ori('#2a060e');pega(o,c.sale(W,H),(Z['blu']|Z['man']|Z['lin']|Z['piel'])&(Y>99))
    c=PA(f).p(q([(66,40),(68,18),(80,0),(100,-10),(124,-10),(144,0),(156,18),(158,40),(112,32)]),'#c41c30').som('#e8364a',q([(72,24),(84,4),(102,-7),(120,-8),(106,2),(92,14),(86,34)])).som('#8a1022',q([(130,-8),(146,0),(158,18),(162,42),(140,38),(140,14)]))
    for x,y in((78,14),(92,2),(110,-3),(128,1),(144,12),(84,24),(102,13),(120,13),(138,24)):c.bm([".w.","www",".w."],*q([(x-3,y-3)])[0],dict(w='#ffffff'))
    c.ori('#1c060c');t=c.sale(W,H);c=PA(f)
    c.p(q([(60,36),(76,29),(94,25),(112,24),(130,25),(148,29),(164,36),(164,46),(146,41),(112,37),(78,41),(60,46)]),'#eef2fc').som('#c4cce4',q([(60,42),(78,37),(112,33),(146,37),(164,42),(164,48),(60,48)]))
    for i in range(14):x=64+i*7.4;y=33-9*sin(pi*(x-60)/104);c.ln(q([(x,y),(x,y+9)]),'#b8c2de')
    t=pega(t,c.ori('#2a2438').sale(W,H));t=pega(pompon(PA(f),*q([(112,-18)])[0],12).ori('#2a2438').sale(W,H),t);c=PA(f);acebo(c,*q([(132,22)])[0]);t=pega(t,c.ori('#12240e').sale(W,H))
    pega(o,t,~(Z['copo']|Z['palo'])|(X>62));return (o,Z) if zz else o
# ------------------------------------------------------------------ Bridget
def brigid(k='I',j=0,zz=0):
    import brigid2 as M
    M.PT=74;Z=M.viste(k,j,1)[1];f=M.abre(k,j);X,Y=f.X,f.Y;W,H=f.W,f.H;q=lambda L:[(x+f.dx,y+f.dy) for x,y in L];M.mascaras(f,k,j)
    AZ=[(.12,'#06081c'),(.35,'#0a1440'),(.60,'#16286e'),(.74,'#2440a0'),(.86,'#3458c8'),(.95,'#4a74e4'),(1,'#6a92f4')];BL=[(.12,'#120e1e'),(.34,'#3a3c58'),(.5,'#8a94b8'),(.7,'#c4cce4'),(.86,'#eef2fc'),(.95,'#ffffff')]
    T=Z['traje']&(Y>101)&~((Y<107)&(abs(X-81)>20));pa=T&(Y>138);f.pin(T&~pa,AZ);f.pin(pa,BL);pe=T&(Y>106)&(Y<136)&(abs(X-81)<13);f.pin(pe,[(.35,'#5a0a1a'),(.6,'#a81a2e'),(.86,'#e0304c'),(1,'#f8606c')]);NE=[(.3,'#0e0a14'),(.6,'#241c30'),(.85,'#40364e'),(1,'#5e5270')];f.pin(Z['bota'],NE);f.pin(Z['vu'],OR);f.pin(Z['gu'],BL);f.pin(Z['puno'],OR)
    f.pin(Z['mono'],[(.1,'#5a0a1a'),(.3,'#c8203a'),(.5,'#f04a5a')]);t=f.t;r=((t+f.n*1.2)/11%1)<.5;f.pin(Z['hoja']&r,[(.12,'#1c060c'),(.4,'#a01628'),(.7,'#e8304a'),(1,'#ff7a86')]);f.pin(Z['hoja']&~r,[(.12,'#1c060c'),(.42,'#c0a8b0'),(.7,'#ffffff')])
    f.pin(Z['care'],VE);f.pin(Z['malla'],VE);o=f.fin()
    # corona navideña en lugar de careta
    if f.mc:
        x,y=f.mc[0]-1,f.mc[1];c=PA(f);n=16
        for i in range(n):a=i*2*pi/n;c.e(x+cos(a)*11,y+sin(a)*16.5,6.6,6,'#0c4a2e')
        for i in range(n):a=i*2*pi/n+.2;px,py=x+cos(a)*11,y+sin(a)*16.5;c.e(px-.6,py-1,4.4,3.6,'#1f8a4e' if i%2 else '#279a5c').px(px-2,py-2,'#7ae89a')
        for i in range(5):a=i*2*pi/5-.6;c.e(x+cos(a)*12,y+sin(a)*17,2.2,2.2,'#f0304a').px(x+cos(a)*12-1,y+sin(a)*17-1,'#ffc0c0')
        c.e(x,y,5.5,9.5,'#14203a').ori('#06180e');c2=PA(f).bm(["rr...rr","rlr.rlr","rrryrrr","rlr.rlr","rr.r.rr","..r.r.."],x-7,y+9,dict(r='#e0243c',l='#ff8a8a',y='#ffd04a')).ori('#2a060e');pega(o,pega(c.sale(W,H),c2.sale(W,H)),~(Z['hoja']|Z['puno']))
    # galones, botones, charreteras y chapetas
    c=PA(f)
    for y in(110,118,126):c.ln(q([(70,y),(93,y)]),'#ffd04a').px(*q([(74,y)])[0],'#fff8d0').px(*q([(88,y)])[0],'#fff8d0').px(*q([(70,y+2)])[0],'#c07a18').px(*q([(93,y+2)])[0],'#c07a18')
    c.r(*q([(64,134)])[0],*q([(99,138)])[0],'#ffffff').r(*q([(78,133)])[0],*q([(85,139)])[0],'#ffd04a').r(*q([(80,135)])[0],*q([(83,137)])[0],'#a81a2e');pega(o,c.sale(W,H),T)
    c=PA(f).bm(['..yyyy.','.ywwyyg','yygygyg','y.y.y.y'],*q([(50,103)])[0],dict(y='#ffd04a',g='#f0a020',w='#fff8d0')).bm(['.yyyy..','gyywwy.','gygygyy','y.y.y.y'],*q([(96,103)])[0],dict(y='#ffd04a',g='#f0a020',w='#fff8d0')).ori(OJ);pega(o,c.sale(W,H),Z['traje']|(Z['lin']&(Y>102)))
    c=PA(f).bm(['.pp.','pppp','.pp.'],*q([(54,83)])[0],dict(p='#ff8a90')).bm(['.pp.','pppp','.pp.'],*q([(102,83)])[0],dict(p='#ff8a90'));pega(o,c.sale(W,H),Z['piel'])
    # morrión alto con penacho
    c=PA(f).p(q([(48,24),(44,-14),(58,-20),(80,-22),(102,-20),(116,-14),(112,24),(80,30)]),'#16286e').som('#2440a0',q([(52,22),(48,-16),(66,-22),(70,24)])).som('#0a1440',q([(98,-22),(118,-14),(114,26),(98,28)]))
    c.p(q([(42,-16),(58,-22),(80,-24),(102,-22),(118,-16),(117,-9),(102,-14),(80,-16),(58,-14),(43,-9)]),'#ffd04a').som('#f0a020',q([(43,-10),(58,-16),(80,-18),(102,-16),(117,-10),(117,-6),(43,-6)]))
    c.ln(q([(49,4),(62,12),(80,15),(98,12),(111,4)]),'#ffd04a',2);estr(c,*q([(80,1)])[0],10)
    lim(c).ln(q([(43,-6),(58,-12),(80,-14),(102,-12),(117,-6)]),'#6a3208').ori('#06081c');t=c.sale(W,H)
    c=PA(f).p(q([(36,28),(48,18),(66,15),(94,15),(112,18),(126,28),(120,36),(100,30),(80,28),(60,30),(42,36)]),'#1a1428').som('#4a3e62',q([(44,24),(52,19),(66,16),(94,16),(108,19),(94,19),(66,19)])).ln(q([(46,30),(62,25),(80,23),(98,25),(116,30)]),'#ffd04a');lim(c).ori('#06081c');t=pega(t,c.sale(W,H))
    c=PA(f)
    for y,rr,cl in((-26,5,'#ffffff'),(-32,6.5,'#ffffff'),(-39,8,'#f8606c'),(-46,7.5,'#e0304c'),(-52,5,'#c41c30')):c.e(*q([(80+sin(y*.12)*2,y)])[0],rr,rr*.95,cl)
    c.ln(q([(79,-50),(79,-28)]),'#ffb0b0').ori('#2a060e');t=pega(c.sale(W,H),t);pega(o,t)
    return (o,Z) if zz else o
# ------------------------------------------------------------------ Astra
def palo_astra(f,m,k,j,rt):   # el baston sale de la punta: se busca su direccion y se marca lo delgado
    fino=m&~(cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,_el(6))>0);dx,dy=f.xx-f.tp[0],f.yy-f.tp[1];B=(0,0,0)
    P_=np.nonzero(fino&(rt>14)&(rt<120));px,py=P_[1]-f.tp[0],P_[0]-f.tp[1]
    for a in np.linspace(0,2*pi,180,endpoint=False):
        ca,sa=cos(a),sin(a)
        for of in(-10,-6,-3,0,3,6,10):
            d=np.abs(-px*sa+py*ca-of);n=int(((d<4)&(px*ca+py*sa>0)).sum())-abs(of)*2
            if n>B[0]:B=(n,a,of)
    n,a,of=B;ca,sa=cos(a),sin(a);d=np.abs(-dx*sa+dy*ca-of);t=dx*ca+dy*sa;return m&(d<5.6)&(t>10)&((t<56)|fino)
def astra(k='I',j=0,zz=0):
    import astra2 as M
    M.PT=32
    Z=M.viste(k,j,1)[1];f=M.abre(k,j);X,Y,h,s,v=f.X,f.Y,f.h,f.s,f.v;W,H=f.W,f.H;b=B4(H,W);q=lambda L:[(x+f.dx,y+f.dy) for x,y in L];G=Z['gen'];mo=np.clip((h-222)/34,0,1)*(h<335)*(s>.10)
    li=G&(Y>118)&(abs(X-116)<60)&(mo<.4)&~((X<84)&(Y<140))&~((X>148)&(Y<132));rt=np.hypot(f.xx-f.tp[0],f.yy-f.tp[1]);cab=((X-117)/64.)**2+((Y-66)/62.)**2<1
    mg=G&(((h>165)&(h<205)&(s>.50)&(v>.70))|((s<.12)&(v>.93)))&(mo<.3);mg=(cv2.blur(mg.astype(np.float32),(11,11))>.24)&G&~cab&~(cv2.blur((f.on&(f.L<.2)).astype(np.float32),(9,9))>.10) if (k=='S' and j>23) or (k=='U' and j>14) else np.zeros_like(G);ma=G&((rt<34)&~cab&(((h>165)&(h<205)&(s>.3)&(v>.6))|((s<.14)&(v>.9)))|(f.al<200))|mg
    R1=ramp(f.L,[(.12,'#04241a'),(.26,'#0a4a2c'),(.40,'#127040'),(.54,'#1f9a54'),(.66,'#46c472'),(.80,'#9af0a8')]);R2=ramp(f.L,[(.12,'#3a5a7a'),(.24,'#7a9cc0'),(.38,'#b4d0e8'),(.52,'#e0f0fc'),(.66,'#ffffff')])
    f.pin(G,grad(np.maximum(mo*1.1,np.clip((Y-112)/46,0,1)*(abs(X-116)>24)),R1,R2,b,4));f.pin(ma,ramp(np.maximum(f.L,v*.86),[(.4,'#c07a18'),(.6,'#f0b02e'),(.8,'#ffde6a'),(1,'#fffbe0')]))
    f.pin(li,[(.12,'#5a2a06'),(.24,'#9a5a10'),(.38,'#d0901e'),(.54,'#f4bc3a'),(.70,'#ffe07a'),(.86,'#fffbe0')])
    m=Z['mar'];f.pin(m,[(.05,'#2a040e'),(.09,'#6a0c1e'),(.13,'#a8182e'),(.18,'#d42c40'),(.25,'#f0525c'),(.34,'#ff9a94')]);st=palo_astra(f,m,k,j,rt);rj=(rt/11%1)<.5;Ls=np.clip(f.L*3,0,1);f.pin(st&rj,ramp(Ls,[(.1,'#7a0a1c'),(.45,'#d8203a'),(.8,'#f85a68')]));f.pin(st&~rj,ramp(Ls,[(.1,'#b89aa0'),(.45,'#f0e4e4'),(.8,'#ffffff')]))
    f.pin(m&(Y<28)&(X>82)&(X<150)&~st,[(.05,'#0a140e'),(.2,'#0a4a2c')]);nv=m&(abs(X-116)<62)&(Y>96);r_=np.where(nv.sum(1)>4)[0];yb=r_[-1] if len(r_) else H-4;lar=(k=='S' and j>25) or (k=='U' and (j>33 or 7<j<18));bo=m&(f.yy>yb-17)&(X>(52 if lar else 84))&(X<(176 if lar else 146))&((Y>150) if k in 'IA' else True);f.pin(bo,[(.05,'#04241a'),(.10,'#0c4a2e'),(.16,'#1c7a48'),(.25,'#46b070')]);f.pin(Z['clip'],OR);f.pin(Z['lin'],[(0,'#0a140e'),(.2,'#12201a')]);o=f.fin()
    c=PA(f).p(q([(82,26),(90,19),(100,13),(112,10),(122,10),(134,13),(144,19),(152,26),(140,24),(94,24)]),'#1f9a54').som('#127040',q([(84,26),(92,20),(100,18),(134,18),(142,22),(150,27)])).ori('#0a140e');pega(o,c.sale(W,H),(f.al<30)|(f.L<.16)&(Y<27))
    pe=(G&~li&~ma)|(f.al<30)&(Y<30);ve=m&(Y>96)&~bo&~st&(abs(X-117)<44)
    # nieve que se junta arriba del pelo: sigue su orilla
    hs=(o[...,3]>90)&(X>70)&(X<164)&(Y<74)&~ma&~Z['ojo'];tp_=np.where(hs.any(0),np.argmax(hs,0),9999)[None,:];tp_=cv2.medianBlur(np.minimum(tp_,999).astype(np.float32),5);xs=(f.xx//2*2-f.dx-117)/2.;de=4+np.floor((3.2*np.abs(np.sin(xs*.30))+2.2*np.abs(np.sin(xs*.13+1)))/2)*2;de=np.where(abs(X-117)>34,de*.75,de)
    sn=hs&(f.yy>=tp_+2)&(f.yy<tp_+4+de)&~Z['piel'];sb=hs&(f.yy>=tp_+4+de)&(f.yy<tp_+6+de)&~Z['piel'];o[sn]=(*K('#ffffff'),255);o[sn&(f.yy>=tp_+2+de)]=(*K('#cfe2f4'),255);o[sb]=(*K('#0a4a2c'),255)
    # guirnalda que da vueltas por el pelo y esferas
    c=PA(f);LS=[[(78+78*i/16,56-25*sin(pi*i/16)**.8) for i in range(17)],[(142+34*i/8,104+7*sin(pi*i/8)-5*i/8) for i in range(9)]]
    for L in LS:c.ln(q(L),'#f0b02e',2).ln(q([(x,y-1) for x,y in L]),'#ffe88a')
    pega(o,c.sale(W,H),pe);c=PA(f);EC=(('#e0243c','#ffb0b0','#8a1022'),('#ffc02e','#fff8d0','#c07a18'),('#3a8af0','#c0e4ff','#1c4aa0'),('#f060d0','#ffd8f6','#a02a90'))
    for i,(x,y) in enumerate(((84,47),(95,37),(108,31),(126,31),(139,37),(150,47),(70,96),(64,116),(151,108),(166,107))):a,l,d_=EC[(i*3)%4];c.e(*q([(x,y+5)])[0],4.6,4.6,d_).e(*q([(x-.6,y+4.4)])[0],3.8,3.8,a).px(*q([(x-2,y+3)])[0],l if (j//5+i)%3 else '#ffffff');c.px(*q([(x,y+3)])[0],l) if (j//5+i)%3==0 else 0
    pega(o,c.sale(W,H),dil(pe,1)&~Z['piel']&~Z['ojo']&~dil(st,1))
    # vestido de regalo: liston de oro, copos y peluche
    c=PA(f)
    for x,y in((92,118),(136,120),(98,150),(140,154),(110,168),(86,162),(150,166)):c.bm([".w.","www",".w."],*q([(x-3,y-3)])[0],dict(w='#fff0f0'))
    pega(o,c.sale(W,H),ve);r_=np.where((m&~st).any(0))[0]
    c=PA(f).bm(["rr...rr","rlr.rlr","rrryrrr","rlr.rlr","r.r.r.r"],*q([(110,99)])[0],dict(r='#f0b02e',l='#fff0a0',y='#fffbe0')).ori('#5a2a06');pega(o,c.sale(W,H),~Z['piel']|(Y>97))
    c=PA(f);[c.e(*q([(x,110+abs(x-117)*.12)])[0],3.6,3.2,'#ffffff' if i%2 else '#dfe6f6') for i,x in enumerate(range(94,142,5))];
    c=estr(PA(f),*q([(117,-1)])[0],21).ori('#6a3208');gl=(j/(40 if k=='I' else 24)*(1 if k=='I' else 2))%1
    if gl<.3:l_=20*sin(gl/.3*pi);x,y=q([(117,-1)])[0];c.p([(x-l_,y),(x,y-1.6),(x+l_,y),(x,y+1.6)],'#fffbe0').p([(x,y-l_),(x+1.6,y),(x,y+l_),(x-1.6,y)],'#fffbe0')
    pega(o,c.sale(W,H));x,y=f.tp;ro=0. if k=='I' else .2*sin(j*.5);bri=(k=='A' and 25<j<36) or (k=='S' and 23<j<50) or (k=='U' and 16<j<50);c=estr(PA(f),x,y+4,17+(3 if bri else 0),ro=ro).ori('#6a3208')
    if bri:l_=22+5*sin(j*1.1);c.p([(x-l_,y+4),(x,y+2.4),(x+l_,y+4),(x,y+5.6)],'#fff6c0').p([(x,y+4-l_),(x+1.6,y+4),(x,y+4+l_),(x-1.6,y+4)],'#fff6c0')
    pega(o,c.sale(W,H));return (o,Z) if zz else o
# ------------------------------------------------------------------ Mary (rejilla de 4)
def mary(k='I',j=0,zz=0):
    import mary2 as M
    M.PT=30;Z=M.viste(k,j,1)[1];f=V('mary',k,j,(0,M.PT,0,0));hd=M.P_[k,j][0][1];cd=M.P_[k,j][1][1] if k=='I' else M.P_[k,j][2][1];X=f.xx;Y=f.yy-M.PT-cd;W,H=f.W,f.H;b=B4(H,W,4);y0=M.PT+hd;yc=M.PT+cd
    f.pin(Z['pelo'],[(.3,'#7a3410'),(.52,'#c87024'),(.66,'#f0a840'),(.78,'#ffd67a'),(.92,'#fff6d8')]);A=ramp(f.L,[(.3,'#5a6a94'),(.72,'#a8bede'),(.86,'#e4f0fc'),(.96,'#ffffff')]);A2=ramp(f.L,[(.3,'#8a5210'),(.72,'#e0a02e'),(.86,'#ffd05a'),(.96,'#ffeaa0')]);u=np.clip((abs(X-82)-62)/14,0,1);f.pin(Z['al'],grad(u,A,A2,b,4))
    f.pin(Z['ves'],[(.3,'#2a0410'),(.7,'#7a0c22'),(.80,'#a81830'),(.90,'#d02a40'),(.97,'#e23a4c'),(1,'#f04a58')]);f.pin(Z['zap'],[(.3,'#2a0410'),(.8,'#a81830'),(1,'#d83246')]);f.pin(Z['tr'],OR);f.pin(Z['lin'],[(0,'#1c0a10'),(.2,'#2a1218')]);o=f.fin();o[Z['halo']|(dil(Z['halo'],4)&Z['lin']&(f.yy<y0+33))]=0;o[(f.yy<y0+34)&(f.yy>=y0-20)&(o[...,:3].max(2)>70)]=0;o[(f.yy<y0+30)]=0
    n=lambda:PA(f,4);c=n()
    # corona de acebo en lugar de halo, con estrella
    for i in range(18):a=i*2*pi/18;c.e(81+cos(a)*29,20+y0+sin(a)*8,5.4,4.6,'#0f5434')
    for i in range(18):a=i*2*pi/18+.2;c.px(81+cos(a)*29-1,18+y0+sin(a)*8,'#2fae62' if i%2 else '#1c7a48')
    for i,a in enumerate((.5,1.3,2.1,2.9,3.8,5.6)):c.px(81+cos(a)*29,20+y0+sin(a)*8,'#f0304a')
    c.ori('#06180e');t=c.sale(W,H);c=n()
    c.r(68,26+y0,94,29+y0,'#0f5434')
    for i,(x,y) in enumerate(((56,6),(80,2),(104,6))):
        c.bm(["w","w","d"],x,y-4+y0,dict(w='#ffffff',d='#d0d8ec'))
    c.ori('#3a1a10');t=pega(t,c.sale(W,H));c=n()
    for i,(x,y) in enumerate(((56,6),(80,2),(104,6))):fl=(i+(j//4 if k=='I' else j//2))%2;c.bm(['.y.','oyo','.w.'] if fl else ['y..','oy.','.w.'],x-4,y-16+y0,dict(y='#ffd84a',o='#ff9a2a',w='#fff8d0'))
    t=pega(t,c.sale(W,H));c=n().bm(['rr.rr','rlylr','r...r'],72,24+y0,dict(y='#ffd04a',r='#e0243c',l='#ff8a94'));t=pega(t,c.sale(W,H));t=np.roll(t,-4,0);pega(o,t)
    # peluche del vestido, moño del pelo y estrella del pecho
    m=Z['ves'];c=n();[c.px(x,176+yc-(4 if k!='I' else 0),'#ffffff' if (x//4)%2 else '#c4cce4') for x in range(56,112,4)];pega(o,c.sale(W,H),dil(Z['ves']|Z['tr'],3));c=n();[c.px(x,132+yc,'#ffffff' if (x//4)%2 else '#dfe6f6') for x in range(56,112,4)];pega(o,c.sale(W,H),dil(Z['ves']|Z['tr'],2)&~Z['pc'])
    c=n().bm(["rr.rr","rlylr","rr.rr","r...r"],32,80+yc,dict(r='#d0203c',l='#ff7a86',y='#ffd04a')).ori('#2a060e');pega(o,c.sale(W,H));c=n().bm([".y.","ywy",".y."],76,140+yc,dict(y='#ffc83a',w='#fff8d0'));pega(o,c.sale(W,H),dil(Z['ves'],2));c=n().bm(["g.g",".r."],56,60+yc,dict(g='#2fae62',r='#f0304a')) if 0 else None
    return (o,Z) if zz else o
def corona_velas(W,H,x0,y0,k,j):   # corona de acebo con velas; (x0,y0) = esquina del halo
    n=lambda:PA(type('F',(),dict(W=W,H=H)),4);c=n()
    for i in range(18):a=i*2*pi/18;c.e(x0+81+cos(a)*29,20+y0+sin(a)*8,5.4,4.6,'#0f5434')
    c.r(x0+68,26+y0,x0+94,29+y0,'#0f5434')
    for i in range(18):a=i*2*pi/18+.2;c.px(x0+81+cos(a)*29-1,18+y0+sin(a)*8,'#2fae62' if i%2 else '#1c7a48')
    for i,a in enumerate((.5,1.3,2.1,2.9,3.8,5.6)):c.px(x0+81+cos(a)*29,20+y0+sin(a)*8,'#f0304a')
    c.ori('#06180e');t=c.sale(W,H);c=n()
    for i,(x,y) in enumerate(((56,6),(80,2),(104,6))):c.bm(["w","w","d"],x0+x,y-4+y0,dict(w='#ffffff',d='#d0d8ec'))
    c.ori('#3a1a10');t=pega(t,c.sale(W,H));c=n()
    for i,(x,y) in enumerate(((56,6),(80,2),(104,6))):fl=(i+j//2)%2;c.bm(['.y.','oyo','.w.'] if fl else ['y..','oy.','.w.'],x0+x-4,y-16+y0,dict(y='#ffd84a',o='#ff9a2a',w='#fff8d0'))
    t=pega(t,c.sale(W,H));c=n().bm(['rr.rr','rlylr','r...r'],x0+72,24+y0,dict(y='#ffd04a',r='#e0243c',l='#ff8a94'));return np.roll(pega(t,c.sale(W,H)),-4,0)
def mary_s(k='S',j=0,zz=0):   # hoja de su pose de habilidad y ulti
    import mary3 as M
    Z=M.viste('S',j,1)[1];a=M.cu(j).copy();f=type('F',(),{})();f.H,f.W=M.BH,M.BW;H,W=f.H,f.W;h,s,v=hsv(a);f.L=a[...,:3].mean(2)/255;f.al=a[...,3];f.on=f.al>90;f.yy,f.xx=np.mgrid[0:H,0:W];f.o=a[...,:3].astype(float);f.pin=lambda m,R:V.pin(f,m,R)
    (hx,hy,_),(dx,dy,_)=M.PS[j];hy=round(hy/2)*2;X,Y=f.xx-dx,f.yy-dy;b=B4(H,W,4);n=lambda:PA(f,4)
    f.pin(Z['pelo'],[(.3,'#7a3410'),(.52,'#c87024'),(.66,'#f0a840'),(.78,'#ffd67a'),(.92,'#fff6d8')]);A=ramp(f.L,[(.3,'#5a6a94'),(.72,'#a8bede'),(.86,'#e4f0fc'),(.96,'#ffffff')]);A2=ramp(f.L,[(.3,'#8a5210'),(.72,'#e0a02e'),(.86,'#ffd05a'),(.96,'#ffeaa0')]);r=np.hypot(X-144,(Y-210)*1.1);u=np.clip((r-96)/26,0,1);f.pin(Z['al'],grad(u,A,A2,b,4))
    f.pin(Z['ves'],[(.3,'#2a0410'),(.7,'#7a0c22'),(.80,'#a81830'),(.90,'#d02a40'),(.97,'#e23a4c'),(1,'#f04a58')]);f.pin(Z['zap'],[(.3,'#2a0410'),(.8,'#a81830'),(1,'#d83246')]);f.pin(Z['tr'],OR);f.pin(Z['lin'],[(0,'#1c0a10'),(.2,'#2a1218')])
    f.pin(Z['mag'],ramp(np.where(f.al>200,(1-s)*(.35+.65*v),(1-s)*.6),[(.10,'#b06a10'),(.32,'#f0a82a'),(.52,'#ffd45a'),(.70,'#ffeea0'),(.82,'#fffbe0'),(.93,'#ffffff')]))
    al0=f.al.copy();o=V.fin(f);t_=Z['mag']&(al0<230);o[...,3][t_]=al0[t_];q=Z['halo']|(dil(Z['halo'],4)&Z['lin']);q&=~Z['mag'];o[q]=0
    y0=90+hy;x0=60+hx;t=corona_velas(W,H,x0,y0,'S',j);o=np.where((o[...,3:]<60)&(t[...,3:]>0),t,o);lb=~(Z['mag']&(al0>60))&~Z['arm'];pega(o,t,lb&~Z['pelo'])
    c=n();[c.px(x+dx,(275 if j<21 else 270)+dy,'#ffffff' if (x//4)%2 else '#c4cce4') for x in range(120,172,4)];pega(o,c.sale(W,H),dil(Z['ves']|Z['tr'],3)&lb);c=n();[c.px(x+dx,219+dy,'#ffffff' if (x//4)%2 else '#dfe6f6') for x in range(118,176,4)];pega(o,c.sale(W,H),dil(Z['ves']|Z['tr'],2)&~Z['pc']&lb)
    c=n().bm(["rr.rr","rlylr","rr.rr","r...r"],94+dx,166+dy,dict(r='#d0203c',l='#ff7a86',y='#ffd04a')).ori('#2a060e');pega(o,c.sale(W,H),lb&(dil(Z['pelo'],4)|~f.on|(Z['al']&(j<5)))&~(Z['al']&(j>4)));c=n().bm([".y.","ywy",".y."],138+dx,230+dy,dict(y='#ffc83a',w='#fff8d0'));pega(o,c.sale(W,H),dil(Z['ves'],2)&lb);return (o,Z) if zz else o
# ------------------------------------------------------------------ Lana
def tope_lana(LV,P_,j):   # altura de la cabeza por donde empieza el pelo
    t=lambda i:int(np.nonzero((LV.zonas('s',i,P_)[1]==LV.ID['pelo']).sum(1)>14)[0][0]);return P_['s']['hy'][0]+t(j)-t(0)
def lana(k='I',j=0,zz=0):
    p=os.environ.get('LN_DIR','/home/claude/heroes/skins_kit/lana_luna')
    if p not in sys.path:sys.path.append(p)
    import importlib.util as iu
    global _LV,_LP
    try:_LV
    except NameError:sp=iu.spec_from_file_location('lnv',p+'/viste.py');_LV=iu.module_from_spec(sp);sp.loader.exec_module(_LV);_LP=_LV.prep()
    LV=_LV;ID=LV.ID;K_=k.lower();a,R=LV.zonas(K_,j,_LP);PX,PT=(44 if K_ in 'ia' else 10),34;a=np.pad(a,((PT,0),(PX,0),(0,0)));R=np.pad(R,((PT,0),(PX,0)));q_=_LP[K_];hx,hy,ch,gx,gy=(q_[n][j] for n in('hx','hy','ch','gx','gy'));dx,dy=hx+PX,hy+PT
    if K_=='s' and 8<j<29:dy=tope_lana(LV,_LP,j)+PT
    f=type('F',(),{})();f.H,f.W=R.shape;f.yy,f.xx=np.mgrid[0:f.H,0:f.W];f.X,f.Y=f.xx-dx,f.yy-dy;f.L=a[...,:3].mean(2)/255;f.al=a[...,3];f.on=f.al>90;f.o=a[...,:3].astype(float);f.pin=lambda m,S:V.pin(f,m,S);z=lambda *n:np.isin(R,[ID[t] for t in n]);X,Y=f.X,f.Y;W,H=f.W,f.H;q=lambda L:[(x+dx,y+dy) for x,y in L]
    f.pin(z('ves'),[(.25,'#3a1408'),(.48,'#8a4418'),(.62,'#b8662a'),(.76,'#dc8c40'),(.90,'#f8b86a')]);f.pin(z('man'),[(.4,'#a08060'),(.7,'#e8d4b0'),(.86,'#fbeed4'),(1,'#fffaf0')]);dulce(f,z('palo'),X,Y,13,1.);f.pin(z('bota'),[(.12,'#1c0e0a'),(.25,'#3a1e14'),(.36,'#5a3220'),(.6,'#8a5434')]);f.pin(z('lazo'),[(.3,'#0c4a2e'),(.6,'#1f8a4e'),(1,'#7ae89a')]);f.pin(z('pom'),PLU)
    f.pin(z('cab'),[(.3,'#5a0a18'),(.55,'#a81a2e'),(.75,'#e0304c'),(.92,'#ff7a86')]);f.pin(z('pelo'),[(.3,'#6a5a6a'),(.62,'#b8a4ac'),(.78,'#e4d4d4'),(.87,'#f8eeea'),(1,'#ffffff')]);f.pin(z('ovej'),[(.3,'#4a2410'),(.62,'#8a5226'),(.80,'#b8783a'),(.91,'#d89c58'),(1,'#f0c488')]);f.pin(z('lin'),[(0,'#160a0a'),(.2,'#24120e')]);f.pin(z('efec'),[(.2,'#c07a18'),(.45,'#f0b02e'),(.65,'#ffde6a'),(.82,'#fff6c0'),(.95,'#ffffff')])
    o=np.dstack([np.clip(f.o,0,255),np.where(f.al>200,255,f.al)]).astype(np.uint8);ln=~dil(z('palo','pom'),2)
    c=PA(f)
    for x,y in((52,126),(60,136),(46,146),(58,150),(70,158),(118,150),(126,144),(122,160),(132,128),(142,132),(50,158),(110,162)):c.e(*q([(x,y)])[0],2.6,2.2,'#fff0d8')
    pega(o,c.sale(W,H),z('ves'))
    # ---- cascabel que lanza, estelas doradas y el tramo de baston que el cuadro corta
    if (z('bola')).sum()>120:
        yy,xx=np.nonzero(z('bola'));x,y,rb=(xx.min()+xx.max())/2,(yy.min()+yy.max())/2,max(np.ptp(yy),np.ptp(xx))/2+1;c=PA(f).e(x,y,rb,rb,'#c07a18').e(x-1,y-1,rb-1.6,rb-1.6,'#f0b02e').e(x-2,y-3,rb*.62,rb*.55,'#ffde6a').e(x-4,y-5,rb*.26,rb*.24,'#fffbe0').ln([(x-rb+3,y+3),(x+rb-3,y+3)],'#7a3a08').r(x-1,y+3,x+1,y+rb-3,'#7a3a08').ori('#4a2008');pega(o,c.sale(W,H),dil(z('bola'),2)&~z('piel'))
    # peluche de la falda
    v=LV.T[K_,j]['ves'];sk=z('ves','man')&(f.yy>v[3]+PT-34)&(f.xx<(199 if K_=='u' else 129)+PX);sk=cv2.morphologyEx(sk.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((7,7)))>0;l_,cs=cc(sk,30);sk=(l_==max(cs,key=lambda t:t[5])[0])&(f.yy>v[3]+PT-30) if cs else sk;cols=np.where(sk.any(0))[0]
    if len(cols)>40 and not(K_=='u' and 32<j<38):
        yb=np.full(W,-1.);yb[cols]=H-1-np.argmax(sk[::-1,cols],0);xa,xb_=cols[0],cols[-1];ok=yb[xa:xb_+1];ok=np.where(ok<0,np.nan,ok);n_=np.arange(len(ok));ok=np.interp(n_,n_[~np.isnan(ok)],ok[~np.isnan(ok)]);ok=cv2.blur(cv2.medianBlur(ok.astype(np.float32).reshape(1,-1),5),(11,1)).ravel()
        L=[(xa+2+(xb_-xa-4)*i/10,ok[int(np.clip(2+(xb_-xa-4)*i/10,0,len(ok)-1))]-1) for i in range(11)];c=orla(PA(f),L,5).ori('#2a1a14');pega(o,c.sale(W,H),ln&~z('ovej','piel'))
    # bufanda roja con cascabel
    X0=hx+93.5+PX;Y0=ch+PT+3;c=PA(f).p([(X0-28,Y0-3),(X0,Y0+4),(X0+28,Y0-3),(X0+26,Y0+7),(X0,Y0+13),(X0-26,Y0+7)],'#d8243a').som('#a01428',[(X0-28,Y0+4),(X0,Y0+9),(X0+28,Y0+4),(X0+26,Y0+14),(X0-26,Y0+14)]).p([(X0+10,Y0+8),(X0+20,Y0+6),(X0+23,Y0+26),(X0+13,Y0+27)],'#d8243a').som('#ffffff',[(X0+11,Y0+15),(X0+22,Y0+14),(X0+22,Y0+17),(X0+12,Y0+18)]).ori('#2a060e');pega(o,c.sale(W,H),ln&~z('piel','boca')|(f.yy>Y0+2)&ln)
    c=PA(f).e(X0-2,Y0+13,6.4,6.4,'#f0b02e').e(X0-3,Y0+11.6,4.2,3.8,'#ffe88a').ln([(X0-7,Y0+14),(X0+3,Y0+14)],'#7a3a08').px(X0-2,Y0+16,'#7a3a08').ori('#4a2008');pega(o,c.sale(W,H),ln)
    if K_=='a' and j>11 and gx+PX<PX+4:
        pl=z('palo')&(f.xx<PX+60);cq=np.where(pl.any(0))[0]
        if len(cq):
            xa=cq[0]+4;ya=np.where(pl[:,xa])[0].mean();gx_,gy_=gx+PX,gy+PT;c=PA(f);L=[(xa+6,ya),(gx_+13,gy_+(ya-gy_)*.25)];an_=atan2(L[0][1]-L[1][1],L[0][0]-L[1][0]);G=[(gx_+cos(an_+t)*13,gy_+sin(an_+t)*13) for t in np.linspace(0,-4.1,14)];c.ln(L+G,'#d8203a',5);m=np.array(c.i)[...,3]>0;Yg,Xg=np.mgrid[0:m.shape[0],0:m.shape[1]];c.m(m&(((Xg+Yg)//3)%2==0),'#fff0f0').ori('#1c060c');t=c.sale(W,H);o=np.where((o[...,3:]<200)&(t[...,3:]>0),t,o)
    # nariz roja
    np_=q([(92,79)])[0];cr=LV.T[K_,j]['cara']
    if K_=='s' and 8<j<28 and cr:np_=(cr[0]+PX+(cr[2]-cr[0])*.60-4,cr[1]+PT+(cr[3]-cr[1])*.56-4)
    c=PA(f).bm(['.rr.','rwrr','rrrr','.dd.'],*np_,dict(r='#f0243c',w='#ffd0d0',d='#b01028')).ori('#5a0a18');pega(o,c.sale(W,H),ln)
    # astas con cascabeles y orejas
    c=PA(f)
    for d,x0 in((-1,66),(1,104)):
        c.ln(q([(x0-d*3,15),(x0+d*8,-8),(x0+d*10,-24)]),'#7a4a24',4).ln(q([(x0+d*6,-6),(x0+d*22,-12),(x0+d*27,-24)]),'#7a4a24',3).ln(q([(x0+d*9,-17),(x0+d*1,-27)]),'#7a4a24',3);c.ln(q([(x0-d*3-1,13),(x0+d*8-1,-9),(x0+d*10-1,-23)]),'#b07a42').ln(q([(x0+d*8,-8),(x0+d*22,-13)]),'#b07a42')
    c.ori('#1c0e08')
    for i,(x,y) in enumerate(((60,2),(56,-10),(48,-8),(39,-16),(57,-22),(64,-24),(110,2),(114,-10),(122,-8),(131,-16),(113,-22),(106,-24))):a,l=(('#ff3a4a','#ffd0d0'),('#ffd04a','#fffbe0'),('#4ac8ff','#e0f8ff'),('#7aff8a','#f0fff0'))[i%4];c.e(*q([(x,y)])[0],3,3.4,a).px(*q([(x-1,y-2)])[0],l)
    t=c.sale(W,H);c=PA(f)
    for d,x0 in((-1,46),(1,124)):c.p(q([(x0-d*6,24),(x0-d*2,12),(x0+d*8,4),(x0+d*20,2),(x0+d*28,8),(x0+d*22,18),(x0+d*8,26)]),'#a8662e').som('#f0c0a0',q([(x0+d*2,18),(x0+d*8,9),(x0+d*22,6),(x0+d*18,15),(x0+d*8,21)]))
    c.ori('#1c0e08');t=pega(t,c.sale(W,H));pega(o,t,(f.al<60)|(Y<16)|z('lin')&(Y<30))
    c=PA(f);acebo(c,*q([(76,6)])[0]);pega(o,c.ori('#12240e').sale(W,H))
    # la ovejita, de renito
    LV.OV or LV.ovejas(_LP);x1,y0=LV.OV[K_][j];x1+=PX;y0+=PT;c=PA(f)
    for d,x0 in((-1,x1-19),(1,x1-9)):c.ln([(x0,y0+2),(x0+d*3,y0-7),(x0+d*3,y0-13)],'#7a4a24',2).ln([(x0+d*3,y0-6),(x0+d*9,y0-10)],'#7a4a24',2)
    c.ori('#1c0e08');pega(o,c.sale(W,H),~z('palo'));c=PA(f).e(x1-1,y0+15,3.6,3.2,'#f0243c').px(x1-3,y0+13,'#ffd0d0').ori('#5a0a18').ln([(x1-26,y0+24),(x1-12,y0+26)],'#d8243a',2).px(x1-18,y0+28,'#ffd04a');pega(o,c.sale(W,H));return (o,R) if zz else o
if __name__=='__main__':
    L=sys.argv[1].split(',');zz=int(sys.argv[2]);I=[]
    for n in L:
        o=globals()[n]();im=Image.fromarray(o);bb=im.getbbox();im=im.crop(bb);h=im.height;O=Image.new('RGB',((im.width+16)*zz,250*zz),(88,120,132));O.paste(im.resize((im.width*zz,h*zz),0),(8*zz,(246-h)*zz),im.resize((im.width*zz,h*zz),0));I.append(O)
    W_=sum(i.width for i in I);S=Image.new('RGB',(W_,250*zz));x=0
    for i in I:S.paste(i,(x,0));x+=i.width
    S.save('/tmp/sk/nv.png');print(S.size)
