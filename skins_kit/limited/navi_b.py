"""Navidad, variante B: otra idea para cada Limited (mismos cuadros y mascaras)"""
from navi import *
import navi,vt,cv2
from vt import _el
def copo(c,x,y,r,cl='#ffffff',an=.0,u=2):
    for i in range(3):
        a=i*pi/3+an+pi/6;c.ln([(x-cos(a)*r,y-sin(a)*r),(x+cos(a)*r,y+sin(a)*r)],cl)
        if r>8:
            for s in(-1,1):
                for t in(-.5,.5):px,py=x+s*cos(a)*r*.6,y+s*sin(a)*r*.6;c.ln([(px,py),(px+s*cos(a+t*1.9)*r*.34,py+s*sin(a+t*1.9)*r*.34)],cl)
    return c
NOCH=["..d.d..",".drdrd.","drrlrrd",".dlylr.","drrlrrd",".drdrd.","..d.d.."]
def noche(c,x,y,g=0):return c.bm(NOCH if g else ["r.r.r",".rlr.","rlylr",".rlr.","r.r.r"],x,y,dict(r='#e0243c',d='#a01028',l='#ff6a72',y='#ffd84a'))
# ------------------------------------------------------------------ Mary: flor de Nochebuena
def mary(k='I',j=0,zz=0):
    import mary2 as M
    M.PT=30;Z=M.viste(k,j,1)[1];f=V('mary',k,j,(0,M.PT,0,0));hd=M.P_[k,j][0][1];cd=M.P_[k,j][1][1] if k=='I' else M.P_[k,j][2][1];X=f.xx;Y=f.yy-M.PT-cd;W,H=f.W,f.H;b=B4(H,W,4);y0=M.PT+hd;yc=M.PT+cd
    f.pin(Z['pelo'],[(.3,'#4a1c0c'),(.52,'#8a3e1a'),(.66,'#b8642c'),(.78,'#e09a52'),(.92,'#ffd8a0')]);A=ramp(f.L,[(.3,'#6a5a5a'),(.72,'#d8c4b8'),(.86,'#fff0e4'),(.96,'#ffffff')]);A2=ramp(f.L,[(.3,'#6a0c1c'),(.72,'#b81c34'),(.86,'#e0344a'),(.96,'#ff7a80')]);u=np.clip((abs(X-82)-54)/18,0,1);f.pin(Z['al'],grad(u,A,A2,b,4))
    f.pin(Z['ves'],[(.3,'#062418'),(.7,'#0c4a2e'),(.80,'#167044'),(.90,'#209056'),(.97,'#2fae66'),(1,'#46c47a')]);f.pin(Z['zap'],[(.3,'#062418'),(.8,'#167044'),(1,'#2fae62')]);f.pin(Z['tr'],OR);f.pin(Z['lin'],[(0,'#1c0a10'),(.2,'#2a1218')]);o=f.fin();o[(f.yy<y0+30)]=0;o[(f.yy<y0+34)&(o[...,:3].max(2)>70)]=0
    n=lambda:PA(f,4);c=n()
    for i in range(16):a=i*2*pi/16;c.e(81+cos(a)*32,16+y0+sin(a)*7,5,4.6,'#0f5434')
    for i in range(16):a=i*2*pi/16+.2;c.px(81+cos(a)*32,14+y0+sin(a)*7,'#2fae62' if i%2 else '#1c7a48')
    for x,y in((44,8),(112,8),(60,26),(96,26)):c.p([(x,y+y0),(x+6,y-5+y0),(x+12,y+y0),(x+6,y+6+y0)],'#2a9a52')
    c.ori('#06180e');t=c.sale(W,H)
    for x,y,g in((42,4,0),(100,4,0),(68,-2,1)):c=noche(n(),x,y+y0,g).ori('#3a0410');t=pega(t,c.sale(W,H))
    pega(o,np.roll(t,-4,0))
    # falda de petalos
    c=n();ye=164+yc-(4 if k!='I' else 0)
    for i,x in enumerate(range(54,114,12)):c.bm(["rrr","rlr","drd",".d."],x-2,ye,dict(r='#e0243c',l='#ff6a72',d='#a01028'))
    c.ori('#3a0410');pega(o,c.sale(W,H),dil(Z['ves']|Z['tr'],4)&(f.yy<ye+16));c=noche(n(),72,136+yc).ori('#062418');pega(o,c.sale(W,H),dil(Z['ves']|Z['tr'],1))
    c=n();[c.px(x,132+yc,'#ff6a72' if (x//4)%2 else '#e0243c') for x in range(56,112,4)];pega(o,c.sale(W,H),dil(Z['ves']|Z['tr'],2)&~Z['pc'])
    c=n().p([(28,92+yc),(20,100+yc),(32,102+yc)],'#2a9a52').p([(48,94+yc),(58,100+yc),(46,104+yc)],'#2a9a52');noche(c,30,80+yc).ori('#1c0a10');pega(o,c.sale(W,H));return (o,Z) if zz else o
# ------------------------------------------------------------------ Lana: muñeca de nieve
def lana(k='I',j=0,zz=0):
    o0,R=navi.lana(k,j,1);LV=navi._LV;P_=navi._LP;ID=LV.ID;K_=k.lower();PX,PT=20,34;a,_=LV.zonas(K_,j,P_);a=np.pad(a,((PT,0),(PX,0),(0,0)));q_=P_[K_];hx,hy,ch,gx,gy=(q_[n][j] for n in('hx','hy','ch','gx','gy'));dx,dy=hx+PX,hy+PT
    f=type('F',(),{})();f.H,f.W=R.shape;f.yy,f.xx=np.mgrid[0:f.H,0:f.W];f.X,f.Y=f.xx-dx,f.yy-dy;f.L=a[...,:3].mean(2)/255;f.al=a[...,3];f.on=f.al>90;f.o=a[...,:3].astype(float);f.pin=lambda m,S:V.pin(f,m,S);z=lambda *n:np.isin(R,[ID[t] for t in n]);X,Y=f.X,f.Y;W,H=f.W,f.H;q=lambda L:[(x+dx,y+dy) for x,y in L]
    f.pin(z('ves'),[(.25,'#1c3a6a'),(.48,'#5a8ac4'),(.62,'#8ab8e8'),(.76,'#b8dcf8'),(.90,'#e0f4ff')]);f.pin(z('man'),[(.4,'#8aa4c8'),(.7,'#d0e2f4'),(.86,'#f2f9ff'),(1,'#ffffff')]);f.pin(z('palo'),[(.12,'#2a140a'),(.28,'#5a3218'),(.42,'#8a5228'),(.6,'#b8783e'),(.8,'#e0a868')]);f.pin(z('bota'),[(.12,'#0e0a14'),(.25,'#241c30'),(.36,'#40364e'),(.6,'#6a5e7a')]);f.pin(z('lazo'),RO);f.pin(z('pom'),PLU)
    f.pin(z('cab'),[(.3,'#0c2a5a'),(.55,'#1f5aa8'),(.75,'#3a8ae0'),(.92,'#9ad0ff')]);f.pin(z('pelo'),[(.3,'#4a6a9a'),(.62,'#8ab0d8'),(.78,'#c4dff4'),(.87,'#eaf6ff'),(1,'#ffffff')]);f.pin(z('ovej'),[(.3,'#4a6a9a'),(.62,'#9abce0'),(.80,'#d4e8f8'),(.91,'#f2faff'),(1,'#ffffff')]);f.pin(z('lin'),[(0,'#0a0e20'),(.2,'#141c34')])
    o=np.dstack([np.clip(f.o,0,255),np.where(f.al>200,255,f.al)]).astype(np.uint8);ln=~dil(z('palo','pom'),2)
    c=PA(f)
    for x,y in((52,126),(46,146),(60,152),(70,160),(120,152),(124,140),(134,130),(50,160),(110,164)):c.bm([".w.","www",".w."],*q([(x-3,y-3)])[0],dict(w='#ffffff'))
    pega(o,c.sale(W,H),z('ves'));v=LV.T[K_,j]['ves'];sk=z('ves')&(f.yy>v[3]+PT-34)&(f.xx<129+PX);cols=np.where(sk.any(0))[0];yb=H-1-np.argmax(sk[::-1],0);L=[(x,yb[x]-1) for x in cols[2:-2:9]];c=orla(PA(f),L,6,('#ffffff','#dcecfa','#8ab0d8')).ori('#141c34');pega(o,c.sale(W,H),ln&~z('ovej','piel'))
    X0=hx+93.5+PX;Y0=ch+PT+3;c=PA(f)
    for i in range(3):c.e(X0-1,Y0+21+i*12,3.6,3.6,'#1a1626').px(X0-3,Y0+19+i*12,'#8a80a0')
    pega(o,c.sale(W,H),z('man'))
    B=[(X0-28,Y0-3),(X0,Y0+4),(X0+28,Y0-3),(X0+26,Y0+7),(X0,Y0+13),(X0-26,Y0+7)];c=PA(f).p(B,'#1f9a54').p([(X0+8,Y0+8),(X0+20,Y0+6),(X0+24,Y0+32),(X0+12,Y0+33)],'#1f9a54')
    m=np.array(c.i)[...,3]>0;yy,xx=np.mgrid[0:m.shape[0],0:m.shape[1]];c.m(m&((xx+(yy>(Y0+13)//2)*yy)%6<2),'#e8364a').som('#0c4a2e',[(X0-28,Y0+5),(X0,Y0+10),(X0+28,Y0+5),(X0+26,Y0+14),(X0-26,Y0+14)]).ori('#06180e');pega(o,c.sale(W,H),ln&~z('piel','boca')|(f.yy>Y0+2)&ln)
    # nariz de zanahoria
    c=PA(f).p(q([(91,83),(95,80),(105,86),(95,89),(91,87)]),'#ff8a1e').som('#d85a0c',q([(91,86),(105,86),(95,91)])).px(*q([(95,82)])[0],'#ffd08a').ori('#7a2a04');pega(o,c.sale(W,H),ln)
    # chistera
    c=PA(f).p(q([(58,8),(56,-20),(66,-23),(104,-23),(114,-20),(112,8),(86,12)]),'#241c34').som('#463a60',q([(62,8),(60,-22),(74,-24),(76,10)])).som('#120c1e',q([(100,-24),(118,-22),(116,10),(100,10)])).p(q([(57,-4),(86,0),(113,-4),(112,8),(86,12),(58,8)]),'#d8243a').som('#ff6a72',q([(60,-3),(76,-1),(76,8),(60,6)]))
    c.p(q([(40,15),(48,7),(86,11),(124,6),(132,14),(122,20),(86,24),(50,20)]),'#241c34').som('#5a4c78',q([(44,12),(50,8),(86,13),(122,8),(128,12),(86,17)])).p(q([(55,-21),(62,-27),(74,-29),(86,-30),(100,-29),(110,-26),(115,-21),(108,-16),(100,-20),(90,-15),(78,-20),(66,-15)]),'#ffffff').som('#c4dff4',q([(55,-20),(66,-19),(78,-23),(90,-19),(100,-23),(108,-19),(115,-21),(108,-14),(66,-13)]));lim(c).ori('#0a0814');pega(o,c.sale(W,H))
    c=PA(f);acebo(c,*q([(96,-6)])[0]);pega(o,c.ori('#12240e').sale(W,H))
    x1,y0=LV.OV[K_][j];x1+=PX;y0+=PT;c=PA(f).r(x1-22,y0-9,x1-9,y0+1,'#241c34').r(x1-22,y0-2,x1-9,y0,'#d8243a').r(x1-27,y0+2,x1-4,y0+4,'#241c34').ori('#0a0814');pega(o,c.sale(W,H),~z('palo'));c=PA(f).p([(x1-4,y0+12),(x1+8,y0+15),(x1-4,y0+18)],'#ff8a1e').ori('#7a2a04').ln([(x1-26,y0+24),(x1-12,y0+26)],'#1f9a54',2).ln([(x1-20,y0+26),(x1-20,y0+31)],'#e8364a',2);pega(o,c.sale(W,H));return (o,R) if zz else o
# ------------------------------------------------------------------ Brisa: duende del Polo Norte
def brisa(k='I',j=0,zz=0):
    import brisa2 as M
    M.PT=64;Z=M.viste(k,j,1)[1];f=M.abre(k,j);X,Y=f.X,f.Y;W,H=f.W,f.H;q=lambda L:[(x+f.dx,y+f.dy) for x,y in L];ca,sa=cos(f.an),sin(f.an);qr=lambda L:[((x-84)*ca-(y-28)*sa+84+f.dx,(x-84)*sa+(y-28)*ca+28+f.dy) for x,y in L]
    f.pin(Z['azul'],[(.03,'#04241a'),(.10,'#0c4a2e'),(.18,'#1c7a48'),(.28,'#38ae66'),(.45,'#9af0b0')]);f.pin(Z['tr'],OR);f.pin(Z['rojo'],RO);f.pin(Z['met'],[(.15,'#4a0614'),(.35,'#a8182e'),(.55,'#e0344a'),(.8,'#ff9a94')]);f.pin(Z['vid'],[(.4,'#ffb01e'),(.65,'#ffd84a'),(.85,'#fff6b0'),(1,'#ffffff')]);f.pin(Z['pelo'],[(.06,'#3a1206'),(.16,'#7a2c0e'),(.26,'#b84a18'),(.36,'#e8742a'),(.5,'#ffa85a'),(.7,'#ffd8a0')])
    pz=Z['pan']&(Y>f.ty+140);f.pin(pz,ramp(np.clip(f.L*3,0,1),[(.1,'#8a94b8'),(.5,'#eef2fc'),(1,'#ffffff')]));f.pin(pz&(((f.yy)//5)%2==0),[(.03,'#7a0c1e'),(.12,'#c41c30'),(.22,'#f04a5a')]);xm=78;bo=np.zeros((H,W),bool);bl=bo.copy()
    for m in(pz&(X<xm),pz&(X>=xm)):yy=np.where(m.sum(1)>4)[0];yb=yy[-1];bo|=m&(f.yy>yb-17);bl|=m&(f.yy>yb-21)&(f.yy<=yb-15)
    f.pin(bo,[(.03,'#04241a'),(.12,'#0f5a38'),(.22,'#2fae62')]);f.o[bl]=K('#ffd04a');f.o[bl&(f.xx%6<2)]=K('#c07a18')
    g=Z['gorra'];f.pin(g,[(0,'#6a240c'),(.2,'#9a3c14'),(.6,'#c8581e')]);o=f.fin();XR,YR=f.XR,f.YR;o[g&((YR<34)|(XR<30)|(XR>138))]=0;o[dil(g,2)&(YR<26)&(XR>12)&(XR<146)&~Z['pelo']&~Z['piel']]=0;f.pin(g,[(0,'#062418'),(.3,'#167044')])
    # orejas de duende
    c=PA(f).p(qr([(36,66),(22,58),(2,50),(10,66),(24,80),(36,82)]),'#f0b890').som('#e08a70',qr([(32,68),(20,61),(8,55),(16,66),(28,75)])).ori('#1c0a06');pega(o,c.sale(W,H),(f.al<60)|Z['lin'] if 'lin' in Z else f.al<60);c=PA(f).p(qr([(132,68),(146,58),(162,50),(156,66),(142,80),(132,80)]),'#ffd0ac').som('#e89a80',qr([(136,69),(148,61),(157,55),(150,66),(138,75)])).ori('#1c0a06');pega(o,c.sale(W,H))
    # gorro puntiagudo con cascabel
    c=PA(f).p(qr([(28,42),(34,20),(50,-2),(66,-20),(70,-36),(60,-46),(44,-46),(56,-54),(76,-52),(90,-40),(108,-18),(126,8),(138,38),(134,44),(84,38)]),'#1c7a48').som('#38ae66',qr([(36,34),(42,18),(56,0),(74,-20),(76,-38),(68,-48),(82,-44),(88,-30),(78,-8),(62,14),(54,36)])).som('#0c4a2e',qr([(96,-34),(112,-14),(130,10),(142,40),(116,38),(112,10),(98,-14)]))
    for L in([(30,22),(56,28),(86,29),(116,26),(140,20),(140,27),(116,33),(86,36),(56,35),(30,29)],[(50,-8),(70,-4),(92,-4),(116,-10),(120,-4),(94,3),(68,3),(46,-2)]):c.som('#e8364a',qr(L))
    lim(c).ori('#04180e');som=c.sale(W,H);x,y=qr([(42,-44)])[0];c=PA(f).e(x,y,7.5,7.5,'#f0b02e').e(x-1,y-2,5,4.4,'#ffe88a').ln([(x-6,y+2),(x+5,y+2)],'#7a3a08').px(x-1,y+5,'#7a3a08').ori('#4a2008');som=pega(som,c.sale(W,H))
    # vuelta roja de picos
    T_=[(18+i*18.6,42-7*sin(pi*i/7)) for i in range(8)];c=PA(f).p(qr([(16,32),(50,26),(84,24),(118,26),(148,32),(148,42),(118,36),(84,34),(50,36),(16,42)]),'#d8243a')
    for (xa,ya),(xb_,yb_) in zip(T_,T_[1:]):c.p(qr([(xa,ya-4),(xb_,yb_-4),((xa+xb_)/2,(ya+yb_)/2+13)]),'#d8243a').som('#a8182e',qr([((xa+xb_)/2,ya-4),(xb_,yb_-4),((xa+xb_)/2+1,(ya+yb_)/2+13)]))
    c.som('#ff6a72',qr([(18,33),(50,28),(84,26),(118,28),(146,33),(118,31),(84,29),(50,31)]));c.ori('#2a040c')
    for (xa,ya),(xb_,yb_) in zip(T_,T_[1:]):x,y=qr([((xa+xb_)/2,(ya+yb_)/2+14)])[0];c.e(x,y,3.4,3.4,'#f0b02e').px(x-1,y-1,'#fffbe0')
    som=pega(som,c.sale(W,H));pega(o,som)
    # cuello de picos con cascabeles
    c=PA(f)
    for x in(52,64,76,88,100):c.p(q([(x-7,98),(x+7,98),(x,112)]),'#e0344a').som('#a8182e',q([(x,98),(x+8,98),(x+1,112)]))
    c.ori('#2a040c')
    for x in(52,64,76,88,100):c.e(*q([(x,113)])[0],2.6,2.6,'#ffd04a')
    pega(o,c.sale(W,H),f.on&~Z['pelo']&~Z['piel']&(Y>94))
    ha,hb_,hc=M.hem(k,j);xl,xr=M.lado(f);yh=ha*(X-75)**2+hb_*(X-75)+hc;cu=(Z['azul']|Z['tr']|Z['pan'])&(X>=xl-3)&(X<=xr+3);ban=cu&(Y>yh-9)&(Y<yh-2);o[ban]=(*K('#5a2c14'),255);bf=cu&(Y>=yh-2)&(Y<yh+7)&((((X+Y*0)//2).astype(int)%6-3).__abs__()*2<yh+9-Y);o[bf]=(*K('#d8243a'),255);xb=(xl+xr)/2;yb=ha*(xb-75)**2+hb_*(xb-75)+hc-5;c=PA(f).bm(["yyyy","y..y","yyyy"],*q([(xb-4,yb-3)])[0],dict(y='#ffd04a'));pega(o,c.sale(W,H));return (o,Z) if zz else o
# ------------------------------------------------------------------ Astra: reina de hielo
def astra(k='I',j=0,zz=0):
    import astra2 as M
    M.PT=30;Z=M.viste(k,j,1)[1];f=M.abre(k,j);X,Y,h,s,v=f.X,f.Y,f.h,f.s,f.v;W,H=f.W,f.H;b=B4(H,W);q=lambda L:[(x+f.dx,y+f.dy) for x,y in L];G=Z['gen'];mo=np.clip((h-222)/34,0,1)*(h<335)*(s>.10)
    li=G&(Y>118)&(abs(X-116)<60)&(mo<.4)&~((X<84)&(Y<140))&~((X>148)&(Y<132));ma=G&(X<80)&(Y<78)&(((h>165)&(h<205)&(s>.3)&(v>.6))|((s<.14)&(v>.9))|(f.al<200))
    R1=ramp(f.L,[(.12,'#3a5a9a'),(.26,'#6a94cc'),(.40,'#9cc6ee'),(.54,'#ccE8fc'),(.66,'#eefaff'),(.80,'#ffffff')]);R2=ramp(f.L,[(.12,'#1c2a7a'),(.24,'#3a54c0'),(.38,'#5a84ec'),(.52,'#86b4ff'),(.66,'#c0dcff')])
    f.pin(G,grad(np.maximum(mo*1.1,np.clip((Y-104)/50,0,1)*(abs(X-116)>24)),R1,R2,b,4));f.pin(ma,ramp(np.maximum(f.L,v*.86),[(.4,'#1c7ac0'),(.6,'#3ac0f0'),(.8,'#a0f0ff'),(1,'#ffffff')]));f.pin(li,[(.12,'#5a6aa0'),(.24,'#94a8d4'),(.38,'#c8d8f4'),(.54,'#f0f6ff'),(.70,'#ffffff')])
    m=Z['mar'];f.pin(m,[(.05,'#0a1648'),(.09,'#163088'),(.13,'#2454c0'),(.18,'#3a80e8'),(.25,'#70b4ff'),(.34,'#c4e6ff')]);st=m&(f.yy>f.tp[1]+16)&(abs(f.xx-(f.tp[0]+11+(f.yy-f.tp[1])*.05))<6);f.pin(st,[(.05,'#5a6aa0'),(.12,'#a4b8e0'),(.2,'#e4eeff'),(.3,'#ffffff')]);bo=m&(Y>164)&(X>84)&(X<146);f.pin(bo,[(.05,'#7a8ab8'),(.10,'#b8c8ec'),(.16,'#eef4ff'),(.25,'#ffffff')]);f.pin(Z['clip'],[(.3,'#3ac0f0'),(.8,'#e0fcff')]);f.pin(Z['lin'],[(0,'#0a1030'),(.2,'#141e4a')]);o=f.fin()
    c=PA(f).p(q([(82,26),(90,19),(100,13),(112,10),(122,10),(134,13),(144,19),(152,26),(140,24),(94,24)]),'#eefaff').som('#cce8fc',q([(84,26),(92,20),(100,18),(134,18),(142,22),(150,27)])).ori('#0a1030');pega(o,c.sale(W,H),(f.al<30)|(f.L<.16)&(Y<27))
    ve=m&(Y>96)&~bo&~st;c=PA(f)
    for x,y,r in((102,152,9),(134,160,9),(118,140,5),(92,168,5),(148,150,5),(112,174,5)):copo(c,*q([(x,y)])[0],r)
    pega(o,c.sale(W,H),ve);c=orla(PA(f),q([(88,106),(98,104),(110,107),(118,109),(126,107),(138,104),(146,106)]),5.4,('#ffffff','#e4eefc','#94a8d4')).ori('#0a1030');pega(o,c.sale(W,H),(m|li|Z['lin']|G&(abs(X-117)<30))&(Y>98)&~Z['piel'])
    c=PA(f).bm(["..w..",".wcw.","wclcw",".cbc.","..b.."],*q([(112,106)])[0],dict(w='#ffffff',c='#5ae0ff',l='#e0fcff',b='#1c7ac0')).ori('#0a1030');pega(o,c.sale(W,H))
    # corona de picos de hielo
    c=PA(f)
    for x,y,l,w_,t in((86,32,20,6,-.42),(148,32,20,6,.42),(96,24,26,7,-.24),(138,24,26,7,.24),(107,18,32,8,-.1),(127,18,32,8,.1),(117,16,44,9,0)):
        ex,ey=x+sin(t)*l,y-cos(t)*l;c.p(q([(x-w_,y+5),(ex,ey),(x+w_,y+5)]),'#5ac8f4').som('#c4f6ff',q([(x-w_,y+5),(ex,ey),(x-1,y+5)])).som('#2a88d0',q([(x+w_*.4,y+5),(ex,ey),(x+w_+1,y+5)]))
    c.p(q([(78,40),(90,29),(104,23),(117,21),(130,23),(144,29),(156,40),(150,40),(140,33),(128,29),(117,27),(106,29),(94,33),(84,40)]),'#e8f4ff').som('#94a8d4',q([(78,42),(94,33),(117,26),(140,33),(156,42),(150,44),(117,30),(84,44)]));lim(c).ori('#0a1648')
    for x,y in((92,30),(104,25),(130,25),(142,30)):c.px(*q([(x,y)])[0],'#5ae0ff')
    c.e(*q([(117,24)])[0],4,4,'#ff6ac0').px(*q([(115,22)])[0],'#ffe0f4');pega(o,c.sale(W,H),~dil(ma,1)|(X>84))
    x,y=f.tp;c=PA(f);y+=2
    for i in range(6):
        a_=i*pi/3+pi/6;P0=(x+cos(a_)*19,y+sin(a_)*19);c.ln([(x,y),P0],'#c4f6ff',2)
        for t_ in(-.95,.95):px,py=x+cos(a_)*11,y+sin(a_)*11;c.ln([(px,py),(px+cos(a_+t_)*7,py+sin(a_+t_)*7)],'#8ae4ff',1)
    c.e(x,y,7,7,'#5ac8f4').e(x-1,y-1,4.6,4.6,'#ffffff').ori('#0a1648');c2=PA(f);pega(o,c.sale(W,H));return (o,Z) if zz else o
# ------------------------------------------------------------------ Freya: guerrera yeti
def garra(k='I',j=0,zz=0):
    import garra2 as M
    M.PT=44;Z=M.viste(k,j,1)[1];f=M.abre(k,j);X,Y=f.X,f.Y;W,H=f.W,f.H;b=B4(H,W);q=lambda L:[(x+f.dx,y+f.dy) for x,y in L];r=np.hypot(X-228,(Y-74)/1.05)
    R1=ramp(f.L,[(.10,'#3a5a8a'),(.18,'#7aa0cc'),(.25,'#b4d4f0'),(.32,'#e4f4ff'),(.42,'#ffffff')]);R2=ramp(f.L,[(.10,'#1c3a7a'),(.18,'#3a6ab8'),(.25,'#5a9ae4'),(.32,'#8ac4fc'),(.42,'#d0ecff')]);f.pin(Z['pelo'],grad(np.clip((r-46)/42,0,1),R1,R2,b,5))
    f.pin(Z['fur'],[(.45,'#6a8ab8'),(.62,'#b4d0ec'),(.78,'#eaf6ff'),(.92,'#ffffff')]);f.pin(Z['met'],[(.2,'#1c2a7a'),(.42,'#3a5ad0'),(.52,'#4a9af0'),(.62,'#6ae0fc'),(.72,'#b8fcff'),(.85,'#eaffff'),(.95,'#ffffff')]);f.pin(Z['hb'],OR)
    C=Z['cue'];man=C&M.pol(f,[(226,150),(256,128),(262,120),(272,112),(284,112),(268,140),(236,182),(218,178)]);bot=C&(Y>176);tor=C&~man&~bot
    f.pin(tor,[(.10,'#1c1a3a'),(.18,'#343464'),(.26,'#52568c'),(.36,'#8088bc')]);f.pin(man,[(.08,'#1c1420'),(.16,'#46344a'),(.24,'#745a70'),(.32,'#a48a98'),(.42,'#d8c4c8')]);f.pin(bot,[(.10,'#5a7ab0'),(.18,'#9cc0e4'),(.26,'#dcf0ff'),(.36,'#ffffff')]);f.pin(Z['lin'],[(0,'#0a1024'),(.14,'#141c3a')]);o=f.fin()
    c=PA(f);copo(c,*q([(284,132)])[0],9,'#ffffff');pega(o,c.sale(W,H),Z['met'])
    # pintura de guerra azul y colmillitos
    c=PA(f)
    for x in(204,210,254,260):c.ln(q([(x,94),(x+2,102)]),'#3a8af0',2)
    c.px(*q([(224,102)])[0],'#ffffff').px(*q([(224,104)])[0],'#dcecfa').px(*q([(238,102)])[0],'#ffffff').px(*q([(238,104)])[0],'#dcecfa');pega(o,c.sale(W,H),Z['piel']|Z['ojo'])
    # hombreras de pelaje y collar de colmillos
    c=orla(PA(f),q([(188,124),(196,116),(206,113)]),8,('#ffffff','#dcecfa','#8ab0d8')).ori('#141c3a');pega(o,c.sale(W,H),~Z['met']&~Z['piel']&~dil(man,1)&(Y>104)|Z['piel']&(Y>116)&(X<214));c=PA(f)
    for x,y in((210,124),(218,128),(226,130),(234,128),(242,124)):c.p(q([(x-3,y),(x+3,y),(x,y+8)]),'#fff6e0')
    c.ln(q([(204,121),(226,129),(248,121)]),'#8a4a20').ori('#1c1420');pega(o,c.sale(W,H),~Z['met']&~man&(Z['fur']|Z['piel']|tor|Z['lin']))
    # cuernos de hielo grandes y orejas
    c=PA(f)
    for d,x0 in((-1,196),(1,258)):
        g=lambda L:q([(x0+d*a_,b_) for a_,b_ in L]);c.p(g([(-8,44),(4,24),(20,18),(30,4),(28,-16),(18,-30),(38,-20),(46,0),(40,24),(24,40),(8,52)]),'#4a9af0').som('#b8fcff',g([(-4,40),(8,24),(22,18),(32,4),(30,-16),(22,-28),(34,-12),(36,4),(28,22),(12,34)])).som('#2a4ab8',g([(2,52),(24,38),(40,22),(46,0),(50,10),(42,34),(20,54)]))
        for a_,b_,c_,d_ in((26,16,40,22),(31,0,46,2),(28,-14,40,-14),(14,24,26,38)):c.ln(g([(a_,b_),(c_,d_)]),'#1c3a8a')
    lim(c).ori('#0a1024');pega(o,c.sale(W,H),~(dil(Z['met'],1))&~((r<42)))
    c=orla(PA(f),q([(192,42),(204,33),(216,28),(230,26),(244,28),(254,34),(264,42)]),6.6,('#ffffff','#e4f4ff','#8ab0d8')).ori('#141c3a');pega(o,c.sale(W,H));c=PA(f).bm(["..w..",".wcw.","wclcw",".cbc.","..b.."],*q([(225,20)])[0],dict(w='#ffffff',c='#5ae0ff',l='#e0fcff',b='#1c7ac0')).ori('#0a1024');pega(o,c.sale(W,H));return (o,Z) if zz else o
# ------------------------------------------------------------------ Aurora: casita de jengibre
def ovillo(k='I',j=0,zz=0):
    import ovillo2 as M
    M.PT=64;Z=M.viste(k,j,1)[1];f=M.abre(k,j);X,Y=f.X,f.Y;W,H=f.W,f.H;q=lambda L:[(x+f.dx,y+f.dy) for x,y in L];hue=lambda S:ramp(f.L,S)
    r=np.hypot((X-112)/1.05,(Y-60));u=np.clip((r-66)/34,0,1)*(((Y>74)&(abs(X-112)>26))|(X<54)|(Y>112));R1=hue([(.30,'#4a1c0a'),(.45,'#8a441a'),(.55,'#b8682a'),(.65,'#d88c42'),(.74,'#f0b468'),(.9,'#ffe0a8')]);R2=hue([(.30,'#7a3a5a'),(.45,'#c86a94'),(.55,'#f09ac0'),(.65,'#ffbcd8'),(.74,'#ffd8ea'),(.9,'#ffffff')]);f.pin(Z['pelo'],grad(u,R1,R2,B4(H,W),3))
    r=raya(X,Y,13,1.,.5);f.pin(Z['palo']&r,VE);f.pin(Z['palo']&~r,ramp(np.clip(f.L*1.25,0,1),[(.1,'#a0b8a8'),(.35,'#e4f0e8'),(.6,'#ffffff')]));f.pin(Z['copo'],[(.35,'#a04a7a'),(.5,'#e07ab0'),(.62,'#ffaad4'),(.75,'#ffd8ec')])
    yy,xx=np.nonzero(Z['bola']);cx,cy=(xx.mean(),yy.mean()) if len(xx) else (0,0);an=np.arctan2(f.yy-cy,f.xx-cx);rr=np.hypot(f.xx-cx,f.yy-cy);es=((an/(2*pi)*6+rr/22)%1)<.5;Lb=np.clip((f.L-.3)*1.8,0,1);f.pin(Z['bola'],np.where(es[...,None],ramp(Lb,[(0,'#7a0c1e'),(.5,'#e0344a'),(1,'#ff8a90')]),ramp(Lb,[(0,'#b0a0b0'),(.5,'#fff4f4'),(1,'#ffffff')])));f.pin(Z['hilo'],[(.25,'#7a0c1e'),(.45,'#e0344a'),(.6,'#ff8a90'),(.8,'#ffe0e0')]);dulce(f,Z['agu'],X,Y,9,-1.)
    GA=[(.2,'#3a1608'),(.42,'#7a3a16'),(.58,'#a85a24'),(.72,'#c87c38'),(.88,'#e4a45c'),(1,'#f4c488')];Lw=np.clip((f.L-.4)*1.5,0,1);f.pin(Z['blu'],GA);f.pin(Z['man'],GA);f.pin(Z['fal'],[(.2,'#1c0a04'),(.38,'#46200e'),(.5,'#6a3418'),(.65,'#9a5830')]);f.pin(Z['bota'],RO);f.pin(Z['lin'],[(0,'#160804'),(.2,'#241008')]);xi=((X-112)//2).astype(int);yi=((Y-100)//2).astype(int);zi=np.abs(xi%6-3);W1='#ffffff'
    f.o[Z['man']&(yi-29==(zi>1).astype(int)+(zi>2))]=K(W1);f.o[Z['blu']&(abs(X-112)>=26)&((Y//2).astype(int)%8==(xi%4>1))]=K(W1);bo_=Z['man']&~ero(cv2.morphologyEx(Z['man'].astype(np.uint8),cv2.MORPH_CLOSE,_el(3))>0,2)&(Y>128);f.o[bo_]=K(W1);o=f.fin();r_=np.where((Z['fal']).sum(1)>8)[0];yb=r_[-1];de=4+2*(np.abs((f.xx//2)%8-4)<3)+2*(np.abs((f.xx//2)%8-4)<1)
    m=Z['fal']&(f.yy>yb-de-4);o[m]=(*K('#ffffff'),255);o[m&(f.yy>yb-2)]=(*K('#f0c4d8'),255);c=PA(f)
    for i,(x,y) in enumerate(((80,164),(94,168),(130,168),(144,162),(74,150),(150,150))):a,l=(('#e0243c','#ffb0b0'),('#2fae62','#c0ffd0'),('#ffc02e','#fff8d0'))[i%3];c.e(*q([(x,y)])[0],3,3,a).px(*q([(x-1,y-1)])[0],l)
    pega(o,c.sale(W,H),Z['fal']);c=PA(f)
    for y,a in((112,'#e0243c'),(120,'#2fae62')):c.e(*q([(108,y)])[0],3,3,a).px(*q([(107,y-1)])[0],'#ffffff')
    pega(o,c.sale(W,H),Z['blu']|Z['man']);c=PA(f)
    for x0 in(100,124):
        s_=1 if x0<112 else -1;c.p(q([(112,104),(112-s_*16,97),(112-s_*16,113)]),'#e0344a').som('#ff8a90',q([(112-s_*4,104),(112-s_*13,100),(112-s_*13,105)]))
    c.e(*q([(112,104)])[0],3.4,3.4,'#ffd04a').ori('#2a040c');pega(o,c.sale(W,H),(Y>94))
    # la casita: paredes, techo con betun, puerta, ventana y chimenea
    c=PA(f).r(*q([(136,-34)])[0],*q([(145,-10)])[0],'#a85a24').r(*q([(134,-37)])[0],*q([(147,-32)])[0],'#ffffff')
    c.p(q([(76,36),(76,2),(112,-32),(148,2),(148,36)]),'#b8682a').som('#d88c42',q([(76,36),(76,2),(96,-16),(92,36)])).som('#8a441a',q([(136,-8),(150,2),(150,38),(138,38)]))
    c.p(q([(104,36),(104,16),(112,9),(120,16),(120,36)]),'#7a0c1e').p(q([(106,36),(106,18),(112,12),(118,18),(118,36)]),'#e0344a').px(*q([(115,26)])[0],'#ffd04a')
    for x in(82,128):c.r(*q([(x,14)])[0],*q([(x+13,26)])[0],'#ffffff').r(*q([(x+2,16)])[0],*q([(x+11,24)])[0],'#ffd84a').ln(q([(x+6,16),(x+6,24)]),'#ffffff').ln(q([(x+2,20),(x+11,20)]),'#ffffff')
    c.p(q([(64,8),(64,-2),(112,-46),(160,-2),(160,8),(152,8),(112,-28),(72,8)]),'#ffffff').som('#f0c4d8',q([(64,8),(112,-33),(160,8),(160,12),(112,-26),(64,12)]))
    for x,y,l in((70,6,8),(80,-2,6),(90,-10,8),(100,-20,6),(124,-20,8),(134,-10,6),(144,-2,8),(154,6,6)):c.r(*q([(x-2,y)])[0],*q([(x+2,y+l)])[0],'#ffffff')
    c.p(q([(58,40),(66,34),(112,30),(158,34),(166,40),(158,46),(112,42),(66,46)]),'#ffffff').som('#f0c4d8',q([(58,42),(112,38),(166,42),(158,48),(112,44),(66,48)]));lim(c).ori('#241008')
    for i,(x,y) in enumerate(((76,-6),(88,-17),(100,-28),(112,-38),(124,-28),(136,-17),(148,-6))):a,l=(('#e0243c','#ffb0b0'),('#2fae62','#c0ffd0'),('#ffc02e','#fff8d0'),('#e060d0','#ffd0f4'))[i%4];c.e(*q([(x,y)])[0],4,4,a).px(*q([(x-1,y-2)])[0],l)
    for i,x in enumerate(range(66,162,12)):c.e(*q([(x,39-3*sin(pi*(x-62)/100))])[0],2.6,2.6,('#e0243c','#2fae62','#ffc02e')[i%3])
    t=c.sale(W,H);c=PA(f);w=j/36*2*pi;c.e(*q([(142+2*sin(w),-46)])[0],5,4.4,'#ffffff').e(*q([(149+3*sin(w+1),-54)])[0],6.4,5,'#eef2fc');pega(o,c.sale(W,H));pega(o,t);return (o,Z) if zz else o
# ------------------------------------------------------------------ Bridget: Reina Maga con su rosca
def brigid(k='I',j=0,zz=0):
    import brigid2 as M
    M.PT=74;Z=M.viste(k,j,1)[1];f=M.abre(k,j);X,Y=f.X,f.Y;W,H=f.W,f.H;q=lambda L:[(x+f.dx,y+f.dy) for x,y in L];M.mascaras(f,k,j)
    MO=[(.12,'#12062a'),(.35,'#2a0e5a'),(.60,'#4a1c90'),(.74,'#6a2cbc'),(.86,'#8a48dc'),(.95,'#a868f0'),(1,'#c490ff')];BL=[(.12,'#120e1e'),(.34,'#3a3c58'),(.5,'#8a94b8'),(.7,'#c4cce4'),(.86,'#eef2fc'),(.95,'#ffffff')];T=Z['traje']&(Y>101)&~((Y<107)&(abs(X-81)>20));f.pin(T,MO);f.pin(T&(Y>106)&(Y<136)&(abs(X-81)<11),OR)
    f.pin(Z['pelo'],[(.16,'#241408'),(.34,'#4a2a14'),(.5,'#7a4a24'),(.64,'#a8703c'),(.78,'#d09a5c'),(.92,'#f4cc92')]);f.pin(Z['bota'],[(.12,'#2a0410'),(.4,'#7a0c1e'),(.7,'#c41c30'),(1,'#f04a5a')]);f.pin(Z['vu'],OR);f.pin(Z['gu'],BL);f.pin(Z['puno'],OR);f.pin(Z['mono'],OR);f.pin(Z['hoja'],[(.12,'#3a1a04'),(.4,'#c07a18'),(.62,'#ffc83a'),(.82,'#fff0a0'),(1,'#ffffff')]);o=f.fin()
    # capa real con armiño
    c=PA(f).p(q([(52,106),(36,116),(24,138),(14,164),(6,182),(22,186),(44,186),(64,182),(70,150),(68,112)]),'#8a1430').som('#c42a48',q([(50,110),(36,122),(26,146),(16,172),(30,176),(44,146),(54,116)])).som('#5a0a20',q([(60,130),(50,184),(66,184),(70,140)])).p(q([(98,108),(116,118),(128,140),(140,166),(146,182),(130,186),(108,184),(98,170),(94,130)]),'#8a1430').som('#5a0a20',q([(96,120),(112,184),(98,184)]))
    orla(c,q([(4,182),(18,185),(32,186),(46,186),(60,183)]),5.6);orla(c,q([(106,184),(120,186),(134,185),(148,181)]),5.6);c.ori('#1c0410')
    for x,y in((10,182),(24,185),(38,186),(52,185),(114,185),(128,185),(142,182)):c.r(*q([(x,y-2)])[0],*q([(x+1,y+2)])[0],'#241c30')
    o=vt.detras(o,c.sale(W,H))
    c=orla(PA(f),q([(54,108),(64,113),(74,115),(82,116),(90,115),(100,113),(108,108)]),6.4).ori('#1c1430')
    for x,y in((60,111),(72,116),(84,117),(96,115)):c.r(*q([(x,y-2)])[0],*q([(x+1,y+2)])[0],'#241c30')
    pega(o,c.sale(W,H),(Y>98)&~Z['piel']&~Z['pelo']&~Z['puno']&~Z['gu']);c=PA(f).bm([".yyy.","yrlry","yrrry",".yyy."],*q([(76,113)])[0],dict(y='#ffd04a',r='#1f8ae0',l='#c0ecff')).ori('#4a2008');pega(o,c.sale(W,H))
    # rosca de reyes de escudo
    if f.mc:
        x,y=f.mc[0]-1,f.mc[1];c=PA(f).e(x,y,17,22,'#a85a1c').e(x-1,y-1.5,15.4,20,'#d88a38').e(x-2,y-4,12.5,16,'#f0b45c')
        for i,(cl,l) in enumerate((('#e0243c','#ff9a9a'),('#fffaf0','#ffffff'),('#2fae62','#a8f0b8'),('#fffaf0','#ffffff'),('#ff9a2a','#ffe0a0'),('#fffaf0','#ffffff'))*2):
            a=i*2*pi/12+.2;c.ln([(x+cos(a)*8,y+sin(a)*12),(x+cos(a)*14.5,y+sin(a)*19)],cl,2).px(x+cos(a)*12,y+sin(a)*16-1,l)
        c.e(x,y,6.4,9.4,'#7a3a10').e(x,y+1,5,8,'#24123c').ori('#3a1a06');pega(o,c.sale(W,H),~(Z['hoja']|Z['puno']))
    c=PA(f).r(*q([(64,134)])[0],*q([(99,138)])[0],'#ffd04a').bm(["yyyy","yrry","yyyy"],*q([(78,132)])[0],dict(y='#fff0a0',r='#c41c30'));pega(o,c.sale(W,H),T)
    # corona con terciopelo y estrella de Belén
    c=PA(f).e(*q([(66,6)])[0],20,20,'#8a1430').e(*q([(96,6)])[0],20,20,'#8a1430').e(*q([(81,0)])[0],20,22,'#a81c3a').som('#d8405c',q([(68,-14),(80,-20),(86,-16),(76,0),(70,10)]))
    c.p(q([(40,26),(36,-10),(50,6),(58,-18),(70,4),(81,-26),(92,4),(104,-18),(112,6),(126,-10),(122,26),(81,32)]),'#f0b02e').som('#ffe07a',q([(44,24),(40,-4),(52,10),(58,-10),(66,8),(60,28)])).som('#c07a18',q([(100,8),(104,-14),(112,8),(126,-8),(122,28),(102,30)])).som('#fff6c0',q([(72,6),(81,-22),(84,6)]))
    orla(c,q([(38,28),(50,31),(66,33),(81,34),(96,33),(112,31),(124,28)]),6);lim(c).ori('#3a1a06')
    for x,y in((46,28),(62,33),(81,34),(100,33),(116,28)):c.r(*q([(x,y-2)])[0],*q([(x+1,y+2)])[0],'#241c30')
    for x,y,a,l in((81,14,'#1f8ae0','#c0ecff'),(58,13,'#e0243c','#ffb0b0'),(104,13,'#e0243c','#ffb0b0'),(42,12,'#2fae62','#c0ffd0'),(119,12,'#2fae62','#c0ffd0')):c.e(*q([(x,y)])[0],4,4.6,a).px(*q([(x-1,y-2)])[0],l)
    for x,y in((36,-12),(58,-20),(104,-20),(126,-12)):c.e(*q([(x,y)])[0],3.4,3.4,'#ffe88a')
    t=c.sale(W,H);x,y=q([(81,-40)])[0];c=PA(f).p([(x-3,y),(x,y+30),(x+3,y)],'#ffde6a').p([(x-14,y),(x,y-3),(x+14,y),(x,y+3)],'#ffde6a').p([(x-3,y),(x,y-18),(x+3,y)],'#ffde6a').e(x,y,5,5,'#ffffff').ori('#7a3a08');t=pega(t,c.sale(W,H));pega(o,t);return (o,Z) if zz else o
if __name__=='__main__':
    L=sys.argv[1].split(',');zz=int(sys.argv[2]);I=[]
    for n in L:
        im=Image.fromarray(globals()[n]());im=im.crop(im.getbbox());h=im.height;O=Image.new('RGB',((im.width+16)*zz,262*zz),(88,120,132));q=im.resize((im.width*zz,h*zz),0);O.paste(q,(8*zz,(258-h)*zz),q);I.append(O)
    S=Image.new('RGB',(sum(i.width for i in I),262*zz));x=0
    for i in I:S.paste(i,(x,0));x+=i.width
    S.save('/tmp/sk/nvb.png');print(S.size)
