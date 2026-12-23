"""Skins de Navidad de las Limited: sus mismos cuadros vestidos. Usa las máscaras y rastreos que ya hacen los otros *2.py"""
from vt import *
import vt,pickle,os
from vt import _el
PA=lambda f,u=2:vt.P(f.W,f.H,u)
OJ='#120a12'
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
    pz=Z['pan']&(Y>f.ty+140);f.pin(pz,[(.03,'#2a1418'),(.12,'#4a2228'),(.22,'#6a343a')]);xm=78;bo=np.zeros((H,W),bool);bl=bo.copy()
    for m in(pz&(X<xm),pz&(X>=xm)):yy=np.where(m.sum(1)>4)[0];yb=yy[-1];bo|=m&(f.yy>yb-24);bl|=m&(f.yy>yb-29)&(f.yy<=yb-22)
    f.pin(bo,[(.03,'#0e0a12'),(.12,'#241c2a'),(.22,'#443a4e')]);f.o[bl]=K('#eef2fc');f.o[bl&(f.yy%4<2)&(f.xx%6<2)]=K('#b8c2de')
    g=Z['gorra'];o=f.fin();XR,YR=f.XR,f.YR;o[g&((YR<34)|(XR<30)|(XR>138))]=0;o[dil(g,2)&(YR<26)&(XR>12)&(XR<146)&~Z['pelo']&~Z['piel']]=0;f.pin(g,[(0,'#4a0614'),(.3,'#a8182c')])
    # gorro de Santa: bola hacia atrás
    c=PA(f).p(qr([(30,42),(34,20),(46,2),(66,-10),(90,-12),(112,-4),(128,12),(138,36),(134,44),(84,38)]),'#c41c30').som('#e8364a',qr([(38,24),(50,4),(68,-6),(92,-9),(110,-2),(96,2),(70,6),(52,24)])).som('#8a1022',qr([(104,-4),(130,12),(140,40),(118,38),(116,16)]))
    c.p(qr([(66,-10),(50,-14),(32,-10),(18,2),(10,16),(16,24),(26,14),(40,8),(54,10),(62,4)]),'#c41c30').som('#e8364a',qr([(64,-9),(50,-13),(34,-9),(22,0),(14,12),(24,6),(38,-2),(54,-2)])).som('#8a1022',qr([(18,24),(26,14),(40,8),(54,10),(62,4),(60,0),(40,3),(24,10)])).ori('#1c060c');som=c.sale(W,H)
    c=pompon(PA(f),*qr([(13,24)])[0],10).ori('#2a2438');som=pega(som,c.sale(W,H))
    c=orla(PA(f),qr([(22,42),(36,46),(60,43),(84,40),(108,42),(134,47),(144,44)]),7.4).ori('#2a2438');som=pega(som,c.sale(W,H))
    # lentes de aviadora sobre el peluche
    x,y=qr([(84,27)])[0];c=PA(f).ln(qr([(34,34),(58,27),(84,25),(112,27),(134,34)]),'#5a2c18',3)
    for d in(-15,15):c.e(x+d,y,12,9.5,'#7a3a10').e(x+d,y,10.6,8.2,'#f0b42e').e(x+d,y,8,6,'#1a6a8a').e(x+d-1,y-1,6.4,4.6,'#3ab4d8').p([(x+d-6,y+2),(x+d-1,y-5),(x+d+2,y-5),(x+d-3,y+3)],'#c8f6ff')
    c.r(x-3,y-2,x+2,y+1,'#ffe88a').ori('#1c060c');som=pega(som,c.sale(W,H));pega(o,som)
    c=PA(f);acebo(c,*q([(66,102)])[0],0);pega(o,c.sale(W,H),~Z['piel'])
    # cinturón negro con hebilla
    ha,hb_,hc=M.hem(k,j);xl,xr=M.lado(f);hy=lambda x:ha*(x-75)**2+hb_*(x-75)+hc;cu=(Z['azul']|Z['tr']|Z['pan'])&(X>=xl-3)&(X<=xr+3);yh=hy(X)
    ban=cu&(Y>yh-9)&(Y<yh-2);o[ban]=(*K('#1a1420'),255);bf=cu&(Y>=yh-2)&(Y<yh+5);o[bf]=(*K('#eef2fc'),255);o[bf&(Y>yh+2)]=(*K('#b8c2de'),255);xb=(xl+xr)/2;yb=hy(xb)-5;c=PA(f).bm(["yyyy","y..y","y..y","yyyy"],*q([(xb-4,yb-4)])[0],dict(y='#ffd04a'));pega(o,c.sale(W,H));return (o,Z) if zz else o
# ------------------------------------------------------------------ Freya
def garra(k='I',j=0,zz=0):
    import garra2 as M
    M.PT=44;Z=M.viste(k,j,1)[1];f=M.abre(k,j);X,Y=f.X,f.Y;W,H=f.W,f.H;q=lambda L:[(x+f.dx,y+f.dy) for x,y in L]
    f.pin(Z['pelo'],[(.10,'#3a140a'),(.18,'#6a2a12'),(.25,'#9a4a1e'),(.32,'#c8702e'),(.42,'#f0a85a')]);f.pin(Z['fur'],[(.45,'#8a94b8'),(.62,'#c4cce4'),(.78,'#eef2fc'),(.92,'#ffffff')])
    f.pin(Z['met'],[(.2,'#143048'),(.42,'#2a6a94'),(.52,'#4aa0cc'),(.62,'#86d0f0'),(.72,'#b8ecff'),(.85,'#e6faff'),(.95,'#ffffff')]);f.pin(Z['hb'],OR)
    C=Z['cue'];man=C&(X>236)&(Y<150)|C&M.pol(f,[(226,150),(256,128),(262,140),(236,176),(220,170)]);man&=~((X>262)&(Y<128)&(X<276)&(Y>100));bot=C&(Y>176);cin=C&(Y>143)&(Y<152)&(X<232)&~man;tor=C&~man&~bot
    a,b=(X+2)//10%2,(Y+4)//10%2;Lm=np.clip(f.L*2.6,0,1);cua=np.where((a+b==2)[...,None],ramp(Lm,[(.2,'#120a10'),(.6,'#2e1a22'),(1,'#5a3a44')]),np.where((a+b==1)[...,None],ramp(Lm,[(.2,'#3a0812'),(.6,'#8a1626'),(1,'#c04050')]),ramp(Lm,[(.2,'#7a1020'),(.6,'#d8283c'),(1,'#ff7a7a')])));f.pin(tor,cua);ax_=((X-226)*(120-182)-(Y-182)*(265-226))/math.hypot(39,62);pal=man&(abs(ax_)<8);gua=man&~pal
    f.pin(bot,[(.10,'#1c100c'),(.18,'#3a2218'),(.26,'#5e3a26'),(.36,'#8a5a38')]);f.pin(man,[(.08,'#1c0e08'),(.16,'#5a3218'),(.24,'#96602e'),(.32,'#c88e4a'),(.42,'#f0c07a')]);f.pin(cin,[(.1,'#1a1018'),(.3,'#4a3a44')])
    o=f.fin();c=PA(f)
    # copo pintado en el hacha
    x,y=q([(284,132)])[0]
    for i in range(3):a_=i*pi/3+.3;c.ln([(x-cos(a_)*9,y-sin(a_)*9),(x+cos(a_)*9,y+sin(a_)*9)],'#ffffff')
    c.e(x,y,2,2,'#2a6a94');pega(o,c.sale(W,H),Z['met'])
    # gorro tejido verde con vuelta blanca y pompón
    c=PA(f).p(q([(186,58),(188,34),(200,18),(220,9),(240,10),(256,20),(266,38),(268,58),(228,50)]),'#167044').som('#279a5c',q([(192,40),(204,20),(222,12),(240,12),(230,20),(212,30),(204,48)])).som('#0c4a2e',q([(246,12),(258,20),(270,58),(252,54),(252,30)]))
    for i in range(5):x0=200+i*13;c.ln(q([(x0-(2-i)*-1.5,46),(x0+(2-i)*3.4,16)]),'#0f5a38')
    for i in range(6):c.bm(["r.r",".r."],*q([(192+i*12.5,38-3*sin(pi*(i+.5)/6)*2)])[0],dict(r='#f04a5a'))
    c.ori('#06180e');t=c.sale(W,H);c=orla(PA(f),q([(180,60),(194,54),(212,50),(230,49),(248,51),(264,57),(274,62)]),7.6).ori('#2a2438');t=pega(t,c.sale(W,H));c=pompon(PA(f),*q([(230,-1)])[0],13).ori('#2a2438');t=pega(c.sale(W,H),t)
    # cascabeles
    c=PA(f);acebo(c,*q([(238,38)])[0]);t=pega(t,c.ori('#12240e').sale(W,H));pega(o,t,~(Z['met']|dil(Z['met'],1)))
    return (o,Z) if zz else o
# ------------------------------------------------------------------ Aurora
def ovillo(k='I',j=0,zz=0):
    import ovillo2 as M
    Z=M.viste(k,j,1)[1];f=M.abre(k,j);X,Y=f.X,f.Y;W,H=f.W,f.H;b=B4(H,W);q=lambda L:[(x+f.dx,y+f.dy) for x,y in L]
    r=np.hypot((X-112)/1.05,(Y-60));u=np.clip((r-66)/34,0,1)*(((Y>74)&(abs(X-112)>26))|(X<54)|(Y>112));R1=ramp(f.L,[(.30,'#8a7a9a'),(.45,'#b8a4c0'),(.55,'#dccadc'),(.65,'#f2e4ee'),(.74,'#fff6fa'),(.9,'#ffffff')]);R2=ramp(f.L,[(.30,'#7a0a24'),(.45,'#b81a38'),(.55,'#e0304c'),(.65,'#f4566a'),(.74,'#ff8492'),(.9,'#ffc4c8')]);f.pin(Z['pelo'],grad(u,R1,R2,b,5))
    dulce(f,Z['palo'],X,Y,13,1.);f.pin(Z['copo'],[(.35,'#8a94b8'),(.5,'#c4cce4'),(.62,'#eef2fc'),(.75,'#ffffff')]);f.pin(Z['bola'],[(.3,'#0c4a2e'),(.45,'#167044'),(.58,'#2fae62'),(.72,'#6ad88a'),(.85,'#c0ffc8')]);f.pin(Z['hilo'],[(.25,'#0c4a2e'),(.45,'#2fae62'),(.6,'#7ae89a'),(.8,'#dcffe0')]);dulce(f,Z['agu'],X,Y,9,-1.)
    sw=Z['blu']|Z['man'];Lw=np.clip((f.L-.4)*1.5,0,1);S1=ramp(Lw,[(.0,'#5a0a18'),(.35,'#a01628'),(.6,'#d0283c'),(.8,'#e84052'),(1,'#f86a74')]);S2=ramp(Lw,[(0,'#8a94b8'),(.5,'#e0e6f4'),(.8,'#ffffff')]);S3=ramp(Lw,[(0,'#0c3a24'),(.5,'#1c7a48'),(1,'#4ac07a')])
    f.pin(sw,S1);xi=((X-112)//2).astype(int);yi=((Y-100)//2).astype(int);zi=np.abs(xi%6-3);cu=Z['man']|(Z['blu']&(abs(X-112)<30))
    for y0,S in((14,S2),(17,S3),(29,S2),(32,S3),(35,S2)):f.pin(cu&(yi-y0==(zi>1).astype(int)+(zi>2)),S)
    co=[(0,0),(1,0),(-1,0),(0,1),(0,-1),(2,2),(-2,-2),(2,-2),(-2,2),(3,0),(-3,0),(0,3),(0,-3)]
    for cx in range(-24,25,8):
        for dx,dy in co:f.pin(cu&(xi==cx+dx)&(yi==24+dy),S2)
    f.pin(Z['blu']&~cu&((Y//6).astype(int)%3==0),S2)
    f.pin(Z['fal'],[(.2,'#062a1c'),(.38,'#0f5434'),(.5,'#1c7a48'),(.65,'#46b070')]);f.pin(Z['bota'],[(.08,'#2a1410'),(.18,'#5a2e1e'),(.3,'#8a5030')]);o=f.fin();r_=np.where((Z['fal']).sum(1)>8)[0];yb=r_[-1]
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
    T=Z['traje'];pa=T&(Y>138);f.pin(T&~pa,AZ);f.pin(pa,BL);pe=T&(Y>106)&(Y<136)&(abs(X-81)<13);f.pin(pe,[(.35,'#5a0a1a'),(.6,'#a81a2e'),(.86,'#e0304c'),(1,'#f8606c')]);NE=[(.3,'#0e0a14'),(.6,'#241c30'),(.85,'#40364e'),(1,'#5e5270')];f.pin(Z['bota'],NE);f.pin(Z['vu'],OR);f.pin(Z['gu'],BL);f.pin(Z['puno'],OR)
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
    c=PA(f).bm([".yyyy.","ygggyg","y.y.y."],*q([(46,106)])[0],dict(y='#ffd04a',g='#f0a020')).bm([".yyyy.","ygggyg","y.y.y."],*q([(97,106)])[0],dict(y='#ffd04a',g='#f0a020')).ori(OJ);pega(o,c.sale(W,H),Z['traje']|(Z['lin']&(Y>102)))
    c=PA(f).bm(['.pp.','pppp','.pp.'],*q([(54,83)])[0],dict(p='#ff8a90')).bm(['.pp.','pppp','.pp.'],*q([(102,83)])[0],dict(p='#ff8a90'));pega(o,c.sale(W,H),Z['piel'])
    # morrión alto con penacho
    c=PA(f).p(q([(48,24),(44,-14),(58,-20),(80,-22),(102,-20),(116,-14),(112,24),(80,30)]),'#16286e').som('#2440a0',q([(52,22),(48,-16),(66,-22),(70,24)])).som('#0a1440',q([(98,-22),(118,-14),(114,26),(98,28)]))
    c.p(q([(42,-16),(58,-22),(80,-24),(102,-22),(118,-16),(117,-9),(102,-14),(80,-16),(58,-14),(43,-9)]),'#ffd04a').som('#f0a020',q([(43,-10),(58,-16),(80,-18),(102,-16),(117,-10),(117,-6),(43,-6)]))
    c.ln(q([(49,4),(62,12),(80,15),(98,12),(111,4)]),'#ffd04a',2);estr(c,*q([(80,1)])[0],10)
    c.p(q([(38,26),(48,18),(80,15),(112,18),(124,26),(118,35),(80,27),(42,35)]),'#120c20').som('#4a3e62',q([(44,23),(52,19),(80,16),(104,18),(80,19),(52,22)])).ori('#06081c');t=c.sale(W,H)
    c=PA(f)
    for y,rr,cl in((-26,5,'#ffffff'),(-32,6.5,'#ffffff'),(-39,8,'#f8606c'),(-46,7.5,'#e0304c'),(-52,5,'#c41c30')):c.e(*q([(80+sin(y*.12)*2,y)])[0],rr,rr*.95,cl)
    c.ln(q([(79,-50),(79,-28)]),'#ffb0b0').ori('#2a060e');t=pega(c.sale(W,H),t);pega(o,t)
    return (o,Z) if zz else o
# ------------------------------------------------------------------ Astra
def astra(k='I',j=0,zz=0):
    import astra2 as M
    Z=M.viste(k,j,1)[1];f=M.abre(k,j);X,Y,h,s,v=f.X,f.Y,f.h,f.s,f.v;W,H=f.W,f.H;b=B4(H,W);q=lambda L:[(x+f.dx,y+f.dy) for x,y in L];G=Z['gen'];mo=np.clip((h-222)/34,0,1)*(h<335)*(s>.10)
    li=G&(Y>118)&(abs(X-116)<60)&(mo<.4)&~((X<84)&(Y<140))&~((X>148)&(Y<132));R1=ramp(f.L,[(.12,'#5a6a8a'),(.24,'#7a90b0'),(.38,'#a8c0d8'),(.52,'#d4e6f2'),(.66,'#f2faff'),(.80,'#ffffff')]);R2=ramp(f.L,[(.12,'#0c4a3a'),(.24,'#1a7a5a'),(.38,'#34a87c'),(.52,'#62d0a0'),(.64,'#96ecc0'),(.78,'#ccffe0')])
    f.pin(G,grad(np.maximum(mo*.9,np.clip((Y-104)/50,0,1)*.5*(abs(X-116)>24)),R1,R2,b,5));ma=G&(X<80)&(Y<78)&(((h>165)&(h<205)&(s>.3)&(v>.6))|((s<.14)&(v>.9))|(f.al<200));f.pin(ma,ramp(np.maximum(f.L,v*.86),[(.4,'#c07a18'),(.6,'#f0b02e'),(.8,'#ffde6a'),(1,'#fffbe0')]))
    f.pin(li,[(.12,'#4a0614'),(.24,'#7a0c1e'),(.38,'#a81428'),(.54,'#d0243a'),(.72,'#ee4656'),(.88,'#ff8a8e')])
    m=Z['mar'];st=m&(X<90)&(Y<196)&(X>64)&(Y<140);f.pin(m,[(.05,'#04241a'),(.09,'#0a4028'),(.13,'#14623c'),(.18,'#1f8450'),(.25,'#38aa6a'),(.34,'#7ae09a')]);dulce(f,m&(f.yy>f.tp[1]+16)&(abs(f.xx-(f.tp[0]+11+(f.yy-f.tp[1])*.05))<6),X,Y,14,1.);bo=m&(Y>164)&(X>84)&(X<146);f.pin(bo,[(.05,'#4a1a0c'),(.10,'#7a3218'),(.16,'#a8522a'),(.25,'#d8844a')]);f.pin(Z['clip'],OR);f.pin(Z['lin'],[(0,'#06180e'),(.2,'#0c2416')]);o=f.fin()
    # copete
    c=PA(f).p(q([(82,26),(90,19),(100,13),(112,10),(122,10),(134,13),(144,19),(152,26),(140,24),(94,24)]),'#f2faff').som('#d4e6f2',q([(84,26),(92,20),(100,18),(134,18),(142,22),(150,27)])).ori('#16243a');pega(o,c.sale(W,H),(f.al<30)|(f.L<.16)&(Y<27))
    ve=Z['mar']&(Y>98)&(X>80)&~bo
    # guirnalda dorada y esferas en el vestido
    c=PA(f)
    for y0,x0,x1,a in((118,92,146,6),(150,82,152,8),(166,84,154,6)):
        L=[(x0+(x1-x0)*i/14,y0+a*sin(pi*i/14)) for i in range(15)];c.ln(q(L),'#f0b02e',2)
        for i in range(0,15,2):c.px(*q([(L[i][0],L[i][1]-1)])[0],'#fff0a0')
    pega(o,c.sale(W,H),ve);c=PA(f)
    for x,y,cl in((98,110,1),(134,112,2),(104,130,3),(128,134,0),(96,146,0),(142,144,1),(112,142,2),(90,160,2),(126,158,3),(146,164,0),(108,162,1)):a,l=(('#e0243c','#ffb0b0'),('#ffc02e','#fff8d0'),('#3a8af0','#c0e4ff'),('#e060d0','#ffd0f4'))[cl];c.e(*q([(x,y)])[0],3.4,3.4,a).px(*q([(x-1,y-2)])[0],l)
    pega(o,c.sale(W,H),ve)
    # estrella de la punta, diadema de luces y estrella del bastón
    c=PA(f);L=[(80+74*i/12,46-20*sin(pi*i/12)**.8) for i in range(13)];c.ln(q(L),'#14623c',2)
    for i,(x,y) in enumerate(L[1:-1]):c.e(*q([(x,y+3)])[0],2.6,3,('#ff4a5a','#ffd04a','#4ac8ff','#7aff9a')[i%4]).px(*q([(x-1,y+1)])[0],'#ffffff')
    pega(o,c.ori('#06180e').sale(W,H),Z['gen']|Z['lin']|(f.al<30))
    c=estr(PA(f),*q([(117,1)])[0],19).ori('#6a3208');pega(o,c.sale(W,H));x,y=f.tp;c=estr(PA(f),x,y+4,16,ro=0.).ori('#6a3208');pega(o,c.sale(W,H))
    c=PA(f).bm(["rr...rr","rlr.rlr","rrryrrr","rlr.rlr","r.r.r.r"],*q([(110,99)])[0],dict(r='#e0243c',l='#ff9a9a',y='#ffd04a')).ori('#2a060e');pega(o,c.sale(W,H),~Z['piel']|(Y>97));return (o,Z) if zz else o
# ------------------------------------------------------------------ Mary (rejilla de 4)
def mary(k='I',j=0,zz=0):
    import mary2 as M
    Z=M.viste(k,j,1)[1];f=V('mary',k,j,(0,M.PT,0,0));hd=M.P_[k,j][0][1];cd=M.P_[k,j][1][1] if k=='I' else M.P_[k,j][2][1];X=f.xx;Y=f.yy-M.PT-cd;W,H=f.W,f.H;b=B4(H,W,4);y0=M.PT+hd;yc=M.PT+cd
    f.pin(Z['pelo'],[(.3,'#7a3410'),(.52,'#c87024'),(.66,'#f0a840'),(.78,'#ffd67a'),(.92,'#fff6d8')]);A=ramp(f.L,[(.3,'#5a6a94'),(.72,'#a8bede'),(.86,'#dceaf8'),(.96,'#ffffff')]);A2=ramp(f.L,[(.3,'#8a5210'),(.72,'#e0a02e'),(.86,'#ffd05a'),(.96,'#ffeaa0')]);u=np.clip((abs(X-82)-48)/26,0,1);f.pin(Z['al'],grad(u,A,A2,b,4))
    f.pin(Z['ves'],[(.3,'#2a0410'),(.76,'#a01838'),(.84,'#7a1030'),(.95,'#8a1434'),(1,'#a81c40')]);f.pin(Z['zap'],[(.3,'#2a1010'),(.8,'#8a4a24'),(1,'#a8602e')]);f.pin(Z['tr'],OR);f.pin(Z['lin'],[(0,'#1c0a10'),(.2,'#2a1218')]);o=f.fin();o[Z['halo']|(dil(Z['halo'],4)&Z['lin']&(f.yy<y0+33))]=0
    n=lambda:PA(f,4);c=n()
    # corona de acebo en lugar de halo, con estrella
    for i in range(18):a=i*2*pi/18;c.e(81+cos(a)*29,20+y0+sin(a)*8,5.4,4.6,'#0f5434')
    for i in range(18):a=i*2*pi/18+.2;c.px(81+cos(a)*29-1,18+y0+sin(a)*8,'#2fae62' if i%2 else '#1c7a48')
    for i,a in enumerate((.5,1.3,2.1,2.9,3.8,5.6)):c.px(81+cos(a)*29,20+y0+sin(a)*8,'#f0304a')
    c.ori('#06180e');t=c.sale(W,H);c=n().bm(["..y..",".ywy.","yywyy",".yyy.",".y.y."],72,2+y0,dict(y='#ffc83a',w='#fff8d0')).ori('#6a3208');t=pega(t,c.sale(W,H));pega(o,t)
    # peluche del vestido, moño del pelo y estrella del pecho
    m=Z['ves'];c=n();[c.px(x,176+yc-(4 if k!='I' else 0),'#ffffff' if (x//4)%2 else '#c4cce4') for x in range(56,112,4)];pega(o,c.sale(W,H),dil(Z['ves']|Z['tr'],3));c=n();[c.px(x,132+yc,'#ffffff' if (x//4)%2 else '#dfe6f6') for x in range(56,112,4)];pega(o,c.sale(W,H),dil(Z['ves']|Z['tr'],2)&~Z['pc'])
    c=n().bm(["rr.rr","rlylr","rr.rr","r...r"],32,80+yc,dict(r='#d0203c',l='#ff7a86',y='#ffd04a')).ori('#2a060e');pega(o,c.sale(W,H));c=n().bm([".y.","ywy",".y."],76,140+yc,dict(y='#ffc83a',w='#fff8d0'));pega(o,c.sale(W,H),dil(Z['ves'],2));c=n().bm(["g.g",".r."],56,60+yc,dict(g='#2fae62',r='#f0304a')) if 0 else None
    return (o,Z) if zz else o
# ------------------------------------------------------------------ Lana
def lana(k='I',j=0,zz=0):
    p=os.environ.get('LN_DIR','/home/claude/heroes/skins_kit/lana_luna')
    if p not in sys.path:sys.path.append(p)
    import importlib.util as iu
    global _LV,_LP
    try:_LV
    except NameError:sp=iu.spec_from_file_location('lnv',p+'/viste.py');_LV=iu.module_from_spec(sp);sp.loader.exec_module(_LV);_LP=_LV.prep()
    LV=_LV;ID=LV.ID;K_=k.lower();a,R=LV.zonas(K_,j,_LP);PX,PT=20,34;a=np.pad(a,((PT,0),(PX,0),(0,0)));R=np.pad(R,((PT,0),(PX,0)));q_=_LP[K_];hx,hy,ch,gx,gy=(q_[n][j] for n in('hx','hy','ch','gx','gy'));dx,dy=hx+PX,hy+PT
    f=type('F',(),{})();f.H,f.W=R.shape;f.yy,f.xx=np.mgrid[0:f.H,0:f.W];f.X,f.Y=f.xx-dx,f.yy-dy;f.L=a[...,:3].mean(2)/255;f.al=a[...,3];f.on=f.al>90;f.o=a[...,:3].astype(float);f.pin=lambda m,S:V.pin(f,m,S);z=lambda *n:np.isin(R,[ID[t] for t in n]);X,Y=f.X,f.Y;W,H=f.W,f.H;q=lambda L:[(x+dx,y+dy) for x,y in L]
    f.pin(z('ves'),[(.25,'#3a1a0c'),(.48,'#7a4420'),(.62,'#a8662e'),(.76,'#cc8a44'),(.90,'#e8b06a')]);f.pin(z('man'),[(.4,'#a08060'),(.7,'#e8d4b0'),(.86,'#fbeed4'),(1,'#fffaf0')]);dulce(f,z('palo'),X,Y,13,1.);f.pin(z('bota'),[(.12,'#1c0e0a'),(.25,'#3a1e14'),(.36,'#5a3220'),(.6,'#8a5434')]);f.pin(z('lazo'),[(.3,'#0c4a2e'),(.6,'#1f8a4e'),(1,'#7ae89a')]);f.pin(z('pom'),PLU)
    f.pin(z('cab'),[(.3,'#5a0a18'),(.55,'#a81a2e'),(.75,'#e0304c'),(.92,'#ff7a86')]);f.pin(z('pelo'),[(.3,'#6a5a6a'),(.62,'#b8a4ac'),(.78,'#e4d4d4'),(.87,'#f8eeea'),(1,'#ffffff')]);f.pin(z('ovej'),[(.3,'#4a2410'),(.62,'#8a5226'),(.80,'#b8783a'),(.91,'#d89c58'),(1,'#f0c488')]);f.pin(z('lin'),[(0,'#160a0a'),(.2,'#24120e')])
    o=np.dstack([np.clip(f.o,0,255),np.where(f.al>200,255,f.al)]).astype(np.uint8);ln=~dil(z('palo','pom'),2)
    # peluche de la falda
    v=LV.T[K_,j]['ves'];sk=z('ves')&(f.yy>v[3]+PT-34)&(f.xx<129+PX);cols=np.where(sk.any(0))[0];yb=H-1-np.argmax(sk[::-1],0);L=[(x,yb[x]-1) for x in cols[2:-2:8]];c=orla(PA(f),L,5).ori('#2a1a14');pega(o,c.sale(W,H),ln&~z('ovej','piel'))
    # bufanda roja con cascabel
    X0=hx+93.5+PX;Y0=ch+PT+3;c=PA(f).p([(X0-28,Y0-3),(X0,Y0+4),(X0+28,Y0-3),(X0+26,Y0+7),(X0,Y0+13),(X0-26,Y0+7)],'#d8243a').som('#a01428',[(X0-28,Y0+4),(X0,Y0+9),(X0+28,Y0+4),(X0+26,Y0+14),(X0-26,Y0+14)]).p([(X0+10,Y0+8),(X0+20,Y0+6),(X0+23,Y0+26),(X0+13,Y0+27)],'#d8243a').som('#ffffff',[(X0+11,Y0+15),(X0+22,Y0+14),(X0+22,Y0+17),(X0+12,Y0+18)]).ori('#2a060e');pega(o,c.sale(W,H),ln&~z('piel','boca')|(f.yy>Y0+2)&ln)
    c=PA(f).e(X0-2,Y0+13,6.4,6.4,'#f0b02e').e(X0-3,Y0+11.6,4.2,3.8,'#ffe88a').ln([(X0-7,Y0+14),(X0+3,Y0+14)],'#7a3a08').px(X0-2,Y0+16,'#7a3a08').ori('#4a2008');pega(o,c.sale(W,H),ln)
    # nariz roja
    c=PA(f).bm(['.rr.','rwrr','rrrr','.dd.'],*q([(92,79)])[0],dict(r='#f0243c',w='#ffd0d0',d='#b01028')).ori('#5a0a18');pega(o,c.sale(W,H),ln)
    # astas con cascabeles y orejas
    c=PA(f)
    for d,x0 in((-1,66),(1,104)):
        c.ln(q([(x0-d*3,15),(x0+d*8,-8),(x0+d*10,-24)]),'#7a4a24',4).ln(q([(x0+d*6,-6),(x0+d*22,-12),(x0+d*27,-24)]),'#7a4a24',3).ln(q([(x0+d*9,-17),(x0+d*1,-27)]),'#7a4a24',3);c.ln(q([(x0-d*3-1,13),(x0+d*8-1,-9),(x0+d*10-1,-23)]),'#b07a42').ln(q([(x0+d*8,-8),(x0+d*22,-13)]),'#b07a42')
    c.ori('#1c0e08');t=c.sale(W,H);c=PA(f)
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
